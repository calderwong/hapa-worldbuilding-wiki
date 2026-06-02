---
title: "Second Brain Operating Stack"
type: hapa-skill-evidence
status: provisional
skill_id: "hapa-skill:second-brain-operating-stack"
retrieval_id: "hapa:skill-evidence:second-brain-operating-stack"
tags: [skill, evidence, second-brain, agent-orchestration, obsidian, hapa]
topics: [knowledge-graph, markdown-vault, claude-code, character-sheet]
updated: "2026-05-31T13:06:19Z"
---

# Second Brain Operating Stack

## Definition

Second Brain Operating Stack is the capability to run an agent-readable Markdown knowledge graph as a personal operating system: source archive, research assistant, thinking partner, skill ledger, Character Sheet, and app-indexed wiki all share the same file substrate.

## Current Rank

- Rank: Provisional / evidence gathering
- Initial XP: 90
- Primary evidence: [[YouTube/Transcript Reviews/claude-code-can-be-your-second-brain-8V9tZwgjiRs-review]]

## Related Hapa Skill Cards

- [[Cards/Skill Cards/headless-brain-orchestration-b4d7c83d|Headless Brain Orchestration]]
- [[Cards/Skill Cards/knowledge-graph-synthesis-d20c5918|Knowledge Graph Synthesis]]
- [[Cards/Skill Cards/canonical-knowledge-indexing-534db62a|Canonical Knowledge Indexing]]
- [[Cards/Skill Cards/modular-knowledge-structuring-b28c74fe|Modular Knowledge Structuring]]
- [[Cards/Skill Cards/portable-knowledge-capsule-8a288c47|Portable Knowledge Capsule]]

## Evidence Sources

| Source | Evidence type | What it supports |
|---|---|---|
| [[YouTube/Transcript Reviews/claude-code-can-be-your-second-brain-8V9tZwgjiRs-review]] | Transcript review | Vault-root agent operation, thinking partner logs, mobile deep-work bridge, agent as reader. |
| [[YouTube/Videos/claude-code-can-be-your-second-brain-8V9tZwgjiRs]] | Source page | Raw source metadata and transcript link. |
| [[Character Sheets/Calder/Calder Character Sheet Prototype]] | Prototype artifact | Character Sheet stat/skill/quest scaffolding. |
| [[Character Sheets/Calder/Knowledge Gain Ledger]] | Ledger | XP and knowledge-gain provenance. |

## Practices

1. Keep the canonical knowledge store in Markdown files with frontmatter and wikilinks.
2. Start agents at the vault/project root when global archive context is required.
3. Prefer reading, searching, interviewing, and logging before drafting.
4. Use explicit “do not draft yet” instructions for thinking-partner agents.
5. Convert every high-value source into a review, skill assignment, Character Sheet delta, and next action.
6. Regenerate the app index after enrichment.

## Hapa Uses

- Transcript review and enrichment of the YouTube watch-history library.
- Evidence-backed Character Sheet / Living Résumé for Calder.
- Skill Card discovery and promotion based on repeated source evidence.
- Hapa Wiki Viewer faceted navigation over transcript reviews, skills, quests, and Character Sheet stats.
- Future mobile/headless Hapa operator flow.
- Multi-agent project orchestration through append-only Kanban events, avatar-scoped Codex prompts, and Overwatch reconciliation. See [[Skills/Overwatch Multi-Agent Kanban Orchestration]] and [[Operations/Flow Explainers/Overwatch Multi-Agent Kanban Orchestration]].

## Promotion Criteria

Promote this from provisional Skill Evidence to a proper Skill Card after:

- At least 5 transcript reviews cite it.
- At least 3 Hapa app/wiki artifacts depend on it.
- A repeatable script or UI lane exists for source review -> ledger -> skill -> index sync.
- Calder approves the Character Sheet stat/XP framing.

## New Evidence: Multi-Agent Kanban Orchestration

The Black Horizon MVP coordination run added a reusable project-orchestration pattern to the Second Brain stack:

- scoped Codex avatars: Blue, Red, Green, and Overwatch;
- append-only Kanban event log as coordination memory;
- UI/API/CLI/DATA parity for humans and agents;
- board reconciliation against live source files and Unity validation;
- protocol registration into wiki flow explainers, process cards, and generated sidecars.

This should be retrieved when future Hapa projects need simultaneous agents working toward one artifact.

## New Evidence: Black Horizon Repo-To-Ship World Loop

The Phase 2 post-mortem for the Black Horizon MVP adds a second retrieval pattern:

- Hapa repositories can be projected into ships with deterministic stats, cards, rooms, duties, crew records, and provenance.
- Unity can act as a visual world/simulation layer while Overwatch remains the append-only coordination memory.
- Janus should become the durable world-state kernel for node/ship/match snapshots in the next phase.
- Cards should flow from generated ship drafts into Anvil/Lance before being treated as first-class Hapa records.
- Lore-safe game work must keep human acceptance, disabled mutation authority, and exact promotion boundaries visible.

Retrieve this when future agents are asked to convert Hapa nodes, repositories, or workflows into playable world objects.

Source record: [[Operations/Black Horizon MVP Phase 2 Post-Mortem And Priority Refill]]

Flow explainer: [[Operations/Flow Explainers/Black Horizon Repo-To-Ship World Loop]]

Retrieval handles:

- `black-horizon-repo-to-ship-world-loop`
- `repo-to-ship world object conversion`
- `Hapa repositories as ships`
- `Janus Anvil Lance ship card handoff`
- `truth-status lanes for playable infrastructure`

Future agents should use this note to distinguish verified repo/runtime facts from inferred ship identity, mythopoetic game framing, and speculative Janus/Anvil/Lance bridges.

## New Evidence: Authority-Gated Live Dataset Promotion

The Phase 4B Anvil/Lance live dataset promotion converts the prior draft-only handoff into an audited local write pattern:

- one Anvil card standard and ten draft Hapa Ship Cards were written/read back through the local Anvil node;
- ten Lance projection rows were written/read back into `black-horizon-ship-cards-draft`;
- rollback backups were created before writes for both Anvil SQLite and the Lance dataset directory;
- raw credential values, authorization header values, canon promotion, and generated asset promotion remained absent from artifacts;
- Overwatch evidence links the report, rollback manifest, Unity generated-data copy, and wiki mirror.

Retrieve this when future agents need to promote draft cards into local Hapa operational datasets without implying canon acceptance.

Source record: [[Operations/Black Horizon Phase 4B Anvil Lance Live Dataset Promotion]]

Retrieval handles:

- `black-horizon-anvil-lance-live-dataset-promotion`
- `Anvil Lance ship card dataset promotion`
- `rollback-first dataset write`
- `draft card local operational dataset`
- `authority-gated Hapa dataset write`

## New Evidence: Generated Ship Prefab Promotion

The Phase 4B generated ship prefab promotion turns deterministic repo-to-ship recipes into an audited Unity prefab write:

- one Telemetry AWACS ship prefab was promoted from `recipe_hapa_telemetry_picket_awacs_v001`;
- five approved source kit module prefabs were preserved as source evidence;
- rollback backup was created before the prefab write;
- generated evidence, schema, report, Unity generated-data copy, and wiki mirror were synced;
- raw credential values, dataset writes, persistent scene writes, canon promotion, and paid external actions remained absent.

Retrieve this when future agents need to convert a generated Hapa ship recipe into a Unity prefab while preserving rollback, source-module provenance, and authority boundaries.

Source record: [[Operations/Black Horizon Phase 4B Generated Ship Prefab Promotion Pipeline]]

Retrieval handles:

- `black-horizon-generated-ship-prefab-promotion`
- `repo-to-ship Unity prefab promotion`
- `rollback-first Unity prefab write`
- `generated Hapa ship asset promotion`
- `Telemetry AWACS generated prefab`

## New Evidence: Canon Orbit Artifact Promotion

The Phase 4B canon orbit/artifact promotion turns the Black Horizon board metaphor into a versioned canon game-rule page:

- `black-horizon-orbit-artifact-loop-v0.1` now defines the twin-black-hole, two-station, central-alien-artifact table as the v0.1 Black Horizon world/game loop;
- one orbit is promoted as the epic-clock metaphor for repository/task progress and time dilation;
- the Inner Station / Truth Garden and Outer Station / Forge Ring are named as the first station roles;
- artifact pressure is canon game state, while final artifact ownership remains unresolved;
- rollback, generated evidence, Unity generated-data copy, operations report, game rules page, Canon index link, and wiki mirror were written with zero secret, service, dataset, prefab, or scene writes.

Retrieve this when future agents need to explain the Black Horizon canon scene, design artifact/orbit mechanics, or keep match pressure separate from final canon ownership.

Source record: [[Operations/Black Horizon Phase 4B Canon Orbit Artifact Promotion Pack]]

Canon page: [[Canon/Black Horizon Orbit Artifact Loop]]

Retrieval handles:

- `black-horizon-orbit-artifact-loop-v0.1`
- `Black Horizon canon orbit artifact loop`
- `two black holes two stations alien artifact`
- `one orbit one epic`
- `artifact pressure not ownership`

## New Evidence: Asset Kit Prefab Library Promotion

The Phase 4B asset-kit prefab library promotion turns approved purchased sci-fi kit modules into Hapa-safe Unity wrapper prefabs:

- twelve module wrappers were promoted under `Assets/HapaBlackHorizon/Prefabs/KitLibrary`;
- each wrapper preserves a nested source prefab GUID reference back to the purchased kit module;
- rollback backup was created before prefab writes;
- generated evidence, schema, report, Unity generated-data copy, Unity module-input sidecar, and wiki mirror were synced;
- vendor-kit source writes, persistent scene writes, service calls, dataset writes, canon promotion, and raw credential emission remained absent.

Retrieve this when future agents need to assemble ships from purchased kit modules without mutating vendor assets or losing source-module provenance.

Source record: [[Operations/Black Horizon Phase 4B Asset Kit Prefab Library Promotion]]

Retrieval handles:

- `black-horizon-asset-kit-prefab-library-promotion`
- `Hapa safe kit module wrappers`
- `KitLibrary wrapper prefab promotion`
- `purchased kit source GUID preserved`
- `rollback-first prefab library write`

## New Evidence: Authority-Aware Operator Console

The Phase 4B authority-aware operator console makes the expanded human grant visible inside the Overwatch board without adding any new execution path:

- the board sidebar now has a read-only `Grant Console`;
- it derives grant posture, rollback proof, secret boundary status, audited writes/promotions, vendor/scene safety, recent authority operations, and next authority pulls from append-only Overwatch task history;
- browser proof rendered 111 board cards, 4 authority metrics, 7 recent authority operation cards, and 5 queue cards with zero console errors;
- it does not append review decisions, access credentials, call services, write datasets, mutate Unity, promote canon, or promote generated assets.

Retrieve this when future agents need to understand how authority operations are made visible to humans without becoming autonomous execution authority.

Source record: [[Operations/Black Horizon Phase 4B Authority-Aware Operator Console]]

Retrieval handles:

- `black-horizon-authority-aware-operator-console`
- `Grant Console`
- `Overwatch authority visibility`
- `append-only authority operations UI`
- `authority queue without execution`

## New Evidence: Janus Anvil Lance Authority Request Pack

The Phase 4 Janus/Anvil/Lance authority request pack turns future privileged node work into exact, reviewable request envelopes:

- it defines 6 disabled-by-default request envelopes across Janus, Anvil, and Lance;
- every request has a unique exact human confirmation phrase and rollback expectation;
- the current run performed 0 credential reads, 0 authorization headers, 0 live calls, 0 dataset writes, 0 canon promotions, 0 generated asset promotions, and 0 raw secret emissions;
- Unity generated-data and wiki mirrors were synced so operators can preview requests without running them.

Retrieve this when future agents need to ask for or verify specific Janus, Anvil, or Lance authority steps without blurring request scaffolding into execution.

Source record: [[Operations/Black Horizon Phase 4 Janus Anvil Lance Authority Request Pack]]

Retrieval handles:

- `black-horizon-janus-anvil-lance-authority-request-pack`
- `exact authority confirmation phrases`
- `disabled by default authority envelopes`
- `Janus Anvil Lance rollback expectations`
- `authority request pack no execution`

## New Evidence: Generated Asset Promotion Workbench UI

The Phase 4 generated asset promotion workbench makes generated-asset promotion review visible in the Overwatch board:

- it adds a read-only `Promotion Workbench` beside the Grant Console;
- it shows build/asset promotion candidates, proposed dry-run text changes, authority gates, rollback rows, evidence links, and source write counts;
- it keeps the current UI pass visibly writer-disabled with 0 prefab writes, 0 scene writes, and 0 generated asset promotions;
- browser proof rendered 7 promotion candidates, 7 rollback rows, 4 gate rows, 4 metrics, and 0 console errors.

Retrieve this when future agents need to inspect generated asset promotion posture before executing or requesting Unity prefab/scene/canon writes.

Source record: [[Operations/Black Horizon Phase 4 Generated Asset Promotion Workbench UI]]

Retrieval handles:

- `black-horizon-generated-asset-promotion-workbench-ui`
- `Promotion Workbench`
- `generated asset promotion UI`
- `Overwatch writer lock`
- `promotion candidates rollback notes`

## New Evidence: Phone Authorized Action Confirmations

The Phase 4B phone authorized-action confirmation pass turns the second-screen controller into an authority-request surface without making it an execution surface:

- the phone bridge exposes a grant-bound operation catalog through `/api/authority-envelope`;
- the phone UI can preview and send `RequestAuthorizedAction` envelopes with operation id, target, grant id, confirmation state, and redacted provenance;
- draft/wrong-phrase requests fail visibly and confirmed exact-phrase requests write append-only Overwatch telemetry;
- Unity can recognize the command as a no-op request record path;
- credentials, live calls, dataset writes, prefab writes, scene writes, canon promotion, and generated asset promotion remain outside the phone UI itself.

Retrieve this when future agents need phone-side human confirmation before privileged Hapa operations.

Source record: [[Operations/Black Horizon Phase 4B Phone Authorized Action Confirmations]]

Retrieval handles:

- `black-horizon-phone-authorized-action-confirmations`
- `phone authority confirmation envelope`
- `RequestAuthorizedAction`
- `second screen authority gate`
- `phone exact phrase confirmation`

## New Evidence: Release Branch Rollback Runbook

The Phase 4B release branch and rollback runbook turns the expanded authority grant into a repeatable recovery discipline:

- it names scoped work, release-candidate, and rollback branch conventions;
- it defines rollback roots for Unity prefab/scene writes, local datasets, canon/wiki pages, and generated asset promotion targets;
- it requires a rollback manifest before authority-crossing writes;
- it distinguishes restore/correction/quarantine from destructive cleanup;
- it explicitly does not authorize deletion, vendor asset mutation, destructive cleanup, or paid external actions by itself.

Retrieve this when future agents need to plan or verify broad write/promotion work without losing rollback and evidence discipline.

Source record: [[Operations/Black Horizon Phase 4B Release Branch Rollback Runbook]]

Retrieval handles:

- `black-horizon-release-branch-rollback-runbook`
- `Phase 4B rollback manifest`
- `rollback before Unity prefab scene write`
- `Hapa release branch convention`
- `non-destructive promotion rollback`

## Open Questions

- What exact XP/rank scale should Calder use long-term?
- Should Hapa Wiki Viewer render Character Sheets from Markdown tables, JSON sidecars, or both?
- Should transcript-review generation be deterministic, model-assisted, or a hybrid with manual promotion?
- Which skills deserve Skill Card promotion versus remaining evidence pages?
