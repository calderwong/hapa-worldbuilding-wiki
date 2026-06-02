---
title: hapa-telemetry-node
type: observability node
status: working scaffold
source_path: "$HAPA_TELEMETRY_NODE_ROOT"
scanned_at: 2026-05-21T22:24:18Z
tags: [node, telemetry, hapa, card, memory, registry, calder, overwatch, observability]
---

# hapa-telemetry-node

## Feature Demo

<video controls preload="metadata" src="../../Assets/Videos/Node Demos/hapa-telemetry-node-demo.mp4"></video>

## Node Classification

- Type: observability node
- Status: working scaffold
- Source path: `$HAPA_TELEMETRY_NODE_ROOT`
- Markers: README.md, README.MD
- Code files counted: 20
- Markdown docs sampled: 1

## Purpose / Reasoning

# Hapa Telemetry Node Central monitoring and discovery hub for the Hapa node ecosystem.

This node belongs in the Hapa wiki as a distinct capability surface: it either implements a Hapa service, records design/lore for a future service, or provides supporting tooling/infrastructure for the broader local-first Hapa ecosystem.

## Capabilities Observed

- # Hapa Telemetry Node
- Central monitoring and discovery hub for the Hapa node ecosystem.
- - **Auto-Discovery**: Multiple discovery methods (mDNS, port scanning, registry)
- - **Real-time Monitoring**: Collects telemetry from all nodes every 10 seconds
- # Start telemetry node
- The telemetry node uses bearer token authentication. On first start, a token is generated and saved to `.node_token`.
- ./hapa-telemetry start # Start service
- ./hapa-telemetry stop # Stop service
- ./hapa-telemetry status # Check status
- ./hapa-telemetry discover # Scan for nodes

## Lore / History Signals

- - `GET /v1/nodes` - List discovered nodes

## Subnodes / Internal Surfaces

- [[Nodes/Existing/hapa-telemetry-node#artifacts|artifacts]] — 0 md, 4 code files
- [[Nodes/Existing/hapa-telemetry-node#hapa-telemetry-node|hapa_telemetry_node]] — 0 md, 13 code files
- [[Nodes/Existing/hapa-telemetry-node#tests|tests]] — 0 md, 1 code files
- [[Nodes/Existing/hapa-telemetry-node#web|web]] — 0 md, 1 code files

## Documentation Anchors

- README.md (3789 chars). Headings: Hapa Telemetry Node, Features, Quick Start, Install dependencies, Start telemetry node

## Wiki Links

- [[Cards/Index of Cards|Cards]]
- [[Nodes/Node Capability Matrix|Node Capability Matrix]]

## Notes for Future Expansion

- Promote stable contracts, endpoints, schemas, and runtime ports into a formal node spec.
- Split mythopoetic lore from implementation facts when a page starts mixing both.
- Add relations to Cards, Phamiliars, Names, and Tasks once this node produces or consumes them.

## Repository Sweep Update — 2026-05-21

Provenance: documentation/licensing sweep of `$HAPA_TELEMETRY_NODE_ROOT`.

Verified repository changes:

- `README.md` now distinguishes verified code facts from inferred Hapa ecosystem role, documents run/test commands, default port/auth, API surfaces, data inputs/outputs, and wiki/Overwatch links.
- `CAMPFIRE.md` was added as the repository-local orientation ritual for future agents.
- `LICENSE` was added with project-level MIT terms under Hapa.ai / Calder Wong.
- `.gitignore` was added to keep `.venv/`, `.node_token`, `telemetry.db`, runtime artifacts, and generated test output out of source control.

Verified node facts from the sweep:

- FastAPI service and dashboard default to `http://127.0.0.1:8730`.
- `GET /` and `GET /health` are public; most `/v1/*` routes require bearer auth.
- Token source order is `HAPA_TELEMETRY_TOKEN`, `.node_token`, then generated `.node_token`.
- Runtime and test artifacts live under `artifacts/hapa-telemetry-node/`.
- The node includes Overwatch bridge APIs for reading/searching status docs and guarded write scaffolds for task inbox/check-in/artifact flows.

Bananas attribution note: contributors may opt into Bananas work-contribution tracking for attribution and provenance; this is documented as optional and separate from the MIT license grant.

Connection / Dao transition: the node converts hidden operational pain into shared Understanding by making service presence, capability claims, health state, and Overwatch context queryable from one place. That shared map supports more trustworthy coordination between humans, Hapa agents, and future Phamiliars.

Related wiki links: [[Operations/Overwatch Node Registry and Status Board]], [[Operations/Overwatch Development Protocols and Standards]], [[Capabilities/Index|Capabilities Index]], [[Systems/Taxonomy v2]].

<!-- NODE_CONTEXT_EXPANSION_V2 -->
## Context Expansion v2

- Inferred node layer: Coordination / Trust / Operations
- Primary wiki role: bridge implementation evidence, lore rationale, and app-facing retrieval into one navigable node profile.
- Card evidence hits: 20 Hapa Dev Proto cards matched by node/topic keywords.

### Why this node matters

This node should be read in three simultaneous registers:

1. Product capability: what the repository or proposed component can do for Hapa users and agents.
2. Protocol logic: what problem-solution loop it stabilizes inside the Hapa operating system.
3. Lore/canon surface: what symbolic role it plays in the worldbuilding layer, so Phamiliars and future app interfaces have a memorable reason to exist.

### App/navigation hooks

- Stable page slug: `Nodes/Existing/hapa-telemetry-node`
- Suggested node key: `hapa-telemetry-node`
- Link this node from related Cards when a card captures operating wisdom, test-run history, or retrieval instructions.

### High-signal related cards

- [[Cards/Hapa Dev Proto Cards/Cards/telemetry-profile-manifestation-card-1767694770619-aaxpfi|Telemetry Profile Manifestation]] — Agent Operations / Overwatch, Interface / Spaceship, Hapa Protocol · `card-1767694770619-aaxpfi`
- [[Cards/Hapa Dev Proto Cards/Cards/full-stack-telemetry-assembler-card-1767694790376-7jv913|Full-Stack Telemetry Assembler]] — Agent Operations / Overwatch, Hapa Protocol, Interface / Spaceship · `card-1767694790376-7jv913`
- [[Cards/Hapa Dev Proto Cards/Cards/overwatch-telemetry-hub-card-1767694790680-4016gw|Overwatch Telemetry Hub]] — Agent Operations / Overwatch, Hapa Protocol, Interface / Spaceship · `card-1767694790680-4016gw`
- [[Cards/Hapa Dev Proto Cards/Cards/hapa-telemetry-flow-affirmation-card-1767694790987-v60bmm|Hapa Telemetry Flow Affirmation]] — Agent Operations / Overwatch, Interface / Spaceship, Hapa Protocol · `card-1767694790987-v60bmm`
- [[Cards/Hapa Dev Proto Cards/Cards/telemetry-registry-gatekeeper-card-1767694791425-fy86vk|Telemetry Registry Gatekeeper]] — Hapa Protocol, Agent Operations / Overwatch, Interface / Spaceship · `card-1767694791425-fy86vk`
- [[Cards/Hapa Dev Proto Cards/Cards/telemetry-node-surveyor-card-1767694792183-t1661t|Telemetry Node Surveyor]] — Agent Operations / Overwatch, Trust / Keys / Crypto, Hapa Protocol · `card-1767694792183-t1661t`
- [[Cards/Hapa Dev Proto Cards/Cards/telemetry-node-blueprint-card-1767694792458-tci7y6|Telemetry Node Blueprint]] — Agent Operations / Overwatch, Hapa Protocol, Phamiliars / Companions · `card-1767694792458-tci7y6`
- [[Cards/Hapa Dev Proto Cards/Cards/telemetry-node-registry-alignment-card-1767694797452-0vpo7c|Telemetry Node Registry Alignment]] — Agent Operations / Overwatch, Hapa Protocol, Interface / Spaceship · `card-1767694797452-0vpo7c`

### Useful outgoing links

- [[Cards/Hapa Dev Proto Cards/Operational Synthesis|Card-forge operational synthesis]]
- [[Development/Development Tasks Feature States and Gaps|Feature states and gaps]]
- [[Systems/Mechanics Glossary|Mechanics Glossary]]
- [[Canon/Living Canon Map|Living Canon Map]]

<!-- NODE_CAPABILITY_PROFILES -->
## Capability Profiles

- [[Capabilities/By Node/hapa-telemetry-node/telemetry-registry|Telemetry / Registry]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.
- [[Capabilities/By Node/hapa-telemetry-node/tasks-coordination|Tasks / Coordination]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.

See also: [[Capabilities/Index|Capabilities Index]].

<!-- HAPA-NODE-ICON:START -->
## Node Icon

![hapa-telemetry-node node icon](../../Cards/Node Icon Cards/Media/hapa-telemetry-node/card.svg)

Icon card: [hapa-telemetry-node Icon Card](../../Cards/Node Icon Cards/Cards/hapa-telemetry-node.md)

Icon slug: `hapa-telemetry-node`
<!-- HAPA-NODE-ICON:END -->
