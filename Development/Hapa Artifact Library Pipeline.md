---
title: Hapa Artifact Library Pipeline
type: development-pipeline
status: active
tags: [artifacts, pipeline, wiki-viewer, persistence]
---
# Hapa Artifact Library Pipeline

The artifact library turns `$HAPA_ARTIFACTS_ROOT` into wiki-native memory without copying the full source vault.

## Persistence
- SQLite datastore: `Raw/Artifacts/artifact-library.sqlite`
- Viewer media index: `Raw/Artifacts/artifact-media-index.json`
- Generated thumbnails: `Assets/Artifacts/thumbnails/`
- Converted NotebookLM notes: `Artifacts/NotebookLM Notes/`

## Commands
```bash
npm run artifacts:init
npm run artifacts:scan
npm run artifacts:wiki
npm run artifacts:status
npm run index
```

## Card Augmentation
The wiki indexer reads `Raw/Artifacts/artifact-media-index.json`, scores media against page titles, tags, topics, summaries, and slugs, and exposes the best matches as artifact augment cards in the viewer sidebar.

## Operating Notes
- Source media remains in `hapa-artifacts`; the wiki stores paths, metadata, and thumbnails.
- NotebookLM HTML notes are converted to markdown pages so they can be searched and linked.
- Flow media is cataloged as image/video assets with dimensions, duration, tags, and previews.
