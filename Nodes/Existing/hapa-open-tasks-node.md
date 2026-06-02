---
title: hapa-open-tasks-node
type: task graph node
status: working scaffold
source_path: "$HAPA_FRONT_DOOR_ROOT-open-tasks-node"
scanned_at: 2026-05-18T19:13:42
tags: [tasks, node, hapa, agent, calder, registry, telemetry, thor]
---

# hapa-open-tasks-node

## Feature Demo

<video controls preload="metadata" src="../../Assets/Videos/Node Demos/hapa-open-tasks-node-demo.mp4"></video>

## Node Classification

- Type: task graph node
- Status: working scaffold
- Source path: `$HAPA_FRONT_DOOR_ROOT-open-tasks-node`
- Markers: package.json, README.md, README.MD
- Code files counted: 13
- Markdown docs sampled: 3

## Purpose / Reasoning

# Hapa Open Tasks Node A distributed task management system for the Hapa ecosystem, built on Node.js with Hypercore for distributed state and SQLite for local projection.

This node belongs in the Hapa wiki as a distinct capability surface: it either implements a Hapa service, records design/lore for a future service, or provides supporting tooling/infrastructure for the broader local-first Hapa ecosystem.

## Capabilities Observed

- # Hapa Open Tasks Node
- A distributed task management system for the Hapa ecosystem, built on Node.js with Hypercore for distributed state and SQLite for local projection.
- The Open Tasks Node provides:
- - **Task Operations**: Create, update, move tasks between statuses
- - **References**: Attach links and metadata to tasks
- git clone https://github.com/calderwong/hapa-open-tasks-node.git
- cd hapa-open-tasks-node
- HAPA_OPEN_TASKS_HOST=127.0.0.1 # Default loopback
- HAPA_OPEN_TASKS_PORT=8733 # Default port
- HAPA_OPEN_TASKS_TOKEN=<token> # Bearer token (auto-generated if not set)

## Lore / History Signals

- # Multi-Agent Collaboration Protocol — Hapa Open Tasks Node
- This repo may be worked on by multiple AI agents (and humans) at the same time. This protocol prevents collisions, reduces regressions, and keeps work discoverable.
- Cross-agent handoffs (Overwatch pass):
- - `$HAPA_OVERWATCH_ROOT/ecosystem/TASK_INBOX.md`
- - `$HAPA_OVERWATCH_ROOT/CHECK_IN_2026-01-03_OPEN_TASKS_NODE_PROTO.md`
- - `$HAPA_OVERWATCH_ROOT/CHECK_IN_2026-01-03_OPEN_TASKS_NODE_IMPLEMENTED.md`
- - **Working on:** Ensure Overwatch has context + seed comms surfaces so other agents can coordinate.
- - Added Overwatch check-in: `$HAPA_OVERWATCH_ROOT/CHECK_IN_2026-01-03_OPEN_TASKS_NODE_IMPLEMENTED.md`

## Subnodes / Internal Surfaces

- [[Nodes/Existing/hapa-open-tasks-node#src|src]] — 0 md, 10 code files
- [[Nodes/Existing/hapa-open-tasks-node#test|test]] — 0 md, 1 code files
- [[Nodes/Existing/hapa-open-tasks-node#web|web]] — 0 md, 1 code files

## Documentation Anchors

- README.md (3213 chars). Headings: Hapa Open Tasks Node, Overview, Features, Requirements, Installation
- .mind/Comms/PROTOCOL.md (2312 chars). Headings: Multi-Agent Collaboration Protocol — Hapa Open Tasks Node, Core rules, Hot files (treat as lockable), Naming conventions (for Comms files), Claim protocol (lightweight “lock”)
- .mind/Comms/NOTES_2026-01-03_CASCADE.md (2184 chars). Headings: NOTES — 2026-01-03 — CASCADE — Hapa Open Tasks Node, Session Status (2026-01-03), Current repo reality (high signal), How I can help other agents (pick a lane), Open questions / decisions

## Wiki Links

- [[Systems/Phamiliars Field Guide|Phamiliars Field Guide]]
- [[Development/Development Tasks Feature States and Gaps|Development Tasks]]

## Notes for Future Expansion

- Promote stable contracts, endpoints, schemas, and runtime ports into a formal node spec.
- Split mythopoetic lore from implementation facts when a page starts mixing both.
- Add relations to Cards, Phamiliars, Names, and Tasks once this node produces or consumes them.

## Documentation and License Sweep — 2026-05-21

Provenance: repository path `$HAPA_FRONT_DOOR_ROOT-open-tasks-node`, kanban task `t_c281aca5`, source files reviewed during the sweep: `README.md`, `package.json`, `package-lock.json`, `.gitignore`, `.mind/Comms/PROTOCOL.md`, `.mind/Comms/NOTES_2026-01-03_CASCADE.md`, `src/server.js`, `src/config.js`, `src/auth.js`, `src/cli.js`, `src/seed.js`, `src/markdown.js`, `web/index.html`, and `test/self_test.test.js`.

Verified implementation facts:

- Hapa Open Tasks Node is a Node.js/Fastify local task coordination service with a browser Kanban UI, CLI, Hypercore append-only event log, and SQLite projection.
- Default bind is `127.0.0.1:8733`; tests set port `0` for an ephemeral loopback server.
- Runtime discovery is written to `artifacts/runtime/open_tasks_node_runtime.json` by default.
- Default storage outputs are `storage/hypercore` and `storage/open_tasks.db`.
- Writes use bearer-token auth; token comes from `HAPA_OPEN_TASKS_TOKEN` or `.node_token`. Query token auth is disabled unless `HAPA_OPEN_TASKS_ALLOW_QUERY_TOKEN=1`.
- Public/read endpoints observed: `/`, `/health`, `/v1/capabilities`, `/v1/system`, `/v1/events`, `/v1/status-definitions`, `/v1/tasks`, `/v1/tasks/:task_id`, and `/v1/markdown`.
- Write endpoints observed: `POST /v1/status-definitions`, `POST /v1/tasks`, `PATCH /v1/tasks/:task_id`, and `POST /v1/tasks/:task_id/refs`.

Changes made in the source repo during this sweep:

- Rewrote `README.md` to separate verified repository facts from inferred ecosystem role, correct command/API documentation, document data inputs/outputs, ports/auth, verification, wiki links, MIT license, and Bananas attribution.
- Added `CAMPFIRE.md` as the repository-local campfire summary for Hapa agents.
- Added project-level `LICENSE` using MIT under Hapa.ai / Calder Wong with optional Bananas contribution tracking language.
- Added `license: MIT` to `package.json` and package-lock root metadata.

Related links: [[Operations/Overwatch Node Registry and Status Board]], [[Development/Desktop Repository Node Scan Synthesis]], [[Systems/Phamiliars Field Guide]].

<!-- NODE_CONTEXT_EXPANSION_V2 -->
## Context Expansion v2

- Inferred node layer: Coordination / Trust / Operations
- Primary wiki role: bridge implementation evidence, lore rationale, and app-facing retrieval into one navigable node profile.
- Card evidence hits: 10 Hapa Dev Proto cards matched by node/topic keywords.

### Why this node matters

This node should be read in three simultaneous registers:

1. Product capability: what the repository or proposed component can do for Hapa users and agents.
2. Protocol logic: what problem-solution loop it stabilizes inside the Hapa operating system.
3. Lore/canon surface: what symbolic role it plays in the worldbuilding layer, so Phamiliars and future app interfaces have a memorable reason to exist.

### App/navigation hooks

- Stable page slug: `Nodes/Existing/hapa-open-tasks-node`
- Suggested node key: `hapa-open-tasks-node`
- Link this node from related Cards when a card captures operating wisdom, test-run history, or retrieval instructions.

### High-signal related cards

- [[Cards/Hapa Dev Proto Cards/Cards/open-tasks-node-operational-panel-card-1767694820618-terutf|Open Tasks Node Operational Panel]] — Agent Operations / Overwatch, Sovereign Memory / Roll the Tapes, Interface / Spaceship · `card-1767694820618-terutf`
- [[Cards/Hapa Dev Proto Cards/Cards/open-box-inspection-protocol-card-1767694822726-qm51xd|Open-Box Inspection Protocol]] — Phamiliars / Companions, Hapa Protocol, Interface / Spaceship · `card-1767694822726-qm51xd`
- [[Cards/Hapa Dev Proto Cards/Cards/hapa-open-tasks-node-task-truth-card-1767694824261-5lm85k|Hapa Open Tasks Node: Task Truth]] — Agent Operations / Overwatch, Hapa Protocol, Trust / Keys / Crypto · `card-1767694824261-5lm85k`
- [[Cards/Hapa Dev Proto Cards/Cards/open-notebook-sovereignty-card-1767694831466-7pm8u8|Open Notebook Sovereignty]] — Phamiliars / Companions, Interface / Spaceship, Wormhole · `card-1767694831466-7pm8u8`
- [[Cards/Hapa Dev Proto Cards/Cards/open-notebook-deployment-protocol-card-1767694831525-t325cp|Open Notebook Deployment Protocol]] — Interface / Spaceship, Trust / Keys / Crypto, Cymatica / Media Generation · `card-1767694831525-t325cp`
- [[Cards/Hapa Dev Proto Cards/Cards/open-notebook-service-interlink-card-1767694831583-uu5jpz|Open Notebook Service Interlink]] — Interface / Spaceship, Phamiliars / Companions, Governance / Axioms · `card-1767694831583-uu5jpz`
- [[Cards/Hapa Dev Proto Cards/Cards/open-notebook-manifest-card-1767694831704-21bt6t|Open Notebook Manifest]] — Interface / Spaceship, Wormhole, Phamiliars / Companions · `card-1767694831704-21bt6t`
- [[Cards/Hapa Dev Proto Cards/Cards/open-notebook-foundational-weave-card-1767694831772-gmxxqp|Open Notebook Foundational Weave]] — Interface / Spaceship, Cymatica / Media Generation, Wormhole · `card-1767694831772-gmxxqp`

### Useful outgoing links

- [[Cards/Hapa Dev Proto Cards/Operational Synthesis|Card-forge operational synthesis]]
- [[Development/Development Tasks Feature States and Gaps|Feature states and gaps]]
- [[Systems/Mechanics Glossary|Mechanics Glossary]]
- [[Canon/Living Canon Map|Living Canon Map]]

<!-- NODE_CAPABILITY_PROFILES -->
## Capability Profiles

- [[Capabilities/By Node/hapa-open-tasks-node/tasks-coordination|Tasks / Coordination]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.
- [[Capabilities/By Node/hapa-open-tasks-node/agents-phamiliars|Agents / Phamiliars]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.

See also: [[Capabilities/Index|Capabilities Index]].

<!-- HAPA-NODE-ICON:START -->
## Node Icon

![hapa-open-tasks-node node icon](../../Cards/Node Icon Cards/Media/hapa-open-tasks-node/card.svg)

Icon card: [hapa-open-tasks-node Icon Card](../../Cards/Node Icon Cards/Cards/hapa-open-tasks-node.md)

Icon slug: `hapa-open-tasks-node`
<!-- HAPA-NODE-ICON:END -->
