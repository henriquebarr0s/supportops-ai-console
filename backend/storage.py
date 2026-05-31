from backend.schemas import ProcessedTicket


class InMemoryTraceStore:
    """Development store. Production would use Supabase/Postgres."""

    def __init__(self):
        self._tickets: dict[str, ProcessedTicket] = {}

    def save(self, ticket: ProcessedTicket) -> ProcessedTicket:
        self._tickets[ticket.ticket_id] = ticket
        return ticket

    def list(self) -> list[ProcessedTicket]:
        return list(self._tickets.values())

    def get(self, ticket_id: str) -> ProcessedTicket | None:
        return self._tickets.get(ticket_id)
