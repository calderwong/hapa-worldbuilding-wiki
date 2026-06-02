---
title: hapa-llada-node
type: local inference node
status: working scaffold
source_path: "$HAPA_FRONT_DOOR_ROOT-llada-node"
scanned_at: 2026-05-18T19:13:42
tags: [llada, node, hapa, sovereign, name, card, thor]
---

# hapa-llada-node

## Repository Documentation Sweep — 2026-05-21

- Source repository: `$HAPA_FRONT_DOOR_ROOT-llada-node`
- Display name: Hapa LLaDA Node
- Verified role: Python/FastAPI local inference node for LLaDA 2.0 on Apple Silicon MLX, with static web UI, CLI lifecycle commands, health/capabilities/completion endpoints, and token-gated programmatic surfaces.
- Inferred Hapa role: Local Compute / Inference node for sovereign text generation usable by [[Canon/Phamiliars|Phamiliars]], Overwatch-style node checks, and future node routers.
- Current defaults from repository files: host `127.0.0.1`, port `8085`, model `mlx-community/LLaDA2.0-mini-4bit`, token from `HAPA_LLADA_NODE_TOKEN` or generated `.node_token`.
- Documentation changes made in repo: expanded `README.md`, created `CAMPFIRE.md`, added project-level `LICENSE` under MIT for Hapa.ai / Calder Wong, added `.gitignore`, and documented the optional Bananas work-contribution attribution path.
- Verification note: runtime status should be checked per machine/session; the docs distinguish repository facts from live smoke-test claims.

## Feature Demo

<video controls preload="metadata" src="../../Assets/Videos/Node Demos/hapa-llada-node-demo.mp4"></video>

## Node Classification

- Type: local inference node
- Status: working scaffold
- Source path: `$HAPA_FRONT_DOOR_ROOT-llada-node`
- Markers: README.md, README.MD
- Code files counted: 28
- Markdown docs sampled: 4

## Purpose / Reasoning

**Sovereign MLX Inference Node for LLaDA 2.0** This node runs the LLaDA 2.0 (Large Language Diffusion Assistant) model on Apple Silicon using the MLX framework. It includes a modern web interface.

This node belongs in the Hapa wiki as a distinct capability surface: it either implements a Hapa service, records design/lore for a future service, or provides supporting tooling/infrastructure for the broader local-first Hapa ecosystem.

## Capabilities Observed

- **Sovereign MLX Inference Node for LLaDA 2.0**
- - **Tokens:** Treated as passwords. If `HAPA_LLADA_NODE_TOKEN` is not set, a random one is generated and saved to `.node_token`.
- - `HAPA_LLADA_NODE_TOKEN`: Bearer token for authenticated endpoints (recommended to set; if not set, one is generated and written to `.node_token`)
- 2. **Interface:** Expose via FastAPI to integrate with the Hapa ecosystem.
- - The node generates a token if `HAPA_LLADA_NODE_TOKEN` is not set.
- - The generated token is persisted to `.node_token`.
- The API expects a raw `prompt` string; the UI/CLI apply the LLaDA chat template on the client side. If your prompt already contains `<role>`, the CLI will not re-template it.
- Create a standalone, high-performance node for the Mac Studio to run the LLaDA 2.0 diffusion model using MLX, exposing it via a local API.
- * **Task:** Verify `mlx_lm` compatibility with LLaDA's diffusion architecture.
- * *Correction Loop:* If standard `mlx_lm.generate` fails, implementation of the specific LLaDA sampler will be required (referencing `mlx-examples` or model card code).

## Lore / History Signals

- **Sovereign MLX Inference Node for LLaDA 2.0**
- - **Sovereign UI:** Beautiful, dark-mode web interface included.
- Authenticated (set `HAPA_LLADA_NODE_TOKEN` and send `Authorization: Bearer <token>`):
- **Model Architecture:** LLaDA 2.0 (Large Language Diffusion with mAsking)
- * **Sovereign:** Runs entirely locally/offline.
- - **Sovereign:** Local-first, no external dependencies after download.
- * **Task:** Verify `mlx_lm` compatibility with LLaDA's diffusion architecture.
- * *Correction Loop:* If standard `mlx_lm.generate` fails, implementation of the specific LLaDA sampler will be required (referencing `mlx-examples` or model card code).

## Subnodes / Internal Surfaces

- [[Nodes/Existing/hapa-llada-node#artifacts|artifacts]] — 0 md, 1 code files
- [[Nodes/Existing/hapa-llada-node#docs|docs]] — 1 md, 0 code files
- [[Nodes/Existing/hapa-llada-node#models|models]] — 1 md, 7 code files
- [[Nodes/Existing/hapa-llada-node#scripts|scripts]] — 0 md, 3 code files
- [[Nodes/Existing/hapa-llada-node#src|src]] — 0 md, 6 code files
- [[Nodes/Existing/hapa-llada-node#static|static]] — 0 md, 3 code files

## Documentation Anchors

- README.md (2251 chars). Headings: Hapa LLaDA Node, Quick Start, Features, Security, Configuration
- models/LLaDA2.0-mini-4bit/README.md (887 chars). Headings: mlx-community/LLaDA2.0-mini-4bit, Use with mlx
- docs/research/Running LLaDA 2.0 on Mac Studio.md (2716 chars). Headings: Running LLaDA 2.0 on Mac Studio, Overview, Requirements, Availability, Implementation Strategy
- implementation_plan.md (2232 chars). Headings: Hapa LLaDA Node Implementation Plan, Objective, Philosophy, Steps, Phase 1: Foundation & "Deep Truth" Verification

## Wiki Links

- [[Cards/Index of Cards|Cards]]

## Notes for Future Expansion

- Promote stable contracts, endpoints, schemas, and runtime ports into a formal node spec.
- Split mythopoetic lore from implementation facts when a page starts mixing both.
- Add relations to Cards, Phamiliars, Names, and Tasks once this node produces or consumes them.

<!-- NODE_CONTEXT_EXPANSION_V2 -->
## Context Expansion v2

- Inferred node layer: Local Compute / Inference
- Primary wiki role: bridge implementation evidence, lore rationale, and app-facing retrieval into one navigable node profile.
- Card evidence hits: 10 Hapa Dev Proto cards matched by node/topic keywords.

### Why this node matters

This node should be read in three simultaneous registers:

1. Product capability: what the repository or proposed component can do for Hapa users and agents.
2. Protocol logic: what problem-solution loop it stabilizes inside the Hapa operating system.
3. Lore/canon surface: what symbolic role it plays in the worldbuilding layer, so Phamiliars and future app interfaces have a memorable reason to exist.

### App/navigation hooks

- Stable page slug: `Nodes/Existing/hapa-llada-node`
- Suggested node key: `hapa-llada-node`
- Link this node from related Cards when a card captures operating wisdom, test-run history, or retrieval instructions.

### High-signal related cards

- [[Cards/Hapa Dev Proto Cards/Cards/llada-node-operational-standardisation-card-1767694798179-fbd3fz|LLaDA Node Operational Standardisation]] — Hapa Protocol, Agent Operations / Overwatch, Governance / Axioms · `card-1767694798179-fbd3fz`
- [[Cards/Hapa Dev Proto Cards/Cards/llada-node-runtime-validation-card-1767694798354-27ftw1|LLaDA Node Runtime Validation]] — Hapa Protocol, Interface / Spaceship, Wormhole · `card-1767694798354-27ftw1`
- [[Cards/Hapa Dev Proto Cards/Cards/llada-node-operational-blueprint-card-1767694798416-e6wbfd|LLaDA Node Operational Blueprint]] — Hapa Protocol, Agent Operations / Overwatch, Phamiliars / Companions · `card-1767694798416-e6wbfd`
- [[Cards/Hapa Dev Proto Cards/Cards/llada-output-coherence-anomaly-card-1767694798476-c7j1y9|LLaDA Output Coherence Anomaly]] — Hapa Protocol, Interface / Spaceship, Wormhole · `card-1767694798476-c7j1y9`
- [[Cards/Hapa Dev Proto Cards/Cards/llada2-core-hypothesis-verification-card-1767694798928-fn2bee|LLaDA2 Core Hypothesis Verification]] — Trust / Keys / Crypto, Cymatica / Media Generation, Hapa Protocol · `card-1767694798928-fn2bee`
- [[Cards/Hapa Dev Proto Cards/Cards/llada-node-foundry-card-1767694823900-cncz8l|LLaDA Node Foundry]] — Trust / Keys / Crypto, Hapa Protocol, Interface / Spaceship · `card-1767694823900-cncz8l`
- [[Cards/Hapa Dev Proto Cards/Cards/cascade-llada-modernizer-card-1767694830793-zebnd8|Cascade LLaDA Modernizer]] — Agent Operations / Overwatch, Hapa Protocol, Interface / Spaceship · `card-1767694830793-zebnd8`
- [[Cards/Hapa Dev Proto Cards/Cards/llada-node-codebase-manifest-card-1767694831100-rh6g3i|LLaDA Node Codebase Manifest]] — Interface / Spaceship, Hapa Protocol, Apple Silicon / Singularity · `card-1767694831100-rh6g3i`

### Useful outgoing links

- [[Cards/Hapa Dev Proto Cards/Operational Synthesis|Card-forge operational synthesis]]
- [[Development/Development Tasks Feature States and Gaps|Feature states and gaps]]
- [[Systems/Mechanics Glossary|Mechanics Glossary]]
- [[Canon/Living Canon Map|Living Canon Map]]

<!-- NODE_CAPABILITY_PROFILES -->
## Capability Profiles

- [[Capabilities/By Node/hapa-llada-node/local-inference-compute|Local Inference / Compute]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.
- [[Capabilities/By Node/hapa-llada-node/agents-phamiliars|Agents / Phamiliars]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.

See also: [[Capabilities/Index|Capabilities Index]].

<!-- HAPA-NODE-ICON:START -->
## Node Icon

![hapa-llada-node node icon](../../Cards/Node Icon Cards/Media/hapa-llada-node/card.svg)

Icon card: [hapa-llada-node Icon Card](../../Cards/Node Icon Cards/Cards/hapa-llada-node.md)

Icon slug: `hapa-llada-node`
<!-- HAPA-NODE-ICON:END -->
