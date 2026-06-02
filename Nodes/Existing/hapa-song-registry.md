---
title: hapa-song-registry
type: music / stem registry node
status: working scaffold / five-song stem export verified
source_path: "$HAPA_FRONT_DOOR_ROOT-song-registry"
updated: 2026-05-24T18:49:34Z
license: MIT — Hapa.ai / Calder Wong
bananas_attribution: optional
tags:
  - node
  - music
  - suno
  - stems
  - electron
  - bananas
---

# hapa-song-registry

`hapa-song-registry` is a local Electron registry for the downloaded Suno/Hapa music library. It indexes songs, stems, lyric timing, metadata, prompt material, similarity links, mashup lineage, and playback/DAW surfaces.

## Provenance

- Repository: `$HAPA_FRONT_DOOR_ROOT-song-registry`
- Local docs updated: `README.md`, `CAMPFIRE.md`, `LICENSE`, `.gitignore`, `package.json`, `package-lock.json`, `requirements.txt`
- Sweep note: 2026-05-21 docs/licensing pass verified repository files and current `data/registry.json` counts before updating this page.

## Feature Demo

<video controls preload="metadata" src="../../Assets/Videos/Node Demos/hapa-song-registry-demo.mp4"></video>

## Interfaces

- UI: Electron desktop app via `npm start`.
- Registry rebuild: `npm run ingest`.
- Integrity check: `npm run check`.
- Unit tests: `npm test` after `python3 -m pip install -r requirements.txt`.
- Lyric timing analysis: `npm run analyze-lyrics`.
- Network/API surface: none found in this repo; this is a local desktop app with Electron IPC, not an HTTP service.

## Inputs / Outputs

Inputs:

- Suno telemetry export at `$HAPA_DESKTOP_ROOT/suno-library/suno_library_metadata.json`.
- Local Suno audio files under `$HAPA_DESKTOP_ROOT/suno-library`.
- External lyric roots: `$HAPA_DESKTOP_ROOT/Hapa Song Lyrics` and `$HAPA_DESKTOP_ROOT/Hapa Song Library`.

Outputs:

- `data/registry.json` JSON cache.
- `data/hapa_registry.sqlite` SQLite registry.
- `data/lyric_timings/*.json` per-song lyric timing files.
- `data/history_events.json` local action/event residue.
- Optional `data/derivatives/` loop and mixer outputs.
- `data/ace-stems/<songId>/vocals.wav` and `music.wav` verified two-stem outputs from the ACE/Demucs queue path.

## 2026-05-24 Stem Export Queue Pass

Recent local update: the node gained an ACE Studio / ACE Step stem-splitting control plane plus a verified Demucs fallback export path.

- Queue/control script: `$HAPA_FRONT_DOOR_ROOT-song-registry/scripts/ace_stem_queue.py`.
- Reproducible five-song fallback exporter: `$HAPA_FRONT_DOOR_ROOT-song-registry/scripts/export_five_stems_demucs.py`.
- Runbook: `$HAPA_FRONT_DOOR_ROOT-song-registry/docs/ACE_STEM_SPLIT_AUTOMATION.md`.
- NPM shortcuts added for queue operation: `ace:queue`, `ace:serve`, `ace:start`, `ace:pause`, `ace:stop`.
- Verified test condition: five queued `"You Heard Me Hummin'"` variations each produced readable `vocals.wav` and `music.wav` files under `data/ace-stems/<songId>/`.
- Queue state after verification: first five jobs `completed`, `telemetry.completed = 5`, mode `stopped`, no active job.
- Technical caveat: the successful five-song pass used Demucs `htdemucs --two-stems=vocals`, not hands-free ACE GUI export. ACE Studio GUI automation remains a calibration target; queue files on disk remain the source of truth.

This makes the music node more than a catalog: it is now beginning to operate as a local derivative-production station that can turn a song variation into a reusable vocal/instrumental pair for cards, loops, lore review, and future mixer work.

## Capabilities Observed

- SQLite persistence and JSON app cache.
- Song, stem, lyric, prompt, tag, model, duration, local-path, prompt-group, and mashup indexing.
- Faceted search by theme, instrument, mood, message, model, audio/stem presence, prompt group, content type, and variation range.
- Local song playback and filtered playlist queueing.
- Stem toggles, mute/solo, volume/pan controls, and Web Audio shared-clock stem sessions.
- Audio-derived lyric line timing with confidence values.
- Loop capture and mixer derivative creation through ffmpeg.

## Verified Snapshot

Current `data/registry.json` counts observed during the 2026-05-23 Suno refresh and rechecked during the 2026-05-24 stem export pass:

- songs: 1,666
- stems: 4,476
- groups: 727
- similarities: 5,000
- external lyrics: 3
- lyric masters: 236
- prompt groups: 714
- mashups: 164
- lyric timings: 1,192

Previous 2026-05-21 docs/licensing snapshot had 1,461 songs, 638 groups, 206 lyric masters, 651 prompt groups, and 98 mashups. See [[Music/Suno Registry Refresh - 2026-05-23]].

## Hapa Role

Verified role: a local music/stem registry and workstation node for the Suno/Hapa library.

Inferred ecosystem role: substrate for [[Nodes/Proposed/Roll-The-Tapes-Node]], [[Nodes/Proposed/Media-Generation-Node]], lyric/prompt lineage, stem reuse, and canon review. These are downstream uses, not active services inside this repo.

## License / Attribution

Project-level license is MIT under Hapa.ai / Calder Wong. Contributors may opt into Bananas work-contribution tracking for attribution. Bananas is attribution/accounting metadata, not an extra restriction on the MIT license. Third-party dependency notices remain in dependency metadata and are not replaced by the project-level license.

## Related Areas

- [[Canon/Living Canon Map]]
- [[Cards/Index of Cards]]
- [[Nodes/Proposed/Roll-The-Tapes-Node]]
- [[Nodes/Proposed/Media-Generation-Node]]
- [[Raw/Suno Library/Index]]

<!-- HAPA-NODE-ICON:START -->
## Node Icon

![hapa-song-registry node icon](../../Cards/Node Icon Cards/Media/hapa-song-registry/card.svg)

Icon card: [hapa-song-registry Icon Card](../../Cards/Node Icon Cards/Cards/hapa-song-registry.md)

Icon slug: `hapa-song-registry`
<!-- HAPA-NODE-ICON:END -->
