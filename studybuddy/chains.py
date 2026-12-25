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
print(explain_chain.invoke({"level": "College", "topic": "Iceland"}))

# Step 2 of the workflow: explanation -> revision points

points = ChatPromptTemplate.from_template(
    "Turn this into 3 short revision bullet points:\n\n{text}"
)
study_chain = explain_chain | (lambda text: {"text": text}) | points | llm | StrOutputParser()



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