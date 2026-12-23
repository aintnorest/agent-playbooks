---
status: Accepted
date: 2026-12-14
decided-by: Chris
drafted-by: agent, from idea "Decisions and session sign-offs" (deleted in e1ad712)
supersedes: none
rule-lives-in: prompts/refine-idea.md, Agree each edit; templates/decision-record.md
---

# Recorded decisions are clean drafts the person confirms

For the wording of recorded decisions, we chose a clean draft written by the agent and confirmed by the person over the person's answer in their own words, so that decisions read clearly later and still carry the person's authority, accepting that the person reads and confirms each draft.

## Context

`refine-idea` said to record the person's answer in their own words. Answers given in conversation are often casual and hard to follow on a cold read. An unconfirmed summary is also risky: in a knowledge-base study, a model-written summary that stood in for what the person actually asked was taken as broader authority in 21 of 30 cases (`dossiers/authorization-across-context-compaction.md`).

## Decision

The agent writes each decision clearly, and the person confirms it before it's kept. Their casual wording is never committed. `refine-idea` records each decision as the person confirmed it. If a record turns out to lose something, the fix is more context in the record.

## Alternatives

- The person's own words: faithful, but unclear on a cold read and inconsistent between records.
- The agent's summary without confirmation: easy to read, but it can claim more authority than the person gave.

## Consequences

- When `refine-idea` puts a decision to the person, it writes it clearly, so their agreement confirms that wording.
- Decision records are confirmed at the idea's final checkpoint, or with the vision edit they accompany.
