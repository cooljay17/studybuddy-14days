# DAY 4 (24/12/26) – Prompt Templates and Your First Chain



## 1. Prompt Templates

A **Prompt Template** is a reusable string or message structure with placeholders (variables) that you inject dynamically at runtime instead of hardcoding prompts.

- **Why use it:** Separates your prompt instructions from user data and prevents messy string concatenation.

---

## 2. LCEL (LangChain Expression Language)

**LCEL** uses the Unix-style pipe operator (`|`) to connect separate components into a single, runnable pipeline where the output of one step automatically becomes the input of the next.

- **Why use it:** Keeps code clean and automatically gives your chain built-in support for streaming, async execution, and batching.

---

## 3. Output Parsers

Models return complex `AIMessage` objects packed with metadata (token counts, response IDs, model names). An **Output Parser** extracts and formats only the content you need.

- **Why use it:** `StrOutputParser` strips away metadata and gives you a clean Python string; other parsers can force the output into JSON or Pydantic objects.

---

## 4. Workflows vs. Agents

- **Workflows:** You hardcode the exact sequence of steps in Python (e.g., *Step 1: Summarize text \\(\rightarrow \\) Step 2: Translate summary*). They are predictable, fast, and reliable.
- **Agents:** You give the LLM a goal and a set of tools, and the model decides which steps to take, in what order, and when to stop.
- **Rule of thumb:** Always start with a **workflow**. Only move to an agent when the path cannot be predicted ahead of time.

---

## 5. Batch Processing with `.batch()`

Instead of writing a `for` loop to call `.invoke()` one item at a time, **`.batch()`** sends a list of inputs through your chain concurrently.

- **Why use it:** Significantly speeds up bulk tasks (like classifying 50 customer reviews or summarizing multiple rows) by processing requests in parallel where supported.

