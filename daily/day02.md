# DAY 2 (22/12/26) – Set Up and Make Your First LLM Call 

# LangChain

LangChain is an MIT-licensed, open-source framework (primarily in Python and JavaScript/TypeScript) that provides a single, consistent interface to connect Large Language Models (LLMs) with external data, tools, and multi-step workflows without locking you into one vendor.

## Agent = Model + Harness

LangChain provides `create_agent`, a minimal, highly configurable harness.

The **harness** is everything around the model loop, including:

- Prompt
- Tools
- Middleware that shapes the model's behaviour

### What is an Agent Harness?

In AI, a harness (or agent harness) is the software layer, tooling, and control loop wrapped around a model so that it can reliably execute multi-step tasks instead of just answering prompts.

If the model is the **brain**, the harness is the **body, workspace, and safety system** that lets it act in the real world.

---

# Groq

Groq is an AI infrastructure company best known for building the **Language Processing Unit (LPU)** — a chip architecture designed for fast, low-latency AI inference.

It also operates **GroqCloud**, which runs existing AI models rather than training new ones from scratch.

## Key Features of Groq

### 1. LPU Architecture

Unlike traditional GPUs that rely heavily on off-chip high-bandwidth memory, Groq's LPU emphasizes:

- Compiler-driven, deterministic execution.
- High-speed on-chip SRAM.
- Reduced latency.
- Improved energy efficiency.

### 2. Inference-First Cloud

Developers use GroqCloud to host and serve open-weight or third-party LLMs and AI workloads, such as:

- Chat applications.
- Classification.
- Agentic loops.

It is particularly useful for workloads where **Time to First Token (TTFT)** matters.

---

# AI Inference

AI inference is the stage where a trained AI model takes new, real-world input and produces an output.

Examples include:

- Answering a prompt.
- Translating text.
- Flagging fraudulent transactions.

### Simple Analogy

If training is a student studying textbooks to learn a subject, **inference is that student taking the final exam and applying what they have learned.**

## Training vs. Inference

| Aspect | AI Training | AI Inference |
|---|---|---|
| **Goal** | Teach the model patterns from massive historical datasets. | Apply those learned patterns to live, unseen data. |
| **Frequency** | Done periodically (e.g., once every few months or when updating a model). | Happens continuously — every time a user clicks, types, or sends an API call. |
| **Main Bottleneck** | Raw computing power and massive memory capacity to process huge batches of data. | Latency (how quickly the first word/result appears) and cost per request. |
| **Example** | Feeding billions of web pages into Llama so it learns language and reasoning. | Typing a question into a chatbot and getting a reply in half a second. |

---

# Why Inference Matters in Real-Time Systems

## 1. Speed (Latency)

In live chat, voice assistants, or fraud detection, even a 5-second delay can ruin the user experience.

Inference hardware (like Groq's LPUs) is specifically engineered to:

- Minimize the delay before a response starts (**Time to First Token – TTFT**).
- Generate words rapidly.

## 2. Scale and Cost

While training is a large upfront expense, inference is an ongoing operational cost.

If an application serves millions of users daily, reducing even fractions of a cent and milliseconds from each inference call can make a significant difference.

