# Black Horizon Phase 5 Ship Card Deck Builder Alpha

A generated Operator Alpha deck-builder contract for selecting Hapa Ship Cards, previewing ship/station variants, and routing promotion requests through authority and rollback gates.

## Summary

- `deckCardCount`: `10`
- `featuredCardCount`: `3`
- `previewVariantCount`: `3`
- `validPreviewVariantCount`: `3`
- `formationCount`: `3`
- `interactionCount`: `4`
- `rarityCounts`: `{'Epic': 4, 'Legendary': 2, 'Rare': 4}`
- `wrapperPrefabReferenceCount`: `17`
- `promotedPrefabVariantCount`: `1`
- `promotionRequestWritesEnabled`: `False`
- `blockingFailureCount`: `0`

## Featured Preview Variants

### hapa-telemetry-node

- Card: `hapa-ship-card-hapa-telemetry-node`
- Recipe: `recipe_hapa_telemetry_picket_awacs_v001`
- Rarity/case: `Rare` / `cyan-signal-case`
- Ship class: `AWACS Telemetry Picket`
- Status: `valid`
- Promotion state: `generated_prefab_promoted`
- Source prefab refs: `5`

### Hapa Worldbuilding Wiki

- Card: `hapa-ship-card-hapa-worldbuilding-wiki`
- Recipe: `recipe_horizon_archive_station_keystone_v001`
- Rarity/case: `Legendary` / `auric-command-case`
- Ship class: `Canon Archive Ark`
- Status: `valid`
- Promotion state: `ghost_preview_only`
- Source prefab refs: `5`

### hapa-anvil-node

- Card: `hapa-ship-card-hapa-anvil-node`
- Recipe: `recipe_hapa_anvil_utility_forge_runner_v001`
- Rarity/case: `Epic` / `ember-forge-case`
- Ship class: `Card Forge Shipyard`
- Status: `valid`
- Promotion state: `ghost_preview_only`
- Source prefab refs: `7`

## Interactions

- `select-card`: Card detail focuses with stats, repo signals, source prefab references, and promotion state. Mutation: `False`
- `preview-build`: Non-persistent ghost preview assembles from approved wrapper prefabs. Mutation: `False`
- `compare-triad`: Three variants show side-by-side mass/energy/armor/sensors/crew tradeoffs. Mutation: `False`
- `request-promotion`: Creates/links an authority ledger request with rollback expectations; deck builder itself writes nothing. Mutation: `False`

## Acceptance

- `atLeastThreeShipCardsSelectable`: `True`
- `allPreviewVariantsDistinct`: `True`
- `allPreviewVariantsValid`: `True`
- `cardStatsVisible`: `True`
- `repoSignalsVisible`: `True`
- `prefabReferencesVisible`: `True`
- `promotionStateVisible`: `True`
- `authorityLedgerRollbackAndBoundariesVisible`: `True`
- `blockingFailures`: `[]`

## Safety

- `performedByThisSlice.credentialFilesRead`: `0`
- `performedByThisSlice.authorizationHeadersSent`: `0`
- `performedByThisSlice.liveServiceCallsMade`: `0`
- `performedByThisSlice.datasetWritesMade`: `0`
- `performedByThisSlice.prefabWritesMade`: `0`
- `performedByThisSlice.persistentSceneWritesMade`: `0`
- `performedByThisSlice.canonPromotionsMade`: `0`
- `performedByThisSlice.generatedAssetPromotionsMade`: `0`
- `performedByThisSlice.destructiveCleanup`: `False`
- `performedByThisSlice.paidExternalActions`: `False`
- `performedByThisSlice.rawCredentialValuesEmitted`: `0`
