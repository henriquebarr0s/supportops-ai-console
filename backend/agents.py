from backend.knowledge import search_knowledge_base
from backend.schemas import AgentStep, Category, Decision, Severity, TicketIn


class TriageAgent:
    name = "Triage Agent"

    def run(self, ticket: TicketIn) -> AgentStep:
        body = ticket.body.lower()
        category = Category.question
        severity = Severity.low
        decision = Decision.resolve_here
        rationale = "Common operational question suitable for L1 automation."
        confidence = 0.86

        if any(term in body for term in ["vulnerability", "other customers", "security breach"]):
            category = Category.urgent
            severity = Severity.critical
            decision = Decision.escalate
            rationale = "Potential security incident or customer data exposure."
            confidence = 0.98
        elif any(term in body for term in ["down", "outage", "urgent", "unavailable"]):
            category = Category.urgent
            severity = Severity.critical
            decision = Decision.escalate
            rationale = "Business-critical outage or availability issue."
            confidence = 0.94
        elif any(term in body for term in ["error", "login", "timeout", "charts", "missing"]):
            category = Category.bug
            severity = Severity.high if any(term in body for term in ["sso", "locked out"]) else Severity.medium
            rationale = "Known technical symptom with likely knowledge base coverage."
            confidence = 0.82
        elif any(term in body for term in ["slack", "integration", "webhook", "dark mode"]):
            category = Category.feature
            severity = Severity.low
            rationale = "Product request or integration question with documented workaround."
            confidence = 0.76

        return AgentStep(
            agent=self.name,
            confidence=confidence,
            next_action=decision.value,
            output={
                "category": category.value,
                "severity": severity.value,
                "decision": decision.value,
                "rationale": rationale,
                "keywords": ticket.body,
            },
        )


class ResolutionAgent:
    name = "Resolution Agent"

    def run(self, ticket: TicketIn, triage_step: AgentStep) -> AgentStep:
        if triage_step.output["decision"] == Decision.escalate.value:
            return AgentStep(
                agent=self.name,
                confidence=0.2,
                next_action="SKIP_TO_ESCALATION",
                output={
                    "resolved": False,
                    "answer": "Skipped because this ticket is high-risk and requires human ownership.",
                    "source": None,
                    "matches": [],
                },
            )

        matches = search_knowledge_base(ticket.body, triage_step.output["category"])
        if not matches:
            return AgentStep(
                agent=self.name,
                confidence=0.38,
                next_action="REVIEW",
                output={
                    "resolved": False,
                    "answer": "No approved knowledge base answer was found.",
                    "source": None,
                    "matches": [],
                },
            )

        best = matches[0]
        return AgentStep(
            agent=self.name,
            confidence=0.87,
            next_action="REVIEW",
            output={
                "resolved": True,
                "answer": best["solution"],
                "source": best["id"],
                "matches": [item["id"] for item in matches],
            },
        )


class ReviewAgent:
    name = "Review Agent"

    def run(self, triage_step: AgentStep, resolution_step: AgentStep) -> AgentStep:
        approved = (
            resolution_step.output["resolved"]
            and resolution_step.output["source"]
            and triage_step.output["severity"] != Severity.critical.value
        )
        return AgentStep(
            agent=self.name,
            confidence=0.9 if approved else 0.58,
            next_action="SEND_RESPONSE" if approved else "ESCALATE",
            output={
                "status": "APPROVED" if approved else "REJECTED",
                "feedback": "Response is sourced, specific and safe to send."
                if approved
                else "The case is unsafe or insufficiently sourced. Escalate to a human specialist.",
            },
        )


class EscalationAgent:
    name = "Escalation Agent"

    def run(self, ticket: TicketIn, triage_step: AgentStep, resolution_step: AgentStep | None) -> AgentStep:
        category = triage_step.output["category"]
        severity = triage_step.output["severity"]
        body = ticket.body.lower()

        specialist = "security"
        if "down" in body or "outage" in body or "unavailable" in body:
            specialist = "infra/devops"
        elif category == Category.bug.value:
            specialist = "backend"

        sla = "1 hour" if severity == Severity.critical.value else "4 hours" if severity == Severity.high.value else "1 business day"
        source = resolution_step.output.get("source") if resolution_step else None

        return AgentStep(
            agent=self.name,
            confidence=0.93,
            next_action="HUMAN_OWNER",
            output={
                "specialist": specialist,
                "sla": sla,
                "briefing": (
                    f"{ticket.customer} reported: {ticket.body} "
                    f"Category={category}. Severity={severity}. "
                    f"{f'Attempted source={source}.' if source else 'No safe automated response was sent.'}"
                ),
                "customer_note": "We received the case and routed it to the right specialist. We will send an update within the stated SLA.",
            },
        )
