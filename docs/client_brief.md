# Client Brief

## Client

Nimbus Analytics, a fictitious B2B SaaS company selling analytics software to middle-market operations teams.

## Discovery summary

The support team receives a high volume of repetitive tickets, but critical incidents arrive in the same queue as basic product questions. This creates three problems:

- simple questions take too long to answer;
- urgent incidents are not routed consistently;
- engineering escalations lack context, forcing rework.

The client does not want "AI chat for support". They want a controlled support workflow that can resolve safe cases and escalate risky cases with traceability.

## Proposed solution

Build a multi-agent first-line support system:

- `Triage Agent`: classifies category, severity and routing.
- `Resolution Agent`: searches the knowledge base and drafts an answer.
- `Review Agent`: approves safe answers before customer delivery.
- `Escalation Agent`: prepares a specialist briefing for complex cases.

## Success metrics

- 40-60% reduction in repetitive L1 tickets.
- Critical tickets routed in under 1 minute.
- 100% of automated decisions recorded in a trace.
- Engineering receives escalations with summary, attempted solution, severity and recommended owner.

## Scope boundaries

In scope for the mockup:

- sample tickets;
- JSON knowledge base;
- deterministic demo;
- CrewAI architecture;
- traceable routing decisions.

Out of scope for the mockup:

- production authentication;
- CRM integration;
- real email delivery;
- vector database;
- human-in-the-loop ticket UI.

## Production next steps

- Replace JSON search with a retrieval layer backed by a vector database.
- Integrate with Zendesk, Intercom or the client's CRM.
- Add human approval for critical customer communications.
- Store traces in a database for QA and analytics.
- Add analytics by category, SLA, deflection rate and escalation reason.
