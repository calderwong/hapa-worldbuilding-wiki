---
title: "Recent Node Update Pass - 2026-05-24"
type: development_update
status: draft
generated_by: hermes-agent
created: 2026-05-24T18:49:34Z
tags: [hapa, nodes, documentation, repo-scan, recent-updates]
---
# Recent Node Update Pass - 2026-05-24

## Summary

This pass checks recent local repository and wiki changes and sharpens the node/documentation map around the newest concrete work. The strongest new operational change is in [[Nodes/Existing/hapa-song-registry]]: the song registry now has a verified five-song two-stem export queue with deterministic output folders.

The broader repo scan also shows a cross-repository documentation normalization wave: Hapa app repos have recent README/security/licensing/doc-context changes, while the wiki now has fresh music, media-ingest, and auto-growth outputs from 2026-05-23.

## Recent Repository Observations

### hapa-song-registry

- Recent commits include `docs: improve README ecosystem context`, `docs: add README UI screenshot`, and `Document Hapa song registry licensing`.
- Current uncommitted work includes `docs/ACE_STEM_SPLIT_AUTOMATION.md`, `scripts/ace_stem_queue.py`, `scripts/export_five_stems_demucs.py`, `src/astros-hapa.css`, and SFX/UI script changes.
- `package.json` now includes queue shortcuts: `ace:queue`, `ace:serve`, `ace:start`, `ace:pause`, `ace:stop`.
- Verified queue result: 5/5 two-stem song folders completed; see [[Music/ACE Stem Export Queue - 2026-05-24]].

### hapa-dev-proto

- Recent commits include documentation/context alignment and the remaining Hapa nodes being added to the repository.
- Working tree has many `dist-renderer` deletions and `.gitignore` changes, so this repo should be treated as dirty/in-progress until the build artifact policy is clarified.
- Node wiki implication: keep [[Nodes/Existing/hapa-dev-proto]] as the central workbench, but avoid claiming that the newest build artifact cleanup is settled until the repo is verified.

### hapa-wiki-viewer

- Recent commits include README ecosystem context, README UI screenshot, and `feat: convert wiki rails to flyout dashboards`.
- Working tree includes `scripts/import-dev-proto-cards.js` changes and `SECURITY.md`.
- Node wiki implication: the viewer is increasingly the bridge between wiki documents, dev-proto cards, and rendered dashboard surfaces; changes should be reflected in viewer docs after verification.

### hapa-chat-app

- Recent commits include README ecosystem context, README UI screenshot, and Hapa Chat licensing.
- Current untracked `SECURITY.md` suggests the same repo-hardening wave applied here.

### hapa-wiki-growth-agent

- Recent commits include README ecosystem context, normalized repo metadata, and media + hapa-dev-proto registration for growth cards.
- Current state files and a prompt from `20260523T083019Z` are modified/untracked, matching the recent auto-growth passes in the wiki ledger.

## Wiki Updates Made In This Pass

- Updated [[Nodes/Existing/hapa-song-registry]] with:
  - current 1,666-song registry snapshot,
  - 164 mashups,
  - five-song stem export verification,
  - ACE/Demucs queue caveat,
  - new output convention under `data/ace-stems/<songId>/`.
- Added [[Music/ACE Stem Export Queue - 2026-05-24]] as the canonical digest for the verified 5-song stem export.
- Added this node update pass as a development index for recent repo/wiki drift.
- Added [[Development/Historical Artifact Sharpening Pass - 2026-05-24]] to connect older artifacts to the current node/media/music work.

## Sharpened Operating Interpretation

Hapa's current local system can be read as four linked rings:

1. Source memory ring: NotebookLM exports, ChatGPT export, MassiveHistory, Overwatch source mirror, Suno library, and generated-media bundles.
2. Node workbench ring: hapa-dev-proto, wiki viewer, song registry, chat app, and specialized local nodes.
3. Derivative-production ring: cards, stems, loops, generated images/videos, media manifests, and future registry imports.
4. Canon/review ring: wiki pages, lore dispatches, node pages, open questions, and human curation gates.

The newest change is that the music ring now crosses into derivative production: stem folders are verified files, not just metadata or UI scaffolding.

## Follow-up Tasks

- Import the five verified two-stem splits into the song registry's first-class stem schema.
- Decide whether Demucs-derived stems are canonically labeled as ACE queue outputs, Demucs outputs, or a neutral `Local Two-Stem Split` class.
- Re-run/verify the Hapa Wiki Viewer card import path after `scripts/import-dev-proto-cards.js` changes.
- Clarify whether `hapa-dev-proto/dist-renderer` deletions are intentional artifact cleanup or accidental working-tree drift.
- Add a small cross-node dashboard page that lists current verified node states: workbench, wiki viewer, song registry, chat app, growth agent.

## Provenance

- `$HAPA_FRONT_DOOR_ROOT-song-registry`
- `$HAPA_DEV_PROTO_ROOT`
- `$HAPA_WIKI_VIEWER_ROOT`
- `$HAPA_FRONT_DOOR_ROOT-chat-app`
- `$HAPA_FRONT_DOOR_ROOT-wiki-growth-agent`
- [[Operations/Hapa Wiki Growth Ledger]]
- [[Music/Suno Registry Refresh - 2026-05-23]]
