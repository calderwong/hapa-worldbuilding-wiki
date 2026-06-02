---
title: YouTube Watch History Transcript Database Run
type: development-run-report
status: active
tags: [youtube, takeout, transcripts, metadata, source-library]
---
# YouTube Watch History Transcript Database Run

## Source

- Google Takeout directory: `$HAPA_ARTIFACTS_ROOT/Takeout`
- Watch history file used: `Takeout/YouTube and YouTube Music/history/watch-history.html`
- Working Hapa node/script: `$HAPA_WIKI_VIEWER_ROOT/scripts/youtube-library.js`

## Datastore

- SQLite database: `$HAPA_WIKI_ROOT/Raw/YouTube/youtube-watch-history-v2.sqlite`
- Transcript folder: `$HAPA_WIKI_ROOT/Raw/YouTube/transcripts/`
- Generated wiki index: `$HAPA_WIKI_ROOT/YouTube/Index.md`

## Current Counts

- Imported watch events: 26,442
- Unique videos: 19,970
- Channels/creators: 6,624
- Google Ads-marked video rows: 465
- Non-ad video rows queued for transcript work: 19,505
- Video metadata rows fetched so far: 10
- Successful transcript rows so far: 10
- Deterministically enriched rows so far: 75
- Generated YouTube video wiki pages so far: 75

## Script Improvements Made

- Added `.tgz` / `.tar.gz` Takeout archive support in addition to folders and `.zip` exports.
- Fixed the legacy HTML parser so it reads only the primary watch-history content cell instead of accidentally treating Takeout settings links as channel links.
- Added `raw_json.isAd` detection from `From Google Ads` detail blocks.
- Updated queueing so Google Ads rows are retained in the database but skipped for transcript jobs.
- Added `video_metadata` jobs and `npm run youtube:metadata` to fetch compact yt-dlp metadata into `videos.metadata_json`.
- Added a transcript fallback through `youtube-transcript-api` when yt-dlp cannot download captions because of YouTube PO-token/SABR restrictions.

## Commands Used

```bash
cd $HAPA_WIKI_VIEWER_ROOT
node --no-warnings scripts/youtube-library.js init --db $HAPA_WIKI_ROOT/Raw/YouTube/youtube-watch-history-v2.sqlite
node --no-warnings scripts/youtube-library.js import-takeout --db $HAPA_WIKI_ROOT/Raw/YouTube/youtube-watch-history-v2.sqlite --path '$HAPA_ARTIFACTS_ROOT/Takeout'
node --no-warnings scripts/youtube-library.js queue-all --db $HAPA_WIKI_ROOT/Raw/YouTube/youtube-watch-history-v2.sqlite
node --no-warnings scripts/youtube-library.js run-metadata --db $HAPA_WIKI_ROOT/Raw/YouTube/youtube-watch-history-v2.sqlite --limit 10
node --no-warnings scripts/youtube-library.js run-transcripts --db $HAPA_WIKI_ROOT/Raw/YouTube/youtube-watch-history-v2.sqlite --limit 10
node --no-warnings scripts/youtube-library.js run-enrichment --db $HAPA_WIKI_ROOT/Raw/YouTube/youtube-watch-history-v2.sqlite --limit 50 --include-without-transcript
node --no-warnings scripts/youtube-library.js export-wiki --db $HAPA_WIKI_ROOT/Raw/YouTube/youtube-watch-history-v2.sqlite --limit 50
```

## Successful Transcript Samples

| Video ID | Title | Channel | Characters | Source |
|---|---|---|---:|---|
| `fMJ2XkfVu1o` | What Really Happened to ISIS | The Infographics Show | 36,954 | youtube-transcript-api |
| `Z6G8ievsfEI` | Divers TRAPPED On The Ocean Floor | Diving Gone Wrong | Scary Interesting | 27,736 | youtube-transcript-api |
| `KCpsjx3WlsI` | The Sa Piqueta Cave Incident | Cave Exploring Gone WRONG | Scary Interesting | 27,222 | youtube-transcript-api |
| `ZgowoQxDKEA` | Cave Exploring Gone WRONG | The Shaft Cave Disaster | Scary Interesting | 24,535 | youtube-transcript-api |
| `_oYxi56_5-I` | Something TERRIFYING Discovered On Submarine | Diving Gone Wrong | Scary Interesting | 21,299 | youtube-transcript-api |

## Blockers / Notes

- `yt-dlp` metadata works, but transcript download via yt-dlp currently hits YouTube PO-token/SABR caption restrictions.
- `youtube-transcript-api` successfully fetched 10 transcripts, then YouTube began returning IP-block errors after repeated requests. The next safe run should be slower/batched and ideally use cookies/proxy/PO-token support.
- The original default database path still exists from the earlier empty/first attempt: `$HAPA_WIKI_ROOT/Raw/YouTube/youtube-library.sqlite`. The active combined database for this run is the v2 path above.

## Next Queue

1. Add a polite throttle/backoff option before running more transcript batches.
2. Prefer metadata/enrichment in larger batches; keep transcript batches small until the YouTube IP block cools down.
3. Consider configuring yt-dlp cookies or PO-token support to reduce caption failures.
4. Add a Hapa-specific prioritizer so transcript jobs hit AI/worldbuilding/canon channels before ads, music videos, and low-signal reference material.
