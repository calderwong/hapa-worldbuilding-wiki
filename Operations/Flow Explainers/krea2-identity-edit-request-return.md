---
title: Krea 2 Identity Edit Request and Return
type: hapa-flow-explainer
status: verified_local_prototype
created: 2026-07-19T00:54:10.695Z
source: Hapa Node Space Desktop
flow_id: krea2-identity-edit-request-return
related:
  - "[[Operations/Hapa Production Run Protocol]]"
  - "[[Nodes/Node Graph v2]]"
---

# Krea 2 Identity Edit Request and Return

## Objective

Route a consent-cleared Card image through the local no-ComfyUI Krea 2 identity node and return a provisional AI-generated artifact to the requesting 3D Hapa app.

## Teaching Goal

Show that a local identity edit is a governed request-and-return transaction: consent first, one durable task, one MLX worker, a filtered immutable artifact, an explicit provisional review, and separate health and knowledge projections.

## Nodes

- hapa-tarot-stargate-reference
- hapa-krea2-identity-node
- hapa-media-hub
- durable-identity-edit-queue
- apple-mlx-worker
- content-addressed-artifact-store
- 3d-card-consumer
- hapa-telemetry-node
- hapa-overwatch-kanban
- hapa-quest-keeper
- Hapa Worldbuilding Wiki
- Hapa Second Brain
- Node Space

## Route Script

1. `hapa-tarot-stargate-reference -> hapa-krea2-identity-node [API]`: Record consent, upload source and optional subject assets, and submit request v2 with Hapa Card context.
2. `hapa-media-hub -> hapa-krea2-identity-node [API]`: Optionally discover and route only the distinct krea2-identity-edit capability.
3. `hapa-krea2-identity-node -> durable-identity-edit-queue [DATA]`: Validate license, identity-use policy, preset, idempotency, and persist one serialized job.
4. `durable-identity-edit-queue -> apple-mlx-worker [DATA]`: Claim the task and run the pinned Krea 2 plus identity LoRA path on one owning GPU thread.
5. `apple-mlx-worker -> content-addressed-artifact-store [DATA]`: Filter the output and persist image digest, revisions, timings, and identity_truth false.
6. `content-addressed-artifact-store -> hapa-tarot-stargate-reference [API]`: Return progress, immutable artifact metadata, provenance, and the candidate Card route.
7. `hapa-tarot-stargate-reference -> 3d-card-consumer [UI]`: Preview the AI-generated proposal on the selected 3D Card while preserving source media.
8. `hapa-krea2-identity-node -> hapa-telemetry-node [DATA]`: Expose live health, readiness, queue, model phase, and bounded timing observations.
9. `hapa-overwatch-kanban -> hapa-quest-keeper [DATA]`: Preserve task evidence and project status as an append-only audit projection.
10. `world-building-wiki -> hapa-second-brain [DATA]`: Publish reviewed flow language and provenance for retrieval without taking runtime authority.
11. `node-space -> hapa-krea2-identity-node [API]`: Probe live health before presenting the prototype as online.

## Blue Architect Explainer

The requesting 3D app never talks directly to model files. It records the Card revision and consent event, sends a versioned request to the local node, and receives a task identifier it can safely poll. The node owns policy validation and persists the request before any GPU work begins.

One Apple MLX worker owns the model lifecycle and processes jobs serially. A result cannot leave the worker until the required output filter has run and the artifact store has sealed the image, model lineage, timings, and identity_truth false. The app receives only content-addressed metadata and presents the returned image as an AI-generated candidate beside the preserved original.

Runtime truth and knowledge truth stay separate. Telemetry reports only live probes and bounded observations; Overwatch and Quest Keeper retain append-only implementation evidence; the wiki and Second Brain teach and retrieve the reviewed flow without becoming model or task authority. Node Space may label the node online only after a live health probe succeeds.

## Beat Narration

### 1. Request and consent

The requesting 3D app records the selected Card revision, Formation, session, and consent event before it transmits any source media. It uploads bounded images and sends only content-addressed references in the edit request.

The app receives a durable task ID instead of waiting on generation. It never receives the node bearer, model paths, or runtime database.

### 2. Optional Media Hub route

Hapa Media Hub is an optional ecosystem router, not the model owner. It discovers the node through the capability route and forwards only the versioned `krea2-identity-edit` mode.

The Build Week app may use its same-origin adapter directly, while other Hapa callers can use the Media Hub route without redefining this specialized node as the older `krea-dev` provider.

### 3. Policy and durable queue

The application core validates the operator license attestation and the request's consent, prohibited-use, disclosure, preset, reference-order, and idempotency fields. Failure stops before queueing.

A valid request becomes one durable SQLite task. This gives every UI, API, and CLI caller the same recovery and no-double-submit behavior.

### 4. One owning MLX worker

One worker claims one job at a time and reports monotonic conditioning, denoising, filtering, and saving stages. The serialized route matches the measured Mac Studio profile.

Model preload, inference, lifecycle controls, and unload stay on this worker thread because MLX Metal stream ownership is thread-local. A worker or model failure remains attached to the task.

### 5. Filter and seal

The worker cannot publish an output until the pinned safety classifier has run. A successful image is normalized into the private content-addressed store beneath the runtime root.

The result seals model, adapter, and renderer revisions, seed, timings, safety count, source and output digests, AI-generation disclosure, and `identity_truth: false`.

### 6. Return to the requesting app

The app polls the original task ID until it receives terminal status and immutable artifact metadata. Ambiguous transport failures are resolved by polling, not automatic resubmission.

The Hapa context returns the candidate Card ID, source Card revision, Formation digest, Gate, session, and consent link so the app can append the result to the correct local story.

### 7. Preview without overwrite

The 3D surface renders ORIGINAL PRESERVED and PROPOSAL AI GENERATED as separate views. The source Card and its media digest are never overwritten by preview.

Accept and reject are append-only human review events. The Build Week candidate remains provisional and cannot silently become identity truth or a minted record.

### 8. Live telemetry

Telemetry may observe the secret-free health route and bounded capability state. It can report process reachability, worker liveness, model phase, and measured task timings without reading private media.

An observation is time-bound and does not become launch authority. Offline or stale probes stay offline or unknown rather than being promoted by registry metadata.

### 9. Build Week audit projection

Overwatch owns the Build Week task record, dependencies, review decisions, and proof links. Its history is append-only and does not replace repository commits or runtime receipts.

Quest Keeper projects that evidence for ecosystem visibility and routes operators back to the canonical board. It does not rewrite task truth or infer completion from a generated image.

### 10. Canon and retrieval

The wiki owns the reviewed canonical explanation, attribution, limitations, and record rule for this flow. It teaches the capability without storing private identity media or bearer authority.

Second Brain indexes the reviewed explanation and its provenance for retrieval and later sharpening. It remains a projection and cannot declare the node online or mutate tasks.

### 11. Node Space live probe

Node Space uses the generated sidecar to animate the route and teach node ownership. Static registration makes the prototype discoverable but never proves that its process or model is ready.

An online badge requires a current successful loopback health probe. A failed, missing, or stale probe renders the node offline or unknown while leaving the documented capability discoverable.

## Flow Card

- Verb: EDIT
- Type: Local Media Capability
- Rank: Rare
- Grade: A
- Effect: Submit one governed edit, animate durable progress, and return an immutable proposal to the same 3D context without changing the source.
- Risk: Consent, license, filter, model-thread ownership, or live-health failure must stop the route; even successful output can drift and remains provisional.

## Card Hooks

Action image: a red robot Card crosses a cyan local-node gate and returns with a second luminous proposal skin while the original remains anchored. TTS hook: consent, queue, one worker, filter, return, review. Future play: use EDIT to attach a provisional local-media result to an existing Formation without minting it.

## Production Brief

Animate the eleven handoffs as distinct UI/API/DATA beats. Keep bearer tokens, model paths, private source media, and runtime databases off-screen. Show ORIGINAL PRESERVED and PROPOSAL AI GENERATED together, then end on the provisional human-review gate and the live-probe-only online badge.

## Record Rule

The node runtime owns tasks, private media, model state, and result provenance. The requesting app owns session, Formation, Card-return, and human-review events. Overwatch owns Build Week coordination evidence; Quest Keeper owns its audit projection. Telemetry owns live health observations only. The wiki owns reviewed canonical flow language, Node Space owns the generated sidecar and animation, and Second Brain owns retrieval projections without mutation authority.

## Verification Evidence

- Provider revision: `16307457e847d290122dd14f64c067da6b3ec4ae`
- Live task: `kidtask_41bada0f9e4b45be9f735e05c6a3b749`
- Receipt: `/Users/calderwong/Documents/Codex/2026-07-18/can-2/outputs/krea2-live-build-week-receipt.json`
- Online policy: registration is `verified_local_prototype`; online requires a current successful `http://127.0.0.1:8774/health` probe.
