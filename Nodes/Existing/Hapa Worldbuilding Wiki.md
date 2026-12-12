---
node_id: hapa-worldbuilding-wiki
title: Hapa Worldbuilding Wiki
type: repository / knowledgebase-node
status: active source map / vault boundary documented
source_path: "$HAPA_WIKI_ROOT"
updated: 2026-06-02
tags: [node, wiki, obsidian, canon, provenance, cards, knowledgebase]
license: MIT under Hapa.ai / Calder Wong
bananas_attribution: optional
---

# Hapa Worldbuilding Wiki

`Hapa_Worldbuilding_Wiki` is the Hapa ecosystem's global canon and provenance source map. It is not a service node by itself; it is a Markdown/Obsidian knowledgebase that other nodes read from, generate into, or render through the sibling [[hapa-wiki-viewer]] app. Heavy source exports, generated corpora, media, and DB relations are companion vault payloads represented by pointer manifests.

## Verified facts from 2026-05-21 sweep

- Repository path: `$HAPA_WIKI_ROOT`
- Git state before sweep: source package with companion/vault boundary in progress.
- Package/runtime files searched: no root `package.json`, `pyproject.toml`, or `Package.swift` found.
- Local helper code found: `Raw/hapa-dev-proto-card-snapshot/build_card_wiki_vector.py`.
- Primary content: Markdown pages with YAML frontmatter and Obsidian-style wikilinks.
- Major data inputs: [[Source Notebooks]], raw NotebookLM exports, Desktop repository scans, Hapa Dev Proto card snapshots, MassiveHistory chunk reviews, media imports, and app-index manifests via `$HAPA_VAULT_ROOT/wiki/` pointer collections.
- Major outputs: canon pages, node pages, name pages, card-vector indexes, graph seeds, pointer manifests, and app-facing source manifests.
- Ports/auth: none verified in this repository. The viewer runtime belongs to `$HAPA_WIKI_VIEWER_ROOT`.

## Node role

This node is the map, not the engine. It gives Hapa agents and apps a stable place to find:

- Human onboarding: [[Canon/Introduction for Humans]]
- AI onboarding: [[Canon/Introduction for AIs]]
- Living canon navigation: [[Canon/Living Canon Map]]
- Repository and proto-node map: [[Nodes/Index]]
- Capability-first navigation: [[Capabilities/Index]]
- Hapa Dev Proto card vector: [[Cards/Hapa Dev Proto Cards/Index]]
- Operations/Overwatch context: [[Operations/Index]]

## Repository-local docs changed in sweep

- `README.md` now distinguishes verified repository role from inferred runtime and documents local checks, data inputs/outputs, license, and Bananas attribution.
- `CAMPFIRE.md` now gives future agents a Take/Reject/Add/Route/Residue entrypoint.
- `LICENSE` sets project-level MIT under `Hapa.ai / Calder Wong`.
- `NOTICE.md` preserves third-party/source notices and documents optional Bananas attribution.
- `.gitignore` excludes macOS/editor/cache noise, SQLite sidecars, local locks, raw/vault payloads, generated media, large JSON/JSONL exports, and large local-only Hypercore/RocksDB snapshots while keeping source docs, pointer manifests, and small diagrams available for tracking.
- `docs/PUBLICATION_BOUNDARY.md`, `docs/PATH_TOKENS.md`, `docs/VAULT_COLLECTIONS.md`, and `manifests/wiki-vault-collections.json` define the publication-safe source/vault split.

## Verification commands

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

## Open risks

- This vault contains large generated/raw assets; git tracking should stay intentional and avoid transient database sidecars or lock-heavy storage snapshots.
- Many pages are synthesized from source notebooks and should keep provenance labels instead of being treated as directly verified engineering state.
- Runtime smoke testing belongs in related app repos, especially [[hapa-wiki-viewer]] and [[hapa-dev-proto]].

## Related

- [[README]]
- [[CAMPFIRE]]
- [[NOTICE]]
- [[Nodes/Index]]
- [[Development/Repository State Matrix]]
- [[Development/Hapa Wiki Viewer App]]

<!-- HAPA-NODE-ICON:START -->
## Node Icon

![Hapa Worldbuilding Wiki node icon](../../Cards/Node Icon Cards/Media/hapa-worldbuilding-wiki/card.svg)

Icon card: [Hapa Worldbuilding Wiki Icon Card](../../Cards/Node Icon Cards/Cards/hapa-worldbuilding-wiki.md)

Icon slug: `hapa-worldbuilding-wiki`
<!-- HAPA-NODE-ICON:END -->

## Source registration · 2026-12-11

Owner `hapa-worldbuilding-wiki` maintains the `hapa-worldbuilding-wiki` source record. Start with `README.md` and
`hapa-node.json` in the source checkout. Baseline revision `ce0d627d29c8542459b3561b8bb66060b56ba3ee`.

Verified the node index and publication guide and compiled the snapshot builder source without running it. Registration covers source discovery only.

[[Nodes/Index]]
