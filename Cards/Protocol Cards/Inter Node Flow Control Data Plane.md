---
title: Inter Node Flow Control Data Plane
type: protocol-card
status: active
card_id: protocol-card-inter-node-flow-control-data-plane
protocol_family: Hapa Protocol Standards
tags:
  - protocol-card
  - inter-node
  - control-plane
  - data-plane
related:
  - "[[Operations/Hapa Protocol Standards]]"
---

# Inter Node Flow Control Data Plane

## Card Text

Nodes interoperate through identity, capabilities, routes, jobs, artifacts, and durable records. Each cross-node flow names source, target, layer, and record owner.

## Card Mechanics

- Verb: ROUTE
- Type: Inter-Node Flow
- Rank: Rare
- Grade: A-
- Effect: Makes a cross-node habit explainable, testable, and replayable.
- Risk: Implicit integrations become unowned failure paths.
- Stats: impact 8, reliability 8, complexity 7, cost 5, speed 6, teaching 8

## Record Rule

Flow Explainers and generated JSON sidecars preserve route beats. Owning nodes preserve runtime state and tests.
