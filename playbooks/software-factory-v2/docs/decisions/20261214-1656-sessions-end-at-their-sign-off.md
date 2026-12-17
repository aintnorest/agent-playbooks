---
status: Proposed
date: 2026-12-14
decided-by: Chris
drafted-by: agent, from idea "Decisions and session sign-offs" (deleted in e1ad712)
supersedes: none
rule-lives-in: process.md, Sessions and sign-offs
---

# Sessions state their outputs up front and end at their sign-off

For where a session's work stops, we chose sessions that state their outputs and the person's sign-off before work starts and end at that sign-off over sessions that carry on into the next piece of work, so that each piece of work starts from validated outputs rather than from a conversation's history, accepting some re-reading at the start of each new session.

## Context

The process implied session boundaries but never stated them: `refine-idea` ended at the idea's decided status, `build-slice` stopped at checkpoints and `orient` handed over a choice. In December 2026, two `orient` sessions run through the Plannotator inbox started the chosen work in the same session as soon as the choice was made. Chris noted that the session should have stopped once the next step was decided, because its thread became the history of everything done in the repo.

## Decision

- Every session makes its outputs clear before work starts: what it hands over, what the person validates, and when. It can have more than one output.
- A session ends at the sign-off it was set up for, including a checkpoint partway through building an idea. Work after a sign-off starts in a new session from the signed-off outputs, not from the conversation.
- Signing off a plan sets the idea's decided status, with the date. Signing off a build is the person's OK, followed by the merge.
- `orient` ends at the choice; the chosen work starts in a new session with the goal it drafted.

## Alternatives

- One build session per idea that pauses at each checkpoint: fewer sessions to start, but a long idea piles up context across checkpoints and compactions.
- Leaving the boundary implicit: orient sessions carried straight on into the work they had only been asked to choose.

## Consequences

- A `build-slice` session covers the slices up to one checkpoint.
- `orient` answers the choice with a goal ready to start a new session with.
