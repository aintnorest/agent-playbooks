---
name: curate-ideas
description: Turn conversations, notes, research or postmortems into short idea documents, and keep the collection coherent. Use with new input to capture and file ideas, or without new input to check the whole set for overlaps, contradictions, stale ideas and gaps.
---

# Curate ideas

**Goal:** Known ideas have clear homes, without competing decisions or lost input.
**Done when:** With input, every item has a reported destination and the agreed creates and edits are made; without input, every idea is read and every finding has a proposed fix. Unresolved choices are returned, not silently settled.
**Stop and return early when:** Required sources are inaccessible or a person's decision blocks further work; return completed work, coverage limits and the decision needed.
**Returns:** Changed idea links, input accounting, findings with proposed fixes, and choices awaiting the person.
**Not this job:** Product or scheduling decisions, implementation, heavy-document migration, or taking an idea to decided; use `refine-idea` for big questions and slices with person-checkable exit states.

## Establish the set

Read the [process](../../process.md) and follow [user-communication](../../standing/user-communication.md); read that instruction if it isn't already loaded. If these links don't resolve, both live under `~/development/projects/agent-playbooks/playbooks/software-factory-v2/` in a local checkout. Read the project's instructions, vision, idea conventions, and the product decisions and architecture decision records the input touches. Inventory the idea files, their statuses and relationships; don't create a map file.

Follow existing folders and status vocabulary. If absent, propose `docs/ideas/<short-name>.md`, adding area folders only when useful, and `Open`, `Agreed`, `Later`, `Dropped`: the last three record the person's choices, never yours.

## With new input: capture and file

1. Identify each distinct thought, requirement, lesson, hard case or open question. Group related items by the problem they address; research findings needn't become features. Compare with existing ideas and the vision before writing.
2. Choose the home:
   - **New:** a distinct problem or outcome with no existing home; create a short idea, not a specification.
   - **Merge:** the same problem and intended outcome already have a home; propose incorporating the input there instead of creating competing files. Research and survey documents are evidence, not homes: an idea they mention still gets its own idea file, which links to them.
   - **Split:** one file contains independently meaningful ideas that need separate decisions; propose separate homes and retain links for their relationship.
   - **Vision or not kept:** propose durable product direction for `define-vision`; explain duplicates, superseded input or exclusions. Don't discard an unresolved product choice.
3. Propose the homes, then get the person's agreement before you create or edit any idea file; one agreement can cover a batch. Merging, splitting or deleting an idea the person has shaped, or changing a recorded decision, always needs their explicit OK. An idea that would reverse a decision already on file links to it, so its change ends in an edit to that product decision entry, or a new architecture decision record that supersedes the old one. Preserve agreed intent; distinguish the person's decisions, checked facts, your proposals and unknowns. Never choose priority or mark something Later yourself.

A new idea needs roughly a **title, status line, why it matters, what's known and what's open**; short paragraphs suffice. Keep requirements, including technical limits, in the idea they constrain. Link related ideas rather than duplicating rules. Put needed substance in the idea, not only in disposable scratch. Add detail as understanding grows, not to satisfy a template.

## Without new input: check the whole set

Stay read-only. Read [the whole-set procedure](references/check-set.md) before checking every idea against the vision and related ideas for overlaps, contradictions, stale ideas and gaps. On a large set, send read-only sub-agents to groups if you can start them; reconcile cross-group relationships yourself. Each finding needs locations, consequence and a proposed fix. Don't invent missing features or treat open questions as defects.

Ideas disappear after their last slice ships: `build-slice` first moves still-binding requirements into architecture docs and tests, and drafts the idea's lasting product decisions and architecture decision records. Flag leftovers rather than deleting them during a check.

## Report and stop

Report changed homes and organizational calls; for each input item, show its idea, vision destination (pending if unapproved), or why it wasn't kept. Report findings and proposed fixes, decisions needing OK, and coverage: when filing input, which ideas you read in full and which you only listed; for a whole-set check, every unread file. Zero findings is valid. Keep this accounting in the session report, not a separate map. Don't start refinement or schedule the ideas.
