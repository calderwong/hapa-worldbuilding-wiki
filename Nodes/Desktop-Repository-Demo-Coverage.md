---
title: Desktop Repository Demo Coverage
type: audit
status: active
scanned_at: 2026-05-20T23:10:00-07:00
---

# Desktop Repository Demo Coverage

This audit corrects the first demo pass. The Desktop workspace cannot be treated as git-only: many Hapa nodes are plain folders, Electron apps, Python/FastAPI services, Swift packages, RTFD artifacts, or nested implementation packages.

## Summary

- Git-backed Desktop roots found: `.Overwatch`, `Hermes`, `hapa-dev-proto`, `notebook-llm-hapa-mod/open-notebook`, and several upstream Cymatica packages.
- Non-git node repositories found: `hapa-agent-registry-node`, `hapa-anvil-node`, `hapa-avatar-node`, `hapa-chat-app`, `hapa-crypto-node`, `hapa-janus-world-node`, `hapa-keys-node`, `hapa-lance-node`, `hapa-llada-node`, `hapa-lore-node`, `hapa-luminastem-station`, `hapa-og`, `hapa-open-tasks-node`, `hapa-song-registry`, `hapa-spaceship-desktop-hijack`, `hapa-telemetry-node`, `hapa-wiki-viewer`, and others.
- Demo MP4s now in the node demo pack: 35.
- Existing/Cymatica node pages with video demos after the corrected pass: 25.
- Proposed/cross-cutting pages with video demos after pass one: Wormhole, Card Library, Name-Card, Phamiliars, Roll The Tapes, Overwatch, Silicon Nexus, Media Generation, Node Registry Mesh, and Campfire.
- Existing/Cymatica node pages still needing demos: 20. Most remaining items are Cymatica subpages or static artifact/lore roots rather than currently runnable web nodes.

## Missing Wiki Pages Added

| Project | Source | Page | Demo |
|---|---|---|---|
| hapa-chat-app | `$HAPA_FRONT_DOOR_ROOT-chat-app` | [[Nodes/Existing/hapa-chat-app]] | captured |
| hapa-song-registry | `$HAPA_FRONT_DOOR_ROOT-song-registry` | [[Nodes/Existing/hapa-song-registry]] | captured |
| hapa-wiki-viewer | `$HAPA_WIKI_VIEWER_ROOT` | [[Nodes/Existing/hapa-wiki-viewer]] | captured |

## Corrected Pass Captures

| Page | Capture surface |
|---|---|
| [[Nodes/Existing/Overwatch-Knowledgebase]] | `.Overwatch` local documentation root |
| [[Nodes/Existing/Consul-Node-Proto]] | `http://127.0.0.1:8731` |
| [[Nodes/Existing/Hermes]] | Electron desktop window |
| [[Nodes/Existing/hapa-agent-registry-node]] | `http://127.0.0.1:8737` |
| [[Nodes/Existing/hapa-anvil-node]] | `http://127.0.0.1:8738` |
| [[Nodes/Existing/hapa-avatar-node]] | `http://127.0.0.1:8732` |
| [[Nodes/Existing/hapa-chat-app]] | `http://127.0.0.1:3737` |
| [[Nodes/Existing/hapa-crypto-node]] | static web console |
| [[Nodes/Existing/hapa-janus-world-node]] | `http://127.0.0.1:8741` |
| [[Nodes/Existing/hapa-keys-node]] | `http://127.0.0.1:8733` |
| [[Nodes/Existing/hapa-llada-node]] | `http://127.0.0.1:8085` |
| [[Nodes/Existing/hapa-lore-node]] | `http://127.0.0.1:8734` |
| [[Nodes/Existing/hapa-luminastem-station]] | `http://127.0.0.1:8762` |
| [[Nodes/Existing/hapa-og]] | static build at `http://127.0.0.1:8764` |
| [[Nodes/Existing/hapa-open-tasks-node]] | `http://127.0.0.1:8733` |
| [[Nodes/Existing/hapa-song-registry]] | Electron desktop window |
| [[Nodes/Existing/hapa-spaceship-desktop-hijack]] | `http://127.0.0.1:8763` |
| [[Nodes/Existing/hapa-telemetry-node]] | `http://127.0.0.1:8730` |
| [[Nodes/Existing/hapa-wiki-viewer]] | Electron desktop window |
| [[Nodes/Existing/notebook-llm-hapa-mod]] | Open Notebook frontend |
| [[Nodes/Existing/pulse-node-proto-dev]] | Mimi's Garden app |

## Primary Existing Pages Still Missing Demos

| Page | Source |
|---|---|
| [[Nodes/Existing/Project-Cymatica-Vision]] | `$HAPA_DESKTOP_ROOT/Project Cymatica_Vision` |

## Cymatica Pages Still Missing Demos

| Page | Source |
|---|---|
| [[Nodes/Cymatica/Project-Cymatica-Vision]] | `$HAPA_DESKTOP_ROOT/Project Cymatica_Vision` |
| [[Nodes/Cymatica/hapa-game-generation-node]] | `$HAPA_DESKTOP_ROOT/Project Cymatica_Vision/cymatica/hapa-game-generation-node` |
| [[Nodes/Cymatica/hapa-trellis-mac-3d-generation]] | `$HAPA_DESKTOP_ROOT/Project Cymatica_Vision/cymatica/hapa-trellis-mac-3d-generation` |
| [[Nodes/Cymatica/hapa-video-generation-node]] | `$HAPA_DESKTOP_ROOT/Project Cymatica_Vision/cymatica/hapa-video-generation-node` |
| [[Nodes/Cymatica/mtplx]] | `$HAPA_DESKTOP_ROOT/Project Cymatica_Vision/cymatica/mtplx` |

## Artifact / Lore Roots

These have wiki pages or Desktop evidence, but they are not currently treated as runnable service demos:

| Artifact | Status |
|---|---|
| [[Nodes/Existing/Bard-node-rtfd]] | RTFD artifact |
| [[Nodes/Existing/hapa-dev-campfire-me-starter-rtfd]] | RTFD artifact |
| [[Nodes/Existing/Red-Seed-Consul-Nodes-Merge-SilconGameEngine-Blue-Architect-rtfd]] | RTFD artifact |
| [[Nodes/Existing/gemy-hapa-project-dragon]] | design/lore material |
| [[Nodes/Existing/hapa-ac]] | placeholder/artifact |
| [[Nodes/Existing/hapa-cu]] | ComfyUI-style local workspace |
| [[Nodes/Existing/hapa-media-snapshot-12-25-2025]] | media snapshot |
| [[Nodes/Existing/hapa-proto-dev-alpha-oh-hi-m]] | design/lore material |
| [[Nodes/Existing/hapa-spec-scaffold]] | spec/test scaffold |
| [[Nodes/Existing/help-fun-d-hapa-plz]] | scaffold/capsule workspace; demo captured from capsule UI |

## Next Capture Batch

Priority order for runnable demos:

1. Cymatica cluster: MTPLX, video generation, game generation, Trellis, and project-level pages.
2. Static artifacts: record viewer/readme walkthroughs only when no runnable node exists.
3. ComfyUI/media snapshot roots: capture only after deciding whether they should be demo videos or data/artifact references.

<!-- HAPA-NODE-ICON:START -->
## Node Icon

![Desktop Repository Demo Coverage node icon](../Cards/Node Icon Cards/Media/desktop-repository-demo-coverage/card.svg)

Icon card: [Desktop Repository Demo Coverage Icon Card](../Cards/Node Icon Cards/Cards/desktop-repository-demo-coverage.md)

Icon slug: `desktop-repository-demo-coverage`
<!-- HAPA-NODE-ICON:END -->
