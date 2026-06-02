---
title: hapa-agent-registry-node
type: registry / discovery node
status: verified local service scaffold
source_path: "$HAPA_FRONT_DOOR_ROOT-agent-registry-node"
scanned_at: 2026-05-21T22:27:00Z
tags: [agent, hapa, registry, node, avatar, telemetry, calder, name]
---

# hapa-agent-registry-node

## Feature Demo

<video controls preload="metadata" src="../../Assets/Videos/Node Demos/hapa-agent-registry-node-demo.mp4"></video>

## Node Classification

- Type: registry / discovery node
- Status: working scaffold
- Source path: `$HAPA_FRONT_DOOR_ROOT-agent-registry-node`
- Markers: package.json, README.md, README.MD
- Code files counted: 13
- Markdown docs sampled: 1

## Purpose / Reasoning

# Hapa Agent Registry Node Distributed agent registration and discovery service for the Hapa ecosystem, built on Node.js with Hypercore for event sourcing and SQLite for projections.

This node belongs in the Hapa wiki as a distinct capability surface: it either implements a Hapa service, records design/lore for a future service, or provides supporting tooling/infrastructure for the broader local-first Hapa ecosystem.

## Capabilities Observed

- # Hapa Agent Registry Node
- Distributed agent registration and discovery service for the Hapa ecosystem, built on Node.js with Hypercore for event sourcing and SQLite for projections.
- The Agent Registry provides:
- - **Agent Registration**: Register and track agent capabilities
- - **Service Discovery**: Find agents by capability or type
- - **Avatar Integration**: Optional avatar generation for agents
- - **Agent Management**: Register, update, and query agents
- - **Capability Matching**: Find agents by required capabilities
- - **Avatar Pipeline**: Generate agent avatars via Avatar Node
- - **Web UI**: Visual agent browser and manager

## Lore / History Signals

- - **Capability Matching**: Find agents by required capabilities

## Subnodes / Internal Surfaces

- [[Nodes/Existing/hapa-agent-registry-node#src|src]] — 0 md, 10 code files
- [[Nodes/Existing/hapa-agent-registry-node#test|test]] — 0 md, 1 code files
- [[Nodes/Existing/hapa-agent-registry-node#web|web]] — 0 md, 1 code files

## Documentation Anchors

- README.md (3878 chars). Headings: Hapa Agent Registry Node, Overview, Features, Requirements, Installation

## Repository Documentation Sweep — 2026-05-21

Provenance: reviewed and updated `$HAPA_FRONT_DOOR_ROOT-agent-registry-node` during the Hapa documentation/licensing sweep.

Verified repository facts:

- Runtime: Node.js package with `npm start` -> `node src/server.js` and `npm test` -> `node --test`.
- Service: Fastify HTTP server, default loopback host `127.0.0.1`, default preferred port `8737`.
- Auth: bearer token required for `/v1/*`; `.node_token` is generated/reused locally when no env token is supplied.
- Storage: Hypercore append-only event log plus SQLite projection under configurable storage paths.
- API surface: health, capabilities, system state, event listing, agent list/read/create/update-by-name, avatar expand/status/preview/export.
- Local state: `storage/`, `.node_token`, runtime artifacts, and self-test artifacts are operational data, not canon/source content.
- License update: repository now declares MIT under Hapa.ai / Calder Wong and documents optional Bananas contribution-attribution tracking.

Interpretation:

This node is the operational registry for local Hapa agents and a likely future bridge between [[Systems/Phamiliars Field Guide|Phamiliars]], Names, capabilities, and Overwatch-style routing. The current code verifies local registration and avatar coordination; richer capability matching and full Phamiliar identity schemas remain future build objectives rather than implemented facts.

Changed repo docs:

- `README.md` rewritten around verified run commands, API routes, inputs/outputs, auth, storage, gaps, license, Bananas, and wiki links.
- `CAMPFIRE.md` created as a short operational handoff for future agents.
- `LICENSE` created with MIT text.
- `.gitignore` created to keep local secrets/runtime state out of source control.

## Wiki Links

- [[Systems/Phamiliars Field Guide|Phamiliars Field Guide]]
- [[Nodes/Node Capability Matrix|Node Capability Matrix]]

## Notes for Future Expansion

- Promote stable contracts, endpoints, schemas, and runtime ports into a formal node spec.
- Split mythopoetic lore from implementation facts when a page starts mixing both.
- Add relations to Cards, Phamiliars, Names, and Tasks once this node produces or consumes them.

<!-- NODE_CONTEXT_EXPANSION_V2 -->
## Context Expansion v2

- Inferred node layer: Coordination / Trust / Operations
- Primary wiki role: bridge implementation evidence, lore rationale, and app-facing retrieval into one navigable node profile.
- Card evidence hits: 913 Hapa Dev Proto cards matched by node/topic keywords.

### Why this node matters

This node should be read in three simultaneous registers:

1. Product capability: what the repository or proposed component can do for Hapa users and agents.
2. Protocol logic: what problem-solution loop it stabilizes inside the Hapa operating system.
3. Lore/canon surface: what symbolic role it plays in the worldbuilding layer, so Phamiliars and future app interfaces have a memorable reason to exist.

### App/navigation hooks

- Stable page slug: `Nodes/Existing/hapa-agent-registry-node`
- Suggested node key: `hapa-agent-registry-node`
- Link this node from related Cards when a card captures operating wisdom, test-run history, or retrieval instructions.

### High-signal related cards

- [[Cards/Hapa Dev Proto Cards/Cards/the-split-brain-foundry-card-1767625416258-z85nxs|The Split-Brain Foundry]] — Apple Silicon / Singularity, Interface / Spaceship, Sovereign Memory / Roll the Tapes · `card-1767625416258-z85nxs`
- [[Cards/Hapa Dev Proto Cards/Cards/the-singularity-doctrine-card-1767625416318-4i8kln|The Singularity Doctrine]] — Apple Silicon / Singularity, Agent Operations / Overwatch, Governance / Axioms · `card-1767625416318-4i8kln`
- [[Cards/Hapa Dev Proto Cards/Cards/the-council-of-five-card-1767625416376-7skob1|The Council of Five]] — Apple Silicon / Singularity, Agent Operations / Overwatch, Sovereign Memory / Roll the Tapes · `card-1767625416376-7skob1`
- [[Cards/Hapa Dev Proto Cards/Cards/the-olympus-gauntlet-card-1767625416439-hkel2o|The Olympus Gauntlet]] — Agent Operations / Overwatch, Apple Silicon / Singularity, Phamiliars / Companions · `card-1767625416439-hkel2o`
- [[Cards/Hapa Dev Proto Cards/Cards/the-anvils-hearth-card-1767625416559-0d1dgv|The Anvil's Hearth]] — Apple Silicon / Singularity, Sovereign Memory / Roll the Tapes, Anvil / Forge · `card-1767625416559-0d1dgv`
- [[Cards/Hapa Dev Proto Cards/Cards/the-differential-manifold-project-janus-card-1767625416683-1cpujz|The Differential Manifold (Project Janus)]] — Apple Silicon / Singularity, Janus / World Simulation, Hapa Protocol · `card-1767625416683-1cpujz`
- [[Cards/Hapa Dev Proto Cards/Cards/the-trinary-engine-card-1767625416745-xelpoc|The Trinary Engine]] — Apple Silicon / Singularity, Sovereign Memory / Roll the Tapes, Janus / World Simulation · `card-1767625416745-xelpoc`
- [[Cards/Hapa Dev Proto Cards/Cards/the-bicameral-forge-card-1767625416880-hwwnbf|The Bicameral Forge]] — Apple Silicon / Singularity, Phamiliars / Companions, Sovereign Memory / Roll the Tapes · `card-1767625416880-hwwnbf`

### Useful outgoing links

- [[Cards/Hapa Dev Proto Cards/Operational Synthesis|Card-forge operational synthesis]]
- [[Development/Development Tasks Feature States and Gaps|Feature states and gaps]]
- [[Systems/Mechanics Glossary|Mechanics Glossary]]
- [[Canon/Living Canon Map|Living Canon Map]]

<!-- NODE_CAPABILITY_PROFILES -->
## Capability Profiles

- [[Capabilities/By Node/hapa-agent-registry-node/agents-phamiliars|Agents / Phamiliars]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.
- [[Capabilities/By Node/hapa-agent-registry-node/telemetry-registry|Telemetry / Registry]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.
- [[Capabilities/By Node/hapa-agent-registry-node/name-identity|Name / Identity]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.

See also: [[Capabilities/Index|Capabilities Index]].

<!-- HAPA-NODE-ICON:START -->
## Node Icon

![hapa-agent-registry-node node icon](../../Cards/Node Icon Cards/Media/hapa-agent-registry-node/card.svg)

Icon card: [hapa-agent-registry-node Icon Card](../../Cards/Node Icon Cards/Cards/hapa-agent-registry-node.md)

Icon slug: `hapa-agent-registry-node`
<!-- HAPA-NODE-ICON:END -->
