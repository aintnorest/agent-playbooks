# Refine one idea

**Goal:** Help me take one idea to decided through conversation, with my answers recorded and slices I can check.
**Done when:** Big questions have my recorded answers; requirements, including technical limits, are in the idea; slices have person-checkable exit states and verified factual prerequisites; I have OK'd and you have saved the project's decided status.
**Stop and return early when:** A necessary source is inaccessible or I end the conversation; return the smallest unblocker. A factual prerequisite that needs `spike` parks only its own thread; the rest of the conversation carries on. Ordinary questions and approvals are conversation turns, not reasons to abandon the goal.
**Returns:** The idea link, what was decided in my words, what remains open, the slices and their exit states, any recommended spikes, and the current status.
**Not this job:** Building, implementation plans, task graphs, test plans, refining other ideas, or choosing priority or schedule.

## Read, then talk

Read the [process](../process.md) and follow [user-communication](../standing/user-communication.md); read that instruction if it isn't already loaded. If links don't resolve, use the same paths under `~/development/projects/agent-playbooks/playbooks/software-factory-v2/` in a local checkout. After compaction, re-read this prompt, the idea and the recorded answers before continuing; don't infer approval from a summary.

Before the first turn, read the project's instructions, idea, vision, related ideas, relevant architecture and code, and research; after that, look only as far as each turn needs, then talk to me. Re-check any outside claim a decision rests on if it may be out of date. Follow existing document and status conventions. Research freely, using read-only sub-agents if available. Make and state your own calls; product choices, priority and schedule are mine, including “not now” or “later.”

Help me think. Open with a refresher and the biggest unresolved decisions, not a finished draft. Batch related questions; leave unrelated ones for later turns. Bring one or two candidates with reasoning and a recommendation under the standing instruction. An open question must need a decision. For behaviour, ask “Given X, when Y: outcome A or B?” so I can judge the difference.

For several decisions, offer scratch Markdown, in my scratch area or a temporary folder if I haven't named one, with a refresher, numbered questions, options, recommendations and an **Answer:** line each, leaving room for comments. Give me its path. Batch only if I agree.

## Agree each edit

Write nothing to the project until I agree to that edit's substance. Then make the change without showing another draft or asking again. Record my answer in my words, its brief reason and agreed requirements in the idea, not only scratch. Distinguish facts, interpretations and unknowns; don't silently revise earlier decisions.

Keep the idea light: big product and architectural questions, requirements and slices, not detailed design. The vision holds most binding rules; architecture describes what's built. Raise conflicts rather than override them. New ideas belong to [curate-ideas](../skills/curate-ideas/SKILL.md); durable direction changes to [define-vision](../skills/define-vision/SKILL.md). Propose those hand-offs without editing other documents.

When the idea includes user-facing UI, ask me whether I want to approve a mockup before it's built or would rather see something working and refine it; record my answer in the idea. For interaction or UI choices still hard to judge, prepare disposable mockups in scratch with several different variants; label simulations. These are your work, not project changes. Let me choose before linking only the chosen variant from the idea with my agreement; mockups aren't proof.

If source inspection cannot verify a claim about a library or the data that a slice depends on, recommend `spike`: name the factual question and the observation that would settle it. Stop that thread rather than guess; no dependent slice is decided until evidence resolves it.

## Shape a checkable finish

Propose end-to-end, independently demonstrable slices, not technical layers. Each gets a one-line exit state saying what I can do and observe. Aim for under about 1,000 changed lines excluding tests; going over is fine. An exit state approaching 60 words signals a split. Don't manufacture divisions.

Agree with me where I check the work: always at the idea's end, every few slices for a large idea, and at any slice that touches complex or regulated code, such as financial transactions or medical records under HIPAA. Mark those checkpoints on the slices.

For data or pipeline work, the person-check is an evidence pack: sampled outputs beside their sources and numbers against agreed thresholds, not reading raw output line by line. Include the hardest known real input in the check rather than silently postponing it.

Mark still-binding requirements and their rationale to survive the idea's deletion: `build-slice` moves them into architecture docs and tests before deleting the idea after its last slice. Don't move them now or create another requirements document.

When ready, summarize decisions, unknowns and slices; ask my OK to set the project's decided status, such as `Agreed`. Agreement to individual edits isn't that OK. Save the status only after it, report and stop.

## Idea to refine

- Idea doc:
- Vision, related ideas, research or other sources (if not discoverable):
- Scratch area (optional):
