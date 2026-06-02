---
title: Black Horizon Architecture Decision Record Pack
type: architecture-decision-record-pack
status: proposal / review-ready
truth_status: future_authority_architecture
tags: [black-horizon, adr, architecture, authority, unity, phone]
---

# Black Horizon Architecture Decision Record Pack

This pack records the high-friction architecture boundaries that should not be rediscovered by future agents.

## Records

- [ADR-001: Generated Data Is Evidence, Not Authority](architecture-decision-records/ADR-001-generated-data-authority.md)
- [ADR-002: Review Gate Is The Promotion Boundary](architecture-decision-records/ADR-002-review-gate-promotion-ladder.md)
- [ADR-003: Janus, Anvil, And Lance Stay Draft/Read-Only Until Promoted](architecture-decision-records/ADR-003-janus-anvil-lance-ownership.md)
- [ADR-004: Unity Prototype Work Uses Runtime/Generated Copies Before Persistence](architecture-decision-records/ADR-004-unity-persistence-rules.md)
- [ADR-005: Phone Deck Is Local Visual Control, Not Authentication](architecture-decision-records/ADR-005-phone-trust-boundary.md)
- [ADR-006: Purchased Kit Assets Remain Vendor References Until Hapa Promotion](architecture-decision-records/ADR-006-asset-kit-source-protection.md)

## Summary

- `adrCount`: `6`
- `requiredAdrCount`: `5`
- `evidenceLinkedAdrs`: `6`
- `safetyBoundaryCount`: `8`
- `futureAuthorityRecords`: `6`
- `readyForHumanReview`: `True`

## Safety

- `repoMutationEnabled`: `false`
- `serviceExecutionEnabled`: `false`
- `credentialAccessEnabled`: `false`
- `prefabWritesEnabled`: `false`
- `persistentSceneMutationEnabled`: `false`
- `canonPromotionEnabled`: `false`
- `generatedAssetPromotionEnabled`: `false`
- `humanReviewGateRequired`: `true`
