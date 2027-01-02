# SimCorp — Agent Town: Enterprise Edition

A simulated company run by five AI employee agents — Maya (Support Lead), Arjun (Sales),
Priya (Engineering), Kabir (Finance) and Zara (Security). Work arrives as scenarios
(refund-fraud attempt, support surge, security incident, discount beyond authority,
broken deploy). Agents message each other, use mock enterprise tools, cite company policy
before acting, and stop for a human manager's approval before risky actions.

The focus is enterprise concerns — evaluations, approval gates, policy citations,
cost/latency logging and deployment — rather than visuals.

> **Status:** Week 1 of 13 — project skeleton only. No domain code, agents or evals yet.

## Architecture

_To be written as the system takes shape._ Planned module boundaries:

| Module   | Purpose                                              | Arrives |
|----------|------------------------------------------------------|---------|
| `world`  | Domain models + deterministic simulation engine      | Week 1  |
| `agents` | Agent behaviors (rules now, LangGraph later)         | Week 1  |
| `api`    | HTTP API                                             | Week 2  |
| `rag`    | Handbook retrieval for policy citations              | Week 3  |
| `tools`  | Mock enterprise tools behind an MCP server           | Week 4  |
| `evals`  | Scenario evaluation harness                          | Week 6  |

## Running locally

Requires [uv](https://docs.astral.sh/uv/). uv installs Python 3.12 for the project.

```bash
uv sync                      # create .venv and install dev tools
uv run pytest                # run tests
uv run ruff check .          # lint
uv run ruff format .         # format
```

## Evaluation results

Not measured yet. The evaluation harness arrives in week 6.

## Roadmap

- **Weeks 1–6:** Python domain model, FastAPI, PostgreSQL + pgvector (RAG), LangGraph
  agents, MCP tool server, tracing + cost logging, evaluation harness.
- **Weeks 7–10:** Auth/workspace service (RBAC), Next.js town map + approval queue,
  Redis queues, Docker on AWS, CI/CD with the eval suite as a regression gate.
- **Weeks 11–13:** Spring Boot billing/tickets service behind the same tool contract,
  system-design docs, demo video, measured results.
