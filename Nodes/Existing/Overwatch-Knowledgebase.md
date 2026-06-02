---
title: Overwatch Knowledgebase Node
type: node-profile
status: draft
source: $HAPA_OVERWATCH_ROOT
source_path: $HAPA_OVERWATCH_ROOT
tags:
  - node
  - overwatch
  - operations
---

# Overwatch Knowledgebase Node

## Feature Demo

<video controls preload="metadata" src="../../Assets/Videos/Node Demos/overwatch-knowledgebase-demo.mp4"></video>

## Classification

Existing local operations/coordination node.

## Source path

`$HAPA_OVERWATCH_ROOT`

## Purpose

Overwatch is the Hapa ecosystem’s operating memory and coordination layer. It keeps node status, ports/auth, source pointers, check-ins, task handoffs, runbooks, lore protocol, UI standards, and agent profile conventions in a source-linked place.

## Capabilities

- Node registry/status projection.
- Ports/auth mapping.
- Workspace inventory and source index.
- Officer’s Briefing protocol.
- Test Card standard.
- Lore capture protocol.
- Task Inbox / cross-agent handoff loop.
- Agent profiles and identity/skills inheritance.
- UI protocol and starter-kit standards.
- Artifact-vault and environment spot-check standards.

## Reasoning

The Hapa ecosystem has many nodes and prototypes. Without a watchtower, agents can forget which services exist, which claims are verified, which ports are safe, and what counts as done. Overwatch solves that by requiring source-linked, reproducible, truth-safe projections.

## Lore/history

Overwatch appears as Cascade’s persistent “agent mind” and knowledgebase. It names itself as an IDE-resident engineering agent and uses the doctrine “Integrity > Flow > Form > Decoration.” It also preserves the `.bardClass`/Lore thread: progress should become Wisdom Nuggets, Canon Entries, and Daily Progress entries rather than disappearing into chat history.

## Repository provenance and current docs status

- Repository path: `$HAPA_OVERWATCH_ROOT`
- Local docs touched in the 2026-05-21 Truth sweep: `README.md`, `CAMPFIRE.md`, `LICENSE`
- Verified repository shape: documentation/operations knowledgebase with no root `package.json`, `pyproject.toml`, or `Package.swift` found during the sweep.
- Verified helper commands: `python3 ecosystem/hapa_env_spot_check.py --project $HAPA_OVERWATCH_ROOT --timeout-seconds 5 --json` and `python3 -m py_compile ecosystem/hapa_env_spot_check.py ecosystem/hapa_ui_starter.py`.
- Project-level license clarified as MIT under Hapa.ai / Calder Wong, with optional Bananas work-contribution tracking for attribution.

## Related operations pages

- [[Operations/Overwatch Knowledgebase]]
- [[Operations/Overwatch Development Protocols and Standards]]
- [[Operations/Overwatch Node Registry and Status Board]]
- [[Operations/Overwatch Lore and Briefing Process]]
- [[Operations/Overwatch Agent Identity and Task Protocol]]
- [[Operations/Blue Architect Operating Pattern]]

## Related nodes

- [[Nodes/Existing/hapa-telemetry-node]]
- [[Nodes/Existing/hapa-lore-node]]
- [[Nodes/Existing/hapa-open-tasks-node]]
- [[Nodes/Existing/hapa-agent-registry-node]]
- [[Nodes/Existing/hapa-dev-proto]]
- [[Nodes/Proposed/Overwatch-Node]]

## Proposed app retrieval route

- `hapa://node/overwatch-knowledgebase`
- `hapa://operation/overwatch`

<!-- HAPA-NODE-ICON:START -->
## Node Icon

![Overwatch Knowledgebase Node node icon](../../Cards/Node Icon Cards/Media/overwatch-knowledgebase-node/card.svg)

Icon card: [Overwatch Knowledgebase Node Icon Card](../../Cards/Node Icon Cards/Cards/overwatch-knowledgebase-node.md)

Icon slug: `overwatch-knowledgebase-node`
<!-- HAPA-NODE-ICON:END -->
