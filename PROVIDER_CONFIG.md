# Provider Configuration (Embedding / Rerank / LLM)

This project uses a unified provider selection via environment variables.

## 1. Unified Provider Switches

| Provider | Env var | Default | Values |
|---|---|---|---|
| Embedding | `EMBEDDING_PROVIDER` | `nvidia` | `nvidia` / `custom` |
| Rerank | `RERANK_PROVIDER` | `flashrank` | `flashrank` / `none` |
| LLM | `LLM_PROVIDER` | `deepseek` | `deepseek` (reserved for future) |

> `none` disables the provider if supported.

---

## 2. Embedding Provider

### 2.1 NVIDIA (default)
```bash
export EMBEDDING_PROVIDER=nvidia
export NVIDIA_API_KEY=...
export NVIDIA_MODEL=nvidia/nv-embedqa-e5-v5
```

### 2.2 Custom (bring your own embeddings)
```bash
export EMBEDDING_PROVIDER=custom
export EMBEDDING_CUSTOM_PROVIDER=your_module:YourEmbeddings
export EMBEDDING_CUSTOM_MODEL_ID=your-embeddings
```

The custom class must implement LangChain Embeddings interface.

---

## 3. Rerank Provider

### 3.1 FlashRank (default)
```bash
export RERANK_PROVIDER=flashrank
```

### 3.2 Disable Rerank
```bash
export RERANK_PROVIDER=none
```

---

## 4. LLM Provider

Currently the project uses DeepSeek via `langchain_openai.ChatOpenAI`.
A provider switch is added for future expansion, but only `deepseek` is supported today.

```bash
export LLM_PROVIDER=deepseek
export DEEPSEEK_API_KEY=...
export DEEPSEEK_BASE_URL=https://api.deepseek.com/v1
```

---

## 5. Key Integration Files

- Embedding engine: `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/rag/embedding_engine.py`
- Rerank pipeline: `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/rag/hybrid_retriever_v3.py`
- Provider registry: `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/rag/providers.py`

