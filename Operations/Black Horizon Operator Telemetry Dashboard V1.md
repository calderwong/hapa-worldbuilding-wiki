---
title: Black Horizon Operator Telemetry Dashboard V1
type: operator-telemetry-dashboard
status: runtime snapshot / review-ready
truth_status: runtime_dashboard_snapshot
tags: [black-horizon, telemetry, dashboard, review-gate, phone, unity]
---

# Black Horizon Operator Telemetry Dashboard V1

A compact Hapa/Astros operator readout for board pressure, fleet/runtime health, generated-data integrity, phone bridge readiness, and authority boundaries.

## Status Chips

- `Board Events`: `1132` (runtime_verified) - Append-only event count at snapshot time.
- `Review Queue`: `53` (runtime_verified) - Cards ready for human Review Gate.
- `Fleet Nodes`: `10` (runtime_verified) - Read-only runtime node records.
- `Unknown/Offline Services`: `9` (blocked_or_unknown) - Visible unresolved service states.
- `Data Hub Ready`: `True` (runtime_verified) - Generated source/Unity data hashes are aligned.
- `Control Plane`: `linked` (runtime_verified) - Board and Unity consume the same normalized artifact.
- `Phone Bridge`: `linked` (runtime_verified) - Phone/WebSocket bridge local state.
- `Mutation Channels`: `0` (future_authority) - Repo/service/prefab/scene/canon/generated-asset mutation disabled.

## Board Pressure

- Events: `1132`
- Tasks: `140`
- Review: `53`
- Done: `83`
- Backlog: `1`
- Blocked: `3`
- Review pressure: `38%`
- Oldest review age hours: `32.75`

## Fleet Runtime

- Runtime nodes: `10`
- Ship cards: `10`
- Live state counts: `{"observed_ok": 7, "observed_warn": 3}`
- Service endpoint counts: `{"healthy": 1, "offline_or_unreachable": 3, "unknown_no_candidate": 6}`
- Capability counts: `{"auth_required": 1, "not_attempted": 9}`

## Generated Data

- Artifacts: `77`
- Unity copies: `75`
- Missing sources: `0`
- Mismatched Unity copies: `0`
- Operator ready: `true`

## Control Plane

- Lanes: `4`
- Node rows: `10`
- Live loopback surfaced: `true`
- Board linked: `true`
- Unity linked: `true`
- Raw credential values emitted: `0`

## Phone Bridge

- Bridge reachable: `true`
- Pairing ready: `true`
- Safe commands only: `true`
- Unity linked: `true`
- Session code: `19F7-3165`

## Next Action

- Recommended task: `hapa-black-horizon-mvp-source-roadmap-extract`
- Reason: Pull the remaining safe backlog card, then pause for human Review Gate acceptance.

## Operator Readouts

- The board is review-heavy; this is expected until a human accepts or revises review cards.
- The Phase 5 control plane is the shared Operator Alpha telemetry artifact for Unity and the board.
- Unknown/offline/auth-required node states are intentionally visible and are not treated as failures.
- The phone bridge is local visual/control intent only; session code is provenance, not authentication.
- Generated data is operator-ready only while missing sources and mismatched Unity copies remain zero.
- No dashboard panel grants mutation or promotion authority.

## Safety

- `authorityExpanded`: `false`
- `repositoryMutationEnabled`: `false`
- `serviceExecutionEnabled`: `false`
- `credentialAccessEnabled`: `false`
- `unityPrefabWriteEnabled`: `false`
- `unityPersistentSceneMutationEnabled`: `false`
- `canonPromotionEnabled`: `false`
- `generatedAssetPromotionEnabled`: `false`
- `serviceStartAttempted`: `false`
- `reviewGateStillRequired`: `true`

## Source Anchors

- Overwatch event log: `$HAPA_OVERWATCH_KANBAN_ROOT/data/hapa-black-horizon-mvp/events.ndjson`
- Node runtime state: `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/node_runtime_state.json`
- Unity generated data hub: `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/unity_generated_data_hub.json`
- Phase 5 live telemetry control plane: `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/phase5_live_telemetry_control_plane_alpha.json`
- Phone control fix report: `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/PHONE_CONTROL_WIRING_FIX_REPORT.md`
- Focus/interior readability report: `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/DEMO_FOCUS_INTERIOR_READABILITY_FIX_REPORT.md`
- Asset kit promotion protocol report: `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/ASSET_KIT_PROMOTION_PROTOCOL_REPORT.md`
- Operator onboarding content pack v2 report: `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/OPERATOR_ONBOARDING_CONTENT_PACK_V2_REPORT.md`
