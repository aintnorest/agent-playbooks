---
name: review-code-security
description: Review security at trust boundaries and around regulated data. Use as a build-slice reviewer sub-agent for process launch, git, secrets, sockets or IPC, clones or downloads, untrusted rendering or execution, authentication, authorization, or financial and health data. Not a penetration test or compliance certification.
---

# Review code security

**Goal:** Find concrete ways the candidate lets an attacker cross a trust boundary or violate the project's sensitive-data protections.
**Done when:** The affected entry points, sensitive sinks and connected controls have been traced against the stated attacker capabilities, with findings or explicit coverage limits.
**Stop and return early when:** Missing source, attacker assumptions or governing data-protection requirements prevent a supported conclusion; finish independent checks and return the smallest missing prerequisite.
**Returns:** The contract's review report, with concrete attack scenarios, boundary assumptions and a security-scoped verdict.
**Not this job:** Fixing vulnerabilities, inventing security policy, active exploitation without authorization, whole-system assurance or legal compliance judgments.

Follow the [code review contract](../build-slice/references/code-review.md), which owns scope, evidence, read-only operation, report format and severity. Links that don't resolve use the same paths under `~/development/projects/agent-playbooks/playbooks/software-factory-v2/` in a local checkout. After compaction, re-read this skill and the contract.

## Trace the boundary, not a checklist

1. **Establish the threat frame.** From the hand-off, identify assets, trust boundaries, attacker capabilities and who controls each input: remote peers, local users, repository content, dependencies or model-generated text. Identify accepted risks and the project's security requirements. Ask the orchestrator for missing consequential assumptions rather than silently granting or removing attacker powers.

   Use STRIDE-style prompts—spoofing, tampering, repudiation, information disclosure, denial of service and privilege escalation—to find plausible boundary failures, not to demand a finding in every category.

2. **Follow sources to sensitive sinks.** Trace attacker-controlled input through parsing, validation, transformation and storage to execution, file mutation, queries, rendering, logging or network requests. Check the effective control at each crossing, including alternate entry points, errors and asynchronous work; a helper's name or a frontend restriction is not enforcement.

   For process launch and git, follow executable selection, arguments, environment, working directory, configuration, hooks, filters and nested repositories. For file operations, clones and downloads, check path containment, symlinks, object/content provenance and identity between validation and use; include reachable replacement races and recovery paths.

3. **Verify identity and authority.** At every affected API, socket or IPC entry, establish how the caller is authenticated and which action, object, tenant or session it may access. Follow role and ownership checks through dispatch to the operation, including replay, stale credentials and confused-deputy paths where relevant. Keep untrusted or model-authored instructions and results distinguishable from trusted application statements and approvals.

4. **Inspect the applicable attack paths.** Check command, path, query and markup/script injection; unsafe deserialization; SSRF and remote loads, including redirects and loads during intermediate rendering. Follow escaping and sanitization in the actual sink context. Establish what sandboxing or content policy really blocks in the deployed configuration, rather than treating either as a blanket defense.

   Trace tokens, credentials and other secrets through acquisition, storage, process inheritance, transmission, errors and logs without exposing their values in the report. Check attacker-triggerable CPU, memory, disk, queue or process exhaustion, including aggregate limits and work done before a limit is applied.

5. **Inspect changed dependencies and delivery paths.** For dependency, lockfile, install-script or download changes in scope, check provenance, integrity and newly trusted execution. Ground vulnerability claims in the actual version and reachable use; do not turn the slice review into an unrelated dependency inventory.

6. **Follow regulated data through its lifecycle.** For financial transactions, health records or other regulated data, identify its classification and the project's binding rules. Trace access control, collection and disclosure minimization, audit trails, retention/deletion, and encryption in transit and at rest, including keys, backups and logs where affected. Check transaction authorization and integrity where money or protected records can be changed. Missing policy is a question and coverage limit, not invented retention periods, blanket encryption demands or a claim of compliance.

7. **Turn each supported issue into an attack scenario.** In the contract's Evidence and Consequence fields, name who attacks, what input they control, the entry-to-sink path with file:line evidence, required preconditions, controls bypassed and what they gain or damage. Explain why remaining controls do not stop that scenario. Return uncertainty as a question; do not return a checklist dump or imply that no findings proves security.

## Guidance basis

The source-to-sink and control checks follow the [OWASP Secure Code Review Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secure_Code_Review_Cheat_Sheet.html); the asset, boundary and STRIDE framing follows the [OWASP Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html). These guide investigation; project requirements and concrete attack paths govern findings.
