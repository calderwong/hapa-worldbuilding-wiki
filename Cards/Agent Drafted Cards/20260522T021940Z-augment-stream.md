---
title: "Augment Stream"
type: hapa_card_draft
status: draft
generated_by: hapa-wiki-growth-agent
pass_id: 20260522T021940Z
created: 2026-05-22T02:23:13.637551+00:00
sources:
  - "Artifacts/Media Library.md"
card_type: "artifact"
hapa_dev_proto_card_id: "hapa-wiki-growth-20260522T021940Z-augment-stream"
media: {"enabled": true, "image_path": "$HAPA_WIKI_ROOT/Assets/Hapa Wiki Growth Cards/20260522T021940Z/augment-stream.png", "loop_video_path": "$HAPA_WIKI_ROOT/Assets/Hapa Wiki Growth Cards/20260522T021940Z/augment-stream-loop.mp4", "prompt_path": "$HAPA_WIKI_ROOT/Assets/Hapa Wiki Growth Cards/20260522T021940Z/augment-stream-media-prompt.txt", "provenance_path": "$HAPA_WIKI_ROOT/Assets/Hapa Wiki Growth Cards/20260522T021940Z/augment-stream-media-provenance.json", "provider": "hapa-ltx-node", "node_url": "http://127.0.0.1:8753", "agents": ["hapa-wiki-growth-agent", "mtplx-qwen36-27b-optimized-speed", "hapa-ltx-node"], "image_job": "b391eba1f3dc", "loop_video_job": "d0e3536504ec", "image_sha256": "d3cc9c1b157ecb8d3615a01fdce25d2f33335fced30565c7ad1bbbed1ef226c8", "loop_video_sha256": "b81c084c091621f039ed754ef320dd2516fe943aa86e69d61e6cd83a651ce91e"}
---
# Augment Stream

## Card Text
A curated sequence of landscape images and eight-second video clips, exported from a Flow environment and indexed for wiki augmentation.

## Meaning
Represents the living archive of sustained attention. The Augment Stream captures moments of creative or meditative flow, preserving them as standardized visual anchors that bridge local files to the broader wiki ecosystem.

## Signals
- Consistent 8-second duration and landscape aspect ratios.
- Hybrid JSON/SQLite persistence architecture.
- Tags: `flow`, `landscape`, `short-clip`.
- UUID-based tracking with human-readable markdown formatting.

## Reversed/Failure Mode
Index desynchronization. When the JSON cache drifts from the SQLite vault, augment cards fail to surface, leaving wiki pages visually hollow. The stream becomes fragmented, losing its rhythmic continuity.

## Source Echoes
- `Raw/Artifacts/artifact-media-index.json`
- `$HAPA_ARTIFACTS_ROOT/Takeout 2/Flow/`
- Viewer augment card suggestion pipeline

## Links To
- Media Library Architecture
- Flow State Documentation
- SQLite Persistence Layer
- Visual Framing Conventions

## Provenance
- `Artifacts/Media Library.md` (Pass 20260522T021940Z)

## Generated Media

![Generated card image](../../Assets/Hapa Wiki Growth Cards/20260522T021940Z/augment-stream.png)
- Loop video: `$HAPA_WIKI_ROOT/Assets/Hapa Wiki Growth Cards/20260522T021940Z/augment-stream-loop.mp4`
- Media prompt: `$HAPA_WIKI_ROOT/Assets/Hapa Wiki Growth Cards/20260522T021940Z/augment-stream-media-prompt.txt`
- Media provenance: `$HAPA_WIKI_ROOT/Assets/Hapa Wiki Growth Cards/20260522T021940Z/augment-stream-media-provenance.json`

## Agent / App Registration

- Growth agent: `hapa-wiki-growth-agent`
- Text model: `mtplx-qwen36-27b-optimized-speed`
- Media node: `hapa-ltx-node` at `http://127.0.0.1:8753`
- hapa-dev-proto card id: `hapa-wiki-growth-20260522T021940Z-augment-stream`
- hapa-dev-proto manifest: `$HAPA_DEV_PROTO_ROOT/data/hapa-wiki-growth-cards/hapa-wiki-growth-20260522T021940Z-augment-stream.json`
- hapa-dev-proto SQLite projection: `$HAPA_HOME/Library/Application Support/hapa-ag/persistence.db`

## Source Artifacts

- [[Artifacts/Media Library.md]]
