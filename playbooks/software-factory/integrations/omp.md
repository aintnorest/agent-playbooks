# Install the playbook in OMP

The playbook installs per repository: the consuming repository pins a release in its `mise.toml`, as the [repository README](../../../README.md#install-in-a-repository) describes. Nothing else is copied into consuming repositories except one `AGENTS.md` tripwire line.

Enabling this package directory, `playbooks/software-factory/` in the `agent-playbooks` repository, as an OMP extension package exposes:

- `agents/` — one agent per task, naming the model, tool boundary, and the skill it autoloads.
- `skills/` — the generated skill directories (`SKILL.md` plus `references/` files read through `skill://<name>/references/<file>`) those agents load.
- `check_implementation_plan` — a read-only tool for plan syntax, the task DAG, and protected diffs. For assigned tasks, protected-diff also checks the recorded non-nested worktree under `OMP_WORKTREE_DIR` when set, otherwise `<main-root>/.worktrees`, branch, and clean candidate tip. Only the in-repo `.worktrees` location needs Git ignore. The main root comes from Git's common directory; `repo` may name the main or a linked checkout. It cannot prove where commits originated. It runs the bundled Python validator, so `python3` and Git must be on `PATH`.
- `check_doc_status` — a read-only tool for document status checks, metadata as JSON, and frozen diffs that reject edits to delivered documents or unversioned system-design changes.
- `run_check` — runs a foreground project command with Bash pipefail, a timeout, and a full combined-output log outside the repository. It reports `passed`, `failed`, `timed-out`, or `unavailable`; with `expect`, an exit-0 command passes only when its full log matches that evidence. Project commands may write project files. See the [runner details](../README.md#changing-the-playbook).
- `request_developer` — validates a version-1 developer-request object against `guides/developer-request.schema.json` and returns Markdown. Request fields are the tool arguments themselves, not a nested `request` property. The call arguments are the machine-readable observer contract; consumers observe those arguments rather than parse Markdown or depend on OMP's presentation. The tool does not contact the developer or collect an answer.
- `collect_agent_runs` — a read-only tool that finds one Playbook agent's runs in OMP session transcripts within a time window and returns JSON pointers: transcript paths and 1-based line numbers for each run's task, skill read, final report, the parent session's dispatch and result delivery, and the developer's next message, plus `Friction:` lines from final reports. It reads `~/.omp/agent/sessions` unless given another sessions directory, such as one kept by a separate OMP profile, and needs `python3` and Git on `PATH`.
- `doc_approval` — wraps `scripts/doc-approval.py` with `status`, `revoke`, and `accept` modes. It reads approval validity from both approval files and records or revokes agent acceptance in the consuming repository's `docs/agent-approvals.json`. `accept` takes no evidence: it requires a review ledger closed on the current body hash and writes generated ledger evidence; otherwise it refuses with `review-not-closed`. It refuses acceptance or revocation of developer-gated or ungated documents.
- `review_ledger` — wraps `scripts/review-ledger.py` for harness-owned document and feature-coherence reviews. `status` ingests saved reports and shows each round's mode, the next round's mode, findings and decisions, recurring issues, per-round line counts and overall growth, receipt validity, and `next`. `decide` records each `<round>:<id>` as `accepted`, `rejected`, `nit` (Minor only), or `duplicate` (with an earlier reference), always with a reason; reopening a rejection requires new evidence. Recurring duplicates of accepted Blocker/Major findings reopen blocking work; duplicates of rejected findings close quietly. `void` records a reason for an unavailable or unparseable report. `close` records the current body hash once every finding is decided and no blocking work remains; apply accepted Minors first. `request-full` takes `path` or `feature` and a reason (the developer asked, or a strong reason such as a sweeping change that could cascade), records it, and consumes it on the next dispatch. Use `path` for a document or `feature` for coherence; omit both in `status` to read all ledgers.
- `factory_status` — wraps `scripts/factory-status.py` to report the current feature and slice, document states and approvals, open gates, the next document-derived step, and ambiguity between unfinished features. When the next step creates a feature document whose path has a section in that feature's [notes](../guides/product-documentation-process.md#feature-notes), the step names that section.

The checkers invoke Git with `--no-optional-locks`, including protected-diff and frozen-diff checks, so inspection does not refresh or write the consuming repository's index. For protected-diff, a null or empty `worktreeRoot` is treated as absent; an assigned candidate still requires the recorded worktree root. An explicitly empty `task` is rejected rather than treated as absent.

Two playbook agents spawn `scout` for independent repository research. `scout` ships with OMP and is not provided by this extension.

OMP's task `isolated` creates a temporary workspace, applies its patch or cherry-picks its branch back into the parent checkout, then removes the workspace. It cannot pin a worker to the orchestrator's chosen persistent worktree, so leave it off for plan execution. An ordinary task inherits the parent's working directory; it has no per-item directory setting. The orchestration skill assigns `<task-worktree-root>/<name>` and requires explicit worktree paths for every file operation and command. [Worktree creation and worker handoff](../guides/product-documentation-process.md#4-create-each-worktree-and-hand-off-bounded-work) owns root selection, ignore checks, and ownership. The protected-diff gate checks worktree identity and candidate state, not commit provenance. File-changing workers stay isolated; read-only code reviewers intentionally inspect the completed integration branch without their own worktree.

## Install

Follow [install in a repository](../../../README.md#install-in-a-repository) in the repository README. This playbook's tool name is `http:agent-playbooks-software-factory` and its package path is `playbooks/software-factory`, as in that README's example. To use a local checkout instead of a release, follow [use a local checkout instead](../../../README.md#use-a-local-checkout-instead).

### Explicit pinned copy

A launcher may keep an immutable copy of the package outside the consuming repository. Start OMP in the consumer's working directory and name the **package directory**, not just its extension file:

```sh
omp --no-extensions --extension /absolute/path/to/software-factory \
  --config /absolute/path/to/software-factory/omp-settings.yml
```

OMP resolves the directory's `package.json` `omp.extensions` entry to `omp-extension.ts` and discovers that root's `agents/` and `skills/`. `--no-extensions --extension /absolute/path/to/software-factory/omp-extension.ts` loads all contract tools and hooks, but **not** the sibling agents or skills. Do not pass `--no-skills` when loading the playbook's skills. `--no-extensions` also excludes ambient extension packages and their commands; hand-started sessions normally keep discovery enabled through the mise overlay instead.

Evidence: installed OMP v18.6.1's `--help` documents `--extension`, `--no-extensions` (explicit paths still work), and repeatable `--config`. Its `docs/extension-loading.md`, “Enable/disable controls” and “Path and entry resolution,” documents explicit-only package roots and manifest expansion; `docs/task-agent-discovery.md`, “Discovery inputs and precedence,” states that file entrypoints have no `agents/` directory to scan. `python3 scripts/check-omp-load.py` exercises both forms without a model turn: file entry loads every tool without package capabilities; directory entry additionally exposes every agent through the task description and every hidden skill through enabled skill commands.

The copy needs no installation, build, writable checkout, or development dependencies. Runtime Python disables bytecode writes without setting `PYTHONDONTWRITEBYTECODE` in project-command environments. Consumer paths resolve from tool arguments or the session working directory, never the package root; approval and review-ledger writes stay in the consumer, and gate-runner logs stay outside it.

## Verify

`/agents` lists the playbook agents. Dispatch one by name, or describe the task and let OMP select by description. The draft, review, and orchestration implementation-plan agents each include `check_implementation_plan` in their task-agent tool list, and `review-friction-agent` includes `collect_agent_runs`.

The generated skills are marked `hide: true`, so they deliberately do not appear in the global skill menu. Hidden skills remain reachable through `skill://<name>` and `/skill:<name>` when `skills.enableSkillCommands` is enabled. Agents autoload their own skills; load the factory skill explicitly as described below. An empty skill menu is expected, not a failed install.

The `review-code-*` agents list `ast_grep` and `lsp` in their tools, but OMP withholds both from spawned agents by default. The package's `omp-settings.yml` enables `astGrep.enabled` and `task.enableLsp`, and the install step appends it to the generated overlay, so both apply only in repositories that use this playbook. When OMP loads the package another way, add that file's settings to the configuration that loads it.

`task.enableLsp` gives spawned agents LSP; agents with a `tools` list receive only its read-only actions. It costs extra tokens for every agent that lists `lsp`. `lsp` also needs each project's language server on `PATH`, for example `rust-analyzer` (`rustup component add rust-analyzer` for every toolchain the project uses), `typescript-language-server`, or `basedpyright-langserver` (or `pyright-langserver`) for Python. Restart OMP after changing these settings. If a project uses mise shims for language servers, follow the [project tooling guide's trust instructions](../guides/project-tooling.md#trust-configuration-outside-ci).

## Software factory

In the consuming project's main interactive OMP session, enter:

```text
/skill:orchestrate-factory
```

This loads the factory procedure into the session that talks to the developer; there is no `orchestrate-factory-agent`. The main session drives the next step and dispatches drafting, review, implementation, and fix agents. To opt a new or existing consumer project in, the developer creates `docs/user-approvals.json` by hand; `{}` is valid initially. Migrate legacy product-document approvals using the [consumer migration guide](../guides/migrations/0.1.0-to-1.0.0.md).

The presence of `docs/user-approvals.json` opts that repository into enforcement. Every factory hook is inert when the file is absent. `docs/agent-approvals.json` may be absent until the first agent acceptance. The [process guide's approvals section](../guides/product-documentation-process.md#approvals) owns approval rules, and the [code-review cycle](../guides/code-review.md#review-cycle) owns implementation and fix review rules.

The extension registers these hooks:

| Hook | Runtime effect in an opted-in repository |
| --- | --- |
| Approvals-file guard (`tool_call`, all sessions) | Blocks direct `edit`, `write`, and `ast_edit` paths, globs, directories, or aliases targeting `docs/user-approvals.json` or `docs/agent-approvals.json`; blocks shell/eval text that names either file with a write pattern. Reads remain allowed. The developer edits the user file by hand; agents use `doc_approval` for the agent file. |
| Default-branch guard (`tool_call` on shell/eval, all sessions) | Blocks recognizable `git push` destinations targeting the default branch (including refspecs, force prefixes, configured pushes, and implicit upstreams), `git merge` on that branch, and every `gh pr merge`. Local `origin/HEAD` determines the default, falling back to existing `main`, then `master` refs; unknown defaults or destinations fail closed, without network. Review-branch pushes remain allowed. One shared refusal directs the developer to perform the final merge in their own shell or GitHub UI outside agent tool calls; chat authorization does not bypass it. See [Git workflow](../guides/product-documentation-process.md#git-workflow). |
| Creation guard (`tool_call`, all sessions) | Blocks creation of a downstream document while a prerequisite approval gate is open. Edits to existing documents remain allowed. The refusal names the open gate and expected next step. |
| Implementation gate (`before_subagent_spawn`) | Blocks `orchestrate-implementation-plan-agent` until the current slice's TDD and plan have valid approvals and its upstream developer gates are approved. Worker, reviewer, and fix-agent spawns are not gated. |
| Review-round gate (`tool_call` on `task` with `review-doc-*`, main session only) | Resolves one matching document or feature coherence subject, records its round, and selects its mode. Documents receive blind full reviews until a full round has no accepted Blocker/Major, or, from the seventh full round on, no accepted Blocker, then change checks; existing documents without ledgers get a full first review. Coherence is full initially and when the set gains a document, otherwise a change check; `request-full` overrides the next mode. A change check receives the baseline diff and accepted fixes, including recurring ones, never rejected findings, dispositions, verdicts, or totals. Unchanged content is refused for change checks. Dispatch also refuses pending reports, undecided findings, or an accepted Blocker/Major returning a second time after its fix; the developer's next answer lifts cycling refusal, and another return refuses again. Coherence requires a recorded system-design/TDD specialist round and every feature document ledger settled (no pending round, undecided finding, or open blocking finding); post-coherence edits receive change checks. Subagent reviewer dispatches are unrecorded. |
| Ledger write guard (`tool_call`, all sessions) | Blocks direct `edit`, `write`, `ast_edit`, and shell/eval writes to `.playbook/reviews/`, including aliases and enclosing paths. Only Playbook hooks and `review_ledger` write tracked ledgers. |
| Status line (`before_agent_start`, main session only) | Appends document-derived factory status and pointers to `review_ledger status` for review rounds and `skill://orchestrate-factory` without replacing the base prompt. Execution phase remains with the skill; ask it for full status. |
| Version status (`session_start`, interactive sessions) | Shows `software-factory <version>` from the loaded package's `VERSION` in OMP's footer status, in every repository, so the developer can see which installed release the session loaded. |

When unfinished work spans multiple features, order and implementation hooks do not block; status reports the ambiguity instead.

Dispatch each drafting revision as a new `task` spawn carrying the document and accepted findings. Prefer a new run rather than messaging a finished drafter because OMP's `wait` returns only for jobs the session started; it cannot block on that resumed drafter's next result.

| Command | Effect |
| --- | --- |
| `/playbook-hash <path>` | Reads and hashes any existing file inside the repository, then shows its path and paste-ready `"<path>": "<hash>",` entry line in an informational notification. Writes nothing. |
| `/playbook-hash` | Lists the current paste-ready entry line of every developer-gated, non-superseded document, grouped as changed since approval, not yet approved, and approved. Writes nothing; paste only the entries you approve. |

To record developer approval, run `/playbook-hash <path>` with a repository-relative document path and paste the displayed entry into `docs/user-approvals.json` after accepting the document under its gate's meaning. Agents render a developer request including `review_ledger status`; they cannot paste the entry on the developer's behalf. After review and checks, agents close the current document ledger and use `doc_approval accept` without evidence for a TDD or implementation plan, or `revoke` with a reason to withdraw acceptance. Body changes lapse approval and make an earlier review receipt stale.

These checks target forgotten or skipped steps, not deliberate circumvention. The factory needs only OMP and the Playbook; it is not a security sandbox.

## Developer requests and OMP's built-in ask

The [communication policy](../guides/communication-policy.md#rules) owns request content and sequencing in OMP. Validate/render through `request_developer` first and include its Markdown verbatim in the developer-facing message. The tool is declared by `draft-implementation-plan-agent`, `draft-prd-agent`, `draft-product-vision-agent`, `draft-skill-agent`, `draft-system-architecture-agent`, `draft-system-design-agent`, `draft-technical-design-agent`, `orchestrate-implementation-plan-agent`, and `orchestrate-fix-agent`. Task subagents are headless: they return the rendered request verbatim to their caller, who owns developer escalation and any interactive `ask` call. Do not add `ask` to task-agent tool lists.

For a blocking decision, the interactive caller then calls the built-in `ask` tool with one entry in `questions: [{id, question, options, recommended}]` for the current rendered request: put the complete rendered Markdown in `question`, copy the decision's option labels in the same order into `options: [{label}]`, and set `recommended` to the zero-based index of the named recommendation. This preserves full context in both the rich dialog and the fallback picker; do not rely on option previews or a previous message for essential facts.

`ask` is interactive-only: OMP registers it only when the session has a UI, and `omp --help` identifies it as “Ask user questions (interactive mode only).” Its documented interface accepts descriptions and previews, but fallback selectors do not display previews. It adds its own `Other (type your own)`, `Chat about this`, and `Next →` controls; do not use those reserved option labels. The runtime does not enforce 2–5 choices, so the Playbook request validator owns that limit.

Inspect the answer before resuming: `details.timedOut` reports timeout auto-selection and `details.chatRedirect` reports a request to discuss instead. Cancellation throws; none of these is developer acceptance. When `ask` is unavailable, retain the rendered request verbatim and wait for an explicit reply. Reviews return questions to their caller; the top-level caller owns any developer escalation. Without the extension tool, pass JSON on stdin to `python3 <playbook-checkout>/scripts/request-developer.py --stdin`; `--request '<JSON>'` remains a CLI fallback. Valid Markdown is on stdout, invalid requests return precise stderr errors and a nonzero status, with no files or network touched. Shell-capable callers own this fallback; it does not require widening a task agent's tool list.

Runtime evidence: OMP's local `docs/tools/ask.md`, sections `Inputs`, `Flow`, and `Limits & Caps`, documents the UI guard, schema, fallback behavior, timeout result, and reserved controls. `docs/tools/task.md`, `Flow` step 12, documents headless child sessions with no UI to confirm prompts; combined with `ask`'s `session.hasUI` registration guard, this excludes task-subagent use. Verified against `omp --help` on OMP v18.4.4; the policy and machine-readable observer contract target OMP.

## Templates

OMP discovers `agents/` and `skills/` as capability directories; the extension factory registers the tools, hooks, and developer command. Templates are plain files you copy by hand: to start a project's roadmap, copy `templates/roadmap.md` from this checkout to `docs/roadmap.md` in the project.

## Model roles

Agents pin concrete models. To route them through roles instead, replace an agent's `model:` value with a `@role` alias and map it under `modelRoles:` in the same configuration file. Changing the mapping then repoints the agent without editing the agent file.

## Update

Change the pinned version and reinstall, as [upgrade](../../../README.md#upgrade) in the repository README describes. With a local checkout, pull it instead.

Agents are rediscovered on the next dispatch, but an active session's skill registry can retain the old names. After adding or renaming a skill, run `/reload-plugins` or start a fresh OMP session before dispatching its agent; otherwise the new agent can be found while its `skill://` URI is still unknown. Restart after changing the `extensions:` entry itself.

Restart OMP after changing `omp-extension.ts`, including after pulling an extension-load fix. Sessions that failed to load the extension do not acquire its tools automatically; `/reload-plugins` does not reload extension factories.

## Project-specific facts stay in the project

The playbook carries shared guidance only. Keep each repository's own commands, architecture, and exceptions in that repository, and point its `AGENTS.md` or README at the local document that holds them.

Apply the exception requirements owned by the [product documentation process](../guides/product-documentation-process.md): identify the affected shared rule, its scope, the reason, and the replacement rather than silently overriding it.

## Without OMP

The skill sources under `skill-sources/` remain authoritative and readable, and you can copy one and paste it yourself. Nothing outside this repository compiles a skill source into a runnable artifact, so that path is no longer the intended use. A generated skill embeds its task and the guidance applied on every run, and carries the rest as reference files.
