# Phase 6 Risk Register And Rollback Pack

Generated: `2026-06-01T13:41:55Z`

This pack is the Release Candidate Flight safety map. It groups risks by required demo/release areas and records the mitigation, fallback, and rollback route for each high-risk item.

## Summary

- Risks: `14`
- Groups: `8`
- Rollback routes: `8`
- High / medium / low: `9` / `4` / `1`
- Authority-crossing risks: `6`
- Blocked risks: `1`
- Missing evidence: `0`
- Physical-phone acceptance claimed: `false`
- Blocking failures: `0`

## Groups

- `unity-runtime` (Unity): `1` risks. Keep Focus, interior, generated-data loading, and proof scenes readable and reproducible.
- `phone-physical` (phone): `1` risks. Preserve the hard line between local/simulated bridge proof and attached real-device proof.
- `board-review` (board): `3` risks. Keep append-only coordination, review pressure, and task state honest.
- `generated-data` (generated data): `1` risks. Prevent hub, manifest, telemetry, and Unity copy drift from undermining the RC archive.
- `live-services` (live services): `2` risks. Use read-only probes and authority grants without hiding offline/auth-required/unknown states.
- `authority-writes` (authority): `4` risks. Make scoped credential, dataset, prefab, scene, canon, and generated-asset writes reversible and evidenced.
- `capture-content` (capture): `1` risks. Keep public-facing demo capture safe, readable, and truth-labeled.
- `human-handoff` (handoff): `1` risks. Reduce launch confusion by pointing humans to a small, stable RC route instead of the whole archive.

## High Risks

### p6-risk-phone-physical-acceptance-gap

- Group: `phone-physical`
- Status: `blocked_external_artifact`
- Mitigation: Keep physical-device acceptance explicitly blocked in the RC cutline, demo script, recording pack, and board.
- Fallback: Use local bridge, QR, controls, and simulated motion proof as partial second-screen evidence only.
- Rollback: `phone-blocker-preserve`

### p6-risk-focus-interior-regression

- Group: `unity-runtime`
- Status: `mitigated_runtime_proof`
- Mitigation: Use the Phase 6 play-mode proof refresh and demo scene polish verifier as the current readability gate.
- Fallback: Show the report-backed proof shot and call any live regression visual polish debt rather than hiding it.
- Rollback: `generated-data-rerun`

### p6-risk-review-pressure-overclaim

- Group: `board-review`
- Status: `mitigated_review_gate`
- Mitigation: Use review burn-down groups and the Review Gate boundary; keep automated cards in review until explicit acceptance or directed policy changes.
- Fallback: Present review cards as evidence-ready candidates, not completed product claims.
- Rollback: `board-correction`

### p6-risk-generated-data-refresh-cycle

- Group: `generated-data`
- Status: `mitigated_check_sequence`
- Mitigation: Omit unstable self-reference hashes where documented, regenerate in dependency order, and run every --check after board events settle.
- Fallback: Rerun generated data and hub manifests without manual editing until checks converge.
- Rollback: `generated-data-rerun`

### p6-risk-secret-leak

- Group: `live-services`
- Status: `controlled_by_redaction_harness`
- Mitigation: Use credential profile references, redaction harness checks, and no raw-response storage before publishing evidence.
- Fallback: Discard or regenerate affected artifacts and keep the proof claim blocked until secret-free evidence exists.
- Rollback: `secret-redaction-republish`

### p6-risk-prefab-scene-persistence-regression

- Group: `authority-writes`
- Status: `requires_rollback_manifest`
- Mitigation: Require rollback-before-write evidence, Unity compile/test proof, and generated asset lineage for every persistent Unity promotion.
- Fallback: Keep the RC demo on runtime/generated-data artifacts and defer Unity persistence until recovery proof is clean.
- Rollback: `unity-prefab-scene-rollback`

### p6-risk-dataset-promotion-inconsistency

- Group: `authority-writes`
- Status: `requires_backup_readback`
- Mitigation: Write only scoped records with backup manifests, readback evidence, and source hash links.
- Fallback: Restore the previous local backup and keep the generated proposal source as the canonical review artifact.
- Rollback: `dataset-restore`

### p6-risk-canon-overclaim

- Group: `authority-writes`
- Status: `controlled_by_cutline`
- Mitigation: Use the RC cutline and canon promotion pack to separate canon claims from proposal-only playtest data.
- Fallback: Append a canon supersede note and route tuning outcomes into scoped backlog cards.
- Rollback: `canon-supersede-note`

### p6-risk-capture-private-or-misleading-screen

- Group: `capture-content`
- Status: `controlled_by_recording_pack`
- Mitigation: Follow the recording pack safe-screen rules and show one claim per shot with visible truth-lane overlays.
- Fallback: Discard unpublished footage and use generated report shots or captions for the affected segment.
- Rollback: `capture-discard-regenerate`

## Rollback Routes

- `generated-data-rerun`: Generated Data Rerun (4 steps)
- `unity-prefab-scene-rollback`: Unity Prefab/Scene Rollback (3 steps)
- `dataset-restore`: Dataset Restore (3 steps)
- `canon-supersede-note`: Canon Supersede Note (3 steps)
- `board-correction`: Append-Only Board Correction (3 steps)
- `capture-discard-regenerate`: Capture Discard And Regenerate (3 steps)
- `phone-blocker-preserve`: Phone Blocker Preserve (3 steps)
- `secret-redaction-republish`: Secret Redaction And Republish (3 steps)

## Safety

- This slice writes generated JSON/schema/markdown/report mirrors only.
- It performs `0` credential reads, `0` live service calls, `0` dataset writes, `0` prefab writes, `0` persistent scene writes, `0` canon promotions, `0` generated asset promotions, `0` Review Gate decisions, `0` physical-phone acceptance claims, `0` destructive cleanup, and `0` paid external actions.
