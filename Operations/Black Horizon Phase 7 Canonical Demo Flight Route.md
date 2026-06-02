# Phase 7 Canonical Demo Flight Route

Generated: `2026-06-01T23:46:44Z`

## Summary

- Ready for review: `True`
- Beats: `9`
- Browser-first beats: `4`
- Unity-first beats: `1`
- Shared beats: `4`
- Blocking failures: `0`

## Entry Points

- Browser first: `http://127.0.0.1:5177/web-demo.html?mode=overview&node=hapa-mlx-station&step=1&route=canonical`
- Unity first: `Assets/HapaBlackHorizon/Scenes/HapaBlackHorizonFleetMVP.unity`
- Board: `http://127.0.0.1:5181/`
- Phone bridge: `http://127.0.0.1:5192/`

## Beats

### 1. Preflight: Board And Truth Boundary

- Branch: `shared`
- Browser URL: `http://127.0.0.1:5177/web-demo.html?mode=overview&step=1&route=canonical`
- Unity surface: Open Assets/HapaBlackHorizon/Scenes/HapaBlackHorizonFleetMVP.unity; verify board at http://127.0.0.1:5181/.
- Camera beat: Wide orbit view, then board checkpoint.
- Operator action: Open the board and name the live/review/blocked split before showing the fleet.
- Proof overlay: Board smoke, review count, blocked physical-phone gate, and route panel Beat 1.
- No-go: Do not claim review cards are accepted or that physical-phone proof is complete.

### 2. Browser Overview: Fleet, Orbit, Artifact

- Branch: `browser-first`
- Browser URL: `http://127.0.0.1:5177/web-demo.html?mode=overview&node=hapa-mlx-station&step=2&route=canonical`
- Unity surface: Unity wide shot in Assets/HapaBlackHorizon/Scenes/HapaBlackHorizonFleetMVP.unity: two black holes, two stations, artifact, orbit lanes.
- Camera beat: Hold a readable wide shot with route panel visible and fleet count at 10 nodes.
- Operator action: Explain that repositories are represented as ships orbiting the contested artifact.
- Proof overlay: HUD fleet count, orbit/artifact readouts, generated route panel, and visual-pass dataset.
- No-go: Do not claim final game balance, final art, or permanent artifact ownership.

### 3. Focus: Repository Ship Identity

- Branch: `browser-first`
- Browser URL: `http://127.0.0.1:5177/web-demo.html?mode=focus&node=hapa-mlx-station&step=3&route=canonical`
- Unity surface: Use Focus/Recenter on the selected generated ship card.
- Camera beat: Ship centered, one readable label, node inspector visible.
- Operator action: Connect ship class, stats, crew, dirty count, and card identity to generated node data.
- Proof overlay: Selected node panel, card dock, route beat 3, and single-label focus.
- No-go: Do not hide focus readability problems if they regress.

### 4. Interior: Walkable Node Room

- Branch: `browser-first`
- Browser URL: `http://127.0.0.1:5177/web-demo.html?mode=interior&node=hapa-mlx-station&step=4&route=canonical`
- Unity surface: Enter Interior mode in the same ship and show room/panel affordances.
- Camera beat: Interior panel slides up; room grid and terminal lines are readable.
- Operator action: Show that node capabilities become rooms, panels, sockets, and duties.
- Proof overlay: Node console, ship rooms, terminal state, and route beat 4.
- No-go: Do not claim final collision, level design, or production-ready walkability.

### 5. Card Action: Duty Pulse

- Branch: `browser-first`
- Browser URL: `http://127.0.0.1:5177/web-demo.html?mode=focus&node=hapa-telemetry-node&step=5&route=canonical`
- Unity surface: Use the ship card or duty command path to show a bounded visual response.
- Camera beat: Card dock visible; pulse highlights selected ship and socket state.
- Operator action: Trigger a duty pulse and call it visual/read-only feedback, not an unbounded service action.
- Proof overlay: Deck socket state, duty pulse halo, selected node, and route beat 5.
- No-go: Do not imply repo mutation, credential use, or live service execution unless separate evidence proves it.

### 6. Phone Controller: Simulator Proof

- Branch: `shared`
- Browser URL: `http://127.0.0.1:5177/web-demo.html?mode=focus&node=hapa-telemetry-node&step=6&route=canonical`
- Unity surface: Show phone bridge at http://127.0.0.1:5192/ and local command acknowledgement.
- Camera beat: Keep selected ship visible while showing phone/bridge proof separately.
- Operator action: Show pairing/control path if local bridge is available; keep physical acceptance blocked.
- Proof overlay: Phone bridge health, local command smoke, or fallback report; route beat 6.
- No-go: Do not claim physical-device acceptance without attached real phone artifacts.

### 7. Unity Handoff: High-Fidelity Runtime

- Branch: `unity-first`
- Browser URL: `http://127.0.0.1:5177/web-demo.html?mode=overview&node=hapa-dev-proto&step=7&route=canonical`
- Unity surface: Use Hapa > Black Horizon > Open MVP Demo Scene for Assets/HapaBlackHorizon/Scenes/HapaBlackHorizonFleetMVP.unity.
- Camera beat: If Unity is live, show the authored scene; otherwise show launch guard proof.
- Operator action: Frame the browser as the companion/fallback and Unity as the high-fidelity target runtime.
- Proof overlay: Unity scene path, launch guard report, generated-data hub, route beat 7.
- No-go: Do not pretend a blank Unity scene is the demo; use the launch guard or browser fallback.

### 8. Review: Authority And Promotion Boundary

- Branch: `shared`
- Browser URL: `http://127.0.0.1:5177/web-demo.html?mode=overview&node=hapa-anvil-node&step=8&route=canonical`
- Unity surface: Return to board at http://127.0.0.1:5181/ or generated-data hub authority reports.
- Camera beat: Show route panel plus board/report evidence, not private terminals.
- Operator action: Name the difference between verified runtime, generated proposal, authority-capable, and blocked proof.
- Proof overlay: Review Gate/board message, generated proof report, rollback/safety fields.
- No-go: Do not show credentials, raw auth headers, private terminals, destructive cleanup, or paid external actions.

### 9. Close: Repeatable Flight Claim

- Branch: `shared`
- Browser URL: `http://127.0.0.1:5177/web-demo.html?mode=overview&node=hapa-dev-proto&step=9&route=canonical`
- Unity surface: End on fleet overview, report, wiki copy, and board smoke.
- Camera beat: Wide shot with route panel visible; then point to this generated report.
- Operator action: Summarize what is demoable now, what is proposal-only, and what remains blocked.
- Proof overlay: Route report, screenshots, board smoke, wiki/Second Brain mirrors.
- No-go: Do not claim public release, final game state, or complete physical-phone acceptance.

## Forbidden Claims

- Full physical-phone acceptance without attached real-device artifacts.
- Final game balance, final art, multiplayer, or production release.
- Permanent canon/artifact ownership changes from a demo action.
- Credential, live-service, repo, prefab, scene, dataset, or generated-asset mutation without a linked authority ledger and rollback note.
- Review cards accepted automatically by agents.

## Acceptance

- exactUrlsPresent: `True`
- sceneNamesPresent: `True`
- cameraBeatsPresent: `True`
- proofOverlaysPresent: `True`
- browserAndUnityBranchesPresent: `True`
- forbiddenClaimsExplicit: `True`
- sourceRouteTermsPresent: `True`
- htmlRouteTermsPresent: `True`
- cssRouteTermsPresent: `True`
- browserSmokePass: `True`
- browserScreenshotExists: `True`
