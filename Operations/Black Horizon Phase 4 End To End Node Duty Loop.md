---
title: Black Horizon Phase 4 End To End Node Duty Loop
type: operator-proof-route
status: review-ready
truth_status: operator_ready_readonly_node_duty_loop
tags: [black-horizon, phase4, telemetry, duty-loop, overwatch]
---

# Black Horizon Phase 4 End To End Node Duty Loop

Show one complete repository-to-ship duty loop: focus, interior, panel, read-only duty, replay feedback, orbit progress, board evidence.

Target node: `hapa-telemetry-node` / `AWACS Telemetry Picket`.

## Route

### 1. Select Telemetry Ship

- Truth lane: `verified_runtime`
- Runtime view: Unity Play Mode / fleet overview
- Operator action: Select `hapa-telemetry-node` from the fleet as the AWACS Telemetry Picket.
- Expected feedback: Node card identifies the repository-derived ship, rarity, class, and live observation status.
- Source data: `node_runtime_state, phase4_operator_demo_capture_v1`

### 2. Focus Selected Ship

- Truth lane: `verified_runtime`
- Runtime view: Unity Play Mode / Focus camera
- Operator action: Trigger FocusSelectedShip for the selected node.
- Expected feedback: Camera centers the selected ship and keeps the readable node card in frame.
- Source data: `phase4_operator_demo_capture_v1, PHASE4_UNITY_DATAHUB_OPERATOR_HUD_REPORT.md`

### 3. Enter Sensor Deck

- Truth lane: `verified_runtime`
- Runtime view: Unity Play Mode / Interior mode
- Operator action: Enter the `Sensor Deck` interior and face the runtime panel cluster.
- Expected feedback: Room marker shows `Sensor Deck` and duty hint `Health patrol`.
- Source data: `room_panel_presets`

### 4. Inspect Runtime State Panel

- Truth lane: `verified_runtime`
- Runtime view: Unity Play Mode / Sensor Deck runtime panel
- Operator action: Open `Runtime State`.
- Expected feedback: Generated local runtime observations, refresh status, and repo health signals.
- Source data: `node_runtime_state.json`

### 5. Play Read-Only Duty Card

- Truth lane: `verified_runtime`
- Runtime view: Unity Play Mode / node telemetry surface after PlayNodeDutyCard
- Operator action: Play `repo-status-check` through `HapaInputRouter`.
- Expected feedback: main / c1e91229dada / 2 status lines
- Source data: `local git command, node_runtime_state`

### 6. Show Crew Replay Effect

- Truth lane: `verified_runtime`
- Runtime view: Unity Play Mode / ship activity replay surface
- Operator action: Show the duty result as a visual-only crew station log or ship activity pulse.
- Expected feedback: Current git observation: 2 status line(s), safe to inspect but owner review is still needed before edits.
- Source data: `crew_duty_replay`

### 7. Show Orbit Progress Feedback

- Truth lane: `generated_proposal`
- Runtime view: Unity Play Mode / epic clock and artifact pressure surface
- Operator action: Translate the duty proof into proposal-only orbit/progress feedback.
- Expected feedback: Proposal-only orbit feedback maps this duty proof to phase 43.9 degrees with time-dilation multiplier 1.686.
- Source data: `phase3b_orbit_epic_progress_binding_v2`

### 8. Hand Off Board Evidence

- Truth lane: `verified_event`
- Runtime view: Overwatch board / task evidence links
- Operator action: Open `phase4-end-to-end-node-duty-loop` and show the start/checkpoint/review evidence links.
- Expected feedback: Board card carries append-only start and acceptance events plus generated report links.
- Source data: `hapa-overwatch-kanban events.ndjson`

### 9. Name Safety Boundary

- Truth lane: `verified_runtime`
- Runtime view: Unity Play Mode / safety panel or generated report
- Operator action: Open `Safety Boundary` or cite the generated safety report before closing.
- Expected feedback: Telemetry duties are inspection-only; no credentials, services, repositories, prefabs, or scenes are mutated.
- Source data: `OVERWATCH_KANBAN_PROTOCOL.md`

## Duty Card

- Duty: `repo-status-check`
- Status: `passed`
- Command safety: `read_only`
- Output: main / c1e91229dada / 2 status lines

## Replay And Orbit Feedback

- Replay event: `runtime-hapa-telemetry-node-repo-status-check`
- Replay safety: `visual_only`
- Orbit feedback: Proposal-only orbit feedback maps this duty proof to phase 43.9 degrees with time-dilation multiplier 1.686.

## Board Evidence

- Task: `phase4-end-to-end-node-duty-loop`
- Events: `5`
- `evt_1780200971420_69a8bdde` `task_created` `None`
- `evt_1780205458932_70fa1419` `task_moved` `in_progress`
- `evt_1780205468111_d16f7b9e` `task_comment` `Starting implementation. Scope: generated end-to-end selected-node duty loop for one target node, tying source data, runtime panel, read-only duty card, replay/orbit feedback, and board evidence into an operator-demo route. All observations remain read-only; no service/repo/prefab/scene mutation will be performed.`
- `evt_1780205869099_9232298a` `task_comment` `Acceptance verified: generated route links hapa-telemetry-node source data, Sensor Deck runtime panel, read-only repo-status-check duty card, visual-only crew replay, proposal-only orbit/progress feedback, and board evidence handoff. Checks passed for generator, py_compile, data hub, and board smoke; no repo/service/prefab/scene/dataset/canon/generated-asset mutation was performed.`
- `evt_1780205872870_bacd907c` `task_moved` `review`

## Acceptance

- `documentedRouteHasSourceData`: `true`
- `hasRuntimePanel`: `true`
- `hasReadOnlyDutyCard`: `true`
- `hasReplayEffect`: `true`
- `hasOrbitProgressFeedback`: `true`
- `hasBoardEvidenceLink`: `true`
- `allNodeServiceObservationsReadOnly`: `true`
- `suitableForOperatorDemoCapture`: `true`

## Safety

- `credentialReadPerformed`: `false`
- `liveServiceCallPerformed`: `false`
- `serviceStarted`: `false`
- `repoMutationPerformed`: `false`
- `datasetWritePerformed`: `false`
- `prefabWritePerformed`: `false`
- `persistentSceneMutationPerformed`: `false`
- `canonPromotionPerformed`: `false`
- `generatedAssetPromotionPerformed`: `false`
- `allObservationsReadOnly`: `true`

## Source Anchors

- Node runtime state: `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/node_runtime_state.json`
- Room panel presets: `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/room_panel_presets.json`
- Crew duty replay: `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/crew_duty_replay.json`
- Orbit epic progress binding v2: `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/phase3b_orbit_epic_progress_binding_v2.json`
- Phase 4 operator demo capture v1: `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/phase4_operator_demo_capture_v1.json`
- Phase 4 operator demo capture report: `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/PHASE4_OPERATOR_DEMO_CAPTURE_V1_REPORT.md`
- Phase 4 Unity datahub operator HUD report: `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/PHASE4_UNITY_DATAHUB_OPERATOR_HUD_REPORT.md`
- MVP next tasks: `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/HAPA_BLACK_HORIZON_MVP_NEXT_TASKS.md`
- Overwatch Kanban protocol: `$HAPA_OVERWATCH_KANBAN_ROOT/docs/OVERWATCH_KANBAN_PROTOCOL.md`
