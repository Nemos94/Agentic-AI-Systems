# Project 2 — Decision Orchestrator + Salesforce

## Purpose
This project applies agentic decision-making to a real-world enterprise workflow.

It extends Project 1 by introducing:
- Orchestration
- External systems
- Human-in-the-loop governance

---

## System Overview
The agent is embedded into an end-to-end pipeline:
- Email / input simulation
- n8n orchestration
- Decision Orchestrator
- Salesforce Service Cloud actions

The agent still only **decides** — execution is handled externally.

---

## Key Components

- Decision Orchestrator (single source of truth)
- n8n as automation layer
- Salesforce for case and task management
- Strict contracts between AI and systems

---

## Design Principles

- No direct AI-to-Salesforce writes
- Human review before customer communication
- Stateless orchestration
- Explicit routing and decision points

---

## Agent Roles in This Project

### Decision Orchestrator
The Decision Orchestrator acts as the single source of truth for system decisions.
It determines the next action based on structured input, contextual signals, and
explicit decision rules.

### Case Analyst Agent (from Project 1)
The core decision logic is conceptually derived from the Case Analyst Agent designed
in Project 1.

While the implementation differs (framework-based orchestration instead of a custom
Python loop), the agent’s responsibilities remain the same:
- Analyze the current request
- Decide the next step
- Never execute actions directly

This project demonstrates how a well-designed agent role can be reused across
different execution environments without changing its fundamental behavior.

## Outcome
This project demonstrates how agentic reasoning can be safely embedded into production-like
enterprise environments without sacrificing control or transparency.
