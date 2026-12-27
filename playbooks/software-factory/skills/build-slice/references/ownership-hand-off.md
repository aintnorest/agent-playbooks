# Hand-off: enough understanding to own it

Follow the standing user-communication instruction. This is an ownership briefing, not a permission ritual or a comprehension test. The person is responsible for what they ship; give them enough understanding to explain and defend this change. They ask if something is unclear.

Before code, post a short briefing: the slice's outcome, key choices and consequences, and what is deliberately not included. Proceed without an approval gate unless an unsettled product decision needs their answer.

Hand off at each checkpoint, only when implementation, required proof, checks, accepted fixes, docs and the whole-branch review are done for every slice since the last checkpoint; do not announce readiness while work remains. Lead with what works. Use these parts, briefly, slice by slice where that helps, with detail linked from the journal when needed:

1. **What it does and how it works.** Describe the behavior, the main parts and how they fit, and the boundaries it changes. Explain the thing before giving its path or ID.
2. **Decisions and trade-offs.** Name the agent's consequential implementation choices, why each was made and the alternative given up. Who owns something several features share is one: say in plain words what depends on what, such as "every app action passes through the agent-session feature, so changing that feature can break Projects". Distinguish these from the person's product decisions; unresolved product choices are blockers, not decisions to report after the fact. Record the significant choices the person accepts in the idea doc. At every checkpoint, show each product decision entry added, changed or removed. At the idea's final checkpoint, also show the drafted architecture decision records. List the two kinds separately, so the person can spot one filed in the wrong place; they confirm or correct them as part of their OK, and each confirmed ADR's status becomes `Accepted` before the merge.
3. **Risk and proof.** Explain what could break if merged. Include one compact `Merge danger:` line naming affected users, data and services, irreversible effects, rollback prerequisites and unknowns; use `none identified` or `unknown` explicitly where appropriate, not implied safety. Summarize each proof item's outcome and exercised evidence, project checks and gaps. Keep protected acceptance results, integrated product/data proof and observations still requested from the person distinct.
4. **Review, diff and try-it.** Report the review rounds you ran and why, per slice and across the branch, findings by ID in plain words, accepted fixes and verification, rejections with reasons, coverage limits, and whether more review is worth it. Link the pull request, or give the branch and its diff, with a reading order by slice so the person can read the change. Then give the safe try-it steps and expected observations, or the evidence pack. Merge to main only after their OK.

The person may ask for a walkthrough of any part, including “show me where this is enforced.” Give it using the relevant code, tests or running behavior; do not ask comprehension-check questions.

## A try-it prompt that proves fit

Give a pasteable task prompt that makes using the new feature the natural way to solve a real task, rather than saying “use the new feature.” It must change no project files. Name the safe environment and necessary preconditions outside the prompt, and tell the person what observable result to look for. If exercising the feature normally writes files, use a prepared disposable environment or a read-only observation of it; do not promise a no-write trial while asking it to edit the project.

For data/pipeline slices, point instead to the evidence pack: source/result comparisons, hardest cases, threshold results, exclusions and compatibility evidence. Say where to begin and what would count as a problem; do not hand over raw numbers without interpretation.

If the person reports a failure, retain that observation and return to diagnosis and proof. Do not merge or build past the checkpoint.
