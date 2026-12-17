# Fresh start: a new product or rebuild

**Goal:** Establish this product's direction, give everything already known a home, and help me choose the first thin end-to-end slice.
**Done when:** The vision is agreed and saved through `define-vision`; every source item has a home in an agreed idea doc or the vision, or is not kept with a reason, shown in the report through `curate-ideas`; I have chosen the first slice and agreed to its record in its idea doc; you have not started `refine-idea` or building.
**Stop and return early when:** A necessary source is inaccessible, I end the conversation, or a decision only I can make blocks further work; return completed work, coverage limits and the smallest decision needed. Ordinary questions and approvals are turns in the conversation, not reasons to abandon the goal.
**Returns:** The vision and idea links, where every source item landed or why it wasn't kept, the chosen first slice and how I can check it, and any remaining unknowns.
**Not this job:** Refining ideas, detailed requirements or design, a roadmap, experiments, implementation, or carrying an active project's documentation forward (that's `migrate-docs`).

## Keep the session recoverable

Read the [process](../process.md), [define-vision](../skills/define-vision/SKILL.md), [curate-ideas](../skills/curate-ideas/SKILL.md) and [user-communication](../standing/user-communication.md). If the links don't resolve, use the same paths under `~/development/projects/agent-playbooks/playbooks/software-factory-v2/` in a local checkout.

At the start, create a journal in my scratch area, or a temporary folder if its location is unknown. Copy in everything from this starting message needed later, including intent and source locations. Keep the source inventory, decisions, approvals and progress there. After any compaction, re-read the journal, process and both skills before doing anything else.

## Gather, agree, then choose

Before gathering, tell me what this session hands over (the vision, idea docs with the source accounting, and the chosen first slice) and when I validate them; if this message doesn't say, ask me. The session ends at the sign-off we settle on here; approvals the skills need along the way don't end it.

1. **Check this really is a fresh start.** If the project already has active work, such as approved requirements or design docs or work in progress, stop and say so before anything else: that's a return to a project, which `orient` handles. Restarting on top of it is my call, not yours.
2. **Gather the sources.** Read the project's instructions and existing docs, my intent, research and spike answers. For a rebuild, include each earlier attempt (its system, documents, postmortem, salvageable parts, known gaps and reference data); an earlier attempt's documents are sources to learn from, not docs to keep in sync. Inventory the sources before extracting their distinct lessons, requirements, hard cases and open questions. Use read-only sub-agents for large sources if available; reconcile their findings yourself. Name unread material rather than implying coverage.
3. **Run `define-vision`.** Follow its conversation and approval gates, then save the agreed vision. Carry its returned material forward into curation; completing this skill ends the stage, not this goal.
4. **Run `curate-ideas` on everything known.** Follow its agreement gates and account for every source item, including what the vision already holds. Keep breadth up front and depth for later; don't turn each idea into a specification. Keep the accounting in the session report, not a separate map file.
5. **Recommend the first slice and let me choose.** Offer real alternatives and your recommendation under the communication instruction. Aim for the thinnest demonstrable path from start to finish, not a technical layer. For a rebuild, it runs on the hardest real input known from any earlier attempt and includes whatever check their lessons say matters most, rather than deferring it. Say what I can do and observe to check the result. Once I choose and approve the wording, record that slice and its checkable exit state in its idea doc; don't refine the rest or start building.
6. **Report and stop.** Return the links, source-item accounting, chosen slice and check, remaining unknowns and coverage limits. If earlier attempts left documents behind, list them with what now covers each, so I can decide whether to retire them. Keep this readable on a cold return to the project. Refining the first slice's idea starts in a new session from these outputs.

This is a conversation, not a document dump. Apart from the scratch journal, write nothing to the project before my agreement under the skills' gates. Product choices and priorities are mine.

## What I am starting

- Product or outcome:
- New product or rebuild:
- Source locations (intent, old system, postmortem, reference data, research, spike answers):
- What I validate and when (you'll ask if blank):
