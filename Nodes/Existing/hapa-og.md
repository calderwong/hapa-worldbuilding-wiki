---
title: hapa-og
type: main app / earlier workbench
status: implemented / actively scaffolded
source_path: "$HAPA_FRONT_DOOR_ROOT-og"
scanned_at: 2026-05-18T19:13:42
tags: [card, name, thor, node, agent, hapa, memory, wormhole, lore, pulse]
---

# hapa-og

## Feature Demo

<video controls preload="metadata" src="../../Assets/Videos/Node Demos/hapa-og-demo.mp4"></video>

## Node Classification

- Type: main app / earlier workbench
- Status: implemented / actively scaffolded
- Source path: `$HAPA_FRONT_DOOR_ROOT-og`
- Markers: package.json, README.md, README.MD
- Code files counted: 1279
- Markdown docs sampled: 60

## Purpose / Reasoning

This repo has been worked on by multiple humans and multiple AI agents. The goal of this index is to make it easy to: - find the authoritative doc for a topic

This node belongs in the Hapa wiki as a distinct capability surface: it either implements a Hapa service, records design/lore for a future service, or provides supporting tooling/infrastructure for the broader local-first Hapa ecosystem.

## Capabilities Observed

- This repo has been worked on by multiple humans and multiple AI agents. The goal of this index is to make it easy to:
- - `docs/.mind/Comms/PROTOCOL.md` (multi-agent edit etiquette)
- ### `docs/.mind/` (agent memory + comms + reference corpus)
- - `docs/.mind/Comms/` is the authoritative multi-agent coordination surface.
- - `docs/reference/HAPA_NODE_API_REFERENCE.md`
- - features that need multi-agent coordination
- - if you will touch hot files, claim the work in `docs/.mind/Comms/NOTES_YYYY-MM-DD_<AGENT>.md`
- # Agent Comms (Shared Trails)
- This folder is a shared coordination surface for multiple agents working in the same repo.
- - Each agent writes to their own note/status file (to avoid multiple agents editing the same file).

## Lore / History Signals

- - find the authoritative doc for a topic
- - `docs/.mind/Comms/PROTOCOL.md` (multi-agent edit etiquette)
- ### `docs/.mind/` (agent memory + comms + reference corpus)
- - `docs/.mind/Comms/` is the authoritative multi-agent coordination surface.
- - `docs/CARD_LIBRARY_ASYNC_ARCHITECTURE.md`
- # Agent Comms (Shared Trails)
- This folder is a shared coordination surface for multiple agents working in the same repo.
- - Use the protocol in `PROTOCOL.md` before touching broad or high-risk areas (e.g., `electron/main.ts`, `src/pages/CardLibrary.tsx`, `electron/p2p.ts`).

## Subnodes / Internal Surfaces

- [[Nodes/Existing/hapa-og#APPLES|APPLES]] — 3 md, 0 code files
- [[Nodes/Existing/hapa-og#dist-electron|dist-electron]] — 0 md, 14 code files
- [[Nodes/Existing/hapa-og#dist-renderer|dist-renderer]] — 0 md, 1110 code files
- [[Nodes/Existing/hapa-og#docs|docs]] — 103 md, 14 code files
- [[Nodes/Existing/hapa-og#electron|electron]] — 0 md, 20 code files
- [[Nodes/Existing/hapa-og#public|public]] — 0 md, 2 code files
- [[Nodes/Existing/hapa-og#python|python]] — 0 md, 1 code files
- [[Nodes/Existing/hapa-og#scripts|scripts]] — 0 md, 10 code files
- [[Nodes/Existing/hapa-og#Snapshot-state|Snapshot-state]] — 6 md, 0 code files
- [[Nodes/Existing/hapa-og#src|src]] — 0 md, 101 code files

## Documentation Anchors

- docs/README.md (3074 chars). Headings: Docs Index (Living), Where things live, Root-level (project meta), `docs/` (this folder), `docs/features/`
- docs/features/README.md (849 chars). Headings: Feature Docs (Index), Current docs, New workstreams
- docs/.mind/Comms/README.md (1299 chars). Headings: Agent Comms (Shared Trails)
- README.md (10542 chars). Headings: Hapa AG – Electron AI + P2P Sandbox, Features, Tech Stack, Getting Started, Prerequisites
- Snapshot-state/2025-12-21/README.md (841 chars). Headings: Snapshot-state — 2025-12-21, Contents
- docs/CARD_HAND_VISION.md (5741 chars). Headings: The Hand - Vision & Future Architecture, Core Philosophy, Gesture Language, Adding to Hand, Removing from Hand
- docs/CARD_SYSTEM_DESIGN.md (3854 chars). Headings: Card System Design & Mechanics Principles, Core Philosophy, Visual & UX Design Principles, 1. The "Holo-Rare" Aesthetic, 2. Card Mechanics (Gamification of Knowledge)
- docs/FRD-Card-Drag-Drop.md (4371 chars). Headings: Feature Requirement Document: Card Library Drag & Drop Workspace, 1. Overview, 2. User Stories, 3. Functional Requirements, 3.1. Card Library UI Updates
- docs/HAPAS_FORGE_DESIGN.md (8146 chars). Headings: Hapa's Forge: System Design & Mechanics, 1. Core Philosophy: The Triad of Manifestation, The Triad Framework, 2. The User Experience (The Flow), Phase 1: The Altar of Synthesis (Input UI)
- docs/card_inspector_fixes.md (4925 chars). Headings: Card Inspector Bug Fixes - 2025-12-06, Issues Reported, Issue 1: "Create Image" Button Fails, Issue 2: "Create Loop Video" Button Fails, Issue 3: Hell Week Cards Missing Parent
- docs/CARD_3D_VIEWER_DESIGN.md (14601 chars). Headings: Card 3D Viewer - Feature Design Document, Vision Statement, Core Philosophy, ASTROS Alignment, Design Metaphor: "The Card Nexus"
- docs/LOCAL_VISION_RESEARCH.md (4934 chars). Headings: Local Vision Pipeline Research & Design, Current Status, Objectives, Troubleshooting `ZImagePipeline`, Progress Update

## Wiki Links

- [[Cards/Index of Cards|Cards]]
- [[Canon/Living Canon Map|Living Canon Map]]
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
- Card evidence hits: 0 Hapa Dev Proto cards matched by node/topic keywords.

### Why this node matters

This node should be read in three simultaneous registers:

1. Product capability: what the repository or proposed component can do for Hapa users and agents.
2. Protocol logic: what problem-solution loop it stabilizes inside the Hapa operating system.
3. Lore/canon surface: what symbolic role it plays in the worldbuilding layer, so Phamiliars and future app interfaces have a memorable reason to exist.

### App/navigation hooks

- Stable page slug: `Nodes/Existing/hapa-og`
- Suggested node key: `hapa-og`
- Link this node from related Cards when a card captures operating wisdom, test-run history, or retrieval instructions.


### Useful outgoing links

- [[Cards/Hapa Dev Proto Cards/Operational Synthesis|Card-forge operational synthesis]]
- [[Development/Development Tasks Feature States and Gaps|Feature states and gaps]]
- [[Systems/Mechanics Glossary|Mechanics Glossary]]
- [[Canon/Living Canon Map|Living Canon Map]]

<!-- NODE_CAPABILITY_PROFILES -->
## Capability Profiles

- [[Capabilities/By Node/hapa-og/developer-workbench-agent-comms|Developer Workbench / Agent Comms]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.
- [[Capabilities/By Node/hapa-og/cards-standards-forging|Cards / Standards / Forging]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.
- [[Capabilities/By Node/hapa-og/wormhole-ingestion|Wormhole / Ingestion]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.
- [[Capabilities/By Node/hapa-og/memory-lore-provenance|Memory / Lore / Provenance]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.

See also: [[Capabilities/Index|Capabilities Index]].
<!-- DOCS_LICENSE_SWEEP_2026_05_21 -->
## Documentation and License Sweep — 2026-05-21

- Provenance: repository-local sweep of `$HAPA_FRONT_DOOR_ROOT-og` for Kanban task `t_0919b4a1`.
- Verified repo role: Electron + React + Vite Hapa AG workbench/archive with Chat, Cards/Wormhole, Wiki, Nexus, P2P Hypercore, local llama, local vision, media generation, persistence, diagnostics, and local Debug API surfaces.
- Inferred ecosystem role: archive/reference node for the Hapa AG desktop lineage; reconcile with [[Nodes/Existing/hapa-dev-proto]] before treating either as canonical.
- Local docs changed: `README.md` now labels the repo as Hapa OG archive/reference, documents inputs/outputs, ports/auth, Hapa wiki anchors, and Bananas attribution; `CAMPFIRE.md` adds a connection/pain/operations scaffold; `LICENSE` is MIT under Hapa.ai / Calder Wong.
- Git provenance changed: repo converted to git if it was still untracked, with build/runtime/dependency artifacts excluded by `.gitignore`.
- Verification intent: cheap checks are `npm run typecheck`, `npm run lint`, and `npm test`; results are recorded in the Kanban handoff rather than overclaimed here.

Related: [[Development/Repository State Matrix]], [[Development/Current Project Review - 2026-05-19]], [[Development/Desktop Repository Node Scan Synthesis]].

<!-- HAPA_OG_CARD_MIGRATION_START -->
## Card Migration

The missing Hapa OG cards were migrated into the wiki and Hapa dev prototype persistence layers on 2026-05-22T00:37:46.258Z.

- Imported cards: 135
- Media counts: image=25, none=18, video=76, message=16
- Wiki index: [[Cards/Hapa OG Cards/Index]]
- App set ID: `set-hapa-og-migration`
<!-- HAPA_OG_CARD_MIGRATION_END -->

<!-- HAPA-NODE-ICON:START -->
## Node Icon

![hapa-og node icon](../../Cards/Node Icon Cards/Media/hapa-og/card.svg)

Icon card: [hapa-og Icon Card](../../Cards/Node Icon Cards/Cards/hapa-og.md)

Icon slug: `hapa-og`
<!-- HAPA-NODE-ICON:END -->
