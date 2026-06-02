---
title: "Generated Derivative Intake Schema"
type: systems_schema
status: draft
created: 2026-05-24T18:49:34Z
generated_by: hermes-agent
tags: [hapa, provenance, generated-media, stems, cards, derivatives, registry]
---
# Generated Derivative Intake Schema

## Purpose

Hapa now has multiple source-to-derivative paths: Flow media exports, Grok Imagine bundles, LTX card images/loops, Suno song refreshes, ACE/Demucs stem splits, loop renders, and mixer derivatives. This schema gives those artifacts a shared intake grammar so they can become cards, wiki evidence, registry records, or lore references without losing provenance.

## Core Record

```json
{
  "id": "derivative_<stable_id>",
  "sourceKind": "song|video|image|card|conversation|notebook|manual_note|mixed",
  "sourceId": "registry song id, card id, post id, conversation id, or notebook source id",
  "sourcePath": "/absolute/path/or/source/url",
  "localPath": "/absolute/path/to/generated/file",
  "relativeWikiPath": "Assets/... or data/... when applicable",
  "outputKind": "vocals|music|loop_video|image|thumbnail|transcript|mix|card_draft|manifest",
  "tool": "ACE Studio|Demucs|Hapa LTX|Grok Imagine|Flow|ffmpeg|Hermes Agent|manual",
  "toolVersion": "optional version/model/build",
  "commandOrPrompt": "exact command, prompt, or UI route when available",
  "createdAt": "ISO-8601 timestamp",
  "byteSize": 0,
  "sha256": "optional but preferred",
  "durationSeconds": 0,
  "mediaShape": "audio/wav|video/mp4|image/png|text/markdown|json/manifest",
  "reviewStatus": "raw|verified-file|visually-reviewed|canon-candidate|canon-approved|rejected|blocked",
  "intendedTargets": ["wiki page", "card id", "node id", "song id", "lore motif"],
  "registryImportStatus": "not-imported|queued|imported|failed|not-applicable",
  "historyEventIds": [],
  "notes": "uncertainties, caveats, auth limits, or human-review needs"
}
```

## Required Minimum for File-Based Derivatives

A derivative should not be treated as usable Hapa memory unless it has:

- source pointer,
- local path,
- output kind,
- tool or process name,
- review status,
- provenance note,
- file existence verification.

For audio/video/image files, add byte size and either duration/shape metadata or a note explaining why inspection failed.

## Review States

| State | Meaning |
|---|---|
| `raw` | Collected or produced, not inspected. |
| `verified-file` | Exists on disk and can be read by the relevant tool (`ffprobe`, image parser, markdown parser, JSON parser, etc.). |
| `visually-reviewed` | Human/agent reviewed observable content and tags only what can be seen/heard/read. |
| `canon-candidate` | Candidate for canon/lore page, still requires curator judgment. |
| `canon-approved` | Human-promoted or explicitly accepted canon. |
| `rejected` | Kept for provenance but not used as lore/source evidence. |
| `blocked` | Missing auth, corrupt file, unavailable source, or unresolved rights/provenance. |

## Current Examples

### ACE/Demucs Two-Stem Split

- Source: `$HAPA_DESKTOP_ROOT/suno-library/_You Heard Me Hummin'_ - 0af2f7dd.mp3`
- Tool: `Demucs htdemucs --two-stems=vocals`
- Output folder: `$HAPA_FRONT_DOOR_ROOT-song-registry/data/ace-stems/0af2f7dd-ee01-43ad-adda-bda86bfea0f8/`
- Outputs: `vocals.wav`, `music.wav`
- Review state: `verified-file`
- Registry status: `not-imported` as first-class stems at the time of this note.
- Wiki digest: [[Music/ACE Stem Export Queue - 2026-05-24]]

### Grok Imagine Bundle

- Source page: `https://grok.com/imagine/agent/225e3b8a-1c96-4a72-91be-a9a4b63f8f4e`
- Local bundle: `$HAPA_DESKTOP_ROOT/grok-imagine-agent-225e3b8a-media`
- Outputs: 20 public media files, 4 missing/not-public IDs.
- Review state: `raw` to `verified-file`; visual review still needed.
- Wiki digest: [[Development/Auto Growth/20260523T083646Z-grok-imagine-public-media-ingest]]

### Hapa Wiki Growth Card Media

- Source: selected wiki artifacts/cards/history files.
- Tool: Hapa LTX node / image + video generation backend.
- Outputs: `Assets/Hapa Wiki Growth Cards/<pass-id>/<card-slug>.png`, `<card-slug>-loop.mp4`, prompt/provenance sidecars.
- Review state: `verified-file` when sidecars and hashes exist; `canon-candidate` until curator review.
- Ledger: [[Operations/Hapa Wiki Growth Ledger]]

## Connections

- [[Music/ACE Stem Export Queue - 2026-05-24]]
- [[Development/Historical Artifact Sharpening Pass - 2026-05-24]]
- [[Development/Auto Growth/20260523T083646Z-grok-imagine-public-media-ingest]]
- [[Nodes/Existing/hapa-song-registry]]
- [[Nodes/Proposed/Media-Generation-Node]]
- [[Cards/Index of Cards]]

## Open Questions

- Should every derivative receive a card immediately, or should only reviewed derivatives become cards?
- Should audio stems live first in the song registry and then project into cards, or should cards be the top-level derivative registry?
- Should `sha256` be mandatory for all generated media once the pipeline is stable?
