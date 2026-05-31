from dotenv import load_dotenv
from crewai import Crew, Process
from crewai.task import TaskOutput

from agents.escalation_agent import escalation_agent
from agents.resolution_agent import resolution_agent
from agents.review_agent import review_agent
from agents.triage_agent import triage_agent
from tasks.support_tasks import (
    escalation_task,
    resolution_task,
    review_task,
    triage_task,
)


load_dotenv()


def process_ticket(customer: str, email: str, product: str, ticket: str):
    """Process a support ticket using the CrewAI multi-agent system."""
    print(f"\n{'=' * 60}")
    print("NEW TICKET RECEIVED")
    print(f"{'=' * 60}")
    print(f"Customer: {customer}")
    print(f"Product: {product}")
    print(f"Ticket: {ticket[:100]}...")

    print(f"\n{'-' * 60}")
    print("PHASE 1: TRIAGE")
    print(f"{'-' * 60}")

    t1 = triage_task.copy()
    t1.agent = triage_agent

    triage_crew = Crew(
        agents=[triage_agent],
        tasks=[t1],
        process=Process.sequential,
        verbose=True,
    )

    triage_result = triage_crew.kickoff(
        inputs={
            "customer": customer,
            "email": email,
            "product": product,
            "ticket": ticket,
        }
    )

    triage_text = str(triage_result)
    print("\nTriage completed")

    decision = "ESCALATE" if "ESCALATE" in triage_text.upper() else "RESOLVE_HERE"

    if decision == "RESOLVE_HERE":
        print(f"\n{'-' * 60}")
        print("PHASE 2A: RESOLUTION")
        print(f"{'-' * 60}")

        t2 = resolution_task.copy()
        t2.agent = resolution_agent
        t2.context = [TaskOutput(description="Triage", raw=triage_text)]

        resolution_crew = Crew(
            agents=[resolution_agent],
            tasks=[t2],
            process=Process.sequential,
            verbose=True,
        )

        resolution_result = resolution_crew.kickoff(
            inputs={
                "ticket": ticket,
                "triage_context": triage_text,
            }
        )

        resolution_text = str(resolution_result)

        print(f"\n{'-' * 60}")
        print("PHASE 3A: QUALITY REVIEW")
        print(f"{'-' * 60}")

        t3 = review_task.copy()
        t3.agent = review_agent
        t3.context = [TaskOutput(description="Resolution", raw=resolution_text)]

        review_crew = Crew(
            agents=[review_agent],
            tasks=[t3],
            process=Process.sequential,
            verbose=True,
        )

        review_result = review_crew.kickoff(
            inputs={
                "ticket": ticket,
                "resolution_context": resolution_text,
            }
        )

        review_text = str(review_result)

        if "APPROVED" in review_text.upper():
            print(f"\n{'=' * 60}")
            print("TICKET RESOLVED AND APPROVED")
            print(f"{'=' * 60}")
            return {
                "status": "RESOLVED",
                "triage": triage_text,
                "resolution": resolution_text,
                "review": review_text,
            }

        print(f"\n{'=' * 60}")
        print("RESPONSE REJECTED IN REVIEW - ESCALATING")
        print(f"{'=' * 60}")
        decision = "ESCALATE"

    if decision == "ESCALATE":
        print(f"\n{'-' * 60}")
        print("PHASE 2B: ESCALATION")
        print(f"{'-' * 60}")

        full_context = f"TRIAGE: {triage_text}"
        if "resolution_text" in locals():
            full_context += f"\nATTEMPTED RESOLUTION: {resolution_text}"
        if "review_text" in locals():
            full_context += f"\nREVIEW: {review_text}"

        t4 = escalation_task.copy()
        t4.agent = escalation_agent

        escalation_crew = Crew(
            agents=[escalation_agent],
            tasks=[t4],
            process=Process.sequential,
            verbose=True,
        )

        escalation_result = escalation_crew.kickoff(
            inputs={
                "customer": customer,
                "email": email,
                "product": product,
                "ticket": ticket,
                "full_context": full_context,
            }
        )

        print(f"\n{'=' * 60}")
        print("TICKET ESCALATED TO A SPECIALIST")
        print(f"{'=' * 60}")

        return {
            "status": "ESCALATED",
            "triage": triage_text,
            "escalation": str(escalation_result),
        }

    return {"status": "ERROR", "triage": triage_text}


if __name__ == "__main__":
    process_ticket(
        customer="Acme Operations",
        email="john@acmeops.com",
        product="PlatformAnalytics Pro",
        ticket="Hi, I need to export the monthly report data to Excel. How do I do that?",
    )

    process_ticket(
        customer="Northstar Labs",
        email="maria@northstarlabs.com",
        product="PlatformAnalytics Pro",
        ticket=(
            "URGENT: The system is completely down. All 200 of our users are unable to access it "
            "and we are losing money every minute. We need an immediate fix."
        ),
    )

    process_ticket(
        customer="Commerce Cloud Co.",
        email="peter@commercecloud.com",
        product="PlatformAnalytics Pro",
        ticket="I am trying to save a large report and I keep getting error 500. I already tried three times. What should I do?",
    )
