# Proving a slice

The orchestrator owns proof on the integrated candidate. Proof items were written before code so success cannot be redefined around the implementation. Passing implementer-written tests, a review verdict or a worker's confidence does not replace the method named by an item.

Inspectable worker artifacts count once the orchestrator checks that they support the claim and match the candidate and environment; authorship is not a reason to reject evidence.

For each proof ID retain its claim, candidate identity, exact command or action, environment and input, expected versus observed result, evidence location and status:

- `proven`: the named method was exercised and supports the claim.
- `unproven`: not exercised, blocked, or insufficient evidence; say exactly what is missing.
- `contradicted`: an observation violates the claim; retain the failing evidence and repair it.

These mean supported, unknown and contradicted intent respectively; don't turn a planned person-check into a claimed pass. No slice is ready for its OK with unproven or contradicted required items. If access prevents proof, report the missing prerequisite and what the person must observe; keep the item unproven until that observation is actually returned.

## Running product

Start or restart the product yourself when you can; do not ask the person to do operational work you can perform. Keep the desktop-input restriction below.

Use the safe development environment named by the contract, not installed production data or credentials. Exercise the real entry point and consequential downstream behavior: the visible result, persisted state after reopening, failure handling, or lifecycle transitions the contract names. A direct internal function call cannot establish that the UI or public entry point is connected.

Don't drive the person's desktop with synthetic clicks or keystrokes unless they've said they're away: input can land in whatever window they're using. Otherwise, leave GUI observations to the person's try-it at the next checkpoint and keep the item unproven until they report back.

Record enough actions, inputs and observations to repeat the check. Where support differs by runtime, provider or platform, run the required combinations and name omissions. Check an invalid/failure path when the contract requires it, not just the happy path. Screenshots or logs help only when they demonstrate the actual claim.

## Real-data or pipeline evidence pack

Run the actual pipeline on pinned representative inputs, including the hardest known real input from the start. Do not substitute synthetic fixtures for evidence that the design works on real data. Retain:

- Candidate, commands, configuration, schema/tool versions and corpus identity, with safe reproducible input locations.
- Baseline and resulting metrics against the contract's thresholds, denominators and failure/held reasons; breached thresholds contradict proof.
- Inspectable examples: source alongside result, both representative and worst cases, with selection method and known exclusions. Summary numbers alone can hide the failure.
- Compatibility evidence when data shapes or schema versions change: old artifacts read as promised, explicit version behavior and no silent upgrade contrary to the contract.

The pack should let the person judge the outcome without reading code or scrolling through raw dumps. Keep sensitive data within its existing access boundaries.

## After a repair

Keep the original failing observation. Rerun affected acceptance tests, integrated project checks and proof methods against the repaired candidate; invalidate evidence made stale by the change. Record actual results, skips and limits separately. Passing protected acceptance tests, integrated product/data proof, and the person's requested observations are three different claims, not one green status.
