---
title: Hapa Language Meaning Card Learning Loop
type: hapa-flow-explainer
status: verified-local-prototype
created: 2026-07-14
source: Hapa Language Prototype 0.1 release evidence
flow_id: hapa-language-meaning-card-learning-loop
receipt_authenticity: operator_attested_not_cryptographically_verified
related:
  - "[[Nodes/Existing/hapa-language-node]]"
  - "[[Operations/Universal Hapa Card Plane]]"
  - "[[Operations/Hapa Protocol Standards]]"
---

# Hapa Language Meaning Card Learning Loop

## Objective

Turn a source-scoped candidate Meaning Card into a private scene-first learning
experience, accountable evidence, an optional governed contribution, and a
truthful offline Card-plane handoff without surrendering origin custody or
promoting candidate content into canon.

## Teaching goal

The learner sees that language knowledge is plural and situated: practice can
improve personal mastery while sources, dissent, community review, privacy, and
subscriber acknowledgement each retain their own truth boundary.

## Participating nodes

- `hapa-language-node` — native Cards, learner state, learning loop, local
  outbox, and receipt import.
- `hapa-anvil-node` — optional offline validation without custody.
- `hapa-overwind-node` — separately operated acknowledged subscriber truth.
- Hapa front door and Worldbuilding Wiki — discoverability and explanation.
- Hapa Overwatch Kanban — append-only build coordination.
- Hapa Second Brain — sanitized retrieval/lineage memory through its approved
  interface.

## Route script and Blue Architect explainer

### 1. Candidate Card + sources → scene-first lesson `[DATA]`

Hapa Language combines a native Meaning Card, cited source anchors, validation
facets, and available media into a short scene, contrast, noticing prompt, and
practice loop. The ten bundled Cards are candidate/inference fixtures, not
accepted teaching canon; derived scenes inherit that status.

### 2. Learner → private attempt and mastery evidence `[EVENT]`

The learner's cue, response, intervention, evidence, confidence, and outcome
append inside the private learner boundary. XP and mastery are rebuildable,
reversible projections; duplicate or unverified work cannot manufacture
progress. These records never enter the Card-plane package, Wiki, board, or
Second Brain packet.

### 3. Private evidence → recommendation and portfolio `[DATA]`

The app derives a next lesson, multi-dimensional mastery view, trajectory, and
portfolio entry from local events. Recommendations remain explanations, not
linguistic truth, and a reset/rebuild can recover the same projections.

### 4. Explicit contribution → community review `[EVENT]`

With explicit consent, a learner or curator may create a separate proposal with
scoped evidence and provenance. Review can accept, revise, defer, fork, cite,
supersede, or retract it without rewriting origin history. Dissent remains
visible; contribution is not automatic canon promotion.

### 5. Native Card → local Card-plane outbox `[EVENT]`

Hapa Language deterministically derives a universal envelope/event and stages
it in an app-owned immutable SQLite outbox. No network or child process is
called. Fresh stages say `local_unacknowledged`; changed source heads say
`local_stale`. The universal envelope's required inner
`timestamps.acknowledged_at` is normalization metadata only and cannot advance
delivery truth.

### 6. Offline package → Hapa Anvil `[DATA]`

An operator may carry the deterministic export to Anvil for schema validation.
The app's Anvil action is local, reversible, and validation-only: no forge,
apply, canon promotion, or custody transfer occurs.

### 7. Hapa Language package → operator-carried Overwind; receipt → Hapa Language `[API|EVENT]`

Live transport is not wired. An operator may separately deliver the package to
Overwind and import the resulting receipt. Only a matching accepted or
idempotent-duplicate receipt with literal durable truth, Postgres authority,
exact event, Card, revision, receipt, and ledger bindings can make the local
outer state `acknowledged`; malformed or conflicting receipts are quarantined.

That import is an operator attestation, not remote cryptographic verification.
The explicit authenticity state is
`operator_attested_not_cryptographically_verified`: the importer validates the
receipt's declared bindings, but it does not cryptographically authenticate the
producer or independently prove live Postgres durability.

### 8. Release evidence → front door, Wiki, board, and Second Brain `[DATA]`

The front door records root, port, auth, launch, board, and honest offline
boundaries. The Wiki owns this explanation. Overwatch owns build coordination.
Second Brain receives a sanitized review, knowledge gain, next actions, and
paths through its approved interface, never private learner history. None of
these derived records becomes runtime source truth.

## Flow Card

- Verb: **LEARN**
- Type: Plural Meaning Card Loop
- Rank: Rare
- Grade: A
- Effect: Convert a candidate, source-scoped meaning distinction into private
  practice, inspectable mastery, and an optional governed contribution while
  preserving custody and acknowledgement truth.
- Risk: A fixture, private attempt, local stage, validation result, or generated
  scene is mislabeled as canon, community validation, or subscriber delivery.
- Stats: impact 9 · reliability 9 · complexity 8 · cost 4 · speed 8 · teaching 10 · privacy 10

## Card hooks

- **Custody seal:** origin-owned native Card records cannot be overwritten by a
  validator, subscriber, cache, board, or documentation layer.
- **Truth meter:** `local_unacknowledged`, `local_stale`, and `acknowledged` are
  distinct visible states with no optimistic “synced” shortcut.
- **Dissent fork:** incompatible cultural claims coexist until a scoped human
  decision explicitly relates, supersedes, or retracts them.
- **Private practice veil:** learner answers and mastery can shape local
  recommendations without becoming contribution, telemetry, or memory payloads.

## Production brief

Animate the route as a Meaning Card opening into a small scene, a private
practice chamber, a review table, an origin-sealed outbox, a reversible Anvil
inspection, and finally an Overwind receipt gate. Use hue for identity, motion
for active handoffs, and intensity for priority. The outbox must visibly remain
local until the receipt gate opens; learner evidence should never leave its
private chamber. Narration and captions must say “candidate,” “local,” and
“acknowledged” at the corresponding beats.

## Record rule

Hapa Language owns native Cards, signed origin events, learner state, and the
local Card-plane outbox. Sources own cited evidence. Community reviewers own
their scoped decisions. Overwind Postgres owns actual acknowledged subscriber
records; Hapa Language's local `acknowledged` state records the accepted
operator attestation and does not independently prove that remote fact. Anvil
validates without custody. The Wiki owns this explanation, the front door owns
discoverability, Overwatch owns build coordination, and Second Brain owns
sanitized retrieval memory.

## Evidence and limitations

- App: `$HAPA_DESKTOP_ROOT/hapa-language`
- Board: `hapa-app-hapa-language`
- Front door: `$HAPA_DESKTOP_ROOT/hapa`
- Released subscriber contract:
  `$HAPA_DESKTOP_ROOT/hapa-overwind-node/docs/UNIVERSAL_HAPA_CARD_PLANE_V1_RELEASE.md`
- Receipt authenticity:
  `operator_attested_not_cryptographically_verified`; no cryptographic producer
  authentication or independent proof of live Postgres durability.
- Deferred: thirty production Cards, community/educator validation, live
  transport, and production deployment evidence.
