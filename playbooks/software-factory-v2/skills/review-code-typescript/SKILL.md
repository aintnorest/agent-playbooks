---
name: review-code-typescript
description: Reviews TypeScript production behaviour and language-specific contracts. Use as a build-slice reviewer sub-agent for TypeScript correctness. Not for test quality (review-code-tests), unused code (review-code-unused), design quality (review-code-design), or Rust and Tauri internals (review-code-rust, review-code-tauri).
---

# Review TypeScript code

**Goal:** Find consequential TypeScript behaviour defects and language-specific risks without rejecting sound existing choices.
**Done when:** The assigned TypeScript scope, effective configuration and necessary connected contracts have been inspected, with supported findings or explicit coverage limits.
**Stop and return early when:** Missing source, configuration or a product decision prevents a supported conclusion; finish other supported checks and return the smallest unblocker.
**Returns:** The contract's review report, naming the TypeScript scope and effective configuration inspected, and separating boundary context from review targets.
**Not this job:** Fixes, independent reviews of other languages, test effectiveness, unused-code audits or design-quality reviews.

Follow the [code review contract](../build-slice/references/code-review.md), which owns scope, evidence, read-only operation, report and severity. If links don't resolve, use the same paths under `~/development/projects/agent-playbooks/playbooks/software-factory-v2/` in a local checkout. After compaction, re-read this skill and the contract before continuing.

1. **Map the TypeScript and its host.** Include relevant `.ts`, `.mts`, `.cts`, `.tsx`, handwritten declarations and TypeScript sections of mixed-format components. Read effective inherited compiler/project settings, package metadata, resolved dependencies and relevant host/build configuration. Don't assume React, Node, browsers, strict checking, ESM or a TypeScript-only repository.
2. **Trace contracts before syntax.** Follow representative inputs through validation or trusted construction, transformations, state changes and outputs. At JavaScript, network, persistence, IPC or foreign-language boundaries, compare actual producers, consumers and serializers or authoritative schemas: nullability, omission, discriminants and numeric/date representations. Declarations, assertions and generic calls alone prove neither runtime validation nor conversion. Check that guards establish the conditions they claim.
3. **Check ownership when present.** For shared mutable state, listeners/resources, promises or async callbacks, read [asynchronous ownership](references/asynchronous-ownership.md) before judging lifetime or completion.
4. **Check compatibility when relevant.** For module resolution, emitted code, package entry points or runtime APIs, read [runtime compatibility](references/runtime-compatibility.md).
5. **Confirm literal separators.** A file viewer can hide control bytes such as NUL. Before reporting a missing separator or a string/template-literal collision, confirm the literal's bytes with byte-level inspection or text search. A visible rendering or failed visible-text match alone does not establish the literal's contents; demonstrate the collision using the actual bytes.
6. **Find the source of truth.** Trace supported generated-client or declaration issues to the owning schema, generator or adapter, not hand edits to generated output or a competing definition. Inspect existing tests for the specific observable behaviour at risk.
