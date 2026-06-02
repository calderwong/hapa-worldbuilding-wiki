# Phase 6 Human Demo Flight Script

Generated: `2026-06-01T09:04:43Z`

This is a local Release Candidate Flight, not a public release. It demonstrates the Black Horizon operator loop without claiming physical-phone acceptance or final canon.

Operator thesis: Hapa repositories become ships, work becomes duties, phones become decks, and Overwatch records what becomes real.

## Preflight Commands

- Board smoke: `node hapa-overwatch-kanban/bin/overwatch-kanban.mjs smoke hapa-black-horizon-mvp`
- Data hub check: `python3 hapa-fleet-compiler/generate_unity_generated_data_hub.py --check`
- Privacy: Show results, not secrets. Crop terminal history and never expose tokens, auth headers, env files, or personal browser state.

## Summary

- Beats: `10`
- Runtime / proposal / authority / cutline beats: `7` / `1` / `1` / `1`
- Capture checklist items: `10`
- Missing evidence: `0`
- Blocking failures: `0`
- Physical-phone blocked tasks: `3`

## Flight Beats

### 1. Preflight: Open The RC Stack

- Surface: `Desktop / Board`
- Truth lane: `runtime_verified`
- Exact surface: Open the Overwatch board at http://127.0.0.1:5181 and keep the Unity project or Play Mode window visible.
- Operator action: State that this is a Release Candidate Flight for a local prototype, then show the board health and current blocked phone gate before launching into the scene.
- Narration: This flight shows what Black Horizon can honestly demo now: repo ships, walkable workflow interiors, cards, phone control, and Overwatch evidence.
- Expected cue: Board loads with Phase 6 cards, review pressure visible, and physical-phone tasks still blocked.
- Proof capture: Board screenshot or smoke output with event/task/review/blocked counts.
- Fallback: If the board UI is unavailable, use `node hapa-overwatch-kanban/bin/overwatch-kanban.mjs smoke hapa-black-horizon-mvp` and show the smoke summary.
- No-go: Do not call this a public release or imply review cards were accepted automatically.

### 2. Launch: Start The Operator Stack

- Surface: `Terminal / Unity`
- Truth lane: `runtime_verified`
- Exact surface: Use the documented one-command launcher/check flow, then bring Unity Game view to the Black Horizon scene.
- Operator action: Run the launch or check command from the project docs, then confirm Unity is showing the fleet or a file-backed proof report is available.
- Narration: The launch path is part of the product spine now: humans and agents can enter from the same evidence trail.
- Expected cue: Operator check passes or the failure is named with an evidence report; no secrets are shown.
- Proof capture: Launch/check output with private paths or secrets cropped, plus the Unity or report surface.
- Fallback: If Unity or the launcher is unavailable, show the generated one-command launch report and data hub check result.
- No-go: Do not show env files, credentials, shell history, private terminal buffers, or personal browser state.

### 3. Fleet Overview And Orbit Clock

- Surface: `Unity`
- Truth lane: `runtime_verified`
- Exact surface: Wide Black Horizon view: two black holes, two stations, artifact, orbit lanes, epic clock, and the Hapa node fleet.
- Operator action: Hold the wide shot, name the canon frame, and connect each ship to a repository-derived node identity.
- Narration: The project tracker becomes a fleet map: work state, repo identity, and game state are the same object viewed from different distances.
- Expected cue: The fleet, artifact, orbit arcs, clock, and generated-data status are readable without relying on a terminal.
- Proof capture: Unity wide-shot screenshot or latest Unity proof artifact.
- Fallback: Use the RC cutline and Unity generated-data hub counts if Play Mode is unavailable.
- No-go: Do not claim final game balance, final art, multiplayer, or final artifact ownership.

### 4. Focus A Repository Ship

- Surface: `Unity`
- Truth lane: `runtime_verified`
- Exact surface: Focus camera on Telemetry AWACS, Dev Proto, or another selected node ship with a readable node card.
- Operator action: Use Focus/Recenter, show stat provenance, class, crew/duty identity, and call out that the visuals are derived from repo state.
- Narration: A cooler ship is not just cosmetic; it represents a healthier, clearer, better-documented node.
- Expected cue: Selected ship is centered and labels are contained enough to read the node card.
- Proof capture: Focused ship screenshot with selected node card visible.
- Fallback: If labels overlap, name it as visual polish debt and switch to the generated stat/card surface.
- No-go: Do not hide focus/interior readability regressions if they appear.

### 5. Enter The Walkable Interior

- Surface: `Unity`
- Truth lane: `runtime_verified`
- Exact surface: Interior mode inside the focused ship: deck boundaries, gravity, room markers, control panels, and sockets.
- Operator action: Move through one short path and explain that node capabilities become rooms, panels, sockets, and crew duties.
- Narration: The repo stops being an abstract folder. It becomes a place where agents and humans can work together.
- Expected cue: The view has readable wayfinding, clear boundaries, and no giant telemetry text blocking the core path.
- Proof capture: Interior screenshot or short clip showing one navigable path and one panel.
- Fallback: Use the interior contract/report if live navigation is rough; label collision/lighting as not final.
- No-go: Do not claim final collision, animation, lighting, level design, or vendor asset promotion beyond recorded proof.

### 6. Open A Node Control Panel

- Surface: `Unity`
- Truth lane: `runtime_verified`
- Exact surface: Selected room panel or node telemetry surface showing runtime state, generated truth labels, and safe duty output.
- Operator action: Open one panel, show source/time/provenance, and trigger or reference a read-only duty such as repo-status-check.
- Narration: A room panel is the bridge between game space and actual node operations.
- Expected cue: Panel shows selected node state, duty proof, and no mutation claim.
- Proof capture: Panel screenshot with node id, timestamp/provenance, and read-only duty proof.
- Fallback: Open node_runtime_state/operator telemetry JSON if the live panel does not refresh.
- No-go: Do not imply repo mutation, live service execution, or credential access unless the operation ledger proves it.

### 7. Use Phone As Card Deck And Controller

- Surface: `Phone / Browser Bridge`
- Truth lane: `runtime_verified`
- Exact surface: Phone deck bridge showing QR/session, card deck, orientation mode, Focus, Interior, Exit, and safe command acknowledgements.
- Operator action: Show pairing, send one safe command, and show target-aware acknowledgement. If using a real phone, capture the phone artifact checklist separately.
- Narration: The phone is the second screen and the card deck. It can point at ships, hold cards, and ask the 3D world to respond.
- Expected cue: Command is bounded, target-aware, and acknowledged by the bridge or Unity without exposing private phone data.
- Proof capture: Phone/bridge screenshot plus `/api/last-command` or Unity acknowledgement; real-device proof requires attached phone artifacts.
- Fallback: Use local simulator proof if a physical phone artifact is not attached; keep full physical acceptance blocked.
- No-go: Do not claim full physical-phone acceptance unless attached real-device evidence exists.

### 8. Show Card And Match Feedback

- Surface: `Unity`
- Truth lane: `generated_proposal`
- Exact surface: Ship card builder, proposal card feedback, orbit/resource change, or review-paused match state.
- Operator action: Preview one card/game action and name it proposal-only while showing the feedback arc.
- Narration: Cards are not just menus; they are the language for proposing work, game moves, and future canon changes.
- Expected cue: A card action visibly changes or highlights resource/orbit/proposal feedback while canon mutation remains disabled.
- Proof capture: Screenshot of selected card, feedback state, and proposal/review label.
- Fallback: Open phase5 canon game-loop rules or playable match-loop report instead of claiming fresh live play.
- No-go: Do not claim final win/loss rules, artifact ownership, or permanent fleet mutation.

### 9. Show Authority And Review Boundary

- Surface: `Board / Generated Data`
- Truth lane: `authority_capable`
- Exact surface: Review Gate, authority ledger, RC cutline, or generated operation report with grant/rollback/redaction posture.
- Operator action: Show how a powerful action is represented as a request with evidence, rollback notes, redaction, and review context.
- Narration: The system can do real work, but the important product behavior is that authority is visible, bounded, and reviewable.
- Expected cue: Audience can see grant context and safety boundaries without raw secrets or invisible write paths.
- Proof capture: Board/report screenshot showing grant id, rollback/safety notes, and no raw credentials.
- Fallback: Use the human authorization grant and release rollback report if no live authority action is being shown.
- No-go: Do not show credentials, raw auth headers, private terminals, destructive cleanup, or paid external actions.

### 10. Close With The Repeatable Claim

- Surface: `Unity / Board / Wiki`
- Truth lane: `generated_release_cutline`
- Exact surface: Return to fleet overview, then show the RC cutline and this flight script in docs/wiki.
- Operator action: Summarize what is demoable, what is generated/proposal, what is authority-gated, and what is blocked.
- Narration: Black Horizon RC is a living operator surface: repos become ships, work becomes duties, phones become decks, and Overwatch records what becomes real.
- Expected cue: Viewer can repeat the thesis and knows exactly which next proof gates remain.
- Proof capture: Final screenshot of fleet or docs with the RC cutline and board state.
- Fallback: End on the markdown report and board smoke if the live scene is not available.
- No-go: Do not call this shipped public software or claim physical-phone acceptance without artifacts.

## Capture Checklist

- `capture-01-preflight-orientation`: Desktop / Board / Board screenshot or smoke output with event/task/review/blocked counts.
- `capture-02-launch-operator-stack`: Terminal / Unity / Launch/check output with private paths or secrets cropped, plus the Unity or report surface.
- `capture-03-fleet-overview`: Unity / Unity wide-shot screenshot or latest Unity proof artifact.
- `capture-04-focus-repository-ship`: Unity / Focused ship screenshot with selected node card visible.
- `capture-05-enter-interior`: Unity / Interior screenshot or short clip showing one navigable path and one panel.
- `capture-06-node-control-panel`: Unity / Panel screenshot with node id, timestamp/provenance, and read-only duty proof.
- `capture-07-phone-card-deck`: Phone / Browser Bridge / Phone/bridge screenshot plus `/api/last-command` or Unity acknowledgement; real-device proof requires attached phone artifacts.
- `capture-08-card-and-match-feedback`: Unity / Screenshot of selected card, feedback state, and proposal/review label.
- `capture-09-authority-and-review-boundary`: Board / Generated Data / Board/report screenshot showing grant id, rollback/safety notes, and no raw credentials.
- `capture-10-handoff-close`: Unity / Board / Wiki / Final screenshot of fleet or docs with the RC cutline and board state.

## Forbidden Claims

- Public release, installer, multiplayer, or production live service.
- Full physical-phone acceptance without attached real-device artifacts.
- Final art, final collision, final lighting, final level design, or final ship balance.
- Final win/loss rules, artifact ownership, or canon promotion without a separate promotion record.
- Review cards accepted automatically by the heartbeat.
- Credential access, live service mutation, paid external actions, or destructive cleanup unless separately evidenced and requested.

## Safety

- This slice writes generated JSON/schema/markdown/report mirrors only.
- It performs `0` credential reads, `0` live service calls, `0` dataset writes, `0` prefab writes, `0` persistent scene writes, `0` canon promotions, `0` generated asset promotions, `0` review decisions, `0` destructive cleanup, and `0` paid external actions.
