# DAY 12 (01/01/27) – Introduction and All You Need to Know About n8n 
# n8n 4-Node Workflow: Wikipedia Summary to StudyBuddy Bullets

**Flow:** `Manual Trigger` → `HTTP Request` → `Edit Fields (Set)` → `Basic LLM Chain` (with `Google Gemini` or `Groq` Chat Model)

---

## 1. Manual Trigger
* Starts the workflow on demand when you click **Execute workflow**.

## 2. HTTP Request
* **Method:** `GET`
* **URL:** `https://en.wikipedia.org/api/rest_v1/page/summary/Photosynthesis`
* **Send Headers:** `ON` (Using Fields Below)
  * **Name:** `User-Agent`
  * **Value:** `StudyBuddy-n8n/1.0 (contact@example.com)`
  * *(Fixes the Wikipedia `403 Forbidden` error.)*
* Click **Execute step** and verify the JSON output contains `title` and `extract`.
  * *Fallback API if blocked/missing `extract`:* `https://dummyjson.com/posts/1` (uses `title` and `body`).

## 3. Edit Fields (Set)
* **Mode:** `Manual Mapping`
* **Fields to Set:**
  * `title` (String, Expression): `{{ $json.title }}`
  * `extract` (String, Expression): `{{ $json.extract }}`
* **Include Other Input Fields:** `OFF` (drops all extra metadata)
* Click **Execute step** to confirm only `title` and `extract` pass forward.

## 4. Basic LLM Chain
* **Source for Prompt (User Message):** `Define below`
* **Prompt (User Message):** *(Expression mode)*
  ```text
  Topic: {{ $json.title }}
  Summary: {{ $json.extract }}

  Turn this into exactly 3 StudyBuddy bullet points for quick revision. Keep each bullet concise and factual.