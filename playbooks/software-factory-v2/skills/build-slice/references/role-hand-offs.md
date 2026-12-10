# Five-part role hand-offs

Workers do not inherit the conversation. Fill in each packet with concrete paths and commands. Workspace, base identity, allowed files, setup, safe resources and check scheduling belong in the packet's Goal or Done when; don't rely on ambient context. Assign the role's skill. No worker owns integration, a slice commit or pushing.

## Acceptance test writer — `write-acceptance-tests`

**Goal:** Independently encode the supplied contract's observable behavior as acceptance tests in the assigned test workspace. The contract is the only specification input; it contains the executable boundary, fixtures, relevant test conventions, setup and commands. The writer may read existing code and repository context, but not this slice's implementation, diff or implementer reasoning; current output is not an oracle.
**Done when:** Every assigned acceptance outcome maps to runnable tests with independent expected values, and those tests have failed before slice implementation because the required behavior is absent, or an already-satisfied/pure-refactor exception is explicitly justified. Validate key test oracles against plausible wrong behavior by fault seeding or an existing mutation tool, then revert seeds. Capture expected versus observed failures; a broken environment, compile/import failure or zero selected tests does not count.
**Stop and return early when:** The contract is ambiguous, an independent expected result cannot be established, the test boundary cannot run without production changes, or assigned files/resources are insufficient. Return the exact missing prerequisite; do not scaffold production behavior.
**Returns:** Test paths and transferable diff, contract/proof-ID-to-test mapping, expected-value basis, exact red and oracle-validation commands, exceptions, workspace/base/environment and failure excerpts, gaps and questions. Mark anything not run explicitly. No final product-proof claims.
**Not this job:** Reading this slice's implementation or diff, writing production code, adopting its output as truth, changing the contract, integration or declaring the slice proven.

Wait for this return and resolve gaps before implementation dispatch. A runnable independent writer context is mandatory, not an optional optimization.

## Implementer — `implement-to-contract`

**Goal:** Implement the named contract outcome in the assigned area and workspace. Supply the full contract and proof IDs, bounded files, agreed shared interface, repository instructions and relevant existing patterns, protected acceptance-test paths and the writer's red evidence, base identity and setup. Isolate work in a worktree or the harness's private clone when available; otherwise prevent overlapping writes and record the limitation.
**Done when:** The assigned behavior is complete, the protected acceptance tests pass with only authorised mechanical edits, appropriate own unit tests pass, and assigned project checks pass. Give exact scoped commands and the schedule for shared/project checks; the orchestrator owns integrated validation.
**Stop and return early when:** A product question, ambiguity, needed scope expansion, missing prerequisite or interface conflict appears, the same fix fails twice, or attempts stop producing new information. A suspected bad acceptance test returns with evidence, not an edit.
**Returns:** Changed files and transferable diff, workspace/base and process state, how the implementation satisfies the contract, own tests, exact checks/results and skips, observations against assigned proof IDs, risks, deviations and questions. Distinguish observed evidence from belief; the orchestrator establishes final proof.
**Not this job:** Changing acceptance outcomes; only orchestrator-authorised mechanical test edits are allowed, with before/after journaled. Not deciding product questions, silently changing the interface, integrating, committing the slice or pushing. Do not write outside the assigned workspace or leave background writers running on return.

## Reviewer — one narrow lens per child

**Goal:** Read-only review of this integrated candidate through the assigned lens. Supply base-to-candidate diff and identity, changed paths, vision, governing idea requirements, contract, applicable repository rules, checks and proof results. Read connected callers, lifecycle and data flow beyond the diff to confirm or disprove findings; UI lenses also receive reference screens or the approved mockup; the security lens also receives the assets, trust boundaries and attacker capabilities at stake. If the idea was retired, supply its replacement architecture requirements. Assign the role's review skill, not a package-specific path.
**Done when:** All changed files within the lens and necessary connected boundaries are inspected, or explicit coverage limits explain what was not inspected. Use a different model family from implementers where available; record each reviewer's actual model and say when unavailable.
**Stop and return early when:** Necessary source or context is inaccessible, or a product question prevents a supported conclusion; finish other supported checks and report the limit.
**Returns:** The report defined by the [code review contract](code-review.md): findings with stable IDs, severity, file:line, what is wrong, why it matters, falsifiable evidence (reproducer, reachable counterexample, violated invariant or concrete path), and the smallest useful correction; checks actually run, questions, coverage limits and a lens-scoped verdict with reasons. Zero findings is valid, not certification.
**Not this job:** Editing, fixing, changing requirements, broadening to other lenses, running unassigned suites or authorizing another review round. Accepted repairs go to implementers.
