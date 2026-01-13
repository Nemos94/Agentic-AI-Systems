# Agentic AI Systems — From Decision to Learning

This repository documents a 3-project learning roadmap focused on designing and implementing
agentic AI systems — moving from core decision logic to real-world orchestration and controlled
learning from failure.

This work was developed primarily as a **learning exercise**.
The objective was to understand how agentic systems should be designed, reasoned about,
and governed — rather than to deliver a polished or final production solution.

As a result, the projects may contain simplifications, trade-offs, or experimental design
choices that were consciously made to prioritize learning and architectural clarity.

---

## Project Roadmap

### Project 1 — Agentic Case Analyst (Core Agent Design)
Foundational exploration of agentic behavior using both **Python and n8n** as prototyping
environments.

Focus areas:
- Explicit state representation
- Clear separation between decision and execution
- Controlled loops and escalation rules
- Agent roles and governance principles

This project establishes the conceptual and architectural basis for all subsequent work.

---

### Project 2 — Decision Orchestrator + Salesforce - n8n
Application of the agentic principles defined in Project 1 to a real-world scenario:
- n8n as an orchestration and automation layer
- Salesforce Service Cloud integration
- Human-in-the-loop governance
- Contract-first AI design

This project demonstrates how agent decisions can be safely operationalized in enterprise systems.

---

### Project 3 — Failure-First & Memory Agent
A learning and prevention layer built on top of Projects 1 and 2:
- Structured, read-only memory
- Detection of recurring failure patterns
- Preventive guidance before decisions are made
- No automatic learning or self-modifying behavior

The focus is on *preventing repeated mistakes*, not reactive automation.

---

## Agents Overview

Across the three projects, several specialized agent roles were designed, each with clear
responsibilities and strict boundaries:

- **Case Analyst Agent** — analyzes incoming requests and decides the next step
- **Decision Orchestrator** — acts as the single source of truth for system decisions
- **Supervisor Agent** — controls loops, escalation, and stopping conditions
- **Failure-First Agent** — consults historical memory to prevent repeated failures

Agents never execute actions directly; execution is always delegated to external systems
or humans.

---

## Architectural Principles

- Design before frameworks
- Agents decide, systems execute
- Memory is explicit and governed
- Learning must be controlled
- Human oversight is non-negotiable

---

## Why This Repository Exists

Most AI agent examples mix decision-making with execution, hide state, or rely entirely on
framework abstractions.

This repository documents a **learning journey**:
- What worked
- What required iteration
- What trade-offs were made
- And why certain design decisions matter

The emphasis is on *thinking like an architect*, not just making something work.