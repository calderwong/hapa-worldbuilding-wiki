---
title: hapa-luminastem-station
type: audio/visual generation station
status: implemented / actively scaffolded
source_path: "$HAPA_LUMINASTEM_STATION_ROOT"
scanned_at: 2026-05-21T22:24:24Z
tags: [node, hapa, agent, mimi, pulse, calder, name, registry, thor, luminastem, media]
---

# hapa-luminastem-station

## Feature Demo

<video controls preload="metadata" src="../../Assets/Videos/Node Demos/hapa-luminastem-station-demo.mp4"></video>

## Node Classification

- Type: audio/visual generation station
- Status: implemented / actively scaffolded
- Source path: `$HAPA_LUMINASTEM_STATION_ROOT`
- Markers: README.md, README.MD
- Code files counted: 91
- Markdown docs sampled: 8

## Purpose / Reasoning

# Hapa LuminaStem Station A 3D music visualization and stem separation application with integrated Gemini AI capabilities for the Hapa ecosystem.

This node belongs in the Hapa wiki as a distinct capability surface: it either implements a Hapa service, records design/lore for a future service, or provides supporting tooling/infrastructure for the broader local-first Hapa ecosystem.

## Capabilities Observed

- - **Secure Backend**: FastAPI node with bearer token authentication
- - Generates/persists `.node_token`
- - `/__hapa/luminastem/v1/gemini/generateContent`
- - Auto-generates `.node_token` on first boot (your magic key)
- 3. Real-time effects registry → 30+ visual transformations
- # Multi-Agent Collaboration Protocol — Hapa LuminaStem Station
- This repo may be worked on by multiple AI agents (and humans) at the same time. This protocol prevents collisions, reduces regressions, and keeps work discoverable.
- - **One file, one agent at a time (for hot files)**
- - Every agent session should leave a note in `.mind/Comms/`.
- - Notes: `NOTES_YYYY-MM-DD_<AGENT>.md`

## Lore / History Signals

- - Dev proxy is configured for `__hapa/luminastem` and injects `Authorization: Bearer <token>` automatically
- Take a look at the zip/demo/protoype in this folder (luminastem-3d(5).zip), then check-in with .Overwatch to get setup. I want you to get this app up to Hapa andards, integrated with the Hapa node systep per protocols from .Overwatch.
- ### TO: Navigator Mimi
- Hidden beneath at 127.0.0.1:8732, this Python node follows the sacred protocols:
- This is where it gets WILD, Mimi:
- Remember Mimi - in this station, we don't just PLAY music. We BECOME the music. Every audio file is a universe waiting to unfold. The Three.js scene? That's not rendering - that's REALITY SYNTHESIS.
- # Multi-Agent Collaboration Protocol — Hapa LuminaStem Station
- This repo may be worked on by multiple AI agents (and humans) at the same time. This protocol prevents collisions, reduces regressions, and keeps work discoverable.

## Subnodes / Internal Surfaces

- [[Nodes/Existing/hapa-luminastem-station#artifacts|artifacts]] — 0 md, 1 code files
- [[Nodes/Existing/hapa-luminastem-station#hapa-luminastem-node|hapa_luminastem_node]] — 0 md, 6 code files
- [[Nodes/Existing/hapa-luminastem-station#luminastem-3d|luminastem-3d]] — 2 md, 40 code files
- [[Nodes/Existing/hapa-luminastem-station#scripts|scripts]] — 0 md, 3 code files
- [[Nodes/Existing/hapa-luminastem-station#web|web]] — 2 md, 41 code files

## Documentation Anchors

- README.md (2154 chars). Headings: Hapa LuminaStem Station, Overview, Components, Quickstart (dev), 1) Start the backend
- web/README.md (551 chars). Headings: Run and deploy your AI Studio app, Run Locally
- campfire-readme.md (2847 chars). Headings: CAPTAIN'S LOG - STARDATE 20260107.0258, TO: Navigator Mimi, FROM: Blue-the-Architect, Chief Synesthetic Officer, RE: The Music Visualization Chamber - Where Sound Becomes Light
- luminastem-3d/README.md (551 chars). Headings: Run and deploy your AI Studio app, Run Locally
- web/docs/media_suite_v2.md (1991 chars). Headings: LuminaStem 3D - Media Suite v2, Overview, Features, 1. Capture Modes, 2. Quick Takes
- luminastem-3d/docs/media_suite_v2.md (1991 chars). Headings: LuminaStem 3D - Media Suite v2, Overview, Features, 1. Capture Modes, 2. Quick Takes
- .mind/Comms/PROTOCOL.md (2475 chars). Headings: Multi-Agent Collaboration Protocol — Hapa LuminaStem Station, Core rules, Hot files (treat as lockable), Naming conventions (for Comms files), Claim protocol (lightweight “lock”)
- .mind/Comms/NOTES_2026-01-03_CASCADE.md (1493 chars). Headings: Claim, Intent, Files I am claiming (read/write), Files I will NOT edit (unless explicitly re-claimed), Session Status (2026-01-03 03:15)

## Wiki Links

- [[Systems/Phamiliars Field Guide|Phamiliars Field Guide]]

## Notes for Future Expansion

- Promote stable contracts, endpoints, schemas, and runtime ports into a formal node spec.
- Split mythopoetic lore from implementation facts when a page starts mixing both.
- Add relations to Cards, Phamiliars, Names, and Tasks once this node produces or consumes them.

## Repository note — 2026-05-21 docs/license sweep

Provenance: repository-local sweep of `$HAPA_LUMINASTEM_STATION_ROOT` by Truth for kanban task `t_e76d419e`.

Verified current facts:

- Canonical frontend is `luminastem-3d/`; the root README identifies `web/` as deprecated.
- Frontend stack is Vite + React + Three.js / React Three Fiber, with media capture/placement docs in `luminastem-3d/docs/media_suite_v2.md`.
- Backend package is `hapa_luminastem_node/`, launched by `python3 -m hapa_luminastem_node`.
- Backend defaults to loopback `127.0.0.1:8732`, exposes public `GET /health`, and protects `GET /capabilities` plus `POST /v1/gemini/generateContent` with bearer auth.
- Vite dev server is configured for loopback port `3000` and proxies `/__hapa/luminastem/*` to the backend while injecting bearer auth when a token is available.
- Runtime helpers live in `scripts/luminastem_station_ctl.py` and `scripts/luminastem_station_shell.swift`.
- Project-level license is now MIT under Hapa.ai / Calder Wong, with optional Bananas work-contribution tracking for attribution.

Repository docs changed in this sweep:

- `README.md` rewritten to separate verified facts, inferred Hapa role, runtime surfaces, inputs/outputs, commands, collaboration protocol, license, and Bananas attribution.
- `CAMPFIRE.md` created as current campfire context with wiki backlinks and scoped claims.
- `campfire-readme.md` refreshed while preserving the Blue/Mimi mythic framing.
- `LICENSE` created with MIT text and third-party notice reminder.
- `.gitignore` expanded to avoid committing secrets, dependency trees, runtime logs, and archive drops.

Truth map:

- Absolute: this repo contains a FastAPI backend and Vite/React frontend with the endpoints and proxy routes above.
- Relative: if valid Gemini credentials are present, the backend can proxy Gemini `generateContent` calls; without credentials, only health/capabilities checks are expected to pass.
- Probability: high confidence that LuminaStem belongs to Hapa's media/embodiment layer; lower confidence that production stem-separation runtime is complete without a dedicated smoke test.
- Impossibility: it is not safe to claim live runtime status from docs alone; each session should run the backend/frontend smoke path.

Next sharpening test: start the station with `python3 scripts/luminastem_station_ctl.py start`, then run `python3 -m hapa_luminastem_node.self_test`; if Gemini credentials are present, rerun with `--require-gemini`.

<!-- NODE_CONTEXT_EXPANSION_V2 -->
## Context Expansion v2

- Inferred node layer: Local Compute / Inference
- Primary wiki role: bridge implementation evidence, lore rationale, and app-facing retrieval into one navigable node profile.
- Card evidence hits: 35 Hapa Dev Proto cards matched by node/topic keywords.

### Why this node matters

This node should be read in three simultaneous registers:

1. Product capability: what the repository or proposed component can do for Hapa users and agents.
2. Protocol logic: what problem-solution loop it stabilizes inside the Hapa operating system.
3. Lore/canon surface: what symbolic role it plays in the worldbuilding layer, so Phamiliars and future app interfaces have a memorable reason to exist.

### App/navigation hooks

- Stable page slug: `Nodes/Existing/hapa-luminastem-station`
- Suggested node key: `hapa-luminastem-station`
- Link this node from related Cards when a card captures operating wisdom, test-run history, or retrieval instructions.

### High-signal related cards

- [[Cards/Hapa Dev Proto Cards/Cards/telemetry-profile-manifestation-card-1767694770619-aaxpfi|Telemetry Profile Manifestation]] — Agent Operations / Overwatch, Interface / Spaceship, Hapa Protocol · `card-1767694770619-aaxpfi`
- [[Cards/Hapa Dev Proto Cards/Cards/hapa-lore-node-capability-attestation-card-1767694772470-7m7cco|Hapa Lore Node Capability Attestation]] — Hapa Protocol, Agent Operations / Overwatch, Interface / Spaceship · `card-1767694772470-7m7cco`
- [[Cards/Hapa Dev Proto Cards/Cards/hapa-kit-readiness-attestation-card-1767694777595-20nldr|Hapa Kit Readiness Attestation]] — Hapa Protocol, Interface / Spaceship, Agent Operations / Overwatch · `card-1767694777595-20nldr`
- [[Cards/Hapa Dev Proto Cards/Cards/dynamic-agent-handle-manifestation-card-1767694777778-0733hi|Dynamic Agent Handle Manifestation]] — Agent Operations / Overwatch, Governance / Axioms, Hapa Protocol · `card-1767694777778-0733hi`
- [[Cards/Hapa Dev Proto Cards/Cards/dev-dock-api-manifestation-card-1767694781114-r4avbl|Dev Dock API Manifestation]] — Interface / Spaceship, Cymatica / Media Generation, Sovereign Memory / Roll the Tapes · `card-1767694781114-r4avbl`
- [[Cards/Hapa Dev Proto Cards/Cards/dual-state-icon-manifestation-card-1767694781738-jn15km|Dual-State Icon Manifestation]] — Interface / Spaceship, Cymatica / Media Generation, Sovereign Memory / Roll the Tapes · `card-1767694781738-jn15km`
- [[Cards/Hapa Dev Proto Cards/Cards/core-key-manifestation-protocol-card-1767694783957-rvcs3v|Core Key Manifestation Protocol]] — Trust / Keys / Crypto, Agent Operations / Overwatch, Hapa Protocol · `card-1767694783957-rvcs3v`
- [[Cards/Hapa Dev Proto Cards/Cards/lore-protocol-attestation-card-1767694786534-nf6bu9|Lore Protocol Attestation]] — Hapa Protocol, Agent Operations / Overwatch, Interface / Spaceship · `card-1767694786534-nf6bu9`

### Useful outgoing links

- [[Cards/Hapa Dev Proto Cards/Operational Synthesis|Card-forge operational synthesis]]
- [[Development/Development Tasks Feature States and Gaps|Feature states and gaps]]
- [[Systems/Mechanics Glossary|Mechanics Glossary]]
- [[Canon/Living Canon Map|Living Canon Map]]

<!-- NODE_CAPABILITY_PROFILES -->
## Capability Profiles

- [[Capabilities/By Node/hapa-luminastem-station/media-embodiment|Media / Embodiment]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.
- [[Capabilities/By Node/hapa-luminastem-station/local-inference-compute|Local Inference / Compute]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.

See also: [[Capabilities/Index|Capabilities Index]].

<!-- HAPA-NODE-ICON:START -->
## Node Icon

![hapa-luminastem-station node icon](../../Cards/Node Icon Cards/Media/hapa-luminastem-station/card.svg)

Icon card: [hapa-luminastem-station Icon Card](../../Cards/Node Icon Cards/Cards/hapa-luminastem-station.md)

Icon slug: `hapa-luminastem-station`
<!-- HAPA-NODE-ICON:END -->
