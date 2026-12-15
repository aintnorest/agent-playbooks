# Decisions and session sign-offs

**Status:** Agreed, signed off by Chris on 2026-12-14

## Why it matters

**Decisions.** The playbook says where rules live, but not where a decision's reasons go. Idea docs hold decisions while the work is in progress, but they are deleted after the last slice ships. After that, why something was chosen, and what was turned down, survive only in git history. Agents then reopen questions that were already settled. Chris's projects each do this differently:

- software-factory v1 refused separate records: the rule sits in the document that owns it, with a short reason.
- greenskinlabs keeps one running `docs/decisions/decision-log.md`. Its entries get edited in place, grow into architecture detail, and need a disclaimer that older entries aren't instructions.
- steward's design uses one file per decision, drafted by the agent and confirmed by Chris.

**Sessions.** A session should have a goal and an output that are clear from the start, and should end where Chris validates that output. The next piece of work then starts in a new session from what he signed off. The process implies this but never says it:

- `refine-idea` ends at the idea's decided status.
- `build-slice` stops at checkpoints.
- `orient` hands over a choice.

In steward's work, the orient session kept going after the next step was chosen. Its conversation became the history of everything done in that repo.

## Decided

Chris's answers, as confirmed in conversation on 2026-12-14:

1. **Records only for decisions that last.** A decision gets a record when it binds work beyond its idea and a real alternative was turned down, or it would be costly to undo.
2. **The idea doc holds the decisions made on it.** While an idea is in progress, its idea doc holds every decision made on it: Chris's answers, and the agent's significant technical choices that Chris accepts at a checkpoint.
3. **A clean draft Chris confirms.** The agent writes each decision clearly; Chris confirms it before it's kept. His own casual wording is never committed. `refine-idea`'s "record my answer in my words" changes to "record the decision as I confirmed it". If a record turns out to lose something, the fix is more context in the record.
4. **One file per decision,** never one running log.
5. **One kind of record.** An ADR (architecture decision record) is the usual name when the decision is about architecture, but the same format works for any decision. Product and architecture decisions share one format and one folder, and are called decision records.
6. **Every session makes its outputs clear before work starts:** what it will hand over, what Chris validates, and when. A session can have more than one output.
7. **Chris chooses what he validates, and when, for each piece of work.**
   - For planning: how far planning goes before he signs off. That might be only the decisions and slices, or also each slice's contract and test plan.
   - For building: where he wants the required check-ins before a merge.

   When he hasn't said, the session asks him. The existing minimum checkpoints stay: the idea's end, and any slice touching complex or regulated code.

## The agent's calls

Chris didn't object to these:

- **Where a decision lives over time:**
  - While its idea is in progress, the decision is in the idea doc.
  - The vision or an architecture doc states the rule that's current now. That document is always the one to follow.
  - The record keeps the reasons and the options turned down, after the idea doc is gone. A record is history: replacing a decision means updating the rule in its owning document and adding a new record.
- **When records are written:** when an idea is retired, the agent drafts records for the decisions in it that still bind later work, and Chris confirms them together at the idea's final checkpoint. A vision change made outside an idea gets its record drafted alongside the vision edit.
- **File:** `docs/decisions/YYYYMMDD-HHMM-<slug>.md`.
  - No running numbers. The steward research found one project with four records numbered `0002` after parallel agent commits (not independently checked).
  - A record is never edited except its status. A change of mind is a new record that names the old one in `supersedes`.
- **Format:** under a page, with empty sections left out.
  - A header with status, date, who decided, who drafted it and from which idea, what it supersedes, and where the rule lives.
  - A one-sentence summary: "For X, we chose A over B, so that C, accepting D."
  - Context, Decision, Alternatives (each with why not), and Consequences.
- **Existing logs:** `migrate-docs` keeps an existing decision log, such as greenskinlabs', as frozen history. Rules that still apply move into the vision or architecture docs. New decisions get their own files.
- **Review:** reviewers judge changes against the rules in the vision and architecture docs, not against records. No new review lens for now.
- **Project rules:** the line in `process.md` is clarified. It covers guarantees the project enforces, such as lint, CI or AGENTS.md, not decisions.
- **Sign-offs:**
  - Signing off a plan sets the idea's decided status, with the date.
  - Signing off a build is Chris's OK followed by the merge, as now.
  - A session ends at the sign-off it was set up for. Work after a sign-off starts in a new session from the signed-off outputs, not from the conversation. `orient` ends at the choice, and the chosen work starts in a new session with the drafted goal.

## Example record

`docs/decisions/20261209-1816-steward-model-codex-only.md`:

```markdown
---
status: Accepted
date: 2026-12-09
decided-by: Chris
drafted-by: agent, from idea "steward architecture" (deleted in a1b2c3d)
supersedes: none
rule-lives-in: docs/system-design.md §2
---

# steward's own model jobs run on Codex only

For steward's own model jobs, we chose Codex only over adding Claude, so that steward's
checks come from a different model family than the Claude work agents and Claude usage
stays free for the work, accepting that the checks pause when Codex hits its limit.

## Context
OMP does the project work on Claude. steward needs a model for its chief of staff,
for quick checks when an agent stops, and later for the principal.

## Decision
Every steward model job runs on Codex. Each job's model is a setting, not hard-coded.

## Alternatives
- Claude only: the same family as the work agents, so its checks share their blind spots;
  it also uses up the Claude usage the work needs.
- Both: two sign-ins and two clients in v1 for no tested gain.

## Consequences
- abc's Claude sidecar is not copied.
- If Codex hits its limit, steward's checks pause.
- Adding Claude later follows abc's existing pattern.
```

## Evidence

- **The format has spread beyond architecture.** Olaf Zimmermann, "[ADR = Any Decision Record?](https://ozimmer.ch/practices/2021/04/23/AnyDecisionRecords.html)", and [MADR](https://adr.github.io/madr/), the most common template, which called itself "Markdown Any Decision Records" in version 3.
- **Records help with accountability and memory, not defects.** In the knowledge base, a study of 88,052 pull requests found no protective effect against defects from spec artifacts, though it mostly measured links to tickets (`dossiers/spec-artifacts-pull-requests-do-not-reduce-defects.md`). The value here is knowing why, and having Chris's sign-off on record.
- **Why Chris confirms the draft.** When a model-written summary stood in for what the person actually asked, it was taken as broader authority in 21 of 30 cases (`dossiers/authorization-across-context-compaction.md`). Chris's confirmation is what gives the clean draft its authority.

## Slices

Checkpoint: at the end, after both slices.

1. **Sessions state their outputs and sign-offs.**
   - Changes: `process.md` gets the rule; the session goals and prompts (`orient`, `refine-idea`, `build-slice`, `fresh-start`, `migrate-docs`) ask what Chris validates and when, and stop at that sign-off.
   - Exit state: starting any of them, the agent states its outputs and Chris's sign-off points before working, and stops at the sign-off.
2. **Decision records.**
   - Changes: `process.md` documents decision records, and a short shared file gives the format. Updated: `refine-idea`, `build-slice` (docs step, checkpoint hand-off and idea retirement), `migrate-docs`, `define-vision`, `curate-ideas` and `fix-bug`.
   - Exit state: reading the playbook, Chris can tell where a decision lives at each stage and what a record looks like, and retiring an idea drafts its records for him to confirm.

## What's open

- Nothing blocks building. Whether one sign-off ending a session costs too much re-reading, and how often decisions qualify for records, will show in the first real runs.
