# SimCorp — Week 1 spec (28 Dec 2026 – 3 Jan 2027)

**Theme:** Python fluency + world model
**Budget:** ~10 hours (about 1 hour on four weekdays + 3 hours each weekend day)
**Proof at week's end:** public repo, CI running pytest on every push, and a CLI that
prints a simulated morning — five agents exchanging messages by simple rules, every
action in a typed event log.

**Explicit non-goals this week:** no LLM calls, no FastAPI, no database, no UI.
Agents follow deterministic rules. Intelligence arrives in week 5 (LangGraph);
this week builds the world they will act in.

## The domain model to build

- **Agent** — id, name, role (support/sales/engineering/finance/security), goals,
  budget, inbox. Seed the cast: Maya, Arjun, Priya, Kabir, Zara.
- **Message** — sender, recipient(s), subject/body, timestamp, thread id, read state.
- **Task** — title, owner, status (open/in-progress/blocked/done), priority, due tick,
  linked scenario id.
- **Event** — typed, append-only log entry (message_sent, task_created, task_completed,
  approval_requested, …) with tick, actor and payload. This log is the source of truth
  for timelines and evals later, so design it carefully now.
- **World / Simulation** — holds agents, tasks, event log and a clock. One `tick()`
  advances time: deliver inbox messages, let each agent act by its rules, append events.
  Deterministic: seeded RNG + injected clock, so a run is reproducible in tests.

Rule-based behaviors for the demo morning (keep them tiny and readable):
- Maya triages new tickets into tasks by keyword priority.
- Kabir flags any refund task above the limit and requests approval instead of acting.
- Zara escalates a suspicious-login message to Priya and opens an incident task.
- Arjun logs a deal update; Priya acknowledges and schedules a follow-up task.

## Day-by-day slices (hand Claude one slice at a time)

1. **Mon — repo + toolchain.** Public GitHub repo, `uv` project, ruff + pytest,
   GitHub Actions CI, README skeleton. Learn: uv/virtualenvs, project layout.
2. **Tue — models.** Pydantic `Agent`, `Message`, `Task`, `Event` with validation.
   Tests for invariants (e.g. an agent cannot message itself; task status transitions
   are legal). Learn: type hints, Pydantic validators.
3. **Wed — event log + clock.** Append-only `EventLog`, simulation clock, seeded RNG.
   Tests: same seed → identical event sequence. Learn: dataclasses vs Pydantic,
   dependency injection by hand.
4. **Thu — inbox + tick.** Message delivery and the `tick()` loop; agents act via a
   small rule interface (`act(world) -> list[Event]`). Learn: protocols/ABCs, async
   basics (read-only this week — no async code yet unless it is trivially clear).
5. **Fri — rest or DSA/SQL.** Weekly rhythm: 2 timed DSA problems, 1 SQL exercise.
6. **Sat — cast + behaviors.** Seed the five agents and the four rule behaviors above;
   CLI entry point that runs a simulated morning and prints the event timeline.
7. **Sun — polish + proof.** README with a sample timeline output, coverage check,
   5-line progress note. Sunday check-in with Cyclo in the evening.

## Prompts to give Claude (copy, adjust, one per slice)

- "Read CLAUDE.md. Slice: set up the repo skeleton only — uv project, ruff, pytest,
  GitHub Actions CI, empty package layout per CLAUDE.md. Explain each config choice
  in one line. No domain code yet."
- "Slice: implement the Pydantic models in week-1-spec.md (Agent, Message, Task,
  Event) with validation, plus pytest tests for the invariants listed. Explain any
  Pydantic feature you use that I haven't seen."
- "Slice: append-only EventLog + simulation clock + seeded RNG. Test that the same
  seed reproduces the identical event sequence. No agent behavior yet."
- "Slice: inbox delivery and the tick() loop behind a rule interface. Keep agents
  dumb — one hard-coded behavior each — so I can review the loop itself."
- "Slice: seed Maya, Arjun, Priya, Kabir, Zara with the four behaviors in the spec and
  a CLI that prints a simulated morning timeline. Kabir must request approval for the
  over-limit refund, never approve it himself."

After each slice, before merging: run the tests yourself, break one thing on purpose
to see a test fail, and make sure you can explain the diff out loud. If you can't,
ask Claude to teach that piece, then rewrite a small part yourself.

## Acceptance criteria
- [ ] `pytest` green locally and in CI on every push
- [ ] Same seed → byte-identical event timeline (determinism test)
- [ ] CLI prints a simulated morning with all five agents acting
- [ ] Over-limit refund produces an `approval_requested` event, not an approval
- [ ] README explains what SimCorp is, how to run week 1, and the 13-week roadmap
- [ ] 2 DSA + 1 SQL done; 5-line progress note written

## Interview story this week buys you
"I built the deterministic simulation core first — typed event log, seeded runs,
approval gates — so agent behavior could be evaluated reproducibly before adding
any LLM." That sentence is the enterprise signal in miniature.
