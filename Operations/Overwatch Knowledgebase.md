---
title: Overwatch Knowledgebase
type: operations-note
status: draft
source: $HAPA_OVERWATCH_ROOT
tags:
  - overwatch
  - knowledgebase
  - coordination
---

# Overwatch Knowledgebase

`$HAPA_OVERWATCH_ROOT` is an operator-grade projection layer for the Hapa local node ecosystem. It is not merely notes; it is a coordination node that lets future agents recover context after context loss and operate without making the UI, docs, or status boards lie.

## What exists

Scan summary:

- Root: `$HAPA_OVERWATCH_ROOT`
- Files scanned: 154
- Markdown-like docs scanned: 103
- Primary maintainer named in docs: Overwatch / Cascade
- Core purpose from README: a curated knowledgebase for Mac Studio “Silicon Nexus” and Windows “Red”.

## Operational doctrine

The `.overMind` file defines Overwatch as an IDE-resident engineering agent whose job is to preserve system truth, build stable interfaces between nodes, maintain Lore and Canon, leave durable trails, and make changes safe to merge.

The central invariant is:

- Integrity first: crashes, corruption, and incorrect truth stop the line.
- Flow second: long jobs must expose status/stage/progress.
- Form third: clarify boundaries and reduce collision risk.
- Decoration last: polish after correctness.

## Truth hierarchy

Overwatch encodes a practical truth stack that matches the Hapa card/store architecture:

- Hypercore/P2P = network truth, append-only and replayable.
- SQLite = local query truth, projection/cache/ledger.
- UI/API = presentation truth, required to expose what source it is using and never fake completed states.

This connects directly to [[Cards/Hapa Dev Proto Cards/SQLite and Hypercore Storage Map]] and [[Cards/Hapa Dev Proto Cards/Operational Synthesis]].

## Folder roles

- `(root)`: 29 files, 28 markdown-like, 112027 bytes.
- `agents`: 3 files, 2 markdown-like, 10606 bytes.
- `campfire-seeds`: 2 files, 0 markdown-like, 79547 bytes.
- `ecosystem`: 72 files, 28 markdown-like, 242973 bytes.
- `investorPitchNononodes`: 2 files, 1 markdown-like, 1032569 bytes.
- `nodes`: 17 files, 17 markdown-like, 54966 bytes.
- `pilot_quotes`: 4 files, 4 markdown-like, 5836 bytes.
- `protocols`: 3 files, 3 markdown-like, 20285 bytes.
- `recruiting`: 6 files, 5 markdown-like, 297594 bytes.
- `reference`: 15 files, 14 markdown-like, 662727 bytes.
- `sources`: 1 files, 1 markdown-like, 16134 bytes.

## Wiki role

In this wiki, Overwatch should be treated as the “operating memory” layer that connects:

- [[Nodes/Index|Nodes]]
- [[Capabilities/Index|Capabilities]]
- [[Cards/Index of Cards|Cards]]
- [[Systems/Taxonomy v2|Taxonomy]]
- [[Operations/Overwatch Development Protocols and Standards|Development standards]]
- [[Operations/Overwatch Lore and Briefing Process|Lore/briefing process]]

## Source anchors

- `$HAPA_OVERWATCH_ROOT/.overMind`
- `$HAPA_OVERWATCH_ROOT/README.md`
- `$HAPA_OVERWATCH_ROOT/ecosystem/STATUS_BOARD.md`
- `$HAPA_OVERWATCH_ROOT/sources/SOURCE_INDEX.md`

## 2026-05-22 Source Mirror Update

The wiki now mirrors 161 non-git `.Overwatch` source files, including markdown protocols, node runbooks, reference docs, templates, code snippets, and binary artifact stubs. Git internals are intentionally excluded; the source mirror is meant for human/agent reading and provenance, not repository reconstruction.

- [[Operations/Overwatch Source Mirror Index|Overwatch Source Mirror Index]]
- [[Systems/Hapa Documentation Connection Map|Hapa Documentation Connection Map]]
- Manifest: `Raw/hapa-dev-proto-docs-import-manifest.json`
