---
title: SQLite and Hypercore Storage Map
type: storage_map
---

# SQLite and Hypercore Storage Map

Live storage:

- Repo: `$HAPA_DEV_PROTO_ROOT`
- Electron user data: `$HAPA_HOME/Library/Application Support/hapa-ag`
- Hypercore storage: `$HAPA_HOME/Library/Application Support/hapa-ag/storage`
- SQLite projection: `$HAPA_HOME/Library/Application Support/hapa-ag/persistence.db`
- Snapshot used for extraction: `$HAPA_WIKI_ROOT/Raw/hapa-dev-proto-card-snapshot/storage_snapshot_20260519`

SQLite rows: 4401
Hypercore latest card states: 1941

## SQLite projection counts

- standard / video: 2489
- Rule / null: 742
- Concept / null: 645
- standard / null: 305
- Entity / null: 88
- standard / image: 73
- Protocol / null: 15
- System / null: 6
- set / image: 4
- Process / null: 4
- Concept/Rule / null: 3
- Tool / null: 2
- Architecture / null: 2
- Artifact / null: 2
- Primitive / null: 2
- Legendary Creature — Construct Architect / null: 1
- Quest / null: 1
- Sanctum / null: 1
- Skill / null: 1
- Class / null: 1
- Mission / null: 1
- Interface/System / null: 1
- Node / null: 1
- Condition Card / null: 1
- Legendary Module / null: 1
- Action + Economy / null: 1
- Debug Action / Social Signal / null: 1
- Relic / null: 1
- System Component / null: 1
- Axiom / null: 1
- Rule/Mechanic / null: 1
- Mechanism / null: 1
- Algorithm / null: 1
- Role / null: 1

## Retrieval contract for future app

For fast UI/search, query SQLite `cards` and/or `card_fts`. For authoritative state, read the Hypercore named by `core_name` or `hell-week-card-${card_id}`, parse JSON records, and choose the latest `card-state` event.

The generated manifest file gives a direct bridge:

`Raw/hapa-dev-proto-card-snapshot/hapa_dev_proto_card_manifest.json`
