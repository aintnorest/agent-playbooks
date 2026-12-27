# Knowledge-base playbook notes

These are working notes, not an approved design. They cover how a `knowledge-base` playbook would work, based on the first consuming repository, `knowledge-base-intelligent-systems`. Repository facts and counts were measured read-only on 2026-10-04; the working-pattern evidence and the gaming measurements were added on 2026-10-05. **Proposal** marks a recommendation. **[INFERENCE]** marks a claim that was not directly observed.

## What the knowledge base is today

**Two-layer zettelkasten.**

- `dossiers/` holds one study note per source.
- `vault/` holds atomic, reusable ideas. Each idea page must be understandable on its own and cite dossiers as evidence.
- `archive/` holds the raw sources and never changes; `inbox/` is the drop zone.
- `index.md` is the table of contents.
- `log.md` is the authoritative source registry and append-only history.
- `archive/index.md` is the manifest of archived files.
- `TAXONOMY.md` is the controlled tag vocabulary.
- Every page carries OKF metadata.

**Scale.** 432 dossiers, 262 vault pages, 430 `**Ingest**` entries with unique source keys, 58 controlled tags, and 110 commits (2026-10-04). By 2026-10-05: 274 vault pages, 267 of which cite at least one dossier.

**Admission rule** (`README.md`, "What belongs here"). The knowledge base keeps ideas, mechanisms, tradeoffs, results, and first-hand experience. It keeps the *model* a product exposes, never its manual. The rule was added on 2026-09-28, after an audit found operational detail in 26 dossiers and vendor specifics in 13 vault pages. Every problem came from docs, blogs, or vendor posts; the papers were clean. The developer's own statement of the standard: the knowledge base holds well-researched papers and their own observations, and keeps opinions out.

**Procedure.** `INGEST.md` covers one source per run:

- source-key precedence: `doi:`/`ssrn:`, then `arxiv:`, then `url:`, then `sha256:`
- an eligibility check against `log.md`
- a ten-step procedure
- a verification checklist

**How ingest actually runs.** Most volume arrives in batches, not single ingests:

- 11 batches of 3 to 101 sources
- the batches of 99 and 101 used 13 to 14 workers each
- coordination pattern: thematic workers *propose* vault creations and updates, a coordinator merges the proposals (52 proposed creations became 20 notes), and writers own disjoint files; back-links are added centrally (`log.md:837-838`, `log.md:962`, `log.md:996`, `log.md:1024`)
- parallel branches without that pattern produced duplicate vault pages that later had to be merged (`log.md:595-597`, `log.md:695`)
- Beads records each recent batch as an epic with one child per thematic dossier group, one for vault synthesis, and one for index, registry, manifest, and verification (`kb-ml-a1g`, `kb-ml-vz7`)

## How the developer works with it

Measured from the 120 prompts typed in the repository's OMP sessions (2026-09-23 to 2026-10-05), its 28 Beads issues, and prompts in other projects that name the knowledge base.

The work is a research loop that usually starts from a question, often asked while working in another project:

1. **Coverage question.** About 13 questions of the form "does the knowledge base have much on X": prompts, prompt improvement over time, prewalk, system prompts, skills, personas, sandboxing, implementation plans, swarms, orchestrator sandboxing, testing, skill splitting, planning research. Many were asked from `project-playbook`, `development`, or `Orch` sessions.
2. **Gap fill.** "Find well-researched papers that cover the gaps." The evidence bar is stable across sessions: research papers first, recognized industry leaders second, blog posts and marketing ignored; "does it have evidence or sources or is it mostly conjecture?" Paywalled sources get an alternate-host search, then a list of URLs the developer fetches by hand.
3. **Triage.** Candidate lists come from the agent's own search, from URLs the developer pastes, and from other agents' research. The developer asks for tiers, a recommendation per source, and caps ("keep it to 10 or less"), then approves what goes into `inbox/`.
4. **Batch ingest.** "Read the docs, then ingest the inbox." Two instructions recur because nothing carries them: read all repository documentation first (nearly every ingest request), and let workers write dossiers and *suggest* vault changes while the coordinator writes the vault (stated on 2026-09-14, 2026-09-24, and 2026-09-28).
5. **Extraction check.** After the Persona Selection Model ingest (2026-09-26), the developer asked how many vault pages it touched, whether that matched the documentation, and had a scout propose more updates; they expected existing persona pages to change. Under-extraction is a recurring concern, separate from claims that overreach.
6. **Taxonomy.** The developer made every promotion call, rejected promoting tags below the threshold, and rejected tags that are not specific to the knowledge base's domain (`software-testing`, `test-oracles`) in favour of `llm-code-testing`.
7. **Application.** "Do the skills and agents follow best practices based on our research?" Asked of persona roles, `test-quality.md`, DAG implementation plans, skill splitting, and the software-factory playbook's use of planning research. The wanted answer is the current text and the recommended change, with citations.
8. **Backfill.** "Make sure anything important in your decision research is captured in the knowledge base; would it have made the same decision from the knowledge base alone; which source would have changed its mind," and "give me a list of your research evidence that wasn't in the knowledge base." Research done in other repositories becomes candidate sources.

The repository is public, and that has already caused one incident: on 2026-10-05 GitHub flagged a Google API key inside `archive/manus-context-engineering-lessons.html`, a captured web page. The archive is immutable, so a secret must be caught before a capture is archived.

## What the playbook owns and what stays in the knowledge base

The playbook holds method only. Each knowledge base keeps its own facts.

| Playbook (`playbooks/knowledge-base/`) | Consuming knowledge base |
| --- | --- |
| The two-layer model: dossier and vault roles, the vault-cites-dossier rule | Its subject scope ("intelligent systems") |
| Source-key precedence and eligibility | `TAXONOMY.md`: tags, facets, watchlist, alias map |
| The model-not-manual admission rule and the evidence bar for new sources | Departures from the playbook's conventions, each stating the rule, scope, reason, and replacement |
| Consult, scout, ingest, batch, review, audit, original-research, and taxonomy procedures | Its registry, index, manifest, and pages |
| The registry, index, and manifest *formats*, plus the checker | The OKF profile it uses, if that differs from the default |
| The read contract other playbooks follow when they consult a knowledge base | |
| Default directory layout and metadata fields | |

**Proposal.**

- **Default layout.** The default is the current layout: `inbox/`, `archive/`, `dossiers/`, `vault/`, `index.md`, `log.md`, `archive/index.md`, `TAXONOMY.md`.
- **Departures.** A knowledge base that differs states each departure in its README, following the existing "departs only by naming the rule" principle.
- **`INGEST.md` cleanup.** The method in `INGEST.md` moves into the playbook. The knowledge base keeps only its own facts and a pointer to the playbook.

## Agents and skills

All names use the `kb-` prefix, as the repository architecture requires for new playbooks. Each entry gives the job, the evidence that the job recurs, and the boundary that separates it from the other agents.

| Agent | Job | Evidence it recurs | Boundary |
| --- | --- | --- | --- |
| `kb-consult-agent` (read-only) | Answer a question from the knowledge base with citations and evidence strength, and name the gaps. Two further modes: *apply* (does project X follow the research? current text and recommended change) and *backfill* (which evidence behind decision Y is missing, and which source would change the conclusion) | About 13 coverage questions; 5 application reviews; 2 backfill requests (see "How the developer works with it") | Reads the knowledge base and the named project; edits nothing; returns gaps and backfill candidates for `kb-scout-sources-agent` |
| `kb-scout-sources-agent` (read-only) | Find and triage candidate sources: grade evidence into tiers, check source keys against `log.md`, flag operational content, find alternate hosts for paywalled sources, honour a cap | Gap fills, pasted URLs, and other agents' source lists in most sessions; Beads `kb-ml-arx`, `kb-ml-xps`, `kb-ml-0wy` | Proposes a list; the main session places approved sources in `inbox/` |
| `kb-ingest-agent` | Ingest one source as a batch worker: eligibility, archive, dossier, and *proposed* vault changes | `INGEST.md`; 110 single-ingest log sections; every batch since 2026-09-14 | Writes its dossier only; never writes vault pages inside a batch; never repairs earlier inconsistencies, it reports them |
| `kb-capture-findings-agent` | **On request only.** Turn a first-hand finding from the developer's own work into a source document in `inbox/`, ready for normal ingest. Reads OMP session transcripts, project decision records, commit history, and Beads issues; separates observations with their measurements from interpretation; redacts anything identifying a private repository (see "First-hand findings") | 7 GSL first-hand vault pages written outside the ingest path (2026-08-19 to 2026-08-23); transcript mining for friction classes (`kb-ml-u5m`, 1,036 transcripts) | Runs only when the developer asks for it; no other agent or skill dispatches or suggests it. Writes one document to `inbox/` only after the developer approves it; never writes dossiers or vault pages |
| `kb-review-dossier-agent` (read-only) | Check one dossier against its source: faithful, complete on material findings, model not manual, numbers match the source | The omitted whole-rubric-judge finding in `anthropic-multi-agent-research` (Beads `kb-ml-ccq`); operational detail in 26 dossiers (2026-09-28 audit) | Reviews one dossier; edits nothing |
| `kb-review-vault-agent` (read-only) | Check vault changes: claims no wider than their cited evidence, numbers match the dossiers, product-independent body, one idea per page, no near-duplicate, and no missed update to an existing page the new evidence bears on | A principle stated beyond its evidence (`multi-agent-orchestration`), a +18.0 vs +19.0 transcription error (`progressive-skill-disclosure`) (both `kb-ml-ccq`); vendor specifics in 13 vault bodies; the 2026-09-26 under-extraction check | Reviews; edits nothing |
| `kb-curate-taxonomy-agent` | Apply `TAXONOMY.md` governance: re-evaluate every 25–30 sources, promote watchlist tags at about 5 carriers, demote tags whose clusters never formed, retag, keep the alias map; reject tags not specific to the knowledge base's domain | 11 Taxonomy and 8 Taxonomy-gap log entries; 4 promotions; `kb-ml-99b`, `kb-ml-q6v`; the `llm-code-testing` choice | Changes tags and `TAXONOMY.md` only; promotions below the threshold and new tags go to the developer |
| `kb-audit-agent` (read-only) | Check a set of pages against one rule and return per-page JSON verdicts | The 2026-09-28 audit: 6 batches of about 43 dossiers, verdicts clean/update/delete | Finds problems; repairs are a separate step |

The main-session skill is **`kb-orchestrate-batch`**, with no agent, like the first Software Factory's `orchestrate-factory` (removed; last version at commit `dca981c`). It carries the two instructions the developer now repeats every batch: every worker loads the playbook's method and the knowledge base's own facts before writing, and only the coordinator decides vault content. It runs a batch:

1. Select the sources and get developer approval of the list. This is the single gate.
2. Dispatch thematic ingest workers that write dossiers and *propose* vault changes.
3. Merge the proposals into one vault plan. Prefer updates over creations; drop near-duplicates; look for existing pages the new evidence bears on.
4. Dispatch vault writers that own disjoint files.
5. Add back-links centrally.
6. Run the reviewers on a sample, plus on any page they flag; `kb-review-vault-agent` always checks for missed updates.
7. Run the taxonomy curator when the batch crosses the re-evaluation interval.
8. Run the checker in diff mode.
9. Write one dated log section.

This turns the coordination pattern now kept only in log prose into a procedure. It also prevents the duplicate pages that parallel branches produced.

Repairs (fixing verified errors, applying audit verdicts) need no agent of their own at first. The orchestrating session dispatches a general worker using the reviewer's findings, which is how `kb-ml-ccq` was handled.

## Deterministic checker

**Proposal.** `playbooks/knowledge-base/scripts/check-kb.py` is standard-library Python, exposed as a `check_kb` tool. Its pattern copies `check_doc_status` from the removed first Software Factory (commit `dca981c`): a domain program plus a thin tool wrapper.

It has two modes, because `INGEST.md` forbids repairing pre-existing inconsistencies during an ingest:

- **`check`** reports every violation in the repository. Use it for audits and maintenance.
- **`diff --base --head`** fails only on violations a commit range *introduces* or *touches*. It also rejects any modification or deletion under `archive/` other than appends to `archive/index.md`, and any non-append edit to `log.md`. It is the gate for ingest and batch work.

Checks, with what `check` mode would report against the knowledge base on 2026-10-04:

| Check | Today |
| --- | --- |
| Metadata block exists and parses as YAML | 1 failure: `dossiers/openai-symphony-service-specification.md` (unquoted colon in `description`) |
| Required fields by type. Dossier: `type`, `title`, `description`, `source`, `tags`, `timestamp`; `resource` when known. Vault: `type`, `title`, `description`, `tags`, `timestamp` | 3 dossiers lack `source` (2 were reclassified from vault, 1 is local research) |
| Tags exist in the taxonomy, 3–6 per page, at most one genre tag, no reserved tags | 0 unknown tags, 0 count or genre violations; `quantization` is reserved but used once |
| Every bundle-relative link resolves; no `[[wikilinks]]` | 2 broken links (both in `log.md`, after the vault-to-dossier move); 50 wikilinks in 11 vault pages |
| Every dossier and vault page appears exactly once in `index.md` | Clean |
| Every dossier has an Ingest entry or a recorded exception; every Ingest entry has a dossier or a recorded removal | 3 dossiers without entries; 1 deliberate removal (`github-copilot-review-effort-levels`) |
| Source keys in `log.md` are unique and well-formed; `url:` keys carry no tracking parameters | Clean (430 unique; 4 line formats coexist) |
| Archive files match manifest rows: every primary file has a row; a `_files` folder counts as part of its HTML capture; OS clutter such as `.DS_Store` is ignored | 6 HTML captures without rows (their 10 `_files` folders and `.DS_Store` pass under this rule) |
| Every vault page has a Sources section linking at least one dossier | 7 failures: the GSL first-hand pages (see "First-hand findings") |
| `inbox/` holds no source after a successful ingest | Clean |
| New `inbox/`, `archive/`, dossier, and vault content contains no credential patterns (API keys, tokens, private keys), no absolute home-directory paths, and no identifier from the developer's private list (see "First-hand findings") | Not measured; one known credential already archived (`manus-context-engineering-lessons.html`); the 7 GSL pages name the private `gsl` repository |

The secret check runs on `inbox/` before the ingest worker archives a capture, because the archive cannot be edited afterward; diff mode repeats it on new archive files as the backstop. A hit stops the ingest of that source and is reported to the developer.

Hooks: probably only one at first. It would block edits and deletes under `archive/` except appends to `archive/index.md`, mirroring the approval-file guard in the software playbook. As the repository architecture requires, the hook stays inactive unless the session repository carries the playbook's marker file. Everything else is enforced by the checker's diff mode, run by the ingest and batch procedures.

## Developer touchpoints

The few-gates principle carries over. Proposed gates:

- **Approval of a source list** before anything enters `inbox/` or a batch starts. This already happens; `kb-ml-o62` was a "user-approved batch".
- **Deleting a dossier or vault page.** Deletion is destructive, and the registry keeps the key anyway.
- **Taxonomy changes outside governance:** a promotion below the threshold or a new tag. Promotions and demotions that meet the thresholds in `TAXONOMY.md` need no gate; the curator records each decision with its reason, like the `llm-code-testing` memory in Beads.
- **Policy changes:** admission rules, and taxonomy facets as opposed to individual tags.
- **A secret found in a source** before archiving.
- **Each first-hand write-up** before it enters `inbox/`. Pushing to the public knowledge base is irreversible, and an archived file cannot be edited afterward.

## Relationship to other playbooks

- **Core.** Skills are authored with `draft-skill` and improved through `review-friction` and `review-skill`. The playbook calls `run_check` for verification and `request_developer` for the gates. All five belonged to the removed first Software Factory (commit `dca981c`) and would have to be brought back or replaced.
- **Software playbook.** In the removed first Software Factory (commit `dca981c`), `skill-authoring.md`, `draft-skill`, and `review-skill` each repeated how to look up knowledge-base evidence (lookup order, advisory-only use, search `index.md`/`vault/`/tags, never load the whole corpus). This playbook owns that read contract, or core does once a second consumer needs it, and software links to it. If that text is brought back, its fallback URL `https://github.com/aintnorest/knowledge-base` needs fixing: the actual remote is `aintnorest/knowledge-base-intelligent-systems`.
- **First-hand findings from your own projects.** Seven pages in this KB's `vault/` directory record what you learned building GSL (`aintnorest/gsl`, your Rust workflow engine), for example `gate-forced-parroting` and `two-layer-schema-governance`. They cite GSL decision records such as `docs/resume-prompt-decisions.md` V3b instead of dossiers, and they are absent from `log.md`. `professional-growth` is not involved: it only cites GSL as an accomplishment. Decided 2026-10-05: first-hand findings enter through `inbox/` like any source; see "First-hand findings".

## First-hand findings

**Decided 2026-10-05.** A first-hand finding becomes a source document in `inbox/` and is ingested normally: it gets an archive copy, a `sha256:` key in `log.md`, and a dossier, and vault pages cite that dossier. The vault-cites-dossier rule has no exception. The method adapts `knowledge-base-gaming/RESEARCH.md` ("research does not write directly to `dossiers/` or `vault/`") without its gaming-specific sections.

`kb-capture-findings-agent` writes the source document; `kb-ingest-agent` writes the dossier. Keeping the two separate keeps an immutable record of what was observed, and puts the finding through the same dossier and vault review as a paper.

**On request only (decided 2026-10-05).** The capture agent is not part of the normal flow. It runs only when the developer asks for it. `kb-orchestrate-batch`, `kb-consult-agent`, and the other agents never dispatch it or propose a capture; the consult agent's backfill mode looks for external sources only. Once a capture is in `inbox/`, the normal batch ingests it like any other source.

**Source document.** **Proposal**, adapted from `RESEARCH.md`'s template: `type: Research`, `researcher: self`, and sections for the question, the setup in general terms, observations with their measurements and dates, analysis (interpretive; feeds the dossier, never the vault), extraction candidates, and a verification log tying each observation to the record it was checked against. An observation without a record behind it stays marked unverified and is not extracted.

**The knowledge base is public; most source repositories are not.** Measured 2026-10-05 with `gh repo list`: of the developer's 24 repositories, 5 are public (`agent-playbooks`, both knowledge bases, `thought-partners`, `rules-lawyer`); `gsl`, `project-playbook`, `Orch`, `professional-growth`, `pkm`, and the rest are private. On 2026-09-26 the developer asked that a note written into a then-public repository reveal no file or folder locations or anything sensitive.

**Proposal.** Sensitive-information rules for the capture agent:

- Determine each source repository's visibility (for example `gh repo view --json visibility`). Unknown visibility is treated as private.
- From a private source, keep the mechanism, the setup in general terms, measurements, and dates. Drop repository and product names, file paths, file contents, code and prompt excerpts, commit hashes, internal identifiers, names of people, employers, or customers, credentials, and personal detail from transcripts.
- Provenance in the document is a generic label, such as "a private Rust workflow engine's resume-drafting pipeline, 2026-08-19". The exact record pointer goes in the agent's report to the developer, never in the document, so the developer can keep it in the private project.
- The developer approves the redacted document before it enters `inbox/`.
- The checker is the backstop. Besides credentials, it rejects absolute home-directory paths and any identifier on a developer-maintained list of private names. The list lives outside the repository, because committing it would publish the private names it protects; the checker finds it through an environment variable set in an uncommitted file such as `mise.local.toml`.

## Build order

**Decided 2026-10-05.** Write-side risk first; the consult side already works informally.

1. Checker (both modes), the archive hook, and the secret and private-identifier checks.
2. `kb-orchestrate-batch` with `kb-ingest-agent` and the two reviewers, including the missed-update check.
3. `kb-scout-sources-agent`.
4. `kb-consult-agent` and the shared read contract.
5. `kb-curate-taxonomy-agent`.
6. `kb-capture-findings-agent` (added 2026-10-05; on request only, so it comes after the normal flow). The backfill of the seven GSL pages runs through it when the developer asks.

## Decided

- **Gaming knowledge base: its content is not a design input (2026-10-05).** The playbook is designed against `knowledge-base-intelligent-systems`'s working practice; `knowledge-base-gaming`'s future is decided after the playbook exists. Measured that day: none of its 186 vault pages cites a dossier; its vault was created in "waves" from BoardGameGeek mechanism pages and agent surveys; 14 agent-written `type: Research` documents of about 130 KB each have sat in `inbox/` since July; the repository has 3 commits and no recorded OMP sessions. Its `INGEST.md` has also diverged from this KB's copy by 37 lines. Its `RESEARCH.md` is the one part worth reusing: it defines original research as a source document that goes through `inbox/` and normal ingest.
- **Its purpose is in scope (2026-10-06).** The developer's review of the vision draft: both knowledge bases serve a craft, building with AI and designing tabletop games, by holding source-backed ideas with how much evidence stands behind them, so the developer can check their own work against evidence. The method is domain-general; what counts as a primary source differs by domain (research papers for AI systems; rules documents and design literature for games), so each knowledge base names its own primary and trusted sources. The knowledge base began inside the developer's PKM and was split out because research volume would have swamped it.
- **Taxonomy gate (2026-10-05).** Changes inside the governance thresholds happen without a gate and are recorded with a reason; a promotion below the threshold or a new tag goes to the developer.
- **First-hand evidence (2026-10-05).** Option A: through `inbox/` and normal ingest, with a dedicated capture agent. Option B, vault pages with a first-hand evidence section instead of dossier sources, was rejected because the checker would need a second rule and the registry would stay incomplete. See "First-hand findings".
- **PKM (2026-10-04).** PKM gets its own playbook if built. Its layers are life facets and a journal, not source-backed synthesis. Anything both playbooks prove to need, such as inbox handling or metadata checks, moves to core.
- **Registry history (2026-10-05).** `log.md` is not normalized. It has 4 Ingest line formats and 3 date inversions; the checker accepts every historical format and enforces only the current format on new lines. The log is append-only, and rewriting it would break that promise for no reader-visible gain. Rejected: one normalization pass logged as a repair.
- **Archive manifest scope (2026-10-05).** `archive/index.md` lists every primary archived file. A `_files` asset folder is part of its HTML capture and gets no row of its own. Rejected: listing every file, which would add 10 rows for asset folders, and listing only some sources, which would leave the check inexact.

## Open decisions

None.

## Clean-up noticed in the knowledge base

These are repository facts, not playbook design. Fix them when the playbook first runs there:

- `README.md` shows the layout under a `knowledge/` root with 12 vault files. The real root is the repository, with 274 vault pages.
- 10 dossiers lack `## Vault Ideas Extracted`, and 4 vault pages have no inbound link (2026-10-04).
- `archive/manus-context-engineering-lessons.html` contains a third-party Google API key flagged by GitHub; the developer chose to leave it (2026-10-05).
- The seven GSL first-hand vault pages expose the private `gsl` repository in this public knowledge base: its name, file paths such as `parts/bundles/resume_author/prompt.md` and `workflows/resume/workflow.toml`, and commit `6733f5f` (measured 2026-10-05). The backfill through `kb-capture-findings-agent` replaces those citations; Git history keeps the old text unless the developer decides to rewrite it.
- Six archived HTML captures have no row in `archive/index.md`; add one per capture, as an appended maintenance entry.
