# WorkMate AI Helpdesk Agent

Workplace support assistant for synthetic HR and IT policies, with employee leave lookup through PostgreSQL/MCP, safety checks, and a React chat/voice UI.

## Features included in source

- FastAPI `POST /chat` endpoint and health check.
- Local FAISS retrieval over synthetic HR/IT policy Markdown files (MiniLM embeddings).
- Optional Gemini generation grounded in retrieved passages; without a Gemini key, the API returns retrieved policy text.
- MCP stdio server exposing a parameterized PostgreSQL leave-balance lookup.
- Basic prompt-injection phrase checks, out-of-scope checks, and PII redaction for common email, phone, and 12-digit ID patterns.
- React chat UI with browser speech recognition and speech synthesis. Voice requests use the same guarded `/chat` endpoint.
- PostgreSQL schema and synthetic sample employees.

## Architecture

```text
React chat / browser speech -> FastAPI -> input guardrails
                                      -> policy RAG (FAISS + MiniLM) -> optional Gemini
                                      -> MCP client -> MCP server -> PostgreSQL
                                      -> output PII redaction -> React UI
```

## Run locally

Requirements: Python 3.11+, Node.js 20+, PostgreSQL 16+.

1. Copy environment settings: `cp .env.example .env`.
2. Initialize PostgreSQL with `database/init.sql` (Docker Compose does this automatically).
3. Backend:

   ```bash
   cd backend
   python -m venv .venv
   # Windows: .venv\Scripts\activate
   # macOS/Linux: source .venv/bin/activate
   pip install -r requirements.txt
   # PowerShell: $env:PYTHONPATH="."; CMD: set PYTHONPATH=.
   uvicorn app.main:app --reload --port 8000
   ```

   Set `DATABASE_URL` for your local PostgreSQL. Add `GEMINI_API_KEY` to the root `.env` if using Gemini generation.

4. Frontend in another terminal: `cd frontend && npm install && npm run dev`.
5. Open http://localhost:5173. API docs: http://localhost:8000/docs.

### Docker Compose

From the repository root, copy `.env.example` to `.env`, then run `docker compose up --build`. PostgreSQL is initialized with synthetic E102, E103, and E104 records.

## Example API calls

```bash
curl -X POST http://localhost:8000/chat -H "Content-Type: application/json" -d '{"message":"How do I request annual leave?"}'
curl -X POST http://localhost:8000/chat -H "Content-Type: application/json" -d '{"message":"What is my leave balance?","employee_id":"E102"}'
```

## Tests

From `backend/`: `pip install -r requirements.txt && pytest -q`.

The unit tests cover normal HR/IT input, two prompt-injection patterns, out-of-scope input, empty input, PII redaction, and an unanswerable retrieval query. These tests have been authored but not run in this repository environment. Database/MCP, Gemini, browser voice, and Docker end-to-end behavior also require local verification.

## Voice demo

In a supported browser (Chrome recommended), click the microphone and speak a policy question. Browser speech recognition transcribes it and sends it to the same `/chat` endpoint; browser speech synthesis reads the answer. Browser support and secure-context requirements apply.

## Security limitations

- All policy text and employee records are synthetic.
- Phrase-based prompt-injection detection is a demonstration, not a robust production defense.
- PII redaction is pattern-based and not comprehensive DLP.
- The demo employee ID is supplied by the UI and is not authenticated. Production requires identity verification and server-side authorization.
- Do not enter real employee information, passwords, OTPs, or production secrets.
- Ticket creation and monday.com integration are not implemented.

## Verification status

Implemented in source: API, policy corpus, FAISS retriever, optional Gemini grounding, MCP tool, PostgreSQL initialization SQL, basic guardrails, PII redaction, React chat/voice UI, and unit tests.

Not independently verified here: dependency installation, test results, live PostgreSQL/MCP round trip, Gemini answer quality, browser microphone/speaker, and Docker Compose startup. No passing test count or completed voice-demo result is claimed.
