---
title: "Suno Registry Refresh - 2026-05-23"
type: music_registry_refresh
status: draft
generated_by: hermes-agent
created: 2026-05-23T11:20:45Z
source_registry: "$HAPA_FRONT_DOOR_ROOT-song-registry/data/registry.json"
source_library: "$HAPA_DESKTOP_ROOT/suno-library"
tags: [hapa, music, suno, registry, wiki-refresh, mashups, lyric-masters]
---
# Suno Registry Refresh - 2026-05-23

## Summary
The Suno library was refreshed from authenticated Chrome cookies and re-ingested into the Hapa Song Registry. The export now contains 6,147 Suno metadata clips and 6,142 downloadable completed audio assets with zero missing downloads, zero failed downloads, and zero `.part` files left behind. The registry grew from 1,461 songs to 1,666 songs, with lyric masters increasing from 206 to 236 and mashups from 98 to 164.

## Count Delta
| Metric | Before | After | Delta |
| --- | ---: | ---: | ---: |
| songs | 1461 | 1666 | +205 |
| stems | 4476 | 4476 | +0 |
| groups | 638 | 727 | +89 |
| lyricMasters | 206 | 236 | +30 |
| promptGroups | 651 | 714 | +63 |
| mashups | 98 | 164 | +66 |
| lyricTimings | 1192 | 1192 | +0 |


## New 2026-05-23 Song Layer
- Songs created on 2026-05-23 in the refreshed registry: 191.
- New/day mashups: 52.
- Distinct new/day lyric masters with IDs: 34.
- Distinct new/day prompt groups: 59.
- The refresh downloaded 205 previously missing local audio files during this run.

## Dominant New Title Families
- 15 × "You Heard Me Hummin'"
- 10 × Bella’s Mountain Gate x I forgot … x Gangsta Blue Pocket x Senpai Rive… (Mashup)
- 8 × 🎼 Cap’n Thu & the Chicken Casadei
- 8 × Gangsta Blue Pocket x 3:33 Gold Never Quit on the Dawn … (Mashup)
- 7 × Gangsta Blue Pocket x Senpai Rive… x Senpai River Radio (Mashup)
- 6 × Bella’s Mountain Gate x I forgot what the mirror said last time (Mashup)
- 6 × Bella’s Mountain Gate x 🎶 “Active Measures (Defend What Matters (Mashup)
- 6 × Gangsta Blue Pocket x Senpai Rive… x Puget Cascades Frozen (Mashup)
- 6 × Gangsta Blue Pocket
- 4 × namiNamazZz (Cover)
- 4 × “Sunlit Warqueen (Mimi Battle Mode)”
- 4 × Gangsta Blue Pocket x Senpai River Radio x Read Receipts for Elaine (Mashup)
- 4 × Gangsta Blue Pocket x Senpai River Radio (Mashup)
- 4 × Corner Check
- 4 × Yippee Senpai
- 4 × Static Crown
- 4 × Tahap-tahap-bhap-whut-twap
- 2 × Bella’s State Gate
- 2 × Mountain Gate
- 2 × Bella’s Mountain Gate

## Lore Clusters to Curate
### You Heard Me Hummin'
- Registry anchor: `lyr_eae5366e62da0c21`
- Note: Loop/hand-holding/compression lyric family; 15 variations and several prompt branches.

### Bella Mountain Gate / Bella Gate family
- Registry anchor: `lyr_6a702046da72fc14`
- Note: Bella as mountain/gate/protector motif; appears as solo variants and mashup source material.

### Gangsta Blue Pocket / Gangsta Blue Two
- Registry anchor: `lyr_07af120908c9f47e`
- Note: Blue-pocket/gangster motif with Thor, conviction, secret-card-deck imagery.

### Duno / Baby Dino / Beside the Stove
- Registry anchor: `lyr_f8ac157f1db06a6f`
- Note: Duno naming/childlike-future-home motif; strong candidate for Names/Phamiliars curation.

### Sunlit Warqueen
- Registry anchor: `lyr_a2c4a73e444cc0ff`
- Note: Mimi Battle Mode / node activation motif; already surfaces against Love–Truth–Conviction pages.

### Cap’n Thu & the Chicken Casadei
- Registry anchor: `lyr_ad4a9a941ad464d1`
- Note: Comic/ritualized 4:44 recharge failure thread; multiple versions now connected in wiki index.

### Iron Mask Traveler / Iron Mask Glitch
- Registry anchor: `lyr_dc63de170bfb092a`
- Note: Traveler constrained by an Iron Mask; good future canon bridge to Names, masks, and journey motifs.

## Wiki Index Updates
The Hapa Wiki Viewer music index was rebuilt after registry ingestion:
- [[Music/Hapa Music Canon Index.md]]
- [[Music/Song-to-Wiki Connections.md]]
- `Raw/Music/hapa-music-page-index.json`

The derived music index currently surfaces 240 songs into wiki/music-player contexts from the full 1,666-song registry. These are suggestions based on metadata, lyric/title overlap, and Hapa vocabulary; they are not automatically promoted canon.

## Gap Findings
- The registry has a large new mashup wave, but the wiki still needs a curator-facing mashup lineage page that explains source-song ancestry instead of listing only final mashup titles.
- Several new songs have no lyric master ID in the current registry output; those should be inspected for missing lyrics, instrumental clips, or metadata shape changes.
- The Duno/Baby Dino cluster looks like a Names/Phamiliars seed but needs human review before promotion.
- The Bella Gate / Mountain Gate cluster should likely become a motif page or a song-cycle page rather than many isolated song rows.
- The wiki index caps at 240 surfaced songs, so the refreshed registry is much larger than the current lore-player subset.

## Follow-up Tasks
- Create a curated `Music/Bella Gate Song Cycle.md` page if the Bella/Bella Mountain Gate family is intended as canon.
- Create a `Music/Duno Song Cycle.md` or `Names/Duno.md` seed after reviewing the lyrics.
- Add a mashup ancestry digest that groups the 164 registry mashups by source title family.
- Investigate songs with null `lyricMasterId` and classify them as instrumental, metadata-only, or ingestion gaps.
- Consider raising or segmenting the wiki music index cap if more than 240 songs should surface in the viewer.

## Provenance
- `$HAPA_DESKTOP_ROOT/suno-library/suno_library_metadata.json`
- `$HAPA_FRONT_DOOR_ROOT-song-registry/data/registry.json`
- `$HAPA_FRONT_DOOR_ROOT-song-registry/data/hapa_registry.sqlite`
- [[Music/Hapa Music Canon Index.md]]
- [[Music/Song-to-Wiki Connections.md]]
