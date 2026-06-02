---
title: hapa-lance-node
type: lance / local projection node
status: working scaffold
source_path: $HAPA_LANCE_NODE_ROOT
last_reviewed: 2026-05-27
license: MIT, Hapa.ai / Calder Wong
related:
  - "[[Hapa]]"
  - "[[Cards]]"
  - "[[Lore Node]]"
---

# hapa-lance-node

`hapa-lance-node` is a local, loopback-by-default Lance projection node for [[Hapa]]. It wraps the Lance dataset engine with a Hapa-style UI, CLI, and HTTP API so local canon, card, wiki, and memory artifacts can be projected into fast row/vector datasets for inspection and retrieval experiments.

It is a projection/index layer, not the source of truth for Hapa canon or memory.

## Feature Demo

<video controls preload="metadata" src="../../Assets/Videos/Node Demos/hapa-lance-node-demo.mp4"></video>

Short capture of the Hapa Lance Node UI after starting the local service on `http://127.0.0.1:8741`.

## Role

- **Not source of truth:** Lance datasets are generated projections and indexes, not canonical lore storage.
- **Best fit:** local rows, schemas, versions, samples, record append, markdown ingestion, JSONL ingestion, exact text search, deterministic embedding scaffolds, and retrieval-friendly views over Hapa artifacts.
- **Canonical partners:** the wiki and [[Lore Node]] remain the human-readable canon layer; append-only log / Hypercore-style lanes should carry lineage and network truth when available.
- **Connection opportunity:** humans and Hapa agents can discuss the same local dataset rows, samples, and search results without mutating source notes.

## Interface

- Repo: `$HAPA_LANCE_NODE_ROOT`
- UI: `http://127.0.0.1:8741`
- Launcher: `$HAPA_DESKTOP_ROOT/Hapa Lance Node.command`
- CLI: `python -m hapa_lance_node ...`
- API: `GET /health`, `GET /capabilities`, `GET /v1/datasets`, `POST /v1/ingest/jsonl`, `POST /v1/ingest/markdown-folder`, `GET /v1/datasets/{name}/search`, `POST /v1/datasets/{name}/vector-search`, `GET /v1/telemetry`

Authenticated API routes use a local bearer token from `HAPA_LANCE_TOKEN` or `$HAPA_LANCE_NODE_ROOT/.node_token`.

## Implemented Capabilities

Verified from repo code during the 2026-05-21 docs/licensing sweep:

- Create Lance datasets from JSON records.
- Append records to existing datasets.
- Inspect schema, row count, version count, and sample rows.
- Ingest JSONL files.
- Ingest markdown folders, including the Hapa wiki.
- Search string columns with compact snippets.
- Generate deterministic local text embeddings with `hapa-local-hash-v1`.
- Run Lance nearest-neighbor vector search over fixed-size `vector` columns.
- Report Hapa-style health, capabilities, and telemetry.

## Run and verification commands

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m hapa_lance_node start

python -m pytest tests
python -m hapa_lance_node self-test
```

The self-test starts the local service, checks health/capabilities, creates and appends records, runs text search, runs vector search, checks telemetry, and terminates the service.

## Data inputs / outputs

Inputs:

- JSON records from CLI/API.
- JSONL files.
- Markdown folders such as this wiki.
- Optional numeric vector fields.

Outputs:

- Lance datasets under `data/datasets/<safe-name>.lance` by default.
- JSON API/CLI payloads for metadata, samples, matches, capabilities, and telemetry.
- Local bearer token file `.node_token` unless overridden.

## License and attribution

Project-level license was clarified as MIT under Hapa.ai / Calder Wong in the repo `LICENSE` file. Contributors may optionally opt into Bananas work-contribution tracking for attribution; Bananas is optional attribution metadata and does not replace the MIT project license or third-party notices.

## Provenance / change log

- 2026-05-27: Follow-up docs safety pass verified tests/self-test still pass, kept README ecosystem context/screenshots, and added/committed repo-local GitHub secret-handling guidance in `SECURITY.md` plus safer `.gitignore` patterns. Source reviewed: `$HAPA_LANCE_NODE_ROOT`.
- 2026-05-21: Docs/licensing sweep updated `README.md`, created `CAMPFIRE.md`, added MIT `LICENSE`, added `.gitignore`, and updated this wiki note with verified commands, routes, data paths, Hapa role, and Bananas attribution language. Source reviewed: `$HAPA_LANCE_NODE_ROOT`.
- 2026-05-20: Earlier scaffold note captured node role, interface, and demo artifact.

## Next Lanes

- Replace the local hash embedding fallback with pluggable semantic embedding providers.
- Add hybrid search across exact text, semantic vector search, and canon metadata filters.
- Add lineage fields that point back to append-only log event IDs when those are available.
- Add Card-native schemas for canon cards, source cards, task cards, and node telemetry cards.

<!-- HAPA-NODE-ICON:START -->
## Node Icon

![hapa-lance-node node icon](../../Cards/Node Icon Cards/Media/hapa-lance-node/card.svg)

Icon card: [hapa-lance-node Icon Card](../../Cards/Node Icon Cards/Cards/hapa-lance-node.md)

Icon slug: `hapa-lance-node`
<!-- HAPA-NODE-ICON:END -->
