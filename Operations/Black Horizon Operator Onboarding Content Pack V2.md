---
title: Black Horizon Operator Onboarding Content Pack V2
type: onboarding-content-pack
status: proposal / review-ready
truth_status: review_ready_onboarding_content_pack
tags: [black-horizon, onboarding, demo, phone, cards, review-gate]
---

# Black Horizon Operator Onboarding Content Pack V2

This pack turns the ten-minute onboarding script into a practical demo kit: modes, storyboard cards, capture prompts, review prompts, and a reusable route script.

Truth rule: runtime proof, proposal state, lore framing, and future authority must stay visibly separate during the demo.

## Demo Modes

### 2 minutes - Explain Hapa and Black Horizon without prior lore.

Cards:
- `onboarding-card-01-fleet-table`
- `onboarding-card-02-select-ship`
- `onboarding-card-12-operator-promise`

### 10 minutes - Walk the full repo-to-ship-to-card-to-review loop.

Cards:
- `onboarding-card-01-fleet-table`
- `onboarding-card-02-select-ship`
- `onboarding-card-03-stats-card`
- `onboarding-card-04-walk-inside`
- `onboarding-card-05-duty-replay`
- `onboarding-card-06-phone-pair`
- `onboarding-card-07-phone-interior`
- `onboarding-card-08-proposal-card`
- `onboarding-card-09-ghost-build`
- `onboarding-card-10-asset-authority`
- `onboarding-card-11-review-gate`
- `onboarding-card-12-operator-promise`

### 30 minutes - Use the demo to collect acceptance/revise/defer feedback from a human reviewer.

Cards:
- `onboarding-card-01-fleet-table`
- `onboarding-card-02-select-ship`
- `onboarding-card-03-stats-card`
- `onboarding-card-04-walk-inside`
- `onboarding-card-05-duty-replay`
- `onboarding-card-06-phone-pair`
- `onboarding-card-07-phone-interior`
- `onboarding-card-10-asset-authority`
- `onboarding-card-11-review-gate`

## Storyboard Cards

### 1. Open The Fleet Table

Truth lane: `runtime_verified` - Checked in Unity, browser, generated data, board smoke, or a report.

Demo action: Show the two black holes, stations, artifact, orbit lanes, and ten ships.

Acceptance check: The viewer understands this is a live prototype scene, not a slide.

### 2. Select A Node Ship

Truth lane: `runtime_verified` - Checked in Unity, browser, generated data, board smoke, or a report.

Demo action: Focus Dev Proto or Telemetry and show the card/provenance stack.

Acceptance check: The viewer can say what a Hapa node is.

### 3. Read The Ship Card

Truth lane: `runtime_verified` - Checked in Unity, browser, generated data, board smoke, or a report.

Demo action: Point at stat profile, rarity, role, and repo-derived identity.

Acceptance check: The viewer sees that repository signals become game-facing stats.

### 4. Walk Inside The Node

Truth lane: `runtime_verified` - Checked in Unity, browser, generated data, board smoke, or a report.

Demo action: Enter an interior and pause at room labels, panels, sockets, and boundaries.

Acceptance check: The viewer understands workflow-as-room.

### 5. Play A Safe Duty

Truth lane: `runtime_verified` - Checked in Unity, browser, generated data, board smoke, or a report.

Demo action: Use a read-only node duty or Telemetry Patrol card.

Acceptance check: The viewer understands duties as visual proof, not execution authority.

### 6. Pair The Phone

Truth lane: `runtime_verified` - Checked in Unity, browser, generated data, board smoke, or a report.

Demo action: Show QR/LAN session, phone deck, and safe command status.

Acceptance check: The viewer sees the phone as second screen and controller.

### 7. Use Phone Interior Controls

Truth lane: `runtime_verified` - Checked in Unity, browser, generated data, board smoke, or a report.

Demo action: Tap Focus, Interior, Exit, and a safe card command.

Acceptance check: The viewer sees target-aware phone commands working.

### 8. Play A Proposal Card

Truth lane: `proposal_only` - Useful design/demo state, but not accepted as canon or live authority.

Demo action: Use the match proposal loop and pause before review.

Acceptance check: The viewer understands play creates proposals, not permission.

### 9. Show A Ghost Build

Truth lane: `proposal_only` - Useful design/demo state, but not accepted as canon or live authority.

Demo action: Show generated build candidates and disabled promotion gates.

Acceptance check: The viewer understands generated assets remain gated.

### 10. Explain Asset Authority

Truth lane: `future_authority` - Requires explicit human review before any real mutation or promotion.

Demo action: Show the asset-kit promotion lanes and rollback gates.

Acceptance check: The viewer understands purchased kit assets are protected.

### 11. Open Review Gate

Truth lane: `runtime_verified` - Checked in Unity, browser, generated data, board smoke, or a report.

Demo action: Show accept, revise, promote, defer with evidence links.

Acceptance check: The viewer understands human review decides what becomes real.

### 12. Close On The Promise

Truth lane: `lore_frame` - Human memory and worldbuilding layer, not runtime proof.

Demo action: Return to the fleet and restate repos to ships to cards to review.

Acceptance check: The viewer remembers the product loop in one sentence.

## Capture Prompts

- `capture-01-wide-table`: Start with the whole Black Horizon table and keep the next interactive area visible.
- `capture-02-ship-focus`: Select a ship, show readable labels, and avoid pushing giant telemetry text into the camera.
- `capture-03-interior-entry`: Enter a ship and hold long enough for room labels, panels, and deck gravity to read.
- `capture-04-node-card`: Show repo identity, stats, provenance, and current truth lane.
- `capture-05-phone-pairing`: Show QR/session on desktop, then phone deck load or simulator if recording alone.
- `capture-06-phone-controls`: Tap Focus, Interior, Exit, and one safe duty/card command.
- `capture-07-proposal-loop`: Play a match proposal card and show the pause/review state.
- `capture-08-ghost-preview`: Show build candidates as non-persistent previews with disabled promotion copy visible.
- `capture-09-review-gate`: Show evidence-linked accept/revise/promote/defer choices without executing acceptance.
- `capture-10-closing-fleet`: End on the fleet view with one node selected and the board/review queue visible.

## Review Prompts

- Can a first-time viewer explain what Hapa is after the first two minutes?
- Can a first-time viewer distinguish runtime proof from story framing?
- Does the phone deck feel like a useful second-screen path instead of a gimmick?
- Do interior panels make node workflows easier to understand?
- Are generated build previews clearly labeled as proposals?
- Is the asset-kit/prefab authority boundary obvious?
- Does the Review Gate feel like a product feature rather than bureaucracy?
- What single scene should be made more legible before recording content?

## Facilitator Checklist

- Start Unity Play Mode and confirm the Black Horizon scene is active.
- Keep the phone bridge at http://127.0.0.1:5192 available for QR/LAN checks.
- Use Focus only after selecting a ship; verify labels stay readable.
- Use Interior and Exit from both desktop/keyboard and phone where possible.
- Narrate truth lane before every proposal or future-authority surface.
- When showing a generated build, say preview, dry-run, and no prefab write.
- When showing match play, say proposal-only and pause-for-review.
- When showing review, do not accept cards unless a human explicitly decides.
- Capture one board smoke or report link for the demo evidence trail.
- End with the operator promise and next human review request.

## Route Script

- hapa-fleet-compiler -> Unity scene [DATA]: Fleet JSON becomes ships, cards, interiors, and data surfaces.
- Unity scene -> operator [UI]: The operator inspects the fleet, focuses ships, and enters rooms.
- phone deck -> HapaInputRouter [API]: The second screen sends safe target-aware commands into Unity.
- match proposal -> Overwatch board [DATA]: Game actions create or preview reviewable work instead of direct mutation.
- builder preview -> asset promotion protocol [DATA]: Generated variants remain future-authority candidates with rollback gates.
- Review Gate -> Overwatch event log [DATA]: Human decisions append evidence-linked accept, revise, promote, or defer events.
- wiki/content pack -> future operators [DATA]: The onboarding pack preserves the story and proof path for the next human or agent.

## Flow Card

- Verb: `ORIENT`
- Type: `Operator Onboarding`
- Rank: `Rare`
- Grade: `A`
- Effect: A human can run the demo, explain the repo-to-ship loop, and know which surfaces are runtime proof, proposal, lore, or future authority.
- Risk: If truth labels are skipped, viewers may confuse a cinematic proposal with real mutation authority.

## Source Anchors

- Ten-minute operator onboarding v1: `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/operator_onboarding_ten_minute_lore_v1.json`
- Generated onboarding markdown: `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/operator_onboarding_ten_minute_lore_v1.md`
- Current MVP next tasks: `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/HAPA_BLACK_HORIZON_MVP_NEXT_TASKS.md`
- MVP release-candidate manifest: `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/black_horizon_mvp_release_candidate_manifest.json`
- Phone control wiring fix: `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/PHONE_CONTROL_WIRING_FIX_REPORT.md`
- Focus/interior readability fix: `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/DEMO_FOCUS_INTERIOR_READABILITY_FIX_REPORT.md`
- Asset kit promotion protocol: `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/ASSET_KIT_PROMOTION_PROTOCOL_REPORT.md`
- Phase 3 review acceptance session pack: `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/PHASE3_REVIEW_ACCEPTANCE_SESSION_PACK.md`

## Safety

- No repo mutation.
- No service execution.
- No credential access.
- No Unity prefab write.
- No persistent Unity scene mutation.
- No canon or generated asset promotion.
- Human Review Gate remains required.

## Verification Summary

- Storyboard cards: `12`
- Capture prompts: `10`
- Route steps: `7`
- Source anchors verified: `8/8`
- Ready for human demo use: `true`
