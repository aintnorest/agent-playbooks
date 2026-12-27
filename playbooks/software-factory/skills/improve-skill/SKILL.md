---
name: improve-skill
description: Improve playbook guidance from evidence in real runs or research. Use periodically to review a skill, prompt, goal, standing instruction or process section, agree the smallest supported edits, and check them against known runs.
---

# Improve a skill

**Goal:** Playbook guidance improves from observed results, without losing behaviour that already works.
**Done when:** Evidence is accounted for, the person has agreed each edit before it is made, affected consumers are consistent, and changed guidance has been checked against a real input and linted, with any verification limits explicit.
**Stop and return early when:** Required sources are inaccessible, evidence cannot support a correction, or the person ends the review; return supported findings, completed work and the smallest missing input. Agreement is a conversation turn, not a reason to abandon the review.
**Returns:** Scope and evidence window, findings and confirmed behaviour, outside owners and coverage limits; then either the proposals awaiting the person's agreement, with before/after and evidence, or the agreed edits with their run comparison and lint results.
**Not this job:** Preference-driven rewrites, project or harness repairs, product decisions, or changing work already in flight to a new process.

Read the [process](../../process.md) and follow [user-communication](../../standing/user-communication.md); read that instruction if it isn't already loaded. Links that don't resolve use the same paths under `~/development/projects/agent-playbooks/playbooks/software-factory/` in a local checkout. After compaction, re-read this skill, the process and any journal before continuing; never infer agreement from a summary.

## Scope and gather

1. **Set the boundary.** Name the skills, prompts, goals, standing instructions or process sections under review, their intended outcomes, and the evidence window. Evidence means real runs—the harness's session transcripts, sub-agent reports, the person's corrections and rejections, journals—or research. A hunch or preference is not evidence.
2. **Collect records.** Read [the evidence procedure](references/evidence.md) before gathering. Each record needs a pointer, a one-sentence observation and the revision of the text that ran. For a large window, use read-only sub-agents on disjoint groups of runs if available; reconcile their records yourself. Keep records, provenance, findings, proposals and approvals in a scratch journal when needed for a long review, not in process.md.
3. **Assign owners.** For each finding choose this skill, another playbook file, the project, the harness or the model; name the file when playbook-owned. Only playbook-owned problems justify playbook edits. List the rest separately with evidence; don't compensate for them by adding playbook rules without evidence of a playbook cause.

## Diagnose and agree

4. **Trace results to text.** For every material success or failure, identify the exact text that caused or enabled it and its consequence against the intended outcome. Say when causation is unknown. Preserve successful behaviour and disagreements; judge evidence, not agreement, confidence or finding count. Check a claimed failure and its proposed remedy separately. The person's reported observation is evidence, not something to dismiss because a replay differs.
5. **Propose the smallest correction.** Search the playbook repository for every other file that links to or reuses changed text, and check the proposal against those consumers; name copies outside it, such as prompts pasted into sessions, as a coverage limit rather than hunting for them. If changing guidance structure, read [the editing procedure](references/editing.md) first. Research only material uncertainties about a technique, capability or causal claim; prefer primary sources and retain task, model, interface, metric and revision limits. Research does not erase contradictory run evidence.
6. **Get agreement before editing.** Show the before and after for each proposed edit, its supporting records, expected effect and affected consumers. Write nothing to playbook files until the person agrees to that edit's substance; one agreement may cover a batch. Keep rejected proposals and their reasons distinct from agreed changes. Zero supported edits is valid.

## Apply and check

7. **Apply only agreed edits.** For flow changes, change process.md first, then skills and prompts using the changed step names and any other affected consumers. Work in flight keeps its starting process until its next boundary. The `build-spike-stabilize` idea in `docs/ideas/` is a proposal awaiting real-run evidence, not authority to change process.md; apply that evidence here when it exists.
8. **Compare with the original run.** Re-run changed guidance on a real input from the evidence, as a dry run and read-only wherever it touches projects. Record the input, guidance revision, environment, expected correction and actual result beside the original observation; check preserved successful behaviour too. Don't claim a dry run proves actions it did not execute. If no safe replay is possible, or a research-led change has no matching run, say exactly what remains unchecked. Run the repository's lint for changed files and fix lint failures without broadening the agreed edit.
9. **Finish with evidence.** Report changes, their reasons, the comparison and lint results, outside owners and remaining limits. When committing, say why in the commit message and cite the evidence; process.md holds only the current process, not review history. Don't claim a commit was made when the session forbids one.
