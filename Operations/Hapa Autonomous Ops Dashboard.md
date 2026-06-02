---
title: Hapa Autonomous Ops Dashboard
type: operations-dashboard
tags: [hapa, operations, youtube, transcripts, qwen, cards, dashboard]
last_updated: 2026-05-26T05:55:09.297087+00:00
---

# Hapa Autonomous Ops Dashboard

Last updated: `2026-05-26T05:55:09.297087+00:00`

This dashboard tracks two long-running autonomous tasks:

1. YouTube watch-history transcript harvesting toward a complete local transcript/source library.
2. Local MTPLX/Qwen Hapa Wiki Growth passes that draft wiki pages, lore dispatches, Hapa Cards, and card media/registrations.

## Executive Status

| Track | Status | Current read | Next human check |
|---|---|---|---|
| YouTube transcripts | Cooling down after YouTube block | 7,744/19,505 eligible transcripts (39.70%) | Check whether cooldown cleared and whether success count moved |
| Local Qwen wiki/cards | Local Qwen endpoint reachable; LTX media node healthy | 3 non-dry ledger entries; 1 media runs; 1 registered cards | Check whether the stale cron has resumed or should be replaced |

## YouTube Transcript Goal

Definition of done for the current “get them all safely” pass: every non-ad unique YouTube video from the v2 watch-history DB has either a fetched transcript or a durable terminal reason why no transcript can be fetched.

- DB: `$HAPA_WIKI_ROOT/Raw/YouTube/youtube-watch-history-v2.sqlite`
- Goal runner state: `$HAPA_WIKI_ROOT/Raw/YouTube/reports/transcript-goal-state.json`
- Cron: d418f9d589a7 / Hapa YouTube transcript goal slow harvester / every 6h / local silent
- Watch events: 26,442
- Unique videos: 19,970
- Google Ads rows skipped for transcript goal: 465
- Transcript-eligible videos: 19,505
- Successful transcripts: 7,744 [##########--------------] 39.70%
- Metadata fetched: 11 [------------------------] 0.06%
- Enriched videos: 75 [------------------------] 0.38%
- Wiki video pages exported: 19,970 [########################] 100.00%
- Transcript jobs: 7,744 succeeded / 1,371 failed / 10,390 pending
- Blocked until: `2026-05-26T23:41:12.921006+00:00`
- Consecutive blocks: 2
- Total goal-runner ticks recorded: 1

### Latest transcript rows

| video_id | chars | source | fetched_at |
|---|---:|---|---|
| `3z2j6F8fZII` | 106 | transcriptapi | 2026-05-26T05:48:51Z |
| `Y2McQIFfrGI` | 59 | transcriptapi | 2026-05-26T05:48:49Z |
| `8p9K-pXXh_0` | 158,192 | transcriptapi | 2026-05-26T05:48:46Z |
| `t5AnDdW-Wn8` | 122,387 | transcriptapi | 2026-05-26T05:48:42Z |
| `oJ8BiQDoFsM` | 7,634 | transcriptapi | 2026-05-26T05:48:35Z |

### YouTube content bucket targets

- Channel-first bucket report: `$HAPA_WIKI_ROOT/Raw/YouTube/reports/YouTube Channel Content Buckets.md`
- Priority-bucket transcript target: 7,076 unique videos / 7,843 watch events
- Other/unclassified: 12,429 unique videos / 18,057 watch events

| Priority | Bucket | Target unique videos | Target watch events | Channels |
|---:|---|---:|---:|---:|
| 1 | AI | 1,621 | 1,893 | 118 |
| 2 | Geopolitics | 3,510 | 3,800 | 209 |
| 3 | History | 346 | 373 | 103 |
| 4 | Technology | 1,227 | 1,358 | 176 |
| 5 | Science & Math | 166 | 179 | 67 |
| 6 | Religion & Philosophy | 206 | 240 | 77 |
| - | Other / Unclassified | 12,429 | 18,057 | 5,866 |

### YouTube next actions

- [ ] Let the 6-hour slow harvester run without manual hammering.
- [ ] If successful transcript count stays flat after cooldown, test cookies/PO-token/proxy fallback lanes.
- [ ] Add a Hapa-priority queue before bulk wiki export, so canon-relevant videos are processed before low-signal history rows.

## Local Qwen Wiki Growth / Card Generation

Definition of done: this is an ongoing growth lane, not a finite import. Healthy means local Qwen can generate a bounded pass, outputs land in controlled wiki folders, card media/registration either succeeds or is explicitly disabled, and the ledger records provenance.

- Growth agent repo: `$HAPA_FRONT_DOOR_ROOT-wiki-growth-agent`
- Ledger: `$HAPA_FRONT_DOOR_ROOT-wiki-growth-agent/state/ledger.jsonl`
- Existing local Qwen cron: f587bb4713d1 / hapa-wiki-growth-local-qwen / every 60m / enabled but appears stale in last cron listing
- Qwen endpoint: `http://127.0.0.1:8000/v1` -> OK
- Qwen model: `mtplx-qwen36-27b-optimized-speed`
- LTX health endpoint: `http://127.0.0.1:8753/health` -> OK
- LTX job count: 1149
- Ledger entries: 3
- Non-dry entries: 3
- Entries with generated media enabled: 1
- Entries registered into hapa-dev-proto: 1
- Growth card manifests in hapa-dev-proto: 1
- Growth card rows in hapa-dev-proto SQLite: 1
- Processed source count: 5
- Latest ledger pass: `20260523T083019Z` at `2026-05-23T08:36:28.984317+00:00`
- Latest non-dry pass: `20260523T083019Z` at `2026-05-23T08:36:28.984317+00:00`

### Current Qwen assessment

- Local Qwen is reachable now.
- Hapa LTX Node is reachable now for media/card loops.
- The old Qwen cron should be treated as suspect until a cron listing shows fresh `last_run_at` or a new non-dry ledger entry appears after this dashboard timestamp.
- A manual dry-run smoke on 2026-05-25 succeeded with local Qwen and planned a wiki article, lore dispatch, and Hapa Card without writing files/media/registration.

### Qwen next actions

- [ ] Decide whether to resume/replace the stale hourly Qwen cron with a safer lower-frequency job.
- [ ] Run one non-dry bounded pass when you want fresh wiki/card output.
- [ ] If using media, verify generated image/video files exist and card manifests/SQLite rows register.
- [ ] Patch any no-media card pages that imply nonexistent media exists.

## Dashboard Automation

- Dashboard updater: 8b571a16c579 / Hapa autonomous ops dashboard updater / every 6h / local silent
- Check-in reminder: d1100b7a439d / Hapa autonomous ops dashboard check-in reminder / every 72h / origin reminder
- Machine snapshot: `$HAPA_WIKI_ROOT/Operations/hapa-autonomous-ops-dashboard.snapshot.json`

## Check-in Questions

Use these whenever the reminder fires:

1. Did YouTube transcript success count increase since last check?
2. Is the runner blocked/cooling down, or ready to try again?
3. Are Qwen and LTX both reachable?
4. Did a fresh Qwen non-dry pass write wiki/card outputs recently?
5. Are generated cards registered in hapa-dev-proto and visible where expected?
6. Should we tune frequency up/down, or switch to cookies/PO-token/proxy for YouTube?
