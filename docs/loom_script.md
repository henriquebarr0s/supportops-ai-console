# Loom Script

Target length: 5-7 minutes.

## 1. Problem

"I built this as if Zaigo had just brought me into a discovery call with a founder-led SaaS company called Nimbus Analytics. Their support queue had simple questions, known bugs, feature requests and critical incidents all mixed together. The business problem was not just response speed. It was inconsistent routing, poor escalation context and lack of traceability."

## 2. My role

"I acted as the implementation lead: ran discovery, scoped the first useful workflow, translated the business pain into an agent architecture, and built a working mockup that engineers could productionize."

## 3. Architecture

"The system has four agents. The Triage Agent classifies category and severity. The Resolution Agent searches the knowledge base and drafts a response. The Review Agent checks quality and safety. The Escalation Agent prepares a briefing for a human specialist."

## 4. Demo

"The app has seven areas. The overview shows KPIs and support operators. The queue shows 20 tickets with category and status. The workbench lets me run a selected or custom ticket through the agents. The agent demo tab explains the input, action and output of each agent. The architecture tab explains how context moves through the system. The backend tab shows the production path. The Executive Review tab is stakeholder-facing material for implementation review."

## 5. Why this is agentic

"A key distinction is that this is not a single prompt. Each agent has identity, memory, context, action and orchestration. The knowledge base is persistent memory, the tools execute real search, and the trace shows how context moves from one step to the next."

## 6. Biggest challenge

"The main challenge was choosing the right level of automation. For a support workflow, the impressive part is not answering everything. The valuable part is knowing when not to answer, and escalating risky cases with clean context."

## 7. Delivery management

"I kept the mockup split into business brief, architecture notes, deterministic demo and optional CrewAI implementation. That gives stakeholders a simple narrative, and gives engineers a concrete starting point."

## 8. Production path

"In production I would keep this frontend as the operations console, but move the real logic into a Python backend. I included a FastAPI backend in the repo with a deterministic orchestrator, agent modules, trace storage, a Supabase schema and an eval set. From there I would connect Zendesk or Intercom, replace JSON search with retrieval over approved articles, store traces in Supabase, add human approval for risky categories and track deflection, SLA and escalation quality."

## Recording guidance

Do not show private presenter prompts inside the product screen. Use the `Executive Review` tab only as stakeholder-facing material. Keep private speaking notes in a separate window, second monitor, phone or printed notes.

Suggested screen order:

1. `Overview`: business value and queue health.
2. `Ticket Queue`: operational visibility.
3. `Agent Workbench`: run a how-to ticket and then an urgent/security ticket.
4. `Agent Demo`: explain each agent's input, action and output.
5. `Architecture`: explain identity, memory, context, action and orchestration.
6. `Backend`: show FastAPI, orchestrator, trace storage, Supabase schema and evals.
7. `Executive Review`: close with Zaigo's implementation posture: scoped, inspectable, measurable and production-ready.
