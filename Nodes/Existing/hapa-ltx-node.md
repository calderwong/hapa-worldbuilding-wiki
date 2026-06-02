---
title: hapa-ltx-node
type: local video generation node
status: working scaffold
source_path: "$HAPA_HOME/Library/Application Support/hapa-ltx-node"
last_reviewed: 2026-05-21
tags: [ltx, video-generation, local-inference, mlx, z-image, ernie, workflows]
---

# hapa-ltx-node

`hapa-ltx-node` is the local Hapa media-generation workbench for image generation, image-to-video, looping video workflows, model/checkpoint tracking, LoRA tracking, and queue telemetry.

## Feature Demo

<video controls preload="metadata" src="../../Assets/Videos/Node Demos/hapa-ltx-node-demo.mp4"></video>

Short capture of the live Hapa LTX Node UI running on `http://127.0.0.1:8753`.

## Interface

- UI/API: `http://127.0.0.1:8753`
- Launcher: `$HAPA_DESKTOP_ROOT/Hapa LTX Node.command`
- Health route: `GET /health`
- Primary Hapa role: local media generation node for ERNIE/Z-image image creation, LTX 2.3 image-to-video, workflow reuse, asset tracking, LoRAs, checkpoints, and queue telemetry.

## Implemented Capabilities Observed

- Browser UI for image/video generation settings and queue history.
- Local node health endpoint with job counts and service metadata.
- Asset/workbench handling for generated or imported image/video outputs.
- Drag/drop workflow groundwork for moving outputs back into input forms.
- Local provider slot used by Hapa-dev-proto Hell Week image + loop automation.

## Related Pages

- [[Nodes/Proposed/Media-Generation-Node|Media Generation Node]]
- [[Nodes/Proposed/Silicon-Nexus-Node|Silicon Nexus Node]]
- [[Nodes/Existing/hapa-dev-proto|hapa-dev-proto]]
- [[Assets/Videos/Node Demos/README|Node Demo Video Index]]

<!-- HAPA-NODE-ICON:START -->
## Node Icon

![hapa-ltx-node node icon](../../Cards/Node Icon Cards/Media/hapa-ltx-node/card.svg)

Icon card: [hapa-ltx-node Icon Card](../../Cards/Node Icon Cards/Cards/hapa-ltx-node.md)

Icon slug: `hapa-ltx-node`
<!-- HAPA-NODE-ICON:END -->
