import numpy as np
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from loaders import load_all

splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
chunks = splitter.split_documents(load_all())
print(len(chunks), "chunks. First one:", chunks[0].page_content[:200])

emb = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
a, b, c = emb.embed_documents(["I love dogs", "Puppies are great", "Tax filing deadline"])

def cosine(x, y):
    return np.dot(x, y) / (np.linalg.norm(x) * np.linalg.norm(y))

print(cosine(a, b), cosine(a, c))   # the first pair should score higher