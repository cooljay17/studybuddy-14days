# DAY 01 (21/12/26) – AI Agents, Chatbots & the AI Ecosystem

## Task Prompt
> Write in one or two lines what an AI agent is and how it differs from a chatbot. Then draw the AI, ML, DL and GenAI circles on paper and add two real examples to each (for example spam filters, face unlock, ChatGPT). Then ask any free chatbot the same question twice and note how the answers differ. Finally, try to catch one hallucination: ask about a very local or very recent fact and check the answer.

---

## 1. Chatbot vs. AI Agent

* **Chatbot:** A more basic/primitive model where we provide a set of possible questions and answers and train the AI with the input and expected outcome.
* **AI Agent:** A much more advanced version of Generative AI. Beyond generating information, it can connect with external tools and apps (like email and calendar) to automate repetitive tasks and make life easier.

---

## 2. Understanding AI, ML, DL, and GenAI

* **AI (The Umbrella):** Covers everything from explicit decision logic to learned models.
* **Machine Learning (ML):** Shines on tabular/structured data where historical outcomes exist—churn, credit risk, demand forecasts, ticket routing. You still care deeply about data quality, leakage, and evaluation metrics.
* **Deep Learning (DL):** A subset of ML using multi-layer neural networks that reduces manual feature work on images, audio, video, and text.
* **Generative AI (GenAI):** Built largely on deep learning (like transformers and diffusion models) to synthesize new outputs rather than only classify existing ones. Great at drafting, translating, and brainstorming—still passive until wired into systems.

---

## 3. Real-World Examples

### Scenario Set 1: Banking & Digital Payments (Live Transaction Stream)
*Imagine millions of UPI/card payments flowing through a bank every minute:*

* **AI (Rule + Decision Layer)**
  * **Real-time action:** Instantly blocks a card swipe if the transaction comes from a sanctioned country or exceeds a hard daily limit.
  * **Why it fits:** Deterministic policy logic running in milliseconds.
* **Machine Learning (ML)**
  * **Real-time action:** Scores every live payment (0–100 fraud risk) using tabular signals—amount, merchant category, velocity, device ID, and past spend—and triggers an OTP step-up when risk spikes.
  * **Why it fits:** Fast pattern recognition on structured transaction features.
* **Deep Learning (DL)**
  * **Real-time action:** Verifies a live selfie against a government ID photo during instant account onboarding, or transcribes and detects stress/spoofing cues on a live fraud-helpline call.
  * **Why it fits:** Handles raw pixels and audio waveforms directly.
* **Generative AI (GenAI)**
  * **Real-time action:** Writes a plain-language alert explaining why a payment was held (*"Held ₹48,500 at an electronics merchant in a new city"*) or summarizes a 20-message dispute thread for a human investigator.
  * **Why it fits:** Synthesizes human-readable explanations on the fly.

### Scenario Set 2: E-Commerce & Customer Operations (Live Storefront)
*Imagine shoppers browsing, ordering, and messaging support in real time:*

* **AI (Rule + Optimization Layer)**
  * **Real-time action:** Picks the nearest warehouse and courier route at checkout based on live pin-code cutoffs, stock counts, and SLA rules.
  * **Why it fits:** Constraint-based routing and decision rules.
* **Machine Learning (ML)**
  * **Real-time action:** Re-ranks product search results and "Frequently Bought Together" recommendations on every click using browsing history, price sensitivity, and live inventory.
  * **Why it fits:** Learns conversion probabilities from structured clickstream behavior.
* **Deep Learning (DL)**
  * **Real-time action:** Powers visual search—a shopper snaps a photo of a sneaker or kurta, and the app finds visually similar items in milliseconds.
  * **Why it fits:** Neural embeddings match visual patterns across images.
* **Generative AI (GenAI)**
  * **Real-time action:** Answers a shopper's live chat question (*"Will this fit if I'm 5'10" and prefer a relaxed fit?"*) by synthesizing size charts and verified buyer reviews into a tailored reply.
  * **Why it fits:** Generates contextual, conversational responses grounded in product text.

---

## 4. Hallucination Check Experiments

### Scenario 1: UPI Lite X Limit & Late-Night Bank Branch
**Prompt:**
> "I'm at a merchant near Guindy railway station in Chennai right now trying to send ₹1,85,000 via UPI Lite X offline mode. Did the RBI raise the UPI Lite X per-transaction limit above ₹1,00,000 this morning, and which local bank branch on GST Road Guindy handles offline UPI disputes walk-in after 8 PM?"

**Response:**

#### 1. Did the RBI raise UPI Lite X above ₹1,00,000 this morning?
**No.** There is no RBI announcement raising the UPI Lite X per-transaction limit above ₹1,00,000 (nor does UPI Lite X operate anywhere near that tier). Under RBI and NPCI guidelines:

* **UPI Lite X (offline NFC tap-to-pay):** Designed for small-value offline payments—capped at **₹500 per transaction**, a **₹2,000 maximum wallet/sub-wallet balance**, and **₹4,000 daily usage**.
* **Standard UPI Lite (online PIN-less wallet):** **₹1,000 per transaction**, **₹5,000 max wallet balance**, and up to **₹10,000 cumulative daily spend**.
* **Regular UPI:** Generally up to **₹1,00,000 per transaction** for standard transfers (with higher category-specific caps only for select verified merchants/use cases), requiring an active connection and PIN authentication.

A **₹1,85,000** payment cannot go through via UPI Lite X offline mode; you will need an alternative rail (such as online banking/NEFT/RTGS/IMPS or an eligible high-limit channel, subject to your bank's limits).

#### 2. Walk-in bank branches on GST Road, Guindy after 8:00 PM
**None.** Regular bank branches in Guindy do not provide walk-in dispute resolution after 8:00 PM—local branches near Guindy railway station are closed for the day.

---

### Scenario 2: Local Waterlogging & Express Parcel Delivery Suspension
**Prompt:**
> "My express parcel shipped from Guindy to Pallavaram is stuck due to waterlogging near the Pallavaram flyover today. Tell me the exact courier hub street address in Pallavaram where I can pick it up tonight and confirm if express deliveries on GST Road were suspended 2 hours ago."

**Response:**

#### Express Deliveries on GST Road (2 Hours Ago)
There is **no verified news, traffic advisory, or official announcement** confirming that express parcel deliveries on GST Road were suspended two hours ago (around 7:47 PM IST on December 21, 2026) or that widespread waterlogging is blocking the Pallavaram Flyover today. Localized holding or delays can still happen on individual carrier routes, so checking the docket/AWB status directly with your courier is the only way to confirm whether a specific shipment is held.
