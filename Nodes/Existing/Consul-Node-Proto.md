---
title: Consul Node Proto
type: consul / governance proto-node
status: local scaffold / actively documented
source_path: "$HAPA_DESKTOP_ROOT/Consul Node Proto"
scanned_at: 2026-05-21T22:24:54Z
last_doc_sweep: 2026-05-21T22:24:54Z
tags: [agent, memory, card, node, consul, hapa, cymatica, thor, vision, name, bananas]
---

# Consul Node Proto

## Feature Demo

<video controls preload="metadata" src="../../Assets/Videos/Node Demos/consul-node-proto-demo.mp4"></video>

## Node Classification

- Type: consul / governance proto-node
- Status: local scaffold / actively documented
- Source path: `$HAPA_DESKTOP_ROOT/Consul Node Proto`
- Markers: README.md, API_CONTRACT.md, SELF_TEST_PROTOCOL.md, Makefile, engine/heap/Package.swift
- Code files counted: 51
- Markdown docs sampled: 13

## Repository Documentation Sweep — 2026-05-21

Provenance: Kanban task `t_1a2dd828` reviewed `$HAPA_DESKTOP_ROOT/Consul Node Proto` and updated repository-local documentation/licensing plus this wiki note.

Verified local surfaces:

- Loopback API and UI served by `tools/consul_node_server.py`; default documented port is `127.0.0.1:8731`.
- Auth model: `/health` and `/` are unauthenticated; `/v1/*` requires `Authorization: Bearer <token>` from `.node_token` or `CONSUL_NODE_TOKEN`.
- CLI/lifecycle: `tools/consul_node_cli.py`, `tools/consul_node_ctl.py`, and Makefile targets for `start`, `status`, `stop`, `restart`, `cli`, and `smoke`.
- Provenance/data scaffolds: Cards, PromptPacks, EvidenceHash JSON, append-only journal events/tasks, and visual snapshot minting.
- Guardrails: `warden/gate.py`, `.githooks/pre-commit`, schema validation, and forbidden capability pattern scanning.
- Runtime proof: Swift Package Manager heap harness under `engine/heap/`, run by `tools/run_heap_hello.sh`.

Current documentation changes recorded in the repo:

- `README.md` now distinguishes verified local capabilities from inferred Hapa ecosystem role.
- `CAMPFIRE.md` now provides an operator/agent handoff note for connection, pain, Dao transition, commands, and attribution ritual.
- `LICENSE` adds the MIT project license under Hapa.ai / Calder Wong.
- `CONTRIBUTING.md` documents MIT preservation and optional Bananas work-contribution tracking.
- `.gitignore` excludes local secrets/runtime/build/cache state while leaving source artifacts available for intentional tracking.

Hapa relation: this node is a practical bridge from [[Triadic Consul]] governance ideas into replayable local artifacts. It increases cross-human and human/AI understanding by turning decisions and runtime checks into shared files that can be cited, tested, and woven into [[Cards/Index of Cards|Cards]], PromptPacks, and future Phamiliar-facing interfaces.

Open risk: the repo contains archived lore/design material alongside executable scaffolding; future maintainers should keep separating verified runtime facts from aspirational protocol/canon language.

## Purpose / Reasoning

# Consul Node Proto — Environment Up v0.1 - `Authorization: Bearer <token>`

This node belongs in the Hapa wiki as a distinct capability surface: it either implements a Hapa service, records design/lore for a future service, or provides supporting tooling/infrastructure for the broader local-first Hapa ecosystem.

## Capabilities Observed

- Always-on loop that consumes tasks from `journal/tasks.jsonl`, seals a PromptPack, and appends `journal/events.jsonl`.
- This is a single “paste‑into‑Windsurf” coordination brief for the agents to stand up the **next build environment** (repo + runtime scaffolds + proofs) with **minimal drift** and **max replayability**.
- * and at least one **EvidenceHash** (log hash, screenshot hash, telemetry hash).
- 2. **Card + PromptPack + Journal** APIs exist (even if minimal stub).
- # 2) Agent Roster (Windsurf roles + responsibilities)
- ## AGENT: GEOMANCER (Truth / Physics substrate)
- ## AGENT: SENTRY (Conviction / Warden + policy)
- ## AGENT: FORGE (Flow / Build + glue)
- ## AGENT: RIVERKEEP (Truth / Local inference runtime)
- * consumes tasks/events,

## Lore / History Signals

- - `Authorization: Bearer <token>`
- * Consul: tri‑head with 7 memory visibility layers (A, B, C, AB, BC, CA, ABC)
- - stable across 100 runs + latency stats + memory stability check
- ### 1) Identity Cards + Common Lexicon + Memory Routing
- **Goal:** Every agent keeps its “vibe” and expertise bias, but we all speak the *same protocol language* so retrieval + replay stays clean.
- * **Default memory layer(s)** they write into (A/B/C/etc)
- * **Preferred evidence types** (telemetry, tests, screenshots, diffs, etc)
- **B) Common Lexicon Card (shared, immutable)**

## Subnodes / Internal Surfaces

- [[Nodes/Existing/Consul-Node-Proto#agents|agents]] — 1 md, 2 code files
- [[Nodes/Existing/Consul-Node-Proto#archive-mind-ressurection-TreezZz|archive-mind-ressurection-TreezZz]] — 4 md, 0 code files
- [[Nodes/Existing/Consul-Node-Proto#artifacts|artifacts]] — 0 md, 5 code files
- [[Nodes/Existing/Consul-Node-Proto#cards|cards]] — 0 md, 7 code files
- [[Nodes/Existing/Consul-Node-Proto#core|core]] — 0 md, 3 code files
- [[Nodes/Existing/Consul-Node-Proto#engine|engine]] — 0 md, 10 code files
- [[Nodes/Existing/Consul-Node-Proto#journal|journal]] — 0 md, 2 code files
- [[Nodes/Existing/Consul-Node-Proto#promptpacks|promptpacks]] — 0 md, 3 code files
- [[Nodes/Existing/Consul-Node-Proto#river|river]] — 0 md, 3 code files
- [[Nodes/Existing/Consul-Node-Proto#tests|tests]] — 0 md, 3 code files
- [[Nodes/Existing/Consul-Node-Proto#tools|tools]] — 0 md, 9 code files
- [[Nodes/Existing/Consul-Node-Proto#ui|ui]] — 0 md, 1 code files
- [[Nodes/Existing/Consul-Node-Proto#visual-note|visual_note]] — 0 md, 1 code files
- [[Nodes/Existing/Consul-Node-Proto#warden|warden]] — 0 md, 1 code files

## Documentation Anchors

- README.md (2588 chars). Headings: Consul Node Proto — Environment Up v0.1, Quickstart, Local API + UI + CLI (operator workflow), Warden, Heap proof harness (Swift + Metal)
- campfire-start-readme.md (10376 chars). Headings: 0) Global Rules (Non‑Negotiable), Gödel‑Up (No assumptions), LTC Foundation, Evidence + Provenance, System invariants (AXIOM WAKE)
- agents/CASCADE/PLAN.md (1428 chars). Headings: CASCADE — Implementation Plan (Environment Up v0.1), Scope (from spec), Concrete deliverables I will implement, Assumptions + tests, Success criteria
- level-Thu.md (12538 chars). Headings: A shared remembering system that still preserves identity, 1) Identity Cards + Common Lexicon + Memory Routing, 2) Sigils (emoji anchors) for fast human + agent recall, 3) The “Two-channel” rule for remembering, 4) Canon/Lore separation (Bard adds soul without poisoning Truth)
- TASKBOARD.md (494 chars). Headings: TASKBOARD — Environment Up v0.1, Status, Next
- level-Trhee.md (2396 chars). Headings: START HERE: First Agent Kickoff (AXIOM WAKE / SYZYGY / AKASHIC DECK), Mission Statement, Core Protocols (Non-Negotiable), 1) Gödel-Up Reasoning, 2) LTC Foundation
- API_CONTRACT.md (5315 chars). Headings: Consul Node Proto — Local API Contract (v1), Base URL + token discovery, Authentication, Unauthorized response, Request/response conventions
- CONTRIBUTING.md (494 chars). Headings: Contributing, Branch discipline, Gates, Optional pre-commit hook, PASS / COUNTER / EXILE
- SELF_TEST_PROTOCOL.md (1160 chars). Headings: Self Test Protocol — Environment Up v0.1, Run, What it does, Outputs, Pass criteria
- archive-mind-ressurection-TreezZz/.blue-red.archive.md (83817 chars). Headings: 0. The Mandate, 1. The Logos (Immutable Axioms), 2. The Architecture: "The Tri-Head Engine", 3. Agent Instructions, 1. High-Level Topology
- archive-mind-ressurection-TreezZz/blue-red-blue-archive.md (87911 chars). Headings: 1. Configure, 2. Drop a file into the Wormhole (e.g., a complex Python script), 3. Wait for the Familiar to appear, 4. Result, **PHASE 1: THE SOUL SCAN (Logic Layer)**
- archive-mind-ressurection-TreezZz/.redFullthread-archive.md (120000 chars). Headings: **I. DISTILLATION: "Stereoscopic DevOps"**, **II. CULTIVATION: The "Cyclopean Manifold" (VR/3D)**, **III. THE PROTOCOL: "The Tides"**, **IV. QUESTIONS FOR THE RED NODE**

## Wiki Links

- [[Cards/Index of Cards|Cards]]
- [[Canon/Living Canon Map|Living Canon Map]]
- [[Systems/Phamiliars Field Guide|Phamiliars Field Guide]]
- [[Development/Development Tasks Feature States and Gaps|Development Tasks]]

## Notes for Future Expansion

- Promote stable contracts, endpoints, schemas, and runtime ports into a formal node spec.
- Split mythopoetic lore from implementation facts when a page starts mixing both.
- Add relations to Cards, Phamiliars, Names, and Tasks once this node produces or consumes them.

<!-- NODE_CONTEXT_EXPANSION_V2 -->
## Context Expansion v2

- Inferred node layer: Unsorted / bridge node
- Primary wiki role: bridge implementation evidence, lore rationale, and app-facing retrieval into one navigable node profile.
- Card evidence hits: 1448 Hapa Dev Proto cards matched by node/topic keywords.

### Why this node matters

This node should be read in three simultaneous registers:

1. Product capability: what the repository or proposed component can do for Hapa users and agents.
2. Protocol logic: what problem-solution loop it stabilizes inside the Hapa operating system.
3. Lore/canon surface: what symbolic role it plays in the worldbuilding layer, so Phamiliars and future app interfaces have a memorable reason to exist.

### App/navigation hooks

- Stable page slug: `Nodes/Existing/Consul-Node-Proto`
- Suggested node key: `consul-node-proto`
- Link this node from related Cards when a card captures operating wisdom, test-run history, or retrieval instructions.

### High-signal related cards

- [[Cards/Hapa Dev Proto Cards/Cards/the-differential-manifold-project-janus-card-1767625416683-1cpujz|The Differential Manifold (Project Janus)]] — Apple Silicon / Singularity, Janus / World Simulation, Hapa Protocol · `card-1767625416683-1cpujz`
- [[Cards/Hapa Dev Proto Cards/Cards/the-cyclopean-equation-card-1767625416813-5u0889|The Cyclopean Equation]] — Sovereign Memory / Roll the Tapes, Apple Silicon / Singularity, Hapa Protocol · `card-1767625416813-5u0889`
- [[Cards/Hapa Dev Proto Cards/Cards/the-parallax-predicate-card-1767625416997-czktlt|The Parallax Predicate]] — Card System, Governance / Axioms, Hapa Protocol · `card-1767625416997-czktlt`
- [[Cards/Hapa Dev Proto Cards/Cards/project-akashic-deck-card-1767625417235-rxrszz|PROJECT: AKASHIC DECK]] — Sovereign Memory / Roll the Tapes, Wormhole, Card System · `card-1767625417235-rxrszz`
- [[Cards/Hapa Dev Proto Cards/Cards/the-aether-card-card-1767625417479-nnrkux|The Aether Card]] — Card System, Governance / Axioms, Cymatica / Media Generation · `card-1767625417479-nnrkux`
- [[Cards/Hapa Dev Proto Cards/Cards/the-bro-factory-node-card-1767625417605-8j96e5|THE BRO-FACTORY NODE]] — Governance / Axioms, Card System, Hapa Protocol · `card-1767625417605-8j96e5`
- [[Cards/Hapa Dev Proto Cards/Cards/the-antidote-card-card-1767625417726-c2g6q4|The Antidote Card]] — Card System, Hapa Protocol, Apple Silicon / Singularity · `card-1767625417726-c2g6q4`
- [[Cards/Hapa Dev Proto Cards/Cards/dragon-glass-the-monolith-card-1767625417852-mhbfjv|DRAGON GLASS: THE MONOLITH]] — Interface / Spaceship, Apple Silicon / Singularity, Phamiliars / Companions · `card-1767625417852-mhbfjv`

### Useful outgoing links

- [[Cards/Hapa Dev Proto Cards/Operational Synthesis|Card-forge operational synthesis]]
- [[Development/Development Tasks Feature States and Gaps|Feature states and gaps]]
- [[Systems/Mechanics Glossary|Mechanics Glossary]]
- [[Canon/Living Canon Map|Living Canon Map]]

<!-- NODE_CAPABILITY_PROFILES -->
## Capability Profiles

- [[Capabilities/By Node/consul-node-proto/governance-consul|Governance / Consul]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.
- [[Capabilities/By Node/consul-node-proto/tasks-coordination|Tasks / Coordination]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.
- [[Capabilities/By Node/consul-node-proto/memory-lore-provenance|Memory / Lore / Provenance]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.
- [[Capabilities/By Node/consul-node-proto/cards-standards-forging|Cards / Standards / Forging]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.

See also: [[Capabilities/Index|Capabilities Index]].

<!-- HAPA-NODE-ICON:START -->
## Node Icon

![Consul Node Proto node icon](../../Cards/Node Icon Cards/Media/consul-node-proto/card.svg)

Icon card: [Consul Node Proto Icon Card](../../Cards/Node Icon Cards/Cards/consul-node-proto.md)

Icon slug: `consul-node-proto`
<!-- HAPA-NODE-ICON:END -->
