from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from backend.orchestrator import SupportOrchestrator
from backend.schemas import HealthResponse, ProcessedTicket, TicketIn
from backend.storage import InMemoryTraceStore


app = FastAPI(title="SupportOps AI Backend", version="0.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

orchestrator = SupportOrchestrator()
store = InMemoryTraceStore()


@app.get("/health", response_model=HealthResponse)
def health():
    return HealthResponse(status="ok", service="supportops-ai-backend")


@app.post("/tickets/process", response_model=ProcessedTicket)
def process_ticket(ticket: TicketIn):
    processed = orchestrator.process(ticket)
    return store.save(processed)


@app.get("/tickets", response_model=list[ProcessedTicket])
def list_tickets():
    return store.list()


@app.get("/tickets/{ticket_id}", response_model=ProcessedTicket)
def get_ticket(ticket_id: str):
    ticket = store.get(ticket_id)
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    return ticket
