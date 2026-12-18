# Decision record

A decision record keeps why a lasting decision was made, and what was turned down, after its idea doc is gone. The [process](../process.md) says which decisions get one and where the rule itself lives.

- **File:** one per decision, never a running log, at `docs/decisions/YYYYMMDD-HHMM-<slug>.md`. No running numbers: agents committing in parallel give two records the same number. A project with older records in another form, such as numbered ADRs, still gets new ones in this format; `migrate-docs` moves the old ones.
- **Length:** under a page. Leave out empty sections.
- **Wording:** the agent drafts it clearly and the person confirms it before it's kept; their casual wording is never committed. If a record turns out to lose something, the fix is more context in the record.
- **Status:** `Proposed` while it awaits the person's confirmation on an unmerged branch, then `Accepted`. Once accepted, what a record says never changes; only its status is updated. Reorganizing is fine, such as moving or renaming it, or putting an older record into this format during a migration, as long as its meaning stays the same and every link to it is updated. A change of mind is a new record that names the old one in `supersedes`, and the old one's status becomes `Superseded by <file>`.

It has:

- A header with status, the date the decision was made, who decided (the person, or the agent with who accepted it), who drafted it and from which idea (or alongside which vision edit, or migrated from which old file), what it supersedes, and where the rule lives (one or more documents). The file name uses that date and the time the record was first committed.
- A one-sentence summary: "For X, we chose A over B, so that C, accepting D."
- Context, Decision, Alternatives (each with why not), and Consequences.

## Example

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
