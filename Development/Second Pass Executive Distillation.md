---
status: curated_second_pass
provenance: massivehistory_chunks + Raw/massivehistory/second_pass_analysis.json + Desktop repository inventory
canon_status: working_development_map
generated: 2026-05-18
---

# Second Pass Executive Distillation

This is the curated layer on top of the programmatic second pass. It reads the chunk evidence and repository inventory as one development/worldbuilding system, then separates what appears complete or operational, what is actively in progress, and what is still a gap or design candidate.

## Main objective / problem-solution loop

The recurring objective is not just “build an app.” It is:

1. preserve lived/project history truthfully,
2. ingest raw material into sovereign/local-first memory,
3. transmute that material into Cards, Name-Cards, lore, tasks, and wiki nodes,
4. let Phamiliars/agents reason over that substrate with provenance,
5. route resulting work into real repositories/nodes,
6. keep the whole system observable, replayable, and safe through Overwatch, telemetry, task logs, and trust boundaries.

The shortest version: Wormhole → Sovereign Memory → Cards/Name-Cards → Phamiliars/Agents → Open Tasks → Repositories → Lore/Telemetry feedback.

## Priority ranking, 1 through 10

10/10 — Wormhole ingestion engine
State: in progress / highest leverage.
Repositories: hapa-dev-proto, hapa-og, future ingestion services.
Problem-solution solve: this is the front door for raw PDFs, notebooks, conversations, media, and histories. Without it, Hapa remains manually curated; with it, the system can continuously turn life/project exhaust into structured memory.
Immediate focus: finish one reliable “drop source → create Card(s) → update wiki/graph → preserve provenance” path.

10/10 — Card system and Name-Card schema
State: in progress / central primitive.
Repositories: hapa-dev-proto, hapa-lore-node, hapa-avatar-node, hapa-anvil-node, Hapa_Worldbuilding_Wiki.
Problem-solution solve: Cards are the atom that lets memory, lore, tasks, characters, mechanics, and Phamiliar identities become portable and composable.
Immediate focus: define canonical Card frontmatter, Name-Card fields, relation types, canon_status, source/provenance fields, and promotion workflow.

10/10 — Sovereign memory / Roll the Tapes
State: in progress / doctrine established, implementation distributed.
Repositories: hapa-dev-proto, hapa-og, hapa-open-tasks-node, hapa-agent-registry-node, .Overwatch.
Problem-solution solve: anti-gaslighting, replayable continuity, durable context, and local-first ownership. The repeated doctrine is Hypercore/event-log truth plus SQLite/query projection truth.
Immediate focus: specify which repos own append-only logs, which own projections, and how UI/API/CLI prove parity.

10/10 — Hapa Dev Proto desktop workspace
State: operational prototype / active integration point.
Repository: hapa-dev-proto.
Evidence: README describes Electron + React + TypeScript app with multi-provider chat, Card Library/Wormhole, Wiki Browser, llama.cpp local AI panel, and P2P Hypercore manager.
Problem-solution solve: this is currently the most concrete user-facing Hapa shell.
Immediate focus: make the Card Library/Wormhole path boringly reliable, especially import/export/sync from Windows to Silicon Nexus.

10/10 — Overwatch operating knowledgebase
State: operational / in-progress cultivation layer.
Repository: .Overwatch.
Evidence: README defines it as the operator-grade knowledgebase for rehydrating context after total context loss; start points include TASK_INBOX, STATUS_BOARD, INTERACTION_MAP, PORTS_AND_AUTH, TOPOLOGY, nodes, and sources.
Problem-solution solve: turns agent work from ephemeral sessions into reproducible operations.
Immediate focus: keep it as the canonical operator manual and make every node register status, ports, auth, runbook, and verification.

9/10 — Open Tasks / task graph
State: operational seed / needs integration.
Repository: hapa-open-tasks-node.
Evidence: README describes Hypercore-backed append-only task state, SQLite local projection, Kanban UI, CLI, API, bearer-token auth, and self-test harness.
Problem-solution solve: converts canon and ideas into auditable work; prevents “lost next action” failure.
Immediate focus: make it the default destination for distilled tasks from Wormhole/cards/wiki.

9/10 — Telemetry + Agent Registry
State: operational seeds / integration priority.
Repositories: hapa-telemetry-node, hapa-agent-registry-node.
Evidence: telemetry provides discovery, monitoring, dashboard, graph, CLI, self-test; registry provides agent registration, capability matching, port leases, avatar integration, event sourcing.
Problem-solution solve: answers “what exists, what is running, who can do what, and can it be verified?”
Immediate focus: every node should expose /health, /capabilities, token policy, and self-test; registry/telemetry should agree.

9/10 — Lore node / world bible
State: operational seed / needs promotion workflow.
Repository: hapa-lore-node plus Hapa_Worldbuilding_Wiki.
Evidence: README describes canonical lore entries, canon tracking, agent reflections, architectural decisions, attribution, tags, markdown format, and Overwatch sync.
Problem-solution solve: preserves the meaning layer without confusing lived history, technical design, mythic framing, and future fiction.
Immediate focus: connect lore entries to wiki pages, Cards, timelines, Names, and canon_status.

8/10 — Keys/trust/crypto boundary
State: early operational seed.
Repositories: hapa-keys-node, hapa-crypto-node.
Evidence: Keys Node README defines loopback-by-default key management, public health, bearer-authenticated capabilities/v1 endpoints, and persisted local token.
Problem-solution solve: makes sovereignty concrete: local secrets, signing, access control, and trust boundaries.
Immediate focus: unify token discovery, signing/provenance, node trust, and “no browser secrets” doctrine.

8/10 — Phamiliars identity and companion layer
State: conceptually rich / implementation distributed.
Repositories: hapa-agent-registry-node, hapa-avatar-node, hapa-lore-node, wiki Names.
Problem-solution solve: gives agents memory, names, relationships, roles, boundaries, and worldbuilding continuity.
Immediate focus: define Phamiliar profile schema as a specialized Name-Card: role, voice, capabilities, relationships, trust level, source history, avatar lineage, and active tasks.

8/10 — Anvil / card forging and standards
State: promising gap-filler / likely under-integrated.
Repository: hapa-anvil-node.
Evidence: README describes evaluating card gaps against a Standard and forging remediation outputs.
Problem-solution solve: solves the quality problem after mass ingestion: not just many cards, but cards brought up to standard.
Immediate focus: pair it with Wormhole so ingestion produces rough cards and Anvil upgrades them.

8/10 — Local compute / LLADA / Silicon Nexus
State: operational seed / infrastructure layer.
Repositories: hapa-llada-node, Hermes, MTPLX model server, Silicon Nexus notes.
Evidence: LLaDA Node README describes sovereign MLX inference on Apple Silicon with web UI and CLI.
Problem-solution solve: local inference reduces dependency and supports sovereign memory/agent loops.
Immediate focus: standardize model server capabilities, model selection, health checks, and routing from Hapa Dev Proto/Hermes.

7/10 — Avatar / embodied UI
State: operational seed / supporting layer.
Repository: hapa-avatar-node.
Evidence: README describes avatar lineage expansion, Z-Image integration, index card generation, preview UI, export system.
Problem-solution solve: gives Phamiliars visible identity and continuity, but depends on Names/Cards/Registry being clearer first.
Immediate focus: attach avatar lineage outputs to Name-Cards and registry identities.

7/10 — Janus / desktop hijack / advanced operator surface
State: experimental / high-upside, not core dependency yet.
Repository: hapa-spaceship-desktop-hijack.
Evidence: README describes high-performance desktop interface, Swift/Metal core, Electron/native heap addon, React/Vite Gravity UI.
Problem-solution solve: future high-bandwidth operator surface.
Immediate focus: keep as exploratory until core memory/card/task loop is stable.

7/10 — Wontessori / learning-game layer
State: strong design layer / productization gap.
Repositories: lore/wiki/cards; no single obvious implementation repo yet.
Problem-solution solve: makes Hapa teachable, playable, and self-explaining.
Immediate focus: derive quests/exercises from Cards and task states after schema stabilizes.

6/10 — Luminastem / media-stem station
State: operational seed / domain application.
Repository: hapa-luminastem-station.
Problem-solution solve: useful creative/media node, but secondary to the memory and coordination substrate.
Immediate focus: register capabilities and feed outputs into Cards/lore/provenance.

6/10 — Lightmare / external mission application
State: mission arc / not yet core implementation.
Problem-solution solve: expresses why Hapa matters beyond tooling.
Immediate focus: keep as strategic narrative until core Hapa substrate can support it.

## Complete or operational seeds relative to Desktop repositories

.Overwatch: operational knowledgebase; in-progress as living manual. Highest priority for agent continuity.

hapa-dev-proto: operational Electron prototype; in-progress for Wormhole/Card Library/P2P/local model integration. Highest priority user-facing app.

hapa-og: likely earlier or parallel copy of Hapa AG; useful as reference but should be reconciled with hapa-dev-proto to avoid divergence.

hapa-open-tasks-node: operational seed with Hypercore, SQLite projection, Kanban UI, API, CLI, auth, self-test. Needs to become the canonical task sink.

hapa-agent-registry-node: operational seed with agent registration, capability matching, port leasing, avatar integration, event sourcing, UI. Needs telemetry and Phamiliar schema integration.

hapa-telemetry-node: operational seed with discovery, dashboard, graph, CLI, self-test. Needs to be treated as the live “what is true?” monitor.

hapa-lore-node: operational seed for lore/canon/agent reflections. Needs wiki/Card promotion workflow and clearer canon_status separation.

hapa-avatar-node: operational seed for avatar lineages and index cards. Needs to bind to Name-Cards and registry identities.

hapa-keys-node: early operational seed for loopback key management. Needs broader trust/signature/provenance story.

hapa-llada-node: operational local inference seed. Needs standard capability contract and routing.

hapa-anvil-node: early seed for evaluating and upgrading Cards to Standards. High leverage after Wormhole.

Consul Node Proto: runnable scaffold for environment-up / AXIOM / SYZYGY / AKASHIC DECK style node environment. Useful as reference for reproducible environment design.

hapa-spaceship-desktop-hijack: ambitious Janus operator surface. Keep experimental until core loop stabilizes.

Hermes: active agent environment and possible Hapa-adjacent operator/agent shell. Use as integration/automation layer, not the source of Hapa canon.

## Identified gaps and under-consideration items

1. Canonical schema gap: Card, Name-Card, Phamiliar, Task, Lore Entry, Source, and Node capability schemas need one shared vocabulary.

2. Promotion workflow gap: there needs to be a defined path from raw source → rough Card → Anvil-standard Card → wiki page → task/lore/registry update.

3. Truth-source gap: decide which facts live in Hypercore logs, SQLite projections, Markdown wiki, Overwatch, and app state. The doctrine exists; the ownership map needs tightening.

4. Repo divergence gap: hapa-dev-proto and hapa-og appear similar. Decide whether one is canonical, one is archive, or they serve different branches.

5. Windows-to-Silicon Nexus Card Library migration gap: repeatedly appears as a practical pain point. This is a near-term solve because it validates portability and sovereign memory.

6. Telemetry/registry adoption gap: several nodes exist, but the ecosystem only becomes operator-grade when each node exposes health, capabilities, runbook, token policy, logs, and self-test.

7. Phamiliar embodiment gap: Names, avatars, registry entries, lore roles, and capabilities are not yet one profile object.

8. Priority/task routing gap: NotebookLM/wiki insights need automatic routing into hapa-open-tasks-node, otherwise they remain notes.

9. Test parity gap: doctrine says UI/API/CLI should agree; every high-priority node needs self-tests that prove parity.

10. Wiki foundation gap: the current wiki is a strong seed, but needs curated promotion from programmatic evidence into stable pages.

## Recommended next sprint

1. Declare a canonical Card/Name-Card/Phamiliar schema in the wiki and mirror it into hapa-dev-proto and hapa-lore-node.

2. In hapa-dev-proto, make one full Wormhole path work end-to-end using a small source set: ingest → Card → summary/key terms → wiki node → provenance.

3. Use hapa-open-tasks-node as the destination for tasks distilled from this second pass.

4. Register/verify the top nodes through telemetry and registry: hapa-dev-proto, open-tasks, lore, registry, telemetry, keys, avatar, llada.

5. Decide canonical status of hapa-og versus hapa-dev-proto.

6. Promote the strongest Names into Phamiliar/Name-Card profiles: Calder/CJ, Mimi, Thor, Blue, Aethel, Tom, Leo, Spot, Overwatch, The Architect, The Companion.

7. Use Anvil to define “Card up to standard” and run it against a small batch of the newly extracted Cards.
