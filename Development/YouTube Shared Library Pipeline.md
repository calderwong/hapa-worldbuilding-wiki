---
title: YouTube Shared Library Pipeline
type: development-note
status: active
tags: [youtube, shared-library, attribution, datastore]
---
# YouTube Shared Library Pipeline

The YouTube Shared Library turns watched videos into a local Hapa source library for research, attribution, and idea lineage.

## Source Of Truth

Use Google Takeout for the full watch history export. Browser history is useful as a hint, but it is not complete enough to serve as the Hapa source of truth.

Expected Takeout files:

- `Takeout/YouTube and YouTube Music/history/watch-history.json`
- `Takeout/YouTube and YouTube Music/history/watch-history.html`

## Local Datastore

The datastore lives at:

`Raw/YouTube/youtube-library.sqlite`

It tracks:

- videos and watch events
- creators and channel metadata
- transcript jobs
- enrichment jobs
- wiki export jobs
- relations between watched sources and Hapa wiki pages

## Queue Flow

Run from `$HAPA_WIKI_VIEWER_ROOT`:

```bash
npm run youtube:init
npm run youtube:import -- --path /path/to/takeout.zip
npm run youtube:queue
npm run youtube:transcripts -- --limit 25
npm run youtube:enrich -- --limit 25 --include-without-transcript
npm run youtube:creators -- --limit 25
npm run youtube:wiki -- --limit 50
npm run youtube:status
```

Transcript and creator metadata jobs use `yt-dlp` when available. If it is missing, those jobs are marked blocked and can be rerun later after installing `yt-dlp` or setting `YTDLP_PATH`.

## Enrichment

The default enrichment pass is deterministic: it summarizes from available transcript text, tags topics, and links videos to likely Hapa wiki pages by lexical overlap.

For higher quality summaries, run:

```bash
npm run youtube:enrich -- --limit 25 --provider openai --include-without-transcript
```

This uses `HAPA_OPENAI_API_KEY` or `OPENAI_API_KEY` with `gpt-4o-mini` by default.

## Wiki Output

The exporter writes:

- `YouTube/Index.md`
- `YouTube/Videos/*.md`
- `YouTube/Creators/*.md`

These pages should be treated as source notes and attribution scaffolding. Human review still decides whether a source directly influenced a Hapa concept.
