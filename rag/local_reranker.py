"""本地 cross-encoder 重排（可选，默认不启用）。

用于替代 FlashRank 在中文语料上的排序：默认模型 bge-reranker-v2-m3（多语）。
首次调用会从 HuggingFace 下载权重（约 1.1GB）。
"""
from __future__ import annotations

import os
from typing import List, Sequence

from langchain_core.documents import Document

DEFAULT_MODEL = "BAAI/bge-reranker-v2-m3"


class LocalCrossEncoderReranker:
    def __init__(
        self,
        model_name: str | None = None,
        device: str | None = None,
        max_length: int = 512,
        batch_size: int = 16,
    ) -> None:
        self.model_name = model_name or os.getenv("RERANKER_MODEL", DEFAULT_MODEL)
        self.device = device or os.getenv("RERANKER_DEVICE", "mps")
        self.max_length = max_length
        self.batch_size = batch_size
        self._model = None

    def _ensure_model(self):
        if self._model is None:
            from sentence_transformers import CrossEncoder

            self._model = CrossEncoder(
                self.model_name, device=self.device, max_length=self.max_length
            )
        return self._model

    def rerank(self, query: str, docs: Sequence[Document], top_k: int) -> List[Document]:
        if not docs:
            return []
        model = self._ensure_model()
        pairs = [(query, doc.page_content or "") for doc in docs]
        scores = model.predict(pairs, batch_size=self.batch_size)
        order = sorted(range(len(docs)), key=lambda i: float(scores[i]), reverse=True)
        return [docs[i] for i in order[:top_k]]
