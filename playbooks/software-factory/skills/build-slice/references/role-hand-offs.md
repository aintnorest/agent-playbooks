# Five-part role hand-offs

Workers do not inherit the conversation. Fill in each packet with concrete paths and commands. Workspace, base identity, allowed files, setup, safe resources and check scheduling belong in the packet's Goal or Done when; don't rely on ambient context. Assign the role's skill. No worker owns integration, a slice commit or pushing.

## Acceptance test writer — `write-acceptance-tests`

**Goal:** Independently encode the supplied contract's observable behavior as acceptance tests in the assigned test workspace. The contract is the only specification input; it contains the executable boundary, fixtures, relevant test conventions, setup and commands. The writer may read existing code and repository context, but not this slice's implementation, diff or implementer reasoning; current output is not an oracle.
**Done when:** Every assigned acceptance outcome maps to runnable tests with independent expected values, and those tests have failed before slice implementation because the required behavior is absent, or an already-satisfied/pure-refactor exception is explicitly justified. Validate key test oracles against plausible wrong behavior by fault seeding or an existing mutation tool, then revert seeds. Capture expected versus observed failures; a broken environment, compile/import failure or zero selected tests does not count.
**Stop and return early when:** The contract is ambiguous, an independent expected result cannot be established, the test boundary cannot run without production changes, or assigned files/resources are insufficient. Return the exact missing prerequisite; do not scaffold production behavior.
**Returns:** Test paths and transferable diff, contract/proof-ID-to-test mapping, the source of each expected outcome (quoted contract passage or where existing behaviour is defined) and any calculation behind it, exact red and oracle-validation commands, exceptions, workspace/base/environment and failure excerpts, gaps and questions. Mark anything not run explicitly. No final product-proof claims.
**Not this job:** Reading this slice's implementation or diff, writing production code, adopting its output as truth, changing the contract, integration or declaring the slice proven.

Wait for this return and resolve gaps before implementation dispatch. A runnable independent writer context is mandatory, not an optional optimization.

## Implementer — `implement-to-contract`

**Goal:** Implement the named contract outcome in the assigned area and workspace. Supply the full contract and proof IDs, bounded files, agreed shared interface, repository instructions and relevant existing patterns, protected acceptance-test paths and the writer's red evidence, base identity and setup. Isolate work in a worktree or the harness's private clone when available; otherwise prevent overlapping writes and record the limitation.
**Done when:** The assigned behavior is complete, the protected acceptance tests pass with only authorised mechanical edits, appropriate own unit tests pass, and assigned project checks pass. Give exact scoped commands and the schedule for shared/project checks; the orchestrator owns integrated validation.
**Stop and return early when:** A product question, ambiguity, needed scope expansion, missing prerequisite or interface conflict appears, the same fix fails twice, or attempts stop producing new information. A suspected bad acceptance test returns with evidence, not an edit.
**Returns:** Changed files and transferable diff, workspace/base and process state, how the implementation satisfies the contract, own tests, exact checks/results and skips, observations against assigned proof IDs, risks, deviations, technical choices the contract didn't settle, any special-casing of tests, and questions. Distinguish observed evidence from belief; the orchestrator establishes final proof.
**Not this job:** Changing acceptance outcomes; only orchestrator-authorised mechanical test edits are allowed, with before/after journaled. Not deciding product questions, silently changing the interface, integrating, committing the slice or pushing. Do not write outside the assigned workspace or leave background writers running on return.

## Reviewer — one narrow lens per child

Use this for every review: in a build, for a bug fix, or when the person asks for the reviewers on a branch or pull request. Choose the lenses from [build-slice step 5](../SKILL.md), and a different model family from the implementers where available. Fill in the template once, then change only the lens skill, prefix and last line for each reviewer. The lens skill and the [code review contract](code-review.md) already hold the five parts, the method, the limits and the report format, so don't repeat them.

```text
Review one change through one lens. Follow the lens skill and the code review contract it names.

- Lens skill:
- Finding prefix:
- Repository, checked out at the candidate:
- Change (base..candidate), or the paths to review if there is no change:
- Commit messages and full diff of that change, saved to a file:
- What it's meant to do (idea and slice contracts, or the pull request or request):
- Project rules (instructions, vision, product decisions, architecture docs, design system):
- Decisions the documents above don't record (who, when, what), or none:
- Findings already triaged (where), or none:
- Checks already run (command, commit, result):
- Checks you may run, or none:
- Other lenses running:
- Only this lens needs (approved mockup or reference screens for UI; assets, trust boundaries and attacker capabilities for security, where no document states them):
```

Always save the diff: many reviewers can't run git, and without it they can't tell what the change added or removed. Fill the rest with facts and paths. Leave out suspected problems, places to look and areas to emphasise: they pull a reviewer towards what you already thought of. Note your own suspicions in the journal before dispatch and compare them with the reports; ask the owning lens about any that nobody covered. If the idea was retired, name the architecture docs and product decisions that replaced it.

Reviewers never fix, change requirements or authorise another round. Accepted repairs go to implementers.
