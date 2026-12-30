---
title: Hapa Worldbuilding Wiki Seed
type: wiki-note
status: seed
created: 2026-05-18
source: NotebookLM synthesis
---


## Current operational navigation — checked 2026-10-01

For current operational decisions, use the front-door Agent Start and the current
owning repository, then dated checks. May/June scan counts and generated node
classifications below are historical snapshots. They do not measure today's
implementation, availability, or understanding. See [the bounded grounding
ledger](docs/EMPIRICAL_GROUNDING_AUDIT_2026-10-01.md).

The inspected Second Brain checkout has a configured source remote
`https://github.com/calderwong/hapa-second-brain-node.git`; its current source/API
default is loopback port 8767. Overwind owns port 8788. These are source defaults,
not a current HTTP availability receipt. A separate repository named
`hapa-second-brain` must not be assumed identical solely from its name.

# Hapa Worldbuilding Wiki Seed

**Agent entry:** begin at `$HAPA_FRONT_DOOR_ROOT/docs/HAPA_SHARED_GROUNDING.md`,
then `docs/AGENT_START.md` from that root. Shared intentions, protocol purposes
and an invitation to contribute come before task-specific archive retrieval.
The front-door `docs/AGENT_ENTRYPOINTS.md` maps routes; Second Brain articles
`hapa-shared-grounding-v1` and `hapa-agent-start-v1` are retrieval projections.
Check revision and context exposure; a prior encounter is not current retention.

<!-- HAPA_ECOSYSTEM_CONTEXT_START -->
## Hapa ecosystem context

Unless this repository explicitly declares a narrower, evidence-backed maturity for a particular capability, treat its Hapa-facing work as **First Pass / Prototype Stage**. Interfaces and workflows may change. There is no general promise of stability, compatibility, uptime, production support, or fitness for a particular use. A label such as **Core** describes current ecosystem importance, not production readiness; a declared release, verified state, MVP, scaffold, or archive status applies only to the named surface and supporting evidence.

Use Hapa as an artist kit. Apps and nodes are work surfaces or specialized paints; Cards and Decks are reusable swatches, recipes, constraints, and remembered techniques; agents are paintbrushes that apply and combine them; Hapa protocols keep the canvas attributable, bounded, and reversible. Start from the closest existing app, Card, agent pattern, or protocol as a **jump-off point**, adapt that pre-existing wisdom to the new problem, verify the result, and preserve source ownership, custody, licenses, attribution, and lineage.

Calder welcomes **for-profit and nonprofit teams and organizations** to suggest a clearly attributed ecosystem presence, service integration, public-interest pilot, connector, Card/Deck, agent route, or future decentralized-commerce experiment. This is an open invitation to explore, not a promise of partnership, acceptance, compatibility, decentralization, funding, commerce capability, or commercial outcome. Canonical guidance: `$HAPA_FRONT_DOOR_ROOT/docs/ECOSYSTEM_STAGE_AND_PARTICIPATION.md` ([public copy](https://github.com/calderwong/hapa/blob/main/docs/ECOSYSTEM_STAGE_AND_PARTICIPATION.md)).
<!-- HAPA_ECOSYSTEM_CONTEXT_END -->

**Public ecosystem directory:** use [Hapa Awesome](https://github.com/calderwong/hapa-awesome), its [human catalog](https://github.com/calderwong/hapa-awesome/blob/main/docs/NODES.md), or its [machine-readable registry](https://github.com/calderwong/hapa-awesome/blob/main/data/nodes.json) to traverse every currently public Hapa repository. This wiki owns canon and protocol language; it is not the public app registry.

Universal Hapa Card Plane v1 is released. Canonical ownership and serving language lives in [[Operations/Universal Hapa Card Plane]], the executable route in [[Operations/Flow Explainers/Universal Hapa Card Plane Replication]], and the node record in [[Nodes/Existing/hapa-overwind-node]].

**For full ecosystem context:** This is the canon/knowledge layer. Humans and agents should also visit the **Hapa front door** for the running node map, quickstart commands, architecture overview, glossary, and operator surfaces (including the Black Horizon fleet):

- `$HAPA_DESKTOP_ROOT/hapa/README.md` (start here + NODE_MAP)
- New: `docs/NEW_AGENT_QUICKSTART.md`, `docs/ECOSYSTEM_ARCHITECTURE.md`, `docs/GLOSSARY.md`, `docs/BLACK_HORIZON_FLEET_OPERATOR_GUIDE.md`

**Public ecosystem directory:** use [Hapa Awesome](https://github.com/calderwong/hapa-awesome), its [human catalog](https://github.com/calderwong/hapa-awesome/blob/main/docs/NODES.md), or its [machine-readable registry](https://github.com/calderwong/hapa-awesome/blob/main/data/nodes.json) to traverse every currently public Hapa repository. This wiki owns canon and protocol language; it is not the complete public app registry.

This folder is a seed wiki for Hapa worldbuilding, AI/Phamiliars, identities, lore, protocol history, and future development arcs. It is also the repository-local global wiki node for the Hapa desktop ecosystem: other Hapa repos can link here for canon, node notes, source provenance, generated cards, and app-facing manifests.

Verified repository role as of 2026-06-02: Markdown/Obsidian source map plus pointer manifests for generated JSON/SQLite/media artifacts. This repository does not define a packaged app runtime of its own; the local viewer/runtime is the sibling Electron repo `$HAPA_WIKI_VIEWER_ROOT` documented in [[Development/Hapa Wiki Viewer App]] and [[Nodes/Existing/hapa-wiki-viewer]].

Publication boundary: this Git source package keeps curated Markdown, node/protocol/canon indexes, small graph/schema manifests, tiny source diagrams, helper scripts, policy docs, and pointer layers. Raw notebook exports, generated corpora, DBs, relation snapshots, thumbnails, rendered media, videos, audio, large JSON/JSONL, and asset payloads belong in `$HAPA_VAULT_ROOT/wiki/` or a Hypercore transfer batch.

See `docs/PUBLICATION_BOUNDARY.md`, `docs/PATH_TOKENS.md`, `docs/VAULT_COLLECTIONS.md`, and `manifests/wiki-vault-collections.json`.

The binary portal visual belongs in the companion vault; the source package keeps lightweight visual indexes and SVG diagrams.

![Hapa operating loop explainer](Assets/Visuals/hapa-operating-loop.svg)

Visual assets and prompt provenance live in [[Assets/Visuals/README|Hapa Visual Asset Index]].

Source notebooks ingested into this seed:

All visible NotebookLM notebooks review: 15 notebooks reviewed; raw outputs under `Raw/NotebookLM/All_Notebooks_Review/`; source-note pages under `Notebook Reviews/`.

- [[Source Notebooks|Calder Wong: Strategic Technology Leadership Profile]] — `414a5bed-178c-40b2-a020-4bdd577586ba`, previously inspected; 597 ready sources.
- [[Source Notebooks|Mimi Phan: The Complete AI and Mathematics Archive]] — `9da0ee03-a6d4-49fa-a092-c6d4ae667245`, 74 ready sources.
- [[Source Notebooks|The Hapa Protocol, AI, and The Union]] — `2628d61d-bd12-4b23-a104-2deeb878f06a`, 300 ready sources.

Start here:

- [[Protocols/Index]] — first-class protocol hub for operating methods, Protocol Cards, sequential passes, validation gates, and flow explainers.
- [Upstream Attribution and Ownership](docs/UPSTREAM_ATTRIBUTION.md) — Owned / Adapted / Integrated / Upstream vocabulary, original-repository linking rule, benchmark attribution, and the MTPLX ownership boundary.
- [[Canon/Introduction for Humans]] — Zero-knowledge onboarding guide for human operators, designers, and leaders.
- [[Canon/Introduction for AIs]] — Zero-knowledge blueprint, microservice port matrix, and schema runtime guide for AI agents.
- [[Notebook Reviews/Index]] — all visible NotebookLM notebooks reviewed into source-note pages.
- [[MassiveHistory/Index]] — 341 programmatically reviewed chunks from Desktop `massivehistory.pdf`.
- [[Canon/MassiveHistory Synthesis]] — first-pass synthesis of the massivehistory archive.
- [[Canon/Timeline From MassiveHistory]] — extracted date/HPQ timeline signals.
- [[Canon/Black Horizon Artifact World Foundation]] — Foundation Deck reference for Gardens, Node/Ship mapping, Artifact arena play, team doctrines, and Avatar Genesis loadouts.
- [[Names/MassiveHistory Names]] — identities and Name signals from massivehistory.
- [[Systems/MassiveHistory Systems and Artifacts]] — protocol/repo/artifact signals from massivehistory.
- [[Systems/massivehistory_graph_seed.json]] — machine-readable source/name/system/chunk graph from massivehistory.
- [[Cards/MassiveHistory Card Seeds]] — card-like seeds extracted from massivehistory.
- [[Canon/Living Canon Map]] — current cross-notebook canon/navigation map.
- [[Canon/Era Map]] — mythic, historical, project, current, and future eras.
- [[Systems/Phamiliars Field Guide]] — starter rules and roster for AI companions.
- [[Systems/Mechanics Glossary]] — core protocol/game/world mechanics.
- [[Systems/Hapa Neoblade Design System]] — canonical Hapa Neoblade / NeonBlade Operator design system. Legacy [[Systems/Astro & Gravity Design System]] links redirect here.


- [[Canon/World Bible]] — broad premise, cosmology, conflict, and future arcs.
- [[Canon/Timeline]] — ancient/mythic history, protocol development, present, and future.
- [[Names/Index of Names]] — humans, AIs, Phamiliars, mythic identities, projects, factions, and protocols.
- [[Cards/Index of Cards]] — NotebookLM/Hapa Cards extracted across the notebook library; 305 raw card entries deduped into 256 starter card pages.
- [[Systems/Knowledge Graph]] — wiki graph and relationship map.
- [[Systems/cards_graph_seed.json]] — machine-readable card graph seed for future wiki/app ingestion.
- [[Systems/Wiki Schema]] — recommended page types, frontmatter, and naming conventions.
- [[Development/Worldbuilding Roadmap]] — next workstreams for turning this seed into a real wiki.

Working principle:

Treat Hapa as both a real technical ecosystem and a mythopoetic development world. Pages should clearly label what is technical architecture, personal/profile context, metaphor, lore, or speculative future fiction.

## Second Pass Development Distillation

New second-pass outputs added from massivehistory chunks plus Desktop repository inventory:

- [[Development/Current Project Review - 2026-05-19]] — latest curated pass through the wiki, Desktop Hapa repo mesh, and high-signal `massivehistory_chunks`; use this as the current "where are we now?" entrypoint.
- [[Development/Second Pass Executive Distillation]]
- [[Development/Development Tasks Feature States and Gaps]]
- [[Development/Repository State Matrix]]
- [[Development/Priority Ranking 1-10]]
- [[Canon/Second Pass Connections and Taxonomy]]
- [[Systems/Taxonomy v2]]
- `Raw/massivehistory/second_pass_analysis.json`
- `Systems/second_pass_graph_seed.json`

## Desktop Repository Node Scaffolding

A Desktop-wide repository scan has been added under [[Nodes/Index|Nodes]]. It includes existing Hapa repositories, Project Cymatica Vision subnodes, proposed cross-cutting nodes, a capability matrix, and raw scan provenance in `Raw/Desktop Repository Scan/desktop_repo_scan.json`.

## Hapa Dev Proto Card Vector

The `hapa-dev-proto` Hypercore + SQLite card corpus has been added under [[Cards/Hapa Dev Proto Cards/Index|Hapa Dev Proto Card Vector Index]]. It includes 1,941 extracted Hypercore card-state pages, 4,401 SQLite projection rows, topic slices, run pages, a storage/retrieval map, and app-facing manifests under `Raw/hapa-dev-proto-card-snapshot/`.

## Hapa Dev Proto Docs and Overwatch Source Mirror

Imported on 2026-05-22: the `hapa-dev-proto` docs, `.mind`, reference folders, node-level docs, and the full `.Overwatch` source mirror are now searchable in the wiki.

- [[Development/Hapa Dev Proto Documentation Index]]
- [[Operations/Overwatch Source Mirror Index]]
- [[Systems/Hapa Documentation Connection Map]]
- [[Systems/Hapa Node Data and Decision Flow]] — global architecture/maintenance map for node data flows, decision flows, source-of-truth boundaries, and feedback loops.
- `Raw/hapa-dev-proto-docs-import-manifest.json`
## Operations / Overwatch

The `.Overwatch` workspace has been scanned into [[Operations/Index|Operations]]. Start with [[Operations/Overwatch Knowledgebase]], [[Operations/Overwatch Development Protocols and Standards]], and [[Names/The Blue Architect]].

## Local Wiki Viewer App

A local Electron viewer for this Markdown wiki has been created at `$HAPA_WIKI_VIEWER_ROOT`. See [[Development/Hapa Wiki Viewer App]] for run commands, build output, current index counts, and future app upgrade ideas.

The viewer now includes section/kind/status filters, quick browse chips, Random/Nodes/Names/Cards discovery buttons, and facet-aware search. See also [[Development/Wiki Browse and Discovery Upgrade Notes]].

## Expanded Nodes and Names

- [[Nodes/Node Graph v2]] — layer-based map of existing/proposed nodes with related card evidence and reading order.
- [[Names/Expanded Name Graph]] — expanded identity graph with aliases, evidence snippets, mention counts, and card links.

## Local setup for this source package

Open this checkout in a Markdown editor. An Obsidian-compatible vault reader
can follow the retained `[[wikilinks]]`; a plain editor can read the source.
This pointer package has no local service or application dependencies to install.
For a graphical runtime, follow the separately owned Wiki Viewer documentation.
No private vault copy or raw export is needed just to browse this source map.

The [path-token guide](docs/PATH_TOKENS.md), [publication boundary](docs/PUBLICATION_BOUNDARY.md)
and [collection manifest](manifests/wiki-vault-collections.json) explain optional
companion content. This checkout does not include the historical `Raw/` helper
and generated JSON paths named in the retained verification examples below.
Do not reconstruct or import private payloads just to run those old commands.
For this source-only checkout, Python 3 can validate the tracked manifest:

```sh
python3 -m json.tool manifests/wiki-vault-collections.json > /dev/null
git diff --check
```

This proves JSON syntax and diff hygiene, not vault availability, original
notebook counts, viewer health or canon acceptance. Dated evidence below remains
historical.

## Local Repository Operations

Verified from this repository on 2026-05-21:

- Primary content type: Markdown wiki pages with YAML frontmatter and Obsidian-style `wikilinks`.
- Main source/provenance indexes: [[Source Notebooks]], `Raw/NotebookLM/`, `Raw/Desktop Repository Scan/`, `Raw/hapa-dev-proto-card-snapshot/`, `Raw/app-index/hapa-wiki-viewer-index.json`, and generated graph seeds under `Systems/`.
- Helper script found locally: `Raw/hapa-dev-proto-card-snapshot/build_card_wiki_vector.py`, which regenerates the Hapa Dev Proto card-vector pages from a JSONL snapshot plus the live `hapa-ag` SQLite projection path hard-coded in the script.
- No `package.json`, `pyproject.toml`, `Package.swift`, or repository-local service entrypoint was found. Run/test commands therefore live in adjacent node repos, especially `$HAPA_WIKI_VIEWER_ROOT`.
- Ports/auth: none verified for this repository itself. The sibling wiki viewer is an Electron desktop app, not a repository-local HTTP service unless run through its own dev tooling.

Cheap local verification commands:

```bash
python3 -m py_compile Raw/hapa-dev-proto-card-snapshot/build_card_wiki_vector.py
python3 - <<'PY'
import json
from pathlib import Path
for name in [
    'Raw/app-index/hapa-wiki-viewer-index.json',
    'Raw/hapa-dev-proto-card-snapshot/hapa_dev_proto_card_manifest.json',
    'Systems/cards_graph_seed.json',
]:
    with Path(name).open() as f:
        json.load(f)
    print(f'ok {name}')
PY
```

## Licensing and Attribution

[CC BY-SA 4.0](LICENSE): free to use, change and sell. Name who made it with one link back, and share what you change under the same terms. What was taken from here under CC BY 4.0 before December 30, 2026 stays CC BY. What was taken from here under MIT before December 27, 2026 stays MIT. Who made it, what is in it from others and what is not given: [NOTICE.md](NOTICE.md). Why this license: [Licenses and credit](https://github.com/calderwong/hapa/blob/main/docs/LICENSING.md).

Attribution and source-notice policy: preserve third-party/source notices where present. Imported raw artifacts, NotebookLM-derived source material, copied media, model outputs, or external excerpts may carry separate provenance or usage constraints; do not erase them when editing the wiki. Forks, wrappers, and integrations must also follow [Upstream Attribution and Ownership](docs/UPSTREAM_ATTRIBUTION.md) and link the original repository before repeating upstream feature or benchmark claims.

Bananas option: contributors may opt into Bananas work-contribution tracking for attribution. Bananas is an optional Hapa contribution ledger signal for useful work and provenance; it does not replace the license. See [[NOTICE|License Notice and Bananas Attribution]].

<!-- CAPABILITIES_SECTION_LINK -->

## Capabilities

- [[Capabilities/Index|Hapa Capabilities Index]] — problem-solution navigation across node powers.
- [[Capabilities/Capability Node Matrix v1|Capability Node Matrix v1]] — compact capability/node/card-evidence matrix.


<!-- HAPA-README-QUALITY-PASS-2026-05-22 -->

## Hapa ecosystem context

<p>
  <img src="docs/assets/hapa-ecosystem-context/overview.jpg" alt="Hapa ecosystem context visual showing modular nodes, human and AI-agent interfaces, Hapa Cards, avatar-agents, Second Brain, and wiki enrichment loop" width="100%">
</p>

### Shared ecosystem pattern

Hapa is built as a constellation of modular nodes. Each node owns a focused capability, but participates in a shared protocol for provenance, handoff, cards, memory, and operations.

Every node is designed for both human operators and AI agents. The target contract is three surfaces: a UI for direct human review/control, an API for node-to-node and agent calls, and a CLI for scripted runs, audits, and handoffs. Individual repos may be at different maturity levels, but the public contract is that humans and agents can inspect, operate, and verify the node.

Hapa nodes power AI agents and avatar-agents that build new nodes and enhance existing ones. As work moves through the ecosystem, it is mined for utility, wisdom, and repeatable logic, then distilled into Hapa Cards: portable packets of skills, context, memories, and operational patterns.

Humans and AIs use Hapa Cards to discuss, ideate, prototype, and deploy increasingly complex workflows through a playable, card-collecting mechanic. Collaboration history, skills, work artifacts, and canonical decisions are stored in [hapa-second-brain](https://github.com/calderwong/hapa-second-brain), enriched into [Hapa Worldbuilding Wiki](https://github.com/calderwong/hapa-worldbuilding-wiki) entries, and converted back into cards. Avatar-agents can also be combined or specialized into purpose-built identities with their own storage, lore, canon, card decks, skills, and protocols.

### Purpose

Canonical Markdown knowledge graph for Hapa lore, nodes, names, cards, systems, raw provenance, and development synthesis.

### Current status

- Status: **active canon/wiki vault**.
- Local source root: `$HAPA_WIKI_ROOT`.
- This README is intended to be useful to both human operators and future agents: it should explain what the node is for, what it consumes, what it emits, how it connects to other Hapa nodes, and what should stay out of git.

### Inputs

- Human-authored canon, extracted cards, NotebookLM/export materials, repo audits, production notes

### Outputs

- Linked Markdown pages, graph seeds, node/name/card indexes, canon syntheses, app-retrieval identifiers

### Interfaces

- Markdown/Obsidian-style vault
- Wiki viewer input
- Raw/ and generated manifests

### Related Hapa nodes

- [hapa-dev-proto](https://github.com/calderwong/hapa-dev-proto) — Primary local-first app; many nodes feed it cards, assets, chat, debug, or projection data.
- [.Overwatch](https://github.com/calderwong/overwatch) — Operations map: inventory, source index, task inbox, protocols, and runbooks.
- [hapa-telemetry-node](https://github.com/calderwong/hapa-telemetry-node) — Discovery/monitoring hub for node health, capabilities, launchers, and relationships.
- [hapa-keys-node](https://github.com/calderwong/hapa-keys-node) — Local key vault used by authenticated nodes and tools.
- [hapa-lore-node](https://github.com/calderwong/hapa-lore-node) — Chronicle/canon service for daily progress, lore, and searchable wisdom.
- `hapa-anvil-node` — local-only Card standardization/evaluation/forge node; discover it through the local front-door Node Map.
- [hapa-janus-world-node](https://github.com/calderwong/hapa-janus-world-node) — World-state truth kernel and event tape for Janus/desktop simulation work.
- [hapa-mlx-station](https://github.com/calderwong/hapa-mlx-station) — Apple Silicon media-generation station that produces visual/audio assets for cards, wiki, and production runs.
- [hapa-lance-node](https://github.com/calderwong/hapa-lance-node) — Local indexing/projection layer for cards, wiki chunks, embeddings, and multimodal records.

### Operating contract

- Treat generated media, local databases, model weights, dependency folders, build outputs, app bundles, and secrets as runtime artifacts unless this README explicitly says otherwise.
- Prefer loopback/local operation first; expose network services only with explicit auth and operator intent.
- When this node produces artifacts for another node, record enough provenance for the receiving node or wiki page to recover the source path, command, prompt, or API request.
- Keep `README.md`, `LICENSE`, `NOTICE.md` where applicable, and repo-local screenshots current as the node evolves.

## Every-cycle delivery efficiency — 2026-11-05

Every work cycle, reassess build order against the full requested outcome,
missing behavior and actual dependencies. Change priorities when evidence warrants.
Explicitly challenge acceptance-testing perfectionism on unfinished workflows,
repeated tests of locked requirements, and telemetry/documentation detours.
Build the missing end-to-end behavior; use targeted checks while building and
broad acceptance at the completed boundary. Reuse valid evidence. Before an
expensive rerun, name the relevant change, failure, freshness requirement or
uncovered final gate that invalidated it. Unrelated edits and context changes
alone do not invalidate a passed requirement. Keep the decision brief in the
existing handoff; no new audit, tracker or mandatory report per cycle.

Canonical rule: [[Operations/Hapa Protocol Standards#Every-cycle delivery efficiency — 2026-11-05]].

## Durable task authorization — 2026-11-08

Reuse the existing authorization for the same task. When permission is
actually needed, request a durable session/project grant or narrow reusable
command prefix, bundle related access, and keep executable/helper paths stable.
Do not ask again for each poll, batch, restart or context continuation. Preserve
the grant's confirmed scope/duration and original authorization in the existing
handoff without secrets. New scope, revocation, actual expiry and mandatory
action-time controls remain distinct reasons to ask; explain the exact reason.
Do not claim persistence that the platform has not confirmed or weaken controls
to suppress prompts. See Hapa Protocol Standards, **Durable task authorization —
2026-11-08**. This adds no new approval gate or recurring audit.

<!-- HAPA_NODE_ATLAS_DEMO:START -->
## See It In Action

<a href="https://calderwong.github.io/hapa-node-atlas/">
  <img src="https://calderwong.github.io/hapa-node-atlas/assets/atalas-hero-loop-poster.jpg" alt="Hapa Node Atlas live demo" width="360">
</a>

[Open the Hapa Node Atlas demo](https://calderwong.github.io/hapa-node-atlas/)
<!-- HAPA_NODE_ATLAS_DEMO:END -->
