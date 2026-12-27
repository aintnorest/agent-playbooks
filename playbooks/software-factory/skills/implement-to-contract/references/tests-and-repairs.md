# Unit tests and repair diagnosis

## Write your own unit tests

- Derive expected values independently: contract examples, hand-derived literals, validated fixtures or domain laws, never calculations copied from the implementation or its observed output. Characterization tests deliberately pin existing behaviour; label them, and don't claim they prove correctness.
- Choose cases that reject plausible faults: relevant boundaries, invalid inputs and failure-state preservation as well as success. Assert specific values, effects or errors, not merely truthiness or no exception. Keep expected values visible and each case readable.
- Check at the boundary where the fault can appear, not by a quota of test layers. Keep doubles faithful to dependency semantics; a mocked boundary doesn't prove the real counterpart works. Report any unchecked counterpart.
- Control time, randomness and shared state; clean up test resources, await dependent work and propagate its failures. Wait for observable conditions, not fixed sleeps. Preserve minimized generated failures as explicit regression cases.
- For important tests, report observed behavioural red/green when available or explain the defect the assertion would reject; reasoning is not execution. Compile errors don't demonstrate behavioural sensitivity. Coverage and green status alone don't establish correctness.
- Never bless a failure by copying output into expectations, weakening assertions, skipping cases or adding retries. Diagnose against the contract, rather than retaining only generated tests that already pass. If a unit-test expectation was wrong, justify its correction from the contract; a changed product expectation goes back to the orchestrator.

## Diagnose before repairing

Reuse an existing failing regression or establish a reproducer first, recording revision, environment, setup and expected versus observed behaviour. Keep intermittent observations; deterministic reproduction isn't required. Minimize only while preserving the conditions that cause the symptom, retaining the original case and broader checks.

If the cause is uncertain, record ranked, falsifiable hypotheses and name what would support or reject each. Confirm with a distinguishing probe, changing one relevant variable at a time. Update hypotheses from observations; predicted output is not an observation.

Remove temporary probes before returning and retain useful observations. Probes explain a failure; the contract and acceptance tests still decide correctness. If no faithful test seam or environment exists, name the missing evidence and why it matters rather than claiming verification. If the same fix fails twice or attempts stop producing new information, return attempts and results rather than starting another round.
