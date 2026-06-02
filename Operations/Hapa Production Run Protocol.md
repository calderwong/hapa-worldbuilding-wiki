---
title: Hapa Production Run Protocol
type: protocol
status: active
created: 2026-05-21T22:35:59Z
related:
  - "[[CAMPFIRE]]"
  - "[[Operations/Captain Log - Huemon Trainer and Thor Production Run]]"
  - "[[Development/Production Run - Huemon Trainer and Thor]]"
---

# Hapa Production Run Protocol

Use this protocol when turning Hapa context, lore, repos, media, or node activity into a script, video, deck, trailer, or public artifact.

## 1. Start with truth-safe source review

Review at least:

- Latest Captain logs and check-ins.
- Relevant repo `CAMPFIRE.md` files.
- Hapa Lore Node records if the run depends on prior narrative/canon.
- The global wiki pages that represent the subject.

Separate:

- verified runtime facts,
- repository/documentation facts,
- inferred role,
- lore/metaphor,
- speculative future fiction,
- blocked or unverified production steps.

## 2. Create a work folder

Every production run should have a durable folder with:

```text
research/
script/
media/
audio/tts/
hyperframes/ or render-pipeline/
ltx/ or generative-video-requests/
renders/
app/
logs/
```

The folder should include a `README.md` and a production tracker app or manifest.

## 3. Write back to the wiki

Create or update:

- a Development production-run page,
- an Operations/Captain Log page when the run changes system memory,
- any relevant Protocol page when the workflow itself becomes reusable.

## 4. Prefer existing media before generation

Inventory existing clips/images first. Use generated video only to fill gaps.

For every suggested asset, preserve:

- path,
- role in the script,
- whether it is already available or needs generation,
- visual-review status.

## 5. Track generative-media blocks honestly

If Hyperframes, LTX, ComfyUI, or a model is not installed, create a render manifest and mark the step blocked. Do not claim a generated render exists until it does.

## 6. Local TTS protocol

Use local TTS for scratch narration when possible. For macOS, `say` is acceptable for scratch/pilot audio. Store a `voice_manifest.json` mapping characters to voices and generated sample files.

## 7. Completion criteria

A production run is complete only when it has:

- source review notes,
- script or outline,
- media inventory and shot map,
- voice/TTS plan or samples,
- render pipeline status,
- tracker app/manifest,
- wiki writeback,
- explicit gaps and next actions.
