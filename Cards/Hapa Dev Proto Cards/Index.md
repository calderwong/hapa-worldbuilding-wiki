---
title: Hapa Dev Proto Card Vector Index
type: card_vector_index
source_repo: $HAPA_DEV_PROTO_ROOT
sqlite_db: $HAPA_HOME/Library/Application Support/hapa-ag/persistence.db
hypercore_storage: $HAPA_HOME/Library/Application Support/hapa-ag/storage
hypercore_snapshot: Raw/hapa-dev-proto-card-snapshot/storage_snapshot_20260519
hypercore_cards_extracted: 1941
sqlite_projection_cards: 4401
---

# Hapa Dev Proto Card Vector Index

This is the wiki vector for the cards created inside `hapa-dev-proto`.

## What exists

- SQLite projection cards: 4401 rows in `persistence.db.cards`.
- Hypercore card-state cards extracted: 1941 latest card states.
- Card-library index records: see `Raw/hapa-dev-proto-card-snapshot/card_library_records.jsonl`.
- Retrieval manifest: `Raw/hapa-dev-proto-card-snapshot/hapa_dev_proto_card_manifest.json`.
- Per-card pages: `Cards/Hapa Dev Proto Cards/Cards/`.
- Topic pages: `Cards/Hapa Dev Proto Cards/Topics/`.
- Run pages: `Cards/Hapa Dev Proto Cards/Runs/`.

## Where the cards live

The live app stores cards in two layers:

1. Hypercore source of truth: `$HAPA_HOME/Library/Application Support/hapa-ag/storage`.
2. SQLite projection/cache: `$HAPA_HOME/Library/Application Support/hapa-ag/persistence.db`.

The code path is defined in `hapa-dev-proto/electron/p2p.ts`, `electron/cardManager.ts`, `electron/persistence.ts`, and `electron/SqliteAdapter.ts`. `cardManager.persistCard()` writes each Hell Week card to a named Hypercore `hell-week-card-${cardId}`; `appendToCore()` projects `card-library` index updates into SQLite; `SqliteAdapter` maintains the cards table and FTS table.

Important implementation note: the live Electron process had Hypercore RocksDB locks open, so I created a local snapshot under the wiki raw folder and removed copied `CORESTORE` device guard files from the snapshot only. The live card store was not modified.

## Topic slices

- [[interface-spaceship|Interface / Spaceship]] — 1477 cards. Linked anchor: [[hapa-spaceship-desktop-hijack|Interface / Spaceship]]
- [[hapa-protocol|Hapa Protocol]] — 1395 cards. Linked anchor: [[Hapa Protocol|Hapa Protocol]]
- [[sovereign-memory-roll-the-tapes|Sovereign Memory / Roll the Tapes]] — 1009 cards. Linked anchor: [[Roll-The-Tapes-Node|Sovereign Memory / Roll the Tapes]]
- [[agent-operations-overwatch|Agent Operations / Overwatch]] — 912 cards. Linked anchor: [[Overwatch-Node|Agent Operations / Overwatch]]
- [[governance-axioms|Governance / Axioms]] — 756 cards. Linked anchor: [[Mechanics Glossary|Governance / Axioms]]
- [[apple-silicon-singularity|Apple Silicon / Singularity]] — 754 cards. Linked anchor: [[Silicon-Nexus-Node|Apple Silicon / Singularity]]
- [[phamiliars-companions|Phamiliars / Companions]] — 743 cards. Linked anchor: [[Phamiliars-Companion-Node|Phamiliars / Companions]]
- [[card-system|Card System]] — 686 cards. Linked anchor: [[Card-Library-Node|Card System]]
- [[trust-keys-crypto|Trust / Keys / Crypto]] — 638 cards. Linked anchor: [[hapa-keys-node|Trust / Keys / Crypto]]
- [[cymatica-media-generation|Cymatica / Media Generation]] — 563 cards. Linked anchor: [[Media-Generation-Node|Cymatica / Media Generation]]
- [[wormhole|Wormhole]] — 464 cards. Linked anchor: [[Wormhole-Ingestion-Node|Wormhole]]
- [[anvil-forge|Anvil / Forge]] — 203 cards. Linked anchor: [[hapa-anvil-node|Anvil / Forge]]
- [[janus-world-simulation|Janus / World Simulation]] — 80 cards. Linked anchor: [[hapa-janus-world-node|Janus / World Simulation]]
- [[education-wontessori|Education / Wontessori]] — 20 cards. Linked anchor: [[World Bible|Education / Wontessori]]

## Card type distribution

- Rule: 763
- Concept: 701
- Unsorted: 314
- Entity: 98
- Protocol: 18
- System: 7
- Process: 5
- Concept/Rule: 4
- Mechanism: 2
- Tool: 2
- Architecture: 2
- Artifact: 2
- Primitive: 2
- Legendary Creature — Construct Architect: 1
- Quest: 1
- Land: 1
- Technology: 1
- Legendary Land: 1
- Sanctum: 1
- Skill: 1
- Class: 1
- Mission: 1
- Interface/System: 1
- Node: 1
- Condition Card: 1
- Legendary Module: 1
- Action + Economy: 1
- Debug Action / Social Signal: 1
- Relic: 1
- System Component: 1
- Axiom: 1
- Rule/Mechanic: 1
- Algorithm: 1
- Role: 1

## Forge/run slices

- [[run-1767694724230-6s0b4i|run-1767694724230-6s0b4i]] — 1779 cards; parents: CC-calder-cilver-air-surfHer-00368-dam-he-fined.got().txt (1779)
- [[run-1767625384361-5wbuth|run-1767625384361-5wbuth]] — 44 cards; parents: Untitled 7.txt (44)
- [[run-1767626951721-zqq0fr|run-1767626951721-zqq0fr]] — 41 cards; parents: full-send-yo.txt (41)
- [[run-1767690868535-178tu2|run-1767690868535-178tu2]] — 41 cards; parents: full-send-yo.txt (41)
- [[run-1768350297722-mc8p96|run-1768350297722-mc8p96]] — 34 cards; parents: Screenshot 2026-01-13 at 4.24.51 PM.png (34)
- [[run-1768285677740-ijr5i2|run-1768285677740-ijr5i2]] — 2 cards; parents: text-78416875CC3B-1.txt (2)

## Why this vector is useful

This vector turns the Hapa Dev Proto card runs into navigable memory. The cards are not just decorative: they encode system laws, constraints, failure lessons, node design ideas, lore metaphors, companion identities, and app architecture proposals. For future apps, this gives a stable bridge between wiki pages, SQLite ids, Hypercore core names/keys, and retrieval queries.





<!-- HAPA_DEV_PROTO_MEDIA_IMPORT:START -->
## Imported Media Augments

Last media import: `2026-05-21T22:38:39.058Z`.

- Live SQLite cards scanned: 6201.
- Media records with local files: 3523.
- Unique media assets available in the wiki: 1765.
- Media records with embedded generation metadata: 3522.
- Media assets copied into the wiki: 0.
- Existing parent card pages augmented: 1759.
- Media-card pages written: 0.
- Manifest: `Raw/hapa-dev-proto-card-snapshot/hapa_dev_proto_media_import.json`.

The viewer card browser uses these copied assets as cover media, while the retrieval metadata keeps the live `hapa-ag` SQLite row ids and source paths visible for agents.
<!-- HAPA_DEV_PROTO_MEDIA_IMPORT:END -->
