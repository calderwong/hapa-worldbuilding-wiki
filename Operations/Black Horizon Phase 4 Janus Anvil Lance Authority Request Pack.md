# Phase 4 Janus Anvil Lance Authority Request Pack Report

Generated: 2026-05-31T11:41:49Z
Task: `phase4-janus-anvil-lance-authority-request-pack`

## Result

This pack defines exact future human confirmation phrases, rollback expectations, evidence requirements, and disabled-by-default gates for Janus, Anvil, and Lance authority steps. It performs no live calls, credential reads, dataset writes, canon promotion, or generated asset promotion.

## Snapshot

```json
{
  "requestCount": 6,
  "targetSystemCount": 3,
  "systems": [
    "anvil",
    "janus",
    "lance"
  ],
  "exactConfirmationPhraseCount": 6,
  "uniqueConfirmationPhraseCount": 6,
  "rollbackExpectationCount": 6,
  "disabledByDefaultCount": 6,
  "credentialedRequestCount": 5,
  "liveCallRequestCount": 5,
  "futureDatasetWriteRequestCount": 3,
  "boardEvents": 939,
  "boardReviewCards": 22,
  "boardBacklogCards": 5,
  "taskColumn": "review",
  "credentialFilesRead": 0,
  "authorizationHeadersSent": 0,
  "liveServiceCallsMade": 0,
  "datasetWritesMade": 0,
  "canonPromotionsMade": 0,
  "generatedAssetPromotionsMade": 0,
  "rawCredentialValuesEmitted": 0,
  "readyForReviewGate": true
}
```

## Request Envelopes

| System | Request | Confirmation Phrase | Writes Later? |
| --- | --- | --- | ---: |
| `janus` | Janus Public Health Read | `AUTHORIZE BLACK HORIZON JANUS PUBLIC HEALTH READ ONLY` | `false` |
| `janus` | Janus Authenticated State Read | `AUTHORIZE BLACK HORIZON JANUS AUTH STATE READ ONLY` | `false` |
| `janus` | Janus World-State Command Write | `AUTHORIZE BLACK HORIZON JANUS WORLDSTATE WRITE WITH ROLLBACK` | `true` |
| `anvil` | Anvil Draft Card Evaluation | `AUTHORIZE BLACK HORIZON ANVIL DRAFT EVALUATION READ ONLY` | `false` |
| `anvil` | Anvil Draft Card Import | `AUTHORIZE BLACK HORIZON ANVIL DRAFT CARD IMPORT WITH ROLLBACK` | `true` |
| `lance` | Lance Draft Dataset Import | `AUTHORIZE BLACK HORIZON LANCE DRAFT DATASET IMPORT WITH ROLLBACK` | `true` |

## Rollback Expectations

- `janus-public-health-read-request`: No rollback artifact is expected for a pure read; record endpoint, timestamp, and status only.; If the endpoint mutates state unexpectedly, stop and append an incident checkpoint before any follow-up.
- `janus-auth-state-read-request`: No data rollback is expected for a read; preserve the credential profile id and response shape only.; If a read endpoint mutates state, halt and use Janus rollback guidance before continuing.
- `janus-worldstate-command-write-request`: Create a rollback backup or compensating append-only command plan before write.; Write exactly one scoped command and read it back.; Record event id/hash, rollback manifest, credential profile id, and raw secret emitted count.
- `anvil-draft-evaluation-read-request`: No rollback artifact is expected for a read-only evaluation; store status, counts, and redacted result keys only.; If evaluation writes any card/standard rows, stop and restore Anvil from the preflight backup.
- `anvil-draft-card-import-request`: Backup the local Anvil dataset or database before import.; Import only the generated draft standard and draft Black Horizon cards.; Read back imported ids and preserve rollback manifest before moving to Review Gate.
- `lance-draft-dataset-import-request`: Backup existing Lance dataset directory if present before import.; Write only the draft `black-horizon-ship-cards-draft` dataset from generated JSONL.; Read back row count/search proof and preserve rollback manifest before Review Gate.

## Files

- JSON: [phase4_janus_anvil_lance_authority_request_pack.json]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/phase4_janus_anvil_lance_authority_request_pack.json)
- Schema: [phase4_janus_anvil_lance_authority_request_pack.schema.json]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/phase4_janus_anvil_lance_authority_request_pack.schema.json)
- Markdown: [phase4_janus_anvil_lance_authority_request_pack.md]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/phase4_janus_anvil_lance_authority_request_pack.md)
- Unity copy: [phase4_janus_anvil_lance_authority_request_pack.json]($HAPA_SPACE_ROOT/Assets/HapaBlackHorizon/Data/Generated/phase4_janus_anvil_lance_authority_request_pack.json)
- Wiki copy: [Black Horizon Phase 4 Janus Anvil Lance Authority Request Pack.md]($HAPA_WIKI_ROOT/Operations/Black Horizon Phase 4 Janus Anvil Lance Authority Request Pack.md)

## Safety

```json
{
  "reviewAutoAcceptanceEnabled": false,
  "repoMutationEnabled": false,
  "serviceExecutionEnabled": false,
  "credentialAccessEnabled": false,
  "credentialFilesRead": 0,
  "authorizationHeadersSent": 0,
  "liveServiceCallsMade": 0,
  "liveServiceWritesMade": 0,
  "datasetWritesMade": 0,
  "prefabWritesMade": 0,
  "persistentSceneWritesMade": 0,
  "canonPromotionsMade": 0,
  "generatedAssetPromotionsMade": 0,
  "rawCredentialValuesEmitted": 0,
  "authorizationHeaderValuesStored": false,
  "requestPackOnly": true,
  "enabledByDefault": false
}
```

The pack is intentionally inert. A later agent must still get the exact phrase, create/verify rollback evidence before any write path, and append Overwatch evidence before moving related work to review.
