---
state: draft
revision: vision-r1
---

# Product vision: Knowledge Base

## Status

Prepared for the developer's first review. Direction shared by every playbook — the target developer, the general problems, the principles, the boundaries, the general success signals, and the shared constraints — lives in the repository's product vision at `docs/product-vision.md`, and applies here without being repeated.

## Vision

The Knowledge Base playbook turns selected sources and the developer's requested first-hand findings into source-backed ideas, correlated across sources and carrying how much evidence stands behind them. Each knowledge base serves a domain of the developer's craft, so they can check their own work and questions against real evidence or trusted industry sources instead of memory or opinion. Its value is not how much it stores, but what it lets the developer understand and decide without losing the source, its limits, or the privacy of the work it came from.

## Target users and underlying problems

The playbook serves the repository vision's developer when they practice a craft, such as building intelligent systems or designing tabletop games, and want to check their own work and questions against evidence.

The underlying problems specific to this work:

- **Reading does not accumulate.** A summary per article leaves the same idea scattered and unconnected across sources. New evidence can be filed away without changing the existing ideas it bears on, leaving the developer to reconstruct the connections whenever a question arises.
- **The weight of evidence is invisible.** Knowing that a source said something does not tell the developer how much research supports the idea or how strongly it bears on their own work.
- **Opinion displaces evidence.** Interpretation, including an agent's, mixed into notes makes it hard to distinguish what sources establish from what someone thinks. The knowledge base stops being something the developer can check their work against.
- **Operational detail crowds out lasting knowledge.** Product how-to detail and vendor-specific descriptions age quickly and obscure the mechanisms, tradeoffs, limitations, and results that help the developer practice their craft.
- **Reusable findings can expose private work.** A public knowledge base can reveal sensitive project details through first-hand accounts or publish credentials embedded in an otherwise useful source. Archiving that material makes the mistake harder to reverse.

## Product principles

- **Source-backed knowledge, not opinion.** Preserve what a source establishes and the conditions under which it holds. Distinguish observations, interpretation, uncertainty, and evidence strength; opinion and unverified claims do not become reusable knowledge.
- **Understand sources before synthesizing ideas.** A study note explains one source faithfully; a reusable idea stands on its own and draws evidence from those notes. First-hand findings meet the same evidentiary standard as external research.
- **Keep the model, not the manual.** Prefer mechanisms, design choices, failure modes, results, and their limits over instructions for operating a particular product. The playbook holds the method; each knowledge base names its domain's primary and trusted sources. Research papers can be primary sources for intelligent systems, while rules documents and design literature can ground knowledge about games. Substantive accounts from trusted industry practitioners can supplement primary evidence; marketing and unsupported commentary do not substitute for it.
- **Deepen knowledge rather than inflate the collection.** Favor richer existing ideas over near-duplicates, and absorb every material finding that bears on them. Organize knowledge around the subject's meaningful distinctions rather than convenient but ill-fitting labels.
- **Consultation is a first-class use.** Make evidence useful to questions and decisions outside the knowledge base, with clear citations, limits on applicability, and explicit gaps. An application recommendation remains distinguishable from an established finding.
- **Share the finding, not private context.** Preserve the general mechanism and verified observations without exposing the private work or people behind them.

## Product-wide boundaries and non-goals

The playbook covers the research loop: understanding coverage, finding and selecting sources, turning them into study notes and reusable ideas, maintaining their quality and organization, and consulting them from other projects. Each knowledge base serves one domain of the developer's craft. Consultation includes answering with evidence, comparing the developer's current choices with applicable findings, and identifying external evidence missing from the knowledge base. The knowledge base is separate from personal knowledge management because the volume of domain research would otherwise swamp that system.

- It is not a documentation mirror, a store of unsupported advice, or a system for personal journaling and life organization.
- Consultation supplies evidence and recommendations; it does not authorize or carry out changes to the project being examined.
- First-hand capture is not background monitoring or automatic harvesting of the developer's work. It happens only when the developer asks; other knowledge-base work neither initiates nor suggests it.
- Growth is not indiscriminate collection. A source earns its place through relevant, lasting knowledge and the developer's selection, not simply because it can be fetched.

## Durable success signals

- The developer can check a question about their own work against ideas correlated across sources, with the weight of supporting evidence and specific gaps visible rather than a list of loosely related pages.
- A reader can understand a reusable idea on its own and trace it through a study note to the registered source that supports it.
- Source review finds faithful measurements and material findings, while synthesis review finds claims no broader than their evidence.
- New research enriches the existing ideas it bears on without leaving important findings unextracted or multiplying near-duplicates.
- A consultation shows which choices in the developer's work fit the domain's evidence, what change that evidence supports, and where it does not justify a conclusion; recommendations remain distinguishable from source-backed findings.
- Requested first-hand findings are reusable without revealing private context, and sensitive material is stopped before it becomes archived or public knowledge.

## Constraints every feature must preserve

- **One provenance rule, without exceptions.** Every reusable idea cites a study note of a registered source. First-hand findings become source documents through the inbox and normal ingestion; they never bypass that path to enter study notes or synthesis directly. Verified observations remain separate from interpretation, and opinions stay out of reusable knowledge.
- **The developer controls consequential knowledge changes.** Approval is required for source lists before sources enter the inbox or a batch begins, deletion of study notes or reusable ideas, taxonomy changes outside established governance thresholds, policy changes, each first-hand write-up before it enters the inbox, and the disposition of secrets found in sources. Taxonomy changes within the thresholds need no additional gate, but their reasons are recorded.
- **Private context never crosses into public knowledge.** Treat unknown source visibility as private. A first-hand account may retain generalized setup, verified measurements, and dates, but not private names, paths, excerpts, identifiers, credentials, or personal details. Exact private evidence pointers stay outside the public knowledge base so the developer can retain them privately; their absence from public prose is not permission to invent provenance.
- **Check sensitivity before preservation.** A secret found in a source stops that source's ingestion before archiving and goes to the developer. Approval of a source list or write-up does not waive the privacy boundary.
- **Preserve the evidence and its history.** Archived raw sources are immutable, and the authoritative source registry and history are append-only. Corrections to derived knowledge do not rewrite the source or erase the record of its admission. Historical inconsistencies are reported, not silently repaired during unrelated ingestion.
