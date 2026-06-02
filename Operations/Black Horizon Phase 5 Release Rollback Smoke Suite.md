# Black Horizon Phase 5 Release Rollback Smoke Suite

Generated: `2026-05-31T21:12:58Z`

## Summary

- Rollback manifests: `6` total, `4` pass, `2` warn, `0` fail.
- Backup refs: `4/4` ready.
- Target refs: `10/10` currently visible.
- P5 artifacts: `6/6` ready.
- Smoke gates: `3` pass, `0` fail, `1` manual/skipped.
- Blocking failures: `0`.

## Smoke Gates

### prewrite-authority-redaction-gate

- Phase: `pre_write`
- Mode: `executable_or_file_backed`
- Status: `pass`
- Checks:
  - Confirm active grant id is present or legacy absence is called out.
  - Confirm no raw credential values appear in generated reports or frontend state.
  - Confirm rollback manifest exists before write or includes an equivalent created-before-write proof.

### postwrite-rollback-manifest-gate

- Phase: `post_write`
- Mode: `file_backed`
- Status: `pass`
- Checks:
  - Every rollback manifest has taskId, rollback instructions, and created-before-write proof.
  - Every expected backup path exists, or the manifest explicitly records that no prior target existed.
  - Current target paths are visible or explicitly warned as unavailable.

### generated-data-and-board-gate

- Phase: `post_write`
- Mode: `executable`
- Status: `pass`
- Checks:
  - Run `python3 hapa-fleet-compiler/generate_unity_generated_data_hub.py --check`.
  - Run `python3 hapa-fleet-compiler/generate_operator_telemetry_dashboard_v1.py --check`.
  - Run `node hapa-overwatch-kanban/bin/overwatch-kanban.mjs smoke hapa-black-horizon-mvp`.

### manual-playmode-and-real-device-gate

- Phase: `release_candidate`
- Mode: `manual`
- Status: `skipped_manual`
- Checks:
  - Run Unity Play Mode route visually after data regeneration.
  - Verify physical phone LAN QR/device controls with attached artifacts.
  - Do not execute rollback automatically; treat rollback as a human-commanded recovery plan.

## Rollback Readiness

| Task | Category | Status | Backups | Targets | Notes |
| --- | --- | --- | ---: | ---: | --- |
| `phase4b-anvil-lance-live-dataset-promotion` | `dataset` | `pass` | 2/2 | 2/2 | ready |
| `phase4b-asset-kit-prefab-library-promotion` | `unity_asset` | `pass` | 0/0 | 1/1 | ready |
| `phase4b-canon-orbit-artifact-promotion-pack` | `canon_wiki` | `pass` | 1/1 | 4/4 | ready |
| `phase4b-generated-ship-prefab-promotion-pipeline` | `unity_asset` | `pass` | 0/0 | 1/1 | ready |
| `phase4b-janus-worldstate-live-write-pilot` | `dataset` | `warn` | 1/1 | 1/1 | grantId absent in legacy rollback manifest |
| `phase4b-unity-persistence-promotion-pilot` | `unity_asset` | `warn` | 0/0 | 1/1 | grantId absent in legacy rollback manifest |

## P5 Artifact Checks

| Artifact | Status |
| --- | --- |
| `phase5_review_to_release_candidate_burn_down` | `pass` |
| `phase5_operator_alpha_demo_route` | `pass` |
| `phase5_unity_operator_alpha_scene_hardening` | `pass` |
| `phase5_live_telemetry_control_plane_alpha` | `pass` |
| `phase5_ship_card_deck_builder_alpha` | `pass` |
| `phase5_agent_crew_ops_console_alpha` | `pass` |

## Safety

- This suite verifies evidence and reports readiness only.
- It does not execute rollback, destructive cleanup, paid external actions, credential reads, or raw credential emission.
- Manual Unity Play Mode and physical-phone proof stay explicit manual gates.
