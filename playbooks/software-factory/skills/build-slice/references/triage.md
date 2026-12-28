# Triage and bounded repair

Start with one full review round per slice, all selected lenses in parallel and read-only. Reviewers get one candidate; don't change it beneath them. Choose lenses from the repository and changed files, including relevant cross-language or security boundaries, and record why a normally applicable lens was skipped or unavailable. Missing coverage is not a clean review.

## Decide each finding and question

Record in the journal: finding ID, plain-language finding, category (defect, optional improvement or product decision), falsifiable evidence, accepted or rejected, reason for every rejection, assigned correction and its verification result. Preserve IDs on follow-up; combine duplicates only when their cause and correction really match, retaining their original IDs.

Give each consequential reviewer question an ID too, and record its outcome: answered with evidence, taken to the person as a decision, turned into a finding, or accepted as fine for now. Fine for now needs a concrete condition for revisiting it, such as "before the first operation from another feature", written into the architecture doc that owns the area with the slice's docs. Later slices and other sessions read architecture; the scratch journal ends with this session. When a question passes a concern to the lens that owns it and that lens didn't report it, have the owner check it before you close it.

Decide the correction a finding needs before checking what the contract allows. When the right correction falls outside the contract's files or a no-restructuring rule, revise the contract or take both options to the person; those limits stop workers editing without asking, they don't choose the fix. A comment, rename or other reading aid doesn't settle a structural problem such as a feature owning what other features depend on: ask the design reviewer or take it to the person.

Record each lens's yield: accepted, rejected and duplicate findings, with the actual reviewer model, so the person can judge its value. When several lenses report one cause, record what each added. Reviewers on the same model with the same packet tend to agree, so their agreement isn't extra proof; the evidence is.

Act only on falsifiable evidence: a reproducer, reachable counterexample, violated invariant or concrete path. Optional improvements are not defects, but a maintainability finding that shows a present burden, such as a name or comment a reader would concretely misread, is one. Product decisions go to the person. Judge evidence against the contract, vision, actual execution and accepted trade-offs. Reviewer severity informs triage; it is not an instruction to implement a proposal. Reject unsupported claims, preferences and unnecessary scope expansion with a concrete reason, not a bare dismissal. Resolve consequential questions and coverage limits before presenting the slice as ready. A finding that changes product behavior goes to the person, not to a worker as an assumed decision.

## Repair accepted findings

Send implementers the accepted IDs, expected behavior, bounded files, available failure evidence and prior attempts, plus the checks that must pass. Reviewers never fix their own findings. Protect acceptance outcomes: the orchestrator may authorise purely mechanical test edits, such as a new required field, recording before/after in the journal. Any expected-outcome change goes back to the independent writer after the contract is resolved.

For an unclear failure, reuse a faithful reproducer or capture expected versus observed behavior, revision and environment. Rank falsifiable causes and run the smallest observation that distinguishes them; don't keep making unrelated guesses. Keep useful observations and remove temporary probes before returning. Missing evidence is a limit, not a successful repair.

Integrate the correction, inspect it, rerun affected acceptance tests and project checks, and repeat affected product/data proof. Have the lens that raised each accepted finding check its scoped fix and fix-induced regressions; record whether the original failure was addressed. If the same fix fails twice or attempts stop producing new information, stop and ask the person with attempts, failures, current changes and the smallest decision or prerequisite needed. Do not reset the attempt count by reassigning it.

## Re-review on evidence, never by count

The scoped fix check above is required, not another full round. A wider re-review is the orchestrator's judgement: consider risk, substantial or design-changing fixes, security/data boundaries, and whether rounds still find new validated issues. An independent second look can be worthwhile for high-risk code. State the reason and scope. Never run a fixed number of rounds, and never repeat a round just because a limit allows it.

Stop reviewing when rounds stop yielding new validated findings. Bring it to the person when work starts going back and forth: a fixed finding comes back, a fix undoes an earlier one, or implementer and reviewer disagree on the same point twice. Give them both positions with evidence and your recommendation; more rounds won't settle it.

At each checkpoint's hand-off, report every round you ran and why, the findings as distinct issues rather than a count per lens, decisions, fixes and remaining coverage limits, and whether you think more review is worthwhile.

Before each checkpoint, run a whole-branch review of everything since the last checkpoint with the same applicable lenses, unless the person has said to skip it. Per-slice checks can miss interactions across slice boundaries. Name the branch range in the journal and the hand-off.
