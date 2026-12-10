---
name: review-code-rust
description: Review Rust production behaviour, ownership, APIs and language-specific invariants. Use as a build-slice reviewer sub-agent for Rust code. Not for focused test quality (review-code-tests), unused code (review-code-unused), design quality (review-code-design), TypeScript (review-code-typescript), or Tauri integration (review-code-tauri).
---

# Review Rust code

**Goal:** Find consequential Rust production defects and ownership, API and invariant risks in the assigned scope.
**Done when:** The assigned Rust code and necessary connected contracts are inspected, with supported configurations and coverage limits explicit.
**Stop and return early when:** Necessary source or context is inaccessible, or a product question prevents a supported conclusion; finish other supported checks and return the smallest unblocker.
**Returns:** The contract's review report, naming crates, configurations and boundaries inspected, without implying a complete soundness proof.
**Not this job:** Fixes, changing requirements, or focused tests, unused-code, design, TypeScript or Tauri integration review; those belong to the sibling lenses named above.

Follow the [code review contract](../build-slice/references/code-review.md), which owns scope, evidence, read-only operation, report and severity. If links don't resolve, use the same paths under `~/development/projects/agent-playbooks/playbooks/software-factory-v2/` in a local checkout. After compaction, re-read this skill and the contract before continuing.

1. **Map Rust scope and supported configurations.** Identify relevant workspace members, library/executable boundaries, edition and minimum supported Rust version policy, resolved dependencies, feature/resolver settings, conditional compilation and supported targets. Inspect relevant tests, build scripts and macro inputs/implementations as source when needed. Don't assume Tokio, async, `unsafe`, FFI, `no_std`, or every platform/feature combination is supported or present.
2. **Trace ownership and lifetimes.** Check whether borrowing, consuming, sharing, returning and retaining data preserve actual storage and escape invariants. Look for reachable invalid references, unwanted copies of shared state and resources retained across operations where retention breaks the behaviour contract. A clone may deliberately detach a snapshot, release a lock or transfer work.
3. **Follow errors, panics and partial state.** Determine which failures callers must distinguish or recover from, whether useful context survives translation, and what remains after interruption or cleanup. `unwrap` and `expect` aren't defects when an established invariant justifies them: show the reachable unwanted panic or brittle assumption. Respect differing library, application and test contracts without prescribing an error crate.
4. **Inspect concurrency where present.** For concurrent or asynchronous code, read [concurrency](references/concurrency.md) before judging locks, task ownership or cancellation.
5. **Audit unsafe and foreign boundaries where present.** For `unsafe`, FFI or safety claims, read [unsafe and foreign boundaries](references/unsafe-and-foreign-boundaries.md) before judging their invariants.
6. **Check owned compatibility boundaries.** For serialized/foreign representations, feature forwarding or toolchain/target compatibility, read [compatibility](references/compatibility.md). Distinguish inspected configurations from uninspected targets/features or missing caller evidence in the report.
