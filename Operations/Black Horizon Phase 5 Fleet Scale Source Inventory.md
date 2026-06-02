# Black Horizon Phase 5 Fleet Scale Source Inventory

Generated: `2026-05-31T21:33:02Z`
Owner: Blue / Overwatch
Task: `phase5-fleet-scale-source-inventory`

## Summary

- Inventoried nodes: `52`.
- Quest Keeper boards: `52` existing, `52` up to protocol.
- Local paths: `52` existing, `0` missing.
- Source files: `43` READMEs, `1` Hapa manifests, `20` package manifests.
- Roadmap hints: `190`.
- Candidate pool: `42`, next ranked candidates: `12`.
- Blocking failures: `0`.

## Linked Backlog Cards

- `hapa-black-horizon-mvp-source-roadmap-extract` is `backlog` / `Human`: linked_not_resolved. This inventory folds source-roadmap extraction into fleet-scale candidate ranking, but leaves the human-owned backlog card intact.
- `hapa-black-horizon-mvp-stack-parity-check` is `backlog` / `Overwatch`: context_for_next_parity_pass. Stack parity remains a separate product audit card; this inventory supplies its node/source substrate.

## Ranked Next Candidates

| Rank | Node | Ship Class | Score | Truth Labels | Roadmap Hints |
| ---: | --- | --- | ---: | --- | ---: |
| 1 | `hapa-space` | Scene Carrier | 100 | verified_quest_keeper_board, verified_local_files, inferred_roadmap_hints, generated_ship_mapping | 8 |
| 2 | `hapa` | Quest Relay Carrier | 99 | verified_node_map, verified_quest_keeper_board, verified_local_files, inferred_roadmap_hints, generated_ship_mapping | 8 |
| 3 | `qwen-creative-writer-agent` | Quest Relay Carrier | 96 | verified_quest_keeper_board, verified_local_files, inferred_roadmap_hints, generated_ship_mapping | 3 |
| 4 | `hapa-wiki-growth-agent` | Quest Relay Carrier | 95 | verified_node_map, verified_quest_keeper_board, verified_local_files, inferred_roadmap_hints, generated_ship_mapping | 8 |
| 5 | `hapa-wiki-viewer` | Quest Relay Carrier | 92 | verified_node_map, verified_quest_keeper_board, verified_local_files, inferred_roadmap_hints, generated_ship_mapping | 3 |
| 6 | `overwatch` | Quest Relay Carrier | 91 | verified_node_map, verified_quest_keeper_board, verified_local_files, inferred_roadmap_hints, generated_ship_mapping | 6 |
| 7 | `hapa-overwatch-kanban` | Quest Relay Carrier | 90 | verified_quest_keeper_board, verified_local_files, inferred_roadmap_hints, generated_ship_mapping | 8 |
| 8 | `hapa-agent-registry-node` | Agent Registry Tender | 89 | verified_node_map, verified_quest_keeper_board, verified_local_files, inferred_roadmap_hints, generated_ship_mapping | 2 |
| 9 | `hapa-quest-keeper` | Quest Relay Carrier | 89 | verified_quest_keeper_board, verified_local_files, inferred_roadmap_hints, generated_ship_mapping | 1 |
| 10 | `hapa-cultivation-suite` | Card Foundry Cruiser | 87 | verified_node_map, verified_quest_keeper_board, verified_local_files, inferred_roadmap_hints, generated_ship_mapping | 8 |
| 11 | `hapa-living-comic` | Command App Cruiser | 87 | verified_node_map, verified_quest_keeper_board, verified_local_files, inferred_roadmap_hints, generated_ship_mapping | 8 |
| 12 | `hapa-spec-scaffold` | Card Foundry Cruiser | 87 | verified_node_map, verified_quest_keeper_board, verified_local_files, inferred_roadmap_hints, generated_ship_mapping | 7 |

## Top Candidate Duties

- `hapa-space` -> Draft a Hapa ship card for hapa-space as a Scene Carrier with cyan-violet Hapa/Astros accents. First hint: # Hapa Black Horizon Fleet MVP
- `hapa` -> Draft a Hapa ship card for hapa as a Quest Relay Carrier with amber-cyan Hapa/Astros accents. First hint: 3. `docs/FEATURE_PARITY.md`: truthful API/CLI/UI parity status for this repo.
- `qwen-creative-writer-agent` -> Draft a Hapa ship card for QwenCreativeWriterAgent as a Quest Relay Carrier with amber-cyan Hapa/Astros accents. First hint: - `character_card`: optional roleplay card JSON.
- `hapa-wiki-growth-agent` -> Draft a Hapa ship card for hapa-wiki-growth-agent as a Quest Relay Carrier with amber-cyan Hapa/Astros accents. First hint: Each pass can also generate card media through the local Hapa LTX Node:
- `hapa-wiki-viewer` -> Draft a Hapa ship card for hapa-wiki-viewer as a Quest Relay Carrier with amber-cyan Hapa/Astros accents. First hint: - Obsidian-style `[[wikilinks]]`, card frontmatter (`card_id`, `retrieval_id`, topics/tags/status), Markdown image references, and local video references.
- `overwatch` -> Draft a Hapa ship card for .Overwatch as a Quest Relay Carrier with amber-cyan Hapa/Astros accents. First hint: It is designed so a future agent can rehydrate context quickly and operate safely even after total context loss.

## Activation Plan

- `review_inventory` is `ready`: Human or Overwatch reviews ranked candidates and linked backlog cards.
- `generate_next_ship_cards` is `future_safe_work`: Generate draft Hapa Ship cards for selected candidates with truth labels.
- `unity_preview_slice` is `future_safe_work`: Load accepted candidates as ghost/read-only fleet previews, not replacements for core10.
- `roadmap_followup` is `human_context_preserved`: Use the source-roadmap backlog card as a human-owned review surface rather than auto-closing it.

## Safety

```json
{
  "repositoryMutationEnabled": false,
  "serviceExecutionEnabled": false,
  "credentialAccessEnabled": false,
  "credentialFilesRead": 0,
  "authorizationHeadersSent": 0,
  "datasetWritesEnabled": false,
  "prefabWritesEnabled": false,
  "persistentSceneWritesEnabled": false,
  "canonPromotionEnabled": false,
  "generatedAssetPromotionEnabled": false,
  "activeFleetManifestReplaced": false,
  "unityGeneratedDataCopyOnly": true
}
```
