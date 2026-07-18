---
title: Hapa Krea 2 Identity Node
node_id: hapa-krea2-identity-node
status: measured local prototype; human identity-quality gate open
updated: 2026-07-18
node_type: specialized identity-preserving image-edit node
local_root: $HAPA_KREA2_IDENTITY_ROOT
default_port: 8774
auth: automatic bounded literal-loopback browser session; bearer for API/CLI and node clients
kanban: hapa-app-hapa-krea2-identity-node
---

# Hapa Krea 2 Identity Node

Hapa Krea 2 Identity Node is a single-purpose local image editor for applying
consent-cleared identity references to a scene/source image. It runs Krea 2 and
the `conradlocke/krea2-identity-edit` adapter through a Hapa-owned Apple MLX
integration without ComfyUI, keeps one serialized GPU worker warm on the Mac
Studio, and returns content-addressed artifacts and provenance to the requesting
Hapa app.

## Truth map

### Verified implementation

- The node has a standalone Git repository, public health, authenticated
  capabilities and job routes, a focused browser UI, JSON CLI, Media Hub
  adapter, durable asynchronous tasks, cancellation/recovery, and private
  content-addressed artifacts.
- The first-party literal-loopback UI establishes a bounded,
  browser-unreadable session automatically. Browser requests do not receive or
  persist the bearer used by API/CLI and trusted node clients.
- The measured Mac Studio profile uses Apple MLX, one serialized GPU job, a
  warm worker, profile-aware 384/768 grounding, and explicit memory-pressure,
  idle-unload, and recovery behavior.
- Synthetic identity-edit evidence and repeatable benchmark receipts exist.
  They do not establish real human likeness quality or release readiness.

### Human and policy gates

- Real human identity quality remains an explicit review gate on the node's
  Kanban board.
- Job acceptance requires both the operator's local Krea license attestation
  and the request-v2 identity-use assertion. The node does not infer consent,
  authority, commercial eligibility, or company revenue.
- Generated output records `identity_truth: false`; it is an edit artifact, not
  proof of a person's identity or endorsement.

### Ownership boundary

- Hapa owns the local service, MLX integration, request/lineage contracts,
  worker lifecycle, safety gates, UI/API/CLI, and ecosystem adapters.
- Krea retains the Krea 2 model, architecture, and upstream capability claims.
- `conradlocke/krea2-identity-edit` retains the adapter weights.
- The separately attributed ComfyUI reference implementation informed the
  identity-conditioning port; ComfyUI is not present in the runtime path.

## Source truth and custody

- Owning repository and runtime truth: `$HAPA_KREA2_IDENTITY_ROOT`.
- Build coordination: `hapa-app-hapa-krea2-identity-node`.
- Front-door discovery: `$HAPA_FRONT_DOOR_ROOT/docs/NODE_MAP.md` and Node
  Space's `nodes` / `services` surfaces.
- Runtime inputs, outputs, bearer authority, model weights, license
  attestation, and private lineage remain outside this Wiki.
- Build Week app integration uses a same-origin server adapter; source image
  and subject identity remain visually and semantically distinct.

## Surfaces

- Focused UI: `http://127.0.0.1:8774/`
- Public health: `GET http://127.0.0.1:8774/health`
- Authenticated capabilities: `GET http://127.0.0.1:8774/capabilities`
- Authenticated edit/task/assets API: `/v1/*`
- Media Hub mode: `krea2-identity-edit`
- JSON CLI: `hapa-krea2`
- Operator launch: `cd $HAPA_KREA2_IDENTITY_ROOT && uv run hapa-krea2-node --preload`

The front door records this as operator-launched. A stopped health probe means
installed/offline, not missing or failed, and does not auto-load model weights.

## Capability routes

- [[Capabilities/By Node/hapa-krea2-identity-node/local-inference-compute|Local Inference / Compute]]

## Related nodes and flows

- `hapa-mlx-station` / Hapa Media Hub discovers and routes the distinct mode.
- `hapa-tarot-stargate-reference` consumes the request-v2 contract for the
  Codex Build Week 3D image-edit proposal workspace.
- `hapa-trellis` may consume an accepted image artifact in a later image-to-3D
  flow; accepting a Krea candidate never mutates an existing 3D asset.
- The cross-node Flow Explainer and final node registration remain
  dependency-gated board work rather than a completed claim on this page.
