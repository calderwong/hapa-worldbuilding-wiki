---
title: hapa-wiki-viewer
type: repository / proto-node
status: working scaffold
source_path: "$HAPA_WIKI_VIEWER_ROOT"
license: MIT — Hapa.ai / Calder Wong
updated: 2026-05-21
tags:
  - node
  - wiki
  - electron
  - knowledgebase
---

# hapa-wiki-viewer

`hapa-wiki-viewer` is the local Electron viewer for `$HAPA_WIKI_ROOT`. It turns the Markdown vault into a searchable local app with wikilinks, backlinks, graph context, retrieval metadata, image rendering, video rendering, WikiOps comments/versions, and index exports.

## Ecosystem role

Verified role: local desktop knowledge-interface node for the Hapa wiki. It renders the filesystem vault for humans and agent workflows while keeping the Markdown vault and raw sidecar stores as the source of truth.

Inferred role: a bridge between Hapa canon/worldbuilding, node documentation, card retrieval metadata, and Phamiliar/agent operations. It should be treated as an interface and operation surface, not as the canonical datastore.

## Feature Demo

<video controls preload="metadata" src="../../Assets/Videos/Node Demos/hapa-wiki-viewer-demo.mp4"></video>

## Interfaces

- UI: Electron desktop app via `npm start` from `$HAPA_WIKI_VIEWER_ROOT`.
- Default input vault: `$HAPA_WIKI_ROOT`; `HAPA_WIKI_PATH` can override it.
- Index export: `npm run index` writes `Raw/app-index/hapa-wiki-viewer-index.json`.
- Test suite: `npm test` runs Node built-in tests under `test/*.test.js`.
- WikiOps: `npm run wikiops:status` and `npm run wikiops:serve` operate the local comments/versioning API backed by `Raw/WikiOps/wiki-ops.sqlite`.
- Packaged Desktop app observed in repo build output: `$HAPA_WIKI_VIEWER_ROOT/dist/mac-arm64/Hapa Wiki Viewer.app`.

## Capabilities Observed

- Loads the Hapa Worldbuilding Wiki vault by default.
- Builds an in-memory index of Markdown files, frontmatter, wikilinks, backlinks, card retrieval IDs, images, videos, facets, and artifact media matches.
- Supports Obsidian-style `[[wikilinks]]`.
- Shows backlinks, outgoing links, retrieval metadata, and graph context for pages.
- Resolves local Markdown image and video assets into app-safe file URLs.
- Exports app index data into `Raw/app-index/hapa-wiki-viewer-index.json`.
- Provides WikiOps comments, categories, page versions, appends, writes, and a local HTTP route layer through `scripts/wiki-ops.js`.

## Ports, auth, and trust boundary

- `npm start` runs a local Electron desktop app rather than a public browser server.
- `npm run wikiops:serve` starts an HTTP API from `scripts/wiki-ops.js`; tests bind to `127.0.0.1` on a dynamic port, so runtime port should be read from command output.
- No repository-local authentication layer was found for the Electron UI or WikiOps HTTP API. Keep it local-trust unless auth/network hardening is added.

## Licensing and attribution

Project-level license was documented as MIT under Hapa.ai / Calder Wong during the 2026-05-21 docs/licensing sweep. Contributors may optionally opt into Bananas work-contribution tracking for attribution/accounting; this is additive and does not replace MIT terms or third-party notices.

## Provenance

- Source repository reviewed: `$HAPA_WIKI_VIEWER_ROOT`.
- Local docs updated in that repo: `README.md`, `CAMPFIRE.md`, `LICENSE`, `.gitignore`, `package.json`, `package-lock.json`.
- This wiki page was refreshed during kanban task `t_6d72197f` to align the node note with repository-local docs and license posture.

## Related Areas

- [[Nodes/Index]]
- [[Cards/Index of Cards]]
- [[Development/Hapa Wiki Viewer App]]
- [[Development/Repository State Matrix]]
- [[YouTube/YouTube Shared Library]]

<!-- HAPA-NODE-ICON:START -->
## Node Icon

![hapa-wiki-viewer node icon](../../Cards/Node Icon Cards/Media/hapa-wiki-viewer/card.svg)

Icon card: [hapa-wiki-viewer Icon Card](../../Cards/Node Icon Cards/Cards/hapa-wiki-viewer.md)

Icon slug: `hapa-wiki-viewer`
<!-- HAPA-NODE-ICON:END -->
