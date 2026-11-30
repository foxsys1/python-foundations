# Assignment 1: Webhook Ingestion & Pydantic Validation

## Objective
Build a robust Python FastAPI service that receives webhook payloads, validates them using Pydantic, handles errors, and prevents duplicate processing.

## Instructions
1. Open VS Code and navigate to `/home/jackson/ai-server/hermes-workspace/learning/module1/` (inside your container: `/workspace/learning/module1/`).
2. Complete the code in `main.py` and `models.py`.
3. Run the test suite via terminal: `pytest test_assignment.py -v`

## Acceptance Criteria
- FastAPI server runs locally on port 8000.
- Incoming POST requests to `/webhook` validate data using Pydantic.
- Invalid payloads return HTTP 422 with clear error messages.
- Duplicate request IDs return HTTP 409 Conflict.
