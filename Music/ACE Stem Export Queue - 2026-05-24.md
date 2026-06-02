---
title: "ACE Stem Export Queue - 2026-05-24"
type: music_derivative_export
status: verified-test
generated_by: hermes-agent
created: 2026-05-24T18:49:34Z
source_registry: "$HAPA_FRONT_DOOR_ROOT-song-registry/data/registry.json"
source_queue: "$HAPA_FRONT_DOOR_ROOT-song-registry/data/ace-stem-queue/state.json"
tags: [hapa, music, stems, ace-studio, demucs, derivative-production, song-registry]
---
# ACE Stem Export Queue - 2026-05-24

## Summary

The Hapa Song Registry now has a verified five-song stem-export queue path. The queue selected five `"You Heard Me Hummin'"` variations, prepared deterministic folders under `data/ace-stems/<songId>/`, and produced a basic two-stem pair for each selected song.

The successful pass used a local Demucs fallback (`htdemucs --two-stems=vocals`) because hands-free ACE Studio GUI export remains uncalibrated. The important operational rule is preserved: the queue does not count a job as complete until readable `vocals.wav` and `music.wav` files exist on disk.

## Verified Output Folders

| # | Song ID | Status | Folder | Outputs |
|---:|---|---|---|---|
| 1 | `0af2f7dd-ee01-43ad-adda-bda86bfea0f8` | completed | `$HAPA_FRONT_DOOR_ROOT-song-registry/data/ace-stems/0af2f7dd-ee01-43ad-adda-bda86bfea0f8` | `vocals.wav`, `music.wav` |
| 2 | `9a0b20c0-86ce-44d7-bb6a-15fe5ee74a0c` | completed | `$HAPA_FRONT_DOOR_ROOT-song-registry/data/ace-stems/9a0b20c0-86ce-44d7-bb6a-15fe5ee74a0c` | `vocals.wav`, `music.wav` |
| 3 | `5a5c28a4-ced3-40c7-ab09-214b699ffeed` | completed | `$HAPA_FRONT_DOOR_ROOT-song-registry/data/ace-stems/5a5c28a4-ced3-40c7-ab09-214b699ffeed` | `vocals.wav`, `music.wav` |
| 4 | `9b3dbf6c-64bf-4c0d-b807-ac1b29b3e406` | completed | `$HAPA_FRONT_DOOR_ROOT-song-registry/data/ace-stems/9b3dbf6c-64bf-4c0d-b807-ac1b29b3e406` | `vocals.wav`, `music.wav` |
| 5 | `a7c0b324-c47d-45d5-b9dd-c67095da14d6` | completed | `$HAPA_FRONT_DOOR_ROOT-song-registry/data/ace-stems/a7c0b324-c47d-45d5-b9dd-c67095da14d6` | `vocals.wav`, `music.wav` |

All ten output files were verified with `ffprobe` as readable stereo PCM WAV files at 44.1kHz.

## Queue State After Pass

- `mode`: `stopped`
- `activeJobId`: `null`
- first five job statuses: `completed`
- `telemetry.completed`: `5`
- source-of-truth state: `$HAPA_FRONT_DOOR_ROOT-song-registry/data/ace-stem-queue/state.json`

## Commands

```bash
cd $HAPA_FRONT_DOOR_ROOT-song-registry
python3 scripts/ace_stem_queue.py queue --replace --limit 5
python3 scripts/export_five_stems_demucs.py 5
python3 scripts/ace_stem_queue.py monitor
```

Dependency note from calibration:

```bash
python3 -m pip install --user demucs soundfile
```

`soundfile` was necessary because macOS torchaudio initially had no save backend for Demucs `.wav` output.

## Lore / System Implications

- The music node is becoming a derivative-production station, not only a playback/index node.
- Vocal/instrumental splits can become card inputs, loop ingredients, Phamiliar voice references, lyrical evidence layers, and remix/mashup ancestry materials.
- The queue pattern gives Hapa a reusable rule for all future media derivative work: action is not complete until generated files are verified in the correct folder and recorded into state/history.

## Follow-up Tasks

- Import the five verified stem pairs into `data/registry.json` and `data/hapa_registry.sqlite` as variation-specific `ACE Vocals` and `ACE Music` stem records.
- Add a registry verification that checks `data/ace-stems/<songId>/` pairs against song variation IDs.
- Calibrate ACE Studio GUI export only after its import/split/export buttons and error dialogs are fully mapped.
- Use the new `"You Heard Me Hummin'"` stems to test loop capture and mixer derivative provenance.
- Decide whether these Demucs outputs should be labeled `ACE Music`/`ACE Vocals`, `Demucs Vocals`/`Demucs Music`, or `Local Two-Stem Split` in the canonical registry UI.

## Connections

- [[Nodes/Existing/hapa-song-registry]]
- [[Music/Suno Registry Refresh - 2026-05-23]]
- [[Music/Hapa Music Canon Index]]
- [[Nodes/Proposed/Roll-The-Tapes-Node]]
- [[Nodes/Proposed/Media-Generation-Node]]

## Provenance

- `$HAPA_FRONT_DOOR_ROOT-song-registry/scripts/ace_stem_queue.py`
- `$HAPA_FRONT_DOOR_ROOT-song-registry/scripts/export_five_stems_demucs.py`
- `$HAPA_FRONT_DOOR_ROOT-song-registry/docs/ACE_STEM_SPLIT_AUTOMATION.md`
- `$HAPA_FRONT_DOOR_ROOT-song-registry/data/ace-stem-queue/state.json`
- `$HAPA_FRONT_DOOR_ROOT-song-registry/data/ace-stems/`
