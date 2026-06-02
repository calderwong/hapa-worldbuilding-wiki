---
title: hapa-lore-node
type: canon / memory node
status: working scaffold
source_path: "$HAPA_LORE_NODE_ROOT"
scanned_at: 2026-05-21T22:24:28Z
tags: [hapa, lore, calder, node, agent, card, thor, cymatica, telemetry, mimi, bananas, mit-license]
---

# hapa-lore-node

## Feature Demo

<video controls preload="metadata" src="../../Assets/Videos/Node Demos/hapa-lore-node-demo.mp4"></video>

## Node Classification

- Type: canon / memory node
- Status: working scaffold
- Source path: `$HAPA_LORE_NODE_ROOT`
- Markers: README.md, README.MD
- Code files counted: 10
- Markdown docs sampled: 22

## Purpose / Reasoning

Canonical lore and knowledge management system for the Hapa ecosystem, tracking agent memories, system evolution, and architectural decisions. The Lore Node provides:

This node belongs in the Hapa wiki as a distinct capability surface: it either implements a Hapa service, records design/lore for a future service, or provides supporting tooling/infrastructure for the broader local-first Hapa ecosystem.

## Capabilities Observed

- Canonical lore and knowledge management system for the Hapa ecosystem, tracking agent memories, system evolution, and architectural decisions.
- The Lore Node provides:
- - **Lore Entry Management**: Timestamped entries with attribution and tags
- - **Agent Reflections**: Capture agent insights and learnings
- - **Version Control**: Git-backed history of all lore entries
- - **Search & Discovery**: Find relevant lore by tags, date, or content
- - **Entry Types**: CANON_ENTRY, AGENT_REFLECTION, WISDOM_NUGGET, DAILY_PROGRESS
- - **Attribution System**: Track which agent/human created each entry
- - **Tag-based Organization**: Categorize and filter lore entries
- - **Markdown Format**: Human-readable lore files

## Lore / History Signals

- Canonical lore and knowledge management system for the Hapa ecosystem, tracking agent memories, system evolution, and architectural decisions.
- The Lore Node provides:
- - **Lore Entry Management**: Timestamped entries with attribution and tags
- - **Version Control**: Git-backed history of all lore entries
- - **Search & Discovery**: Find relevant lore by tags, date, or content
- - **Tag-based Organization**: Categorize and filter lore entries
- - **Markdown Format**: Human-readable lore files
- │ ├── LORE-20260104T070100Z.md # Canon entries

## Subnodes / Internal Surfaces

- [[Nodes/Existing/hapa-lore-node#data|data]] — 21 md, 0 code files
- [[Nodes/Existing/hapa-lore-node#hapa-lore-node|hapa_lore_node]] — 0 md, 9 code files
- [[Nodes/Existing/hapa-lore-node#web|web]] — 0 md, 1 code files

## Documentation Anchors

- README.md (2557 chars). Headings: Hapa Lore Node, Overview, Features, Directory Structure, Entry Format
- data/lore/daily/2025-12-25.md (888 chars). Headings: Genesis: The Silicon Nexus and Red Operator
- data/lore/daily/2025-12-29.md (745 chars). Headings: The Rise of the Media Node
- data/lore/daily/2026-01-01.md (747 chars). Headings: New Year: The Overwatch Protocol
- data/lore/daily/2026-01-02.md (784 chars). Headings: Gravity and Consolidation
- data/lore/daily/2026-01-03.md (1119 chars). Headings: Expansion and The Bardic Record
- data/lore/daily/2026-01-05.md (2153 chars). Headings: Daily Progress — Captain’s Next-Day Status Update (2026-01-05), Captain’s note (canon behavior)
- data/lore/daily/LORE-20260104T030419Z.md (937 chars). Headings: Daily Progress — Windows→Mac Card Library Sync landed
- data/lore/entries/LORE-20260104T004154Z.md (280 chars). Headings: Self-Test Lore
- data/lore/entries/LORE-20260104T004230Z.md (280 chars). Headings: Self-Test Lore
- data/lore/entries/LORE-20260104T004304Z.md (280 chars). Headings: Self-Test Lore
- data/lore/entries/LORE-20260104T025647Z.md (2020 chars). Headings: Canon — Swift Agent Expert (First-Read Charter + Profile), Canonical artifacts, Canon content (compressed), How to use this canon, Validation signal

## Wiki Links

- [[Cards/Index of Cards|Cards]]
- [[Canon/Living Canon Map|Living Canon Map]]
- [[Systems/Phamiliars Field Guide|Phamiliars Field Guide]]
- [[Development/Development Tasks Feature States and Gaps|Development Tasks]]

## Notes for Future Expansion

- Promote stable contracts, endpoints, schemas, and runtime ports into a formal node spec.
- Split mythopoetic lore from implementation facts when a page starts mixing both.
- Add relations to Cards, Phamiliars, Names, and Tasks once this node produces or consumes them.

## 2026-05-21 Documentation and License Sweep

Provenance: repository scan and edits at `$HAPA_LORE_NODE_ROOT` during Kanban task `t_fc784735`.

Verified implementation facts:

- Python FastAPI service in `hapa_lore_node/app.py`.
- Static browser UI at `web/index.html`, served from `GET /`.
- Default local endpoint `127.0.0.1:8734`, with loopback enforced unless explicitly overridden.
- Public routes: `/` and `/health`.
- Bearer-token protected routes: `/v1/capabilities`, `/v1/lore`, `/v1/lore/search`, `/v1/lore/{entry_id}`.
- Runtime data model: Markdown lore records in `data/lore/daily` and `data/lore/entries`, mirrored into SQLite at `data/lore/lore.db`.
- CLI surface: `python -m hapa_lore_node.cli health|record|query` talks to a running service.

Documentation changes recorded in the repo:

- `README.md` now separates verified facts from inferred Hapa ecosystem role, documents commands, API routes, data inputs/outputs, port/auth behavior, verification commands, and wiki links.
- `CAMPFIRE.md` was created with Bruce compression sections: Take / Reject / Add / Route / Residue.
- `LICENSE` was added as MIT under Hapa.ai / Calder Wong.
- `CONTRIBUTING.md` documents optional Bananas work-contribution tracking for attribution without adding license restrictions.
- `.gitignore` was added to keep `.node_token`, virtualenvs, caches, and generated DB files out of git.

Inferred role update:

- Hapa Lore Node remains the Bardic Record: a memory temple with a service door. Markdown is the human/agent-readable canon surface; SQLite/API is the runtime query surface.

Open risk:

- `requirements.txt` currently lists `sqlite3`, which is a Python standard-library module rather than a pip package. Install commands may need to skip or remove that line in a future code/dependency cleanup.

## 2026-05-25 Captain's Briefing — Node Space Armada

Wiki briefing: [[Lore/Media Accounts/20260525T073151Z-captains-briefing-node-space-armada|Captain's Briefing — Node Space Armada]].
Lore-node mirror: `$HAPA_LORE_NODE_ROOT/data/lore/entries/LORE-20260525T073151Z.md`.

Operational update:

- `hapa-node-space` was promoted as the operator graph / desktop bridge node after `npm run check` and `npm run smoke:desktop` passed in `$HAPA_FRONT_DOOR_ROOT`.
- Node Space Desktop currently sees `8917` wiki markdown files, `1666` playable songs, `34` node-map nodes, `1` Flow Explainer sidecar, and `28` Armada ship records through the Asset Viewer handoff.
- Online during the smoke check: Hapa brochure, hapa-dev-proto Vite, and Song Registry helper.
- Offline during the smoke check: Hapa media node and Hapa LTX node.
- The lore reading is that Node Space has become a captain's console candidate: a graph that can read local state, write wiki protocols, write machine sidecars, and frame Armada ships as provisional node silhouettes.

Captain's caveat:

- The Asset Viewer handoff registry is verified, but individual ship GLBs and node-avatar assignments still need visual QA before canon promotion.
- Flow Explainers should remain paired prose + JSON sidecar records so the lore layer and machine layer do not drift.

<!-- NODE_CONTEXT_EXPANSION_V2 -->
## Context Expansion v2

- Inferred node layer: Canon / Memory / Cards
- Primary wiki role: bridge implementation evidence, lore rationale, and app-facing retrieval into one navigable node profile.
- Card evidence hits: 17 Hapa Dev Proto cards matched by node/topic keywords.

### Why this node matters

This node should be read in three simultaneous registers:

1. Product capability: what the repository or proposed component can do for Hapa users and agents.
2. Protocol logic: what problem-solution loop it stabilizes inside the Hapa operating system.
3. Lore/canon surface: what symbolic role it plays in the worldbuilding layer, so Phamiliars and future app interfaces have a memorable reason to exist.

### App/navigation hooks

- Stable page slug: `Nodes/Existing/hapa-lore-node`
- Suggested node key: `hapa-lore-node`
- Link this node from related Cards when a card captures operating wisdom, test-run history, or retrieval instructions.

### High-signal related cards

- [[Cards/Hapa Dev Proto Cards/Cards/loreforge-check-in-protocol-card-1767694767024-2guj5z|Loreforge Check-in Protocol]] — Agent Operations / Overwatch, Hapa Protocol, Interface / Spaceship · `card-1767694767024-2guj5z`
- [[Cards/Hapa Dev Proto Cards/Cards/lore-codex-integration-card-1767694768514-dq3ckx|Lore Codex Integration]] — Hapa Protocol, Interface / Spaceship, Phamiliars / Companions · `card-1767694768514-dq3ckx`
- [[Cards/Hapa Dev Proto Cards/Cards/lore-node-ingestion-cascade-card-1767694768572-spglak|Lore Node Ingestion Cascade]] — Hapa Protocol, Agent Operations / Overwatch, Interface / Spaceship · `card-1767694768572-spglak`
- [[Cards/Hapa Dev Proto Cards/Cards/bardic-lore-protocol-card-1767694772159-i0sb91|Bardic Lore Protocol]] — Agent Operations / Overwatch, Hapa Protocol, Interface / Spaceship · `card-1767694772159-i0sb91`
- [[Cards/Hapa Dev Proto Cards/Cards/lore-node-architecture-manifest-card-1767694772219-4id9nj|Lore Node Architecture Manifest]] — Hapa Protocol, Interface / Spaceship, Agent Operations / Overwatch · `card-1767694772219-4id9nj`
- [[Cards/Hapa Dev Proto Cards/Cards/hapa-lore-node-operational-genesis-card-1767694772287-0pkkr6|Hapa Lore Node Operational Genesis]] — Interface / Spaceship, Agent Operations / Overwatch, Hapa Protocol · `card-1767694772287-0pkkr6`
- [[Cards/Hapa Dev Proto Cards/Cards/lore-lifecycle-parse-error-card-1767694772412-osg036|Lore Lifecycle Parse Error]] — Hapa Protocol, Sovereign Memory / Roll the Tapes, Cymatica / Media Generation · `card-1767694772412-osg036`
- [[Cards/Hapa Dev Proto Cards/Cards/hapa-lore-node-capability-attestation-card-1767694772470-7m7cco|Hapa Lore Node Capability Attestation]] — Hapa Protocol, Agent Operations / Overwatch, Interface / Spaceship · `card-1767694772470-7m7cco`

### Useful outgoing links

- [[Cards/Hapa Dev Proto Cards/Operational Synthesis|Card-forge operational synthesis]]
- [[Development/Development Tasks Feature States and Gaps|Feature states and gaps]]
- [[Systems/Mechanics Glossary|Mechanics Glossary]]
- [[Canon/Living Canon Map|Living Canon Map]]

<!-- NODE_CAPABILITY_PROFILES -->
## Capability Profiles

- [[Capabilities/By Node/hapa-lore-node/memory-lore-provenance|Memory / Lore / Provenance]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.
- [[Capabilities/By Node/hapa-lore-node/notebook-corpus-synthesis|Notebook / Corpus Synthesis]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.
- [[Capabilities/By Node/hapa-lore-node/cards-standards-forging|Cards / Standards / Forging]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.

See also: [[Capabilities/Index|Capabilities Index]].

<!-- HAPA-NODE-ICON:START -->
## Node Icon

![hapa-lore-node node icon](../../Cards/Node Icon Cards/Media/hapa-lore-node/card.svg)

Icon card: [hapa-lore-node Icon Card](../../Cards/Node Icon Cards/Cards/hapa-lore-node.md)

Icon slug: `hapa-lore-node`
<!-- HAPA-NODE-ICON:END -->
