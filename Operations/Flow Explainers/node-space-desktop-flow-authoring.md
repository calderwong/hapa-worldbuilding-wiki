---
title: Node Space Desktop Flow Authoring
type: hapa-flow-explainer
status: draft
created: 2026-05-25T04:03:53.875Z
source: Hapa Node Space Desktop
flow_id: node-space-desktop-flow-authoring
related:
  - "[[Operations/Hapa Production Run Protocol]]"
  - "[[Nodes/Node Graph v2]]"
---

# Node Space Desktop Flow Authoring

## Objective

Use Node Space Desktop to turn a newly discovered multi-node process into a wiki protocol, animated scenario sidecar, flow card, and future content-production brief.

## Teaching Goal

Show how a multi-node Hapa process moves responsibility across UI, API, CLI, and Data layers.

## Nodes

- hapa-node-space
- Worldbuilding Wiki
- Atlas
- hapa-lance-node
- hapa-telemetry-node

## Route Script

1. `hapa-node-space -> world-building-wiki [DATA]`: Desktop form writes the protocol page with route, narration, card hooks, and record rules.
2. `hapa-node-space -> hapa-atlas [DATA]`: JSON sidecar gives Atlas a durable machine-readable flow record to inventory later.
3. `world-building-wiki -> hapa-lance-node [DATA]`: Approved protocol text becomes retrieval context for future agents and operators.
4. `hapa-node-space -> hapa-telemetry-node [API]`: Desktop bridge checks local endpoints and reports which nodes can support the flow.
5. `hapa-lance-node -> hapa-node-space [DATA]`: Retrieved context can return to Node Space as a richer scenario or content-production brief.

## Blue Architect Explainer

I begin inside Node Space Desktop because the graph is where the operator can see the fleet as a working shape. A new process should not stay trapped in a chat message or one node README; it should become a route the system can replay, narrate, and teach.

The desktop bridge writes the explanation into the wiki and a JSON sidecar at the same time. That pairing matters: the wiki keeps the human-readable protocol, while the sidecar lets Node Space, Atlas, and future content tools treat the flow as structured production material.

Once the record exists, Lance can index the protocol, Telemetry can report whether the route is runnable, and Node Space can turn the same process into animation, TTS, thumbnails, and game-card mechanics. This is how Hapa makes workflows playable instead of merely documented.

## Flow Card

- Verb: AUTHOR
- Type: Protocol Skill
- Rank: Draft
- Grade: B
- Effect: Trace the route, reveal each handoff, and create a protocol record for reuse.
- Risk: Missing ownership or stale node state can make the route hard to reproduce.

## Card Hooks

Author Flow creates a saved protocol route. Explainer Sync adds TTS-ready narration. Sidecar Record lets Atlas and Node Space reuse the flow as production material.

## Production Brief

Use the flow sidecar to generate an action image, a short TTS narration, a Flow Card, and a Node Space cinematic scenario for teaching operators how to author future Hapa protocols.

## Record Rule

Write durable state to the owning source-of-truth node, keep provenance in the wiki, and add retrieval/update hooks to Atlas or Lance when applicable.
