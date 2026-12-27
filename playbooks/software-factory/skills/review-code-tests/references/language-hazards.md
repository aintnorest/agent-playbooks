# Test language hazards

Use configured tools and installed-version documentation. Tool examples below are options, not dependencies to add.

## TypeScript

- Types do not validate runtime payloads. Check realistic network, storage, IPC and JavaScript inputs, including contract-rejected missing, null, extra and mistyped fields. Type-level tests execute no runtime behavior.
- Await/return every promise assertions depend on, including rejection assertions. Floating promises can pass regardless of result. If an assertion callback might never run, check that it ran.
- Advance fake timers and flush pending promises as the runner requires; restore real timers, spies, mocks, module mocks and global stubs. Hoisted module mocks can affect other cases in a file.
- Drive UI with user-level interactions and role/label/text queries; assert rendered behavior, not internals or mock test IDs. Simulated DOMs are not browsers; layout, navigation and real event behavior may require browser checks.
- Examples: Vitest, Jest, `node:test`, fast-check (shrinking/replay seeds), StrykerJS, Playwright and Pact.

## Rust

- Compilation and borrowing exclude classes of memory-safety/data-race faults, not domain faults. Assert exact values and error variants with relevant data, not only `is_ok()`/`is_err()`.
- `#[should_panic]` accepts any panic unless `expected` constrains its message. Panic tests need a contractual panic; otherwise check returned results.
- Join threads and await spawned tasks, checking handles: an unobserved spawned panic does not fail the test. Async tests need a runtime; `#[tokio::test]` defaults to single-threaded and cannot expose some multithreaded interleavings. Prefer runtime paused/mocked time for timer behavior where available.
- Inspect supported feature/target combinations with differing behavior. `cfg(test)` must not change the behavior being tested. Integration tests in `tests/` see public APIs; doc tests check examples but do not replace edge cases.
- Existing Miri evidence covers only executed supported paths through `unsafe`, not all undefined behavior. Recommend scoped Miri checks when appropriate rather than claiming compilation proves safety.
- Examples: built-in harness, cargo-nextest, proptest/quickcheck (retained regression files plus explicit important cases), cargo-mutants, Loom (only operations using its types) and cargo-fuzz.

## Python

- Runtime data shapes need tests; static type checkers execute nothing. Assert exact values and types when contractual.
- Unspecified mocks accept arbitrary attributes/calls. `autospec`, `create_autospec` or `spec_set` constrain interfaces. Patch where a name is looked up, not where defined.
- Target the specific exception, match messages only when contractual, and restrict the raising block to the single call meant to fail.
- Module/session fixtures and module state can leak across tests. Check appropriate fixture scope, environment/filesystem facilities such as `monkeypatch`/`tmp_path`, and reliable teardown.
- Coroutine tests need an async-capable runner/plugin or their bodies do not execute. Never-awaited warnings should fail where project policy allows.
- Floating-point tolerance must come from the domain, for example with `pytest.approx` or `math.isclose`.
- Examples: pytest/unittest, Hypothesis (retain important failures as explicit `@example` cases), mutmut and coverage.py with branch measurement.
