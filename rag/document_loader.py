"""
Generator-based document loader.

Yields Document objects one at a time from a directory,
preventing OOM when loading large document corpora.

Replaces DirectoryLoader.load() which loads everything into memory.

Usage:
    from rag.document_loader import load_documents_streaming

    for doc in load_documents_streaming("documents/public"):
        # process one document at a time
        chunks = chunking_engine.process_documents([doc])
"""
import logging
from pathlib import Path
from typing import Generator, Optional

from langchain_core.documents import Document

logger = logging.getLogger(__name__)


def load_documents_streaming(
    directory: str,
    glob_pattern: str = "**/*.md",
    source_label: Optional[str] = None,
) -> Generator[Document, None, None]:
    """
    Yield documents one at a time from a directory.

    Args:
        directory: Root directory to scan
        glob_pattern: File matching pattern (default: all .md files recursively)
        source_label: Optional source label to add to metadata (e.g. "public", "internal")

    Yields:
        LangChain Document objects with source metadata
    """
    root = Path(directory)
    if not root.exists():
        logger.warning(f"Directory does not exist: {directory}")
        return

    files = sorted(root.glob(glob_pattern))
    if not files:
        logger.warning(f"No files matching '{glob_pattern}' in {directory}")
        return

    logger.info(f"Found {len(files)} files in {directory}")

    for file_path in files:
        try:
            from langchain_community.document_loaders import (
                UnstructuredMarkdownLoader,
            )

            loader = UnstructuredMarkdownLoader(str(file_path))
            for doc in loader.load():
                doc.metadata["source"] = str(file_path)
                doc.metadata["file_name"] = file_path.name
                doc.metadata["file_path"] = str(file_path)
                if source_label:
                    doc.metadata["source_label"] = source_label
                yield doc
        except Exception as e:
            logger.warning(f"Failed to load {file_path}: {e}")
            continue
