---
title: hapa-telemetry-node — Telemetry / Registry
node: hapa-telemetry-node
capability: Telemetry / Registry
capability_slug: telemetry-registry
source_node_page: Nodes/Existing/hapa-telemetry-node.md
status: generated capability scaffold
---

# hapa-telemetry-node — Telemetry / Registry

## Utility

Observability and discovery for nodes/agents: heartbeat, health, metrics, registry, status.

For hapa-telemetry-node, this identifies a specific function other parts of Hapa can depend on. It is useful as a navigation unit because future apps, Phamiliars, and humans can route from a problem to the node that expresses the needed capability.

## Context

Evidence suggests this capability belongs here because of the node name, repository role, documentation anchors, source paths, or related Card topics. Treat this as a curated scaffold, not final canon, until reviewed.

### Evidence from docs / repo scan

- Node scan: README.md (3789 chars). Headings: Hapa Telemetry Node, Features, Quick Start, Install dependencies, Start telemetry node
- README.md: # Hapa Telemetry Node
- README.md: Central monitoring and discovery hub for the Hapa node ecosystem.
- README.md: ## Features
- README.md: - **Auto-Discovery**: Multiple discovery methods (mDNS, port scanning, registry)
- README.md: - **Real-time Monitoring**: Collects telemetry from all nodes every 10 seconds
- README.md: - **Visual Dashboard**: Web UI showing node status, metrics, and relationships

## Canon / Lore

The watchtower: the mesh learns to see itself.

For this node, the lore role should be used as a mnemonic and worldbuilding handle: it explains why the capability matters emotionally/symbolically while the architecture section keeps the implementation grounded.

## Architecture / Location

- Node wiki page: [[Nodes/Existing/hapa-telemetry-node|hapa-telemetry-node]]
- Source/repo location: `$HAPA_TELEMETRY_NODE_ROOT`
- Node type: observability node
- Status: working scaffold
- Capability route: `hapa://capability/telemetry-registry/node/hapa-telemetry-node`
- Wiki path: `Capabilities/By Node/hapa-telemetry-node/telemetry-registry.md`

## Related Hapa Dev Proto Cards

- No representative card hits are attached yet.

## Navigation Notes

- Parent capability: [[Capabilities/Capability Pages/telemetry-registry|Telemetry / Registry]]
- Parent node: [[Nodes/Existing/hapa-telemetry-node|hapa-telemetry-node]]
- Related index: [[Capabilities/Index|Capabilities Index]]
