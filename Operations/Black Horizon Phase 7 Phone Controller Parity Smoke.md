# Black Horizon Phase 7 Phone Controller Parity Smoke

Status: review-ready local/simulator proof
Date: 2026-06-02

The Phase 7 phone controller parity smoke verifies that the local Hapa Phone Deck bridge can target the core demo control lanes:

- Overview fallback through `ExitInterior`
- Focus through `FocusSelectedShip`
- Interior through `EnterInterior`
- Recenter through `Recenter`
- Card action through `PlayNodeDutyCard`

The smoke also verifies that the browser companion routes for overview, focus, and interior are reachable, that the phone bridge sees `10` fleet nodes, and that unsupported commands are rejected.

This is simulator/local bridge proof only. It does not claim physical-phone acceptance. The physical-phone artifact card remains blocked until a human attaches real-device screenshots or video, sensor/orientation proof, safe command proof, phone model/browser notes, and LAN/session notes.

Evidence:

- `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/PHASE7_PHONE_CONTROLLER_PARITY_SMOKE_REPORT.md`
- `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/phase7_phone_controller_parity_smoke.json`
