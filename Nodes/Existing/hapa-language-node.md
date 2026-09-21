---
title: Hapa Language · Meaning Cards
node_id: hapa-language-node
status: verified prototype 0.1; real-language data program staged/incomplete
updated: 2026-09-20
node_type: multilingual meaning-card learning node
local_root: $HAPA_DESKTOP_ROOT/hapa-language
default_port: 8893
auth: automatic bounded literal-loopback browser session; bearer for API/CLI
kanban: hapa-app-hapa-language
receipt_authenticity: operator_attested_not_cryptographically_verified
---

# Hapa Language · Meaning Cards

Hapa Language is a local-first learning world for exploring how meaning moves
across languages without treating one language as the universal pivot. Its
short scene-first lessons, practice loop, meaning atlas, portfolio, review
workbench, and contribution flow all operate on the same source-scoped native
Card records.

## Truth map

### Canon

Hapa's ownership, parity, privacy, and Universal Card Plane rules are canon.
The canonical references are [[Operations/Hapa Protocol Standards]] and
[[Operations/Universal Hapa Card Plane]]. This page explains an implementation;
it does not promote a linguistic claim or lesson into Hapa canon.

### Verified implementation

- The app has a standalone Git repository, shared UI/API/JSON-CLI feature
  spine, authenticated loopback service, deterministic storage and tests,
  desktop lifecycle, in-app documentation, and a Hapa Neoblade interface.
- Its first-party literal-loopback UI automatically establishes or resumes a
  bounded, non-browser-readable `HttpOnly; SameSite=Strict` session without
  code lookup or paste; browser mutations retain CSRF and API/CLI clients
  retain bearer auth.
- Ten bundled source-scoped Cards exercise contrast, construction, gesture,
  pragmatics, sound/script, and regional variation.
- Signed append-only origin events, private learner evidence, contribution
  review, peer bundles, conflict/fork/retraction, and offline reconstruction are
  locally implemented and inspectable.
- The Card-plane adapter creates deterministic universal envelopes/events and
  stages them in a separate immutable local outbox. It performs no live network
  delivery.

### Candidate content

A two-pilot **editorial review edition** is now implemented at
`/review-edition`, authenticated `GET /v1/review-edition`, and the
`review-edition` JSON CLI command. P01 is Italian/English casino context;
P02 is Japanese/English 恋の予感 paraphrase comparison. These source-linked
lesson drafts have stable draft IDs/revision digests, prompts/reveals,
counterevidence and explicit missing review/custody. They are not forged Cards,
do not replace C09, and award no XP. Feedback is page-memory-only with an
explicit private download; no server feedback persistence is claimed.
Source: `hapa-language/docs/FIRST_LANGUAGE_CARDS_REVIEW.md` and
`docs/audits/2026-09-20-first-pilot-review.md`. See
[[Operations/Hapa Language First Cards Discovery and Ranking Plan]].

The ten linguistic Cards are candidate/inference content backed by cited
sources and explicit validation facets. They are useful prototype material,
but are **not accepted for teaching** and are not community validation.
Generated scenes, media, fixtures, and recommendations inherit that boundary.

### Roadmap

Thirty production-quality Cards, community review, educator validation, live
operator-carried delivery into Overwind, and production deployment evidence
remain future work. Anvil use is currently reversible offline validation only;
it does not forge or take custody of a Card.

### Real-language data program

Calder's 2026-09-20 follow-up prioritizes a large target pool over further
lesson engineering. The new broad lexical/IPA miner and `/discovery` browser
are documented in [[Operations/Hapa Language Broad Target Discovery]]. They
compare across source languages and keep spelling, accent-folded spelling,
IPA equality and one-edit IPA leads separate. These source-linked research
rows are not Cards, confirmed false friends, learner records or teaching
approval, and do not complete the older corpus-repair tasks.

The current staged WikiDict refresh is queryable in its audited builder and
records 14,189,722 canonical pages, 16,621,336 redirect aliases, 14,742,118
directed topic edges, 3,982,599 quarantined rows and all 30 directed language
pairs. It is not the activated application corpus, lexical equivalence,
accepted lesson content, or proof of pedagogy. Lexical senses, usage context,
pair-specific calibration, authentic review and the first real-evidence Lesson
Card remain open gates. See
[[Operations/Hapa Language Documentation and Integration Contract]] and
[[Operations/Flow Explainers/Hapa Language Evidence to Lesson Card Loop]].

## Source truth and custody

- App and native Card truth: `$HAPA_DESKTOP_ROOT/hapa-language`.
- Private runtime state: the operator-selected Hapa Language state root; never
  the Wiki, board, or Second Brain.
- Build coordination: `hapa-app-hapa-language` in Hapa Overwatch Kanban.
- Acknowledged subscriber truth: the actual Overwind Postgres record. Hapa
  Language records a local `acknowledged` state only after an exact,
  operator-attested receipt passes the app's strict receipt import checks.
- Explanatory truth: this Wiki page,
  [[Operations/Flow Explainers/Hapa Language Meaning Card Learning Loop]], and
  [[Operations/Hapa Language Documentation and Integration Contract]].

Hapa Language keeps native authoring custody under `hapa.language`. A local
stage reports `local_unacknowledged`; a changed source reports `local_stale`.
Only an exact imported receipt that the operator attests reflects the matching
durable Postgres event can report `acknowledged`. Its authenticity boundary is
`operator_attested_not_cryptographically_verified`: the importer verifies the
declared bindings and truth fields, but it does not cryptographically prove the
producer's identity or independently prove live Postgres durability. The
universal envelope schema requires an inner `timestamps.acknowledged_at`
normalization value, but that field is not delivery evidence and never advances
the outer truth state.

## Surfaces

- UI: `http://127.0.0.1:8893/`; its first-party browser session is established
  or resumed automatically under the strict same-machine guards in
  [[Operations/Hapa Protocol Standards]].
- Public health: `GET http://127.0.0.1:8893/health`
- Authenticated capabilities: `GET http://127.0.0.1:8893/capabilities`
- Authenticated feature API: `/v1/*`
- JSON CLI: `cd $HAPA_DESKTOP_ROOT/hapa-language && python3 -m hapa_language`
- Managed launcher: `hapa-language launch`
- Human and agent documentation: the app's `README.md`, `AGENTS.md`, and
  `docs/` suite.

## Capability routes

- [[Capabilities/By Node/hapa-language-node/cards-standards-forging|Cards / Standards / Forging]]
- [[Capabilities/By Node/hapa-language-node/governance-consul|Governance / Consul]]
- [[Capabilities/By Node/hapa-language-node/media-embodiment|Media / Embodiment]]
- [[Capabilities/By Node/hapa-language-node/memory-lore-provenance|Memory / Lore / Provenance]]
- [[Capabilities/By Node/hapa-language-node/tasks-coordination|Tasks / Coordination]]

## Ecosystem boundaries

- Hapa Anvil may validate an exported package offline; origin records remain
  Hapa Language-owned and the validation is reversible.
- Overwind may acknowledge immutable events; local staging and exporting are
  never described as replication or synchronization.
- The Wiki owns the explanation, not runtime or learner state.
- Second Brain may index a sanitized review/lineage packet through its approved
  interfaces; it receives no private attempts, answers, mastery, or consent
  records.
- The front door owns discoverability and probes health without auto-launching
  or claiming that an offline service is live.

## Documentation maintenance

The first content wave is planned in
[[Operations/Hapa Language First Cards Discovery and Ranking Plan]]: written
or spoken false friends, directed expression contrasts, multiple ranking
profiles, per-Card custody, language-specific skills and translation guidance.
It is proposed tasking, not an expansion of verified runtime capability.

The working semantic-distance vector, language/meaning breadth measures,
relation and merge discipline, generative scene contract, Card collections and
private evidence counters are summarized in
[[Operations/Hapa Language Card Ranking and Visual Grammar]].

Capability, schema, source, activation, review, truth-label, privacy, board or
integration changes must update the owning app documentation, this node and the
affected flow/capability page; refresh Second Brain through its owned CLI/API;
verify stable retrieval handles; and append linked board evidence. A stale
derived surface cannot override newer source truth. Private learner evidence,
raw corpus bytes, credentials, recordings and unsupported teaching/canon claims
never enter the Wiki or Second Brain.

## Integration priority

For the current 2026-09-20 pass, broad target discovery precedes additional
lesson engineering per Calder's explicit request. The reviewed-Card priority
below still governs conversion/publication, not the size of the research pool.

The first priority is one bounded real-language evidence slice ending in a
reviewed Lesson Card or justified no-Card result. Anvil/Overwind custody follows
authentic review. Lore/Consul, Media/OmniVoice, Lance, Catalog, Avatar/Agent
routing, telemetry and spatial experiences are valuable downstream bridges but
must not outrank or weaken that evidence path.
