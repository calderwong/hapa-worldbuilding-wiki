---
title: Hapa Worldbuilding Wiki Campfire
type: campfire
status: active
updated: 2026-06-02
source_path: $HAPA_WIKI_ROOT
related:
  - "[[README]]"
  - "[[Nodes/Existing/Hapa Worldbuilding Wiki]]"
  - "[[Source Notebooks]]"

**For full context when using the wiki:** Combine with the **Hapa front door** for the live services, quickstart, architecture, glossary, and operator tools: `$HAPA_DESKTOP_ROOT/hapa/README.md` + new `docs/NEW_AGENT_QUICKSTART.md`, `ECOSYSTEM_ARCHITECTURE.md`, `GLOSSARY.md`.
  - "[[Development/Hapa Wiki Viewer App]]"
---

# Hapa Worldbuilding Wiki Campfire

## Take

This repository is the Hapa canon and provenance source map. It holds curated Markdown/Obsidian pages, generated node notes, top-level indexes, pointer manifests, small source diagrams, and graph seeds that other nodes can consume. Heavy raw exports, generated written corpora, media assets, and relation DBs belong in the companion vault.

Verified local shape on 2026-06-02:

- Path: `$HAPA_WIKI_ROOT`
- Content/runtime: static Markdown wiki plus vault pointer manifests; no repository-local package runtime found.
- Local helper code: `Raw/hapa-dev-proto-card-snapshot/build_card_wiki_vector.py`
- Primary entrypoints: `README.md`, [[Source Notebooks]], [[Nodes/Index]], [[Canon/Living Canon Map]], [[Development/Repository State Matrix]], [[Cards/Hapa Dev Proto Cards/Index]]
- Viewer/runtime link: `$HAPA_WIKI_VIEWER_ROOT`, documented at [[Development/Hapa Wiki Viewer App]] and [[Nodes/Existing/hapa-wiki-viewer]]

## Reject

- Do not treat every page as verified runtime status. Much of this vault is canon, generated synthesis, lore, source review, or future-facing design.
- Do not erase raw provenance when compressing pages.
- Do not claim this repo itself exposes a port, API, or service unless a future smoke test proves one.
- Do not commit transient SQLite sidecars, raw exports, generated app indexes, macOS noise, local locks, rendered media, or huge Hypercore/RocksDB storage snapshots unless there is an explicit archival reason.

## Add

When adding material, include enough residue for the next agent:

- YAML frontmatter with `title`, `type`, `status`, `updated` or `created`, and `source`/`source_path` when known.
- Obsidian wikilinks to related canon, node, system, card, and development pages.
- Provenance: source notebook IDs, repo path, raw manifest path, task ID, or source file path.
- A clear label separating verified technical fact from inferred role, metaphor, lore, and speculative future fiction.

## Route

- Canon/worldbuilding questions -> [[Canon/Living Canon Map]], [[Canon/World Bible]], [[Canon/Timeline]]
- Node/repo questions -> [[Nodes/Index]], [[Development/Repository State Matrix]], [[Capabilities/Index]]
- Source/provenance questions -> [[Source Notebooks]], `docs/VAULT_COLLECTIONS.md`, `$HAPA_VAULT_ROOT/wiki/raw/notebooklm/`
- Card/vector retrieval questions -> [[Cards/Hapa Dev Proto Cards/Index]], `manifests/wiki-vault-collections.json`
- App browsing questions -> [[Development/Hapa Wiki Viewer App]] and `$HAPA_WIKI_VIEWER_ROOT`
- Production/video/storytelling runs -> [[Operations/Hapa Production Run Protocol]] and a run page under `Development/`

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
cd "$HAPA_WIKI_VIEWER_ROOT"
npm start
npm test
npm run index
```

## Inputs and outputs

Inputs:

- NotebookLM synthesis and source-review exports via vault pointers.
- Desktop repository scans and Overwatch scans.
- Hapa Dev Proto Hypercore/SQLite card snapshots and manifests via vault pointers.
- MassiveHistory chunk reviews and generated graph seeds.
- Local visuals, videos, YouTube/library indexes, and media imports via vault pointers.

Outputs:

- Human-readable Markdown canon, node, system, development, card, and name pages.
- Obsidian-style wikilink graph.
- App-facing JSON manifests, pointer manifests, and graph seeds.
- Vault collection references used by the wiki viewer and retrieval nodes.

## License / attribution

Project-level license: CC BY 4.0 under `Hapa.ai / Calder Wong`; see `LICENSE`. Until December 27, 2026 it was MIT.

Preserve third-party notices and source provenance. Contributors may opt into optional Bananas work-contribution tracking for attribution; see [[NOTICE|License Notice and Bananas Attribution]].

## Residue

This is the place where Hapa remembers. Compress aggressively, but leave retrieval handles.
