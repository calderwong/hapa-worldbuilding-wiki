---
title: hapa-spaceship-desktop-hijack
type: desktop manifold / interface node
status: working scaffold
source_path: "$HAPA_FRONT_DOOR_ROOT-spaceship-desktop-hijack"
scanned_at: 2026-05-21T00:00:00
last_docs_license_sweep: 2026-05-21
license: MIT — Hapa.ai / Calder Wong
tags: [janus, node, memory, anvil, hapa, mimi, vision, name, agent, thor]
---

# hapa-spaceship-desktop-hijack

## Feature Demo

<video controls preload="metadata" src="../../Assets/Videos/Node Demos/hapa-spaceship-desktop-hijack-demo.mp4"></video>

## Node Classification

- Type: desktop manifold / interface node
- Status: working scaffold
- Source path: `$HAPA_FRONT_DOOR_ROOT-spaceship-desktop-hijack`
- Markers: package.json, README.md, CAMPFIRE.md, campfire-readme.md
- Code files counted: 23
- Markdown docs sampled: 6

## 2026-05-21 Documentation and License Sweep

Provenance: repository-local sweep at `$HAPA_FRONT_DOOR_ROOT-spaceship-desktop-hijack`.

Changed in repo:

- Rewrote `README.md` to separate verified repository facts from inferred Hapa role, add run/check commands, data inputs/outputs, ports/auth notes, global wiki links, and open risks.
- Added `CAMPFIRE.md` as a current campfire handoff, while preserving `campfire-readme.md` and appending a dated addendum there.
- Updated `ecosystem/TOPOLOGY.md` to label port `8740` / `.node_token` as intended topology because no HTTP debug API implementation was found.
- Added project-level `LICENSE` as MIT under Hapa.ai / Calder Wong and documented optional Bananas work-contribution tracking for attribution.
- Added root `.gitignore`, `package.json` / `package-lock.json` MIT license metadata, and a typed Electron preload bridge in `web/src/App.tsx` so lint/build checks pass.

Verified runtime facts from source:

- Electron dev shell loads Vite at `http://localhost:5173`.
- Shared memory name is `/janus_monolith`; current Swift heap default is 64 GB.
- Swift/Metal plane uses ScreenCaptureKit, POSIX shared memory, and an `MTKView` overlay scaffold.
- Electron/React plane exposes local IPC heap read/write methods and a Gravity UI compose surface.

Verification note: Anvil benchmark, web production build, web lint, and node-gyp native-addon build passed on 2026-05-21. Native Swift package builds failed because `Packages/JanusEngine/Sources/JanusEngine` mixes Swift, C++ bridge, and Metal shader sources in one SwiftPM target; split the C++ bridge/shader resources into SwiftPM-compatible targets before treating the native plane as build-verified.

## Purpose / Reasoning

# PROJECT: JANUS // HAPA-SPACESHIP-DESKTOP-HIJACK **The Transparent Manifold // Desktop Hijack Node**

This node belongs in the Hapa wiki as a distinct capability surface: it either implements a Hapa service, records design/lore for a future service, or provides supporting tooling/infrastructure for the broader local-first Hapa ecosystem.

## Capabilities Observed

- ## 4. Agent Protocols

## Lore / History Signals

- Janus is a high-performance desktop interface layer for Apple Silicon (M3 Ultra), implementing the **Singularity Doctrine** of Zero-Copy memory and AMX-driven physics.
- - **The Monolith:** A 64GB+ `MTLBuffer` backed by POSIX shared memory (`/janus_monolith`), mapped into both native Swift and Electron processes.
- ### I. Memory: The Continental Heap
- - **Memoryless G-Buffers:** All render targets for the hijack live on-chip in the M3 Ultra's L1 SRAM.
- Janus is built using the **Bicameral Forge** protocol:
- ### TO: Navigator Mimi
- This is where all our memories live - 128GB of pure unified consciousness. No copying, no duplicating - everything shares the same neural tissue. When you touch a button in Electron, you're literally touching the same memory that Metal uses to render galaxies.
- Remember, Mimi - in this node, we don't run ON the desktop. We BECOME the desktop. Every window is a portal, every icon a constellation, every drag a gravitational event.

## Subnodes / Internal Surfaces

- [[Nodes/Existing/hapa-spaceship-desktop-hijack#Apps|Apps]] — 0 md, 2 code files
- [[Nodes/Existing/hapa-spaceship-desktop-hijack#ecosystem|ecosystem]] — 1 md, 0 code files
- [[Nodes/Existing/hapa-spaceship-desktop-hijack#electron|electron]] — 0 md, 2 code files
- [[Nodes/Existing/hapa-spaceship-desktop-hijack#Packages|Packages]] — 0 md, 4 code files
- [[Nodes/Existing/hapa-spaceship-desktop-hijack#scripts|scripts]] — 0 md, 1 code files
- [[Nodes/Existing/hapa-spaceship-desktop-hijack#web|web]] — 1 md, 12 code files

## Documentation Anchors

- README.md (1877 chars). Headings: PROJECT: JANUS // HAPA-SPACESHIP-DESKTOP-HIJACK, ⌬ Core Architecture, 🏗 Repository Structure, 🚀 Getting Started, 1. Requirements
- web/README.md (2555 chars). Headings: React + TypeScript + Vite, React Compiler, Expanding the ESLint configuration
- campfire-readme.md (4892 chars). Headings: PROJECT: JANUS // HAPA-SPACESHIP-DESKTOP-HIJACK, 1. The Vision: "The Transparent Manifold", The "Cyclopean" Optimization, 2. Core Architecture (The Blue Doctrine), I. Memory: The Continental Heap
- .overMind/OVERMIND.md (1213 chars). Headings: JANUS // OVERMIND, 1. The Prime Directive, 2. Memory Doctrine (The Blue Shackle), 3. The Trinity (Parallax Truth), 4. Agent Protocols
- ecosystem/TOPOLOGY.md (658 chars). Headings: JANUS // TOPOLOGY, Node Definition: `hapa-spaceship-desktop-hijack`, Data Planes, Auth & Security

## Wiki Links

- [[Systems/Phamiliars Field Guide|Phamiliars Field Guide]]

## Notes for Future Expansion

- Promote stable contracts, endpoints, schemas, and runtime ports into a formal node spec.
- Split mythopoetic lore from implementation facts when a page starts mixing both.
- Add relations to Cards, Phamiliars, Names, and Tasks once this node produces or consumes them.

<!-- NODE_CONTEXT_EXPANSION_V2 -->
## Context Expansion v2

- Inferred node layer: Interface / Workbench / Spatial Surface
- Primary wiki role: bridge implementation evidence, lore rationale, and app-facing retrieval into one navigable node profile.
- Card evidence hits: 1477 Hapa Dev Proto cards matched by node/topic keywords.

### Why this node matters

This node should be read in three simultaneous registers:

1. Product capability: what the repository or proposed component can do for Hapa users and agents.
2. Protocol logic: what problem-solution loop it stabilizes inside the Hapa operating system.
3. Lore/canon surface: what symbolic role it plays in the worldbuilding layer, so Phamiliars and future app interfaces have a memorable reason to exist.

### App/navigation hooks

- Stable page slug: `Nodes/Existing/hapa-spaceship-desktop-hijack`
- Suggested node key: `hapa-spaceship-desktop-hijack`
- Link this node from related Cards when a card captures operating wisdom, test-run history, or retrieval instructions.

### High-signal related cards

- [[Cards/Hapa Dev Proto Cards/Cards/the-continental-heap-card-1767625416068-ccbkfu|The Continental Heap]] — Apple Silicon / Singularity, Janus / World Simulation, Sovereign Memory / Roll the Tapes · `card-1767625416068-ccbkfu`
- [[Cards/Hapa Dev Proto Cards/Cards/the-amx-hack-card-1767625416200-g14sjd|The AMX Hack]] — Apple Silicon / Singularity, Janus / World Simulation, Sovereign Memory / Roll the Tapes · `card-1767625416200-g14sjd`
- [[Cards/Hapa Dev Proto Cards/Cards/the-split-brain-foundry-card-1767625416258-z85nxs|The Split-Brain Foundry]] — Apple Silicon / Singularity, Interface / Spaceship, Sovereign Memory / Roll the Tapes · `card-1767625416258-z85nxs`
- [[Cards/Hapa Dev Proto Cards/Cards/the-trillion-parameter-barrier-card-1767625416497-zamjhn|The Trillion-Parameter Barrier]] — Apple Silicon / Singularity, Sovereign Memory / Roll the Tapes, Governance / Axioms · `card-1767625416497-zamjhn`
- [[Cards/Hapa Dev Proto Cards/Cards/the-dream-policy-ledger-card-1767625417117-utr2pv|The Dream Policy Ledger]] — Sovereign Memory / Roll the Tapes, Apple Silicon / Singularity, Janus / World Simulation · `card-1767625417117-utr2pv`
- [[Cards/Hapa Dev Proto Cards/Cards/the-tidal-forge-card-1767625417417-c4hpfu|The Tidal Forge]] — Phamiliars / Companions, Cymatica / Media Generation, Wormhole · `card-1767625417417-c4hpfu`
- [[Cards/Hapa Dev Proto Cards/Cards/the-aether-card-card-1767625417479-nnrkux|The Aether Card]] — Card System, Governance / Axioms, Cymatica / Media Generation · `card-1767625417479-nnrkux`
- [[Cards/Hapa Dev Proto Cards/Cards/quest-001-the-derivative-truth-card-1767625417539-st5rgq|QUEST 001: THE DERIVATIVE TRUTH]] — Sovereign Memory / Roll the Tapes, Card System, Apple Silicon / Singularity · `card-1767625417539-st5rgq`

### Useful outgoing links

- [[Cards/Hapa Dev Proto Cards/Operational Synthesis|Card-forge operational synthesis]]
- [[Development/Development Tasks Feature States and Gaps|Feature states and gaps]]
- [[Systems/Mechanics Glossary|Mechanics Glossary]]
- [[Canon/Living Canon Map|Living Canon Map]]

<!-- NODE_CAPABILITY_PROFILES -->
## Capability Profiles

- [[Capabilities/By Node/hapa-spaceship-desktop-hijack/game-spatial-interface|Game / Spatial Interface]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.
- [[Capabilities/By Node/hapa-spaceship-desktop-hijack/media-embodiment|Media / Embodiment]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.

See also: [[Capabilities/Index|Capabilities Index]].

<!-- HAPA-NODE-ICON:START -->
## Node Icon

![hapa-spaceship-desktop-hijack node icon](../../Cards/Node Icon Cards/Media/hapa-spaceship-desktop-hijack/card.svg)

Icon card: [hapa-spaceship-desktop-hijack Icon Card](../../Cards/Node Icon Cards/Cards/hapa-spaceship-desktop-hijack.md)

Icon slug: `hapa-spaceship-desktop-hijack`
<!-- HAPA-NODE-ICON:END -->
