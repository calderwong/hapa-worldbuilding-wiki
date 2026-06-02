# Black Horizon Phase 5 Canon Game Loop Playtest Rules

Generated: `2026-06-01T06:43:35Z`
Owner: Overwatch
Task: `phase5-canon-game-loop-playtest-rules`

## Summary

- `ruleCount`: `6`
- `resourceCount`: `6`
- `playtestChoiceCount`: `3`
- `playtestRoundCount`: `3`
- `shipCardCount`: `10`
- `rarityCounts`: `{'Epic': 4, 'Legendary': 2, 'Rare': 4}`
- `crewDutyCardCount`: `65`
- `recurringVisibleDutyCards`: `35`
- `artifactPressureChoiceCount`: `3`
- `artifactCanonOwnerAssigned`: `False`
- `repeatableSession`: `True`
- `feedbackHookCount`: `4`
- `boardEventCount`: `1056`
- `boardTaskColumn`: `review`
- `blockingFailureCount`: `0`

## Playtest Rules

### Turn And Orbit Progression

- Start each playtest session at the current generated orbit phase.
- Each round allows one proposal card or one crew duty card commitment.
- After feedback resolves, advance orbit by the committed card's orbit phase delta.
- Pause for review after the orbit advance, then either reset or start the next proposal round.
- Acceptance: `Each sample round has a positive orbit delta and a review pause.`

### Resource Pressure

- Every proposal card exposes compute, storage, time, love, truth, and conviction deltas.
- Negative deltas are costs; positive deltas are recovery or gained pressure.
- Resources are playtest pressure only and do not mutate node repos, datasets, or services.
- Acceptance: `Every sample playtest choice exposes all six resource deltas.`

### Card Play

- A player selects a generated Hapa Ship Card, proposal card, or crew duty card.
- The card must link to source cards, node ids, or duty ids.
- A card can preview a match outcome, build proposal, or crew duty effect.
- Promotion or persistent mutation remains outside card play unless a separate authority operation runs.
- Acceptance: `The sample loop uses current generated ship/proposal cards without inventing missing deck data.`

### Ship Duty Effects

- Crew duty cards can add visual telemetry, repair, scan, archive, forge, or review effects.
- Visual duty cards may affect match pressure and replay logs.
- They do not execute cron jobs, automations, services, or repository mutations.
- Acceptance: `Crew duty effects point at generated scheduler/replay data and keep execution authority disabled.`

### Artifact Pressure

- Artifact pressure accumulates from proposal cards and duty outcomes.
- Pressure can open claim windows or interpretation prompts.
- Artifact ownership remains unresolved until explicit canon review/promotion.
- Acceptance: `The sample loop changes artifact pressure but keeps artifact owner null.`

### Pause, Review, And Feedback

- Every committed playtest action ends in a review-paused state.
- Feedback can become Overwatch tasks, ship/card generation hints, or rule-tuning notes.
- Review Gate or authority operation evidence is required before any canon, dataset, prefab, scene, or generated-asset promotion.
- Acceptance: `The generated feedback hooks include board-task and ship/card rule outputs.`

## Sample Session

- Round `1` plays `proposal_artifact_truth_scan_001`: orbit `+14`, artifact pressure `+4`, then `review_required_before_canon_or_persistent_mutation`.
- Round `2` plays `proposal_card_merge_recipe_review_001`: orbit `+20`, artifact pressure `+6`, then `review_required_before_canon_or_persistent_mutation`.
- Round `3` plays `proposal_orbit_resource_dashboard_001`: orbit `+22`, artifact pressure `+4`, then `review_required_before_canon_or_persistent_mutation`.

## Feedback Hooks

- `board_task_feedback` -> Overwatch board: proposal task, follow-up card, or rule-tuning card (append-only board event when explicitly submitted)
- `ship_card_generation_feedback` -> Hapa Ship Cards: stat/rule/card balance notes for future generator pass (generated proposal artifact only)
- `orbit_clock_feedback` -> Orbit/Epic clock: phase delta, review drag, pressure arc (runtime/generated projection only)
- `crew_duty_feedback` -> Crew duty scheduler: visual replay intent and future duty-card tuning note (no job, automation, or service execution)

## Acceptance

- `definesTurnOrbitProgression`: `True`
- `definesResourcePressure`: `True`
- `definesCardPlay`: `True`
- `definesShipDutyEffects`: `True`
- `definesArtifactPressure`: `True`
- `definesPauseReviewConditions`: `True`
- `playableWithCurrentGeneratedCards`: `True`
- `playtestFeedsBackToBoardAndShipRules`: `True`
- `finalCanonOwnershipNotClaimed`: `True`
- `blockingFailures`: `[]`

## Safety

- `proposalOnly`: `True`
- `canonArtifactOwnershipMutation`: `False`
- `canonFleetMutation`: `False`
- `winLossAuthority`: `False`
- `reviewAutoAcceptance`: `False`
- `credentialFilesRead`: `0`
- `authorizationHeadersSent`: `0`
- `liveServiceCallsMade`: `0`
- `datasetWritesMade`: `0`
- `prefabWritesMade`: `0`
- `persistentSceneWritesMade`: `0`
- `canonPromotionsMade`: `0`
- `generatedAssetPromotionsMade`: `0`
- `destructiveCleanup`: `False`
- `paidExternalActions`: `False`
- `rawCredentialValuesEmitted`: `0`
