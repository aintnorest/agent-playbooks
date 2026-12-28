# Software factory: process

This file owns the flow: which steps exist, their order, where work enters, and how each step reaches the agent. Skills, prompts, goals and standing instructions own how one step is done, and refer to steps by the names here. Change the flow here first.

Files: `standing/` for standing instructions, `prompts/` for prompts, `goals/` for goals, `skills/<name>/SKILL.md` for skills in the open skill format, and `templates/` for document formats that several steps share.

## Steps, in order

1. `spike`: answer one factual question with a disposable experiment, before anything depends on it.
2. `fresh-start`: for a new product or a rebuild, establish the vision with `define-vision`, turn everything already known into idea docs with `curate-ideas`, and choose the first thin end-to-end slice. The session's report shows where each source item landed.
3. `define-vision`: create or sharpen the product vision: purpose, target users and their problems, principles, non-goals and success signals.
4. `curate-ideas`: turn a stream of thoughts into idea docs and keep the set in order: one idea per file, merged or split so they don't overlap, and consistent with each other and the vision. With no new input, it checks the whole set.
5. `refine-idea`: take one idea to decided, in conversation with the person: big questions answered, and slices that each have a one-line exit state a person can check. The person chooses how far planning goes before they sign it off. No edits before the person agrees.
6. `build-slice`: build one decided idea's slices, one at a time, on the idea's branch. The person checks the work at the checkpoints they choose, always including the idea's end and any slice that touches complex or regulated code, such as financial transactions or medical records under HIPAA. At each checkpoint they read the pull request or diff since the last one, try it and say OK, and only then does it merge to main. Per slice: an orchestrator writes a contract with proof items before any code; a separate test writer writes acceptance tests from the contract alone; implementers build to it; proof comes from the running product or real data; narrow reviewers on a different model family, re-run only when the fixes give a reason and never by count. Before each checkpoint, the reviewers look at all its slices together. The hand-off at each checkpoint gives the person enough understanding of what was built to own it. The idea's last slice moves any requirement that still binds into the architecture docs and tests, drafts the idea's lasting product and architecture decisions in their separate homes, and deletes the idea doc; the person confirms those drafts at the idea's final checkpoint.
7. `migrate-docs`: once, at a natural boundary, move a project's heavy docs onto the light set: keep the vision, write architecture docs for what's built, turn unbuilt planned work into idea docs, and retire the old docs only after an inventory and a separate review show nothing still relevant was lost.
8. `fix-bug`: at any time, reproduce, confirm the cause with evidence, and prove the fix.
9. `improve-skill`: periodically, change a skill or this file, but only from evidence in real runs or research.

`user-communication` applies to every step and every report to the person: see [standing/user-communication.md](standing/user-communication.md).

## Where work enters

**Starting fresh.** The start is obvious, so no orientation is needed, unless the project already has active work in it; then it's a return to a project.

- A proof of concept: `spike`. Keep the answer, not the code.
- A new product or minimum viable product: `fresh-start`.
- A rebuild: `fresh-start`, using the old system and its postmortem as sources. The first slice runs on the hardest known real input.

**Returning to a project.** Run [orient](prompts/orient.md).

- Work in progress, including the next planned part of a feature that is already decided: resume the plan governing it, in that plan's own terms. At a natural boundary, such as the end of a slice, `migrate-docs` becomes an option for the person to choose; never mid-flight.
- Next feature, light docs (small vision, architecture of what's built, idea docs): `refine-idea`, or `build-slice` if the idea is already decided and sliced, whatever the project calls that state.
- Next feature, code without docs: `refine-idea`. Write only what the feature needs: a short architecture note for the area touched, and vision decisions the feature depends on.
- Next feature, heavy docs (vision, requirements, system design, technical designs, plans): `migrate-docs` once, then continue as light docs.
- Something broke: `fix-bug`.

## Sessions and sign-offs

- Every session makes its outputs clear before work starts: what it will hand over, what the person validates, and when. A session can have more than one output.
- The person chooses what they validate and when, for each piece of work. For planning, that's how far planning goes before they sign off: only the decisions and slices, or also each slice's contract and test plan. For building, it's where they want the check-ins before a merge. When they haven't said, the session asks them. The minimum checkpoints stay: the idea's end, and any slice that touches complex or regulated code.
- A sign-off is the person validating a session's output; agreeing to an edit along the way isn't one. Signing off a plan sets the idea's decided status, with the date. Signing off a build is the person's OK, followed by the merge to main.
- A session ends at the sign-off it was set up for. Work after a sign-off starts in a new session from the signed-off outputs, not from the conversation. `orient` ends at the person's choice, and the chosen work starts in a new session with the goal `orient` drafted.

## Documents

- **Product vision:** small and durable; the lens for every step, and the home of product-wide principles that bind future work.
- **Idea docs:** start short and get refined over time; requirements (including technical limits) and slices once shaped; deleted after the last slice ships. While an idea is in progress, its doc holds every decision made on it: the person's answers, and the agent's significant technical choices that the person accepts at a checkpoint.
- **Architecture docs:** what is built, written as slices land, including requirements that still bind it.
- **Product decisions:** what the product does for people or promises them, with the reasons and the options turned down, in the [product decisions format](templates/product-decisions.md). One file per feature, plus a shared file for decisions that cross features. They're edited in place, so they hold only what's in force now.
- **Architecture decision records (ADRs):** why the product is built the way it is, and the options turned down, in the [ADR format](templates/architecture-decision-record.md). One file per decision, which never changes once accepted; a change of mind is a new record that supersedes the old one.
- **Project rules (optional):** guarantees the project enforces, such as lint, CI or instructions in AGENTS.md; not decisions. The environment enforces them, not this playbook.

### Which decisions are kept, and where

**Only lasting ones.** A decision is lasting when it sets something later work must follow, and either a real alternative was turned down or it would be costly to undo. Most aren't: answers that stop mattering once the idea ships, choices about the working process such as sessions and sign-offs, and anything still being iterated on stay in the idea doc and go with it.

**Product or architecture.** Ask whether someone using the product could notice or care if the decision changed, however it's built. If so, it's a product decision, even when it came up during technical work: "settings don't record who changed them" is product; "settings live in SQLite" is architecture. When a decision is both, split it: the product entry says what and why, and the ADR links to it and says how. A product decision never goes in an ADR or an architecture doc because there's no product file for it yet; create the file.

**Which document to follow.** While an idea is in progress, its doc holds its decisions. After that, reviewers judge changes against the current rule:

- A product rule is in the vision when it's a product-wide principle, otherwise in the product decisions.
- An architecture rule is in an architecture doc. An ADR is history, not the rule: replacing an architecture decision means updating the architecture doc and adding the new ADR.

**When they're written.** The agent drafts each one clearly, and the person confirms it before it's kept. An idea's lasting decisions are drafted when it's retired and confirmed together at its final checkpoint. A slice that changes a product decision already on file updates that entry with the slice's docs, and the person confirms it at the next checkpoint. A vision change made outside an idea updates the product decisions it affects alongside the vision edit.

## How each step reaches the agent

What matters is when the content enters the agent's context, whether it survives compaction, and what it costs on every turn.

- **Standing instruction:** `user-communication`. Always loaded through the harness's personal instructions, and it survives compaction. It costs context on every turn, so it stays around ten lines. The decision structure itself belongs in the harness's decision tool where that tool can check it.
- **Goal:** the session's objective, in the five-part shape below, handed to the harness's goal feature. It survives compaction and keeps the session going. Used for sessions likely to run long enough to compact: `fresh-start`, `migrate-docs` and `build-slice`. Their detailed procedures live in skills and files the goal tells the agent to re-read.
- **Prompt:** `orient`, `refine-idea`. Pasted to start a session. Compaction summarizes it, so its goal should tell the agent to re-read anything it must keep.
- **Skill:** `spike`, `define-vision`, `curate-ideas`, `fix-bug`, `improve-skill`; for `build-slice`, the orchestrator's procedure and one skill per sub-agent role (writing acceptance tests, implementing to a contract, each review lens). Loaded only when the step or sub-agent needs it.
- **File re-read:** this process, the session journal, idea docs. Durable memory across compaction, when the goal says to re-read it.

## Goals and hand-offs

Every session goal, skill and sub-agent hand-off states five parts: **Goal; Done when; Stop and return early when; Returns; Not this job.** A harness goal feature such as `/goal` keeps a session going, and its done-when is what that judgment is made against. Sub-agents get theirs in the hand-off, because they have no goal feature of their own; a reviewer's are in the lens skill its hand-off names.

## Changing the process

- Change this file first, then the skills and prompts that use the step names you changed. Steps are identified by their names here.
- Change it from evidence: a real run where the process failed or slowed the work, or research.
- Work in flight keeps the process it started under and adopts a change at its next boundary.
- Say why in the commit message. This file holds only the current process.
