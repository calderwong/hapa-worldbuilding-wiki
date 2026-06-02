# Phase 4B Live Node Service Call Pilot Report

Date: 2026-05-31
Owner: Overwatch
Task: `phase4b-live-node-service-call-pilot`

## Result

Black Horizon now has one scoped live node service call pilot. The target is `hapa-mlx-station` at `http://127.0.0.1:8723/health` with the `node-service-readonly` credential profile documented, a `1.25` second timeout, and an explicit fallback to the previous generated runtime observation if the call fails.

## Target And Authority

- Target node: `hapa-mlx-station`
- Endpoint: `http://127.0.0.1:8723/health`
- Method: `GET`
- Timeout seconds: `1.25`
- Credential profile: `node-service-readonly`
- Credential env presence checked: `True`
- Credential secret present: `False`
- Credential secret value stored: `False`
- Credential secret value loaded: `False`
- Authorization header sent: `False`
- Fallback: `Use previous node_runtime_state service observation if the live call fails.`

## Runtime Evidence

- Live call attempted: `True`
- Live calls made: `1`
- Response state: `ok`
- Response normalized: `True`
- Raw response body stored: `False`
- Raw credential values emitted: `0`
- Response summary: `Public loopback endpoint returned normalized response evidence.`
- Validation failures: None

## Files

- Pilot JSON: [phase4b_live_node_service_call_pilot.json]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/phase4b_live_node_service_call_pilot.json)
- Pilot schema: [phase4b_live_node_service_call_pilot.schema.json]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/phase4b_live_node_service_call_pilot.schema.json)
- Unity generated copy: [phase4b_live_node_service_call_pilot.json]($HAPA_SPACE_ROOT/Assets/HapaBlackHorizon/Data/Generated/phase4b_live_node_service_call_pilot.json)
- Unity schema copy: [phase4b_live_node_service_call_pilot.schema.json]($HAPA_SPACE_ROOT/Assets/HapaBlackHorizon/Data/Schemas/phase4b_live_node_service_call_pilot.schema.json)
- Secret redaction harness: [phase4b_secret_profile_redaction_harness.json]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/phase4b_secret_profile_redaction_harness.json)
- Authority operation ledger: [phase4b_authority_operation_ledger.json]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/phase4b_authority_operation_ledger.json)

## Safety

This slice performs exactly one loopback GET to a read-only `/health` endpoint. It does not store or load credential secret values, send authorization headers, start services, write datasets, write prefabs, mutate scenes, promote canon, or promote generated assets.
