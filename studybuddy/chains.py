from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import llm
from schemas import FlashcardSet 

llm = llm.get_llm("external", 0.0)

# First chain: prompt | model | parser
explain = ChatPromptTemplate.from_messages([
    ("system", "You explain topics to a {level} learner in under 120 words."),
    ("human", "Explain {topic}."),
])
explain_chain = explain | llm | StrOutputParser()
#print(explain_chain.invoke({"level": "College", "topic": "Iceland"}))

# Step 2 of the workflow: explanation -> revision points

points = ChatPromptTemplate.from_template(
    "Turn this into 3 short revision bullet points:\n\n{text}"
)
study_chain = explain_chain | (lambda text: {"text": text}) | points | llm | StrOutputParser()


'''
topics = [{"level": "School", "topic": t} for t in ["Solar Eclipse", "Snow", "Mt.Everest"]]
for result in study_chain.batch(topics):
        print(result, "\n---")

#day 5
card_maker = llm.with_structured_output(FlashcardSet)
result = card_maker.invoke("Make 5 beginner flashcards about SQL Rank Functions.")
print("Topic==>",result.topic)
for card in result.cards:
    print("Q:", card.question)
    print("A:", card.answer, "\n")
    '''

#day8
def summarise_chain(web_docs, pdf_pages, text_docs):
    parser = StrOutputParser()

    # ==========================================================
    # 1. WEB PAGE -> STUFF METHOD (1 combined prompt -> 1 call)
    # ==========================================================
    stuff_prompt = ChatPromptTemplate.from_template(
        "Summarise this web article for a beginner in 5 bullets:\n\n{text}"
    )
    stuff_chain = (stuff_prompt | llm | parser).with_retry(stop_after_attempt=4)

    full_web_text = "\n\n".join(doc.page_content for doc in web_docs)
    web_summary = stuff_chain.invoke({"text": full_web_text[:8000]})
    print("Web doc summary (Stuff)========>:\n", web_summary)

    # ==========================================================
    # 2. PDF -> MAP-REDUCE METHOD (Map pages -> Reduce to final)
    # ==========================================================
    # Step A (Map): Summarise each non-empty page independently
    map_prompt = ChatPromptTemplate.from_template(
        "Summarise the key points from this PDF page in 3 bullets:\n\n{text}"
    )
    map_chain = (map_prompt | llm | parser).with_retry(stop_after_attempt=4)

    valid_pages = [{"text": p.page_content} for p in pdf_pages if p.page_content.strip()]
    page_summaries = map_chain.batch(valid_pages, config={"max_concurrency": 2})

    # Step B (Reduce): Combine all page summaries into one final summary
    reduce_prompt = ChatPromptTemplate.from_template(
        "Combine these page summaries into a single cohesive 5-bullet summary for a beginner:\n\n{summaries}"
    )
    reduce_chain = (reduce_prompt | llm | parser).with_retry(stop_after_attempt=4)

    final_pdf_summary = reduce_chain.invoke({"summaries": "\n\n".join(page_summaries)})
    print("\nPDF final summary (Map-Reduce)=======>:\n", final_pdf_summary)

    # ==========================================================
    # 3. TEXT FILE -> STUFF METHOD (1 combined prompt -> 1 call)
    # ==========================================================
    full_text = "\n\n".join(doc.page_content for doc in text_docs)
    text_summary = stuff_chain.invoke({"text": full_text[:8000]})
    print("\nText file summary (Stuff)=======>:\n", text_summary)