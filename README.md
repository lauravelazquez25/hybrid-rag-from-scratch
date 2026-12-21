# Hybrid RAG from scratch

A retrieval-augmented generation system in Python, built one piece at a time
without RAG frameworks. Each core algorithm is first implemented by hand, then
compared against an established library.

**Status:** project setup done. Next: corpus and chunking.

## Roadmap

- [ ] 1. Corpus, chunking and a first set of annotated questions
- [ ] 2. Embeddings with sentence-transformers
- [ ] 3. Exact vector search with NumPy, with recall@k and MRR baselines
- [ ] 4. Approximate search with FAISS, measuring recall against exact search
- [ ] 5. BM25 and reciprocal rank fusion
- [ ] 6. Cross-encoder re-ranking
- [ ] 7. Answer generation with a local LLM, citing sources
- [ ] 8. Larger evaluation set and evaluation of generated answers

## Setup

Requires [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/lauravelazquez25/hybrid-rag-from-scratch.git
cd hybrid-rag-from-scratch
uv sync
```

## Checks

```bash
uv run ruff check .
uv run ruff format --check .
uv run mypy
uv run pytest
```
