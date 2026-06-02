# Phase 4 Agent Crew Duty Replay UI

Status: review-ready

## What changed

- Added a Unity-facing runtime visual UI contract for crew duty replay timeline panels.
- Contract covers `10` ship interiors with `26` visible replay timeline items.
- Replay items carry `26` board/runtime evidence handles and `26` truth-status labels.
- Runtime panels are visual-only and do not add job, automation, or service execution authority.

## Acceptance

- Minimum visible interior panels: `2`.
- Safe replay only: `True`.
- Job execution enabled: `False`.
- Automation execution enabled: `False`.
- Service execution enabled: `False`.

## Evidence

- Generated contract: `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/phase4_agent_crew_duty_replay_ui.json`.
- Unity generated copy: `$HAPA_SPACE_ROOT/Assets/HapaBlackHorizon/Data/Generated/phase4_agent_crew_duty_replay_ui.json`.
- Runtime source: `$HAPA_SPACE_ROOT/Assets/HapaBlackHorizon/Scripts/Runtime/HapaNodeControlTelemetry.cs`.
- Batch verifier report: `/tmp/hapa_red_green_scene_wiring_report.json`.
