# Test judgment

## Authority and independent expectations

For each important check, identify the authority (requirement, scenario, contract, issue or explicit assumption), starting state and stimulus, observable expected and forbidden effects, and plausible fault it must reject. Reference existing acceptance rather than creating another acceptance list. Consequential outcomes without authority are Questions, not invented requirements.

Conformance checks intended behavior; characterization deliberately pins existing behavior, such as before a refactor or while intent is unknown. Label characterization and do not claim it proves correctness. A bug's observed output demonstrates failure, never the fix's oracle.

Expectations change only through their owner. Diagnose whether a failure belongs to implementation, test or expectation. Accepting observed snapshots/values, deleting or skipping cases, loosening tolerances, broadening caught errors, expected-failure markers, retries and changed exclusions are acceptance changes when they alter protection. A later green run does not authorize them. An acceptance change must be justified against the governing contract or requirement, and when intended behavior changed, that document must be revised too; flag a changed expectation whose governing document is stale. New tests failing on existing code may expose defects; retaining only generated tests that pass is not valid unless explicitly characterization. Protected acceptance outcomes follow the orchestrator's change process, not implementer convenience.

Expected values come from contracts, hand calculations, independently validated fixtures, justified domain laws or references with different assumptions and failure modes. Copying production calculations, invoking production helpers for expectations or recording current output is circular. Implementation-aware model agreement is not an oracle; independent derivation from authority, interfaces and initial state, preferably in a fresh context, is stronger. Held-out tests reduce tailoring, not specification error.

## Assertions and discriminating cases

Assert specific values, variants, states, effects or rejections. Truthiness, existence, type checks, success-only assertions and bare absence of exceptions suffice only when they are the whole contract. An error test identifies the intended failure and fails on success; also check required surviving state or rollback. Snapshots/goldens need reviewed expected contents and narrow, meaningful diffs.

Assert calls, arguments and order only when the interaction is contractual: a protocol, published event or external command. Private structure, incidental order, wording and constants are not contracts merely because they are easy to assert; check the behavior depending on them.

Choose cases distinguishing plausible faults: valid/invalid classes, both sides of inclusive/exclusive boundaries, empty/missing/duplicate/maximal inputs, ordering, precision, overflow, encoding, time zones, authorization and state transitions after success and failure. Small discriminating tables beat repeated happy paths.

Choose boundaries by fault visibility, controllability, diagnosis and cost, not layer quotas. Small tests localize computation; integration checks expose persistence, serialization, runtime/framework and component interactions; contract tests protect separately changed producers/consumers; end-to-end checks cover essential journeys. Repeating a check across layers needs a separate risk. Test the application's route, query or payload contract with a dependency, not the dependency's documented mechanics. Constructors, getters, constants and trivial forwarding warrant direct tests only for validation, normalization, defaults, derivation or otherwise unobserved effects.

## Faithful boundaries

Keep the behavior under test real. Replace slow, external, costly or nondeterministic dependencies below it, preserving relied-on effects, error shapes, order, partial results and downstream data. Asserting a double's configured return or presence only checks setup. Replacing a boundary establishes consumer assumptions, not provider behavior. Consequential serialization, database, IPC, network or OS boundaries need some real-counterpart or verified-contract check at an affordable level; name the gap otherwise. Disproportionate double setup and failures under behavior-preserving refactors suggest a semantic fake or integration check, not automatically a new framework.

## Determinism and diagnosis

Control outcome-relevant clocks, randomness, locale/time zone, environment, filesystem, network, globals/modules, execution order and scheduling. Isolate and clean resources at the narrowest useful scope. Tests must work alone, together, in supported orders and in runner-supported parallel execution.

Await/join dependent asynchronous work and propagate spawned failures. Wait for observable conditions, not fixed sleeps; timeouts bound hangs, not synchronization. Ordinary runs rarely cover rare interleavings, so concurrency conclusions are bounded. Flakiness is a test or production defect: retries and quarantine may contain noise during diagnosis but cannot turn failure into proof. Preserve minimized generated failures as explicit regressions; seeds and local stores may stop replaying after tool/generator changes.

Failures should identify the case and expected/actual difference, including accepted alternatives, through named parameterization and useful messages.

## Sensitivity and maintenance

Name an important check's plausible rejected fault: wrong boundary operator, missing branch/validation, dropped effect, unobserved rejection, default or empty result. If none can be named, clarify the purpose before claiming protection.

Prefer supplied behavioral red/green evidence, then authorized fault-injection evidence, then a reasoned counterfactual. Compile/import failures, missing fixtures or symbols do not demonstrate behavioral sensitivity. Characterization and already-correct behavior need injection or reasoning instead of artificial red; build-slice acceptance tests additionally require key-oracle validation under the writer skill, including justified fail-first exceptions. This read-only lens assesses evidence or recommends experiments; it never seeds faults itself.

Keep case, action and expectation readable together; hide incidental setup, not expectations behind derived builders or loops. Names state behavior and condition. Several assertions may protect one behavior; smell labels such as Assertion Roulette prompt judgment, not automatic splitting. Duplicates, incidental implementation pins and false protection merit replacement/removal when a concrete burden or missed fault warrants it. New tests must protect a behavior or boundary not already protected at comparable cost.

No framework, layer ratio, coverage/mutation threshold or additional document is required by this standard. Test count and metrics do not substitute for a justified oracle.
