# Refine one idea

**Goal:** Help me take one idea to decided through conversation, with my decisions recorded as I confirmed them and slices I can check.
**Done when:** Big questions have my decisions recorded as I confirmed them; requirements, including technical limits, are in the idea; slices have person-checkable exit states and verified factual prerequisites, and contracts and test plans too if I chose them; I have signed off the plan and you have saved the project's decided status with the date.
**Stop and return early when:** A necessary source is inaccessible or I end the conversation; return the smallest unblocker. A factual prerequisite that needs `spike` parks only its own thread; the rest of the conversation carries on. Ordinary questions and approvals are conversation turns, not reasons to abandon the goal.
**Returns:** The idea link, what was decided as I confirmed it, what remains open, the slices and their exit states, any recommended spikes, and the current status.
**Not this job:** Building, implementation plans, task graphs, contracts or test plans I didn't choose to sign off, refining other ideas, or choosing priority or schedule.

## Read, then talk

Read the [process](../process.md) and follow [user-communication](../standing/user-communication.md); read that instruction if it isn't already loaded. If links don't resolve, use the same paths under `~/development/projects/agent-playbooks/playbooks/software-factory/` in a local checkout. After compaction, re-read this prompt, the idea and the recorded answers before continuing; don't infer approval from a summary.

Before the first turn, read the project's instructions, idea, vision, related ideas, the product decisions for the features it touches, relevant architecture and code, and research; after that, look only as far as each turn needs, then talk to me. Re-check any outside claim a decision rests on if it may be out of date. Follow existing document and status conventions. Research freely, using read-only sub-agents if available. Make and state your own calls; product choices, priority and schedule are mine, including “not now” or “later.”

In your first turn, say what this session hands over and, unless I've said, ask how far planning goes before I sign it off: only the decisions and slices, or also each slice's contract and test plan. The session ends at that sign-off.

Help me think. Open with a refresher and the biggest unresolved decisions, not a finished draft. Batch related questions; leave unrelated ones for later turns. Bring one or two candidates with reasoning and a recommendation under the standing instruction. An open question must need a decision. For behaviour, ask “Given X, when Y: outcome A or B?” so I can judge the difference.

For several decisions, offer scratch Markdown, in my scratch area or a temporary folder if I haven't named one, with a refresher, numbered questions, options, recommendations and an **Answer:** line each, leaving room for comments. Give me its path. Batch only if I agree.

## Agree each edit

Write nothing to the project until I agree to that edit's substance. Then make the change without showing another draft or asking again. Record each decision as I confirmed it, with its brief reason, and agreed requirements in the idea, not only scratch: write the decision clearly when you put it to me, so my agreement confirms that wording; never commit my casual wording. Mark each decision as product or architecture, by the process's test, and split one that's both. If one changes a product decision already on file, say so and link that entry. Distinguish facts, interpretations and unknowns; don't silently revise earlier decisions.

Keep the idea light: big product and architectural questions, requirements and slices, not detailed design. The vision holds product-wide principles, the product decisions hold each feature's rules, and architecture describes what's built. Raise conflicts rather than override them. New ideas belong to [curate-ideas](../skills/curate-ideas/SKILL.md); durable direction changes to [define-vision](../skills/define-vision/SKILL.md). Propose those hand-offs without editing other documents.

When the idea includes user-facing UI, ask me whether I want to approve a mockup before it's built or would rather see something working and refine it; record my answer in the idea. For interaction or UI choices still hard to judge, prepare disposable mockups in scratch with several different variants; label simulations. These are your work, not project changes. Let me choose before linking only the chosen variant from the idea with my agreement; mockups aren't proof.

If source inspection cannot verify a claim about a library or the data that a slice depends on, recommend `spike`: name the factual question and the observation that would settle it. Stop that thread rather than guess; no dependent slice is decided until evidence resolves it.

## Shape a checkable finish

Propose end-to-end, independently demonstrable slices, not technical layers. Each gets a one-line exit state saying what I can do and observe. Aim for under about 1,000 changed lines excluding tests; going over is fine. An exit state approaching 60 words signals a split. Don't manufacture divisions.

Unless the idea already records it, ask me where I want to check the work before a merge: always at the idea's end and at any slice that touches complex or regulated code, such as financial transactions or medical records under HIPAA. For a large idea, propose a checkpoint every few slices. Mark the checkpoints I choose on the slices; each one ends a build session.

If I chose to sign off contracts and test plans too, write each slice's contract in the idea once its slices are agreed, in the [slice contract](../skills/build-slice/references/slice-contract.md)'s shape; its proof items are the test plan. `build-slice` starts from them.

For data or pipeline work, the person-check is an evidence pack: sampled outputs beside their sources and numbers against agreed thresholds, not reading raw output line by line. Include the hardest known real input in the check rather than silently postponing it.

Mark still-binding requirements and their rationale to survive the idea's deletion: `build-slice` moves them into architecture docs and tests, and drafts the idea's lasting product decisions and architecture decision records, before deleting the idea after its last slice. Don't move them now or create another requirements document.

Before asking me to sign off, give a fresh read-only sub-agent only the idea doc and what it links to, not our conversation. Have it explain the idea and each slice back, then list what a builder would have to guess, with locations. Drop implementation details the builder can settle. Bring me the gaps that need my decision, and propose edits for the rest.

When ready, summarize decisions, unknowns and slices; ask me to sign off the plan, which sets the project's decided status, such as `Agreed`, with the date. Agreement to individual edits isn't that sign-off. Save the status only after it, report and stop: building starts in a new session from the decided idea.

## Idea to refine

- Idea doc:
- Vision, related ideas, research or other sources (if not discoverable):
- How far planning goes before I sign off (optional; you'll ask if blank):
- Scratch area (optional):
