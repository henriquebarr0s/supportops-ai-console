import json
from dataclasses import dataclass
from pathlib import Path


DATA_DIR = Path(__file__).parent / "data"


@dataclass
class Ticket:
    id: str
    customer: str
    email: str
    product: str
    ticket: str
    expected_result: str


def load_json(name):
    with open(DATA_DIR / name, "r", encoding="utf-8") as file:
        return json.load(file)


def normalize(text):
    return text.lower()


def search_knowledge_base(query, category="all"):
    base = load_json("knowledge_base.json")
    terms = [term for term in normalize(query).replace("/", " ").split() if len(term) > 2]
    categories = [category] if category != "all" else base.keys()

    matches = []
    for cat in categories:
        for item in base.get(cat, []):
            blob = normalize(json.dumps(item, ensure_ascii=False))
            score = sum(1 for term in terms if term in blob)
            if score:
                matches.append({"category": cat, "score": score, "item": item})

    return sorted(matches, key=lambda row: row["score"], reverse=True)[:3]


def triage(ticket):
    text = normalize(ticket.ticket)
    category = "QUESTION"
    severity = "low"
    decision = "RESOLVE_HERE"
    reasons = []

    if any(word in text for word in ["vulnerability", "other customers", "security"]):
        category = "URGENT"
        severity = "critical"
        decision = "ESCALATE"
        reasons.append("security risk and possible data exposure")
    elif any(word in text for word in ["down", "urgent", "immediate", "200 users"]):
        category = "URGENT"
        severity = "critical"
        decision = "ESCALATE"
        reasons.append("service outage with financial impact")
    elif any(word in text for word in ["error", "bug", "failure", "does not load"]):
        category = "BUG"
        severity = "medium"
        reasons.append("known or searchable technical symptom")
    elif any(word in text for word in ["slack", "integration", "dark mode"]):
        category = "FEATURE"
        severity = "low"
        reasons.append("product request with a documented workaround")
    else:
        reasons.append("common operational question")

    return {
        "agent": "Triage Agent",
        "category": category,
        "severity": severity,
        "decision": decision,
        "keywords": ticket.ticket,
        "rationale": "; ".join(reasons),
    }


def resolve(ticket, triage_result):
    if triage_result["decision"] == "ESCALATE":
        return {
            "agent": "Resolution Agent",
            "resolved": False,
            "answer": "Critical ticket routed directly to escalation.",
            "source": None,
        }

    category_map = {"BUG": "bugs", "QUESTION": "questions", "FEATURE": "features"}
    matches = search_knowledge_base(ticket.ticket, category_map.get(triage_result["category"], "all"))

    if not matches:
        return {
            "agent": "Resolution Agent",
            "resolved": False,
            "answer": "No reliable approved answer was found in the knowledge base.",
            "source": None,
        }

    best = matches[0]
    item = best["item"]

    if best["category"] == "bugs":
        answer = item["solution"]
        source = item["id"]
    elif best["category"] == "questions":
        answer = item["answer"]
        source = item["id"]
    else:
        answer = f"Status: {item['status']}. Recommended workaround: {item['workaround']}"
        source = item["id"]

    return {
        "agent": "Resolution Agent",
        "resolved": True,
        "answer": answer,
        "source": source,
    }


def review(ticket, resolution):
    approved = resolution["resolved"] and len(resolution["answer"]) > 40 and resolution["source"]
    return {
        "agent": "Review Agent",
        "status": "APPROVED" if approved else "REJECTED",
        "feedback": "Response is specific, sourced and safe to send."
        if approved
        else "No reliable source or complete resolution. Escalate to a human specialist.",
    }


def escalate(ticket, triage_result, resolution=None, review_result=None):
    specialist = "security"
    if triage_result["category"] == "BUG":
        specialist = "backend"
    elif "down" in normalize(ticket.ticket):
        specialist = "infra/devops"

    return {
        "agent": "Escalation Agent",
        "specialist": specialist,
        "sla": "1 hour" if triage_result["severity"] == "critical" else "1 business day",
        "briefing": (
            f"{ticket.customer} reported: {ticket.ticket} "
            f"Triage={triage_result['category']}/{triage_result['severity']}. "
            f"Decision={triage_result['decision']}."
        ),
        "customer_note": "We received the case and routed it to the right specialist. We will send an update within the stated SLA.",
    }


def process_ticket(ticket):
    trace = []
    triage_result = triage(ticket)
    trace.append(triage_result)

    if triage_result["decision"] == "ESCALATE":
        escalation = escalate(ticket, triage_result)
        trace.append(escalation)
        return {"ticket_id": ticket.id, "status": "ESCALATED", "trace": trace}

    resolution = resolve(ticket, triage_result)
    trace.append(resolution)
    review_result = review(ticket, resolution)
    trace.append(review_result)

    if review_result["status"] == "APPROVED":
        return {"ticket_id": ticket.id, "status": "RESOLVED", "trace": trace}

    escalation = escalate(ticket, triage_result, resolution, review_result)
    trace.append(escalation)
    return {"ticket_id": ticket.id, "status": "ESCALATED", "trace": trace}


def main():
    tickets = [Ticket(**item) for item in load_json("sample_tickets.json")]
    results = [process_ticket(ticket) for ticket in tickets]

    for result in results:
        print("=" * 72)
        print(f"{result['ticket_id']} -> {result['status']}")
        for step in result["trace"]:
            print(f"- {step['agent']}: {json.dumps(step, ensure_ascii=False)}")


if __name__ == "__main__":
    main()
