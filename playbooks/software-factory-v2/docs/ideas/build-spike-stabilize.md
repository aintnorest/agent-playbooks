# Build, spike, stabilize

**Status:** Agreed

## Why it matters

This is how I build: get something working that does what it needs to, write tests, then go back and bring it up to standard. That means patterns, organization, readability and maintainability, and the non-functional requirements such as multitenancy, internationalization, or speed at a given scale. `build-slice` works the other way round, with a contract and acceptance tests before any code. `build-slice` stays the normal way to build; `build-spike-stabilize` is a regular option for the features where it does better, not only for one-off experiments.

Two things change from how a person does this alone. The test writer is never the coder, because a coder testing their own work shares its blind spots. The spike's code is kept and stabilized, not thrown away: discarding working code is waste.

## What's known

### When to use it

Normally use `build-slice`. Choose `build-spike-stabilize` per idea, during `refine-idea`, when the behaviour is uncertain and needs to be seen working before it can be specified: a UI flow, an unfamiliar API, exploratory work.

`build-slice` stays the default because a test that fails before the code exists proves it detects the missing behaviour, while a test written against a working spike starts green whether it checks anything or not. Its contract is also written before any code can anchor it.

`build-spike-stabilize` does better when the requirements are only right once a person sees something working: the spike shows that early, and the contract is written knowing which interfaces work.

In either flow, architectural non-functional requirements go in from the start: the spike's brief or the contract. These are the ones that shape the data model or storage, such as tenancy, data isolation, and scale targets. Retrofitting them into a quick spike is usually a rewrite, not a cleanup. Only local ones wait for stabilizing: standards, readability, function-level performance and extracting user-facing strings.

### Where it lives

`build-spike-stabilize` is a mode of `build-slice`, not a separate step. It reuses the orchestrator, the separate acceptance writer working from the contract alone, read-only acceptance tests, orchestrator-owned contract changes, the slice size prompt, and oracle validation by fault seeding or mutation in `write-acceptance-tests`. The name is distinct because the existing `spike` step is a disposable experiment that keeps the answer, not the code; that step keeps its meaning.

It differs from `build-slice` in order: spike and validation come before the contract, and the functional tests are expected to pass against the spike, so `build-slice`'s already-satisfied exception to behavioural red becomes the normal case. The non-functional tests supply the red.

### The flow, per slice

Slices are cut as in `build-slice`, each with its own spike, aiming for the same size. When seeing the whole feature early matters, the first slice is a thin end-to-end version of it.

1. **Spike.** A coder sub-agent builds the slice as quickly as possible to meet the functional requirements and any architectural non-functional requirements in its brief: no standards, structure or local non-functional work yet.
2. **Validate.** A person checks the spike against the functional requirements. No tests exist yet, so an agent's check would be circular.
3. **Freeze the contract.** The orchestrator writes it from the requirements, not the spike's code, so the spike's accidents, such as odd error formats or edge-case handling, don't become requirements; the spike only shows it can be built. The contract holds the interface, behaviour rules including errors and invariants, numeric non-functional targets, the standards to follow, and a priority order between conflicting non-functional requirements.
4. **Functional tests.** A test-design sub-agent writes tests from the contract alone, never the code, enough that every contract rule has at least one. They run against the spike first: the person has already accepted it, so each failure is either a spike bug or a test bug, and the orchestrator says which.
5. **Non-functional tests.** The same test designer then writes tests for the non-functional requirements. They may or may not pass against the spike; their failures are the stabilizing work.
6. **Stabilize.** A separate coder sub-agent changes the code until every test passes and the code meets the standards. Tests are read-only to it, enforced by permissions or a hook, not only by the prompt. The functional suite must pass on every round, not only at the end. It stops and returns as `build-slice` does: when the same fix fails twice or attempts stop producing new information.
7. **Hidden tests.** The orchestrator keeps a few functional tests from the coder and runs them at the end. Passing the visible tests while failing these means the code was fitted to the tests rather than the contract.

### The orchestrator and changes

All of this runs as sub-agents under a session orchestrator. Its goal is strong, maintainable code. It doesn't edit code or tests; it is the only one that decides whether a test changes.

- **Internal refactors change no tests.** The tests only see the interface, so a refactor that breaks one shows either a code bug or a test coupled to internals.
- **Code changes that affect tests:** the coder proposes them, saying what changes and why, and the orchestrator decides.
- **Test changes:** the test designer makes them without weakening the tests. The mutation score (how many seeded bugs the tests catch) is recorded before the change and must not drop after it, and every contract rule must still map to at least one test.
- **Interface and internal contract changes** need a strong reason and are the orchestrator's call, journaled with the reason.
- **Product behaviour changes and lowered non-functional targets** go to the person, as `build-slice` requires for product behaviour. Lowering a target is the easiest way to weaken the tests.

### Checking non-functional requirements

| Requirement | Check |
| --- | --- |
| Multitenancy | Black-box isolation tests: tenant A can't read or change tenant B's data through any entry point. |
| Internationalization | Per-locale tests for formatting, plurals and text direction where they apply; a static check for hard-coded user-facing strings. |
| Speed at scale | Load tests at the stated data volume and concurrency in a safe environment, with margin in thresholds, repeated runs or a baseline comparison. |
| Maintainability and standards | Linters, complexity and layering rules; the rest reviewed against the standards document. |

Not every non-functional requirement is a test: security, complexity and dependency rules often fit better as static checks the coder must pass.

### Evidence

- [RobuNFR](https://arxiv.org/abs/2503.22851): putting non-functional requirements in the first prompt cut Pass@1 by up to 39% and raised prompt sensitivity; generating function-only code first and then improving it gave significantly different results.
- [AgentCoder](https://arxiv.org/abs/2312.13010): a test designer that never sees the code raised test accuracy from 61.0% to 87.8%; gains from repair rounds flatten after about two.
- [Specification grounding](https://arxiv.org/abs/2607.06636): giving the tester the spec raised correct code by about 38 points; more tests without the spec barely helped.
- [ImpossibleBench](https://github.com/safety-research/impossiblebench): agents edit or special-case tests when they can't pass honestly, hence read-only enforcement.
- [BACE](https://arxiv.org/abs/2603.28653): generated tests can be wrong, and correct code gets degraded to satisfy them.
- [NoFunEval](https://arxiv.org/abs/2401.15963) and [EffiLearner](https://arxiv.org/abs/2405.15189): models are weaker on non-functional requirements; profiling feedback improves efficiency.
- Dan North and Liz Keogh describe Spike and Stabilize for people: [The Art of Misdirection](https://dannorth.net/the-art-of-misdirection), [Beyond Test Driven Development](https://lizkeogh.com/2012/06/24/beyond-test-driven-development).

## What's open

- Evidence from a real run: try `build-spike-stabilize` on the next feature with uncertain behaviour, and record how often the contract changed, how much stabilizing rewrote rather than refactored, and how much of the person's time it took. `process.md` changes only from evidence like this.
