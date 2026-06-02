# Phase 4B Release Branch And Rollback Runbook

Date: 2026-05-31
Task: `phase4b-release-branch-rollback-runbook`
Grant: `human-authorization-grant-2026-05-31`

## Outcome

This runbook defines the release branch, backup, rollback, recovery, and verification discipline for scoped Black Horizon writes and promotions. It is a protocol artifact only: it does not authorize destructive cleanup by itself.

## Branch Conventions

- `work_branch`: `phase4b/<task-id>/<YYYYMMDD>` example `phase4b/phase4b-release-branch-rollback-runbook/20260531`.
- `release_candidate_branch`: `release/black-horizon/p4b-<YYYYMMDD>-rc<N>` example `release/black-horizon/p4b-20260531-rc1`.
- `rollback_branch`: `rollback/<operation-id>/<YYYYMMDD-HHMMSSZ>` example `rollback/authop-generated-ship-prefab/20260531-130619Z`.

## Backup Conventions

- `operation_rollback_root`: `hapa-mvp-demo-notes/rollback/<task-id>/<operation-id>/<YYYYMMDD-HHMMSSZ>/`; required: rollback_manifest.json, README.md, checks_before.json, checks_after.json.
- `unity_prefab_or_scene_backup`: `<rollback-root>/unity/<Assets-relative-path> plus .meta when present`; required: source.prefab-or-scene, source.meta when present, asset_guid_record.json.
- `dataset_backup`: `<rollback-root>/datasets/<dataset-id>/`; required: snapshot/, readback_before.json, readback_after.json.
- `canon_wiki_backup`: `<rollback-root>/wiki/<vault-relative-path>/`; required: before.md, after.md, index_before.md when edited.
- `generated_asset_backup`: `<rollback-root>/generated-assets/<target-id>/`; required: source_hashes.json, target_before.* when present, target_after.*.

## Target Class Coverage

- `unity_prefab_write`: Back up target prefab and .meta before write; record GUIDs and source module hashes; verify Unity import after write. Restore by: Restore backed-up prefab/meta or create a corrective prefab commit; do not delete promoted files without a separate destructive cleanup approval.
- `unity_scene_write`: Back up scene file and .meta before save; record opened scene, dirty state, and batch smoke command. Restore by: Restore scene backup or apply a corrective scene patch, then run scene-open and batch smoke checks.
- `dataset_write`: Snapshot local DB/file dataset before write, record readback-before and readback-after, and preserve dataset id. Restore by: Restore snapshot only after stopping local writers, or append a compensating dataset record when immutable history is preferred.
- `canon_wiki_promotion`: Copy affected canon/wiki pages and indexes before edit; record canon version and source evidence links. Restore by: Restore prior page/index or publish a superseding correction note; never silently erase canon history.
- `generated_asset_promotion`: Record source recipe, source hashes, target path, promotion operation id, and rollback manifest before asset write. Restore by: Restore prior target if present or mark promoted artifact superseded/quarantined; deletion requires separate approval.

## Rollback Manifest

Every authority-crossing write must create a rollback manifest before execution.

Required fields: `operationId`, `taskId`, `grantId`, `actor`, `targetClass`, `targetRefs`, `createdAt`, `rollbackRoot`, `preflightChecks`, `backupArtifacts`, `writePlan`, `postWriteChecks`, `rollbackSteps`, `redactionProof`, `destructiveBoundary`, `evidenceLinks`.

Example path: `hapa-mvp-demo-notes/rollback/phase4b-generated-ship-prefab-promotion-pipeline/authop-generated-ship-prefab/20260531-130619Z/rollback_manifest.json`.

## Evidence Requirements

- `overwatch_start` required: Append task start event before authority-crossing work.
- `preflight_readonly` required: Run read-only existence/hash/health checks before writes.
- `rollback_manifest` required: Write rollback_manifest.json before a write or promotion.
- `secret_redaction` required: Record profile references and redaction proof, not raw credentials.
- `post_write_readback` required: Read back target after write and compare expected fields/hashes.
- `smoke_checks` required: Run relevant board, generator, Unity, phone, or dataset smoke checks.
- `wiki_second_brain` recommended: Mirror major operator/canon/protocol runbooks into wiki/Second Brain.

## Release Checklist

1. Confirm current task is in progress on Overwatch.
2. Create or name the scoped work branch before write-heavy work.
3. Run read-only preflight checks and store results.
4. Create rollback root and rollback_manifest.json before writes.
5. Perform the smallest scoped write/promotion.
6. Run readback and smoke checks.
7. Append Overwatch checkpoint with evidence links.
8. Move task to review only after acceptance proof is present.

## Destructive Boundary

- Destructive cleanup authorized by this runbook: `False`.
- File deletion authorized by this runbook: `False`.
- Vendor asset mutation authorized by this runbook: `False`.
- Paid external action authorized by this runbook: `False`.

Allowed without separate approval: copy backup artifacts into rollback root, restore from a recorded backup when rollback is explicitly selected, append compensating evidence or correction records, mark artifacts superseded or quarantined without deleting them.

## Validation

- Branch conventions: `3`
- Backup conventions: `5`
- Target classes: `5`
- Evidence requirements: `7`
- Rollback manifest required fields: `16`
- Unity scenes/prefabs covered: `True`
- Datasets covered: `True`
- Canon/wiki covered: `True`
- Generated asset promotion covered: `True`
- Destructive cleanup authorized: `False`

## Source Anchors

- Human grant: [HUMAN_AUTHORIZATION_GRANT_2026-05-31.md]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/HUMAN_AUTHORIZATION_GRANT_2026-05-31.md)
- Authority architecture: [PHASE4B_AUTHORITY_ARCHITECTURE_PASS_2026-05-31.md]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/PHASE4B_AUTHORITY_ARCHITECTURE_PASS_2026-05-31.md)
- Authority ledger: [phase4b_authority_operation_ledger.json]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/phase4b_authority_operation_ledger.json)
- Redaction harness: [phase4b_secret_profile_redaction_harness.json]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/phase4b_secret_profile_redaction_harness.json)
