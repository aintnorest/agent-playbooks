---
name: define-vision
description: Create or sharpen a small, durable product vision in conversation with the person. Use for a new product, a rebuild, or an existing vision that no longer gives clear direction.
---

# Define vision

**Goal:** The product has a small, durable vision that expresses the person's intent and guides later decisions.
**Done when:** The person has OK'd the draft, it is saved in the agreed place, and it gives clear direction without becoming requirements.
**Stop and return early when:** A necessary source is inaccessible, the person ends the conversation, or the request changes only a feature; return what is known and the smallest decision needed. Decisions raised during the conversation are turns in it, not reasons to stop.
**Returns:** The vision's path and what changed, or the unchanged vision and why; any material that belongs in idea docs instead.
**Not this job:** Requirements, technical design, feature selection, priorities, scheduling, or implementation.

## Start with what is known

Read the [process](../../process.md) and follow the standing [communication instruction](../../standing/user-communication.md); read it if it is not already loaded. If these links don't resolve, both live under `~/development/projects/agent-playbooks/playbooks/software-factory-v2/` in a local checkout.

Read the existing vision and relevant repository instructions, idea docs, supplied sources and product decisions before asking questions. If the project still has heavy docs (requirements, system designs), read them as sources; converting them is `migrate-docs`. For a rebuild, read the old system's lessons and postmortem: carry forward durable principles, not its implementation by default. Distinguish the person's decisions from your interpretations and claims the evidence does not establish; when another document claims a vision decision the vision doesn't record, raise it.

Use the existing vision's location, or `docs/product-vision.md` if none exists. State that call; do not create competing versions.

## Have the conversation before writing

Pull out the person's intent rather than inserting yours. Follow their thread, not a questionnaire. Ask only what changes the vision and cannot be found in the repository or sources. An open question can uncover intent; when a decision is needed, bring concrete candidates and a recommendation under the standing instruction. Make and state the editorial calls that are yours; product direction belongs to the person.

For an existing vision, open the conversation with its weaknesses: consequential vagueness, unobservable success, contradictions, methods standing in for outcomes, and requirements creeping in. Explain the real decision each weakness leaves unclear and propose the smallest correction; leave sound content alone. No rewrite merely to match a template.

Play back the substance, including any proposed interpretation, and wait for agreement before drafting. Do not edit files during this conversation. Agreement on substance permits a draft in chat, not a saved document.

## Keep the vision small

Use short sections in the project's own language; these are content areas, not a mandatory template:

- **What it is:** why the product exists and what better situation it creates.
- **Who it serves and why:** target users and their underlying problems, separate from proposed solutions.
- **Principles:** durable product-wide rules, with a brief reason where useful. Rules for a single feature belong in the product decisions, not here. Each should help choose between real alternatives.
- **Boundaries and non-goals:** meaningful directions the product will not take, not work you decided to postpone.
- **Success signals:** observable, lasting outcomes that distinguish improvement from failure, not feature acceptance or delivery targets.

Keep it readable in a few minutes. Features, product requirements and technical limits belong in idea docs; architecture and implementation detail do not belong here. Return misplaced material for `curate-ideas` rather than losing it or silently moving it.

## Show, then save

Show the complete draft and ask for the person's OK to save it. If the change doesn't come from an idea in progress and it makes an entry in the [product decisions](../../templates/product-decisions.md) out of date, or turns down an option worth keeping under the process, draft that edit and show it with the draft for the same OK; a decision from an idea in progress stays in that idea until it's retired. If they request changes, show the revised draft for OK; do not silently change agreed content. Save only the accepted text, and any accepted product decision edits, keeping the file's existing conventions, such as its header and the section headings other documents link to. Report the path, the substantive changes and any documents that cite the vision and may now need updating, without editing them; then stop and do not start the next step.
