# DAY 9 (29/12/26) – Split Text and Turn It Into Embeddings

# Chunking, Embeddings & Similarity — Quick Notes

- **Why we split documents into chunks:** Smaller pieces are easier to retrieve with precision, avoid burying relevant facts inside long documents, and stay within LLM context limits (and token budgets).
- **RecursiveCharacterTextSplitter:** Tries to split along natural boundaries in order—typically paragraphs, then newlines/sentences, then words, falling back to characters only when needed—so sections stay coherent.
- **Chunk size and overlap:** A practical starting point is `chunk_size=1000` with `chunk_overlap=200`. Overlap preserves context across boundaries (like headings or definitions); tune both against your actual retrieval results.
- **Embeddings:** Dense numeric vectors that capture semantic meaning rather than exact keywords. Texts with similar meaning map to nearby points in vector space.
- **Cosine similarity:** Measures the angle between two embedding vectors (typically `-1` to `1`, or `0` to `1` for normalized embeddings), giving a length-invariant score of how closely their meanings align.
- **Free local embeddings from Hugging Face:** Models like `sentence-transformers/all-MiniLM-L6-v2` run locally on CPU or GPU via `langchain_huggingface`—no API keys or per-token fees, useful for privacy, offline work, and fast iteration (with a one-time download and higher RAM/CPU cost on large corpora).