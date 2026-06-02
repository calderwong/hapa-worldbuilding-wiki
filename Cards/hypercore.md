---
title: "Hypercore"
type: card
card_type: "protocol"
status: "explicit"
source: NotebookLM card extraction
source_notebooks:
  - "Mimi Phan Complete AI and Mathematics Archive"
  - "The Hapa Protocol AI and The Union"
related:
  - "Block-Web"
  - "Merkle DAG"
  - "Sovereign Memory"
---

# Hypercore

Type: protocol

Canon status: explicit

An append-only, P2P data structure that forms the immutable backbone of the Hapa storage layer. [143, 145, 146]

## Extracted card text

### Card: Hypercore
Type: protocol
Canon status: explicit
One-line summary: An append-only, P2P data structure that forms the immutable
backbone of the Hapa storage layer. [143, 145, 146]
Key details:
- Uses Merkle DAGs (Ordered Merkle logs) for fast verification and provenance.
[147-149]
- Enables offline functionality; syncing occurs automatically when peers are
found. [148, 150, 151]
- Efficient local commit times (O(1) hash + 64 bytes) often under 10ms. [150,
152, 153]
Related Names/links: [[Block-Web]], [[Sovereign Memory]], [[Merkle DAG]]
Source/provenance: bootstrap-summary-notebook-hapa-130srcs.txt;
foundations-high-level-bridge-10-26-2025-snapshot.md

## Provenance

- The Hapa Protocol AI and The Union (`2628d61d-bd12-4b23-a104-2deeb878f06a`): bootstrap-summary-notebook-hapa-130srcs.txt; foundations-high-level-bridge-10-26-2025-snapshot.md
- Mimi Phan Complete AI and Mathematics Archive (`9da0ee03-a6d4-49fa-a092-c6d4ae667245`): Mimi Phan: The Complete AI and Mathematics Archive [34-36]

## Additional extracted variants

### Card: Hypercore
Type: artifact
Canon status: explicit
One-line summary: A peer-to-peer, append-only ledger protocol serving as the
"brainstem" for Hapa's storage layer [27, 34, 35].
Key details:
- Ensures a "Lossless History" by physically refusing to delete the past [33,
36].
- Supports high-performance local commits (under 10ms) and multimodal streaming
[26, 37].
- Every interaction is hashed into a Merkle DAG structure for cryptographic
lineage [36, 38].
Related Names/links: [[Block-Web]], [[Sovereign Memory]], [[Sovereign Memory]]
Source/provenance: Mimi Phan: The Complete AI and Mathematics Archive [34-36]
