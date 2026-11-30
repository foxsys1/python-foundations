# Applied AI Automation & Backend Curriculum (Go, Python & n8n)

This structured curriculum takes you from core Python/Go backend fundamentals to production-ready AI automation and agentic workflows. Every module includes conceptual lessons, syntax guides, and a hands-on VS Code assignment with automated tests.

---

## Module 0: First Principles (start here)
* **Focus:** What a program is, variables, types, dicts, JSON, functions, files - before any framework.
* **Concepts:** top-to-bottom execution, labeled boxes, text vs numbers, dict = labeled drawer, JSON = dict-shaped text, function = named machine.
* **Assignment 0:** `exercises.py` with 4 TODOs, checked by `python3 check.py` (prints PASS/FAIL).

## Module 1: Python Backend Fundamentals & Robust Webhooks
* **Focus:** Python type hinting, Pydantic data validation, FastAPI, and robust request handling.
* **Concepts:** 
  - HTTP POST, JSON payloads, and headers.
  - Exception handling, try/except blocks, and exponential backoff.
  - Pydantic models for strict input validation.
* **Assignment 1:** Build a Python FastAPI service that ingests a simulated webhook lead, validates its schema with Pydantic, handles errors gracefully, and returns a structured JSON response.

---

## Module 2: n8n Workflow Automation & API Integration
* **Focus:** Visual orchestration combined with custom webhook endpoints.
* **Concepts:**
  - Connecting CRMs, Google Sheets, and Telegram bots via HTTP Request nodes.
  - Handling pagination, rate limits, and duplicate event prevention.
  - Error workflow triggers and fallback routing.
* **Assignment 2:** Create an automated workflow JSON pattern that processes incoming leads, checks against a local database/JSON store, and sends a Telegram notification alert.

---

## Module 3: LLM Integration & Structured Outputs
* **Focus:** Calling OpenAI / Anthropic APIs programmatically without hallucination risks.
* **Concepts:**
  - System prompts vs user prompts.
  - Forcing JSON mode and Pydantic structured outputs from LLMs.
  - Temperature, token limits, and cost management.
* **Assignment 3:** Write a Python script that takes unstructured customer inquiries, classifies sentiment and intent using an LLM API, and outputs a validated JSON schema.

---

## Module 4: Agentic Workflows & Human-in-the-Loop Safety
* **Focus:** Building AI agents with tool-calling and approval gates.
* **Concepts:**
  - Tool/Function calling loops.
  - State management and memory.
  - Human approval gates (holding actions until explicit confirmation).
* **Assignment 4:** Build a mini AI agent that drafts a reply to a support ticket, pauses execution, sends a notification with approval buttons, and completes the action only upon confirmation.

---

## Module 5: Portfolio Polish & First Upwork Pitch
* **Focus:** Packaging your work for clients.
* **Concepts:**
  - Writing professional READMEs with setup instructions.
  - Recording 30-second Loom video demos.
  - Crafting async fixed-price proposals.
* **Final Capstone:** Build and deploy a complete end-to-end automation pipeline, record a demo, and prepare your first client proposal template.
