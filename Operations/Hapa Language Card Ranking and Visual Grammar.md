---
title: Hapa Language Card Ranking and Visual Grammar
status: proposed working contract
owner: hapa-language-node
updated: 2026-09-20
---

# Hapa Language Card Ranking and Visual Grammar

Hapa Language separates discovery priority, editorial value and private learner
priority. The broad spelling/IPA pool is a research lead source; its heuristic
priority is not confidence and cannot promote a lead into a Card.

The normative working design is maintained in
`$HAPA_LANGUAGE_ROOT/docs/FIRST_LANGUAGE_CARDS_PLAN.md`, section “Operational
ranking, clustering and visual Card grammar.” This page is the cross-stack
routing summary.

## Meaning graph

The model uses five layers:

1. source-backed form observations;
2. named/versioned surface clusters (spelling or pronunciation);
3. reviewed, scoped meaning nodes;
4. directed context-bound contrast edges; and
5. Cards that select a teachable subgraph, plus non-owning collections.

Meaning difference is a reviewed vector covering denotation, semantic frame,
pragmatics, social/register use, affect, cultural presupposition and
distribution. A scalar is optional and policy-bound; it is never a substitute
for the vector or overlap topology. Language breadth reports distinct reviewed
languages/varieties, meaning components, supported directed edges and edge
coverage. Historical, reconstructed, constructed and modern labels stay
separate.

## Three ranks

- Research priority uses visible surface salience, a very uncertain semantic
  proxy, cluster breadth, marginal coverage, evidence feasibility and
  information gain.
- Editorial priority uses the existing purpose profiles for teaching/culture,
  assessment and translation. Evidence gates and review state remain separate.
- Learner priority uses due obligations and private demonstrated needs. It does
  not expose or overwrite editorial ranking.

Collections are assembled by marginal gain so that repeated near-duplicates do
not crowd out new language bridges, modalities, domains or contrast families.
Cards retain identity across collections.

## Merge and relation discipline

Automatic deduplication requires identical source identity, language/variety,
form/pronunciation, sense locator, normalization policy and source revision.
Everything else relates first. Near pronunciation and false-friend edges are
not transitive. Compatible Cards may append a merge event while every prior ID
remains resolvable; different teaching propositions, scopes, rights or rubrics
fork or remain related.

## Visual grammar

The visual invariant is **same anchor, different worlds**:

- a shared form or sound ribbon keeps the same placement and silhouette;
- parallel context windows depict each reviewed meaning;
- a labelled contrast seam shows both shared and divergent facets;
- deterministic UI carries text, IPA, status, sources, rights and uncertainty;
- a private experience rail shows encountered, distinguished, applied,
  retained and teach-back evidence separately.

Generative AI may illustrate reviewed scene briefs. It does not generate
instructional text, decide linguistic claims or choose truth status. Language
contexts use written labels, not flags or cultural stereotypes. Every asset
keeps prompt/model/seed/digest lineage, rights, alt-description and a human
visual-review decision.

The experience rail is a learner overlay keyed by Card/revision, relation,
assessed language and item version. It is not public Card content, decorative
XP or a general-fluency claim. Repeated easy prompts do not accumulate credit;
withdrawn evidence can reverse a stage.

## Routes and dependencies

- Owning node: [[Nodes/Existing/hapa-language-node]]
- Capability: [[Capabilities/Capability Pages/cards-standards-forging]]
- Broad leads: [[Operations/Hapa Language Broad Target Discovery]]
- Evidence-to-Card flow: [[Operations/Flow Explainers/Hapa Language Evidence to Lesson Card Loop]]
- Board: `hapa-app-hapa-language`
- Relevant tasks: `hlang-first-wave-rank-policy`,
  `hlang-first-wave-ranking-lab`, `hlang-first-wave-card-custody`,
  `hlang-first-wave-twelve-card-deck`, and
  `hlang-first-wave-skill-leveling`

This is a working design contract. It does not claim calibrated rankings,
reviewed multilingual clusters, generated production art, accepted teaching
Cards or measured learning effectiveness.
