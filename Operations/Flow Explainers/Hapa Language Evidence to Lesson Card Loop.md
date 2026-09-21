---
title: Hapa Language Evidence to Lesson Card Loop
type: hapa-flow-explainer
status: verified-contract-implementation-incomplete
created: 2026-09-20
flow_id: hapa-language-evidence-to-lesson-card-loop
related:
  - "[[Nodes/Existing/hapa-language-node]]"
  - "[[Operations/Hapa Language Documentation and Integration Contract]]"
  - "[[Operations/Flow Explainers/Hapa Language Meaning Card Learning Loop]]"
  - "[[Operations/Universal Hapa Card Plane]]"
---

# Hapa Language Evidence to Lesson Card Loop

## Objective

Turn a bounded slice of real language evidence into either a reviewed,
source-traceable Lesson Card or an explicit no-Card decision, then feed what was
learned back into the corpus, board, documentation and retrieval surfaces.

## Flow

`bounded question → immutable sources → forms/senses/contexts → opportunity or no-Card → bilingual review → lesson design → product/pedagogy evaluation → Card custody → documentation and scale decision`

### 1. Bound the question `[DECISION]`

Choose one directed pair, meaning distinction, variety/domain, learner need,
evidence minimum and stop condition. Do not silently pivot through English.

### 2. Lock evidence custody `[DATA]`

Acquire only the necessary lexical, usage, context and media evidence with
immutable source identity, rights, checksums and lineage. Missing or unsafe
inputs fail closed.

### 3. Normalize and relate `[DATA]`

Preserve original bytes and forms while deriving language-aware search,
segmentation and variants. Relate senses, constructions, contexts and
counterevidence; do not infer equivalence from titles or absence.

### 4. Classify the opportunity `[DECISION]`

Return one of: data/resource repair, mapping artifact, candidate expression
opportunity, or no Card. “No Card” is a successful scientific result.

### 5. Review and calibrate `[EVENT]`

Scoped bilingual/community reviewers assess the evidence and counterevidence.
Adjudication records variety, domain, date, uncertainty and dissent. This does
not yet mean accepted teaching content.

### 6. Forge the Lesson Card `[DATA]`

Produce a deterministic candidate manifest and lesson sequence: scene,
contrast, noticing, forms/constructions, residual ambiguity, practice,
assessment, teach-back, accessibility and known limitations. The Card receives
stable origin identity and version custody at birth.

### 7. Evaluate in the app `[EVENT]`

Exercise identical behavior through UI, API and CLI. Keep attempts, mastery,
voice and recommendations private. Report usability, accessibility, transfer
and delayed recall separately from claims of effectiveness.

### 8. Validate and acknowledge `[EVENT]`

Anvil may validate without taking custody. After explicit teaching/review
authority, Hapa Language may stage the Card event. Only an exact Overwind
receipt establishes acknowledged subscriber history; validation, delivery,
acknowledgement, canon and teaching acceptance remain separate.

### 9. Write back and decide scale `[DATA|EVENT]`

Append the board result, update app and Wiki documentation, refresh Second
Brain, and record whether to expand the pair/domain, repair the method, retain
the no-Card outcome, or stop. Never publish private attempts or raw corpora as
documentation evidence.

## Integration checkpoints

- Overwatch: task/evidence/decision truth at every gate.
- Wiki: node, flow, status and integration explanation.
- Second Brain: sanitized retrieval of source links and next actions.
- Anvil: reversible candidate validation.
- Overwind: acknowledged reviewed Card history only.
- Lore/Consul: cultural context, reviewer scope and dissent.
- Media/OmniVoice: rights-cleared pronunciation, prosody and gesture assets.
- Lance: bounded benchmark/evaluation projections after calibration.
- Catalog: optional distribution only after review and licensing.

## Non-goals

- automatically declaring a lexical gap or untranslatable concept;
- turning corpus scale into cultural or teaching authority;
- making English the hidden pivot;
- sending learner evidence to the Wiki, board or Second Brain;
- treating a generated lesson, Anvil pass, or delivery attempt as acceptance;
- requiring full six-language production ingestion before testing one honest
  end-to-end slice.

## Current status

The 2026-09-20 breadth-first branch now mines a broad source-linked lexical/IPA
lead pool before lesson design. See [[Operations/Hapa Language Broad Target Discovery]].
Discovery rows stay outside Card custody; only selected reviewed
leads enter the flow above. A large candidate count is not an acceptance count.

The app-side prototype loop is implemented with ten candidate Cards. The
current six-language topic graph is staged and queryable in an audited builder.
The real-evidence lexical/usage, calibrated bilingual review, first authentic
Lesson Card, pedagogical evaluation and Overwind acknowledgement gates remain
incomplete. The Overwatch vertical-slice tasks own that incremental path.
