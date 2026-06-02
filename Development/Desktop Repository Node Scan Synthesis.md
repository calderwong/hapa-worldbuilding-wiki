---
title: Desktop Repository Node Scan Synthesis
scanned_at: 2026-05-18T19:14:18
---

# Desktop Repository Node Scan Synthesis

This is the curated bridge between the raw Desktop repository scan and the Hapa wiki node registry.

## Scan Scope

- Desktop projects/repositories scanned: 29
- Existing node pages created: 29
- Proposed cross-cutting node pages created: 10
- Cymatica subnode pages created: 9
- Raw provenance: `Raw/Desktop Repository Scan/desktop_repo_scan.json`
- Graph seed: `Raw/Desktop Repository Scan/desktop_repo_graph_seed.json`

## Working Taxonomy Update

The repository set wants a node taxonomy with five layers:

1. Canon / Memory / Cards: lore, evidence, NotebookLM/massivehistory, Cards, Roll the Tapes, Wormhole.
2. Coordination / Trust / Operations: agent registry, open tasks, telemetry, keys, crypto, specs, Overwatch.
3. Generation / Embodiment / World: avatar, media, game, video, 3D/Trellis, LuminaStem, Phamiliars.
4. Interface / Workbench / Spatial Surface: hapa-dev-proto, hapa-og, Janus/spaceship desktop, Cymatica Swift/RealityKit surfaces, Hermes tooling.
5. Local Compute / Inference: LLaDA, MTPLX, Silicon Nexus, MLX/Apple Silicon acceleration, large local-model experiments.

## Repository Groups

### local compute/inference

- [[Nodes/Existing/gemy-hapa-project-dragon|gemy-hapa-project-dragon]] — 1 docs sampled, 0 code/config files counted.
- [[Nodes/Existing/hapa-llada-node|hapa-llada-node]] — 4 docs sampled, 28 code/config files counted.

### proto/archive/design

- [[Nodes/Existing/Bard-node-rtfd|Bard-node.rtfd]] — 0 docs sampled, 0 code/config files counted.
- [[Nodes/Existing/Consul-Node-Proto|Consul Node Proto]] — 13 docs sampled, 51 code/config files counted.
- [[Nodes/Existing/hapa-ac|hapa-ac]] — 0 docs sampled, 0 code/config files counted.
- [[Nodes/Existing/hapa-anvil-node|hapa-anvil-node]] — 4 docs sampled, 12 code/config files counted.
- [[Nodes/Existing/hapa-cu|hapa-cu]] — 0 docs sampled, 7 code/config files counted.
- [[Nodes/Existing/hapa-dev-campfire-me-starter-rtfd|hapa-dev-campfire-me-starter.rtfd]] — 0 docs sampled, 0 code/config files counted.
- [[Nodes/Existing/hapa-janus-world-node|hapa-janus-world-node]] — 0 docs sampled, 11 code/config files counted.
- [[Nodes/Existing/hapa-proto-dev-alpha-oh-hi-m|hapa-proto-dev-alpha-oh-hi-m]] — 1 docs sampled, 0 code/config files counted.
- [[Nodes/Existing/help-fun-d-hapa-plz|help-fun-d-hapa-plz]] — 6 docs sampled, 17 code/config files counted.
- [[Nodes/Existing/pulse-node-proto-dev|pulse-node-proto-dev]] — 7 docs sampled, 74 code/config files counted.

### generation/media/world

- [[Nodes/Existing/hapa-avatar-node|hapa-avatar-node]] — 6 docs sampled, 16 code/config files counted.
- [[Nodes/Existing/hapa-luminastem-station|hapa-luminastem-station]] — 8 docs sampled, 91 code/config files counted.
- [[Nodes/Existing/hapa-media-snapshot-12-25-2025|hapa-media-snapshot-12-25-2025]] — 0 docs sampled, 0 code/config files counted.
- [[Nodes/Existing/Red-Seed-Consul-Nodes-Merge-SilconGameEngine-Blue-Architect-rtfd|Red-Seed-Consul-Nodes-Merge-SilconGameEngine-Blue-Architect.rtfd]] — 0 docs sampled, 0 code/config files counted.

### coordination/trust/ops

- [[Nodes/Existing/hapa-agent-registry-node|hapa-agent-registry-node]] — 1 docs sampled, 13 code/config files counted.
- [[Nodes/Existing/hapa-crypto-node|hapa-crypto-node]] — 60 docs sampled, 4011 code/config files counted.
- [[Nodes/Existing/hapa-keys-node|hapa-keys-node]] — 2 docs sampled, 10 code/config files counted.
- [[Nodes/Existing/hapa-open-tasks-node|hapa-open-tasks-node]] — 3 docs sampled, 13 code/config files counted.
- [[Nodes/Existing/hapa-telemetry-node|hapa-telemetry-node]] — 1 docs sampled, 20 code/config files counted.

### memory/canon/spec

- [[Nodes/Existing/hapa-lore-node|hapa-lore-node]] — 22 docs sampled, 10 code/config files counted.
- [[Nodes/Existing/hapa-spec-scaffold|hapa-spec-scaffold]] — 2 docs sampled, 7 code/config files counted.
- [[Nodes/Existing/notebook-llm-hapa-mod|notebook-llm-hapa-mod]] — 56 docs sampled, 279 code/config files counted.

### interface/workbench/platform

- [[Nodes/Existing/hapa-dev-proto|hapa-dev-proto]] — 60 docs sampled, 1556 code/config files counted.
- [[Nodes/Existing/hapa-og|hapa-og]] — 60 docs sampled, 1279 code/config files counted.
- [[Nodes/Existing/hapa-spaceship-desktop-hijack|hapa-spaceship-desktop-hijack]] — 5 docs sampled, 23 code/config files counted.
- [[Nodes/Existing/Hermes|Hermes]] — 11 docs sampled, 446 code/config files counted.
- [[Nodes/Existing/Project-Cymatica-Vision|Project Cymatica_Vision]] — 60 docs sampled, 7804 code/config files counted.

## Priority Connections

- The core application/workbench layer is still represented by [[Nodes/Existing/hapa-dev-proto|hapa-dev-proto]] and [[Nodes/Existing/hapa-og|hapa-og]].
- The operational mesh is emerging as [[Nodes/Existing/hapa-agent-registry-node|agent registry]] + [[Nodes/Existing/hapa-telemetry-node|telemetry]] + [[Nodes/Existing/hapa-open-tasks-node|open tasks]] + [[Nodes/Existing/hapa-keys-node|keys]] + [[Nodes/Existing/hapa-crypto-node|crypto]].
- The canon/memory loop should bind [[Nodes/Existing/hapa-lore-node|lore]] + [[Nodes/Proposed/Wormhole-Ingestion-Node|Wormhole]] + [[Nodes/Proposed/Card-Library-Node|Card Library]] + [[Nodes/Proposed/Roll-The-Tapes-Node|Roll The Tapes]].
- Project Cymatica is best treated as a cluster: [[Nodes/Cymatica/Project-Cymatica-Vision|Cymatica]] contains Swift/RealityKit, MTPLX, game generation, video generation, and 3D/Trellis generation subnodes.
- Phamiliars need a schema bridge between [[Nodes/Existing/hapa-avatar-node|Avatar Node]], [[Nodes/Proposed/Name-Card-Identity-Node|Name-Card Identity Node]], [[Nodes/Proposed/Phamiliars-Companion-Node|Phamiliars Companion Node]], and [[Cards/Index of Cards|Cards]].

## Recommended Next Wiki Promotions

1. Promote runtime contracts: port, command, health endpoint, capabilities endpoint, auth token pattern.
2. Promote artifact contracts: Card JSON, Name-Card, lore entry, generated media manifest, task event.
3. Promote lifecycle states: proposed, scaffolded, working, integrated, canonical, archived.
4. Promote relation types: consumes, produces, registers-with, reports-to, secures, renders, embodies, remembers.
5. Promote Phamiliar profiles from avatar/card/lore material once Name-Card identity fields are stable.

<!-- HAPA_DEV_PROTO_CARD_VECTOR_LINKS -->
## Hapa Dev Proto card-vector links

- [[agent-operations-overwatch|Agent Operations / Overwatch Cards]] — 912 linked Hapa Dev Proto cards. Useful because these cards preserve the operational logic, lore, and retrieval handles behind this page's node/function.
- [[card-system|Card System Cards]] — 686 linked Hapa Dev Proto cards. Useful because these cards preserve the operational logic, lore, and retrieval handles behind this page's node/function.
- [[wormhole|Wormhole Cards]] — 464 linked Hapa Dev Proto cards. Useful because these cards preserve the operational logic, lore, and retrieval handles behind this page's node/function.

See also: [[Index|Hapa Dev Proto Card Vector Index]] and [[Operational Synthesis|Hapa Dev Proto Cards - Operational Synthesis]].
