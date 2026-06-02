# Phase 4B Generated Ship Prefab Promotion Pipeline Report

Generated: 2026-05-31T09:42:50Z

## Result

- Status: passed
- Recipe: `recipe_hapa_telemetry_picket_awacs_v001`
- Source card: `hapa-ship-card-hapa-telemetry-node`
- Target node: `hapa-telemetry-node`
- Target prefab: `Assets/HapaBlackHorizon/Prefabs/Generated/BH_GeneratedShip_hapa_telemetry_node_AWACS.prefab`
- Module refs: `5`
- Module source prefabs existing: `5`
- Prefab writes made: `1`
- Generated asset promotions made: `1`
- Persistent scene writes made: `0`
- Vendor asset writes made: `0`
- Canon promotions made: `0`
- Raw credential values emitted: `0`

## Unity Prefab

- Prefab: [BH_GeneratedShip_hapa_telemetry_node_AWACS.prefab]($HAPA_SPACE_ROOT/Assets/HapaBlackHorizon/Prefabs/Generated/BH_GeneratedShip_hapa_telemetry_node_AWACS.prefab)
- Prefab meta: [BH_GeneratedShip_hapa_telemetry_node_AWACS.prefab.meta]($HAPA_SPACE_ROOT/Assets/HapaBlackHorizon/Prefabs/Generated/BH_GeneratedShip_hapa_telemetry_node_AWACS.prefab.meta)
- Promoter script: [GeneratedShipPrefabPromotionPipeline.cs]($HAPA_SPACE_ROOT/Assets/HapaBlackHorizon/Scripts/Editor/GeneratedShipPrefabPromotionPipeline.cs)
- Unity report: [phase4b_generated_ship_prefab_promotion_unity_report.json](/tmp/phase4b_generated_ship_prefab_promotion_unity_report.json)
- Unity log: [phase4b_generated_ship_prefab_promotion_unity.log](/tmp/phase4b_generated_ship_prefab_promotion_unity.log)

## Rollback

- Manifest: [rollback_manifest.json]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-mvp-demo-notes/rollback/phase4b-generated-ship-prefab-promotion-pipeline/rollback_manifest.json)
- Created before prefab write: `True`
- Restore action: restore backed-up prefab/meta if they existed before this operation; otherwise remove the generated ship prefab and meta.

## Evidence

- JSON: [phase4b_generated_ship_prefab_promotion_pipeline.json]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/phase4b_generated_ship_prefab_promotion_pipeline.json)
- Schema: [phase4b_generated_ship_prefab_promotion_pipeline.schema.json]($HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-fleet-compiler/phase4b_generated_ship_prefab_promotion_pipeline.schema.json)
- Unity generated copy: [phase4b_generated_ship_prefab_promotion_pipeline.json]($HAPA_SPACE_ROOT/Assets/HapaBlackHorizon/Data/Generated/phase4b_generated_ship_prefab_promotion_pipeline.json)
- Wiki mirror: [Black Horizon Phase 4B Generated Ship Prefab Promotion Pipeline.md]($HAPA_WIKI_ROOT/Operations/Black Horizon Phase 4B Generated Ship Prefab Promotion Pipeline.md)

## Safety

The source vendor kit prefabs are referenced but not modified. No credentials, authorization headers, datasets, persistent scene files, canon files, paid external calls, or destructive cleanup are used.
