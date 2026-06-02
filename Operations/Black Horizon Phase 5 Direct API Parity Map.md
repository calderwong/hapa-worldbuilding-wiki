# Black Horizon Phase 5 Direct API Parity Map

Generated: `2026-06-01T06:20:38Z`
Owner: Overwatch
Task: `phase5-gap-direct-api-parity-map`

## Summary

- Lanes documented: `5` / `5`.
- Capabilities documented: `11` / `11`.
- Board endpoints source-present: `10` / `10`.
- Phone endpoints source-present: `11` / `11`.
- Unity commands source-present: `14` / `14`.
- Generated-data contract boundary: `True`.
- Future endpoint boundary: `True`.
- Direct Unity runtime boundary: `True`.
- Blocking failures: `0`.

## Lanes

| Lane | Documented |
| --- | --- |
| Direct Unity runtime | `True` |
| Overwatch board API | `True` |
| Phone deck bridge API | `True` |
| Generated-data contracts | `True` |
| Future Janus/Anvil/Lance endpoints | `True` |

## Board API

| Method | Route | Documented | Source Present |
| --- | --- | --- | --- |
| `GET` | `/health` | `True` | `True` |
| `GET` | `/capabilities` | `True` | `True` |
| `GET` | `/v1/projects` | `True` | `True` |
| `GET` | `/v1/projects/:project/state` | `True` | `True` |
| `GET` | `/v1/projects/:project/control-plane` | `True` | `True` |
| `GET` | `/v1/projects/:project/agent-crew-ops` | `True` | `True` |
| `GET` | `/v1/projects/:project/events` | `True` | `True` |
| `POST` | `/v1/projects/:project/events` | `True` | `True` |
| `POST` | `/v1/projects/:project/review-decisions` | `True` | `True` |
| `GET` | `/v1/projects/:project/smoke` | `True` | `True` |

## Phone Bridge API

| Method | Route | Documented | Source Present |
| --- | --- | --- | --- |
| `GET` | `/health` | `True` | `True` |
| `GET` | `/pairing` | `True` | `True` |
| `GET` | `/pairing-qr.svg` | `True` | `True` |
| `GET` | `/api/nodes` | `True` | `True` |
| `GET` | `/api/overwatch-filters` | `True` | `True` |
| `GET` | `/api/match-proposals` | `True` | `True` |
| `GET` | `/api/authority-envelope` | `True` | `True` |
| `GET` | `/api/last-command` | `True` | `True` |
| `POST` | `/api/commands` | `True` | `True` |
| `WebSocket` | `/ws` | `True` | `True` |
| `WebSocket` | `/ws/unity` | `True` | `True` |

## Direct Unity Commands

| Command | Documented | Source Present |
| --- | --- | --- |
| `SelectShip` | `True` | `True` |
| `CycleShip` | `True` | `True` |
| `FocusSelectedShip` | `True` | `True` |
| `Cancel` | `True` | `True` |
| `Recenter` | `True` | `True` |
| `PlaySafeDutyCard` | `True` | `True` |
| `PlayNodeDutyCard` | `True` | `True` |
| `ToggleInterior` | `True` | `True` |
| `EnterInterior` | `True` | `True` |
| `ExitInterior` | `True` | `True` |
| `CycleOverwatchFilter` | `True` | `True` |
| `ApplyOverwatchFilter` | `True` | `True` |
| `ClearOverwatchFilter` | `True` | `True` |
| `RequestAuthorizedAction` | `True` | `True` |

## Future Boundary

```json
{
  "janusWorldState": "future_authority",
  "anvilDatasetPromotion": "future_authority",
  "lanceDatasetPromotion": "future_authority",
  "scenePrefabCanonPromotion": "future_authority",
  "requiresSeparateAuthorityProof": true
}
```

## Safety

```json
{
  "credentialAccessUsed": false,
  "liveServiceCallsMade": false,
  "datasetWritesMade": false,
  "unityPrefabWritesMade": false,
  "unityPersistentSceneWritesMade": false,
  "canonPromotionsMade": false,
  "generatedAssetPromotionsMade": false,
  "rawCredentialValuesEmitted": false,
  "boardEventWritesMade": 0
}
```
