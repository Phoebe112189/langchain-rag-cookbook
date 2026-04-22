"""
Chunking Engine V2

Centralized, generator-based chunking pipeline that produces a three-tier hierarchy:
    Parent (full section) → Child (semantic sub-chunks) → Summary (LLM-generated)

Features:
- Header-aware Markdown splitting (respects #, ##, ###, #### boundaries)
- Semantic refinement within sections (paragraph-based with dynamic sizing)
- Dynamic length: min 300, max 1500 characters
- Parent/child hierarchy: parent = full section, child = semantic sub-chunks
- Summary layer: LLM-generated summary chunk per parent (optional, uses DeepSeek)
- Generator pattern: yields ChunkRecord objects one at a time, never holds full corpus
- Content hashing: SHA256 per chunk for dedup
- Backward compatible: V1 chunks without chunk_type are treated as standalone leaves

Feature flag: CHUNKING_PIPELINE_V2
"""
from __future__ import annotations

import hashlib
import logging
import os
import re
from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Dict, Generator, List, Optional, Tuple, Union

from langchain_core.documents import Document

logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Data contracts
# ---------------------------------------------------------------------------

class ChunkType(str, Enum):
    """Type of chunk in the parent/child/summary hierarchy."""
    PARENT = "parent"
    CHILD = "child"
    SUMMARY = "summary"


@dataclass
class ChunkRecord:
    """
    Output of the chunking pipeline. Each ChunkRecord becomes one row
    in langchain_pg_embedding via to_langchain_document().

    Fields stored in cmetadata:
    - chunk_type: parent | child | summary
    - content_hash: SHA256 of this chunk's content
    - parent_content_hash: SHA256 of the parent section (empty for parents)
    - doc_id: original document identifier
    - section_path: e.g. "## Revenue Analysis > ### Q3 Breakdown"
    - chunk_index: position within parent (0 for parent, -1 for summary)
    - total_siblings: total child count for this parent
    - pipeline_version: "v2"
    """
    content: str
    metadata: Dict[str, Any]
    chunk_type: ChunkType
    content_hash: str
    parent_content_hash: str
    doc_id: str
    section_path: str
    chunk_index: int
    total_siblings: int

    def to_langchain_document(self) -> Document:
        """Convert to LangChain Document for PGVector ingestion."""
        meta = dict(self.metadata)
        meta.update({
            "chunk_type": self.chunk_type.value,
            "content_hash": self.content_hash,
            "parent_content_hash": self.parent_content_hash,
            "doc_id": self.doc_id,
            "section_path": self.section_path,
            "chunk_index": self.chunk_index,
            "total_siblings": self.total_siblings,
            "pipeline_version": "v2",
        })
        return Document(page_content=self.content, metadata=meta)


# ---------------------------------------------------------------------------
# Chunking Engine
# ---------------------------------------------------------------------------

class ChunkingEngine:
    """
    Generator-based chunking pipeline.

    Processing flow per document:
    1. _split_by_headers() → split by Markdown headers into sections
    2. For each section:
       a. Emit PARENT chunk (full section text, capped at max_parent_size)
       b. _semantic_split() → split section into child chunks
       c. Emit CHILD chunks
    3. If summaries enabled and section long enough:
       _generate_summary() → emit SUMMARY chunk

    All operations yield one ChunkRecord at a time to prevent OOM.

    Usage:
        engine = ChunkingEngine(summary_llm=my_llm)
        for chunk in engine.process_documents(documents_generator):
            doc = chunk.to_langchain_document()
            vector_store.add_documents([doc])
    """

    def __init__(
        self,
        min_chunk_size: int = 300,
        max_chunk_size: int = 1500,
        max_parent_size: int = 3000,
        chunk_overlap: int = 100,
        summary_llm=None,
        enable_summaries: bool = True,
        summary_min_section_length: int = 500,
    ):
        self.min_chunk_size = min_chunk_size
        self.max_chunk_size = max_chunk_size
        self.max_parent_size = max_parent_size
        self.chunk_overlap = chunk_overlap
        self.summary_llm = summary_llm
        self.enable_summaries = enable_summaries
        self.summary_min_section_length = summary_min_section_length

        # Header regex: matches # through ####
        self._header_pattern = re.compile(
            r"^(#{1,4})\s+(.+)$", re.MULTILINE
        )
        self._qa_pattern = re.compile(r"^(Q[:：]|问[:：]|\d+[\.、])\s*", re.MULTILINE)
        self._ticker_pattern = re.compile(r"(?<![A-Za-z0-9])\$?([A-Z]{1,5})(?![A-Za-z0-9])")
        self._ticker_stopwords = {
            "THE", "AND", "FOR", "WITH", "FROM", "THIS", "THAT", "WEEK", "YEAR",
            "USD", "US", "CHINA", "ASIA", "AUM", "CPI", "GDP",
        }
        self._macro_keywords = {
            "GDP", "CPI", "INFLATION", "RATE", "YIELD", "FED", "FOMC", "SPX",
            "宏观", "通胀", "利率", "就业", "财政", "赤字",
        }

    def process_documents(
        self,
        documents: Union[Generator[Document, None, None], List[Document]],
    ) -> Generator[ChunkRecord, None, None]:
        """
        Main entry point. Accepts a generator or list of Documents.
        Yields ChunkRecord objects one at a time (streaming, no OOM).
        """
        for doc in documents:
            yield from self._process_single_document(doc)

    def _process_single_document(
        self, doc: Document
    ) -> Generator[ChunkRecord, None, None]:
        """Process a single document into parent/child/summary chunks."""
        doc_id = doc.metadata.get(
            "doc_id",
            doc.metadata.get(
                "source",
                doc.metadata.get(
                    "file_path",
                    hashlib.md5(doc.page_content[:200].encode()).hexdigest(),
                ),
            ),
        )

        sections = self._split_by_doc_type(
            doc.page_content,
            str(doc.metadata.get("doc_type", "")).strip().lower(),
        )

        for section_path, section_text in sections:
            if len(section_text.strip()) < 50:
                continue

            # 1. Emit PARENT chunk
            parent_content = section_text[: self.max_parent_size]
            parent_hash = hashlib.sha256(
                section_text.encode("utf-8")
            ).hexdigest()

            # Compute children first so we know total_siblings
            children_texts = list(self._semantic_split(section_text))

            parent_record = ChunkRecord(
                content=parent_content,
                metadata=self._augment_chunk_metadata(
                    dict(doc.metadata), parent_content
                ),
                chunk_type=ChunkType.PARENT,
                content_hash=parent_hash,
                parent_content_hash="",
                doc_id=doc_id,
                section_path=section_path,
                chunk_index=0,
                total_siblings=len(children_texts),
            )
            yield parent_record

            # 2. Emit CHILD chunks
            for i, child_text in enumerate(children_texts):
                child_hash = hashlib.sha256(
                    child_text.encode("utf-8")
                ).hexdigest()
                yield ChunkRecord(
                    content=child_text,
                    metadata=self._augment_chunk_metadata(
                        dict(doc.metadata), child_text
                    ),
                    chunk_type=ChunkType.CHILD,
                    content_hash=child_hash,
                    parent_content_hash=parent_hash,
                    doc_id=doc_id,
                    section_path=section_path,
                    chunk_index=i,
                    total_siblings=len(children_texts),
                )

            # 3. Emit SUMMARY chunk (if enabled)
            if (
                self.enable_summaries
                and self.summary_llm
                and len(section_text) > self.summary_min_section_length
            ):
                summary_text = self._generate_summary(
                    section_text, section_path
                )
                if summary_text:
                    yield ChunkRecord(
                        content=summary_text,
                        metadata=self._augment_chunk_metadata(
                            dict(doc.metadata), summary_text
                        ),
                        chunk_type=ChunkType.SUMMARY,
                        content_hash=hashlib.sha256(
                            summary_text.encode("utf-8")
                        ).hexdigest(),
                        parent_content_hash=parent_hash,
                        doc_id=doc_id,
                        section_path=section_path,
                        chunk_index=-1,
                        total_siblings=len(children_texts),
                    )

    def _split_by_doc_type(self, text: str, doc_type: str) -> List[Tuple[str, str]]:
        if doc_type == "trading_desk":
            qa_sections = self._split_trading_desk_qa(text)
            if qa_sections:
                return qa_sections
        return self._split_by_headers(text)

    def _split_by_headers(
        self, text: str
    ) -> List[Tuple[str, str]]:
        """
        Split Markdown by header hierarchy.

        Returns: [(section_path, section_text), ...]
        where section_path is like "## Revenue > ### Q3 Breakdown"
        """
        matches = list(self._header_pattern.finditer(text))

        if not matches:
            # No headers: return entire document as one section
            return [("root", text)]

        sections: List[Tuple[str, str]] = []
        header_stack: List[Tuple[int, str]] = []

        for idx, match in enumerate(matches):
            level = len(match.group(1))
            title = match.group(2).strip()

            # Determine section text: from this header to next header (or EOF)
            start = match.start()
            end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
            section_text = text[start:end].strip()

            # Update header stack for nested path
            while header_stack and header_stack[-1][0] >= level:
                header_stack.pop()
            header_stack.append((level, f"{'#' * level} {title}"))

            path = " > ".join(h[1] for h in header_stack)
            sections.append((path, section_text))

        # Handle text before first header
        if matches and matches[0].start() > 0:
            preamble = text[: matches[0].start()].strip()
            if preamble and len(preamble) >= 50:
                sections.insert(0, ("preamble", preamble))

        return sections

    def _split_trading_desk_qa(self, text: str) -> List[Tuple[str, str]]:
        matches = list(self._qa_pattern.finditer(text or ""))
        if not matches:
            return []
        out: List[Tuple[str, str]] = []
        for idx, m in enumerate(matches):
            start = m.start()
            end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
            sec = (text[start:end] or "").strip()
            if len(sec) < 40:
                continue
            title = (sec.splitlines()[0] or "qa").strip()
            out.append((f"qa::{title[:80]}", sec))
        return out

    def _extract_tickers(self, text: str) -> List[str]:
        seen = set()
        out: List[str] = []
        for m in self._ticker_pattern.finditer(text or ""):
            t = (m.group(1) or "").upper()
            if not t or t in self._ticker_stopwords:
                continue
            if t not in seen:
                seen.add(t)
                out.append(t)
        return out

    def _detect_lang(self, text: str) -> str:
        if not text:
            return "en"
        cn = sum(1 for c in text if "\u4e00" <= c <= "\u9fff")
        ratio = cn / max(len(text), 1)
        return "zh" if ratio > 0.3 else "en"

    def _classify_chunk_scope(self, text: str) -> Tuple[str, List[str]]:
        tickers = self._extract_tickers(text)
        if len(tickers) == 1:
            return "single_ticker", tickers
        if len(tickers) >= 2:
            return "multi_ticker", tickers
        upper_text = (text or "").upper()
        if any(kw in upper_text for kw in self._macro_keywords):
            return "macro", []
        return "mixed", []

    def _augment_chunk_metadata(self, metadata: Dict[str, Any], text: str) -> Dict[str, Any]:
        scope, entities = self._classify_chunk_scope(text)
        metadata["chunk_scope"] = scope
        metadata["scope_entities"] = entities
        metadata["chunk_lang"] = self._detect_lang(text)
        return metadata

    def _semantic_split(
        self, text: str
    ) -> Generator[str, None, None]:
        """
        Semantic sub-splitting within a section.

        Uses paragraph boundaries with dynamic min/max enforcement.
        Produces overlap between consecutive chunks.
        """
        # Strip header line from section text before splitting
        lines = text.split("\n")
        if lines and re.match(r"^#{1,4}\s+", lines[0]):
            text_body = "\n".join(lines[1:])
        else:
            text_body = text

        paragraphs = re.split(r"\n\n+", text_body)
        current_chunk = ""

        for para in paragraphs:
            para = para.strip()
            if not para:
                continue

            candidate = (
                f"{current_chunk}\n\n{para}" if current_chunk else para
            )

            if len(candidate) > self.max_chunk_size and current_chunk:
                # Emit current chunk
                if len(current_chunk.strip()) >= self.min_chunk_size:
                    yield current_chunk.strip()
                    # Carry overlap into next chunk
                    overlap = current_chunk[-self.chunk_overlap :]
                    current_chunk = f"{overlap}\n\n{para}"
                else:
                    # Below min, keep accumulating
                    current_chunk = candidate
            else:
                current_chunk = candidate

        # Emit final chunk
        if current_chunk.strip():
            yield current_chunk.strip()

    def _generate_summary(
        self, section_text: str, section_path: str
    ) -> Optional[str]:
        """
        Generate LLM summary for a section using DeepSeek.
        Returns None on failure (non-blocking).
        """
        if not self.summary_llm:
            return None
        try:
            # Truncate input to avoid token limits
            truncated = section_text[:2000]
            prompt = (
                f"请用2-3句话总结以下章节的核心内容。"
                f"章节路径: {section_path}\n\n{truncated}"
            )
            response = self.summary_llm.invoke(prompt)
            summary = (
                response.content.strip()
                if hasattr(response, "content")
                else str(response).strip()
            )
            if len(summary) < 20:
                logger.warning(
                    f"Summary too short for {section_path}, skipping"
                )
                return None
            return summary
        except Exception as e:
            logger.warning(f"Summary generation failed for {section_path}: {e}")
            return None

    async def _generate_summary_async(
        self, section_text: str, section_path: str
    ) -> Optional[str]:
        """
        Async summary generation for streaming pipeline V3.
        Uses ainvoke() to avoid blocking the event loop.
        Falls back to sync in thread if ainvoke is unavailable.
        """
        import asyncio

        if not self.summary_llm:
            return None
        try:
            truncated = section_text[:2000]
            prompt = (
                f"请用2-3句话总结以下章节的核心内容。"
                f"章节路径: {section_path}\n\n{truncated}"
            )
            if hasattr(self.summary_llm, "ainvoke"):
                response = await self.summary_llm.ainvoke(prompt)
            else:
                response = await asyncio.to_thread(
                    self.summary_llm.invoke, prompt
                )
            summary = (
                response.content.strip()
                if hasattr(response, "content")
                else str(response).strip()
            )
            if len(summary) < 20:
                logger.warning(
                    f"Summary too short for {section_path}, skipping"
                )
                return None
            return summary
        except Exception as e:
            logger.warning(
                f"Async summary generation failed for {section_path}: {e}"
            )
            return None

    async def process_document_async(
        self,
        doc: "Document",
    ) -> List["ChunkRecord"]:
        """
        Async variant of _process_single_document for streaming pipeline V3.
        Returns a list (not generator) of ChunkRecords.
        Summary generation is async and does not block the event loop.
        """
        import asyncio

        doc_id = doc.metadata.get(
            "doc_id",
            doc.metadata.get(
                "source",
                doc.metadata.get(
                    "file_path",
                    hashlib.md5(doc.page_content[:200].encode()).hexdigest(),
                ),
            ),
        )

        sections = self._split_by_doc_type(
            doc.page_content,
            str(doc.metadata.get("doc_type", "")).strip().lower(),
        )
        results: List[ChunkRecord] = []

        for section_path, section_text in sections:
            if len(section_text.strip()) < 50:
                continue

            parent_content = section_text[: self.max_parent_size]
            parent_hash = hashlib.sha256(
                section_text.encode("utf-8")
            ).hexdigest()
            children_texts = list(self._semantic_split(section_text))

            # Parent chunk
            results.append(ChunkRecord(
                content=parent_content,
                metadata=self._augment_chunk_metadata(
                    dict(doc.metadata), parent_content
                ),
                chunk_type=ChunkType.PARENT,
                content_hash=parent_hash,
                parent_content_hash="",
                doc_id=doc_id,
                section_path=section_path,
                chunk_index=0,
                total_siblings=len(children_texts),
            ))

            # Child chunks
            for i, child_text in enumerate(children_texts):
                child_hash = hashlib.sha256(
                    child_text.encode("utf-8")
                ).hexdigest()
                results.append(ChunkRecord(
                    content=child_text,
                    metadata=self._augment_chunk_metadata(
                        dict(doc.metadata), child_text
                    ),
                    chunk_type=ChunkType.CHILD,
                    content_hash=child_hash,
                    parent_content_hash=parent_hash,
                    doc_id=doc_id,
                    section_path=section_path,
                    chunk_index=i,
                    total_siblings=len(children_texts),
                ))

            # Summary chunk (async, non-blocking)
            if (
                self.enable_summaries
                and self.summary_llm
                and len(section_text) > self.summary_min_section_length
            ):
                summary_text = await self._generate_summary_async(
                    section_text, section_path
                )
                if summary_text:
                    results.append(ChunkRecord(
                        content=summary_text,
                        metadata=self._augment_chunk_metadata(
                            dict(doc.metadata), summary_text
                        ),
                        chunk_type=ChunkType.SUMMARY,
                        content_hash=hashlib.sha256(
                            summary_text.encode("utf-8")
                        ).hexdigest(),
                        parent_content_hash=parent_hash,
                        doc_id=doc_id,
                        section_path=section_path,
                        chunk_index=-1,
                        total_siblings=len(children_texts),
                    ))

        return results
