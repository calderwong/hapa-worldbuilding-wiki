# Black Horizon Phase 4 Unity Datahub Operator HUD

Status: implementation complete / review-ready pending live Unity visual confirmation.

The Phase 4 datahub HUD gives the Unity scene an operator-facing generated-data surface. It reads `unity_generated_data_hub.json` from the existing Unity generated-data copy and presents the proof lanes as a compact right-side runtime HUD.

## Demo Use

- Open the Black Horizon Play Mode scene.
- Confirm the right-side `DATA HUB // OPERATOR` panel is visible.
- Use it beside the existing left-side repo HUD.
- Show artifact integrity, truth-lane counts, review pressure, authority posture, and selected-node live state.

## Truth Lanes

- Runtime: verified prototype/runtime data.
- Proposal: generated but not live authority.
- Lore: onboarding/worldbuilding frame.
- Authority: human-authorized operation class, still evidence-gated.
- Blocked: proof that still needs human or external evidence.

## Safety

This pass adds runtime scripts and runtime attachment only. It does not write a prefab, mutate a persistent scene, read credentials, make live service calls, promote canon, or promote generated assets.
