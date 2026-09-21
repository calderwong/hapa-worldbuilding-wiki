---
title: Hapa Language Broad Target Discovery
status: implemented-real-data-discovery-not-reviewed-teaching
updated: 2026-09-20
owner: hapa-language-node
board: hapa-app-hapa-language
---

# Hapa Language Broad Target Discovery

Calder accepted the first editorial pilots as sufficient and requested breadth:
as many plausible false friends and similar pronunciations as practical.
This is a discovery-data priority change, not permission to promote machine
matches into linguistic truth or teaching Cards.

Implementation owner: `$HAPA_DESKTOP_ROOT/hapa-language`, specifically
`hapa_language/target_mining.py` and `docs/BROAD_TARGET_DISCOVERY.md`.
The optional runtime database and exports live under the operator's Language
state root, outside Git, Wiki and Second Brain.

## Practical route

Completed first pass: **8,105,178 unique candidate pairs**, from 3,370,332
eligible language/headword records, across 4,482 source language labels and
403,944 language-label pairs. Historical/constructed labels are included;
these are not claims of modern-language proficiency coverage. The original
six-language cohort contains 35,152 pairs; English/Italian contains 7,306.

Overlapping channels: spelling 1,558,128; accent-folded spelling 2,358,554;
normalized IPA equality 374,293; one-edit IPA 5,687,168. Full CSV export completed
at 620,358,345 compressed bytes. Every row remains an unreviewed lead.
Source digest and the focused test/browser evidence are in the owning audit
`docs/audits/2026-09-20-broad-target-discovery.md`.

- UI: `/discovery` at the Language node's loopback address.
- API: authenticated `GET /v1/discovery-targets` with language-pair, match,
  semantic-signal, exact-word and paging filters.
- CLI: `python3 -m hapa_language discovery-targets` with the same filters.
- Bulk output: `targets.csv.gz`, `coverage.csv`, `summary.json` and full
  source-linked SQLite evidence; no copied learner state.

The Kaikki raw English-edition Wiktextract extract supplies multilingual
headwords, English glosses and original pronunciation records. Preserve
Wiktionary contributor attribution, entry links and CC BY-SA 4.0 for definition
derivatives; Hapa's code license does not relicense the data. No audio bytes or
quoted corpus examples are acquired into the projection.

Four channels find NFC/case-folded spelling matches, accent-folded matches,
IPA matches without stress/syllable separators, and one-edit IPA neighbors.
Original forms, tones, length, diacritics and regional tags remain inspectable.
IPA distance is a broad transcription heuristic, not perceptual/acoustic proof.
All eligible source languages participate, including non-English pairs;
historical/constructed labels and uneven source coverage remain explicit.

English definition-token overlap sorts leads, not meanings: low overlap can
be a synonym or coverage artifact; a shared gloss can hide a partial false
friend. Queue priority is editorial, not calibrated confidence or frequency.
Near-IPA length and high-fan-out bounds, excluded forms and snapshot digests
are disclosed in the owning contract and run summary.

## Next useful increments

1. Inspect stratified samples by pair and match channel, marking true friends,
   partial false friends, different meanings and uncertain examples.
2. Add frequency/context and native-edition evidence to improve usefulness and
   reduce the English-gloss bias; retain versioned older runs.
3. Expand missing pronunciation/inflected/single-character coverage where it
   produces useful leads; recorded-audio comparisons require a separate media
   evidence/rights pass.
4. Forge only selected reviewed leads through
   [[Operations/Flow Explainers/Hapa Language Evidence to Lesson Card Loop]].

Maintain source docs, manifest, this page/node/flow, sanitized Second Brain
handle `hapa-language-broad-targets-2026-09-20`, and append-only board evidence
when data or methods change. Source bytes and full lexical payloads are not
Wiki/Second Brain writeback material.
