from crewai import Task


triage_task = Task(
    description="""
    Analyze the following support ticket:

    CUSTOMER: {customer}
    EMAIL: {email}
    PRODUCT: {product}
    TICKET: "{ticket}"

    Your job:
    1. Classify it as BUG, QUESTION, FEATURE or URGENT
    2. Set severity as low, medium, high or critical
    3. Extract keywords for knowledge base search
    4. Decide: RESOLVE_HERE or ESCALATE
    5. Explain your decision

    Required output format:
    CATEGORY: [category]
    SEVERITY: [severity]
    DECISION: [RESOLVE_HERE or ESCALATE]
    KEYWORDS: [search terms]
    RATIONALE: [why you made this decision]
    """,
    expected_output="Structured ticket classification with a routing decision",
    agent=None,
)

resolution_task = Task(
    description="""
    You received a classified support ticket. Resolve it or state that it must be escalated.

    TICKET CONTEXT:
    {triage_context}

    ORIGINAL TICKET: "{ticket}"

    Instructions:
    1. Search the knowledge base using the provided keywords
    2. If you find an approved solution, draft a complete customer response
    3. If you do not find a reliable solution, be honest and escalate
    4. If it is an undocumented bug, escalate
    5. If it is urgent or critical, escalate immediately

    Output format:
    RESOLVED: [YES or NO]
    CUSTOMER_RESPONSE: [complete response text, or 'ESCALATED']
    SOURCE_USED: [knowledge base item used, or 'N/A']
    """,
    expected_output="Complete support response or escalation recommendation",
    agent=None,
    context=[],
)

review_task = Task(
    description="""
    Review the proposed support response before it is sent to the customer.

    ORIGINAL TICKET: "{ticket}"

    PROPOSED RESPONSE:
    {resolution_context}

    Evaluate the response and decide:
    - APPROVED: safe to send to the customer
    - REJECTED: provide specific correction feedback

    Format:
    STATUS: [APPROVED or REJECTED]
    FEEDBACK: [if rejected, what must be corrected]
    """,
    expected_output="Approval or rejection decision with quality feedback",
    agent=None,
    context=[],
)

escalation_task = Task(
    description="""
    Prepare the complete escalation briefing.

    TICKET: "{ticket}"
    CUSTOMER: {customer}
    EMAIL: {email}
    PRODUCT: {product}

    PROCESSING HISTORY:
    {full_context}

    Your briefing must include:
    1. Executive summary of the issue
    2. Classification and severity
    3. What has already been attempted, including knowledge base search
    4. Recommended specialist: backend, DevOps, frontend, security or infrastructure
    5. Recommended SLA
    6. Draft customer email explaining that the issue is under review

    Format:
    SPECIALIST_BRIEFING: [complete text]
    CUSTOMER_EMAIL_DRAFT: [draft email]
    """,
    expected_output="Complete specialist briefing and customer email draft",
    agent=None,
)
