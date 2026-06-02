---
title: Black Horizon Phase 4 Operator Demo Capture V1
type: operator-demo-capture-route
status: review-ready
truth_status: operator_demo_capture_route
tags: [black-horizon, phase4, demo, phone, board, authority]
---

# Black Horizon Phase 4 Operator Demo Capture V1

Record a human-safe walkthrough of the Unity fleet, phone second screen, board review, and authority dry-run loop.

Truth rule: show runtime proof when it exists, call proposals proposals, call future authority future authority, and use fallbacks instead of overclaiming.

## Route Beats

### 1. Fleet Overview

- Truth lane: `runtime_verified`
- Exact view: Unity Play Mode / Black Horizon fleet table wide view.
- Operator action: Start on the full board: two black holes, two stations, artifact, orbit lanes, epic clock, and ten node ships visible.
- Expected proof: The viewer can see the canon table, all fleet ships are spawned, and labels are readable enough to orient without opening a terminal.
- Failure fallback: Use the latest full-smoke JSON and the generated data hub instead of claiming fresh visual proof.
- Narration: This is the Hapa ecosystem rendered as a fleet orbiting the Black Horizon conflict clock.
- No-go: Do not call this a finished game scene; label it as runtime prototype proof.

### 2. Focus Selected Ship

- Truth lane: `runtime_verified`
- Exact view: Unity Play Mode / selected node Focus camera, preferably telemetry or dev proto.
- Operator action: Select one ship, trigger Focus, and hold on the node card long enough for repo identity, class, stat profile, and provenance to read.
- Expected proof: Selected ship is centered, giant overlapping labels are avoided, and node card stats/provenance are visible.
- Failure fallback: Switch to the board report and identify the known focus/interior polish follow-up before continuing.
- Narration: A repository becomes a ship: its purpose, size, maintenance pressure, and dependencies become readable game properties.
- No-go: Do not show broken Focus framing without naming it as a known visual QA gap.

### 3. Enter Interior

- Truth lane: `runtime_verified`
- Exact view: Unity Play Mode / Interior mode after desktop or phone Interior command.
- Operator action: Enter the selected ship, look at room wayfinding markers, deck boundary, gravity behavior, panels, sockets, and readable cockpit surfaces.
- Expected proof: Interior is walkable enough to explain workflow-as-room, with no oversized telemetry text covering the whole frame.
- Failure fallback: Use runtime interior cockpit contract screenshots/report copy and mark live interior capture as needs polish.
- Narration: Node capabilities become rooms and control panels; work can be staged inside the ship instead of inside a spreadsheet.
- No-go: Do not claim final navigation, collision, lighting, or art quality.

### 4. Node Duty Proof

- Truth lane: `runtime_verified`
- Exact view: Unity Play Mode / selected node telemetry surface or room panel after PlayNodeDutyCard.
- Operator action: Play one safe duty card such as repo-status-check or Telemetry Patrol and show result provenance on the node surface.
- Expected proof: The duty result is read-only, timestamped or source-labeled, and visibly attached to the selected node.
- Failure fallback: Show generated node_runtime_state.json or operator telemetry dashboard instead of implying a live duty ran.
- Narration: Crew duties are the bridge between real Hapa maintenance and replayable in-world action.
- No-go: Do not imply repo mutation, service execution, or credential access occurred during the demo duty.

### 5. Phone Second Screen

- Truth lane: `runtime_verified`
- Exact view: Phone browser at http://127.0.0.1:5192 or LAN QR/session view, plus Unity acknowledgement surface.
- Operator action: Show QR/session pairing, phone deck load, Focus, Interior, Exit, orientation/motion state, and one safe card command.
- Expected proof: Phone commands are target-aware, unsupported commands reject visibly, and motion/orientation data remains bounded and non-authoritative.
- Failure fallback: Use local simulator proof and keep full physical-device acceptance unclaimed unless human phone artifacts are attached.
- Narration: The phone is both a controller and a Hapa card deck, but it still routes through safe, inspectable command envelopes.
- No-go: Do not show private notifications, browser profiles, personal tabs, or sensor prompts with sensitive context.

### 6. Board Review

- Truth lane: `runtime_verified`
- Exact view: Overwatch board at http://127.0.0.1:5181, Gate Console and Review Decision form.
- Operator action: Open the board, show evidence-linked cards, ready/review counts, note starters, and the read-only handoff into human Review Gate decisions.
- Expected proof: The viewer sees the board as the source of work state, evidence, and human decision flow.
- Failure fallback: Use board smoke JSON and the review workbench report if the UI is unavailable.
- Narration: The game loop does not bypass project management; it makes work state visible and replayable.
- No-go: Do not execute review decisions unless the human explicitly asks during the recording.

### 7. Authority Dry-Run

- Truth lane: `future_authority`
- Exact view: Generated authority ledger/report, promotion workbench, or in-scene authority status surface.
- Operator action: Show a text-only dry-run operation with grant id, target, mode, expected evidence, rollback note, and redaction posture.
- Expected proof: Credential access, live calls, dataset writes, prefab/scene writes, canon promotion, and generated asset promotion are shown as scoped authority operations requiring evidence.
- Failure fallback: Use the generated authority ledger report and state that no live privileged operation was demonstrated in this capture.
- Narration: Authority can be granted without becoming invisible; privileged actions get an operation id, evidence, and rollback trail.
- No-go: Do not display credentials, tokens, private terminals, raw request headers, or unreviewed success claims.

### 8. Closing Fleet Promise

- Truth lane: `lore_frame`
- Exact view: Return to Unity fleet overview with board or phone visible as supporting surface.
- Operator action: Close by reconnecting repositories, ships, crew duties, cards, phone deck, board review, and controlled promotion.
- Expected proof: The viewer can repeat the MVP thesis in one sentence: Hapa nodes become ships, work becomes duties, and review decides what becomes real.
- Failure fallback: End on the generated capture checklist and identify the next P4 card instead of forcing a weak visual close.
- Narration: This is the prototype shape: a project management system you can walk through, play, review, and improve from inside the world.
- No-go: Do not promise production readiness, canon finality, or multiplayer readiness.

## Capture Checklist

- `capture-01-fleet-overview`: Unity Play Mode / Black Horizon fleet table wide view. Proof: The viewer can see the canon table, all fleet ships are spawned, and labels are readable enough to orient without opening a terminal. Fallback: Use the latest full-smoke JSON and the generated data hub instead of claiming fresh visual proof.
- `capture-02-focus-selected-ship`: Unity Play Mode / selected node Focus camera, preferably telemetry or dev proto. Proof: Selected ship is centered, giant overlapping labels are avoided, and node card stats/provenance are visible. Fallback: Switch to the board report and identify the known focus/interior polish follow-up before continuing.
- `capture-03-enter-interior`: Unity Play Mode / Interior mode after desktop or phone Interior command. Proof: Interior is walkable enough to explain workflow-as-room, with no oversized telemetry text covering the whole frame. Fallback: Use runtime interior cockpit contract screenshots/report copy and mark live interior capture as needs polish.
- `capture-04-node-duty-proof`: Unity Play Mode / selected node telemetry surface or room panel after PlayNodeDutyCard. Proof: The duty result is read-only, timestamped or source-labeled, and visibly attached to the selected node. Fallback: Show generated node_runtime_state.json or operator telemetry dashboard instead of implying a live duty ran.
- `capture-05-phone-second-screen`: Phone browser at http://127.0.0.1:5192 or LAN QR/session view, plus Unity acknowledgement surface. Proof: Phone commands are target-aware, unsupported commands reject visibly, and motion/orientation data remains bounded and non-authoritative. Fallback: Use local simulator proof and keep full physical-device acceptance unclaimed unless human phone artifacts are attached.
- `capture-06-board-review`: Overwatch board at http://127.0.0.1:5181, Gate Console and Review Decision form. Proof: The viewer sees the board as the source of work state, evidence, and human decision flow. Fallback: Use board smoke JSON and the review workbench report if the UI is unavailable.
- `capture-07-authority-dry-run`: Generated authority ledger/report, promotion workbench, or in-scene authority status surface. Proof: Credential access, live calls, dataset writes, prefab/scene writes, canon promotion, and generated asset promotion are shown as scoped authority operations requiring evidence. Fallback: Use the generated authority ledger report and state that no live privileged operation was demonstrated in this capture.
- `capture-08-closing-promise`: Return to Unity fleet overview with board or phone visible as supporting surface. Proof: The viewer can repeat the MVP thesis in one sentence: Hapa nodes become ships, work becomes duties, and review decides what becomes real. Fallback: End on the generated capture checklist and identify the next P4 card instead of forcing a weak visual close.

## Phone Proof

- Bridge URL: `http://127.0.0.1:5192/`
- Accepted commands to show: `FocusSelectedShip, Interior, Exit, PlayNodeDutyCard, MotionFocus`
- Full physical-device acceptance still needs attached human phone artifacts.

## Board Proof

- Board URL: `http://127.0.0.1:5181/`
- Board snapshot: `861` events, `111` tasks, `4` ready, `3` review, `21` backlog.

## Authority Boundary

- Demonstrates: dry-run and evidence posture unless a separately scoped live operation is recorded with redacted evidence
- Never show credentials, tokens, private terminals, raw authorization headers, or personal browser/profile surfaces.

## Safety

- `credentialsIncluded`: `false`
- `privateTerminalsIncluded`: `false`
- `privateBrowserDataIncluded`: `false`
- `unreviewedAuthorityClaimsIncluded`: `false`
- `liveServiceSuccessClaimedWithoutEvidence`: `false`
- `datasetWriteClaimedWithoutEvidence`: `false`
- `prefabOrSceneWriteClaimedWithoutEvidence`: `false`
- `canonPromotionClaimedWithoutEvidence`: `false`
- `generatedAssetPromotionClaimedWithoutEvidence`: `false`
- `fallbackRule`: `If a live visual fails, cite the exact report/smoke source and mark the beat as deferred instead of overclaiming.`

## Source Anchors

- Phase 4 post-mortem and backlog refill: `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/PHASE4_POST_MORTEM_AND_BACKLOG_REFILL_2026-05-31.md`
- Demo route visual QA v2: `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/PHASE3B_DEMO_ROUTE_VISUAL_QA_V2_REPORT.md`
- Cross-device replay capture protocol: `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/PHASE3B_CROSS_DEVICE_REPLAY_CAPTURE_PROTOCOL_REPORT.md`
- Phone control wiring fix: `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/PHONE_CONTROL_WIRING_FIX_REPORT.md`
- Operator onboarding content pack v2: `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/OPERATOR_ONBOARDING_CONTENT_PACK_V2_REPORT.md`
- Phase 4 review burn-down decision workbench: `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/PHASE4_REVIEW_BURN_DOWN_DECISION_WORKBENCH_REPORT.md`
- Phase 4B authority operation ledger: `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/PHASE4B_AUTHORITY_OPERATION_LEDGER_REPORT.md`
- Human authorization grant: `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/HUMAN_AUTHORIZATION_GRANT_2026-05-31.md`
- Operator telemetry dashboard v1: `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/OPERATOR_TELEMETRY_DASHBOARD_V1_REPORT.md`

## Verification Summary

- Route beats: `8`
- Required beat coverage: `7/7`
- Checklist items: `8`
- Source anchors verified: `9/9`
- Forbidden claims included: `0`
- Ready for operator capture: `true`
