# Presenter Notes

Use estas notas fora da tela compartilhada. No Loom, compartilhe apenas a janela ou aba do navegador com o mockup.

## Abertura

I built this as a Zaigo-style implementation mockup for a B2B SaaS support workflow. The client problem is not "we need a chatbot". The problem is operational: repetitive tickets, urgent incidents mixed into the same queue and poor escalation context.

## Overview

This first view is the executive operating layer. It shows queue health, automation decisions, escalations and critical SLA risk before anyone opens an individual ticket.

## Ticket Queue

The queue demonstrates that every ticket receives a structured classification: category, severity, owner and status. This is important because automation only creates value if the workflow remains inspectable.

## Agent Workbench

Run a simple how-to ticket first.

Point:

The system can resolve safe, repetitive work when there is an approved source.

Run an urgent/security ticket second.

Point:

The valuable behavior is not answering everything. The valuable behavior is knowing when not to answer, and escalating risky work with context.

## Agent Demo

Explain the agents as contracts:

- Triage Agent: decides category, severity and route.
- Resolution Agent: searches approved knowledge and drafts a response.
- Review Agent: approves or rejects before customer delivery.
- Escalation Agent: prepares a specialist briefing and SLA.

Main point:

This is not one prompt. It is a workflow with identity, memory, context, action and orchestration.

## Architecture

The frontend is the stakeholder and operator console. Production logic belongs in a Python API. That API owns orchestration, tools, storage, audit traces and evals.

## Backend

Mention what is already in the repo:

- FastAPI service;
- deterministic orchestrator;
- agent modules;
- in-memory trace storage that can become Supabase/Postgres;
- Supabase schema;
- golden eval set.

## Executive Review

Close by positioning Zaigo:

Zaigo's value here is turning an ambiguous operational workflow into a scoped, inspectable and measurable AI implementation that an engineering pod can productionize.

## Final line

The next step would be validating which ticket classes are safe to automate, connecting the real support system, storing traces and measuring deflection, SLA improvement and escalation quality during a bounded pilot.
