from pypdf import PdfReader
from langchain_core.documents import Document
from langchain_unstructured import UnstructuredLoader
from chains import summarise_chain

def summarize_docs():
    # Fast, lightweight PDF loading (no unstructured_inference needed)
    reader = PdfReader("data/LangChain Overview.pdf")
    pdf_pages = [
        Document(page_content=page.extract_text() or "", metadata={"source": "data/LangChain Overview.pdf", "page": i})
        for i, page in enumerate(reader.pages)
    ]

    # 2. Load web elements (defaults to mode="elements")
    web_docs = UnstructuredLoader(web_url="https://www.ibm.com/think/topics/ai-hallucinations").load()

    # 3. Use mode="single" so the text file stays as 1 Document (like TextLoader)
    text_docs = UnstructuredLoader("data/ai_agent_and_ai_hierarchy.txt", mode="single").load()

    print("Web Details========>:\n",len(web_docs), web_docs[0].metadata)
    print("PDF Details========>:\n",len(pdf_pages), pdf_pages[0].metadata)
    print("Text Details========>:\n",len(text_docs), text_docs[0].metadata)
    print("************************************************************************************")
    summarise_chain(web_docs, pdf_pages, text_docs)

def load_all():
    # Load all documents from various sources
    reader = PdfReader("data/LangChain Overview.pdf")
    pdf_pages = [
        Document(page_content=page.extract_text() or "", metadata={"source": "data/LangChain Overview.pdf", "page": i})
        for i, page in enumerate(reader.pages)
    ]
    web_docs = UnstructuredLoader(web_url="https://www.ibm.com/think/topics/ai-hallucinations").load()
    text_docs = UnstructuredLoader("data/ai_agent_and_ai_hierarchy.txt", mode="single").load()

    return pdf_pages + web_docs + text_docs    