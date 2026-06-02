---
title: Overwatch Node Registry and Status Board
type: operations-note
status: draft
source: $HAPA_OVERWATCH_ROOT
tags:
  - nodes
  - registry
  - status
---

# Overwatch Node Registry and Status Board

Overwatch keeps the Hapa node ecosystem honest through several projection docs:

- `STATUS_BOARD.md`: operator glance view.
- `PORTS_AND_AUTH.md`: port and token/auth map.
- `WORKSPACE_INVENTORY.md`: repository/project inventory.
- `SOURCE_INDEX.md`: authoritative source pointers.
- `nodes/*.md`: node-specific runbooks.

## Status semantics

The status board defines statuses as:

- VERIFIED: recently validated with a reproducible check.
- UNVERIFIED: expected to work but not recently validated.
- PROTOTYPE: artifact/prototype exists but not operationalized.
- ARCHIVE: retained for reference.

Qualifiers include health-only validation, authed capabilities validation, smoke-test, and self-test. This matters because Hapa has many working prototypes; Overwatch prevents prototypes from being mistaken for operational truth.

## Node docs found

- `nodes/MAC_CONSUL_NODE_PROTO.md` — Node — Mac (Consul Node Proto)
- `nodes/MAC_CYMATICA_VISION.md` — Project — Mac (Cymatica Vision)
- `nodes/MAC_HAPA_AGENT_REGISTRY_NODE.md` — Hapa Agent Registry Node — Agent Onboarding (UI + API + CLI)
- `nodes/MAC_HAPA_ANVIL_NODE.md` — Hapa Anvil Node — Card Standardization / Forge (UI + API + CLI)
- `nodes/MAC_HAPA_AVATAR_NODE.md` — Node — Mac “Hapa Avatar Node” (Avatar Lineage Expansion via Z-Image)
- `nodes/MAC_HAPA_CRYPTO_NODE.md` — Hapa Crypto Node — Swift-Native Cryptography Service
- `nodes/MAC_HAPA_CULTIVATION_SUITE.md` — Node — Mac (Pulse Node Proto Dev / Hapa Cultivation Suite)
- `nodes/MAC_HAPA_JANUS_WORLD_NODE.md` — Hapa Janus World Node — World Truth Kernel (UI + API + CLI)
- `nodes/MAC_HAPA_KEYS_NODE.md` — Hapa Keys Node — Local Key Vault (UI + API + CLI)
- `nodes/MAC_HAPA_LLADA_NODE.md` — Node — Mac (Hapa LLaDA Node)
- `nodes/MAC_HAPA_LORE_NODE.md` — Hapa Lore Node — The Bardic Record
- `nodes/MAC_HAPA_LUMINASTEM_STATION.md` — Prototype — Mac (Hapa LuminaStem Station)
- `nodes/MAC_HAPA_MEDIA_HUB.md` — Service — Mac “Silicon Nexus” (Hapa Media Hub)
- `nodes/MAC_HAPA_MEDIA_NODE.md` — Node — Mac “Silicon Nexus” (Hapa Media Node)
- `nodes/MAC_HAPA_OPEN_TASKS_NODE.md` — Hapa Open Tasks Node — Task Truth (UI + API + CLI)
- `nodes/MAC_HAPA_TELEMETRY_NODE.md` — Hapa Telemetry Node — Mac Studio (Silicon Nexus)
- `nodes/WINDOWS_HAPA_AG.md` — Node — Windows “Red” (Hapa AG)

## Canonical graduation rule

A node should graduate only when it has:

1. Source path.
2. Declared role/capabilities.
3. Port/auth boundary.
4. Health/capabilities/test command.
5. Last validated date or explicit `UNVERIFIED`.
6. Source-linked runbook.

## Wiki integration

These Overwatch node docs should be cross-linked into:

- [[Nodes/Index]]
- [[Capabilities/Index]]
- [[Development/Repository State Matrix]]
- [[Operations/Overwatch Development Protocols and Standards]]

## Source anchors

- `$HAPA_OVERWATCH_ROOT/ecosystem/STATUS_BOARD.md`
- `$HAPA_OVERWATCH_ROOT/ecosystem/PORTS_AND_AUTH.md`
- `$HAPA_OVERWATCH_ROOT/ecosystem/WORKSPACE_INVENTORY.md`
- `$HAPA_OVERWATCH_ROOT/sources/SOURCE_INDEX.md`
- `$HAPA_OVERWATCH_ROOT/nodes/`
