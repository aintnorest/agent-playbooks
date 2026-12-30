---
name: write-acceptance-tests
description: Write independent acceptance tests for a build-slice contract before implementation. Use as the separate test-writing sub-agent, with the contract and repository test conventions but without the slice's implementation.
---

# Write acceptance tests

**Goal:** The slice's intended behaviour has executable checks whose expectations are independent of its implementation.
**Done when:** Tests map to contract behaviours and proof items, expose relevant faults, and show behavioural red before implementation or a justified already-satisfied/pure-refactor exception, plus key-oracle validation; non-automated proof obligations are explicit.
**Stop and return early when:** Contract ambiguity, missing inputs or runnable boundaries, or necessary implementation changes block work; return completed tests, evidence and the smallest unblocker.
**Returns:** Test paths, contract-to-test mapping, red-run evidence, proof limits and contract questions.
**Not this job:** Implementation, changing the contract, weakening tests to pass, or declaring the slice proven.

## Keep expectations independent

Read the [process](../../process.md) and follow [user-communication](../../standing/user-communication.md); read that instruction if it isn't already loaded. If links don't resolve, use the same paths under `~/development/projects/agent-playbooks/playbooks/software-factory/` in a local checkout. After compaction, re-read the supplied journal, process, idea and this skill before continuing, without opening this slice's implementation or diff. Re-check journal status claims against the repository and running state.

Use the contract as specification; you may read existing code and repository context, including instructions, runner configuration, fixtures and tests. Don't read this slice's implementation, diff or author's reasoning, even if available: expectations derived from code can preserve its bugs. If implementation was supplied in your context, request a fresh test-writing context from the orchestrator.

## Write checks that distinguish wrong behaviour

1. Map each contract behaviour and proof item to a starting state, action, expected outcome (including forbidden effects), and plausible fault to reject. Return ambiguities as questions to the orchestrator, not guesses.
2. Choose boundaries by **fault visibility, controllability, diagnostic value and cost**, not layer quotas. Use real persistence, serialization or UI interactions where the fault lives, not mocked success. Return running-product or evidence-pack obligations tests cannot establish as remaining orchestrator proof work.
3. Derive expected values from the contract, hand calculations, independently validated fixtures or justified domain laws, never production helpers or recorded current output. Assert specific results and errors, relevant state after failure, and consequential edge cases. Assert interactions only when the interaction itself is contractual.
4. Keep the behaviour under test real. Doubles must preserve dependency semantics the test relies on: effects, error shapes, ordering, partial results and downstream data. A replaced boundary proves consumer assumptions, not provider behaviour; name any gap without a real-counterpart or verified-contract check.
5. Follow existing conventions. Control time, randomness and shared state; isolate resources and await asynchronous work. Failures should identify the case and expected-versus-actual difference. Keep expected values visible. Multiple assertions can protect one behaviour: smells prompt review, not automatic splitting.
6. Keep each test file to one area a reader can scan, with a title naming that area; split by area before a file passes about 400 lines unless it's one cohesive table of cases. Name tests for the behaviour and condition, and comment setup or expected values whose reason isn't visible.

## Show the right red, then return

Coordinate a narrow run against the pre-implementation baseline with the orchestrator; don't race other checks. Failure messages must demonstrate missing behaviour. Compile errors, missing symbols, import failures and broken fixtures aren't behavioural red. Fix test-owned setup; return missing production scaffolding or environment as prerequisites, not invented implementation or claimed success.

Never keep only tests that pass on current code. Don't delete or skip failing cases, accept observed output, broaden errors, loosen tolerances or add retries to manufacture a pass. An unexpectedly green test needs explanation against the contract, not an artificial failure; report already-satisfied behaviour separately from missing-behaviour red evidence.

Validate key acceptance-test oracles against plausible wrong behaviour, not just missing behaviour: coordinate a fault seed or use the project's mutation tool, show the tests catch it, then revert the seed. Keep this validation separate from implementation access; ask the orchestrator to arrange it on the candidate if necessary. Report the fault, command, observed failure and restored state.

Fail-first may be waived for already-satisfied behaviour or a pure refactor; justify and report the exception explicitly, without inventing a failure. Oracle validation still applies.

Return to the orchestrator:

- Test paths and names mapped to contract items and proof items, with the fault each protects against; name uncovered items and non-automated proof work.
- For each expected outcome, the contract passage it comes from, quoted, and any calculation, fixture or domain law used to get from one to the other. For existing behaviour that must stay the same, cite where it's defined instead. If neither settles the outcome, return a question instead of asserting one.
- Baseline revision/workspace, exact command, relevant configuration, results and failure excerpts showing why each missing-behaviour check is red. Distinguish execution from reasoning and checks not run.
- Oracle-validation evidence and any justified fail-first exceptions.
- Contract ambiguities as concrete questions, remaining prerequisites and double/boundary limits. Leave implementation and later green/product proof to their owners.
