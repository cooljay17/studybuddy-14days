from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from llm import get_llm
from kb import get_retriever

retriever = get_retriever()

rag_prompt = ChatPromptTemplate.from_messages([
    ("system",
     "Answer only from the context below. If the answer is not in it, "
     "say \"I don't know from these notes.\" End with the sources you used.\n\n"
     "Context:\n{context}"),
    ("human", "{question}"),
])

def format_docs(docs):
    return "\n\n".join(
        f"[{d.metadata.get('source')} p.{d.metadata.get('page', '-')}]\n{d.page_content}"
        for d in docs
    )

def rag_chain():
    return (
        {"context": retriever | format_docs, "question": RunnablePassthrough()}
        | rag_prompt | get_llm("external",0) | StrOutputParser()
    )

rag=rag_chain()
print(rag.invoke("What is a Hallucination?"))