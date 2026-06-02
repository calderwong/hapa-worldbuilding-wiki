---
title: Hapa Keys Node
type: repository-note
status: documented
updated: 2026-05-21
repo_path: $HAPA_KEYS_NODE_ROOT
provenance: repository documentation/licensing sweep t_8bb7f563
license: MIT - Hapa.ai / Calder Wong
bananas_attribution: optional
---

# Hapa Keys Node

Hapa Keys Node is a local, loopback-by-default key-management node in the Hapa repo mesh. It exposes a FastAPI service, CLI, and small browser UI for storing, checking, and retrieving service credentials for authenticated local callers.

## Verified repository facts

- Repository path: `$HAPA_KEYS_NODE_ROOT`
- Runtime: Python FastAPI + Uvicorn
- Service package: `hapa_keys_node/`
- UI: `web/index.html`
- Tests: `tests/test_app.py`
- Default bind: `127.0.0.1:8733`
- Public endpoints: `GET /`, `GET /health`
- Authenticated endpoints: `GET /capabilities`, `GET /v1/keys`, `GET /v1/keys/{service}`, `GET /v1/keys/{service}/value`, `PUT /v1/keys/{service}`, `DELETE /v1/keys/{service}`
- Default storage: SQLite at `data/hapa_keys_node.sqlite3` unless overridden
- Token source: `HAPA_KEYS_NODE_TOKEN`, `HAPA_KEYS_NODE_TOKEN_FILE`, or generated `.node_token`

## Role in the Hapa ecosystem

Verified role: local API key registry and inspection surface.

Inferred ecosystem role: infrastructure support for adjacent Hapa nodes that need provider credentials such as Gemini, OpenAI, AIMLAPI, Firebase, or Revid. Because the node can return raw key values to authenticated callers, it should be treated as local secret-handling infrastructure rather than public product surface.

Links: [[Repository State Matrix]], [[Second Pass Connections and Taxonomy]], [[Hapa]], [[Campfire Ritual]]

## Commands

```bash
cd $HAPA_KEYS_NODE_ROOT
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m hapa_keys_node start
```

Test/check commands documented by the sweep:

```bash
python3 -m compileall hapa_keys_node tests
. .venv/bin/activate && pytest -q
```

## Documentation and license changes from 2026-05-21 sweep

- Expanded repo `README.md` with verified role, API surface, config, storage, security notes, and Hapa wiki links.
- Created repo `CAMPFIRE.md` with Hapa agent orientation.
- Added project-level MIT `LICENSE` under `Hapa.ai / Calder Wong`.
- Documented optional Bananas work-contribution tracking for contributor attribution.

## Open risks / next sharpening

- No package metadata file is present; this is runnable from the repo but not yet packaged as an installable distribution.
- Stored key values are plaintext in the local SQLite database; filesystem trust remains part of the security boundary.
- Integration with other Hapa nodes was not proven in this note; only repository-local API/tests are verified here.
