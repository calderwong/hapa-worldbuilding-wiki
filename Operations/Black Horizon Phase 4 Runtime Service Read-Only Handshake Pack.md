# Black Horizon Phase 4 Runtime Service Read-Only Handshake Pack

Date: 2026-05-31
Board card: `phase4-runtime-service-readonly-handshake-pack`

## Summary

This pack records bounded, unauthenticated, loopback-only service handshake evidence for the Black Horizon node fleet. It keeps healthy, offline, unknown, and auth-required states distinct instead of inventing healthy services.

## Probe Policy

- Method: `GET`
- Loopback only: `True`
- Timeout seconds: `0.8`
- Authorization headers sent: `False`
- Credential access: `False`
- Authenticated routes read: `False`
- Services started: `False`
- Raw response bodies stored: `False`

## Summary Metrics

- Nodes: `10`
- Live probe attempts: `12`
- Healthy nodes: `1`
- Offline/unreachable nodes: `3`
- Unknown/no-candidate nodes: `6`
- Auth-required visible nodes: `1`
- Validation passed: `True`

## Node Matrix

| Node | Handshake State | Base URL | Capability State | Auth Required Visible |
| --- | --- | --- | --- | --- |
| `hapa-dev-proto` | `unknown_no_candidate` | `none` | `not_attempted` | `no` |
| `hapa-telemetry-node` | `offline_or_unreachable` | `http://127.0.0.1:8730` | `not_attempted` | `no` |
| `hapa-anvil-node` | `unknown_no_candidate` | `none` | `not_attempted` | `no` |
| `hapa-mlx-station` | `healthy` | `http://127.0.0.1:8723` | `auth_required` | `yes` |
| `hapa-keys-node` | `unknown_no_candidate` | `none` | `not_attempted` | `no` |
| `hapa-worldbuilding-wiki` | `unknown_no_candidate` | `none` | `not_attempted` | `no` |
| `hapa-open-tasks-node` | `offline_or_unreachable` | `http://127.0.0.1:8735` | `not_attempted` | `no` |
| `hapa-chat-app` | `unknown_no_candidate` | `none` | `not_attempted` | `no` |
| `hapa-janus-world-node` | `offline_or_unreachable` | `http://127.0.0.1:8741` | `not_attempted` | `no` |
| `hapa-lance-node` | `unknown_no_candidate` | `none` | `not_attempted` | `no` |

## Artifacts

- JSON: `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/phase4_runtime_service_readonly_handshake_pack.json`
- Schema: `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/phase4_runtime_service_readonly_handshake_pack.schema.json`
- Unity JSON: `$HAPA_SPACE_ROOT/Assets/HapaBlackHorizon/Data/Generated/phase4_runtime_service_readonly_handshake_pack.json`
- Unity schema: `$HAPA_SPACE_ROOT/Assets/HapaBlackHorizon/Data/Schemas/phase4_runtime_service_readonly_handshake_pack.schema.json`

## Safety

No credentials were read, no `Authorization` header was sent, no service was started, no write endpoint was called, and no response body was stored raw.
