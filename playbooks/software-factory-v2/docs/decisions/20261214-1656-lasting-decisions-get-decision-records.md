---
status: Proposed
date: 2026-12-14
decided-by: Chris
drafted-by: agent, from idea "Decisions and session sign-offs" (deleted in e1ad712)
supersedes: none
rule-lives-in: process.md, Documents; templates/decision-record.md
---

# Lasting decisions get their own decision records

For keeping why a decision was made after its idea doc is deleted, we chose one decision record per lasting decision, in one format for product and architecture decisions, over keeping only the rule or one running log, so that settled questions stop being reopened, accepting that each idea's retirement adds records for the person to confirm.

## Context

Idea docs hold decisions while the work is in progress and are deleted after the last slice ships. After that, why something was chosen and what was turned down survived only in git history, and agents reopened settled questions. Chris's projects each did this differently: software-factory v1 kept only the rule, with a short reason, in the document that owns it; greenskinlabs keeps one running decision log; steward's design used one file per decision.

## Decision

- A decision gets a record when it sets something later work must follow (an architecture choice, a long-term pattern, or a hard rule with a concrete reason, such as regulation or how data is handled), and either a real alternative was turned down or it would be costly to undo. Answers that only shape one idea, choices about the working process such as sessions and sign-offs, and anything still being iterated on don't.
- One file per decision at `docs/decisions/YYYYMMDD-HHMM-<slug>.md`, without running numbers.
- Product and architecture decisions share one format and one folder. An ADR is the same record for an architecture decision.
- The vision or an architecture doc states the current rule and is always the one to follow; reviewers judge changes against it. The record keeps the reasons and the options turned down. Once accepted, what it says never changes; it can be moved, renamed or reformatted as long as its meaning stays the same and links to it are updated. A change of mind is a new record that supersedes it.
- When an idea is retired, the agent drafts records for its lasting decisions, and the person confirms them together at the idea's final checkpoint. A vision change made outside an idea gets its record drafted alongside the vision edit.

## Alternatives

- Only the rule, with a short reason, in its owning document (v1): the options turned down are lost, so the same questions come back.
- One running log (greenskinlabs): entries get edited in place and grow into architecture detail, so the log needs a disclaimer that older entries aren't instructions.
- A record for every decision: most don't outlive their idea, many get reversed the first time the work is iterated on, and the idea doc already holds them while it's in progress.
- Separate kinds for architecture and product decisions: two formats and folders for the same need.
- Running numbers in file names: steward's research found one project with four records numbered `0002` after parallel agent commits (not independently checked).

## Consequences

- `migrate-docs` keeps an existing decision log as frozen history, moves existing per-decision records such as numbered ADRs into this format with links updated, moves the rules still in force into the vision or architecture docs, and has a separate reviewer check that nothing was dropped.
- `process.md`'s "Project rules" now means guarantees the project enforces, such as lint, CI or AGENTS.md, not decisions.
- No new review lens.
