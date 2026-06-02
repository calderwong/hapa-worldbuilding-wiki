---
title: "Media Library Architecture"
type: auto_growth_article
status: draft
generated_by: hapa-wiki-growth-agent
pass_id: 20260522T021940Z
created: 2026-05-22T02:23:13.635546+00:00
sources:
  - "Artifacts/Media Library.md"
tags: ["hapa", "auto-growth"]
---
# Media Library Architecture

## Summary
The Hapa Wiki integrates a dedicated media library to surface visual and auditory artifacts as contextual augment cards. The system bridges a lightweight JSON index with a robust SQLite database for full persistence.

## Evidence
The viewer explicitly references `Raw/Artifacts/artifact-media-index.json` to suggest images and videos. The documentation notes that the full persistence layer is a SQLite database, indicating a hybrid approach for performance and reliability. Media items are cataloged with UUIDs, kind (image/video), source paths, dimensions, duration, and tags.

## Connections
- Links to the viewer's augment card rendering pipeline.
- Relates to local desktop archival structures (`hapa-artifacts/Takeout 2/Flow/`).

## Thoughts
The use of a JSON index over SQLite suggests a read-optimized cache for the viewer, while SQLite handles long-term storage and metadata queries. This is a common pattern for high-performance wiki frontends.

## Tasks
- Map the JSON schema to the SQLite table structure.
- Audit the viewer's fallback behavior if the JSON index is out of sync.

## Open Questions
- How frequently is the JSON index regenerated from SQLite?
- Does the SQLite schema track version history for each media artifact?

## Provenance
- `Artifacts/Media Library.md` (Pass 20260522T021940Z)
