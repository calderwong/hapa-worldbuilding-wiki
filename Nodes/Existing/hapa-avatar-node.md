---
title: hapa-avatar-node
type: avatar / phamiliar media node
status: working scaffold
source_path: "$HAPA_FRONT_DOOR_ROOT-avatar-node"
scanned_at: 2026-05-21T22:24:42Z
tags: [avatar, card, node, hapa, name, lore, memory, pham, familiar, agent]
---

# hapa-avatar-node

## Feature Demo

<video controls preload="metadata" src="../../Assets/Videos/Node Demos/hapa-avatar-node-demo.mp4"></video>

## Node Classification

- Type: avatar / phamiliar media node
- Status: working scaffold
- Source path: `$HAPA_FRONT_DOOR_ROOT-avatar-node`
- Markers: README.md, README.MD
- Code files counted: 16
- Markdown docs sampled: 6

## Purpose / Reasoning

Avatar lineage expansion service for the Hapa ecosystem, generating multi-variant avatar collections using Z-Image diffusion models. The Avatar Node provides:

This node belongs in the Hapa wiki as a distinct capability surface: it either implements a Hapa service, records design/lore for a future service, or provides supporting tooling/infrastructure for the broader local-first Hapa ecosystem.

## Capabilities Observed

- Avatar lineage expansion service for the Hapa ecosystem, generating multi-variant avatar collections using Z-Image diffusion models.
- The Avatar Node provides:
- - **Lineage Expansion**: Generate complete avatar sets with variants and poses
- - **Index Card Generation**: YAML metadata for each avatar collection
- - **Web Preview**: Gallery interface for viewing avatar collections
- - **Avatar Generation Pipeline**: Base → Variants → Poses workflow
- - **Preview UI**: Web-based avatar gallery
- - **Export System**: Package avatars for distribution
- git clone https://github.com/calderwong/hapa-avatar-node.git
- HAPA_AVATAR_NODE_HOST=127.0.0.1 # Default loopback

## Lore / History Signals

- This document defines the **Gravity Design Protocol** for the Hapa Node workspace, built atop the Mode Gravity foundation and extended for Overwatch-level agent enforcement, UX continuity, and AI-collaborative tooling.
- | `browse` | Explore what exists | Card Library |
- | `navigate`| Explore connections & structure | 3D Nexus |
- - Card Library reduces label count in `browse`
- | compose | Assemble, Export, Declare | Explore, Orbit |
- Generate lineage trees of phamiliars (avatars) starting from a single image. Use img2img to create visual variety (style, wardrobe, mood, activity), and output fully usable card assets, lore files, and card sets. This enables ritual spawning, battle configurat
- type: media + cardgen + lore + router
- - Quote, epigraph, memory

## Subnodes / Internal Surfaces

- [[Nodes/Existing/hapa-avatar-node#artifacts|artifacts]] — 0 md, 2 code files
- [[Nodes/Existing/hapa-avatar-node#hapa-avatar-node|hapa_avatar_node]] — 0 md, 10 code files
- [[Nodes/Existing/hapa-avatar-node#media|media]] — 0 md, 2 code files

## Documentation Anchors

- README.md (3636 chars). Headings: Hapa Avatar Node, Overview, Features, Requirements, Installation
- GRAVITY_PROTOCOL_README.md (3814 chars). Headings: Gravity Design Protocol – Overwatch Folder Specification, 🎯 Purpose, 🧭 Canonical Modes, 🎚️ Gravity State Object, 🧠 Gravity Loop Subscription
- avatar_lineage_node_surface_spec.md (3375 chars). Headings: 🧩 Hapa Node Surface Spec: Avatar Lineage Generator (Z-Image Expansion), 🧠 Node Purpose, 🧱 Node ID, 🎛️ UI Surface Spec, 1. **Avatar Upload Panel**
- hapa_card_prompting_protocol.md (4303 chars). Headings: 🎴 Hapa Card Prompting Protocol, 🧠 Philosophy, 🧰 Card Prompt Structure, 📦 Prompt Templates by Card Type, 1. 🧍‍♂️ Avatar Cards
- hapa_protocol_zimage_prompts.md (3564 chars). Headings: 🌌 Hapa Protocol Z-Image Prompts, Gravity Ui Overview, Card Library Browse Mode, Nexus Navigation Mode, Forge Mode Ritual Ui
- zimage_lineage_pipeline.md (3455 chars). Headings: 🌀 Z-Image Variant Expansion Pipeline: Avatar → Phamiliar Lineage Generator, STEP 1: Avatar Profile Input, STEP 2: Generate 7 Visual Style Variants (img2img), STEP 3: Generate 9 Action Poses per Variant, STEP 4: Track Lineage and Metadata

## Wiki Links

- [[Cards/Index of Cards|Cards]]
- [[Canon/Living Canon Map|Living Canon Map]]
- [[Systems/Phamiliars Field Guide|Phamiliars Field Guide]]
- [[Nodes/Proposed/Media-Generation-Node|Media Generation Node]]
- [[Nodes/Proposed/Phamiliars-Companion-Node|Phamiliars Companion Node]]
- [[Nodes/Proposed/Name-Card-Identity-Node|Name-Card Identity Node]]

## 2026-05-21 repository docs/license sweep

Provenance: repo-local inspection of `$HAPA_FRONT_DOOR_ROOT-avatar-node` for kanban task `t_aa33f4dd`.

Verified implementation facts:

- Python/FastAPI package in `hapa_avatar_node/`; CLI entrypoint is `python -m hapa_avatar_node`.
- Code default port is `8732` on `127.0.0.1`; upstream default is `http://127.0.0.1:8726`.
- `/health` is public; `/capabilities`, expansion, status, preview, and export routes use bearer-token auth.
- Local token is generated/read through `.node_token`; runtime metadata is written under `artifacts/runtime/` when the app starts.
- Lineage output lives under `media/avatars/<avatar_name>/` with `lineage.json` and `index.card.yaml`.
- Full generation depends on a reachable upstream Hapa Media/Z-Image node plus upstream token, so runtime/generation status should not be overclaimed without a smoke test.

Repository changes made in this sweep:

- README refreshed to distinguish verified facts from inferred Hapa role, document commands, ports/auth, data inputs/outputs, and wiki links.
- `CAMPFIRE.md` added as an operator truth map and smoke-test handoff.
- MIT project license added under Hapa.ai / Calder Wong with optional Bananas attribution tracking language.
- `.gitignore` added to exclude local secrets, virtualenvs, generated runtime artifacts, and generated avatar media.

## Notes for Future Expansion

- Promote stable contracts, endpoints, schemas, and runtime ports into a formal node spec.
- Split mythopoetic lore from implementation facts when a page starts mixing both.
- Add relations to Cards, Phamiliars, Names, and Tasks once this node produces or consumes them.

## 2026-05-25 Avatar Dashboard / Desktop Avatars Intake

A new local Electron dashboard was created at `$HAPA_AVATAR_DASHBOARD_ROOT` to index and display the generated avatar material under `$HAPA_AVATAR_ASSETS_ROOT`.

Verified intake counts from the first scan:

- Avatars/folder groups: 27
- Images: 201
- Videos: 9
- Models/archives: 5
- Text dossier/lookbook documents found: 0

Wiki scaffolding written:

- [[Avatars/Index|Avatar Dashboard Index]]
- Per-avatar scaffold pages under `Avatars/<avatar-id>.md`
- Raw machine index at `Raw/Avatar Dashboard/avatar-index.json`

Dashboard commands:

```bash
cd $HAPA_AVATAR_DASHBOARD_ROOT
npm run index
npm run wiki
npm run check
npm start
```

Desktop launcher:

- `$HAPA_DESKTOP_ROOT/Launch Hapa Avatar Dashboard.command`

Caveat: because no explicit text dossiers/lookbooks were present in the scanned source root, the generated wiki pages include scaffolded dossier/lookbook sections plus verified image/video/model provenance. Character meanings and canon relationships still require curator review or added source text.

<!-- NODE_CONTEXT_EXPANSION_V2 -->
## Context Expansion v2

- Inferred node layer: Generation / Embodiment / World
- Primary wiki role: bridge implementation evidence, lore rationale, and app-facing retrieval into one navigable node profile.
- Card evidence hits: 15 Hapa Dev Proto cards matched by node/topic keywords.

### Why this node matters

This node should be read in three simultaneous registers:

1. Product capability: what the repository or proposed component can do for Hapa users and agents.
2. Protocol logic: what problem-solution loop it stabilizes inside the Hapa operating system.
3. Lore/canon surface: what symbolic role it plays in the worldbuilding layer, so Phamiliars and future app interfaces have a memorable reason to exist.

### App/navigation hooks

- Stable page slug: `Nodes/Existing/hapa-avatar-node`
- Suggested node key: `hapa-avatar-node`
- Link this node from related Cards when a card captures operating wisdom, test-run history, or retrieval instructions.

### High-signal related cards

- [[Cards/Hapa Dev Proto Cards/Cards/hapa-avatar-node-core-scaffolding-card-1767694804497-e2fyly|Hapa Avatar Node Core Scaffolding]] — Cymatica / Media Generation, Hapa Protocol, Card System · `card-1767694804497-e2fyly`
- [[Cards/Hapa Dev Proto Cards/Cards/avatar-node-operational-harness-card-1767694804623-sxvyq7|Avatar Node Operational Harness]] — Cymatica / Media Generation, Hapa Protocol, Interface / Spaceship · `card-1767694804623-sxvyq7`
- [[Cards/Hapa Dev Proto Cards/Cards/avatar-node-self-test-protocol-card-1767694804683-4pj2v3|Avatar Node Self-Test Protocol]] — Cymatica / Media Generation, Hapa Protocol, Interface / Spaceship · `card-1767694804683-4pj2v3`
- [[Cards/Hapa Dev Proto Cards/Cards/avatar-node-deployment-readiness-card-1767694804867-fysnph|Avatar Node Deployment Readiness]] — Cymatica / Media Generation, Hapa Protocol, Apple Silicon / Singularity · `card-1767694804867-fysnph`
- [[Cards/Hapa Dev Proto Cards/Cards/avatar-node-upstream-weave-card-1767694804928-h7dlke|Avatar Node Upstream Weave]] — Cymatica / Media Generation, Hapa Protocol, Interface / Spaceship · `card-1767694804928-h7dlke`
- [[Cards/Hapa Dev Proto Cards/Cards/avatar-node-endpoint-specificity-card-1767694804986-3208xz|Avatar Node Endpoint Specificity]] — Cymatica / Media Generation, Interface / Spaceship, Hapa Protocol · `card-1767694804986-3208xz`
- [[Cards/Hapa Dev Proto Cards/Cards/avatar-node-activation-protocol-card-1767694805045-15u5qw|Avatar Node Activation Protocol]] — Cymatica / Media Generation, Hapa Protocol, Apple Silicon / Singularity · `card-1767694805045-15u5qw`
- [[Cards/Hapa Dev Proto Cards/Cards/avatar-lineage-forging-card-1767694805351-j6zjpb|Avatar Lineage Forging]] — Cymatica / Media Generation, Hapa Protocol, Apple Silicon / Singularity · `card-1767694805351-j6zjpb`

### Useful outgoing links

- [[Cards/Hapa Dev Proto Cards/Operational Synthesis|Card-forge operational synthesis]]
- [[Development/Development Tasks Feature States and Gaps|Feature states and gaps]]
- [[Systems/Mechanics Glossary|Mechanics Glossary]]
- [[Canon/Living Canon Map|Living Canon Map]]

<!-- NODE_CAPABILITY_PROFILES -->
## Capability Profiles

- [[Capabilities/By Node/hapa-avatar-node/agents-phamiliars|Agents / Phamiliars]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.
- [[Capabilities/By Node/hapa-avatar-node/media-embodiment|Media / Embodiment]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.
- [[Capabilities/By Node/hapa-avatar-node/name-identity|Name / Identity]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.
- [[Capabilities/By Node/hapa-avatar-node/cards-standards-forging|Cards / Standards / Forging]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.

See also: [[Capabilities/Index|Capabilities Index]].

<!-- HAPA-NODE-ICON:START -->
## Node Icon

![hapa-avatar-node node icon](../../Cards/Node Icon Cards/Media/hapa-avatar-node/card.svg)

Icon card: [hapa-avatar-node Icon Card](../../Cards/Node Icon Cards/Cards/hapa-avatar-node.md)

Icon slug: `hapa-avatar-node`
<!-- HAPA-NODE-ICON:END -->
