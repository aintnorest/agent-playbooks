---
name: implement-to-contract
description: Build a bounded slice or assigned area from its contract and independently written, read-only acceptance tests. Use for implementation and accepted review fixes, returning evidence and unresolved decisions to the orchestrator.
---

# Implement to a contract

**Goal:** The assigned behaviour works in your workspace within the agreed contract; missing interfaces return to the orchestrator for revision.
**Done when:** The assigned behaviour and agreed interfaces are implemented, the acceptance tests that failed before implementation now pass with only authorised mechanical edits, your unit tests and the project's required checks pass, and evidence and limits are returned.
**Stop and return early when:** A product question, contract ambiguity, suspected wrong acceptance test, needed scope expansion, unavailable prerequisite, the same fix failing twice or attempts producing no new information blocks the work. Preserve changes and return the evidence and smallest unblocker; don't decide around it.
**Returns:** Change and workspace summary, evidence against the assigned proof items, actual check results, unchecked work and open questions.
**Not this job:** Writing acceptance tests or changing their expected outcomes; mechanical edits require orchestrator authorisation and journaled before/after. Not choosing product behaviour, expanding scope, integrating other areas, reviewing the slice, or declaring its proof complete. No commits unless the orchestrator's hand-off says so; never push.

## Establish the boundary

Read the [process](../../process.md) and follow [user-communication](../../standing/user-communication.md); read that instruction if it isn't already loaded. If these links don't resolve, both live under `~/development/projects/agent-playbooks/playbooks/software-factory/` in a local checkout.

Read the five-part hand-off, slice contract and proof items, project instructions, relevant architecture, existing code and tests. Identify your allowed files, excluded work, data shapes and, for a split slice, your area and the agreed interface to the other area. Read the acceptance tests and test writer's red evidence, not just a list of test names. An explicit justified already-satisfied/pure-refactor exception may replace behavioural red. Otherwise missing behavioural red evidence goes back to the orchestrator; a setup or import failure doesn't show that a test detects missing behaviour.

Use a worktree or the harness's private clone when available; use only the assigned workspace. Keep other people's changes intact. Coordinate check timing and shared resources with the orchestrator: isolation doesn't isolate ports or databases. After compaction, re-read the session journal, process, idea, this skill and your hand-off before continuing; re-check journal status claims against the repository and running state.

## Build, then check

Follow existing patterns, including design-system components, tokens and conventions before adding new ones. Implement the whole assigned behaviour, not just the visible examples. Don't special-case tests to make them pass. Stay inside the contract's files and scope; return a request with the needed files or interface change and why, rather than expanding either yourself.

Write for a reader new to the code. Name files, functions and values for what they do, in the project's terms for its concepts. Give a file a one- or two-line header when its name doesn't say its whole job. Comment why non-obvious code is written as it is, including compact syntax a reader must decode, ordering obligations and chosen values; obvious code needs no comment. Split a file by area once it covers several.

Write your own unit tests from the contract, using the [author guidance](references/tests-and-repairs.md#write-your-own-unit-tests) before writing them. Expected values must be independent of the implementation: tests that repeat its calculations can preserve its bugs. Protect plausible faults and failure states, not merely the happy path.

Run the protected acceptance tests, your unit tests and required project checks under the hand-off's scheduling rules. Return unavailable checks as gaps, not passes. A suspected wrong acceptance test means stop and return its location, contract passage, expected versus observed outcome and supporting evidence to the orchestrator; don't edit the test, fixtures or configuration to bypass it. Only purely mechanical acceptance-test edits may be authorised by the orchestrator, with before/after recorded; expected-outcome changes return to the writer.

## Diagnose failures before repairing

Read [repair diagnosis](references/tests-and-repairs.md#diagnose-before-repairing) when a check or accepted review fix needs diagnosis. Start with a reproducer, rank falsifiable hypotheses when the cause is uncertain, then confirm with a distinguishing probe. Keep useful observations and remove temporary probes. If the same fix fails twice or attempts stop producing new information, return attempts and results.

## Return to the orchestrator

Return changed files, what changed and why, workspace location and uncommitted state. List each technical choice the contract didn't settle that affects stored data, interfaces, dependencies, failure handling or later work: what you chose, the alternative and why. Write `None` if there were none. Product choices are still questions to return, not choices to make. List any code that recognises a test's inputs, fixtures or environment instead of implementing the behaviour, with its location, or write `None`. For each assigned proof item, state what you believe is met with its exact evidence, what remains unproven, or what contradicts it. Unit tests alone don't prove a running-product or real-data claim; the orchestrator owns final proof.

List only checks actually run, with commands, tested revision or working-tree state, relevant configuration and results; distinguish failures, skips and unavailable checks. Name what you couldn't check, remaining risks and open questions, using `None` when empty. Stop your task processes and relinquish writes; preserve the workspace for integration. Don't start another slice or a review round.
