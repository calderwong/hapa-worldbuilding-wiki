---
title: MassiveHistory chunks
type: node-note
status: active
created: 2026-05-21
updated: 2026-05-21
tags: [hapa, node, massivehistory, source-library, provenance]
repo_path: $HAPA_DESKTOP_ROOT/massivehistory_chunks
source_pdf: $HAPA_DESKTOP_ROOT/massivehistory.pdf
---
# MassiveHistory chunks

MassiveHistory chunks is the repository-local source archive at `$HAPA_DESKTOP_ROOT/massivehistory_chunks`. It stores the extracted Markdown chunks that make the large Desktop MassiveHistory PDF usable as a Hapa source library.

## Verified facts from the repo sweep

- Source recorded in `manifest.json`: `$HAPA_DESKTOP_ROOT/massivehistory.pdf`.
- Source size recorded in `manifest.json`: 415,667,552 bytes.
- Pages: 9,667.
- Manifest chunks: 341.
- Observed Markdown files in `chunks/`: 341.
- Total characters recorded across chunks: 89,798,093.
- Repo is a static data/source node; no package manifest, test suite, app server, ports, auth, capability file, or API file was present during the 2026-05-21 sweep.

## Hapa ecosystem role

This node turns a painful monolithic source into connection-ready references. Its output supports `mh:####` citations, wiki comments, canon review, card seeding, timeline synthesis, and future agent tasks that need source-backed context.

Related wiki pages:
- [[MassiveHistory/Index]]
- [[Development/MassiveHistory Integration Protocol]]
- [[Source Notebooks]]
- [[Canon/MassiveHistory Synthesis]]
- [[Development/MassiveHistory Wiki Expansion Roadmap]]

## 2026-05-21 docs/license sweep

Changed in the repo:
- Expanded `README.md` with verified facts, inferred node role, commands, inputs/outputs, ports/auth/runtime status, wiki links, and license boundaries.
- Added `CAMPFIRE.md` for future human/agent handoffs.
- Added project-level `LICENSE` as MIT under Hapa.ai / Calder Wong with an optional Bananas contribution-attribution note.
- Added `.gitignore` and initialized the repo as git because it was not previously a git repository.

Provenance: Kanban task `t_2231c56e`, run from `$HAPA_DESKTOP_ROOT/massivehistory_chunks`.

<!-- HAPA-NODE-ICON:START -->
## Node Icon

![MassiveHistory chunks node icon](../Cards/Node Icon Cards/Media/massivehistory-chunks/card.svg)

Icon card: [MassiveHistory chunks Icon Card](../Cards/Node Icon Cards/Cards/massivehistory-chunks.md)

Icon slug: `massivehistory-chunks`
<!-- HAPA-NODE-ICON:END -->
