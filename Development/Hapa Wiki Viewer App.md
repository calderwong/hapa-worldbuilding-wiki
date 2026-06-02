---
title: Hapa Wiki Viewer App
type: development-note
status: working-prototype
created: 2026-05-18
app_path: $HAPA_WIKI_VIEWER_ROOT
bundle_path: $HAPA_WIKI_VIEWER_ROOT/dist/mac-arm64/Hapa Wiki Viewer.app
---

# Hapa Wiki Viewer App

The Hapa Wiki Viewer is a local Electron application created to browse this Markdown wiki as a living knowledgebase.

![Hapa wiki visual layer explainer](../Assets/Visuals/hapa-wiki-visual-layer.svg)

## Purpose

The app gives the Hapa worldbuilding/wiki folder a first local interface layer:

- Browse Markdown pages without opening an editor.
- Search pages, nodes, Cards, canon notes, development notes, and raw synthesis pages.
- Click Obsidian-style `[[wikilinks]]`.
- View backlinks and outgoing links for each page.
- Inspect Card retrieval metadata and frontmatter.
- Render wiki-relative image assets and index page visual references.
- See a small local graph around the current page.
- Open the source Markdown file in Finder when editing is needed.

## App location

Source project:

`$HAPA_WIKI_VIEWER_ROOT`

Built local app bundle:

`$HAPA_WIKI_VIEWER_ROOT/dist/mac-arm64/Hapa Wiki Viewer.app`

Default wiki folder:

`$HAPA_WIKI_ROOT`

## Run commands

From the app source folder:

```bash
npm start
```

To rebuild the local app bundle:

```bash
npm run build
```

To export a lightweight app-facing graph/card index:

```bash
npm run index
```

Generated index:

`Raw/app-index/hapa-wiki-viewer-index.json`

## Current verified index

At build time, the app indexed:

- 2,707 Markdown pages
- 30,060 wikilinks
- 2,222 Card-like pages

## Related wiki areas

- [[README|Wiki Home]]
- [[Cards/Index of Cards]]
- [[Cards/Hapa Dev Proto Cards/Index]]
- [[Nodes/Index]]
- [[Systems/Knowledge Graph]]
- [[Systems/Taxonomy v2]]
- [[Development/Desktop Repository Node Scan Synthesis]]

## Future upgrades

Potential next steps:

- Full-force graph view across the entire wiki.
- SQLite or vector search index for semantic search.
- Card retrieval deep links into `hapa-dev-proto` Hypercore/SQLite stores.
- Markdown editing with save/writeback.
- Canon status filters: technical, lore, speculative, raw, confirmed.
- Node dashboards for Hapa repositories and app states.
- Phamiliar/Name profile mode.


<!-- DISCOVERY_UPGRADE_2026_05_19 -->
## Discovery / Browse Upgrade

The viewer now supports a richer browse model for the expanded wiki:

- Section filter: jump between Names, Nodes, Cards, Canon, Systems, Development, and other top-level folders.
- Kind filter: use inferred page classes such as Card, Node, Name, Canon, System, Development, name-profile, node-index, and other frontmatter types.
- Status filter: browse seeds, expanded seeds, implemented notes, and other review states.
- Quick chips for high-use sections.
- Discovery buttons for Random, Nodes, Names, and Cards.
- Search now includes title, slug, section, kind, tags, topics, frontmatter, and body text.
- App index export now includes facets as well as stats, graph, and card retrieval metadata.

Current verification after the upgrade:

- 2,726 Markdown files indexed.
- 31,672 wikilinks indexed.
- 2,222 card-like pages indexed.
- Tests pass: 3/3.
- npm audit: 0 vulnerabilities.
- Electron macOS build succeeds at `$HAPA_WIKI_VIEWER_ROOT/dist/mac-arm64/Hapa Wiki Viewer.app`.

Supporting wiki scaffolds added:

- [[Names/Expanded Name Graph]]
- [[Nodes/Node Graph v2]]
- [[Development/Wiki Browse and Discovery Upgrade Notes]]

<!-- VISUAL_LAYER_2026_05_20 -->
## Visual Layer Upgrade

The viewer now treats Markdown image references as first-class wiki data:

- Markdown images are extracted into the page index as `images`.
- Wiki-relative image paths are resolved to local `file://` URLs at render time, so assets in `Assets/Visuals/` display inside Electron instead of resolving relative to the app bundle.
- The sidebar stats include a visual count.
- Page cards show a visual count when a page contains images.
- The right rail lists the current page's image alt text and source path.

Initial seeded visuals:

- [[Assets/Visuals/README|Hapa Visual Asset Index]]
- [[README|Wiki Home]]
- [[Canon/World Bible]]
- [[Nodes/Node Graph v2]]
- [[Cards/Index of Cards]]
- [[Systems/Phamiliars Field Guide]]

Current verification after the visual layer upgrade:

- 2,862 Markdown files indexed.
- 33,424 wikilinks indexed.
- 2,222 card-like pages indexed.
- 16 Markdown image references indexed.
- Tests pass: 4/4.

## Page Hero Image Job

The viewer repo now has a resumable batch job to generate one hero image per wiki page:

```bash
cd $HAPA_WIKI_VIEWER_ROOT
npm run images:plan -- --limit 25
npm run images:generate -- --provider hapa-ltx --limit 25 --apply
```

The job stores prompt files, outputs, and run state under:

`Assets/Visuals/Page Heroes/page-image-manifest.json`

The local Hapa LTX node / ERNIE backend has been smoke-tested against [[Canon/Introduction for Humans]].
