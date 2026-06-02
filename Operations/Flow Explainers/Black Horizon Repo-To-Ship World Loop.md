---
title: Black Horizon Repo-To-Ship World Loop
type: flow-explainer
status: active
created: 2026-05-30
source: $HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept
tags:
  - operations
  - black-horizon
  - repo-to-ship
  - unity
  - janus
  - cards
  - second-brain
  - lore-safe
related:
  - "[[Canon/World Bible]]"
  - "[[Canon/Living Canon Map]]"
  - "[[Operations/Hapa Protocol Standards]]"
  - "[[Operations/Black Horizon MVP Phase 2 Post-Mortem And Priority Refill]]"
  - "[[Operations/Flow Explainers/Overwatch Multi-Agent Kanban Orchestration]]"
  - "[[Skills/Second Brain Operating Stack]]"
---

# Black Horizon Repo-To-Ship World Loop

## Objective

Convert Hapa repositories into playable world objects without losing truth boundaries: repo facts become ship stats, cards, rooms, duties, crew context, and orbit state; Overwatch preserves append-only work memory; Unity renders the world; Janus is the next durable world-state kernel; Anvil/Lance eventually promote reviewed cards into the card/index layer.

This flow is the lore/wiki/Second Brain record for the Black Horizon MVP. It explains how the game metaphor should stay attached to verified local source truth instead of drifting into unreviewed lore inflation.

## Source Anchors

- World Bible: Cards are memory, quest, artifact, and interface; sovereign memory is append-only; Love, Truth, and Conviction produce Safety.
- Living Canon Map: Hapa has truth-status lanes for lived/project history, technical protocol, mythopoetic lore, game/story layer, and speculative future.
- Hapa Protocol Standards: protocols need UI/API/CLI/DATA parity, source truth hierarchy, testable smoke output, writeback, and explicit separation of verified fact from inference.
- Phase 2 MVP proof: the current board has `313` append-only events, `56` tasks, `35` review cards, `4` ready cards, `7` backlog cards, and `0` blocked. The latest Unity smoke report before this docs-only sync verified the repo-to-ship scene with `10` spawned ships and no failures; the orbit clock sidecar has since been resynced to `313` board events.

## Truth-Status Lanes

| Lane | What It Can Say | What It Cannot Say |
| --- | --- | --- |
| Verified runtime fact | Local files, generated JSON, board events, smoke output, browser/API checks, Unity reports. | That a node is live, healthy, or authorized unless a live endpoint/check proves it. |
| Technical protocol | Deterministic mapping rules, schemas, commands, parity surfaces, record owners, and safety gates. | That a future bridge has already been implemented. |
| MVP inference | Design meaning from repo shape, role, dependencies, rooms, duties, and ship class. | That inferred ship identity is canon gameplay balance. |
| Mythopoetic/game layer | Black holes, stations, artifact contest, orbit clock, fleet crew, cards, and duties as teaching metaphors. | That lore beats are verified historical or operational facts. |
| Speculative future | Janus live world-state, Anvil/Lance card promotion, physical phone table controls, match loop, AI fleet generation. | That future authority, mutation, or deployment exists today. |

## Participating Nodes

- `Human`: sets priority, reviews outcomes, and owns acceptance decisions.
- `hapa-overwatch-kanban`: append-only coordination memory, review gate, task state, communication, and telemetry.
- `hapa-fleet-compiler`: deterministic repo-to-ship compiler, manifests, ship cards, stats, runtime state, and orbit clock.
- `hapa-space`: Unity scene/runtime that renders ships, interiors, cards, and Black Horizon world feedback.
- `Hapa Worldbuilding Wiki`: canonical protocol/lore-safe explanation.
- `Hapa Second Brain`: retrieval memory for future agents converting nodes into world objects.
- `hapa-janus-world-node`: future durable world-state kernel for ship/node/match snapshots.
- `hapa-anvil-node`: future card forge/evaluator for reviewed ship cards.
- `hapa-lance-node`: future retrieval/index projection for ship cards, wiki chunks, and world-state records.
- `hapa-lore-node`: future chronicle/search memory for decisions and demo history.

## Route Script

1. `Human -> Overwatch [UI]`: The human frames the desired playable operating metaphor and names the MVP goal.
2. `Overwatch -> Kanban Event Log [DATA]`: Overwatch records task cards, agent starts, checkpoints, review gates, and telemetry as append-only events.
3. `hapa-fleet-compiler -> Repo Facts [CLI|DATA]`: The compiler reads local node map, repo paths, generated metrics, and existing reports.
4. `Repo Facts -> Ship Definitions [DATA]`: Deterministic rules convert node role, repo shape, proof state, and duty pressure into ship class, stats, rooms, crew slots, and card drafts.
5. `Ship Definitions -> Unity World [DATA|UI]`: Unity consumes generated data and renders ships, interiors, cards, sockets, orbit lanes, stations, black holes, artifact markers, and safe controls.
6. `Overwatch -> Orbit Clock [DATA]`: Board progress becomes the epic clock and time-dilation state for Black Horizon, while human review remains outside automatic completion.
7. `Unity/Phone -> Safe Command Router [UI|API]`: Local, WebSocket, and phone-deck controls can route visual commands and safe duties, but cannot mutate repos, services, prefabs, scenes, credentials, or generated asset promotion state.
8. `Reviewed Ship/Card Records -> Janus/Anvil/Lance [DATA]`: Future accepted snapshots should flow into Janus as world-state events, Anvil as reviewed card artifacts, and Lance as retrieval/index projections.
9. `Overwatch/Wiki/Second Brain -> Future Agents [DATA]`: The protocol writes back durable evidence so future agents can retrieve the route instead of reinventing it.

## Blue Architect Explanation

The repo-to-ship loop begins with a human intent, not with a generator. The human names a feeling and an operational need: Hapa should become explorable, memorable, and playable without pretending the game layer has authority over the real system. Overwatch catches that intent as tasks, start events, progress notes, smoke results, and review gates. This makes the dream accountable.

The compiler is the translation engine. It should read local repo and node facts before it invents anything. A repository can become a spacecraft because it has shape: purpose, role, dependencies, files, duties, health signals, review pressure, and relationships. Those inputs become stats, rooms, crew slots, duties, and card drafts, but the generated values remain projections until reviewed.

Unity is the teaching surface. It can show ships orbiting Black Horizon, rooms inside nodes, control sockets, phone-card commands, artifact pressure, and crew duties. It should help humans understand the Hapa ecosystem through space and motion. It should not claim live service health, deployment authority, prefab promotion, or repo mutation unless those are proven through a separate authorized path.

Janus, Anvil, and Lance are future record owners, not current runtime authority. Janus should eventually remember accepted world events and ship/match snapshots. Anvil should evaluate and forge reviewed Hapa Cards. Lance should index those cards, wiki chunks, and world-state records so later agents can retrieve them. Until those bridges exist, this page keeps the future path visible without promoting it as current runtime behavior.

## Flow Card

- `verb`: PROJECT
- `type`: Repo-To-World Conversion
- `rank`: Legendary
- `grade`: A-
- `description`: Converts Hapa repositories into lore-safe ships, cards, rooms, duties, and world-state proposals while preserving source truth and human review gates.
- `effect`: Lets a player/operator learn the Hapa node ecosystem as a fleet without granting game objects real mutation authority.
- `risk`: If generated ship identity is treated as verified fact, the game layer can obscure repo truth or imply unsafe authority.

Stats:

- impact: 10
- reliability: 7
- complexity: 8
- cost: 5
- speed: 7
- teaching: 10

## Record Rule

- `hapa-overwatch-kanban` owns coordination events, review gates, task state, and proof checkpoints.
- `hapa-fleet-compiler` owns generated manifests, ship cards, stat profiles, runtime-state projections, and orbit clock sidecars.
- `hapa-space` owns Unity runtime visualization and smoke reports.
- `Hapa Worldbuilding Wiki` owns canonical explanation and truth-status separation.
- `Hapa Second Brain` owns retrieval memory and future-agent context.
- `hapa-janus-world-node` should own accepted world-state events after the bridge exists.
- `hapa-anvil-node` should own reviewed card forging after export exists.
- `hapa-lance-node` should own retrieval/index projections after card/world records exist.

## Failure Modes

- Lore inflation: mythic framing is promoted as verified runtime behavior.
- Authority bleed: visual commands imply repo, service, credential, scene, prefab, or asset-promotion authority.
- Stale proof: board events or Unity smoke counts drift from generated sidecars without a checkpoint.
- Card drift: draft ship cards become treated as first-class Hapa Cards before Anvil/Lance review.
- Janus gap: Unity appears to be the durable world kernel before Janus has accepted snapshots.
- Human-review bypass: review cards move to done without the Review Gate and evidence note.

## Retrieval Note

Future agents should retrieve this flow when asked to:

- convert Hapa nodes or repositories into ships, stations, buildings, cards, or rooms;
- explain why the Black Horizon MVP matters beyond a Unity scene;
- add Janus world-state events for ships or matches;
- export ship cards into Anvil/Lance;
- design phone/card controls that interact with a 3D Hapa world;
- distinguish verified repo truth, inferred game mapping, mythopoetic canon, and speculative future mechanics.

Use this exact handle: `black-horizon-repo-to-ship-world-loop`.
