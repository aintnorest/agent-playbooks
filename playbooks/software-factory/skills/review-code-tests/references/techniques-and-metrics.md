# Techniques and metrics

Read when consequential input/state spaces warrant stronger checks or the project/request makes metric or mutation claims. Evaluate existing evidence or recommend a scoped experiment; this lens does not execute one. Every technique still needs an independent oracle and must justify its cost.

## Stronger techniques

- **Property-based:** Generated inputs check justified domain laws such as round trips, multiplicity preservation, idempotence or ordering. Comparing sets after sorting misses lost duplicates. Generators must reach boundary regions; sampling is not proof and critical cases stay explicit. Agent-inferred laws remain proposals until checked against intent. A confirmed violation should name the property and shrunk counterexample, not just an input/output mismatch.
- **Metamorphic:** Justified input transformations relate outputs when exact values are unavailable, such as adding a filtered-out record without changing results.
- **Differential:** Agreement with a reference counts only insofar as assumptions/failure modes are independent. Comparison with a previous version is characterization.
- **Model-based/stateful:** Action sequences compare the system with a simpler, independent model.
- **Fuzzing:** Untrusted parsers/decoders use crash, hang, sanitizer or invariant oracles. Semantic correctness needs semantic assertions beyond robustness.
- **Fault injection:** Dependency failures at persistence, network or process boundaries check contractual rollback, cleanup, retries, partial results and reported errors. Permanent tests that inject dependency failures through a seam are legitimate. Faults seeded temporarily into production code belong only in an authorized disposable experiment and must be discarded, never committed.
- **Concurrency exploration:** Controlled schedulers/model checkers explore only their modeled operations and observable interleavings; do not generalize beyond them.

## Coverage

Line, statement and branch coverage locate execution, not correct expectations. Investigate uncovered consequential behavior; covered code can remain unchecked. Branch coverage exposes decisions line coverage hides. Exclusions need reasons. A test adding no coverage may still reject a previously missed fault.

For generated suites, identify whether the generator saw code assumed correct or potentially defective: coverage cannot reveal that expected values copied the defect. Metrics must not become targets, thresholds must not change without their owner, and different tools/configurations are not comparable measurements.

## Mutation

Mutation is most useful on selected consequential code already executed by tests, especially changed code; whole-codebase runs are costly and noisy. Triage undetected mutants:

- **Uncovered:** Missing protection for reachable behavior or potentially unreachable code to remove.
- **Survived with coverage:** Weak assertion or missing case.
- **Equivalent:** No observable difference; record it instead of adding a contrived test, and consider simplification.
- **Outside contract:** Only unspecified behavior changed, such as diagnostic logging; no new requirement follows.

Strengthen protection for behavior, not the mutation operator. Inspect tool, scope, denominator and counts of survivors, uncovered, timed-out, errored and ignored mutants. Tool scoring differs: Stryker, for example, counts timeouts as detected and excludes compile errors, runtime errors and ignored mutants. Timeouts can mean detection or merely slowness. A complete score is not the goal.

Model-proposed faults targeting an authorization rule or boundary can expose gaps, but tests passing on original behavior and failing on faults still need independent expected values. Without execution, present only reasoned counterfactuals or recommended experiments, not mutation results.

## CRAP

For cyclomatic complexity `C` and coverage fraction `cov`, Change Risk Anti-Patterns is `C² × (1 − cov)³ + C`. It ranks complexity combined with weak coverage, not assertion quality; at full coverage it is still `C`.

Use it to prioritize review, testing or simplification. Record the complexity tool and coverage kind: original basis-path coverage and line/branch substitutes are not equivalent. The original threshold of 30 is a heuristic, not an acceptance gate. Lower risk through simpler code or behavior-checking tests, never execution-only tests.
