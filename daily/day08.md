# DAY 8 (28/12/26) – Load Your Documents and Summarise Them

# LangChain Document Loading & Batch Summarization — Key Learnings

## 1. Replacing Deprecated `langchain_community.document_loaders`
`langchain-community` is deprecated in favor of `langchain-core` and dedicated partner packages.

* **Plain Text Files (`TextLoader` replacement):** No extra package is needed. Read the file using Python's `pathlib` and wrap it in `langchain_core.documents.Document`:
  ```python
  from pathlib import Path
  from langchain_core.documents import Document

  path = Path("notes.txt")
  docs = [Document(page_content=path.read_text(encoding="utf-8"), metadata={"source": str(path)})]
  ```
* **Unified Multi-Format Loader (`langchain-unstructured`):** Use `UnstructuredLoader` for PDFs, web pages, and text files:
  ```bash
  pip install -U langchain-unstructured "unstructured[pdf]"
  ```
* **Lightweight PDF Fallback (`pypdf`):** If `unstructured[pdf]` is too heavy or raises `ModuleNotFoundError: No module named 'unstructured_inference'`, extract text per page with `pypdf.PdfReader` and wrap each page in a `Document`.

---

## 2. Controlling `UnstructuredLoader` Output Modes
By default, `UnstructuredLoader` splits content into small element-level `Document` objects (one per heading, paragraph, or list item). Always set the `mode` parameter to match your chain's expectations:

| Source Type | Recommended Setting | Output Behavior |
| :--- | :--- | :--- |
| **PDFs** | `UnstructuredLoader("file.pdf", mode="paged")` | Returns **1 `Document` per page** |
| **Text Files** | `UnstructuredLoader("file.txt", mode="single")` | Returns **1 `Document` for the whole file** |
| **Web URLs** | `UnstructuredLoader(web_url="https://...")` | Defaults to `mode="elements"`; join elements with `"\n\n".join(doc.page_content for doc in web_docs)` before slicing |

---

## 3. Handling LLM Rate Limits (`429 Too Many Requests`) in `.batch()`
Calling `.batch()` fires parallel API requests simultaneously. If a loader unexpectedly splits a document into many chunks (e.g., 14 elements instead of 1 file), it can immediately exhaust strict free-tier rate limits (such as Groq's 10 RPM limit).

### Best Practices to Prevent `429 RateLimitError`
1. **Minimize unnecessary chunks:** Use `mode="single"` or join document elements before calling the LLM so a single file doesn't trigger dozens of API calls.
2. **Filter blank pages:** Skip empty strings (`if p.page_content.strip()`) before passing pages to `.batch()`.
3. **Cap concurrency & add retries:** Use `.with_retry()` and `max_concurrency` on `.batch()`:
   ```python
   summarise = (prompt | llm | StrOutputParser()).with_retry(stop_after_attempt=4)

   summaries = summarise.batch(
       [{"text": p.page_content} for p in pdf_pages if p.page_content.strip()],
       config={"max_concurrency": 2},
   )
   ```
## Modern Summarization Workflows (LCEL Approach)

In modern LangChain, the legacy `load_summarize_chain` wrapper is replaced with explicit **LCEL (LangChain Expression Language)** pipelines (`prompt | llm | parser`), tailored to the size and structure of each data source.

### 1. Web Page → "Stuff" Method
* **How it works:** All extracted web elements are joined into a single text block and passed into one prompt for a single LLM call.
* **Why use it:** A standard web article easily fits within a single context window, making one pass faster, cheaper, and better at preserving context across sections.

### 2. PDF → "Map-Reduce" Method
* **How it works:**
  1. **Map Stage:** Each non-empty PDF page is summarized independently in parallel (using concurrency limits and retries to avoid rate-limit errors).
  2. **Reduce Stage:** All individual page summaries are combined and sent to a second prompt to generate one cohesive final summary *(skipped if the PDF is only 1 page)*.
* **Why use it:** Multi-page PDFs can exceed token limits or lose detail in a single prompt, so compressing each page first scales reliably to documents of any length.
