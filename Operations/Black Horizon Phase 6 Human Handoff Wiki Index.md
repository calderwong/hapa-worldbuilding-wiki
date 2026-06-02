# Black Horizon Phase 6 Human Handoff Wiki Index

Generated: `2026-06-01T13:41:56Z`

This is the compact release-candidate handoff index for Operator Alpha. It intentionally links the proof archive instead of copying it, so humans can launch, demo, review, and decide next steps without losing truth-lane boundaries.

## Quick Start

- Board: [http://127.0.0.1:5181/](http://127.0.0.1:5181/)
- Unity project: `$HAPA_SPACE_ROOT`
- Launch script: [operator_alpha_launch.py]($HAPA_SPACE_ROOT/scripts/operator_alpha_launch.py)
- Instruction: Launch the Operator Alpha stack, run the Phase 6 demo flight script, then use Review Gate for decisions.

## Summary

- Sections: `10`
- Source links: `24`
- Required links missing: `0`
- Board events: `1132`
- Review cards: `53`
- Phase 6 safe open tasks: `0`
- Blocked phone tasks: `3`
- Blocking failures: `0`

## Handoff Sections

### Start Here

One-page RC context, current truth, board state, and protocol.

Operator use: Read this first, then launch only the surfaces named below.

- [Phase 6 Architecture Pass]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/PHASE6_ARCHITECTURE_PASS_AND_BACKLOG_REFILL_2026-06-01.md) `planning_refill`
- [MVP Next Steps]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/HAPA_BLACK_HORIZON_MVP_NEXT_STEPS.md) `verified_status`
- [MVP Next Tasks]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/HAPA_BLACK_HORIZON_MVP_NEXT_TASKS.md) `verified_status`

### Launch And Smoke

Start the Unity/bridge/board proof stack and verify it before any demo.

Operator use: Use the launch script and README/TESTING docs as the runtime path, not old chat instructions.

- [Operator Alpha Launch Script]($HAPA_SPACE_ROOT/scripts/operator_alpha_launch.py) `verified_runtime`
- [Hapa Space README]($HAPA_SPACE_ROOT/README.md) `verified_runtime`
- [Hapa Space Testing]($HAPA_SPACE_ROOT/TESTING.md) `verified_runtime`

### Human Demo Flight

Follow the RC cutline and demo script without reading the full archive.

Operator use: Run the flight script in order; keep truth-lane labels visible.

- [Phase 6 Release Candidate Cutline]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/phase6_release_candidate_cutline.json) `generated_proposal`; report: [PHASE6_RELEASE_CANDIDATE_CUTLINE_REPORT.md]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/PHASE6_RELEASE_CANDIDATE_CUTLINE_REPORT.md)
- [Phase 6 Human Demo Flight Script]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/phase6_human_demo_flight_script.json) `generated_proposal`; report: [PHASE6_HUMAN_DEMO_FLIGHT_SCRIPT_REPORT.md]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/PHASE6_HUMAN_DEMO_FLIGHT_SCRIPT_REPORT.md)
- [Phase 6 Operator Demo Recording Pack]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/phase6_operator_demo_recording_pack.json) `generated_proposal`; report: [PHASE6_OPERATOR_DEMO_RECORDING_PACK_REPORT.md]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/PHASE6_OPERATOR_DEMO_RECORDING_PACK_REPORT.md)

### Review Gate

Resolve review cards through evidence-linked human decisions.

Operator use: Use Review Gate decisions only for human review; do not batch-accept by script.

- [Phase 6 Review Burn-Down Evidence Pack]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/phase6_review_burn_down_evidence_pack.json) `generated_proposal`; report: [PHASE6_REVIEW_BURN_DOWN_EVIDENCE_PACK_REPORT.md]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/PHASE6_REVIEW_BURN_DOWN_EVIDENCE_PACK_REPORT.md)
- [Overwatch Kanban Protocol]($HAPA_OVERWATCH_KANBAN_ROOT/docs/OVERWATCH_KANBAN_PROTOCOL.md) `verified_protocol`
- [Overwatch Event Log]($HAPA_OVERWATCH_KANBAN_ROOT/data/hapa-black-horizon-mvp/events.ndjson) `verified_event`

### Phone Gate

Separate local/simulator proof from full physical-phone acceptance.

Operator use: Attach real-device screenshots or recordings before accepting physical-phone cards.

- [Phase 5 Physical Phone Controller Alpha Gate]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/phase5_physical_phone_controller_alpha_gate.json) `blocked`; report: [PHASE5_PHYSICAL_PHONE_CONTROLLER_ALPHA_GATE_REPORT.md]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/PHASE5_PHYSICAL_PHONE_CONTROLLER_ALPHA_GATE_REPORT.md)
- [Physical Phone Acceptance Pack]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/phase3b_phone_physical_acceptance_pack.json) `blocked`; report: [PHASE3B_PHONE_PHYSICAL_ACCEPTANCE_PACK_REPORT.md]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/PHASE3B_PHONE_PHYSICAL_ACCEPTANCE_PACK_REPORT.md)
- [Physical Phone Playtest Runbook]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/PHYSICAL_PHONE_PLAYTEST_RUNBOOK.md) `blocked`

### Generated Data

Use the manifest, hub, and telemetry to find evidence without duplicating it.

Operator use: Use this as the source map for Unity generated-data and wiki/Second Brain mirrors.

- [Phase 6 Generated Data Release Manifest]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/phase6_generated_data_release_manifest.json) `generated_proposal`; report: [PHASE6_GENERATED_DATA_RELEASE_MANIFEST_REPORT.md]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/PHASE6_GENERATED_DATA_RELEASE_MANIFEST_REPORT.md)
- [Unity Generated Data Hub]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/unity_generated_data_hub.json) `verified_runtime`
- [Operator Telemetry Dashboard]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/operator_telemetry_dashboard_v1.json) `verified_runtime`

### Unity Scene

Show what is actually visible and playable in Operator Alpha.

Operator use: Use this to confirm focus, interior, labels, docs viewer, and runtime polish.

- [Phase 6 Unity Play Mode Proof Refresh]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/phase6_unity_play_mode_proof_refresh.json) `verified_runtime`; report: [PHASE6_UNITY_PLAY_MODE_PROOF_REFRESH_REPORT.md]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/PHASE6_UNITY_PLAY_MODE_PROOF_REFRESH_REPORT.md)
- [Phase 6 Demo Scene Polish Pass]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/phase6_demo_scene_polish_pass.json) `verified_runtime`; report: [PHASE6_DEMO_SCENE_POLISH_PASS_REPORT.md]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/PHASE6_DEMO_SCENE_POLISH_PASS_REPORT.md)

### Cards And Canon

Explain card/orbit/crew-duty play without claiming unresolved canon ownership.

Operator use: Treat the current match transcript as proposal-only game-tuning evidence.

- [Phase 6 Canon Match Playtest Session]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/phase6_canon_match_playtest_session.json) `generated_proposal`; report: [PHASE6_CANON_MATCH_PLAYTEST_SESSION_REPORT.md]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/PHASE6_CANON_MATCH_PLAYTEST_SESSION_REPORT.md)

### Risk And Authority

Keep secrets, rollback, physical phone, and authority-crossing actions visible.

Operator use: Use the risk register before any authority-crossing action or public capture.

- [Phase 6 Risk Register And Rollback Pack]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/phase6_risk_register_and_rollback_pack.json) `generated_proposal`; report: [PHASE6_RISK_REGISTER_AND_ROLLBACK_PACK_REPORT.md]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/PHASE6_RISK_REGISTER_AND_ROLLBACK_PACK_REPORT.md)
- [Human Authorization Grant]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/HUMAN_AUTHORIZATION_GRANT_2026-05-31.md) `authority_capable`

### Next Actions

Separate human actions from autonomous heartbeat work.

Operator use: Use human actions for review and device proof; use autonomous work only when cards are ready or safe backlog.

- [Phase 6 Source Roadmap Extract Closeout]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/phase6_source_roadmap_extract_closeout.json) `generated_proposal`; report: [PHASE6_SOURCE_ROADMAP_EXTRACT_CLOSEOUT_REPORT.md]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/PHASE6_SOURCE_ROADMAP_EXTRACT_CLOSEOUT_REPORT.md)

## Human Action Items

- `run-operator-alpha-demo` (Human): Run one Operator Alpha demo flight - The RC is easiest to judge by the scripted route, not by browsing all proof files.
- `review-gate-burn-down` (Human): Use Review Gate on release candidates - The board currently has 53 review cards that require human evidence-linked decisions.
- `attach-physical-phone-proof` (Human): Attach real-device phone artifacts - 3 phone cards remain blocked until screenshots/recordings prove real-device orientation and safe commands.
- `decide-source-roadmap-card` (Human): Accept, defer, or supersede the Human-owned source-roadmap card - The source-roadmap closeout is evidence-linked, but the legacy card remains Human-owned.
- `capture-content-pass` (Human or capture agent): Capture or delegate the public demo recording - The recording pack names safe shots and forbidden claims, but no actual final video was captured by this handoff slice.

## Autonomous Heartbeat Items

- `phase6-safe-pull-queue` (empty): If empty, pause or delete the P6 heartbeat rather than polling a drained queue. Tasks: `none`
- `post-p6-architecture-pass` (defer_until_human_signal): Do not invent P7 breadth until the RC handoff and review pressure are understood. Tasks: `none`

## Do Not Claim Without Evidence

- full physical-phone acceptance without attached real-device artifacts
- unresolved artifact ownership
- unreviewed Review Gate decisions
- new canon, dataset, prefab, persistent scene, or generated-asset promotion without evidence and rollback notes

## Acceptance

- `linksRequiredPacks`: `True`
- `separatesHumanFromAutonomous`: `True`
- `mirrorsHaveStableTitles`: `True`
- `avoidsProofArchiveDuplication`: `True`
- `physicalPhoneAcceptanceNotClaimed`: `True`
- `reviewDecisionsExecuted`: `0`
- `missingRequiredLinkCount`: `0`
- `blockingFailures`: `[]`

## Safety

- `indexOnly`: `True`
- `credentialFilesRead`: `0`
- `authorizationHeadersSent`: `0`
- `liveServiceCallsMade`: `0`
- `datasetWritesMade`: `0`
- `prefabWritesMade`: `0`
- `persistentSceneWritesMade`: `0`
- `canonPromotionsMade`: `0`
- `generatedAssetPromotionsMade`: `0`
- `reviewGateDecisionsMade`: `0`
- `physicalPhoneAcceptanceClaimed`: `False`
- `destructiveCleanup`: `False`
- `paidExternalActions`: `False`
- `rawCredentialValuesEmitted`: `0`
