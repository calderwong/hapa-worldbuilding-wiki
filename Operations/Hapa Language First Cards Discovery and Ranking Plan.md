---
title: Hapa Language First Cards Discovery and Ranking Plan
node: hapa-language-node
status: proposed implementation plan
updated: 2026-09-20
tags: [hapa-language, false-friends, translation-residual, language-skills, hapa-cards, roadmap]
---

# Hapa Language First Cards Discovery and Ranking Plan

## Source and status

Owning specification: `hapa-language/docs/FIRST_LANGUAGE_CARDS_PLAN.md`.
Machine task packet: `docs/first-language-cards-tasking.json` in that repository.
Board: `hapa-app-hapa-language`. These are proposed implementation tasks;
planning creates no teaching acceptance or implemented scoring/translation service.

### First implementation checkpoint — 2026-09-20

The owning app now contains an editorial review edition, documented in
`hapa-language/docs/FIRST_LANGUAGE_CARDS_REVIEW.md`. Open `/review-edition`
on the app origin. P01 explores casino in Italian/English; P02 explores
恋の予感 in Japanese/English. Two manually researched source-linked drafts,
seven reference records and authored practice scenes are reviewable through
UI/API/CLI. They were not mined from the staged topic graph and are not the
governed forge's output. Source-byte custody and independent human review
remain missing; all twelve-Card release coverage gates remain open.

Editorial vectors are estimates, with unknown values represented as intervals.
They are not pair-calibrated confidence or measured learner value. Stable draft
IDs, revision-file hashes and a C09 parent reference preserve proposal lineage;
they do not substitute for per-Card Hypercore. Feedback download is explicit,
private and unverified, not teaching acceptance. Do not put raw review notes
in the Wiki or board. Preserve old revisions when implementing successors.

Current next step: Calder's editorial review in parallel with bounded evidence
and rights work, followed by independent bilingual/curator review and real
Card custody. Do not lower the existing forge gates to turn these previews
into accepted Cards. The source guide contains the ordered execution path.

See [[Nodes/Existing/hapa-language-node]],
[[Operations/Hapa Language Documentation and Integration Contract]], and
[[Operations/Flow Explainers/Hapa Language Evidence to Lesson Card Loop]].

The objective is to teach language, cultural context, perspective-taking and
interpretation; measure demonstrated skills in particular languages; and
augment translation using the same persistent Hapa Cards.

## Assets and gaps

Prototype 0.1 has ten candidate Cards, lessons, private practice, portfolio,
review and offline Card-plane export. C09 already explores Italian
casino/casinò and Japanese カジノ; English scope requires additional evidence.
The staged 2026-07-01 topic graph has 14,742,118 directed edges across thirty
directions for English, Italian, Japanese, Chinese, Vietnamese and Korean.
Activation, backup and restore flags are false in the inspected receipt.
Topic alignment cannot establish lexical senses, pronunciation or absence.

A separate `hapa-language-work` checkout has evidence, discovery, ranking and
calibration modules. Reconcile exact commits with Desktop before implementing.
Its board evidence reports synthetic validation and production resource gaps.
Source locks are not sealed lexical/usage imports; phonology/audio coverage
and scoped reviewer availability need audit. Current per-Card practice appears
under all Card language scopes and cannot isolate ability in each language.
The export is pinned to C01–C10; evolving catalog and custody migration are needed.

## Detection and residuals

False-friend retrieval unions exact spelling, near spelling and sound-led
methods. Preserve exact Unicode, language/variety, sense, pronunciation,
context and source version. Use attested IPA/readings with separate stress,
tone, length and pitch features. Romanization/G2P/TTS remain labelled retrieval
or practice aids. Semantic/context review retains true-friend counterexamples,
partial overlap and register differences. Multi-language clusters contain
independently verified directed edges; similarity is not transitive.

Expression discovery combines sense split/merge, colexification, direct target
realizations, matched-context translation dispersion, grammar/constructions,
usage contrasts and scoped nominations. Models propose alternatives and
counterexamples. Target words, phrases and grammar must all be considered.
Missing edges become resource gaps. No English pivot is required.

Evaluate best concise and expanded translations on six 0–4 axes:
denotation/frame, pragmatic force, social/register fit, cultural context,
affect, and naturalness/compactness. Preserve unknowns, alternatives examined,
scope, search coverage and reviewer disagreement. The first five concise axes
define the proposed information-loss score; compactness is separate. Word
count across scripts is not cultural depth. An adequate paraphrase is useful
evidence; absolute inexpressibility is not a machine outcome.

The first two research seeds are the casino family and user-nominated
`恋の予感` / `koi no yokan`. The latter requires contextual usage and Japanese
review before endorsing an emotional definition or translation gap. The
inspected dictionary hit described a song, making it an entity-filter control.
Partial overlap, ordinary phrase and no-Card outcomes remain valid.

## Ranking and evaluation

Keep research triage, reviewed editorial selection and private next-lesson
recommendations separate. Existing learner review/misconception/evidence
obligations stay first. Editorial factors are functional application,
avoidable misunderstanding, information loss, cultural/perspective value,
transfer, supported language reuse, assessment usefulness, translation
usefulness, readiness and cost. Evidence quality, confidence, rights, privacy
and teaching acceptance remain distinct gates or metadata.

The app plan specifies teaching/culture, assessment and translation weight
profiles, integer arithmetic, cost inversion, unknown intervals, stable ties,
Pareto comparison and sensitivity analysis. Proposed batch policy: 85% profile
utility plus 15% marginal coverage of named unmet targets. Research allocates
20% of review slots to undercovered/high-information cases. These are adjustable
defaults, not empirical constants. Population, corpus size, clicks and popularity
do not measure linguistic value. Uncalibrated probability remains null.

Pre-register 180 nominations/controls, family-disjoint development/calibration/
test splits, and two independent scoped reviews. Retain disagreement and
uncertainty; report precision@K, sampled recall, review yield and false promotion
by pair and method. A small pilot cannot calibrate all thirty directions.
Existing per-pair calibration minimums remain in force.

## Durable Cards, skills and translation

At explicit forge, create real per-Card origin Hypercore custody and stable
identity. Content revisions/digests remain separate. The portable dossier
carries claims, forms/senses, alternatives, evidence/rights pointers, lessons
and item versions, review/dissent, corrections, public history, availability
and exact subscriber acknowledgements. Bulk data stays in its own source store.
Contributions append attributed proposals and reviewed revisions. Consumers
can pin versions or subscribe to accepted updates; conflicts remain visible.

Private overlays bind learner evidence to the exact Card/item revision and
assessed language. Consented minimized aggregate improvements require review,
small-cell suppression and repeated-query protection beyond the current
five-learner threshold. Withdrawal and source changes invalidate dependent
guidance and assessments with visible lineage.

Assess actual prompt/response/assessed language, variety, modality, construct,
domain, assistance and evaluator provenance. One multilingual Card cannot award
all languages. Keep recognition, listening, production, interpretation,
pragmatics, transfer, retention and teach-back distinct. Proposed evidence
stages: encountered, recognized, novel use, retained, transferred/teach-back.
XP remains reversible activity credit; levels require held-out evidence and
blueprint coverage. Compare an individual's languages only on equated constructs;
otherwise show insufficient comparability. This deck is not a general-fluency
or CEFR measure. Peer comparison is a later opt-in cohort/privacy-gated mode.

Translation preview retrieves accepted current Cards by span/MWE, sense and
context. Return alternatives, optional explanation, remaining loss, abstention
and exact provenance while preserving original/baseline text. Verify a receiving
app such as Hapa Air Translate before implementing its adapter. Blinded baseline
comparisons assess adequacy, register, context, naturalness, additions/omissions,
false triggers, abstention and latency. Query text stays private by default.

## Linear execution and ownership

1. Reconcile checkouts and freeze the two pilot questions and evidence limits.
2. Version contracts; acquire bounded lexical, usage and pronunciation evidence.
3. Build the slice graph; run false-friend and residual discovery.
4. Establish blinded evaluation, ranking policy, operator lab and delta replay.
5. Perform scoped review; create per-Card custody and two lesson drafts.
6. Verify UI/API/CLI, immediate/novel/delayed learning and exact acknowledgement.
7. Target twelve reviewed Cards: six per family, six languages, six reviewed
   directions including two without English, two sound-led contrasts, two
   clusters of three or more languages. Report shortfalls without lowering gates.
8. Implement actual-language assessment and evidence-based skills/levels.
9. Implement and evaluate translation guidance and its consuming adapter.
10. Verify shared improvements, withdrawal, recovery and documentation.

The app plan has the exact 24-step map. Sixteen new tasks supplement nine
existing slice/gate tasks. The same authentic Overwind gate uses bounded
reviewed-forge/pedagogy prerequisites; the full production adapter still requires
the full-corpus generator. Existing infrastructure ownership and WIP are preserved.
No implementation task is marked Done by planning.

Hapa Language owns content and private learning; Anvil validates; Overwind
acknowledges shared history; Lore/Consul support scoped review; Media/OmniVoice
can provide licensed media; Lance can serve evaluation projections; Skills/
Character Sheets consume consented summaries; translation apps consume scoped
guidance after contract verification. Wiki and Second Brain carry explanation
and retrieval. Maintain app plan/manifest, Wiki, owned Second Brain writeback
and append-only board evidence together as coverage and implementation evolve.

Detailed sources are linked in the app plan, including
[Wiktextract](https://github.com/tatuylonen/wiktextract),
[Tatoeba](https://tatoeba.org/en/downloads), [CLICS](https://clics.clld.org/),
[PanPhon](https://github.com/dmort27/panphon),
[false-friend research](https://aclanthology.org/2020.lrec-1.367/) and
[colexification comparison](https://aclanthology.org/2024.conll-1.26/).

Retrieval handles: Hapa Language first Cards; false friends; translation residual;
koi no yokan; language skills leveling; persistent Language Card;
first-language-cards-plan-2026-09-20.
