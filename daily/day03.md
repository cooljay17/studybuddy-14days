# DAY 3 (23/12/26) – Open and Closed Models: Groq, Ollama and the LangChain Ecosystem

**Open models (often called open-weight models) publish their underlying architecture and trained parameters for anyone to download and run locally, whereas closed models (proprietary models) keep their code and weights private and can only be accessed through a company's paid API or web interface.**

# Ollama

Ollama is a lightweight, open-source tool that lets you download and run Large Language Models (LLMs) directly on your own computer. Instead of sending your data to an external server over the internet, Ollama handles all the complex setup, model weights, and hardware acceleration locally on your machine.

## Key Advantages of Ollama

- **Complete Data Privacy:** Because everything runs locally on your CPU or GPU, your prompts, documents, and code never leave your machine.
- **Zero API Costs:** Once you download a model (like Llama 3.2 or Mistral), running it is completely free with no token limits or monthly bills.
- **Offline Capability:** You can build and test AI applications without an active internet connection.
- **Simple Management:** It acts like Docker for AI models—pulling, running, or switching between open-source models takes a single terminal command.

## How Ollama Differs from Groq

While both allow you to run open-source models (like Meta's Llama), they operate on completely opposite architectures:

| Feature | Ollama | Groq |
|---|---|---|
| **Where it runs** | Locally on your own laptop/PC hardware. | In the cloud on Groq’s specialized data center servers. |
| **Hardware used** | Your computer's CPU, RAM, or consumer GPU. | Custom LPU (Language Processing Unit) chips designed for AI. |
| **Speed** | Moderate (depends heavily on how fast your PC is). | Ultra-fast (generates hundreds of tokens per second). |
| **Cost** | Free (uses your own electricity and hardware). | Pay-per-token API (with a generous free tier for developers). |
| **Privacy & Internet** | 100% private; works completely offline. | Requires internet; data is sent to Groq’s cloud servers. |

---

# ChatOllama

ChatOllama is the official LangChain wrapper class used to connect your Python application to chat models running locally via Ollama.

Part of the `langchain-ollama` package, it translates standard LangChain prompts and message formats into requests sent to your local Ollama background server ([http://localhost:11434](http://localhost:11434)).

## Key Features

- **Standardized Interface:** It uses the exact same methods (`.invoke()`, `.stream()`, `.batch()`) as cloud wrappers like ChatOpenAI or ChatGroq, making it easy to switch models without rewriting your app logic.
- **Role-Based Messaging:** It natively handles structured conversation roles (`SystemMessage`, `HumanMessage`, `AIMessage`) rather than just raw text strings.
- **Advanced Capabilities:** It supports modern LLM features locally, including tool/function calling (for building AI agents), structured outputs (forcing JSON/Pydantic responses), and multimodal inputs (passing images to vision models like Llama 3.2 Vision).

