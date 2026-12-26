# DAY 6 (26/12/26) – A Chatbot That Remembers


**Stateless LLM chatbot using LangChain Core with client-side sliding-window memory management**.

## Core Underlying Technologies

- **LangChain Core (`langchain_core`):** Acts as an abstraction layer that standardizes communication across different LLM providers (local or cloud). It uses structured message schemas (`SystemMessage`, `HumanMessage`, `AIMessage`) that are serialized into special role-based control tokens (e.g., `<|system|>`, `<|user|>`, `<|assistant|>`) so the model distinguishes instructions from conversation turns.

- **Stateless Inference & Client-Side State:** Neural network inference servers retain zero memory between API calls. Conversational continuity is simulated at the application layer by storing turns in local RAM and replaying the accumulated message sequence back to the model on every request, allowing its self-attention mechanism to reference prior context.

- **Sliding-Window Buffer Truncation (FIFO):** Because LLMs have fixed context-window limits and per-token compute costs, the memory buffer permanently pins the `SystemMessage` at the start while applying First-In, First-Out (FIFO) eviction to drop older turns once the 4-message window is exceeded.

- **Deterministic Decoding (Temperature `0`):** Controls the model's token-sampling probability distribution by disabling randomness (greedy decoding), ensuring the LLM consistently picks the highest-probability next token for focused, repeatable answers.

