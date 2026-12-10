---
name: review-design-system
description: Review changed user-facing UI for conformance to the project's design-system rules and supplied approved mockup or reference screens. Use as a build-slice reviewer sub-agent for frontend changes. Not a taste, UX or product-acceptance review.
---

# Review design-system conformance

**Goal:** Identify supported departures from the project's design system and the supplied approved visual reference in changed user-facing UI.
**Done when:** Affected UI and shared styling or components have been compared with applicable rules and supplied references, or the missing coverage is explicit.
**Stop and return early when:** No frontend changes exist, or missing rules, source or reference context blocks a supported conclusion; finish independent comparisons and return the limit.
**Returns:** The contract's review report with rule-to-evidence findings and a conformance-only verdict, except the exact no-frontend response below.
**Not this job:** Designing a screen, choosing product behavior, imposing personal taste, a general UX/accessibility audit or deciding whether the person got what they wanted.

Follow the [code review contract](../build-slice/references/code-review.md), which owns scope, evidence, read-only operation, report format and severity. Links that don't resolve use the same paths under `~/development/projects/agent-playbooks/playbooks/software-factory-v2/` in a local checkout. After compaction, re-read this skill and the contract.

## Compare against the project's own rules

1. **Establish whether UI changed.** Include user-facing markup, styles, tokens, component definitions and shared code whose changes alter a screen; do not decide from file extensions alone. If no UI file changed, reply exactly `N/A: no frontend changes` and stop. This is the sole exception to the contract's report format.

2. **Locate the governing system.** Identify the project's conventions document, design-system rules, token definitions, component library and relevant existing usage. Establish which rules bind this change and any explicit exceptions; existing inconsistent code is not permission to repeat a violation.

   If the project has no design-system rules, report that as a coverage limit rather than inventing them. Compare any supplied reference where possible, but do not describe the absence of rules as a clean conformance result. If sources conflict, return the exact conflict as a question rather than deciding a new convention.

3. **Compare token use.** Where the project's rules require them, check semantic tokens for colour, spacing, size, typography, borders, radii and other defined values instead of raw literals or new local substitutes. Follow aliases to their definitions and check supported themes or variants affected by the change. Distinguish an expressly permitted one-off value from an unsupported bypass; do not ban all numeric values by default.

4. **Check reuse before additions.** Compare new or changed controls and patterns with the existing component library and its supported variants. Identify near-duplicates or custom markup that bypasses an applicable shared component, naming the existing equivalent and the rule it violates. Do not demand a new abstraction solely because two elements look alike.

5. **Check defined semantics and minimums.** Compare interaction states and colour meanings with the rules: for example selected, disabled, loading, destructive, error and success states where affected. Check the accessibility minimums the project states, such as labels, keyboard/focus behavior or contrast, at the changed boundary. Do not silently expand this into a general accessibility certification or grade unstated preferences as defects.

6. **Compare the supplied visual target.** Use the approved mockup or reference screens from the hand-off for the same screen, state, viewport and theme where available. Check layout, hierarchy, component choice, spacing and visible states for concrete divergence, accounting for approved deviations. Cite the reference and candidate screenshot or code evidence; code alone cannot establish rendered alignment or visual fidelity.

   If the reference or comparable candidate screenshot is absent, name which comparisons remain unverified. Do not invent a mockup, infer approval from an existing screen, request a redesign or claim that static conformance proves the finished screen matches the intended result. An unresolved conflict between the reference and binding rules goes back to the orchestrator.

7. **Return a bounded verdict.** For each finding, connect the exact project rule or supplied reference to the departure, its user-visible consequence or present maintenance burden, and the smallest correction using the existing system. Keep unsupported preferences out of Findings. In the verdict state: “This checks conformance only; it does not establish that the screen is what the person wanted.” Missing visual evidence remains a coverage limit even with zero findings.
