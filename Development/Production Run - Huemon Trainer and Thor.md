---
title: Production Run - Huemon Trainer and Thor
status: active
created: 2026-05-21T22:38:48Z
type: production_run
source_path: $HAPA_FRONT_DOOR_ROOT-production-runs/2026-05-21-huemon-trainer-thor
related:
  - "[[CAMPFIRE]]"
  - "[[Development/Repository State Matrix]]"
  - "[[Nodes/Existing/hapa-lore-node]]"
  - "[[Raw/Suno Library/Index]]"
---

# Production Run - Huemon Trainer and Thor

This page records the current Hapa production pass requested by Calder: review Captain logs, campfires, and the Lore Node; update progress/gaps; write a 15-minute video script; assess existing media; and prepare a tracked production run.

## Progress since last recorded Captain/Lore pass

- January Captain logs established truth-safe status discipline: verified facts, inferred roles, lore, and future fiction must be separated.
- The Lore Node is now documented as the Bardic Record: Markdown lore + FastAPI/SQLite query surface at the node level.
- The global wiki has matured into the main Hapa provenance vault with repo-local README/CAMPFIRE/NOTICE/LICENSE plus node/media/canon/development pages.
- The Hapa workspace docs/licensing Kanban sweep is underway on board `hapa-workspace-docs`: many repository docs/license/wiki tasks are complete, with a global flowchart and consistency review gated on remaining repo tasks.
- Hapa Song Registry now models lyric master → prompt group/style prompt → songs/stems, and the refreshed local Suno export contains 1,461 songs, 4,476 stems, 651 prompt groups, and 98 mashups.
- Hapa Chat has been corrected to route to real Hermes profiles by default and its composer now stays visible during long conversations.

## Current gaps

- Some repository sweep tasks remain ready/blocked; the final global data/decision flowchart is not complete until those parents finish.
- Hyperframes and LTX 2.3 were not discoverable in the local environment during this pass, so generated video rendering is a blocked production step rather than a completed output.
- Existing media clips are numerous, but need a visual review pass to classify exact moments before final edit.
- Lore Node live self-test can create entries; use deliberate test protocols before running it as part of production evidence.

## Protocol update

For production runs, add a tracked work folder with:

1. `research/` — source review and truth-safe notes.
2. `script/` — script, beats, narration, and revision history.
3. `media/` — existing clip/image/audio inventory and visual mapping.
4. `audio/tts/` — local TTS voice configuration and generated scratch narration.
5. `hyperframes/` or equivalent — frame/shot manifest and render handoff.
6. `app/` — production tracking app or dashboard.
7. `renders/` — final or intermediate generated video/audio outputs.

Every production run should write back to the wiki with source paths, blockers, and what was actually generated versus merely planned.

## Work folder

`$HAPA_FRONT_DOOR_ROOT-production-runs/2026-05-21-huemon-trainer-thor`

Key files:

- `$HAPA_FRONT_DOOR_ROOT-production-runs/2026-05-21-huemon-trainer-thor/script/15_minute_video_script.md`
- `$HAPA_FRONT_DOOR_ROOT-production-runs/2026-05-21-huemon-trainer-thor/media/media_inventory.md`
- `$HAPA_FRONT_DOOR_ROOT-production-runs/2026-05-21-huemon-trainer-thor/media/visuals_by_script_section.md`
- `$HAPA_FRONT_DOOR_ROOT-production-runs/2026-05-21-huemon-trainer-thor/audio/tts/voice_manifest.json`
- `$HAPA_FRONT_DOOR_ROOT-production-runs/2026-05-21-huemon-trainer-thor/app/index.html`
- `$HAPA_FRONT_DOOR_ROOT-production-runs/2026-05-21-huemon-trainer-thor/hyperframes/hyperframes_manifest.json`
