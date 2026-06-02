# Black Horizon Phase 5 Agent Crew Ops Console Alpha

A generated Operator Alpha console contract that connects ships, Hapa Ship Cards, crew slots, duty cards, recent replay, live telemetry, and authority boundaries.

## Summary

- `consoleCardCount`: `10`
- `linkedShipCardCount`: `10`
- `crewSlotCount`: `40`
- `agentSeatCount`: `10`
- `avatarSeatCount`: `10`
- `humanSeatCount`: `10`
- `serviceDutySeatCount`: `10`
- `dutyQueueCardCount`: `65`
- `visibleReplayItemCount`: `26`
- `commandPaletteCount`: `6`
- `nodeTelemetryLinkedCount`: `10`
- `phase5BoardBacklogCount`: `4`
- `phase5BoardInProgressCount`: `0`
- `blockingFailureCount`: `0`

## Console Cards

### hapa-dev-proto

- Ship class: `Command Carrier`
- Ship card: `hapa-ship-card-hapa-dev-proto` / `Legendary`
- Crew slots: `4`
- Duty cards surfaced: `6`
- Replay items surfaced: `3`
- Telemetry state: `unknown` / `unknown_no_candidate`

### hapa-telemetry-node

- Ship class: `AWACS Telemetry Picket`
- Ship card: `hapa-ship-card-hapa-telemetry-node` / `Rare`
- Crew slots: `4`
- Duty cards surfaced: `6`
- Replay items surfaced: `3`
- Telemetry state: `attention` / `offline_or_unreachable`

### hapa-anvil-node

- Ship class: `Card Forge Shipyard`
- Ship card: `hapa-ship-card-hapa-anvil-node` / `Epic`
- Crew slots: `4`
- Duty cards surfaced: `6`
- Replay items surfaced: `3`
- Telemetry state: `unknown` / `unknown_no_candidate`

### hapa-mlx-station

- Ship class: `Media Foundry Carrier`
- Ship card: `hapa-ship-card-hapa-mlx-station` / `Epic`
- Crew slots: `4`
- Duty cards surfaced: `6`
- Replay items surfaced: `2`
- Telemetry state: `observing` / `healthy`

### hapa-keys-node

- Ship class: `Key Vault Shield Ship`
- Ship card: `hapa-ship-card-hapa-keys-node` / `Rare`
- Crew slots: `4`
- Duty cards surfaced: `6`
- Replay items surfaced: `2`
- Telemetry state: `unknown` / `unknown_no_candidate`

### Hapa Worldbuilding Wiki

- Ship class: `Canon Archive Ark`
- Ship card: `hapa-ship-card-hapa-worldbuilding-wiki` / `Legendary`
- Crew slots: `4`
- Duty cards surfaced: `6`
- Replay items surfaced: `3`
- Telemetry state: `unknown` / `unknown_no_candidate`

### hapa-open-tasks-node

- Ship class: `Logistics Dispatch Tender`
- Ship card: `hapa-ship-card-hapa-open-tasks-node` / `Rare`
- Crew slots: `4`
- Duty cards surfaced: `6`
- Replay items surfaced: `3`
- Telemetry state: `attention` / `offline_or_unreachable`

### hapa-chat-app

- Ship class: `Comms Cruiser`
- Ship card: `hapa-ship-card-hapa-chat-app` / `Rare`
- Crew slots: `4`
- Duty cards surfaced: `6`
- Replay items surfaced: `2`
- Telemetry state: `unknown` / `unknown_no_candidate`

### hapa-janus-world-node

- Ship class: `World Truth Kernel`
- Ship card: `hapa-ship-card-hapa-janus-world-node` / `Epic`
- Crew slots: `4`
- Duty cards surfaced: `6`
- Replay items surfaced: `3`
- Telemetry state: `attention` / `offline_or_unreachable`

### hapa-lance-node

- Ship class: `Sensor Archive Lance`
- Ship card: `hapa-ship-card-hapa-lance-node` / `Epic`
- Crew slots: `4`
- Duty cards surfaced: `6`
- Replay items surfaced: `2`
- Telemetry state: `unknown` / `unknown_no_candidate`

## Command Palette

- `filter_by_actor`: Filter visible duties/replay by Blue, Red, Green, Overwatch, Human, avatar, or service duty. Mutation: `False`
- `bring_ship_card_forward`: Use the ship-card deck artifact to center a node card and show crew/duty context. Mutation: `False`
- `open_duty_queue`: Show visible duties, cadence text, crew assignment, and target sockets for the selected ship. Mutation: `False`
- `play_replay`: Play a visual-only replay item with evidence handles. Mutation: `False`
- `draft_authority_request`: Prepare an exact-review gated request. The console does not perform the requested write. Mutation: `False`
- `handoff_to_phone`: Expose the selected ship/card/duty context to the phone deck bridge as future controller work. Mutation: `False`

## Acceptance

- `allCoreNodesRepresented`: `True`
- `allConsoleCardsLinkShipCards`: `True`
- `allConsoleCardsHaveCrew`: `True`
- `allConsoleCardsHaveDuties`: `True`
- `allConsoleCardsHaveTelemetry`: `True`
- `commandPaletteVisible`: `True`
- `commandsDoNotMutatePersistentState`: `True`
- `consoleDoesNotExecuteJobsServicesOrWrites`: `True`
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
