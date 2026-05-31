from uuid import uuid4

from backend.agents import EscalationAgent, ResolutionAgent, ReviewAgent, TriageAgent
from backend.schemas import Decision, ProcessedTicket, TicketIn


class SupportOrchestrator:
    def __init__(self):
        self.triage_agent = TriageAgent()
        self.resolution_agent = ResolutionAgent()
        self.review_agent = ReviewAgent()
        self.escalation_agent = EscalationAgent()

    def process(self, ticket: TicketIn) -> ProcessedTicket:
        ticket_id = ticket.external_id or f"TICK-{uuid4().hex[:8].upper()}"
        trace = []

        triage_step = self.triage_agent.run(ticket)
        trace.append(triage_step)

        resolution_step = self.resolution_agent.run(ticket, triage_step)
        if resolution_step.next_action != "SKIP_TO_ESCALATION":
            trace.append(resolution_step)

        review_step = None
        if resolution_step.next_action != "SKIP_TO_ESCALATION":
            review_step = self.review_agent.run(triage_step, resolution_step)
            trace.append(review_step)

        should_escalate = triage_step.output["decision"] == Decision.escalate.value or not review_step or review_step.next_action == "ESCALATE"
        escalation_step = None
        if should_escalate:
            escalation_step = self.escalation_agent.run(ticket, triage_step, resolution_step)
            trace.append(escalation_step)

        status = "ESCALATED" if should_escalate else "RESOLVED"
        customer_response = (
            escalation_step.output["customer_note"]
            if escalation_step
            else resolution_step.output["answer"]
        )

        return ProcessedTicket(
            ticket_id=ticket_id,
            customer=ticket.customer,
            category=triage_step.output["category"],
            severity=triage_step.output["severity"],
            decision=triage_step.output["decision"],
            status=status,
            customer_response=customer_response,
            escalation_briefing=escalation_step.output["briefing"] if escalation_step else None,
            trace=trace,
            sources=[resolution_step.output["source"]] if resolution_step.output.get("source") else [],
        )
