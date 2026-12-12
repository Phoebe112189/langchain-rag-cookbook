"""OpenAI 兼容的本地 embedding 封装（LM Studio / llama.cpp / vLLM）。

要点：
- document 侧不加任何前缀；query 侧加检索指令（Qwen3-Embedding 是 instruction-aware）。
- 服务和模型都用环境变量控制，默认指向本机 LM Studio 的 Qwen3-Embedding-0.6B。
"""
from __future__ import annotations

import json
import os
import urllib.request
from typing import List

from langchain_core.embeddings import Embeddings

DEFAULT_BASE_URL = "http://127.0.0.1:1234/v1"
DEFAULT_MODEL = "text-embedding-qwen3-embedding-0.6b"
DEFAULT_QUERY_INSTRUCTION = (
    "Instruct: Given a financial research question, retrieve relevant passages\nQuery: "
)


class OpenAICompatibleEmbeddings(Embeddings):
    """最小实现：只依赖标准库，避免为一个 HTTP 调用引入 SDK。"""

    def __init__(
        self,
        base_url: str | None = None,
        model: str | None = None,
        query_instruction: str | None = None,
        batch_size: int | None = None,
        timeout: float = 120.0,
    ) -> None:
        self.base_url = (base_url or os.getenv("EMBEDDING_BASE_URL", DEFAULT_BASE_URL)).rstrip("/")
        self.model = model or os.getenv("EMBEDDING_MODEL", DEFAULT_MODEL)
        instruction = query_instruction if query_instruction is not None else os.getenv(
            "EMBEDDING_QUERY_INSTRUCTION", DEFAULT_QUERY_INSTRUCTION
        )
        self.query_instruction = instruction
        self.batch_size = int(batch_size or os.getenv("EMBEDDING_BATCH_SIZE", "32"))
        self.timeout = timeout

    def _embed(self, texts: List[str]) -> List[List[float]]:
        out: List[List[float]] = []
        for start in range(0, len(texts), self.batch_size):
            batch = texts[start : start + self.batch_size]
            payload = json.dumps({"model": self.model, "input": batch}).encode("utf-8")
            req = urllib.request.Request(
                f"{self.base_url}/embeddings",
                data=payload,
                headers={"Content-Type": "application/json"},
            )
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                data = json.load(resp)["data"]
            out.extend(item["embedding"] for item in data)
        return out

    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        return self._embed(list(texts))

    def embed_query(self, text: str) -> List[float]:
        return self._embed([f"{self.query_instruction}{text}"])[0]
