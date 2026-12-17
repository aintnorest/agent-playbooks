# Migrate docs: heavy documents to the light set

**Goal:** Move this project's heavy docs onto the light set once, at a natural boundary, without losing anything still relevant.
**Done when:** The vision has my OK, kept as is or trimmed through `define-vision`; unbuilt ideas have passed `curate-ideas`' agreement gate; architecture describes the code as it is; every old section has a new home or a stated drop reason; I have reviewed the inventory and diff and approved retirement before it happens; nothing reaches main without my OK.
**Stop and return early when:** The project isn't using heavy docs, a slice is mid-flight, recent doc edits may belong to another session, necessary evidence is inaccessible, or my decision blocks further work; return findings, coverage limits and the smallest decision needed. Ordinary questions and approvals are conversation turns, not reasons to abandon the goal.
**Returns:** New document links, the old-section inventory, decisions needing me, contradictions between documents and code or other documents, coverage limits, and how retained rationale stays reachable.
**Not this job:** Redesigning the product, refining ideas, building, fixing code, or deciding priorities or schedule.

## Keep the session recoverable

Read the [process](../process.md), [define-vision](../skills/define-vision/SKILL.md), [curate-ideas](../skills/curate-ideas/SKILL.md) and [user-communication](../standing/user-communication.md). If the links don't resolve, use the same paths under `~/development/projects/agent-playbooks/playbooks/software-factory-v2/` in a local checkout.

Create a journal in my scratch area, or a temporary folder if its location is unknown. Copy in the starting intent and source locations; keep the inventory, evidence, decisions, approvals, branch or worktree, and progress there. After compaction, re-read the journal, process and both skills before doing anything else.

## Account for the old set before retiring it

Before inventorying, tell me what this session hands over (the new docs, the old-section inventory, the diff and the retirement) and when I validate them; if this message doesn't say, ask me. The session ends at the sign-off we settle on here; approvals along the way don't end it.

1. **Check the boundary first.** Read project instructions, docs and recent repository activity. Confirm heavy docs exist and no slice is in progress, including work on another branch or worktree. If work is mid-flight, stop: resume its governing plan, not this migration. If docs changed in the last hour or so and another session may own them, stop until ownership is confirmed.
2. **Inventory the sources.** Include the vision, product requirements, architecture and system designs, per-slice technical designs, implementation plans, decision records, review/approval ledgers and task trackers, plus the current code. Account for every section and each distinct still-relevant statement within it. For large sets, use read-only sub-agents if you can start them; give each the process's five-part hand-off, a bounded source set and a request for locations, proposed homes, contradictions and unread material. Reconcile their findings yourself.
3. **Separate built from intended.** Check architecture claims against code, not design prose. Preserve still-binding requirements and technical limits: invariants and thresholds, data contracts and schema versions, canonical encoding, and obligations handed to later slices. Built contracts belong in architecture; unbuilt obligations belong with their ideas. Record code locations and unchecked claims in the journal. Code establishes what exists, not permission to discard a requirement; product intent is mine. Surface conflicting docs, unsupported claims of vision decisions and dubious superseded labels rather than silently choosing a winner.
4. **Write in isolation.** Use a separate branch or worktree; follow existing document locations and state your editorial calls. Write architecture for what's actually built, including its still-binding requirements and limits; this drafting is your work for my review. Keep the vision, using `define-vision`'s existing-vision path only to trim misplaced material with my OK. Run `curate-ideas` on planned but unbuilt work and displaced requirements, preserving their limits through its agreement gate. Completing either skill ends that stage, not this goal.
5. **Review, then retire.** Show me the inventory as old document/section → new home or drop reason, and the complete diff. Slice-local mechanics such as task graphs and review ledgers needn't remain active, but extract durable substance first. Keep useful decision rationale reachable in the new docs or an archive, or identify the git commit and old path if history suffices; never rely on uncommitted history. Keep an existing decision log as frozen history, unedited: move the rules in it that still apply into the vision or architecture docs, and give new decisions their own [decision records](../templates/decision-record.md). Retire old docs only after every relevant statement is accounted for and I explicitly approve retirement. Land nothing on main before my review and OK.
6. **Report and stop.** Return the inventory and links, unresolved decisions and contradictions, unread sources and code-check limits, retirement status and rationale retrieval details. No refinement or implementation follows automatically; they start in new sessions from the migrated docs.

## What I am migrating

- Project and source locations:
- Completed slice or other natural boundary:
- What I validate and when (you'll ask if blank):
- Scratch area:
