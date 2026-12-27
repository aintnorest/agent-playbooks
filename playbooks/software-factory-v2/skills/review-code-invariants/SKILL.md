---
name: review-code-invariants
description: Review declared invariants, trust boundaries, ownership and authority rules across reachable paths. Use as a build-slice reviewer sub-agent for invariant enforcement. Not for single-language defects (review-code-typescript, review-code-rust, review-code-python) or design quality (review-code-design).
---

# Review invariant conformance

**Goal:** Find reachable violations of the rules the project declares must always hold.
**Done when:** Each applicable invariant and its reachable paths have an enforcement classification, or an explicit coverage limit.
**Stop and return early when:** No checkable invariants are declared, necessary context is inaccessible, or conflicting rules prevent judgment; finish supported checks and return the missing authority.
**Returns:** The contract's review report, with an invariant inventory, enforcement classifications and bounded path coverage.
**Not this job:** Inventing or relaxing invariants, general language or design review, or implementing corrections.

Follow the [code review contract](../build-slice/references/code-review.md), which owns scope, evidence, read-only operation, report and severity. If links don't resolve, use the same paths under `~/development/projects/agent-playbooks/playbooks/software-factory-v2/` in a local checkout. After compaction, re-read this skill and the contract before continuing.

1. **Inventory declared rules.** Read the supplied vision, product decisions, architecture docs, idea requirements, slice contract and repository rules. List each invariant with its source path and section: what must always or never happen, to which data or operation, at which boundary. Split independently failing parts. Include every invariant changed code can reach, not only those the change names; mark unreachable rules not applicable. Implementation, tests and comments alone do not establish an invariant. Goals without checkable rules and conflicting declarations are Questions. With no declared invariants, return zero findings, the documents searched and a question asking which rules to check.
2. **Load language qualifications.** Before judging a path, read its language section in [runtime authority](references/runtime-authority.md).
3. **Map sources and sinks.** Identify protected storage reads/writes, filesystem and process access, network calls, secret resolution, privileged commands and state transitions. Trace backward from sinks and forward from public/internal APIs, commands, IPC and process/sandbox bridges, jobs, webhooks, event/queue consumers, plugins, caller-executed code and administrative paths. Include connected unchanged paths where relevant under the contract. At a registry, router, event bus or plugin loader that fans beyond scope, verify scope is bound before dispatch, record that point and mark the uninspected continuation unverifiable; do not trace an unbounded graph.
4. **Locate authority.** Trace identity, tenant/owner scope, permissions, resource identifiers and limits on each path; quote where each deciding value is read. Trusted context is host-created or host-verified: an authenticated session, server lookup or host-set sandbox/connection property. Requests, messages, handles and supplied objects remain caller-controlled, including copyable or forgeable fields in previously host-issued objects. Choosing whose data to access from such a value without checking trusted context violates the applicable ownership/isolation invariant; types and names do not validate runtime input.
5. **Classify enforcement per invariant and path.** Use these classifications in Coverage, naming the languages and inspected paths:
   - **Structural:** A type, API shape or choke point prevents the violation; name the mechanism, such as binding trusted scope before caller code or a sole validating constructor.
   - **Convention:** Each call site must remember a check or correct value; list and count the sites. This is a finding only where a reachable path omits it, not merely because structural enforcement is possible.
   - **Violated:** A reachable path breaks the declared rule; connect its source-to-sink trace, the rule's source section and the line trusting caller input or missing the check.
   - **Unverifiable:** Uninspected code, configuration or runtime behavior prevents judgment; name what would settle it. Do not claim enforcement on untraced paths.
6. **Choose the narrow correction.** Prefer binding scope from trusted context, removing caller fields the host already knows, or one validating constructor/choke point. If structural enforcement needs a large redesign, identify the smallest check closing the reachable violation and leave the larger structural choice as a decision. Never widen the invariant; changing it belongs to its declaring authority. Route unrelated language defects to the owning sibling lens through Questions.
