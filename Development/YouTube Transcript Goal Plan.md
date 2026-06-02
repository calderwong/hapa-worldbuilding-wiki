# YouTube Transcript Goal Implementation Plan

> **For Hermes:** Use this as the operating plan for the long-running transcript acquisition goal. The objective is complete coverage, not speed.

**Goal:** Eventually acquire every available transcript for Calder's imported YouTube watch-history database without repeatedly triggering YouTube IP blocking.

**Architecture:** Use the existing `youtube-library.js` job queue as the source of truth, but wrap transcript fetching in a conservative goal runner that does tiny batches, stores cooldown state, detects block signatures, and resumes from SQLite. Metadata/enrichment can move faster; transcript fetching should run as a slow background/cron loop.

**Tech Stack:** Node.js `scripts/youtube-library.js`, Python watchdog/orchestrator, SQLite, yt-dlp, youtube-transcript-api, Hermes cron jobs.

---

## Current State

- Active DB: `$HAPA_WIKI_ROOT/Raw/YouTube/youtube-watch-history-v2.sqlite`
- Videos: 19,970
- Watch events: 26,442
- Transcript-eligible non-ad videos: 19,505
- Successful transcripts: 10
- Known transcript failures: 10
- Failure mode: yt-dlp captions hit YouTube PO-token/SABR restrictions; transcript-api then worked briefly and hit YouTube `IpBlocked` after repeated attempts.

## Strategy

1. Keep the SQLite queue as the durable resume point.
2. Do not bulk transcript fetch.
3. Run one transcript attempt per goal tick by default.
4. Add random sleep only between attempts if a manual run requests more than one attempt.
5. Detect block signatures:
   - `IpBlocked`
   - `too many requests`
   - `blocked by YouTube`
   - `HTTP Error 429`
6. On block, store `blocked_until` in a state JSON file and exit cleanly.
7. Use exponential cooldown:
   - first block: around 12 hours plus jitter
   - next consecutive block: around 24 hours
   - then 48 hours
   - max 96 hours
8. Let metadata jobs run in small batches because they are useful and lower risk.
9. Later improvement: prioritize high-signal Hapa/canon/AI/worldbuilding videos before ads/music/low-signal videos.
10. Later improvement: add authenticated/cookie or proxy lanes if YouTube keeps blocking unauthenticated transcript API calls.

## Files Added

- `$HAPA_WIKI_VIEWER_ROOT/scripts/youtube-transcript-goal.py`

## Goal Runner Commands

Dry run:

```bash
cd $HAPA_WIKI_VIEWER_ROOT
python3 scripts/youtube-transcript-goal.py --dry-run --verbose
```

Single conservative tick:

```bash
cd $HAPA_WIKI_VIEWER_ROOT
python3 scripts/youtube-transcript-goal.py --max-attempts 1 --metadata-limit 5 --verbose
```

Manual overnight slow run, only after cooldown:

```bash
cd $HAPA_WIKI_VIEWER_ROOT
python3 scripts/youtube-transcript-goal.py --max-attempts 3 --metadata-limit 10 --min-sleep 600 --max-sleep 1800 --verbose
```

## State File

- `$HAPA_WIKI_ROOT/Raw/YouTube/reports/transcript-goal-state.json`

Stores:

- last run time
- consecutive blocks
- cooldown until timestamp
- last counts
- last transcript attempt statuses

## Cron Recommendation

Run every 6 hours with one transcript attempt. The runner itself will stay silent during cooldown/no-progress runs and will print only on progress or block when used as a `no_agent` cron script.

Schedule:

```text
every 6h
```

Script command:

```bash
cd $HAPA_WIKI_VIEWER_ROOT && python3 scripts/youtube-transcript-goal.py --max-attempts 1 --metadata-limit 5
```

## Verification

```bash
sqlite3 $HAPA_WIKI_ROOT/Raw/YouTube/youtube-watch-history-v2.sqlite 'PRAGMA integrity_check; select count(*) from transcripts where char_count > 0; select status,count(*) from jobs where kind="transcript" group by status;'
```

Expected:

- `ok`
- transcript count slowly increases over days/weeks
- pending count decreases
- blocked periods are recorded in the state JSON instead of hammering YouTube

## Fallback Lanes To Add If Progress Stalls

1. Browser cookies lane:
   - add optional `HAPA_YOUTUBE_COOKIES_FROM_BROWSER=safari` or Chrome/Firefox support to yt-dlp args.
   - Useful if authenticated captions become available.
2. PO-token lane:
   - add yt-dlp `--extractor-args` once a stable YouTube PO-token workflow is chosen.
3. Proxy/VPN lane:
   - add per-run `--proxy` support to yt-dlp and `youtube-transcript-api` only if Calder explicitly wants to use a proxy.
4. Prioritization lane:
   - add `transcript_priority` from title/channel/wiki keyword scoring, so the pipeline finishes the most Hapa-relevant materials first.
5. Archive lane:
   - for videos with disabled transcripts, mark them as permanently unavailable and do metadata/enrichment only.
