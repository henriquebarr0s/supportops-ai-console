# Zaigo Mockup - SaaS Support Multi-Agent System

Mockup of a consulting delivery for a B2B SaaS company that needed to reduce manual support work without losing traceability.

The project simulates a multi-agent system that receives support tickets, classifies severity, searches an approved knowledge base, resolves simple cases, reviews the response and escalates complex cases with a human-ready specialist briefing.

## Why this project exists

This repository was built as a case study for Zaigo's AI Implementation Lead role. It is designed to demonstrate three core abilities:

- translate messy operational pain into a clear technical architecture;
- explain an AI system in executive-friendly language;
- prototype quickly enough that a client could validate the workflow in a live call.

## Scenario

Fictitious client: a B2B SaaS company selling analytics software to middle-market operations teams.

Discovery findings:

- repetitive tickets consumed too much support time;
- critical incidents arrived mixed with simple product questions;
- leadership did not have a consistent decision trail;
- responses varied across support analysts;
- engineering escalations often lacked enough context.

Goal: automate first-line support with a traceable multi-agent workflow.

## Live demo options

### 1. Browser demo, no install

Open `index.html` in a browser.

The demo shows:

- ticket queue;
- triage decision;
- knowledge base lookup;
- resolution or escalation;
- quality review;
- full per-agent trace.
- per-agent demonstration with input, action and output;
- executive review guide that can stay on screen as client-facing material.

### 2. Deterministic CLI demo, no API key

```bash
python demo.py
```

This mode does not use OpenAI or CrewAI. It exists so any reviewer can see the orchestration logic run immediately.

### 3. CrewAI version, optional

```bash
pip install -r requirements.txt
copy .env.example .env
python main.py
```

Fill `OPENAI_API_KEY` in `.env` if you want to run the CrewAI version.

### 4. Production-style Python backend

```bash
pip install -r requirements.txt
uvicorn backend.app:app --reload
```

Open the API docs:

```text
http://127.0.0.1:8000/docs
```

The backend includes a FastAPI service, deterministic agent orchestration, in-memory trace storage and a clear path to Supabase/Postgres.

### 5. Agent evals

```bash
python evals/run_evals.py
```

The eval set checks whether representative tickets are classified and routed correctly.

## Architecture

```mermaid
flowchart LR
    A[Incoming ticket] --> B[Triage Agent]
    B --> C{Decision}
    C -->|Resolve| D[Resolution Agent]
    D --> E[Review Agent]
    E -->|Approved| F[Customer response]
    E -->|Rejected| G[Escalation Agent]
    C -->|Escalate| G
    G --> H[Specialist briefing]

    I[(Knowledge base)] --> B
    I --> D
```

## Agents

| Agent | Responsibility | Business value |
| --- | --- | --- |
| Triage | Classifies category, severity and route | Separates noise from urgent work |
| Resolution | Searches approved knowledge and drafts a response | Deflects repetitive L1 tickets |
| Review | Checks tone, completeness and source quality | Reduces unsafe or unsupported answers |
| Escalation | Prepares the human specialist briefing | Saves engineering time |

## What makes it agentic

An agent without tools is just a chatbot. An agent with tools is an operator.

In this mockup, each agent has:

- fixed identity in code (`role`, `goal`, `backstory`);
- persistent memory (`data/knowledge_base.json`);
- context flowing between steps;
- executable tools (`tools/`);
- orchestration in `main.py` and `demo.py`;
- a traceable decision log for auditability.

## Repository map

```text
agents/                 CrewAI agent definitions
data/                   Knowledge base and sample tickets
docs/                   Client brief, architecture notes, Loom script
tasks/                  CrewAI task templates
tools/                  Search and email tools
backend/                FastAPI service and production-style orchestrator
database/               Supabase/Postgres schema
evals/                  Golden test set for agent routing behavior
app.js                  Browser mockup logic
demo.py                 Deterministic CLI simulation
index.html              Browser demo
main.py                 CrewAI orchestrator
styles.css              Browser demo styling
```

## Suggested Loom flow

1. Start with the business problem.
2. Show `docs/client_brief.md` as the discovery summary.
3. Open `index.html` and run three tickets: simple question, known bug, critical incident.
4. Use the `Agent Demo` tab to explain each agent's input, action and output.
5. Explain the five agent pillars: identity, memory, context, action and orchestration.
6. Show `demo.py`, `main.py` or `backend/` to prove the mockup maps to implementation.
7. Use the `Executive Review` tab as client-facing material during the final recording.
8. Close with tradeoffs and production next steps.

See [docs/loom_script.md](docs/loom_script.md) for a 5-7 minute script.
