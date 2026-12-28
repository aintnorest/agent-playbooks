# Agent playbooks

Playbooks for directing AI agents.

## What a playbook is

A playbook is everything one kind of repository needs for agents to work in it well: the documents it keeps, the processes that change it, and the skills, prompts, and goals that carry those processes out.

A playbook holds method only. Facts about a particular project, such as its commands, toolchain, and exceptions, stay in that project's repository. A repository uses one playbook or none.

| Playbook | For | Start here |
| --- | --- | --- |
| Software Factory | Building software products: a small vision, idea docs refined into slices, and slices built by agents with independent tests, reviews, and your sign-off | [`process.md`](playbooks/software-factory/process.md) |

A knowledge-base playbook is planned; so far it has only a [draft vision](playbooks/knowledge-base/docs/product-vision.md).

## Use the Software Factory

It is plain Markdown with nothing to install. Clone this repository to `~/development/projects/agent-playbooks`, the path its files fall back to when a link doesn't resolve, and point a session at the file for the step you want:

- **Returning to a project:** paste the [orient prompt](playbooks/software-factory/prompts/orient.md). It reports where things stand and drafts the next session's goal.
- **Starting a product or a rebuild:** use the [fresh-start goal](playbooks/software-factory/goals/fresh-start.md).
- **Shaping an idea:** paste the [refine-idea prompt](playbooks/software-factory/prompts/refine-idea.md).
- **Building a decided idea:** fill in the [build-slice goal](playbooks/software-factory/goals/build-slice.md).
- **Fixing a bug:** point the agent at the [fix-bug skill](playbooks/software-factory/skills/fix-bug/SKILL.md).
- **Reviewing a branch or pull request:** ask for the reviewers and point the agent at the [reviewer hand-off](playbooks/software-factory/skills/build-slice/references/role-hand-offs.md). It says which reviewers to run and what to give each one.

[`process.md`](playbooks/software-factory/process.md) lists every step and where work enters. Add [user-communication](playbooks/software-factory/standing/user-communication.md) to your harness's personal instructions so it applies to every session.

Sessions read the files from your checkout, so an edit here reaches every project that uses them.

## Working on this repository

Git hooks are in `lefthook.yml`, and the Markdown linter is pinned in `mise.toml`. Set them up once per clone:

```sh
mise trust
mise install
brew install lefthook
lefthook install
```

The pre-push hook lints all maintained Markdown. Run it by hand with `mise run lint-markdown`.

The repository's product vision and architecture are in [`docs/product-vision.md`](docs/product-vision.md) and [`docs/architecture.md`](docs/architecture.md). Working notes for the knowledge-base playbook are in [`docs/knowledge-base-playbook-notes.md`](docs/knowledge-base-playbook-notes.md).

## License

[MIT](LICENSE)
