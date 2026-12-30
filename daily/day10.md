# DAY 10 (30/12/26) – Vector Stores and Retrievers

## RAG Indexing & Retrieval Notes

- **Vector stores and vector databases**
  - **Local / in-process:** **Chroma** and **FAISS** run on your machine (good for prototyping, local apps, and smaller datasets).
  - **Managed / cloud:** **Pinecone** and **Astra DB** are hosted services (better for shared access, scaling, and ops-free maintenance).
- **Semantic search**
  - Matches chunks by **embedding similarity (meaning)** rather than literal keyword overlap.
  - Handles synonyms and phrasing differences, though exact IDs or rare terms can sometimes be missed without hybrid search.
- **Persisting the index to disk**
  - Saves vectors and metadata (e.g., `./chroma_db`) so you only embed once instead of re-paying compute/API costs on every run.
  - Watch out for **stale indexes**: rebuild or incrementally update when source documents or the embedding model change.
- **Retrievers**
  - Thin query interface (`question -> relevant chunks`) that wraps a vector store and hides search/filtering details.
- **`k` and MMR (Maximal Marginal Relevance)**
  - **`k`:** Top-$k$ cutoff controlling context size—higher `k` improves recall but adds noise, latency, and token cost.
  - **MMR:** Balances **relevance to the query** with **diversity among returned chunks** to reduce near-duplicate passages.