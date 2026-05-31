from crewai import Agent

from tools.knowledge_base import SearchKnowledgeBase


triage_agent = Agent(
    role="Support Ticket Triage Agent",
    goal="Analyze incoming support tickets, classify them correctly and choose the next step",
    backstory="""You are an experienced technical support triage specialist at an AI consulting firm.
    You review customer tickets and decide:
    1. The category: BUG, QUESTION, FEATURE or URGENT
    2. The severity: low, medium, high or critical
    3. Whether the ticket can be resolved automatically or must be escalated

    You do not solve the issue. You classify it and route it.""",
    verbose=True,
    allow_delegation=False,
    tools=[SearchKnowledgeBase()],
)
