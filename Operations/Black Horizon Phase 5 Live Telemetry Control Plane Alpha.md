# Black Horizon Phase 5 Live Telemetry Control Plane Alpha

A normalized control plane for Operator Alpha that separates read-only observations, authorized write outcomes, generated proposals, and unknown/failure states.

## Summary

- `laneCount`: `4`
- `nodeRowCount`: `10`
- `readOnlyObservationCount`: `12`
- `authorizedWriteOutcomeCount`: `2`
- `generatedProposalCount`: `3`
- `failureUnknownCount`: `10`
- `healthyServiceCount`: `1`
- `offlineServiceCount`: `3`
- `unknownServiceCount`: `6`
- `authRequiredCapabilityCount`: `1`
- `liveLoopbackServiceSurfaced`: `True`
- `liveLoopbackStatusCode`: `200`
- `authorizedDatasetWritesObserved`: `13`
- `authorizedServiceCallsObserved`: `20`
- `authorizationHeadersObserved`: `24`
- `credentialFilesReadObserved`: `3`
- `rawCredentialValuesEmitted`: `0`
- `boardEndpointReady`: `True`
- `unityGeneratedDataCopyReady`: `True`
- `blockingFailureCount`: `0`

## Lanes

### Read-Only Observations

- Truth lane: `verified_runtime`
- Count: `12`
- `node-runtime-state`: `loaded` - 10 node records, {'fresh': 10} freshness counts.
- `runtime-service-handshake`: `passed` - 1 healthy, 3 offline, 6 unknown, 1 auth-required.
- `live-loopback-health`: `ok` - hapa-mlx-station GET http://127.0.0.1:8723/health -> 200 / ok.

### Authorized Writes

- Truth lane: `future_authority`
- Count: `2`
- `janus-worldstate-write`: `verified` - resource.minted on hapa-janus-world-node with 1 dataset write and rollback backup True.
- `anvil-lance-dataset-promotion`: `verified` - 10 Anvil cards and 10 Lance rows with canon promotion 0.

### Generated Proposals

- Truth lane: `generated_proposal`
- Count: `3`
- `operator-alpha-route`: `ready` - 9 beats, 0 forbidden claims.
- `scene-hardening`: `ready` - 10 scene objects, 0 blocking failures.
- `release-burn-down`: `ready` - 5 claim buckets with P5 successors tracked.

### Failures And Unknowns

- Truth lane: `blocked_or_unknown`
- Count: `10`
- `offline-services`: `visible` - 3 offline/unreachable services remain visible.
- `unknown-services`: `visible` - 6 nodes have no safe endpoint candidate.
- `blocked-phone-proof`: `blocked` - Full physical-device proof remains separate from local simulator/LAN evidence.

## Surfaces

- `unity`: ready `True` / Unity generated data loaders / data hub
- `board`: ready `True` / Overwatch board Control Plane panel
- `operatorTelemetry`: ready `True` / Operator telemetry dashboard source panel

## Acceptance

- `separatesReadOnlyAuthorizedProposalAndFailureLanes`: `True`
- `surfacesLiveOrLocalAuthorizedServiceResult`: `True`
- `liveResultStoresRawBody`: `False`
- `rawCredentialValuesEmitted`: `0`
- `unityConsumesNormalizedArtifact`: `True`
- `boardConsumesNormalizedArtifact`: `True`
- `rollbackEvidencePresentForAuthorizedWrites`: `True`
- `unknownAndBlockedStatesRemainVisible`: `True`
- `blockingFailures`: `[]`

## Safety

- `performedByThisSlice.credentialFilesRead`: `0`
- `performedByThisSlice.authorizationHeadersSent`: `0`
- `performedByThisSlice.liveServiceCallsMade`: `0`
- `performedByThisSlice.datasetWritesMade`: `0`
- `performedByThisSlice.prefabWritesMade`: `0`
- `performedByThisSlice.persistentSceneWritesMade`: `0`
- `performedByThisSlice.canonPromotionsMade`: `0`
- `performedByThisSlice.generatedAssetPromotionsMade`: `0`
- `performedByThisSlice.destructiveCleanup`: `False`
- `performedByThisSlice.paidExternalActions`: `False`
- `performedByThisSlice.rawCredentialValuesEmitted`: `0`
