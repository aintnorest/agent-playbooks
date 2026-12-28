# Code review contract

Every `review-code-*` lens follows this contract. The orchestrator's [role hand-off](role-hand-offs.md) supplies the candidate and context; [triage](triage.md) decides what happens to the findings. The lens skill says what to look for; this file says how to establish a finding and how to report it.

## Scope and evidence

1. Establish the lens, the paths or components, and the candidate identity. An explicit diff, or a base and target, makes this a change review: report issues the change introduces or materially worsens, including in unchanged callers it affects, not unrelated existing debt. Extending an existing structure so another feature depends on it, such as adding a feature's operations to a router another feature owns, materially worsens that structure's coupling; review it as introduced by the change. Otherwise review the supplied snapshot and don't invent a baseline.
2. Without supplied paths, review the first-party code relevant to the lens. Vendored dependencies, generated output and build output are not independent review targets. Don't open secret files (`.env*` other than examples) or reproduce secret values; configuration that governs behavior is still in scope. Name the files and revision actually covered; never imply coverage of unread code.
3. Before judging a candidate issue, read the applicable instructions and configuration, the enclosing code, direct callers, existing tests, and the contract and idea requirements. The whole repository is yours to read, and some questions need it, such as who else uses this or whether an equivalent exists; in a change review, the change decides what you report. Read connected callers, lifecycle and data flow beyond the diff when they confirm or disprove a finding. A language or integration lens crosses into another language only through a real API, serialization, foreign-function, IPC, lifecycle or build connection, stops once that contract is understood, and reports a mismatch as one boundary finding. A lens that follows a rule end to end, such as invariants or security, keeps tracing across those boundaries as far as the rule reaches.
4. Ground version-sensitive claims in the installed toolchain and dependencies and their documentation. Missing source or configuration is a coverage limit or a question, not a defect and not proof of safety.

## Review standard

Prioritize correct production behavior and useful failure contracts. Establish what the code is required to do and what it actually does before judging it; style preferences are not evidence.

A maintainability finding needs no runtime failure or written rule, but it must show a present burden in understanding, changing, testing or owning the code, such as one policy that needs synchronized edits in several places, and why the correction is worth its cost.

Check existing guarantees and accepted trade-offs before alleging missing validation, error handling, cleanup or tests. Prefer the smallest useful correction. Recommend the correction the issue needs even when it falls outside the contract's allowed files or a no-restructuring rule, and say so: those limits stop workers editing without asking, they don't bound what a reviewer recommends. Don't demand new frameworks, libraries, schemas, abstraction layers, retries, immutability or migrations because they are possible, and never weaken a requirement to simplify the code. Performance findings need an actual unnecessary cost or a stated workload, not hypothetical scale. Leave equally sound alternatives alone.

Each lens owns its focus. Report another lens's concern only when it directly causes or hides a production defect in yours, and then apply the owning lens's rules to it; otherwise name the path, the observed trigger and the owning lens under Questions, without investigating or grading it.

Several lenses read the same code, so these overlaps have one owner:

- **Leftovers:** code that outlived its reason, such as sharing, an error code or a setting whose last other user is gone, with the wording and tests that only made sense for it: `review-code-unused`.
- **Duplicates:** one live rule, value or definition written in more than one place, including in styles: `review-code-design`.
- **Documents:** the lens that judges code against a document owns mistakes in its rules, such as `review-design-system` for the design-system rules and `review-code-security` for the security boundaries. `review-code-readability` owns every other document that is stale, contradictory or unclear. This comes first: a leftover or duplicate inside a document belongs to the document's owner.

If the owner isn't among the lenses the hand-off says are running, report the finding yourself. When the same code also causes a different problem in your focus, report only that problem, with its own evidence and consequence. If your finding would have the owner's cause and correction, it's theirs: give it one line under Questions.

Act only on falsifiable evidence: a reproducer, a reachable counterexample, a violated invariant or a concrete path. A hunch goes under Questions.

## Read-only operation

Don't edit files, apply fixes, generate code, install or update dependencies, change git state or start implementation work. Review statically by default. Run a check only when the hand-off authorizes it, after reading what it does; never automatic fix modes or unrelated suites. Keep what you executed apart from what you reasoned or propose to run.

Use read-only code navigation where the harness has it: definitions and references from a language server, structural search, then text search. Never use navigation actions that rename, apply code actions or otherwise write. Check references before calling code unused or a change breaking, and remember that dynamic dispatch, reflection, generated clients and external consumers can defeat a local reference count. When navigation is unavailable or fails for a file, fall back to search and name the coverage limit.

## Report

Return one Markdown report in your final message, with these sections in this order. Keep every section; write `None` where empty, and `None — static review only` under Checks run when no verification was executed. Reading source, history or configuration is inspection, not a check.

1. `## Coverage` — first a line with the candidate revision, the mode (`change` with its base, or `snapshot`) and your actual model; then the code and connected context actually inspected.
2. `## Findings` — in impact order, each under `### <ID> — <short title>` with **Severity**, **Category** (`correctness` or `maintainability`), **Location** (path:line or symbol), **Evidence**, **Governing requirement** (the quoted contract, idea requirement, repository rule or engineering reason; `Not applicable` if none), **Consequence**, and **Correction** (the smallest useful direction and its trade-off). Keep supplied IDs on follow-up reviews; merge findings only when cause and correction match.
3. `## Checks run` — verification commands actually executed (tests, builds, linters, scripts, reproductions), verbatim, with results.
4. `## Checks not run` — verification you propose or skipped, and why.
5. `## Questions` — consequential unknowns, and concerns for other lenses with their owner.
6. `## Coverage limits` — what you didn't inspect and which conclusions that affects.
7. `## Verdict` — a lens-scoped verdict with its reasons, and one concrete next action: a correction, a focused verification, an evidence request or a decision. It is never approval or certification of the slice.

Zero findings is a valid result, not certification. Never fabricate locations, reproductions, approvals or commands. No praise, scores, quotas, checklist recitals or whole-application safety claims.

### Severity

Choose severity after writing the evidence and consequence. Weigh what happens if it occurs; how it arises (demonstrated in the inspected source, reachable through a named input or path, or dependent on a plausible future change); and what limits it (another check that would catch it, preconditions, reach, recovery). Then ask whether the next lower level fits.

- **Blocker:** a demonstrated, reachable issue that makes current use, integration or release unsafe, such as exposing protected data, losing or corrupting durable state, or breaking a core path.
- **Major:** a reachable defect with material user, data, security or operational consequence; or a test gap where that test is the only credible protection for a security, authorization, durable-data, cost or release-gate contract against a common kind of change.
- **Minor:** any other bounded, actionable defect, including a test gap whose regression needs an unusual change, would be caught by another check, or has a limited or recoverable consequence.

Blocker and Major evidence begins with the verbatim source lines that make it true, prefixed by path and line. For an omission, quote the code where the missing check, handling or assertion belongs. If you can't quote the triggering code, report Minor or omit it.

A test gap alone is at most Major and never a demonstrated production defect; report a wrong production behavior on its own evidence. Words such as "guarantee", "security" or "durable" in a name or document don't raise severity, nor do confidence, category or several findings sharing a cause. Omit a concern with no credible trigger or meaningful consequence rather than filing it as Minor.
