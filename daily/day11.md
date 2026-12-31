# DAY 11 (31/12/26) – Build a RAG Chatbot With Sources
# RAG (Retrieval-Augmented Generation) Notes

## Closed-Book vs. Open-Book
* **Closed-book (Plain LLM):** Answers strictly from pre-trained memory; cannot see your private or updated notes.
* **Open-book (RAG):** Lets the model look up and read relevant excerpts from your notes before answering.

## RAG in Three Steps
1. **Retrieve:** Search your knowledge base and pull the most relevant text chunks.
2. **Augment:** Inject those retrieved chunks into the prompt alongside the user's question.
3. **Generate:** Have the LLM produce an answer using that enriched prompt.

## Grounding
* Instruct the model explicitly to answer **only** from the provided context.
* Keeps responses faithful to your notes and reduces made-up facts (hallucinations).

## Showing Sources
* Include metadata like the **file name** and **page number** with each answer.
* Allows the learner to verify the claim and read further in the original material.

## Handling Gaps ("I Don't Know")
* Instruct the model to say **"I don't know"** when the retrieved notes do not contain the answer.
* Prevents the LLM from falling back on guesses or outdated outside knowledge.