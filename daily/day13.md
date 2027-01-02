# DAY 13 (02/01/27) – Building Your First AI Agent in n8n 
# StudyBuddy AI Agent Workflow (n8n)

A beginner-friendly **n8n** workflow that creates an AI study assistant (**StudyBuddy**) powered by an LLM, short-term conversation memory, and external tools for factual lookup and arithmetic.

---

## Architecture Overview

```text
[Chat Trigger] ──► [AI Agent]
                      ├── Chat Model: Google Gemini or Groq
                      ├── Memory: Simple Memory (Context Window Length: 5)
                      └── Tools:
                            ├── Wikipedia
                            └── Calculator (or HTTP Request Tool)
```

| Component | Node Type | Purpose |
| :--- | :--- | :--- |
| **Trigger** | `Chat Trigger` | Receives messages from n8n's built-in **Open Chat** interface. |
| **Orchestrator** | `AI Agent` | Manages reasoning, applies the system prompt, tracks memory, and invokes tools. |
| **LLM** | `Google Gemini Chat Model` / `Groq Chat Model` | Generates responses and decides when to call tools (requires function/tool-calling support). |
| **Memory** | `Simple Memory` | Retains the last **5** messages so the agent remembers earlier turns in the same session. |
| **Tool 1** | `Wikipedia` | Retrieves background facts and historical dates. |
| **Tool 2** | `Calculator` | Performs exact arithmetic instead of letting the LLM guess. |

---

## Setup Instructions

### 1. Create the Workflow & Trigger
1. Open n8n and create a **blank workflow**.
2. Add a **Chat Trigger** node.
3. Keep **Make Chat Publicly Available** set to **Off** while testing locally.

### 2. Configure the AI Agent Node
1. Add an **AI Agent** node and connect **Chat Trigger** to its main input.
2. Leave the default prompt input linked to `chatInput`.
3. Navigate to **Options → System Message** and paste the following instructions:

```text
You are StudyBuddy, a friendly AI study assistant for beginners.
Rules:
1. Use the Wikipedia tool whenever you need background facts or dates.
2. Always use the Calculator tool for arithmetic instead of guessing.
3. Keep explanations clear, beginner-friendly and under 150 words.
4. End every explanation with one short check-your-understanding question.
```

### 3. Attach Sub-Nodes
Connect the following sub-nodes to the bottom/left ports of the **AI Agent** node:

- **Chat Model:** Attach **Google Gemini Chat Model** or **Groq Chat Model** with valid API credentials. Choose a model that supports tool calling.
- **Memory:** Attach **Simple Memory** and set **Context Window Length** to `5`. Ensure the session ID stays tied to the chat session.
- **Tools:** Attach at least two tools:
  - **Wikipedia**
  - **Calculator** *(optional alternative: HTTP Request Tool for custom API calls)*

---

## Testing & Verification

Open the built-in **Open Chat** panel in n8n and run the following 4-turn script sequentially:

| Turn | User Message | What It Tests | Expected Execution Log Behavior |
| :---: | :--- | :--- | :--- |
| **1** | `Hi! Today I am studying attention mechanisms.` | Baseline input & memory write | `Chat Trigger → AI Agent` (writes to **Simple Memory**; no tools called). |
| **2** | `Who introduced the Transformer paper and when?` | Factual lookup | **Wikipedia** sub-node executes with query and returns article summary. |
| **3** | `If an attention matrix is 512 by 512, how many cells is that?` | Exact arithmetic | **Calculator** sub-node executes (`512 * 512`) and returns `262144`. |
| **4** | `What topic did I say I am studying today?` | Short-term recall | Agent references *attention mechanisms* from **Simple Memory** without calling tools. |

### How to Inspect the Execution Log
1. Open the **Executions** tab in n8n (or click into the run badges on the canvas).
2. Review each turn's node inputs/outputs to verify:
   - **Turn 2** shows a completed `Wikipedia` tool call.
   - **Turn 3** shows a completed `Calculator` tool call returning `262144`.
   - **Turn 4** reads from `Simple Memory` and recalls the Turn 1 topic.

---

## Troubleshooting

- **Agent skips tools:** Some smaller or hosted models ignore tool rules unless tool descriptions are explicit. Try switching to another Gemini or Groq model with stronger tool-calling support.
- **Forgets Turn 1 in Turn 4:** Verify that all four turns share the same chat session ID and that **Simple Memory** is connected properly with a context window length of `5`.
- **Length or formatting drift:** If responses exceed 150 words or omit the follow-up question, lower the model **temperature** or make the system prompt constraints stricter.
- **Production note:** **Simple Memory** is intended for local/single-process testing. Do not rely on it for active production deployments running in **queue mode** (use a persistent memory store instead).