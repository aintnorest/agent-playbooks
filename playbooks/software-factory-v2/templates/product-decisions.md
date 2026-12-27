# Product decisions

A product decision is about what the product does for people or promises them, however it's built. These files hold the ones in force, so anyone can look up a feature and see what was decided and why. The [process](../process.md) says which decisions last, and how to tell a product decision from an architecture one.

- **File:** one per feature, at `docs/decisions/product/<feature>.md`, using the project's own name for the feature. A decision that binds more than one feature goes once in `docs/decisions/product/shared.md`; feature files link to it instead of repeating it.
- **Always current:** when a decision changes, edit its entry so it reads as if written today. If someone might propose the old choice again, it becomes an option turned down, with why. No amendment notes or superseded entries: git keeps the history. Delete an entry that no longer applies.
- **Authority:** the entry is the rule to follow, within the product vision. If the vision already states the rule, link to it and keep only the reasons and the options turned down here. Raise a conflict with the vision to the person.
- **Wording:** the agent drafts it clearly, and the person confirms every added, changed or removed entry before it reaches main. Their casual wording is never committed.
- **Product only:** a few lines each, with nothing about how it's built. That belongs in the architecture docs, or in an [architecture decision record](architecture-decision-record.md) that links here.

Each entry has a heading that states the decision, who decided and when it was last changed, then the decision in full, why, and what was turned down. Leave out what doesn't apply.

## Example

`docs/decisions/product/settings.md`:

```markdown
# Settings: product decisions

## Bureau shares the Codex sign-in on this Mac

Chris, 2026-12-16

- **Decision:** Bureau uses the same sign-in as the Codex app and command line. Signing out
  of Bureau signs them out too, and the account row says so.
- **Why:** it's simpler. Someone already signed in to Codex is signed in to Bureau.
- **Turned down:** a separate sign-in for Bureau. It means signing in twice.
```
