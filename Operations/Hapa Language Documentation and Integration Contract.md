---
title: Hapa Language Documentation and Integration Contract
type: hapa-operations-contract
status: verified-local-documentation-audit
updated: 2026-09-20
node_id: hapa-language-node
board_id: hapa-app-hapa-language
truth_boundary: application-source-and-board-evidence-own-runtime-state
related:
  - "[[Nodes/Existing/hapa-language-node]]"
  - "[[Operations/Flow Explainers/Hapa Language Meaning Card Learning Loop]]"
  - "[[Operations/Flow Explainers/Hapa Language Evidence to Lesson Card Loop]]"
  - "[[Operations/Universal Hapa Card Plane]]"
  - "[[Skills/Second Brain Operating Stack]]"
---

# Hapa Language Documentation and Integration Contract

## What the app is

Hapa Language, also called **Hapa Language · Meaning Cards**, is the Hapa app
for learning distinctions that languages and communities construe differently:
false friends, lexical and constructional contrasts, deixis, participant
perspective, pragmatics, register, gesture, prosody, script, and regional
variation. It uses source-scoped Cards, short scene-first lessons, private
practice, a meaning atlas, a concept portfolio, contribution and review
workbenches, and append-only provenance.

It is not a conventional translation dictionary and does not require English
as a universal pivot. Its central question is not merely “what word translates
this word?” but “what distinction, construction, context, or embodied pattern
does this community make salient, and how can a learner notice and use it
without erasing ambiguity or disagreement?”

## Source hierarchy

1. `/Users/calderwong/Desktop/hapa-language` owns implementation, native Card,
   source, learner, and local outbox truth.
2. Overwatch board `hapa-app-hapa-language` owns append-only coordination,
   dependency, decision, blocker, and delivery evidence.
3. [[Nodes/Existing/hapa-language-node]] and the flow pages own the durable
   human explanation of those source facts.
4. Hapa Second Brain owns a sanitized retrieval projection. It is not allowed
   to override newer source or board evidence.
5. Overwind Postgres owns acknowledged Universal Card subscriber history after
   exact receipt; Redis and Elasticsearch remain rebuildable projections.

The Wiki contains no private learner state, raw corpus payloads, credentials,
signing material, recordings, private reviewer notes, or secret-bearing local
receipts.

## Capability and status ledger

| Area | Current status | What that means |
| --- | --- | --- |
| Product shell | Verified local prototype 0.1 | Web UI, loopback API, JSON CLI, desktop lifecycle, documentation reader, deterministic storage and tests exist |
| Learning experience | Implemented candidate workflow | Ten bundled candidate Cards can drive scene-first lessons, practice, portfolio and recommendations; this is not proof of learning effectiveness |
| Content truth | Candidate, not accepted for teaching | Sources and validation facets are inspectable; community/educator acceptance remains separate |
| Governance | Verified local workflow | Proposal, review, dissent, fork, citation, supersession and retraction are append-only and scoped |
| Privacy | Verified local boundary | Attempts, mastery, recordings and recommendations stay in private custody unless a separate consented proposal is made |
| Card interoperability | Offline/staged | Deterministic Universal Card packages and strict receipt import exist; live in-app Overwind transport is not a verified capability |
| Data foundation | Large staged graph, not activated lexical truth | A current six-language topic graph is built/queryable in the audited builder, but lexical-sense and pedagogical gates remain open |
| Production lessons from real corpora | Not complete | No full chain yet proves real evidence → calibrated opportunity → reviewed lesson → authentic Overwind acknowledgement |

### Current data evidence

The staged current WikiDict refresh reports:

- 5,787,709,440 bytes in its SQLite graph;
- 14,189,722 canonical pages;
- 16,621,336 redirect aliases;
- 14,742,118 directed topic edges;
- 3,982,599 quarantined rows;
- all 30 directed language pairs among English, Italian, Japanese, Chinese,
  Vietnamese, and Korean;
- 156,846 observations in each Vietnamese/Korean direction.

These are topic/QID observations and redirect records. They are not lexical
equivalences, proof of untranslatability, language-gap claims, accepted lessons,
or evidence of pedagogical effect. The staged graph is not the activated app
corpus. The 2016 WikiDict import remains a lossless historical bootstrap and
regression source, also not teaching truth.

## Evidence-to-Lesson Card lifecycle

[[Operations/Flow Explainers/Hapa Language Evidence to Lesson Card Loop]] is the
operational flow. Its gates are:

1. **Bound the slice.** One directed language pair, concept/contrast,
   domain/variety, evidence requirement, and stop rule.
2. **Lock custody.** Immutable source, rights, checksum, acquisition, and
   retention evidence for lexical, usage, context, and media inputs.
3. **Normalize without flattening.** Preserve exact forms and source lineage;
   derive language-aware search/segmentation separately.
4. **Build the evidence graph.** Relate forms, senses, constructions, contexts,
   counterevidence, scope, and uncertainty without inferring equivalence.
5. **Classify the opportunity.** Resource gap, mapping artifact, expression
   opportunity, or no opportunity are all valid outcomes.
6. **Evaluate scientifically.** Use pair-specific blinded bilingual review,
   adjudication, calibration, and explicit unresolved obligations.
7. **Design the lesson.** Generate a deterministic candidate Card and scenes,
   contrasts, noticing, practice, assessment, accessibility, and variants.
8. **Review pedagogically.** Scoped native/bilingual/community and educator
   review remains attributable; dissent is retained.
9. **Exercise the product spine.** UI, API, CLI and private learning evidence
   must agree. Usability or recall evidence cannot be relabeled efficacy.
10. **Publish by exact boundary.** The origin app creates the Card revision;
    Anvil may validate; only an exact Overwind receipt acknowledges subscriber
    history. Review, validation, acknowledgement, canon, and teaching acceptance
    stay distinct.
11. **Learn from the result.** Record a Card or justified no-Card result,
    postmortem, board evidence, documentation update, and sanitized retrieval
    refresh before scaling the pair or corpus.

## Board optimization

The existing board is comprehensive but strongly serialized behind complete
six-language acquisition, capacity, backup, calibration, and release gates.
That is correct for a production foundation and inefficient for testing whether
the whole method can create one honest lesson. The optimized plan keeps the
full-corpus route and adds an incremental vertical slice that reuses the same
contracts and never bypasses the truth gates.

The vertical slice should be preferred when it can produce bounded evidence
without waiting for all six languages. The full-corpus path remains required
for scale, broad pair coverage, production query surfaces, backups, and release.
No new projection, cache, catalog, or media integration should outrank the
first reviewed real-evidence Lesson Card.

Critical path:

`slice contract → source custody → normalize/evidence graph → opportunity or no-Card decision → bilingual review → Lesson Card → UI/API/CLI + pedagogy evaluation → Card acknowledgement → postmortem/scale decision`

## Stack integration map

| Hapa surface | Integration opportunity | Boundary / priority |
| --- | --- | --- |
| Front door / Node Space | Discover, launch, probe health and show degraded states | High now; projection only, no auto-launch or fake liveness |
| Wiki / Wiki Viewer | Explain node, flows, evidence classes, integrations and current limits | High now; no runtime or private data |
| Second Brain | Retrieve node, real-language flow, board, evidence and next actions | High now; sanitized projection through owned CLI/API |
| Overwatch / Quest Keeper | Coordinate work, blockers, review gates and evidence | High now; not language/pedagogy truth |
| Anvil | Validate Card schemas, provenance, rights and policy | High for first reviewed Card; validation does not confer custody |
| Overwind / Card Plane | Preserve acknowledged Card history, revisions, dissent and lineage | High after authentic review; reviewed Card events only |
| Lore / Consul | Carry cultural framing, dissent, reviewer roles and governance | Medium-high; no whole-community authority inferred |
| Media Hub / OmniVoice | Rights-cleared audio, pronunciation, prosody, gesture and scenes | Medium after evidence slice; generated media stays candidate |
| Lance | Pair-specific benchmark and aggregate evaluation projections | Medium after calibrated evidence; derived analytics only |
| Catalog | Discover/distribute reviewed decks and licenses | Later; never evidence or review authority |
| Avatar / Agent Registry / Skills | Route linguist, curator, educator, red-team and accessibility roles | Medium; capability does not equal authority without a grant |
| Telemetry / Maintenance Console | Job health, freshness, capacity and documentation drift | Medium; operational metadata only, no learner content |
| Janus / game-spatial surfaces | Optional spatial atlas or embodied practice world | Exploratory; do not make it a dependency of the core lesson proof |

## Documentation continuity protocol

The documentation set is a maintained system, not a one-time handoff.

### Change triggers

Run the documentation transaction whenever any of these changes:

- capability, endpoint, command, port, authentication or degraded state;
- Card, corpus, evidence, lesson, review, privacy, rights or custody schema;
- source cohort, dataset version, coverage or activation state;
- truth label, release status, blocker, milestone or integration ownership;
- Wiki/Second Brain retrieval handle or canonical source path.

### Required transaction

1. Update the owning repository documentation and evidence first; regenerate
   its closed documentation manifest when a packaged document changes.
2. Update this contract, the node page, and the affected flow/capability page.
3. Run Wiki link/frontmatter validation.
4. Use Second Brain's owned `sync-ecosystem` and projection refresh commands;
   never edit its SQLite database directly.
5. Verify retrieval for `hapa-language-node`, `hapa-app-hapa-language`,
   `Hapa Language evidence to Lesson Card`, `Hapa Language integration`, and
   `Hapa Language documentation continuity`.
6. Append an Overwatch event with source commit/artifact, digest, truth status,
   limitations, tests, and the next dependency.

If a receiving surface is unavailable, append a typed deferred-writeback event
instead of claiming synchronization. Newer source-owned evidence wins over a
stale derived projection.

## Known open work

The initial content focus and ordered follow-through are specified in
[[Operations/Hapa Language First Cards Discovery and Ranking Plan]]. It extends
the bounded slice with false-friend and translation-residual detection,
transparent ranking, persistent Card dossiers, language-specific assessment,
evidence-based levels, and evaluated translation guidance.

- Close the active Wiktionary/toolchain/capacity repairs and produce sealed,
  restorable lexical and usage cohorts.
- Complete lexical senses, usage contexts, concept alignment, artifact
  filtering and realization classification with real evidence.
- Establish the blinded bilingual benchmark, adjudication and confidence
  calibration for at least one pair.
- Produce and review one real-evidence Lesson Card, including counterevidence
  and a valid no-Card outcome path.
- Evaluate lesson usability, accessibility, transfer and delayed recall without
  overstating effectiveness.
- Complete an authentic reviewed Card → Overwind round trip and preserve exact
  acknowledgement evidence.
- Decide when optional media, analytics, Catalog and spatial integrations earn
  priority after the vertical slice proves useful.

## Retrieval handles

- `hapa-language-node`
- `hapa-app-hapa-language`
- `Hapa Language Meaning Cards`
- `Hapa Language evidence to Lesson Card`
- `Hapa Language real-language vertical slice`
- `Hapa Language integration`
- `Hapa Language documentation continuity`
- `false friends conceptual differences language learning Cards`
