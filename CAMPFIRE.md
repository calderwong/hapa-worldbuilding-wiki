---
title: Hapa Worldbuilding Wiki Campfire
type: campfire
status: active
updated: 2026-05-21
source_path: /Users/calderwong/Desktop/Hapa_Worldbuilding_Wiki
related:
  - "[[README]]"
  - "[[Nodes/Existing/Hapa Worldbuilding Wiki]]"
  - "[[Source Notebooks]]"
  - "[[Development/Hapa Wiki Viewer App]]"
---

# Hapa Worldbuilding Wiki Campfire

## Take

This repository is the Hapa canon and provenance vault. It holds Markdown/Obsidian pages, generated node notes, NotebookLM source reviews, Hapa Dev Proto card-vector pages, raw manifests, media assets, and graph seeds that other nodes can consume.

Verified local shape on 2026-05-21:

- Path: `/Users/calderwong/Desktop/Hapa_Worldbuilding_Wiki`
- Content/runtime: static Markdown wiki plus generated JSON/SQLite/media artifacts; no repository-local package runtime found.
- Local helper code: `Raw/hapa-dev-proto-card-snapshot/build_card_wiki_vector.py`
- Primary entrypoints: `README.md`, [[Source Notebooks]], [[Nodes/Index]], [[Canon/Living Canon Map]], [[Development/Repository State Matrix]], [[Cards/Hapa Dev Proto Cards/Index]]
- Viewer/runtime link: `/Users/calderwong/Desktop/hapa-wiki-viewer`, documented at [[Development/Hapa Wiki Viewer App]] and [[Nodes/Existing/hapa-wiki-viewer]]

## Reject

- Do not treat every page as verified runtime status. Much of this vault is canon, generated synthesis, lore, source review, or future-facing design.
- Do not erase raw provenance when compressing pages.
- Do not claim this repo itself exposes a port, API, or service unless a future smoke test proves one.
- Do not commit transient SQLite sidecars, macOS noise, local locks, or huge Hypercore/RocksDB storage snapshots unless there is an explicit archival reason.

## Add

When adding material, include enough residue for the next agent:

- YAML frontmatter with `title`, `type`, `status`, `updated` or `created`, and `source`/`source_path` when known.
- Obsidian wikilinks to related canon, node, system, card, and development pages.
- Provenance: source notebook IDs, repo path, raw manifest path, task ID, or source file path.
- A clear label separating verified technical fact from inferred role, metaphor, lore, and speculative future fiction.

## Route

- Canon/worldbuilding questions -> [[Canon/Living Canon Map]], [[Canon/World Bible]], [[Canon/Timeline]]
- Node/repo questions -> [[Nodes/Index]], [[Development/Repository State Matrix]], [[Capabilities/Index]]
- Source/provenance questions -> [[Source Notebooks]], `Raw/NotebookLM/`, `Raw/Desktop Repository Scan/`
- Card/vector retrieval questions -> [[Cards/Hapa Dev Proto Cards/Index]], `Raw/hapa-dev-proto-card-snapshot/hapa_dev_proto_card_manifest.json`
- App browsing questions -> [[Development/Hapa Wiki Viewer App]] and `/Users/calderwong/Desktop/hapa-wiki-viewer`

## Run / test / smoke

There is no repo-local package command verified here. Cheap checks from this repository:

```bash
python3 -m py_compile Raw/hapa-dev-proto-card-snapshot/build_card_wiki_vector.py
python3 - <<'PY'
import json
from pathlib import Path
for name in [
    'Raw/app-index/hapa-wiki-viewer-index.json',
    'Raw/hapa-dev-proto-card-snapshot/hapa_dev_proto_card_manifest.json',
    'Systems/cards_graph_seed.json',
]:
    with Path(name).open() as f:
        json.load(f)
    print(f'ok {name}')
PY
```

Run the interactive viewer from the sibling app repo, not this vault:

```bash
cd /Users/calderwong/Desktop/hapa-wiki-viewer
npm start
npm test
npm run index
```

## Inputs and outputs

Inputs:

- NotebookLM synthesis and source-review exports.
- Desktop repository scans and Overwatch scans.
- Hapa Dev Proto Hypercore/SQLite card snapshots and manifests.
- MassiveHistory chunk reviews and generated graph seeds.
- Local visuals, videos, YouTube/library indexes, and media imports.

Outputs:

- Human-readable Markdown canon, node, system, development, card, and name pages.
- Obsidian-style wikilink graph.
- App-facing JSON manifests and graph seeds.
- Local media assets used by the wiki viewer.

## License / attribution

Project-level license: MIT under `Hapa.ai / Calder Wong`; see `LICENSE`.

Preserve third-party notices and source provenance. Contributors may opt into optional Bananas work-contribution tracking for attribution; see [[NOTICE|License Notice and Bananas Attribution]].

## Residue

This is the place where Hapa remembers. Compress aggressively, but leave retrieval handles.
