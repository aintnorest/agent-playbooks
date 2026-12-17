---
status: Proposed
date: 2026-12-14
decided-by: Chris
drafted-by: agent, from idea "Decisions and session sign-offs" (deleted in e1ad712)
supersedes: none
rule-lives-in: process.md, Sessions and sign-offs
---

# The person chooses what they validate, and when, for each piece of work

For how far planning goes and where builds check in, we chose to let the person decide for each piece of work over a fixed planning depth, so that validation happens where it matters to them, accepting that sessions must ask when they haven't said.

## Context

The agent offered two fixed depths for planning. Planning could stop once building needs no new decision from the person: decisions, requirements and slices, with each slice's contract written while building. Or it could also write every slice's contract and test plan up front. Chris chose neither as a rule: the person should say, for each piece of work, what they validate and when.

## Decision

- For planning: how far planning goes before sign-off, either only the decisions and slices, or also each slice's contract and test plan.
- For building: where the check-ins before a merge fall.
- When the person hasn't said, the session asks. The minimum checkpoints stay: the idea's end, and any slice that touches complex or regulated code.

## Alternatives

- Always stop at decisions and slices: less to read, and contracts aren't written before earlier slices teach anything; but the person can't review the whole plan at once when they want to.
- Always write every contract and test plan up front: one review of the whole plan, but much more to read, contracts that go stale, and close to the heavy docs v2 replaced.

## Consequences

- When the person chooses contracts and test plans, `refine-idea` writes them into the idea and `build-slice` starts from them.
- Build sessions are bounded by the checkpoints the person chose.
