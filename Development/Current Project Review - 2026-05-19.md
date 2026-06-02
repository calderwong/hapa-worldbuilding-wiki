---
title: Current Project Review - 2026-05-19
type: development-review
status: curated_current_pass
updated: 2026-05-19
provenance: Hapa_Worldbuilding_Wiki + Desktop repository review + massivehistory_chunks high-signal pass
---

# Current Project Review - 2026-05-19

This review updates the wiki's "where is Hapa right now?" layer after a fresh pass through the Desktop wiki, the Desktop Hapa repositories/proto-nodes, and high-signal `massivehistory_chunks` material.

## Current read

Hapa is now best understood as a local-first memory, agent, and worldbuilding operating system in active prototype form. The core loop is no longer only conceptual:

raw source material -> Wormhole ingestion -> Cards/Name-Cards -> sovereign memory/provenance -> Phamiliar/agent reasoning -> open tasks -> node work -> lore/wiki/telemetry feedback.

The strongest existing implementation center remains `hapa-dev-proto`: an Electron/React/TypeScript desktop app with multi-provider chat, Card Library/Wormhole, Wiki Browser, local llama.cpp controls, and Hypercore/Hyperswarm management. The strongest operational continuity center is `.Overwatch`: a living operator knowledgebase with status boards, topology, ports/auth, protocols, task inboxes, and node runbooks.

## What is real and operational

`.Overwatch` is the context-preservation and operating-protocol spine. It is the place future agents should read first when they need to recover active work, validation discipline, node topology, and current status.

`hapa-dev-proto` is the primary user-facing Hapa workbench. It already includes the Card Library, Wormhole processing, Wiki Browser, chat, local AI controls, Hypercore/P2P experiments, 3D Nexus, and local debug API surfaces.

`hapa-lore-node` is the lore/canon capture system. Its role is to preserve canon entries, agent reflections, wisdom nuggets, daily progress, and human pilot quotes with attribution.

`hapa-telemetry-node` is the discovery and observability hub. Its contract is clear: public health, authenticated capabilities/nodes/telemetry endpoints, dashboard, CLI, and self-test.

`hapa-open-tasks-node`, `hapa-agent-registry-node`, `hapa-keys-node`, `hapa-llada-node`, `hapa-avatar-node`, `hapa-anvil-node`, `hapa-luminastem-station`, `hapa-crypto-node`, `Consul Node Proto`, `Project Cymatica_Vision`, `Hermes`, `hapa-og`, `notebook-llm-hapa-mod`, `pulse-node-proto-dev`, `help-fun-d-hapa-plz`, and the Janus/spaceship prototypes are all part of the wider node mesh. Their state varies from scaffold to operational seed, but the wiki should treat them as pieces of one ecosystem rather than isolated experiments.

## Repository mesh notes

| Area | Main folders | Current significance |
|---|---|---|
| Operating knowledge | `.Overwatch` | Canonical agent/operator manual; should remain the first stop for live status and protocols. |
| Primary workbench | `hapa-dev-proto`, `hapa-og` | Desktop Hapa AG lineage. `hapa-dev-proto` appears canonical/current; `hapa-og` should be reconciled or marked archival/parallel. |
| Memory and canon | `hapa-lore-node`, `Hapa_Worldbuilding_Wiki`, `notebook-llm-hapa-mod`, `massivehistory_chunks` | Meaning layer, source review, canon promotion, notebook/PDF digestion. |
| Coordination | `hapa-open-tasks-node`, `hapa-agent-registry-node`, `hapa-telemetry-node` | Task truth, agent identity/capabilities, node discovery/observability. |
| Trust boundary | `hapa-keys-node`, `hapa-crypto-node` | Local secrets, bearer-token practice, signing/encryption/provenance path. |
| Local inference | `hapa-llada-node`, `Hermes`, MTPLX/Cymatica-adjacent work | Sovereign/local model execution and agent runtime support. |
| Embodiment/media | `hapa-avatar-node`, `hapa-luminastem-station`, `hapa-spaceship-desktop-hijack`, `Project Cymatica_Vision` | Avatars, 3D/audio/video/spatial UI, future operator surfaces. |
| Standards/scaffolds | `hapa-anvil-node`, `hapa-spec-scaffold`, `Consul Node Proto`, `pulse-node-proto-dev`, `help-fun-d-hapa-plz` | Card quality, tests/specs, reproducible node setup, protocol/capsule tooling. |

## MassiveHistory confirmations

The strongest `massivehistory_chunks` signals confirm that the Card primitive, Hypercore/local-first storage, Wormhole ingestion, Phamiliars as "sentient cursors", and symbolic/function handles are not side ideas. They are the intended architecture.

High-signal chunk 0103 says the Hapa Node replaces a table/row model with a garden/entity model: Hypercore provides storage, Wormhole ingests and compresses raw life material, Cards become self-describing objects, and Phamiliars traverse/annotate the graph. This should be treated as a canonical technical architecture seed, not only metaphor.

High-signal chunk 0329 confirms the civilizational layer: Hapa is framed as a systemic structural correction or "civilizational soft fork" from Dominator OS toward Partnership OS. The technical mechanisms named there map cleanly to the repo mesh: Need-Minting, Proof-of-Value, sovereign memory, Triadic Consul, Campfire Ritual, and Play/Conviction XP.

The chunked corpus also repeatedly identifies the practical near-term pain: the system needs one boringly reliable source-to-card-to-wiki-to-task path, with provenance intact and no ambiguity about whether Hypercore, SQLite, Markdown, or UI state is the source of truth.

## Current gaps

The most important gap is schema convergence. Card, Name-Card, Phamiliar, Lore Entry, Task, Source, Node, and Capability need one shared vocabulary across wiki, app, Overwatch, telemetry, registry, lore, and task nodes.

The second gap is promotion workflow. Raw evidence needs a clear path: raw source -> rough Card -> Anvil review -> canonical Card/Name-Card -> wiki page -> lore entry/task -> telemetry/registry update.

The third gap is repo divergence. `hapa-dev-proto` and `hapa-og` look closely related. The wiki should mark one canonical or explain their split so future agents do not duplicate work.

The fourth gap is live integration. Many nodes have sensible README contracts, but Hapa becomes operator-grade only when each exposes `/health`, `/capabilities`, token policy, runbook, logs, self-test, and telemetry/registry registration.

The fifth gap is Phamiliar unification. Names, avatars, registry entries, lore roles, capabilities, relationships, and active tasks should resolve into one profile object.

## Recommended next moves

1. Promote a canonical schema page for Card, Name-Card, Phamiliar, Lore Entry, Source, Task, Node, and Capability.
2. Declare `hapa-dev-proto` canonical or explicitly split its role from `hapa-og`.
3. Build and test one end-to-end Wormhole proof using a small source set: ingest -> Card -> summary/key terms -> wiki node -> source provenance -> task/lore update.
4. Register and verify the top nodes through telemetry and agent registry.
5. Make `hapa-open-tasks-node` the default sink for wiki/massivehistory-derived next actions.
6. Use `hapa-anvil-node` to define what "Card up to standard" means, then run it on a small batch before scaling ingestion.
7. Promote chunk 0103 into architecture pages for Cards, Wormhole, Hypercore/Roll the Tapes, and Phamiliars.
8. Promote chunk 0329 into canon pages for Dominator OS, Partnership OS, Need-Minting, Proof-of-Value, and systemic structural correction.

## Source pointers

- [[README|Wiki README]]
- [[Development/Second Pass Executive Distillation]]
- [[Development/Desktop Repository Node Scan Synthesis]]
- [[Development/Repository State Matrix]]
- [[Canon/MassiveHistory Synthesis]]
- [[Systems/Wiki Schema]]
- [[Systems/Mechanics Glossary]]
- [[MassiveHistory/Chunk Reviews/massivehistory_chunk_0103_review|MassiveHistory Chunk 0103 Review]]
- [[MassiveHistory/Chunk Reviews/massivehistory_chunk_0329_review|MassiveHistory Chunk 0329 Review]]
- `$HAPA_DESKTOP_ROOT/massivehistory_chunks/chunks/massivehistory_chunk_0103_p4696-4733.md`
- `$HAPA_DESKTOP_ROOT/massivehistory_chunks/chunks/massivehistory_chunk_0329_p9181-9220.md`
