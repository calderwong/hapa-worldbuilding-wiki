---
title: hapa-mlx-station
type: local media generation node
status: working scaffold / docs refreshed
source_path: "$HAPA_MLX_STATION_ROOT"
scanned_at: 2026-05-21
tags:
  - hapa
  - node
  - mlx
  - media-generation
  - apple-silicon
  - fastapi
  - bananas
---

# hapa-mlx-station

## Node Classification

- Display name: Hapa MLX Station
- Type: local media generation node / Apple Silicon compute station
- Status: working scaffold; docs/license refreshed on 2026-05-21; runtime production status requires fresh health/capabilities/self-test evidence.
- Source path: `$HAPA_MLX_STATION_ROOT`
- Project license: MIT under Hapa.ai / Calder Wong, with optional Bananas work-contribution tracking for attribution.

## Purpose / Reasoning

Hapa MLX Station is Hapa's local media forge: a Mac/Apple Silicon node for turning prompts, image inputs, and Hapa worldbuilding/agent outputs into local image artifacts. It is part of the broader local-first Hapa node ecosystem where every service should expose explicit health, capabilities, auth, storage, and validation boundaries.

## Verified Repository Surfaces

Verified by inspecting repository files during the docs/licensing sweep:

- `hapa_media_node/app.py` — FastAPI media node with health, capabilities, task queue, image-generation task submission, presets, assets, and worker admin endpoints.
- `hapa_media_node/hub_app.py` — hub/router for one or more media nodes, including composite IDs like `node_id:uuid`, queue/preset aggregation, node admin, local process tools, and self-test endpoints.
- `hapa_media_node/cli.py` — CLI commands: `serve`, `hub`, `stack`, `bench`, `capabilities`, `generate`, and `self-test`.
- `hapa_keys_node/server.py` — loopback-first local key/proxy node with secrets admin plus Gemini/OpenAI proxy endpoints.
- `reference/05_api_contract_v1.md` — API contract notes for node and hub.
- `reference/06_multi_machine_setup.md` — multi-machine setup notes.
- `tests/` and `scripts/multi_node_hub_smoke_test.py` — cheap unit/smoke validation surfaces.

## Ports / Auth / Data

- Media node default: `127.0.0.1:8723`.
- Media hub default also resolves to `8723`; use `8726` when running hub and node side-by-side.
- Local stack defaults: hub `8723`, spawned nodes from `8724`.
- Keys node default: `127.0.0.1:8733`.
- Public endpoints: `/health` and UI `/` where present.
- Authenticated endpoints: `/capabilities` and `/v1/*`, using bearer tokens.
- Runtime data: SQLite task/asset stores, generated artifacts, local token files, and local secrets are operational state and should remain gitignored.

## Inputs / Outputs

Inputs include text prompts, negative prompts, optional base64 or asset-backed source images, model/base-model choices, LoRA inputs, dimensions, seed, quantization, guidance, low-RAM flags, and optional stored provider keys through the keys node.

Outputs include task records, queue/preset state, asset metadata, local image artifacts, downloadable bytes, self-test reports, and benchmark logs when requested.

## Hapa Links

- [[Nodes/Index|Nodes Index]]
- [[Operations/Overwatch Node Registry and Status Board]]
- [[Capabilities/Index|Capabilities Index]]
- [[Systems/Taxonomy v2]]
- Related runbooks outside this vault:
  - `$HAPA_OVERWATCH_ROOT/nodes/MAC_HAPA_MEDIA_NODE.md`
  - `$HAPA_OVERWATCH_ROOT/nodes/MAC_HAPA_MEDIA_HUB.md`

## Provenance / Change Note

On 2026-05-21, the repository-local `README.md`, `CAMPFIRE.md`, and `LICENSE` were updated/created to clarify Hapa ecosystem role, current commands, ports/auth, data inputs/outputs, validation commands, MIT licensing, and Bananas attribution. This wiki note was created as the global Obsidian anchor for that repository sweep.

## Open Risks

- Real MLX/mflux generation depends on local Apple Silicon runtime, dependencies, model access, and tokens; cheap checks do not prove production generation health.
- Some root-level ad hoc test scripts contain local bearer-token literals and should be reviewed before publication.
- Existing active code changes in the repo are broader than this docs/licensing sweep; use git commit status and smoke-test evidence before declaring a release.

<!-- HAPA-NODE-ICON:START -->
## Node Icon

![hapa-mlx-station node icon](../../Cards/Node Icon Cards/Media/hapa-mlx-station/card.svg)

Icon card: [hapa-mlx-station Icon Card](../../Cards/Node Icon Cards/Cards/hapa-mlx-station.md)

Icon slug: `hapa-mlx-station`
<!-- HAPA-NODE-ICON:END -->
