---
title: Brochure Node Embedded Flow Scripting
type: hapa-flow-explainer
status: draft
created: 2026-05-26T03:53:49.554Z
source: Hapa Brochure Node Embedded Node Space
flow_id: brochure-node-embedded-flow-scripting
related:
  - "[[Operations/Hapa Production Run Protocol]]"
  - "[[Nodes/Node Graph v2]]"
---

# Brochure Node Embedded Flow Scripting

## Objective

Let the brochure node use the imported 3D Node Space flow authoring dialog to create durable Hapa protocol records from inside the Electron wrapper.

## Teaching Goal

Show how a multi-node Hapa process moves responsibility across UI, API, CLI, and Data layers.

## Nodes

- hapa-brochure-node
- hapa-node-space
- world-building-wiki
- hapa-lance-node
- hapa-atlas

## Route Script

1. `hapa-brochure-node -> hapa-node-space [UI]`: The brochure embeds the real 3D Node Space viewer and exposes its flow authoring controls.
2. `hapa-node-space -> hapa-brochure-node [API]`: The iframe sends bridge requests to the parent Electron shell for context, local service checks, and flow saves.
3. `hapa-brochure-node -> world-building-wiki [DATA]`: Saved scripts become markdown protocol pages under Operations/Flow Explainers.
4. `hapa-brochure-node -> hapa-atlas [DATA]`: The same script is saved as a machine-readable protocol-flow JSON sidecar for later inventory.
5. `world-building-wiki -> hapa-lance-node [DATA]`: Approved protocol text becomes retrieval context for future agents and operators.

## Blue Architect Explainer

Step 1 makes the brochure more than a preview. It carries the actual Node Space authoring surface, so an operator can see the graph, choose a process, and open the flow script without leaving the launcher.

Step 2 keeps the iframe local-first and bounded. The viewer asks the brochure shell for desktop privileges through a small message bridge; the parent decides what methods are allowed, then returns context or save results.

Steps 3 through 5 preserve the output in both human and machine forms. The wiki gets the readable protocol page, the embedded viewer gets a JSON sidecar it can animate, and Lance can later index the approved text for retrieval.

## Flow Card

- Verb: SCRIPT
- Type: Protocol Skill
- Rank: Draft
- Grade: B
- Effect: Trace the route, reveal each handoff, and create a protocol record for reuse.
- Risk: Missing ownership or stale node state can make the route hard to reproduce.

## Card Hooks

Effect: Turn a selected Node Space process into a durable protocol record from inside the brochure node.
Risk: If the bridge is stale or the route script has missing nodes, the saved flow may be hard to replay until reviewed.

## Production Brief

Use this as the reference flow for testing embedded flow authoring, action-image generation, TTS narration, and future process-card creation.

## Record Rule

Write durable state to the owning source-of-truth node, keep provenance in the wiki, and add retrieval/update hooks to Atlas or Lance when applicable.
