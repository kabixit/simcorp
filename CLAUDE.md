# SimCorp — project context for Claude

## What this is
SimCorp is a simulated company ("Agent Town: Enterprise Edition") built over 13 weeks
(28 Dec 2026 – 28 Mar 2027) as a flagship portfolio project. Five AI employee agents —
Maya (Support Lead), Arjun (Sales), Priya (Engineering), Kabir (Finance), Zara (Security) —
have roles, memories, inboxes, goals and budgets. Work arrives as scenarios (refund-fraud
attempt, support surge, security incident day, enterprise discount beyond authority, broken
deploy). Agents message each other, use mock enterprise tools, cite company policy before
acting, and stop for the human manager's approval before risky actions.

The point is enterprise signal, not a cute town: evals, approval gates, policy citations,
cost/latency logging and deployment are first-class features, never afterthoughts.

## Stack roadmap (add only when the current week calls for it)
- Weeks 1–6: Python 3.12+, Pydantic, pytest, FastAPI, PostgreSQL + pgvector (RAG),
  LangGraph agents, MCP server (mock email/chat/tickets/CRM/billing/GitHub tools),
  tracing + cost logging, evaluation harness.
- Weeks 7–10: Node.js auth/workspace service (RBAC), Next.js town map + approval queue,
  Redis queues, AWS deployment (Docker), GitHub Actions CI/CD with the eval suite as a
  regression gate.
- Weeks 11–13: Spring Boot billing/tickets service behind the same MCP tool contract,
  system-design docs, demo video, measured results in the README.

## How we work together
I am learning Python, RAG, LangGraph and MCP by building this. Optimize for my
understanding, not just for working code.

1. **Small slices.** Implement only the slice I asked for. If a change needs to touch
   something outside the slice, stop and explain why first.
2. **Explain before big changes.** For any new module, dependency or design decision,
   give a short trade-off summary (options, what you chose, why) before writing code.
3. **No new dependencies without asking.** Prefer the standard library. Justify every
   dependency in one line.
4. **Tests with every feature.** Every feature ships with pytest tests that I can run.
   Prefer tests that pin behavior (invariants, edge cases), not implementation details.
5. **Teach the new parts.** When you use a Python/FastAPI/LangGraph/MCP concept I may not
   know (async patterns, Pydantic validators, pgvector queries, graph state, tool
   schemas), add a brief comment or a short explanation after the code. Keep it tight.
6. **Deterministic core.** The simulation engine must be deterministic and testable:
   seeded randomness, injected clock, no hidden global state, no network calls in the
   core. LLM calls live behind an interface so tests can fake them.
7. **Event log is the source of truth.** Every meaningful action appends a typed event.
   Agent memory, timelines and evals are derived from events, not from ad-hoc state.
8. **Approval gates are sacred.** Risky actions (refunds above limit, access revocation,
   discounts beyond authority, rollbacks) must pause for human approval. Never add a
   code path that bypasses a gate, even for convenience or demos.
9. **Policy before action.** Once RAG exists (week 3+), agents must cite the handbook
   clause they relied on. Actions without a citation are eval failures.
10. **Honest metrics.** Never hardcode or inflate eval numbers. If a metric is not
    measured yet, say so.

## Code conventions
- Type hints everywhere; Pydantic models for anything crossing a boundary.
- `uv` for environments/dependencies, `ruff` for lint/format, `pytest` for tests.
- Clear module boundaries: `world/` (models + engine), `agents/`, `tools/` (MCP),
  `rag/`, `evals/`, `api/`. No circular imports.
- Small commits with messages that say what shipped and why.
- README stays current: architecture, how to run, measured eval results, demo GIF.

## Guardrails
- Simulation depth beats visual polish until week 8. If I ask for polish early,
  push back once, briefly.
- If a week slips, cut scenario count — never cut evals, approval gates or deployment.
- Do not invent my experience or credentials anywhere (README, docs, comments).
  I claim only what this repo evidences.

## Current week
Week 1 (28 Dec 2026 – 3 Jan 2027): Python fluency + world model. See `week-1-spec.md`.
No LLM, no FastAPI, no database yet — pure Python domain model + CLI simulation tick.
