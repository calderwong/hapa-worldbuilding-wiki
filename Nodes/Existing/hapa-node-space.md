---
title: hapa-node-space
type: operator-graph / desktop-bridge / flow-authoring-node
status: working desktop bridge / smoke verified
source_path: "$HAPA_FRONT_DOOR_ROOT"
created: 2026-05-25T07:31:51Z
tags: [hapa, node-space, electron, graph, armada, asset-viewer, flow-explainer, desktop-bridge]
aliases: [Hapa Node Space Desktop, Node Space, Armada Mode]
---

# hapa-node-space

## Purpose

`hapa-node-space` is the current operator graph surface in `$HAPA_FRONT_DOOR_ROOT`. It began as a browser/site node-space view and now has an Electron desktop shell that connects the graph to local Hapa state through a preload bridge.

Its role is to make the ecosystem navigable and teachable: the operator can see nodes as a fleet/graph, inspect live local state, turn multi-node actions into flow protocols, and eventually use the same records as animated scenarios, explainers, or cards.

## Verified Current State

Verification snapshot: `2026-05-25T07:31:51Z`.

Commands run from `$HAPA_FRONT_DOOR_ROOT`:

- `npm run check` — passed.
- `npm run smoke:desktop` — passed.

Smoke output highlights:

- wiki markdown files visible through bridge: `8917`
- music songs: `1666`
- playable songs: `1666`
- node-map nodes: `34`
- generated flow records: `1`
- Asset Viewer ship records exposed to Node Space: `28`

Local service status during smoke:

| Service | URL | Status |
|---|---|---|
| Hapa brochure | `http://127.0.0.1:9890/` | online |
| hapa-dev-proto Vite | `http://127.0.0.1:5173/` | online |
| Hapa media node | `http://127.0.0.1:8773/` | offline |
| Hapa LTX node | `http://127.0.0.1:8788/` | offline |
| Song registry helper | `http://127.0.0.1:8797/` | online |

## Interfaces

Source docs:

- `$HAPA_FRONT_DOOR_ROOT/docs/NODE_SPACE_DESKTOP.md`
- `$HAPA_FRONT_DOOR_ROOT/docs/MAKE_FLOW_AND_EXPLAINER_PROTOCOL.md`
- `$HAPA_FRONT_DOOR_ROOT/docs/PROCESS_FLOW_EXPLAINER_REGISTRY.md`
- `$HAPA_FRONT_DOOR_ROOT/docs/NODE_MAP.md`

Scripts:

- `npm run desktop` / `npm start` — open Electron Node Space.
- `npm run check` — syntax checks Electron and site bridge code.
- `npm run smoke:desktop` — verifies local state the bridge can read.

Desktop launcher observed:

- `$HAPA_DESKTOP_ROOT/Launch Hapa Node Space.command`

Caveat: `$HAPA_DESKTOP_ROOT/Hapa Node Space.app` was not present during this pass; if a native-looking app bundle is desired, it still needs to be created/documented.

## Desktop Bridge Capabilities

Documented bridge capabilities include:

- scan the wiki root and return markdown inventory/section counts
- load `$HAPA_FRONT_DOOR_ROOT-song-registry/data/registry.json`
- expose local `file://` audio URLs for playable songs
- read `docs/NODE_MAP.md`
- ping known localhost node endpoints
- open known Hapa roots in Finder
- create Flow + Explainer protocol pages in the wiki
- create JSON sidecars under `site/generated/protocol-flows/`
- read the Hapa Asset Viewer registry and expose rigged `.glb` ship assets to Armada Mode

The renderer receives these through `electron/preload.js`; the documentation states Node integration remains off.

## Armada Mode / Asset Viewer Handoff

Armada Mode swaps graph node spheres for ship silhouettes. The desktop app can assign ships to nodes from the Hapa Asset Viewer handoff registry, preferring different vessel classes for core, media, trust, archive, and app surfaces.

Source registry:

- `$HAPA_DEV_PROTO_ROOT/data/hapa-asset-viewer/hapa_asset_registry.json`

Observed registry state:

- protocol: `hapa.asset.viewer.registry.v1`
- registry run records: `37`
- Node Space smoke-exposed ship records: `28`
- manifests/cards: `$HAPA_DEV_PROTO_ROOT/data/hapa-asset-viewer/`
- real generated assets: `$HAPA_CODEX_ROOT/2026-05-24/i-want-to-create-a-spacehip/output/<asset-name>/`

Caveat: this page verifies registry bridge and counts, not per-asset visual quality. Rigging/scale/aesthetic QA still needs a separate Armada review pass.

## Flow Explainers

First verified flow:

- [[Operations/Flow Explainers/node-space-desktop-flow-authoring|Node Space Desktop Flow Authoring]]
- sidecar: `$HAPA_FRONT_DOOR_ROOT/site/generated/protocol-flows/node-space-desktop-flow-authoring.json`

The Flow Explainer pattern turns a multi-node Hapa action into:

1. a wiki protocol page
2. a machine-readable JSON sidecar
3. a flow card / effect / risk block
4. Blue Architect narration text
5. future production material for animation, TTS, or scenario playback

## Links

- [[Development/Environment Update Pass - 2026-05-25|Environment Update Pass - 2026-05-25]]
- [[Operations/Hapa Flow Explainer Protocol|Hapa Flow Explainer Protocol]]
- [[Operations/Flow Explainers/node-space-desktop-flow-authoring|Node Space Desktop Flow Authoring]]
- [[Nodes/Existing/hapa-dev-proto|hapa-dev-proto]]
- [[Nodes/Existing/hapa-song-registry|hapa-song-registry]]
- [[Nodes/Existing/Overwatch-Knowledgebase|Overwatch Knowledgebase]]

## Open Questions

- Should Node Space get a native `.app` wrapper alongside the existing `.command` launcher?
- Should Armada Mode have a visual QA checklist that promotes individual ships from handoff assets to canon node avatars?
- Should Flow Explainers become first-class cards in Hapa Dev Proto once authored from Node Space?
- Which node should own sidecar indexing long-term: Node Space, Atlas, Lance, or the wiki viewer?

<!-- HAPA-NODE-ICON:START -->
## Node Icon

![hapa-node-space node icon](../../Cards/Node Icon Cards/Media/hapa-node-space/card.svg)

Icon card: [hapa-node-space Icon Card](../../Cards/Node Icon Cards/Cards/hapa-node-space.md)

Icon slug: `hapa-node-space`
<!-- HAPA-NODE-ICON:END -->
