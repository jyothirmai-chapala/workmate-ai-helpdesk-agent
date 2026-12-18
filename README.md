# WorkMate AI Helpdesk Agent

An AI-powered HR and IT helpdesk assistant with policy-grounded answers, employee-specific data access, security guardrails, and a voice-enabled interface.

## Project status

Initial repository setup. Implementation and verification status will be updated as features are added and tested.

## Planned components

- FastAPI backend for chat and voice requests
- Retrieval-augmented generation (RAG) over synthetic HR/IT policy documents
- PostgreSQL-backed employee records accessed through an MCP server
- Prompt-injection checks, PII redaction, and HR/IT scope enforcement
- React chat interface with browser speech recognition and speech synthesis
- Automated tests covering normal, adversarial, and unanswerable questions
- Docker Compose and `.env.example` for local setup

## Safety and data

The project uses synthetic demonstration policies and employee records only. Do not add real employee information or production credentials.
