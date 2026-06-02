---
title: Hapa Visual Asset Index
type: asset-index
status: active
created: 2026-05-20
---

# Hapa Visual Asset Index

This folder holds reusable visual assets for the Hapa Worldbuilding Wiki.

## GPT-Generated Visual Atlas

The first visual pass used built-in GPT image generation to create a four-panel atlas, then cropped that atlas into wiki-ready panels.

- `hapa-visual-atlas.png` — source atlas.
- `hapa-protocol-portal.png` — local-first canon / portal hero.
- `hapa-node-mesh.png` — node topology hero.
- `hapa-card-pipeline.png` — card and media generation hero.
- `hapa-phamiliar-field-guide.png` — Phamiliar system hero.

Prompt summary: a four-panel local-first worldbuilding wiki atlas with no readable text, no logos, and crop-safe quadrants for portal, node mesh, card pipeline, and Phamiliar field guide visuals.

## Deterministic Explainers

- `hapa-operating-loop.svg` — local input to card to Phamiliar review to node output loop.
- `hapa-node-topology-explainer.svg` — local-first node topology.
- `hapa-card-generation-flow.svg` — card, image, loop, and library workflow.
- `hapa-wiki-visual-layer.svg` — how the viewer resolves Markdown image links.

## Page Hero Automation

The Hapa Wiki Viewer project now includes a resumable page-image job:

```bash
cd $HAPA_WIKI_VIEWER_ROOT
npm run images:plan -- --limit 25
npm run images:generate -- --provider hapa-ltx --limit 25 --apply
```

Job behavior:

- Scans the wiki through the same indexer used by the viewer.
- Skips pages that already have Markdown image references unless `--include-existing` is passed.
- Writes prompts, outputs, and `page-image-manifest.json` under `Assets/Visuals/Page Heroes/`.
- Uses `--apply` to insert the generated hero image immediately after the page's first `#` heading.
- Resumes safely by skipping manifest entries that already succeeded unless `--force` is passed.

Provider options:

- `--provider dry-run` creates prompt files and manifest entries without generating images.
- `--provider hapa-ltx` uses the local Hapa LTX node / ERNIE image backend.
- `--provider openai` uses the OpenAI Images API, but the current saved project key still requires organization verification before `chatgpt-image-latest` will run.

Smoke test completed:

- `Canon/Introduction for Humans` generated successfully through `hapa-ltx`.
- Output: `Assets/Visuals/Page Heroes/canon-introduction-for-humans-a4af4c16.png`.
- The image reference was inserted into the page Markdown and picked up by the viewer index.
