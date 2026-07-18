---
title: Hapa Krea 2 Identity Node — Local Inference / Compute
node: hapa-krea2-identity-node
capability: Local Inference / Compute
capability_slug: local-inference-compute
source_node_page: Nodes/Existing/hapa-krea2-identity-node.md
status: measured local prototype; human identity-quality gate open
---

# Hapa Krea 2 Identity Node — Local Inference / Compute

## Utility

Runs one narrow, consent-aware Krea 2 identity-edit workload locally on Apple
Silicon and returns an addressable artifact to a Hapa caller.

For this node, local inference is intentionally constrained: one serialized GPU
worker, versioned presets, profile-aware model residency, bounded uploads, and
an asynchronous request/result contract shared by UI, API, CLI, Media Hub, and
the Build Week server adapter.

## Verified capability evidence

- Owning manifest: `$HAPA_KREA2_IDENTITY_ROOT/hapa-node.json`
- Runtime: Apple MLX, no ComfyUI, one GPU inference job at a time.
- Service: public `/health`; protected `/capabilities` and `/v1/*` on literal
  loopback port `8774`.
- Lifecycle: preload/warm, same-profile reuse, deliberate profile switch,
  idle/memory-pressure unload, cancellation, and durable task recovery.
- Evidence: synthetic identity-edit review and Mac Studio benchmark receipts
  are recorded in the owning repo.
- Open gate: real human identity quality and release readiness are not yet
  verified.

## Architecture / location

- Node wiki page: [[Nodes/Existing/hapa-krea2-identity-node|Hapa Krea 2 Identity Node]]
- Source/repo location: `$HAPA_KREA2_IDENTITY_ROOT`
- Node type: specialized identity-preserving image-edit node
- Status: measured local prototype / human quality gate open
- Capability route: `hapa://capability/local-inference-compute/node/hapa-krea2-identity-node`
- Wiki path: `Capabilities/By Node/hapa-krea2-identity-node/local-inference-compute.md`

## Record ownership and subscribers

- The node owns edit requests, durable task state, private input/output assets,
  lineage, and its safety/license decisions.
- Hapa Media Hub may submit and retrieve via the node's authenticated adapter;
  it does not take model or lineage custody.
- The Build Week app owns its append-only proposal/accept/reject session and
  keeps bearer authority in its same-origin server adapter.
- A later 3D consumer receives only the accepted artifact/provenance handoff;
  it does not rewrite the original source image or Krea task history.

## Navigation notes

- Parent capability: [[Capabilities/Capability Pages/local-inference-compute|Local Inference / Compute]]
- Parent node: [[Nodes/Existing/hapa-krea2-identity-node|Hapa Krea 2 Identity Node]]
- Related index: [[Capabilities/Index|Capabilities Index]]
