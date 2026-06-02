---
title: Hapa Flow Explainer Protocol
type: protocol
status: active
created: 2026-05-24
source: $HAPA_FRONT_DOOR_ROOT/docs/MAKE_FLOW_AND_EXPLAINER_PROTOCOL.md
related:
  - "[[Operations/Hapa Production Run Protocol]]"
  - "[[Nodes/Node Graph v2]]"
  - "[[Development/Hapa Dev Proto Documentation Index]]"
---

# Hapa Flow Explainer Protocol

This protocol turns any multi-node Hapa action into a teachable route, a Node Space animation script, a Flow Card, and a future TTS/content-production artifact.

## Use

Use it when a workflow crosses two or more nodes and should become part of the Hapa protocols library. The flow should name its action verb, objective, nodes, route steps, Blue Architect narration, card hooks, failure modes, and record rule.

## Records

Node Space Desktop writes new flow explainers to:

- `Operations/Flow Explainers/` in this wiki.
- `site/generated/protocol-flows/` in `$HAPA_FRONT_DOOR_ROOT`.
- `docs/PROCESS_FLOW_EXPLAINER_REGISTRY.md` in `$HAPA_FRONT_DOOR_ROOT`.

## Standard

Every route beat should use:

`source -> target [UI|API|CLI|DATA]: what moves and why`

Every beat should have TTS-ready narration that explains what the step does, why it exists, and how the player/operator should think strategically about it.
