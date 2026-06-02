---
title: "Environment Update Pass - 2026-05-25"
type: development-pass
status: verified-snapshot
created: 2026-05-25T07:31:51Z
tags: [hapa, node-space, armada, asset-viewer, flow-explainers, environment, documentation]
---

# Environment Update Pass - 2026-05-25

## Summary

This pass updates the wiki after the new Hapa Node Space Desktop / Armada / Flow Explainer work and rechecks the neighboring Hapa environments. The main new operational layer is no longer just a static web graph: `$HAPA_FRONT_DOOR_ROOT` is now a local Electron Node Space surface with a preload bridge into the wiki, music registry, node map, localhost service checks, generated flow sidecars, and the Hapa Asset Viewer handoff registry.

The important interpretation: Node Space is becoming the operator-facing bridge between Hapa's graph memory and playable production routes. It can inventory wiki/music/node state, read local service availability, and turn multi-node workflows into wiki protocol pages plus JSON records that future Atlas/Lance/content tooling can reuse.

## Verified Snapshot

Captured: `2026-05-25T07:31:51Z`.

### Hapa Node Space / master repo

Source: `$HAPA_FRONT_DOOR_ROOT`.

Verified scripts from `package.json`:

- `npm run desktop` / `npm start` opens the Electron desktop shell.
- `npm run check` syntax-checks `electron/main.js`, `electron/preload.js`, `electron/hapa-local.js`, and `site/node-space.js`.
- `npm run smoke:desktop` runs the local bridge smoke test.

Verification run:

- `npm run check` passed.
- `npm run smoke:desktop` passed before this documentation write and reported:
  - wiki markdown count visible to bridge: `8917`
  - music songs: `1666`
  - playable songs: `1666`
  - node-map nodes: `34`
  - generated flow sidecars: `1`
  - Asset Viewer ship records visible through handoff registry: `28`

Service checks from the smoke test:

| Service | URL | Status |
|---|---|---|
| Hapa brochure | `http://127.0.0.1:9890/` | online, HTTP 200 |
| hapa-dev-proto Vite | `http://127.0.0.1:5173/` | online, HTTP 200 |
| Hapa media node | `http://127.0.0.1:8773/` | offline / fetch failed |
| Hapa LTX node | `http://127.0.0.1:8788/` | offline / fetch failed |
| Song registry helper | `http://127.0.0.1:8797/` | online, HTTP 200 |

### Node Space Desktop documentation

Source docs:

- `$HAPA_FRONT_DOOR_ROOT/docs/NODE_SPACE_DESKTOP.md`
- `$HAPA_FRONT_DOOR_ROOT/docs/MAKE_FLOW_AND_EXPLAINER_PROTOCOL.md`
- `$HAPA_FRONT_DOOR_ROOT/docs/PROCESS_FLOW_EXPLAINER_REGISTRY.md`
- `$HAPA_FRONT_DOOR_ROOT/site/generated/protocol-flows/node-space-desktop-flow-authoring.json`

Local bridge capabilities documented in source:

- scan the full wiki markdown inventory and section counts
- load the full song registry and expose local playable audio URLs
- read `docs/NODE_MAP.md`
- ping known localhost node endpoints
- open known Hapa roots in Finder
- create a Flow + Explainer protocol page in the wiki and a matching JSON sidecar
- read Hapa Asset Viewer registry records and expose rigged `.glb` files to Armada Mode

### Armada / Asset Viewer handoff

Source registry:

- `$HAPA_DEV_PROTO_ROOT/data/hapa-asset-viewer/hapa_asset_registry.json`

Observed state:

- registry protocol: `hapa.asset.viewer.registry.v1`
- registry contains `37` run records
- Node Space smoke test surfaced `28` ship records for Armada assignment
- generated manifests/cards live under `$HAPA_DEV_PROTO_ROOT/data/hapa-asset-viewer/`
- real generated assets remain in `$HAPA_CODEX_ROOT/2026-05-24/i-want-to-create-a-spacehip/output/<asset-name>/`

Caveat: the wiki records the handoff and count state, not a visual QA pass over every GLB. Armada Mode has a verified registry bridge, but per-ship aesthetics/rigging still need viewer-side review before canon promotion.

### Flow Explainer record

Wiki protocol page:

- [[Operations/Flow Explainers/node-space-desktop-flow-authoring|Node Space Desktop Flow Authoring]]

Machine sidecar:

- `$HAPA_FRONT_DOOR_ROOT/site/generated/protocol-flows/node-space-desktop-flow-authoring.json`

The first flow demonstrates how Node Space authors a reusable multi-node process:

1. Node Space writes the wiki protocol record.
2. Node Space writes a JSON sidecar for Atlas / machine inventory.
3. The wiki record becomes retrieval context for Lance/future agents.
4. Telemetry reports which local nodes can support the route.
5. The route can come back to Node Space as scenario, narration, card, or content-production material.

### Song Registry / stem environment

Source: `$HAPA_FRONT_DOOR_ROOT-song-registry`.

Current registry counts from `data/registry.json`:

- songs: `1666`
- stems: `4476`
- groups: `727`
- similarities: `5000`
- external lyrics: `3`
- lyric masters: `236`
- prompt groups: `714`
- mashups: `164`
- lyric timings: `1192`

The earlier two-stem queue caveat remains active: five `You Heard Me Hummin'` variations have verified `vocals.wav` + `music.wav` derivatives through the queue contract, but those five pairs are not yet first-class imported stem rows in `registry.json` / SQLite.

### Neighbor repo status highlights

- `hapa-dev-proto`: dirty generated `dist-renderer` deletions remain a caveat; Asset Viewer registry/cards/manifests are active handoff material.
- `hapa-wiki-viewer`: recent flyout/dashboard and music-index exposure work remains the viewer surface for wiki/music browsing.
- `hapa-chat-app`: documentation/security normalization exists; no new runtime claim was made in this pass.
- `hapa-wiki-growth-agent`: ledger/processed state changed recently; use bounded pass rules and avoid treating generated drafts as reviewed canon.
- `.Overwatch`: many protocol/check-in files exist or changed; this pass treats `.Overwatch` as source provenance, not as fully reconciled canon.

## Documentation Updates Made In This Pass

- Added [[Nodes/Existing/hapa-node-space|hapa-node-space]] as the node page for the Electron graph / bridge / Armada surface.
- Added this environment pass as the current documentation snapshot.
- Added a new Captain's Briefing in [[Lore/Media Accounts/20260525T073151Z-captains-briefing-node-space-armada|20260525T073151Z Captain's Briefing - Node Space Armada]].
- Updated [[Nodes/Existing/hapa-lore-node|hapa-lore-node]] with the same briefing index and operational reading.
- Updated [[Nodes/Index|Hapa Node Registry]] navigation with Node Space and this pass.
- Updated [[Operations/Index|Operations Index]] so Flow Explainers are visible from the operations start page.
- Updated [[Operations/Hapa Wiki Growth Ledger|Hapa Wiki Growth Ledger]] with this documentation pass.

## Operating Interpretation

The current Hapa environment now has three reinforcing documentation planes:

1. Human wiki pages: node profiles, flow protocols, captain briefings, and canon/lore summaries.
2. Machine sidecars: JSON flow records, registry manifests, song registry data, asset handoff manifests.
3. Runtime bridges: Electron preload surfaces that can read local state without giving the renderer arbitrary Node access.

The next best documentation improvement is to keep every new bridge feature paired with both a wiki page and a sidecar/manifest path, then verify it through the same smoke-test discipline used by Node Space Desktop.

## Follow-up Tasks

- Build or document a first-class `Hapa Node Space.app` wrapper if the Desktop launcher should be native-app style rather than `.command` only.
- Add a second Flow Explainer for the Asset Viewer -> Armada -> Node Space handoff.
- Run a visual Armada QA pass over representative carrier, dreadnought, archive, media, and app-node ship assignments.
- Import verified ACE/Demucs derivative stems into the Song Registry as first-class stem/derivative records if they should become browsable in-app.
- Reconcile `.Overwatch` protocol/check-in drift into a smaller promoted set of wiki protocols.

## Provenance

- `$HAPA_FRONT_DOOR_ROOT/docs/NODE_SPACE_DESKTOP.md`
- `$HAPA_FRONT_DOOR_ROOT/docs/MAKE_FLOW_AND_EXPLAINER_PROTOCOL.md`
- `$HAPA_FRONT_DOOR_ROOT/site/generated/protocol-flows/node-space-desktop-flow-authoring.json`
- `$HAPA_DEV_PROTO_ROOT/data/hapa-asset-viewer/hapa_asset_registry.json`
- `$HAPA_FRONT_DOOR_ROOT-song-registry/data/registry.json`
- `npm run check` and `npm run smoke:desktop` in `$HAPA_FRONT_DOOR_ROOT`
