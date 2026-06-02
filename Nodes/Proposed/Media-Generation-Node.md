---
title: Media Generation Node
type: proposed / cross-cutting Hapa node
status: proposed or partially represented
---

# Media Generation Node

## Purpose

Image/audio/video/3D generation services, including avatar, video, game, trellis, and luminastem outputs.

## Feature Demo

<video controls preload="metadata" src="../../Assets/Videos/Node Demos/media-generation-node-demo.mp4"></video>

Short capture of the current Hapa-dev-proto Local Vision route (`/local-vision`) showing the media-generation control surface available so far.

## Existing Evidence / Related Repositories

- [[Nodes/Existing/gemy-hapa-project-dragon|gemy-hapa-project-dragon]]
- [[Nodes/Existing/hapa-ltx-node|hapa-ltx-node]]
- [[Nodes/Existing/hapa-avatar-node|hapa-avatar-node]]
- [[Nodes/Existing/hapa-agent-registry-node|hapa-agent-registry-node]]
- [[Nodes/Existing/hapa-media-snapshot-12-25-2025|hapa-media-snapshot-12-25-2025]]
- [[Nodes/Existing/notebook-llm-hapa-mod|notebook-llm-hapa-mod]]
- [[Nodes/Existing/Project-Cymatica-Vision|Project Cymatica_Vision]]
- [[Nodes/Existing/hapa-telemetry-node|hapa-telemetry-node]]
- [[Nodes/Existing/hapa-spec-scaffold|hapa-spec-scaffold]]
- [[Nodes/Existing/hapa-luminastem-station|hapa-luminastem-station]]
- [[Nodes/Existing/hapa-lore-node|hapa-lore-node]]
- [[Nodes/Existing/hapa-janus-world-node|hapa-janus-world-node]]
- [[Nodes/Existing/pulse-node-proto-dev|pulse-node-proto-dev]]
- [[Nodes/Existing/hapa-llada-node|hapa-llada-node]]
- [[Nodes/Existing/hapa-proto-dev-alpha-oh-hi-m|hapa-proto-dev-alpha-oh-hi-m]]
- [[Nodes/Existing/hapa-crypto-node|hapa-crypto-node]]
- [[Nodes/Existing/hapa-spaceship-desktop-hijack|hapa-spaceship-desktop-hijack]]
- [[Nodes/Existing/Consul-Node-Proto|Consul Node Proto]]
- [[Nodes/Existing/hapa-og|hapa-og]]
- [[Nodes/Existing/hapa-anvil-node|hapa-anvil-node]]
- [[Nodes/Existing/Hermes|Hermes]]
- [[Nodes/Existing/Red-Seed-Consul-Nodes-Merge-SilconGameEngine-Blue-Architect-rtfd|Red-Seed-Consul-Nodes-Merge-SilconGameEngine-Blue-Architect.rtfd]]
- [[Nodes/Existing/hapa-keys-node|hapa-keys-node]]
- [[Nodes/Existing/hapa-open-tasks-node|hapa-open-tasks-node]]
- [[Nodes/Existing/hapa-dev-proto|hapa-dev-proto]]
- [[Nodes/Existing/help-fun-d-hapa-plz|help-fun-d-hapa-plz]]
- [[Nodes/Existing/Bard-node-rtfd|Bard-node.rtfd]]

## Why It Matters

This proposed node solves a recurring Hapa problem by turning a repeated workflow into a named capability surface. Naming the node makes future implementation, lore, Cards, and task routing easier.

## Open Questions

- Is this a standalone service, a module inside `hapa-dev-proto`, or a conceptual layer spanning multiple nodes?
- What are the authoritative schemas and ports?
- What Cards, Names, Phamiliars, and Tasks does it own?

## Links

- [[Nodes/Index|Nodes Index]]
- [[Systems/Taxonomy v2|Taxonomy v2]]
- [[Development/Priority Ranking 1-10|Priority Ranking 1-10]]

<!-- NODE_CONTEXT_EXPANSION_V2 -->
## Context Expansion v2

- Inferred node layer: Generation / Embodiment / World
- Primary wiki role: bridge implementation evidence, lore rationale, and app-facing retrieval into one navigable node profile.
- Card evidence hits: 563 Hapa Dev Proto cards matched by node/topic keywords.

### Why this node matters

This node should be read in three simultaneous registers:

1. Product capability: what the repository or proposed component can do for Hapa users and agents.
2. Protocol logic: what problem-solution loop it stabilizes inside the Hapa operating system.
3. Lore/canon surface: what symbolic role it plays in the worldbuilding layer, so Phamiliars and future app interfaces have a memorable reason to exist.

### App/navigation hooks

- Stable page slug: `Nodes/Proposed/Media-Generation-Node`
- Suggested node key: `media-generation-node`
- Link this node from related Cards when a card captures operating wisdom, test-run history, or retrieval instructions.

### High-signal related cards

- [[Cards/Hapa Dev Proto Cards/Cards/the-tile-bound-flow-card-1767625416140-q72vy7|The Tile-Bound Flow]] — Apple Silicon / Singularity, Sovereign Memory / Roll the Tapes, Janus / World Simulation · `card-1767625416140-q72vy7`
- [[Cards/Hapa Dev Proto Cards/Cards/the-amx-hack-card-1767625416200-g14sjd|The AMX Hack]] — Apple Silicon / Singularity, Janus / World Simulation, Sovereign Memory / Roll the Tapes · `card-1767625416200-g14sjd`
- [[Cards/Hapa Dev Proto Cards/Cards/the-manifold-falsification-matrix-card-1767625417057-l98zfk|The Manifold Falsification Matrix]] — Sovereign Memory / Roll the Tapes, Apple Silicon / Singularity, Janus / World Simulation · `card-1767625417057-l98zfk`
- [[Cards/Hapa Dev Proto Cards/Cards/the-optical-ingestion-node-card-1767625417177-rxsfjj|The Optical Ingestion Node]] — Cymatica / Media Generation, Wormhole, Apple Silicon / Singularity · `card-1767625417177-rxsfjj`
- [[Cards/Hapa Dev Proto Cards/Cards/blue-null-the-silicon-arbiter-card-1767625417295-bwy896|BLUE.NULL, THE SILICON ARBITER]] — Card System, Apple Silicon / Singularity, Agent Operations / Overwatch · `card-1767625417295-bwy896`
- [[Cards/Hapa Dev Proto Cards/Cards/card-1767625417355-zayfgn-card-1767625417355-zayfgn|card-1767625417355-zayfgn]] — Governance / Axioms, Sovereign Memory / Roll the Tapes, Apple Silicon / Singularity · `card-1767625417355-zayfgn`
- [[Cards/Hapa Dev Proto Cards/Cards/the-tidal-forge-card-1767625417417-c4hpfu|The Tidal Forge]] — Phamiliars / Companions, Cymatica / Media Generation, Wormhole · `card-1767625417417-c4hpfu`
- [[Cards/Hapa Dev Proto Cards/Cards/the-aether-card-card-1767625417479-nnrkux|The Aether Card]] — Card System, Governance / Axioms, Cymatica / Media Generation · `card-1767625417479-nnrkux`

### Useful outgoing links

- [[Cards/Hapa Dev Proto Cards/Operational Synthesis|Card-forge operational synthesis]]
- [[Development/Development Tasks Feature States and Gaps|Feature states and gaps]]
- [[Systems/Mechanics Glossary|Mechanics Glossary]]
- [[Canon/Living Canon Map|Living Canon Map]]

<!-- NODE_CAPABILITY_PROFILES -->
## Capability Profiles

- [[Capabilities/By Node/media-generation-node/media-embodiment|Media / Embodiment]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.
- [[Capabilities/By Node/media-generation-node/game-spatial-interface|Game / Spatial Interface]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.

See also: [[Capabilities/Index|Capabilities Index]].

<!-- HAPA-NODE-ICON:START -->
## Node Icon

![Media Generation Node node icon](../../Cards/Node Icon Cards/Media/media-generation-node/card.svg)

Icon card: [Media Generation Node Icon Card](../../Cards/Node Icon Cards/Cards/media-generation-node.md)

Icon slug: `media-generation-node`
<!-- HAPA-NODE-ICON:END -->
