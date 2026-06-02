---
title: hapa-agent-registry-node — Telemetry / Registry
node: hapa-agent-registry-node
capability: Telemetry / Registry
capability_slug: telemetry-registry
source_node_page: Nodes/Existing/hapa-agent-registry-node.md
status: generated capability scaffold
---

# hapa-agent-registry-node — Telemetry / Registry

## Utility

Observability and discovery for nodes/agents: heartbeat, health, metrics, registry, status.

For hapa-agent-registry-node, this identifies a specific function other parts of Hapa can depend on. It is useful as a navigation unit because future apps, Phamiliars, and humans can route from a problem to the node that expresses the needed capability.

## Context

Evidence suggests this capability belongs here because of the node name, repository role, documentation anchors, source paths, or related Card topics. Treat this as a curated scaffold, not final canon, until reviewed.

### Evidence from docs / repo scan

- Node scan: README.md (3878 chars). Headings: Hapa Agent Registry Node, Overview, Features, Requirements, Installation
- README.md: # Hapa Agent Registry Node
- README.md: Distributed agent registration and discovery service for the Hapa ecosystem, built on Node.js with Hypercore for event sourcing and SQLite for projections.
- README.md: ## Overview
- README.md: The Agent Registry provides:
- README.md: - **Service Discovery**: Find agents by capability or type
- README.md: ## Features

## Canon / Lore

The watchtower: the mesh learns to see itself.

For this node, the lore role should be used as a mnemonic and worldbuilding handle: it explains why the capability matters emotionally/symbolically while the architecture section keeps the implementation grounded.

## Architecture / Location

- Node wiki page: [[Nodes/Existing/hapa-agent-registry-node|hapa-agent-registry-node]]
- Source/repo location: `$HAPA_FRONT_DOOR_ROOT-agent-registry-node`
- Node type: registry / discovery node
- Status: working scaffold
- Capability route: `hapa://capability/telemetry-registry/node/hapa-agent-registry-node`
- Wiki path: `Capabilities/By Node/hapa-agent-registry-node/telemetry-registry.md`

## Related Hapa Dev Proto Cards

- No representative card hits are attached yet.

## Navigation Notes

- Parent capability: [[Capabilities/Capability Pages/telemetry-registry|Telemetry / Registry]]
- Parent node: [[Nodes/Existing/hapa-agent-registry-node|hapa-agent-registry-node]]
- Related index: [[Capabilities/Index|Capabilities Index]]
