---
title: pulse-node-proto-dev
type: repository / proto-node
status: implemented / actively scaffolded
source_path: "$HAPA_DESKTOP_ROOT/pulse-node-proto-dev"
scanned_at: 2026-05-18T19:13:42
tags: [hapa, card, mimi, pulse, node, memory, agent, thor, calder, wormhole]
---

# pulse-node-proto-dev

## Feature Demo

<video controls preload="metadata" src="../../Assets/Videos/Node Demos/pulse-node-proto-dev-demo.mp4"></video>

## Node Classification

- Type: repository / proto-node
- Status: implemented / actively scaffolded
- Source path: `$HAPA_DESKTOP_ROOT/pulse-node-proto-dev`
- Markers: none detected
- Code files counted: 74
- Markdown docs sampled: 7

## Purpose / Reasoning

# hapa-cultivation-suite A small Node/TypeScript monorepo.

This node belongs in the Hapa wiki as a distinct capability surface: it either implements a Hapa service, records design/lore for a future service, or provides supporting tooling/infrastructure for the broader local-first Hapa ecosystem.

## Capabilities Observed

- - **workers/hapa-parity-api**
- - CLI: `hapa-parity-api` (see `workers/hapa-parity-api/src/cli.ts`).
- - `workers/hapa-parity-api/src/server.ts`
- - `workers/hapa-parity-api/test/hapaPortApi.test.js`
- - `workers/hapa-parity-api/test/spineApi.test.js`
- - `workers/hapa-parity-api/test/hapaPortCliParity.test.js`
- - `workers/hapa-parity-api/test/spineCliParity.test.js`
- - `workers/hapa-parity-api/test/apiContract.test.js`
- # @hapa/hapa-parity-api
- Minimal Node HTTP server exposing a small API surface that matches the repo’s core library/CLI behavior.

## Lore / History Signals

- - CLI: `hapa-spine` (see `packages/spine-protocol/src/cli.ts`).
- - `packages/spine-protocol/src/jsonFileSpineStore.ts` (Node-only file store)
- - `@hapa/spine-protocol` (library + `hapa-spine` CLI)
- - **HTTP endpoints (authoritative routing + error shapes)**
- - **In-memory store**: pass `storeId` (defaults to `default`)
- This worker’s `test` script builds the dependent package CLIs first (`@hapa/spine-protocol` and `@hapa/hapa-port-schema`) so CLI-vs-HTTP parity tests can execute the built `dist/cli.js` entrypoints.
- - Keep the suite runnable **fully offline** (in-memory stores + placeholder artifacts).
- - **Apps (capsules):** `mimis-garden`, `battle-mrank` (file:// compatible; hash routing; zips via `npm run build:zip`).

## Subnodes / Internal Surfaces

- [[Nodes/Existing/pulse-node-proto-dev#hapa-cultivation-suite|hapa-cultivation-suite]] — 2 md, 74 code files

## Documentation Anchors

- hapa-cultivation-suite/README.md (1700 chars). Headings: hapa-cultivation-suite, Workspaces, Trail Map (where to start reading), Running tests
- hapa-cultivation-suite/workers/hapa-parity-api/README.md (2508 chars). Headings: @hapa/hapa-parity-api, Trail Map (where to start reading), Run, API, Hapa Port
- TASKBOARD.md (4005 chars). Headings: Pulse Node Proto Dev — Taskboard (prioritized), North Star (v0.1), Current reality snapshot (what exists today), Priority ladder, P0 — Keep it green (Integrity)
- REQUIREMENTS.md (12641 chars). Headings: Pulse Node Prototype — Requirements (v0.1), 0) Purpose, 1) Operating principles / constraints, 1.1 Non-negotiables (Blue-aligned), 1.2 Drop-In discipline (“TDIL”)
- BLUE_AETHEL_REVIEW.md (2824 chars). Headings: Blue + Aethel Review (pre-implementation), 0) Inputs reviewed, 1) Blue non-negotiables → design checks, 2) Where this aligns with Silicon Nexus architecture, 3) Aethel status
- IMPLEMENTATION_PLAN.md (5998 chars). Headings: Pulse Node Prototype — Implementation Plan (v0.1), 0) Strategy, 1) Deliverables, 2) Phases, Phase 1 — Repo scaffold + build determinism
- pulse-artifact-prompt.md (120000 chars). Headings: Copy/paste reply to the researcher, What you found is the intended seam, The 3 “threads” you asked for (protocol text, pasted), 1) “Hapa Forge Studio Build” (integration protocol + commit sequencing), 2) “UI Improvement Suggestion…” (what we optimize last)

## Wiki Links

- [[Cards/Index of Cards|Cards]]
- [[Systems/Phamiliars Field Guide|Phamiliars Field Guide]]
- [[Development/Development Tasks Feature States and Gaps|Development Tasks]]

## Notes for Future Expansion

- Promote stable contracts, endpoints, schemas, and runtime ports into a formal node spec.
- Split mythopoetic lore from implementation facts when a page starts mixing both.
- Add relations to Cards, Phamiliars, Names, and Tasks once this node produces or consumes them.

<!-- NODE_CONTEXT_EXPANSION_V2 -->
## Context Expansion v2

- Inferred node layer: Unsorted / bridge node
- Primary wiki role: bridge implementation evidence, lore rationale, and app-facing retrieval into one navigable node profile.
- Card evidence hits: 1445 Hapa Dev Proto cards matched by node/topic keywords.

### Why this node matters

This node should be read in three simultaneous registers:

1. Product capability: what the repository or proposed component can do for Hapa users and agents.
2. Protocol logic: what problem-solution loop it stabilizes inside the Hapa operating system.
3. Lore/canon surface: what symbolic role it plays in the worldbuilding layer, so Phamiliars and future app interfaces have a memorable reason to exist.

### App/navigation hooks

- Stable page slug: `Nodes/Existing/pulse-node-proto-dev`
- Suggested node key: `pulse-node-proto-dev`
- Link this node from related Cards when a card captures operating wisdom, test-run history, or retrieval instructions.

### High-signal related cards

- [[Cards/Hapa Dev Proto Cards/Cards/the-differential-manifold-project-janus-card-1767625416683-1cpujz|The Differential Manifold (Project Janus)]] — Apple Silicon / Singularity, Janus / World Simulation, Hapa Protocol · `card-1767625416683-1cpujz`
- [[Cards/Hapa Dev Proto Cards/Cards/the-cyclopean-equation-card-1767625416813-5u0889|The Cyclopean Equation]] — Sovereign Memory / Roll the Tapes, Apple Silicon / Singularity, Hapa Protocol · `card-1767625416813-5u0889`
- [[Cards/Hapa Dev Proto Cards/Cards/the-parallax-predicate-card-1767625416997-czktlt|The Parallax Predicate]] — Card System, Governance / Axioms, Hapa Protocol · `card-1767625416997-czktlt`
- [[Cards/Hapa Dev Proto Cards/Cards/project-akashic-deck-card-1767625417235-rxrszz|PROJECT: AKASHIC DECK]] — Sovereign Memory / Roll the Tapes, Wormhole, Card System · `card-1767625417235-rxrszz`
- [[Cards/Hapa Dev Proto Cards/Cards/the-aether-card-card-1767625417479-nnrkux|The Aether Card]] — Card System, Governance / Axioms, Cymatica / Media Generation · `card-1767625417479-nnrkux`
- [[Cards/Hapa Dev Proto Cards/Cards/the-bro-factory-node-card-1767625417605-8j96e5|THE BRO-FACTORY NODE]] — Governance / Axioms, Card System, Hapa Protocol · `card-1767625417605-8j96e5`
- [[Cards/Hapa Dev Proto Cards/Cards/the-antidote-card-card-1767625417726-c2g6q4|The Antidote Card]] — Card System, Hapa Protocol, Apple Silicon / Singularity · `card-1767625417726-c2g6q4`
- [[Cards/Hapa Dev Proto Cards/Cards/dragon-glass-the-monolith-card-1767625417852-mhbfjv|DRAGON GLASS: THE MONOLITH]] — Interface / Spaceship, Apple Silicon / Singularity, Phamiliars / Companions · `card-1767625417852-mhbfjv`

### Useful outgoing links

- [[Cards/Hapa Dev Proto Cards/Operational Synthesis|Card-forge operational synthesis]]
- [[Development/Development Tasks Feature States and Gaps|Feature states and gaps]]
- [[Systems/Mechanics Glossary|Mechanics Glossary]]
- [[Canon/Living Canon Map|Living Canon Map]]

<!-- NODE_CAPABILITY_PROFILES -->
## Capability Profiles

- [[Capabilities/By Node/pulse-node-proto-dev/developer-workbench-agent-comms|Developer Workbench / Agent Comms]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.

See also: [[Capabilities/Index|Capabilities Index]].

<!-- HAPA-NODE-ICON:START -->
## Node Icon

![pulse-node-proto-dev node icon](../../Cards/Node Icon Cards/Media/pulse-node-proto-dev/card.svg)

Icon card: [pulse-node-proto-dev Icon Card](../../Cards/Node Icon Cards/Cards/pulse-node-proto-dev.md)

Icon slug: `pulse-node-proto-dev`
<!-- HAPA-NODE-ICON:END -->
