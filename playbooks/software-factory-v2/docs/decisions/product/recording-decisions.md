# Recording decisions: product decisions

How this playbook has projects keep their decisions. The rules are in [process.md](../../../process.md), Documents.

## Product and architecture decisions are kept apart

Chris, 2026-12-27

- **Decision:** product decisions live in one file per feature, plus a shared file for those that cross features, and are edited in place so they're always current. Each lasting architecture decision gets its own record, which never changes once accepted; a change of mind is a new record that supersedes it.
- **Why:** they answer different questions. In bureau, a product rule about who changed a setting ended up in two technical ADRs. Product decisions also change more often, so a new file for each change would bury the current answer.
- **Turned down:**
  - One format and one folder for both, which this playbook used from 2026-12-14: product decisions get lost among technical ones.
  - A new product record for each change of mind: the files pile up and the current answer gets hard to find.

## Lasting decisions outlive their idea doc

Chris, 2026-12-14

- **Decision:** when an idea is retired, its lasting decisions are kept with their reasons and the options turned down.
- **Why:** idea docs are deleted after their last slice ships. The reasons then survived only in git history, and agents reopened settled questions.
- **Turned down:**
  - Only the rule, with a short reason, in the document that owns it (software-factory v1): the options turned down are lost, so the same questions come back.
  - One running log (greenskinlabs): it grew into architecture detail and needed a disclaimer that older entries aren't instructions.
  - Keeping every decision: most don't outlive their idea, and many are reversed the first time the work is iterated on.
  - Running numbers in architecture record names: steward's research found one project with four records numbered `0002` after parallel agent commits (not independently checked).

## Recorded decisions are clean drafts the person confirms

Chris, 2026-12-14

- **Decision:** the agent writes each decision clearly and the person confirms it before it's kept. Their casual wording is never committed. If an entry turns out to lose something, the fix is more context in it.
- **Why:** answers given in conversation are often hard to follow on a cold read, and the person's confirmation is what gives a clean draft its authority.
- **Turned down:**
  - The person's own words: faithful, but unclear later and inconsistent between entries.
  - The agent's summary without confirmation: it can claim more authority than the person gave. In a knowledge-base study, a model-written summary was taken as broader authority in 21 of 30 cases (`dossiers/authorization-across-context-compaction.md`).
