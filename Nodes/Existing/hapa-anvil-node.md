---
title: hapa-anvil-node
type: card quality / forging node
status: working scaffold
source_path: "$HAPA_ANVIL_NODE_ROOT"
scanned_at: 2026-05-18T19:13:42
last_docs_license_sweep: 2026-05-21T15:24:40-0700
license: MIT under Hapa.ai / Calder Wong
source_repo: "$HAPA_ANVIL_NODE_ROOT"
tags: [card, node, hapa, anvil, lore, name]
---

# hapa-anvil-node

## 2026-05-21 Docs + License Sweep

Provenance: reviewed and updated repository-local docs in `$HAPA_ANVIL_NODE_ROOT`.

Verified facts from the repo:

- Hapa Anvil Node is a Python/FastAPI local service with CLI and browser UI surfaces.
- Default service address is `http://127.0.0.1:8738`; public routes are `/` and `/health`.
- `/capabilities` and `/v1/*` routes require bearer auth. The token comes from `HAPA_ANVIL_NODE_TOKEN`, `HAPA_ANVIL_NODE_TOKEN_FILE`, or generated `.node_token`.
- The node stores Standards and cards in SQLite by default at `data/hapa_anvil_node.sqlite3` and writes forge artifacts under `artifacts/<owner>/runs/<date>/<run_id>/forge_result.json` unless env vars redirect them.
- Current cheap verification commands are `python -m compileall hapa_anvil_node tests`, `python -m pytest`, and `python -m hapa_anvil_node self-test`.
- Project-level license was documented as MIT under Hapa.ai / Calder Wong, with optional Bananas work-contribution tracking for attribution.

Inferred Hapa role: this node is the card-quality forge between raw card libraries, canon/lore refinement, and playable card/system outputs. It should be invoked for explicit Standards, gap reports, dry-run previews, and deterministic remediation — not overclaimed as a model-backed creative generator.

Repository docs touched in this sweep: `README.md`, `CAMPFIRE.md`, `LICENSE`.

Related wiki/capability links: [[Capabilities/By Node/hapa-anvil-node/cards-standards-forging|Cards / Standards / Forging]], [[Capabilities/By Node/hapa-anvil-node/governance-consul|Governance / Consul]], [[Cards/Index of Cards|Cards]].

## Feature Demo

<video controls preload="metadata" src="../../Assets/Videos/Node Demos/hapa-anvil-node-demo.mp4"></video>

## Node Classification

- Type: card quality / forging node
- Status: working scaffold
- Source path: `$HAPA_ANVIL_NODE_ROOT`
- Markers: README.md, README.MD
- Code files counted: 12
- Markdown docs sampled: 5

## Purpose / Reasoning

Local, loopback-by-default service for bringing cards **up to standard**. - Define a **Standard** (a template + requirements for a card type)

This node belongs in the Hapa wiki as a distinct capability surface: it either implements a Hapa service, records design/lore for a future service, or provides supporting tooling/infrastructure for the broader local-first Hapa ecosystem.

## Capabilities Observed

- - **Evaluate** gaps (lore, media, relationships, mechanics, etc.)
- - Token: persisted to `.node_token` at repo root (auto-generated if missing)
- - some have strong lore, some have none
- - **Selection**: evaluate + forge over an explicit list of card IDs.
- - `kind`: `lore | media | relationships | mechanics | meta`
- - `remediation`: optional action hint (e.g. `generate_lore`, `stub_mechanics`)

## Lore / History Signals

- - **Evaluate** gaps (lore, media, relationships, mechanics, etc.)
- - some have strong lore, some have none
- - **Standard definition**: represent a Standard as structured JSON stored by the node.
- - `kind`: `lore | media | relationships | mechanics | meta`
- - `remediation`: optional action hint (e.g. `generate_lore`, `stub_mechanics`)
- # Hapa Anvil Node — Self-Test Protocol

## Subnodes / Internal Surfaces

- [[Nodes/Existing/hapa-anvil-node#hapa-anvil-node|hapa_anvil_node]] — 0 md, 10 code files
- [[Nodes/Existing/hapa-anvil-node#tests|tests]] — 0 md, 1 code files
- [[Nodes/Existing/hapa-anvil-node#web|web]] — 0 md, 1 code files

## Documentation Anchors

- README.md (5383 chars). Headings: Hapa Anvil Node, Interfaces, Defaults/ports/auth, Data inputs and outputs, API contract, Quick start, CLI examples, Verification, Hapa wiki links, License and Bananas attribution
- CAMPFIRE.md (2827 chars). Headings: CAMPFIRE — Hapa Anvil Node, Flame, Verified surface, Current run commands, Inputs, Outputs, Hapa role, Safety / truth line, License / Bananas, Wiki anchor
- LICENSE (1399 chars). Project-level MIT license under Hapa.ai / Calder Wong with Bananas attribution option.
- REQUIREMENTS.md (2703 chars). Headings: Hapa Anvil Node — Requirements (Up To Standards), Problem, Goals, Non-goals (for v0.1), Standards model (v0.1)
- SELF_TEST_PROTOCOL.md (850 chars). Headings: Hapa Anvil Node — Self-Test Protocol, What self-test proves, Entry points, Output

## Wiki Links

- [[Cards/Index of Cards|Cards]]
- [[Canon/Living Canon Map|Living Canon Map]]

## Notes for Future Expansion

- Promote stable contracts, endpoints, schemas, and runtime ports into a formal node spec.
- Split mythopoetic lore from implementation facts when a page starts mixing both.
- Add relations to Cards, Phamiliars, Names, and Tasks once this node produces or consumes them.

<!-- HAPA_DEV_PROTO_CARD_VECTOR_LINKS -->
## Hapa Dev Proto card-vector links

- [[anvil-forge|Anvil / Forge Cards]] — 203 linked Hapa Dev Proto cards. Useful because these cards preserve the operational logic, lore, and retrieval handles behind this page's node/function.
- [[governance-axioms|Governance / Axioms Cards]] — 756 linked Hapa Dev Proto cards. Useful because these cards preserve the operational logic, lore, and retrieval handles behind this page's node/function.

See also: [[Index|Hapa Dev Proto Card Vector Index]] and [[Operational Synthesis|Hapa Dev Proto Cards - Operational Synthesis]].

<!-- NODE_CONTEXT_EXPANSION_V2 -->
## Context Expansion v2

- Inferred node layer: Unsorted / bridge node
- Primary wiki role: bridge implementation evidence, lore rationale, and app-facing retrieval into one navigable node profile.
- Card evidence hits: 203 Hapa Dev Proto cards matched by node/topic keywords.

### Why this node matters

This node should be read in three simultaneous registers:

1. Product capability: what the repository or proposed component can do for Hapa users and agents.
2. Protocol logic: what problem-solution loop it stabilizes inside the Hapa operating system.
3. Lore/canon surface: what symbolic role it plays in the worldbuilding layer, so Phamiliars and future app interfaces have a memorable reason to exist.

### App/navigation hooks

- Stable page slug: `Nodes/Existing/hapa-anvil-node`
- Suggested node key: `hapa-anvil-node`
- Link this node from related Cards when a card captures operating wisdom, test-run history, or retrieval instructions.

### High-signal related cards

- [[Cards/Hapa Dev Proto Cards/Cards/the-council-of-five-card-1767625416376-7skob1|The Council of Five]] — Apple Silicon / Singularity, Agent Operations / Overwatch, Sovereign Memory / Roll the Tapes · `card-1767625416376-7skob1`
- [[Cards/Hapa Dev Proto Cards/Cards/the-olympus-gauntlet-card-1767625416439-hkel2o|The Olympus Gauntlet]] — Agent Operations / Overwatch, Apple Silicon / Singularity, Phamiliars / Companions · `card-1767625416439-hkel2o`
- [[Cards/Hapa Dev Proto Cards/Cards/the-anvils-hearth-card-1767625416559-0d1dgv|The Anvil's Hearth]] — Apple Silicon / Singularity, Sovereign Memory / Roll the Tapes, Anvil / Forge · `card-1767625416559-0d1dgv`
- [[Cards/Hapa Dev Proto Cards/Cards/card-1767625416622-bnua41-card-1767625416622-bnua41|card-1767625416622-bnua41]] — Apple Silicon / Singularity, Sovereign Memory / Roll the Tapes, Anvil / Forge · `card-1767625416622-bnua41`
- [[Cards/Hapa Dev Proto Cards/Cards/the-bicameral-forge-card-1767625416880-hwwnbf|The Bicameral Forge]] — Apple Silicon / Singularity, Phamiliars / Companions, Sovereign Memory / Roll the Tapes · `card-1767625416880-hwwnbf`
- [[Cards/Hapa Dev Proto Cards/Cards/the-oathkeepers-loop-card-1767627024167-ry8tw1|The Oathkeeper's Loop]] — Phamiliars / Companions, Interface / Spaceship, Apple Silicon / Singularity · `card-1767627024167-ry8tw1`
- [[Cards/Hapa Dev Proto Cards/Cards/the-council-of-five-card-1767627025022-d5f4db|The Council of Five]] — Apple Silicon / Singularity, Agent Operations / Overwatch, Governance / Axioms · `card-1767627025022-d5f4db`
- [[Cards/Hapa Dev Proto Cards/Cards/the-anvils-hearth-glm-4-7-card-1767627025224-17mqtt|The Anvil's Hearth: GLM-4.7]] — Apple Silicon / Singularity, Sovereign Memory / Roll the Tapes, Anvil / Forge · `card-1767627025224-17mqtt`

### Useful outgoing links

- [[Cards/Hapa Dev Proto Cards/Operational Synthesis|Card-forge operational synthesis]]
- [[Development/Development Tasks Feature States and Gaps|Feature states and gaps]]
- [[Systems/Mechanics Glossary|Mechanics Glossary]]
- [[Canon/Living Canon Map|Living Canon Map]]

<!-- NODE_CAPABILITY_PROFILES -->
## Capability Profiles

- [[Capabilities/By Node/hapa-anvil-node/cards-standards-forging|Cards / Standards / Forging]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.
- [[Capabilities/By Node/hapa-anvil-node/governance-consul|Governance / Consul]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.

See also: [[Capabilities/Index|Capabilities Index]].

<!-- HAPA-NODE-ICON:START -->
## Node Icon

![hapa-anvil-node node icon](../../Cards/Node Icon Cards/Media/hapa-anvil-node/card.svg)

Icon card: [hapa-anvil-node Icon Card](../../Cards/Node Icon Cards/Cards/hapa-anvil-node.md)

Icon slug: `hapa-anvil-node`
<!-- HAPA-NODE-ICON:END -->
