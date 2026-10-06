---
state: active
approved: 2026-09-30
---

# Roadmap

<!-- What goes in each section, and how items move between them: see "Roadmap" in the Software Factory playbook's guides/product-documentation-process.md. -->

## Status

This roadmap records current priorities and later opportunities. Developer approval activates it; record the actual approval date in frontmatter when that occurs.

## Now

## Next

- **Plan progress reporting.** A supervising tool cannot reliably show task progress if it must parse the run ledger. The execution owner should report each task's state as execution proceeds, in the progress shape that consumer defines. Wait for that documented shape rather than designing a separate one.
- **Candidate-bound verification receipts.** The implementation guide requires validating the exact frozen candidate and integrating only if its commit is unchanged, but nothing machine-checkable ties check evidence to that commit: `run_check` records command, status, and log, not which commit it verified, so evidence from an earlier candidate can pass for a later one. A receipt per acceptance, integration, and final check would record task, base and candidate commits, command, working directory, outcome, and log, keep worker-reported results apart from observed ones, and refuse when the checkout is not at the stated commit or has changes. Receipts would also let a resumed run tell apart dying after verification but before integration, integrating without updating the ledger, and a missing task worktree, and could travel with plan progress reporting. Open: extend `run_check` or add a tool; where receipts live. Modelled on CodeAF's frozen submissions and claim-versus-observed records; the closed Beads issue `ap-ei5` holds the source references.
- **Document-status migration.** Older repository documents lack the status frontmatter needed to establish their authority. A guided migration would let an agent propose state, revision, and acceptance date from evidence for the developer to confirm.

## Later

- **Repositories that aren't products.** Repositories holding no product documents need a way to declare that scope so agents do not propose product documents there. This opportunity remains pending the developer's decision.
- Per-finding review reporting: a tool through which reviewers publish each finding’s ID, severity and location so a supervising tool can track responses to individual findings; designed when such a consumer defines its need.
- **Worker context packets.** Workers in a plan run explore the same code independently and guess the same missing paths, spending tokens the orchestrator already spent. The orchestrator could hand each worker the exact files, interfaces, and excerpts its task needs. Needs evidence first: measure repeated exploration and wasted reads across real plan runs before designing it.
- **Feature record.** Once a feature is done, its system design, technical designs, and implementation plans have served their purpose. One shorter record of what still matters could replace them: decisions and their reasons, contracts still in force, deviations from plan, and known limitations or issues. Git history keeps the originals, and facts that outlive the feature move to the living documents that own them.

## Done

- **Pinned read-only install.** Started 2026-10-05; finished 2026-10-05.
