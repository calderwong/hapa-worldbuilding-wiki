---
title: Hapa YuE2 Music Registration and Operations
type: operations / integration record
status: verified local registration
updated: 2026-09-20
node: hapa-music-node
tags:
  - operations
  - yue2
  - launcher
  - registration
  - second-brain
---

# Hapa YuE2 Music Registration and Operations

This record defines how the YuE2 node is launched, discovered, documented, and
retrieved without confusing it with the Song Registry.

## Standards review

The 2026-09-20 pass reread the Hapa protocol standards and process-boundary safety
rules before implementation. The standalone node was initialized as its own Git
repository before launcher implementation. The pass added a repository `AGENTS.md`,
updated the README and integration/build records, and kept upstream ownership,
license, local custody, and unverified runtime claims explicit.

## Canonical registration

| Surface | Registration |
| --- | --- |
| Implementation | `$HAPA_MUSIC_NODE_ROOT` / `hapa-music-node` |
| Desktop | `$HAPA_DESKTOP_ROOT/Hapa YuE2 Music.app` |
| Node Space | local endpoint `hapa-music-node`, port 8745, manual launch |
| Bundle identity | `Hapa YuE2 Music` resolves to `hapa-music-node` |
| Node map | AI, generation, music, and media section |
| Wiki | [[Nodes/Existing/hapa-music-node|Hapa YuE2 Music]] |
| Second Brain | refreshed ecosystem map, node skills, capability bridges, and v2 index |

The older label **Hapa Music** continues to resolve to
[[Nodes/Existing/hapa-song-registry|hapa-song-registry]].

## Operator commands

From `$HAPA_MUSIC_NODE_ROOT`:

```bash
./launch_hapa_music_desktop.command doctor
./launch_hapa_music_desktop.command start
./launch_hapa_music_desktop.command status
./launch_hapa_music_desktop.command stop
tests/launcher_lifecycle_test.sh
```

The desktop app runs the same `start` command and opens the UI only after the
public health probe succeeds.

## Failure and recovery behavior

- A healthy existing instance is reused.
- A non-Hapa listener on port 8745 is never killed or replaced.
- Startup polling is finite (80 half-second checks).
- Failed startup terminates only the child launched in that attempt.
- Stop requires the recorded PID and checks port ownership before signaling it.
- Jobs left active after process loss are recovered as interrupted by existing node logic.
- Logs are written to `data/launcher.log`; generated state is not stored in the app bundle.

## Model and data boundary

The default BF16 directory is approximately 7.0 GB and the optional 8-bit
directory is approximately 4.2 GB. Both are `m-a-p/YuE2-3B`; no 7B model is part
of this installation. Weights live under `$HOME/Models/yue2-mlx`, outside Git.
Jobs, artifacts, and exports remain node-local unless an operator explicitly
moves or imports them elsewhere.

## Known gaps

- Browser bearer injection is not at the newer HttpOnly same-origin session standard.
- Hapa Media Hub runtime registration is unverified.
- Song Registry and Music Viz relationships are documented candidates, not active
  automatic write routes.
- No launchd/login item is installed.
- Subjective audio-quality approval remains an operator decision.

## Verification checklist

- [x] Separate Git repository exists for the standalone node.
- [x] README, AGENTS, manifest, build state, integration map, and launcher docs align.
- [x] Desktop launcher bundle has a unique name and bundle identifier.
- [x] Launcher start/health/stop returns to the stopped baseline.
- [x] Node Space JavaScript and JSON/Markdown registrations parse.
- [x] Wiki links resolve to canonical node and operations pages.
- [x] Second Brain refresh completes and search returns the YuE2 node record.
- [ ] Media Hub runtime registration independently verified.
- [ ] HttpOnly same-origin browser session implemented.
