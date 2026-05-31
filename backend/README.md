# Backend Prototype

This folder shows how the static mockup would become a production-style Python service.

## Run locally

```bash
pip install -r requirements.txt
uvicorn backend.app:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

## Core endpoints

- `GET /health`
- `POST /tickets/process`
- `GET /tickets`
- `GET /tickets/{ticket_id}`

## Why this matters

The frontend is the operations console. The backend is where the real AI system would live:

- ticket intake;
- agent orchestration;
- knowledge retrieval;
- quality review;
- escalation decisions;
- trace storage.

The current store is in-memory for local development. In production, this would be replaced by Supabase/Postgres.
