---
title: Project Cymatica_Vision
type: workspace / spatial-compute vision
status: implemented / actively scaffolded
source_path: "$HAPA_DESKTOP_ROOT/Project Cymatica_Vision"
scanned_at: 2026-05-18T19:13:42
tags: [node, hapa, agent, name, cymatica, memory, tasks, card, telemetry, vision]
---

# Project Cymatica_Vision

## Node Classification

- Type: workspace / spatial-compute vision
- Status: implemented / actively scaffolded
- Source path: `$HAPA_DESKTOP_ROOT/Project Cymatica_Vision`
- Markers: none detected
- Code files counted: 7804
- Markdown docs sampled: 60

## Purpose / Reasoning

- [Quickstart](quickstart.md) - [Install](install.md) - [Model compatibility](model-compatibility.md) - [Profiles](profiles.md) - [Benchmarks](benchmarks.md) - [Server](server.md) - [API](api.md) - [Architecture](architecture.md) - [Runtime contract](runtime-contract.md) - [Troubleshooting](troubleshooting.md) - [Development](development.md) - [Research note](research/native-mtp-on-mlx.md)

This node belongs in the Hapa wiki as a distinct capability surface: it either implements a Hapa service, records design/lore for a future service, or provides supporting tooling/infrastructure for the broader local-first Hapa ecosystem.

## Capabilities Observed

- # Agent Prompts — Dual-Knowledge GDD Architecture
- > Main agent reads full template code only at implementation time.
- | 2 | Generate GDD | `generate-gdd` (auto-loads `core.md` + `design_rules.md` + `template_api.md`) | Light (agent) |
- **Key**: Agent context stays light until Phase 5. All heavy template reading happens right before coding.
- │ └── platformer.md # Code implementation manual (for coding agent)
- └── ui_heavy.md # Code implementation manual (for coding agent)
- | `{archetype}.md` | Main agent | Phase 5 | Lifecycle, exact types, API signatures, code mistakes |
- | `debug_protocol.md` | Main agent | Phase 6 | Pre-build checklists, error diagnosis |
- **Main agent** reads full template code only at Phase 5, preserving context for implementation.
- power, frequency, temperature, utilization, fan, and thermal-pressure telemetry

## Lore / History Signals

- # Agent Prompts — Dual-Knowledge GDD Architecture
- | `debug_protocol.md` | Main agent | Phase 6 | Pre-build checklists, error diagnosis |
- <sub>Multiplier is measured in paired same-machine runs. Absolute tok/s scales with memory bandwidth — current public record on M5 Max: **63.056 / 62.886 tok/s** D3, [`Youssofal/Qwen3.6-27B-MTPLX-Optimized-Speed`](https://huggingface.co/Youssofal/Qwen3.6-27B-M
- - **~2.24× over no-MTP AR at `temp=0.6`.** This is a paired same-machine multiplier, which the CLI reports as `mean_speedup_vs_ar`. Verified contract on the public default `Youssofal/Qwen3.6-27B-MTPLX-Optimized-Speed`: `63.056 / 62.886 tok/s` MTP-D3 vs `28.156
- - **Agent tool calls.** OpenAI-style `tools` / `tool_choice`, structured `message.tool_calls`, streaming `delta.tool_calls`, and tool-result history are supported so agent clients execute tools instead of printing Qwen tool markup.
- > **Release honesty.** Burst is the old fan-backed headline lane and is capped in the UI at short contexts only. Sustained is the explicit long-context memory-safety lane; it is not an AR downgrade. Long no-fan decode decay remains a future runtime track; see
- - The multiplier is what the CLI reports as `mean_speedup_vs_ar` for a paired same-machine run. Absolute tok/s above is M5-Max-with-614-GB/s-bandwidth-specific; slower memory bandwidth lowers the absolute number, and users should run `mtplx tune` / `mtplx benc
- | **Sustained** | `sustained` | Native-MTP long-context path with chunked prefill, final-token logits, request-sized paged KV, normal Apple fan controller | Target <=10-15% TPS cost vs Burst while avoiding the old long-context memory balloon | Large files, lon

## Subnodes / Internal Surfaces

- [[Nodes/Existing/Project-Cymatica-Vision#cymatica|cymatica]] — 230 md, 7804 code files

## Documentation Anchors

- cymatica/mtplx/docs/README.md (407 chars). Headings: MTPLX Docs
- cymatica/mtplx/mtplx/docs/README.md (410 chars). Headings: MTPLX Technical Notes
- cymatica/hapa-game-generation-node/upstream/OpenGame/docs-site/README.md (1027 chars). Headings: OpenGame Docs Site, Getting Started, Prerequisites, Installation, Setup Content
- cymatica/hapa-game-generation-node/upstream/OpenGame/agent-test/docs/README.md (3735 chars). Headings: Agent Prompts — Dual-Knowledge GDD Architecture, Workflow, Structure, Document Roles, Key Principle
- cymatica/README.md (237 chars). Headings: Cymatica (SwiftPM), Quickstart, Notes
- cymatica/mtplx/README.md (24813 chars). Headings: **Native MTP speculative decoding on Apple Silicon**, What you get, Quick start (full), 1. Install on macOS, 2. Verify the install
- cymatica/mtplx/mtplx/benchmarks/README.md (429 chars). Headings: MTPLX Benchmarks
- cymatica/mtplx/vllm_metal/metal/README.md (997 chars). Headings: Metal Kernel Sources, `kernels_v1/` — active, Deprecation plan
- cymatica/mtplx/benchmarks/results/README.md (339 chars). Headings: Benchmark Results
- cymatica/hapa-game-generation-node/README.md (7821 chars). Headings: Hapa Game Generation Node, Launcher workflow, Electron desktop shell, Requirements, Quick start
- cymatica/hapa-video-generation-node/README.md (4541 chars). Headings: Hapa Video Generation Node (Phase 1 Scaffold), Quick start, Serve (loopback default), Bounded smoke helper, Fast scaffold path (default)
- cymatica/.build/checkouts/swift-atomics/README.md (18136 chars). Headings: Swift Atomics ⚛︎︎, Table of Contents, Word of Warning, Getting Started, Compatibility

## Wiki Links

- [[Cards/Index of Cards|Cards]]
- [[Canon/Living Canon Map|Living Canon Map]]
- [[Systems/Phamiliars Field Guide|Phamiliars Field Guide]]
- [[Development/Development Tasks Feature States and Gaps|Development Tasks]]
- [[Nodes/Cymatica/Project-Cymatica-Vision|Project Cymatica Vision]]

## Notes for Future Expansion

- Promote stable contracts, endpoints, schemas, and runtime ports into a formal node spec.
- Split mythopoetic lore from implementation facts when a page starts mixing both.
- Add relations to Cards, Phamiliars, Names, and Tasks once this node produces or consumes them.

<!-- NODE_CONTEXT_EXPANSION_V2 -->
## Context Expansion v2

- Inferred node layer: Generation / Embodiment / World
- Primary wiki role: bridge implementation evidence, lore rationale, and app-facing retrieval into one navigable node profile.
- Card evidence hits: 579 Hapa Dev Proto cards matched by node/topic keywords.

### Why this node matters

This node should be read in three simultaneous registers:

1. Product capability: what the repository or proposed component can do for Hapa users and agents.
2. Protocol logic: what problem-solution loop it stabilizes inside the Hapa operating system.
3. Lore/canon surface: what symbolic role it plays in the worldbuilding layer, so Phamiliars and future app interfaces have a memorable reason to exist.

### App/navigation hooks

- Stable page slug: `Nodes/Existing/Project-Cymatica-Vision`
- Suggested node key: `project-cymatica-vision`
- Link this node from related Cards when a card captures operating wisdom, test-run history, or retrieval instructions.

### High-signal related cards

- [[Cards/Hapa Dev Proto Cards/Cards/the-tile-bound-flow-card-1767625416140-q72vy7|The Tile-Bound Flow]] — Apple Silicon / Singularity, Sovereign Memory / Roll the Tapes, Janus / World Simulation · `card-1767625416140-q72vy7`
- [[Cards/Hapa Dev Proto Cards/Cards/the-amx-hack-card-1767625416200-g14sjd|The AMX Hack]] — Apple Silicon / Singularity, Janus / World Simulation, Sovereign Memory / Roll the Tapes · `card-1767625416200-g14sjd`
- [[Cards/Hapa Dev Proto Cards/Cards/the-manifold-falsification-matrix-card-1767625417057-l98zfk|The Manifold Falsification Matrix]] — Sovereign Memory / Roll the Tapes, Apple Silicon / Singularity, Janus / World Simulation · `card-1767625417057-l98zfk`
- [[Cards/Hapa Dev Proto Cards/Cards/the-optical-ingestion-node-card-1767625417177-rxsfjj|The Optical Ingestion Node]] — Cymatica / Media Generation, Wormhole, Apple Silicon / Singularity · `card-1767625417177-rxsfjj`
- [[Cards/Hapa Dev Proto Cards/Cards/blue-null-the-silicon-arbiter-card-1767625417295-bwy896|BLUE.NULL, THE SILICON ARBITER]] — Card System, Apple Silicon / Singularity, Agent Operations / Overwatch · `card-1767625417295-bwy896`
- [[Cards/Hapa Dev Proto Cards/Cards/card-1767625417355-zayfgn-card-1767625417355-zayfgn|card-1767625417355-zayfgn]] — Governance / Axioms, Sovereign Memory / Roll the Tapes, Apple Silicon / Singularity · `card-1767625417355-zayfgn`
- [[Cards/Hapa Dev Proto Cards/Cards/the-tidal-forge-card-1767625417417-c4hpfu|The Tidal Forge]] — Phamiliars / Companions, Cymatica / Media Generation, Wormhole · `card-1767625417417-c4hpfu`
- [[Cards/Hapa Dev Proto Cards/Cards/the-aether-card-card-1767625417479-nnrkux|The Aether Card]] — Card System, Governance / Axioms, Cymatica / Media Generation · `card-1767625417479-nnrkux`

### Useful outgoing links

- [[Cards/Hapa Dev Proto Cards/Operational Synthesis|Card-forge operational synthesis]]
- [[Development/Development Tasks Feature States and Gaps|Feature states and gaps]]
- [[Systems/Mechanics Glossary|Mechanics Glossary]]
- [[Canon/Living Canon Map|Living Canon Map]]

<!-- NODE_CAPABILITY_PROFILES -->
## Capability Profiles

- [[Capabilities/By Node/project-cymatica-vision/game-spatial-interface|Game / Spatial Interface]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.
- [[Capabilities/By Node/project-cymatica-vision/media-embodiment|Media / Embodiment]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.
- [[Capabilities/By Node/project-cymatica-vision/local-inference-compute|Local Inference / Compute]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.

See also: [[Capabilities/Index|Capabilities Index]].

<!-- HAPA-NODE-ICON:START -->
## Node Icon

![Project Cymatica_Vision node icon](../../Cards/Node Icon Cards/Media/project-cymatica-vision-eb7498/card.svg)

Icon card: [Project Cymatica_Vision Icon Card](../../Cards/Node Icon Cards/Cards/project-cymatica-vision-eb7498.md)

Icon slug: `project-cymatica-vision-eb7498`
<!-- HAPA-NODE-ICON:END -->
