# Phase 6 Architecture Pass And Backlog Refill

Date: 2026-06-01
Owner: Overwatch
Project: `hapa-black-horizon-mvp`
Phase: Phase 6 / Release Candidate Flight

## Purpose

Phase 5 drained the non-blocked Operator Alpha backlog and left the project in a useful but review-heavy state: the demo stack is broad, the proof archive is deep, and the remaining physical phone acceptance work is correctly blocked on real-device artifacts.

Phase 6 should turn that proof into a release-candidate flight: one run path, one review story, one human handoff, and one clear line between what is real today and what remains gated.

## Current Baseline

- Board before refill: `128` tasks, `83` done, `42` review, `0` ready, `1` backlog, `0` in progress, `2` blocked, and `1067` append-only events.
- Remaining ordinary backlog: `hapa-black-horizon-mvp-source-roadmap-extract`, still Human/P2.
- Blocked hardware proof: `phase4-physical-phone-device-proof-session` and `phase5-physical-phone-controller-alpha`.
- Generated-data hub: `66` artifacts indexed, `64` Unity generated-data copies, `0` missing sources, `0` known mismatches.
- Operator Alpha proof now includes one-command launch, first-party Unity tests, Unity docs viewer, API parity, feature parity, stack parity, canon game-loop rules, release rollback smoke, demo route, content capture, ship cards, crew ops, and phone bridge evidence gates.
- Authority state: the 2026-05-31 human grant permits scoped credential access, live calls, dataset writes, Unity prefab writes, persistent scene writes, canon promotion, and generated asset promotion, with redaction, audit, rollback, and verification constraints.

## Reflection

What worked:

- The heartbeat loop successfully pulled safe P5 work until only blocked or human-owned work remained.
- The generated-data hub became the project memory spine; Unity, wiki, Second Brain, and the board can all point to the same artifacts.
- Hapa Space now has better protocol parity than it had at the start of P5: docs, manifest, testing, feature/API parity, launch script, docs viewer, and Unity tests are all present.
- The phone path is honest: local bridge/pairing/controls/motion/authority proof exists, but full physical-device acceptance is not claimed.

What is still weak:

- The product is easier to prove than to demo. The proof archive is rich, but a human still needs a crisp flight script.
- `42` cards in review is too much cognitive load for an outside reviewer.
- Physical-phone proof is the most visible blocked item because the QR/LAN story matters to the original second-screen card-controller concept.
- The source-roadmap backlog is now mostly a process artifact; P6 should either close it with evidence or split any remaining source-rooted ideas into better cards.
- The Unity scene is strong enough to explain the idea, but P6 needs to guard against visual regressions, especially focus/interior labels and demo-camera readability.

## Architecture Thesis

Phase 6 is `Release Candidate Flight`.

The product should be organized around four demo truths:

1. `Runtime proof`: what actually runs now in Unity, phone bridge, board server, generated-data loaders, tests, and one-command launch.
2. `Generated proposal`: cards, ships, match rules, canon packs, promotion plans, and builder concepts that are generated, inspectable, and not silently canon.
3. `Authority-capable`: operations the human has authorized in scope, but which must still preserve secrets, rollback, audit, and verification evidence.
4. `Blocked proof`: physical phone acceptance and any future live/canon/promotion claim that lacks the exact required artifacts.

Keep P6 narrow:

- Prefer packaging, proof compression, and demo polish over new feature breadth.
- Use board events as the coordination ledger.
- Mirror the architecture report to wiki and Second Brain so future agents can restart from the same context.
- Treat review cards as release-candidate material, not as an infinite backlog.
- Keep physical phone work blocked until attached real-device artifacts exist.

## Phase 6 Workstreams

1. `Release Candidate Cutline`: define what is in the RC, what is out, and what truth lane each claim belongs to.
2. `Human Demo Flight`: create a script a human can follow across Unity, phone bridge, board, docs, and evidence.
3. `Review Burn-Down`: group `42` review cards into evidence-backed decisions and follow-ups.
4. `Physical Phone Gate`: preserve simulator/local proof and block full acceptance until real-device artifacts are attached.
5. `Source Roadmap Closeout`: resolve the remaining source-roadmap backlog with source inventory or scoped cards.
6. `Capture And Handoff`: prepare recording, wiki, Second Brain, risk, and release manifest packs.

## P6 Backlog Refill

| Task | Owner | Priority | Column | Purpose |
| --- | --- | --- | --- | --- |
| `phase6-release-candidate-cutline` | Overwatch | P0 | ready | Define exactly what the human-demo RC includes, excludes, and labels by truth lane. |
| `phase6-human-demo-flight-script` | Green | P0 | ready | Produce a runnable Unity/phone/board/wiki demo script with visible cues and fallbacks. |
| `phase6-review-burn-down-evidence-pack` | Overwatch | P0 | ready | Compress `42` review cards into release evidence groups and recommended decisions. |
| `phase6-source-roadmap-extract-closeout` | Blue | P1 | ready | Close or split the last source-roadmap backlog item using current source inventory. |
| `phase6-unity-play-mode-proof-refresh` | Red | P1 | backlog | Refresh Unity proof for the RC route and catch focus/interior/readability regressions. |
| `phase6-demo-scene-polish-pass` | Red | P1 | backlog | Tighten visible scene/camera/interior surfaces used by the RC route. |
| `phase6-operator-demo-recording-pack` | Green | P1 | backlog | Package shots, narration, safe-screen rules, and proof overlays for content capture. |
| `phase6-physical-phone-artifact-capture-session` | Green | P1 | blocked | Collect missing real-device artifacts for full phone acceptance. |
| `phase6-generated-data-release-manifest` | Blue | P2 | backlog | Freeze generated artifacts, Unity copies, hashes, and truth lanes into an RC manifest. |
| `phase6-risk-register-and-rollback-pack` | Overwatch | P2 | backlog | Register demo/release risks, fallback routes, authority use, and rollback notes. |
| `phase6-canon-match-playtest-session` | Green | P2 | backlog | Run the current card/orbit/crew-duty rules as a proposal-only match transcript. |
| `phase6-human-handoff-wiki-index` | Overwatch | P2 | backlog | Create a single human-readable RC index across launch, demo, review, phone, data, and risks. |

Machine-readable sidecar: [phase6_architecture_backlog_2026_06_01.json]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/phase6_architecture_backlog_2026_06_01.json)

## Acceptance Bar

P6 should be considered successful when:

- A human can launch and run one RC demo route without reading the whole proof archive.
- Review pressure is grouped into a smaller set of release decisions, blockers, and follow-ups.
- Physical phone acceptance is either backed by attached real-device artifacts or remains explicitly blocked.
- Unity/demo proof, generated-data manifest, board state, wiki, and Second Brain agree on the RC boundary.
- The source-roadmap backlog is closed, superseded, or split into real owner-sized cards.
- No secrets, destructive cleanup, unrequested paid actions, or unverified authority claims appear in logs or artifacts.

## Immediate Pull Order

1. `phase6-release-candidate-cutline`
2. `phase6-human-demo-flight-script`
3. `phase6-review-burn-down-evidence-pack`
4. `phase6-source-roadmap-extract-closeout`

These four can run under Overwatch/Green/Overwatch/Blue while Red waits for a Unity-proof or polish pull. The physical-phone task is intentionally blocked until a human captures the required real-device artifacts.

## Refill Result

The refill appended `12` `task_created` events, `1` `task_blocked` event, and `1` checkpoint event to the Overwatch board.

- Board events after refill: `1081`
- Total tasks: `140`
- Done: `83`
- Review: `42`
- Ready: `4`
- Backlog: `8`
- In progress: `0`
- Blocked: `3`

Smoke verification: `node hapa-overwatch-kanban/bin/overwatch-kanban.mjs smoke hapa-black-horizon-mvp` passed with `ok=true`, `reviewTasks=42`, and blocked count `3`.
