# Architecture Notes

## Principle

The system is intentionally simple: start with deterministic routing, add tools, then allow LLM agents to operate inside clear boundaries.

## Pipeline

1. Receive ticket payload.
2. Triage Agent classifies the case and chooses `RESOLVE_HERE` or `ESCALATE`.
3. Resolution Agent searches the knowledge base and drafts a response.
4. Review Agent approves or rejects the response.
5. Escalation Agent prepares a human-ready briefing whenever risk is high or confidence is low.

## Agent anatomy

- Identity: agent role, goal and backstory live in code.
- Memory: the knowledge base persists in `data/knowledge_base.json`.
- Context: each step receives the previous step's output.
- Action: tools execute search and simulated email behavior.
- Orchestration: `main.py` and `demo.py` decide flow and routing.

## Why not only a chatbot

A normal chatbot answers one prompt at a time. This workflow decomposes the job into accountable roles, each with a specific output contract.

That makes it easier to inspect:

- why the ticket was escalated;
- which source supported the answer;
- what the reviewer accepted or rejected;
- what the human specialist should do next.

## Technical tradeoffs

- JSON search is enough for the mockup, but production should use retrieval with ranking and source IDs.
- CrewAI demonstrates agent structure, while `demo.py` keeps the project runnable without paid API setup.
- Critical incidents are routed conservatively because false automation is more expensive than human review.

## Production implementation

The repository now includes a production-style Python backend under `backend/`.

- `backend/app.py`: FastAPI entrypoint.
- `backend/orchestrator.py`: owns the agent execution order.
- `backend/agents.py`: deterministic versions of the triage, resolution, review and escalation agents.
- `backend/storage.py`: in-memory trace store that can be replaced by Supabase/Postgres.
- `database/supabase_schema.sql`: proposed schema for tickets, traces, sources and operators.
- `evals/run_evals.py`: golden set runner for routing behavior.

In a real Zaigo engagement, I would keep the browser console as the stakeholder-facing operating layer and run the agents behind an API. The frontend should not own the business logic. It should display queue health, traces, approvals and escalation outputs coming from the backend.

## Hosting model

- Frontend: Vercel, Netlify or GitHub Pages.
- Backend: Render, Railway, Fly.io, AWS ECS/Lambda or Cloud Run.
- Database/auth/realtime: Supabase.
- Model provider: OpenAI or Anthropic.
- Integrations: Zendesk, Intercom, HubSpot, Salesforce, SendGrid or customer-specific APIs.
