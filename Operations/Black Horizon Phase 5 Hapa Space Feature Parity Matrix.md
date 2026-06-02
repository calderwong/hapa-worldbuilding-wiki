# Black Horizon Phase 5 Hapa Space Feature Parity Matrix

Generated: `2026-06-01T16:02:32Z`
Owner: Overwatch
Task: `phase5-gap-hapa-space-feature-parity-matrix`

## Summary

- Matrix document exists: `True`.
- Matrix rows: `23`.
- Status counts: `{'blocked': 1, 'deprecated': 1, 'partial': 5, 'scaffold': 1, 'unknown': 1, 'verified': 14}`.
- Gap links present: `5`.
- Stack audit feature surface status at generation time: `pass`.
- Blocking failures: `0`.

## Gap Links

| Task | Present |
| --- | --- |
| `phase5-gap-unity-docs-viewer-surface` | `True` |
| `phase5-gap-first-party-unity-test-folder` | `True` |
| `phase5-gap-one-command-operator-launch` | `True` |
| `phase5-gap-direct-api-parity-map` | `True` |
| `phase5-physical-phone-controller-alpha` | `True` |

## Capability Rows

| Capability | Status | Verification |
| --- | --- | --- |
| Project identity and source truth | `verified` | Tier 0 docs and manifest check |
| Fleet overview and core ship spawn | `verified` | Unity batch smoke and data hub check |
| Focus, recenter, and selected-node state | `verified` | scene hardening report and Unity smoke |
| Walkable ship interiors | `verified` | scene hardening and interior reports |
| Node telemetry panels | `verified` | telemetry dashboard generator and board smoke |
| Overwatch board coordination | `verified` | board smoke and Review Gate projection |
| Generated data hub | `verified` | generated-data hub check |
| Phone deck and WebSocket controls | `partial` | bridge smoke plus physical phone acceptance pack |
| Physical phone 6DOF controller | `blocked` | requires attached physical-device evidence |
| Live telemetry control plane | `verified` | generator and board smoke |
| Ship card deck builder | `partial` | deck builder generator check |
| Agent crew ops console | `partial` | crew console generator and board smoke |
| Release and rollback smoke suite | `partial` | generated smoke suite and rollback notes |
| Content capture pipeline | `partial` | capture report and board evidence |
| Fleet-scale source inventory | `verified` | source inventory report |
| Hapa Space feature parity matrix | `verified` | generate_phase5_hapa_space_feature_parity_matrix.py --check |
| Unity README and docs viewer | `verified` | generate_phase5_unity_docs_viewer_surface.py --check; gap card phase5-gap-unity-docs-viewer-surface |
| First-party Unity tests | `verified` | generate_phase5_first_party_unity_tests.py --check; gap card phase5-gap-first-party-unity-test-folder |
| One-command operator launch | `verified` | generate_phase5_one_command_operator_launch.py --check; gap card phase5-gap-one-command-operator-launch |
| Direct API parity map | `verified` | generate_phase5_direct_api_parity_map.py --check; gap card phase5-gap-direct-api-parity-map |
| Canon orbit and artifact match loop | `scaffold` | canon and match reports |
| Deprecated prototype card-table browser demo | `deprecated` | not part of current Operator Alpha path |
| Unknown external fleet production state | `unknown` | no current evidence |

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
  "rawCredentialValuesEmitted": false
}
```
