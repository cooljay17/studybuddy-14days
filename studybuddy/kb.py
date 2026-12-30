import numpy as np
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from loaders import load_all


def split_docs(docs):
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    return splitter.split_documents(docs)


def get_embeddings():
    return HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")


def cosine(x, y):
    denom = np.linalg.norm(x) * np.linalg.norm(y)
    return 0.0 if denom == 0 else float(np.dot(x, y) / denom)


def build_index():
    embeddings = get_embeddings()
    store = Chroma(
        collection_name="studybuddy",
        embedding_function=embeddings,
        persist_directory="./chroma_db",
    )

    existing = store.get(limit=1)
    if not existing.get("ids"):
        docs = split_docs(load_all())
        if docs:
            store.add_documents(docs)

    results = store.similarity_search("How are LLMs trained?", k=3)
    for doc in results:
        print(
            doc.metadata.get("source"),
            "page",
            doc.metadata.get("page"),
            "->",
            doc.page_content[:120],
        )

    retriever = store.as_retriever(search_kwargs={"k": 4})
    diverse = store.as_retriever(search_type="mmr", search_kwargs={"k": 4})
    return store, retriever, diverse


if __name__ == "__main__":
    build_index()