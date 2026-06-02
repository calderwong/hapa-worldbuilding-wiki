---
title: "Hapa Artifact Library"
type: auto_growth_article
status: draft
generated_by: hapa-wiki-growth-agent
pass_id: 20260522T013410Z
created: 2026-05-22T01:36:01.033684+00:00
sources:
  - "Artifacts/Index.md"
tags: ["hapa", "auto-growth", "system", "infrastructure"]
---
# Hapa Artifact Library

## Summary
The Hapa Artifact Library is the central indexing mechanism for the Hapa Wiki, designed to manage a massive repository of source material without duplicating the full 14 GB source vault.

## Evidence
- **Mechanism:** Generated from `Raw/Artifacts/artifact-library.sqlite`.
- **Source:** Indexes the mixed export folder at `$HAPA_ARTIFACTS_ROOT`.
- **Inventory:** 6207 files, 815 media assets, 3208 notes, 18 collections, 763 thumbnails.
- **Primary Sources:** NotebookLM (5351 files), Flow (726 files), YouTube (127 files).
- **Index File:** `Raw/Artifacts/artifact-media-index.json` used for viewer card augmentation.

## Connections
- **[[Development/Hapa Artifact Library Pipeline|Artifact Library Pipeline]]**: The development process for this index.
- **[[Artifacts/Media Library|Media Library]]**: The public-facing view of the indexed media.
- **[[Artifacts/NotebookLM Export Library|NotebookLM Export Library]]**: The largest subset of the index.

## Thoughts
The library acts as a 'map' rather than a 'copy' of the territory, allowing the Wiki to remain lightweight while referencing a dense, multi-gigabyte source of truth.

## Tasks
- Audit the `artifact-media-index.json` for broken links or missing metadata.
- Review the `NotebookLM` export process for consistency.

## Open Questions
- How frequently is the SQLite index regenerated?
- What constitutes the 'mixed export folder' beyond the listed source areas?

## Provenance
- `Artifacts/Index.md`
