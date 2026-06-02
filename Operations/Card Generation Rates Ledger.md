---
title: Card Generation Rates Ledger
type: operations
kind: card-generation-rates
status: generated
updated: 2026-05-28T01:27:33.181Z
source: Hapa Dev Proto card rate export
---

# Card Generation Rates Ledger

This ledger consolidates per-card `rates[]` metadata and inferred legacy card rates. New Hapa card outputs now carry a first-class rate record with prompt, generated time, provider/model, and cost status. Older imported cards are flagged when prompt or billable usage was not preserved.

## Summary

- Generated: 2026-05-28T01:27:33.181Z
- Records: 5702
- Known cost: $7.945830
- Unknown / needs reconciliation: 283
- JSON artifact: `$HAPA_DEV_PROTO_ROOT/data/card-rates/card-generation-rates.json`

## Cost By Provider

| Provider | Known cost |
| --- | ---: |
| AIMLAPI.com | $7.945830 |
| hapa-media | $0.000000 |
| hapa-ltx | $0.000000 |

## Record Count By Provider

| Provider | Records |
| --- | ---: |
| AIMLAPI.com | 1898 |
| hapa-media | 1856 |
| hapa-ltx | 1665 |
| NotebookLM | 256 |
| unknown | 27 |

## Cost By Task

| Task | Known cost |
| --- | ---: |
| hell-week-card-content | $7.945830 |
| hell-week-generated-image | $0.000000 |
| hell-week-parent-image-output | $0.000000 |

## Record Count By Task

| Task | Records |
| --- | ---: |
| hell-week-card-content | 1898 |
| hell-week-parent-image-output | 1785 |
| hell-week-generated-image | 1763 |
| wiki-card-extraction | 256 |

## Sample Records

| Card | Task | Provider | Model | Cost | Status |
| --- | --- | --- | --- | ---: | --- |
| 204-grid | wiki-card-extraction | NotebookLM | unknown | unknown | unknown-rate |
| adapterkit | wiki-card-extraction | NotebookLM | unknown | unknown | unknown-rate |
| aethel | wiki-card-extraction | NotebookLM | unknown | unknown | unknown-rate |
| agent-1 | wiki-card-extraction | NotebookLM | unknown | unknown | unknown-rate |
| agent-2 | wiki-card-extraction | NotebookLM | unknown | unknown | unknown-rate |
| agent-3 | wiki-card-extraction | NotebookLM | unknown | unknown | unknown-rate |
| agent-4 | wiki-card-extraction | NotebookLM | unknown | unknown | unknown-rate |
| agent2agent-protocol-a2a | wiki-card-extraction | NotebookLM | unknown | unknown | unknown-rate |
| agentic-harness | wiki-card-extraction | NotebookLM | unknown | unknown | unknown-rate |
| agents-md | wiki-card-extraction | NotebookLM | unknown | unknown | unknown-rate |
| ai-reader-persona | wiki-card-extraction | NotebookLM | unknown | unknown | unknown-rate |
| ai-reasons-backward-from-the-future | wiki-card-extraction | NotebookLM | unknown | unknown | unknown-rate |
| aikido-the-soul-layer | wiki-card-extraction | NotebookLM | unknown | unknown | unknown-rate |
| angelica | wiki-card-extraction | NotebookLM | unknown | unknown | unknown-rate |
| ariadne | wiki-card-extraction | NotebookLM | unknown | unknown | unknown-rate |
| attboygurllthu | wiki-card-extraction | NotebookLM | unknown | unknown | unknown-rate |
| babythundersonagun | wiki-card-extraction | NotebookLM | unknown | unknown | unknown-rate |
| banana-phone | wiki-card-extraction | NotebookLM | unknown | unknown | unknown-rate |
| bannon-architect-of-collapse | wiki-card-extraction | NotebookLM | unknown | unknown | unknown-rate |
| bigger-boats | wiki-card-extraction | NotebookLM | unknown | unknown | unknown-rate |
| birth-cards | wiki-card-extraction | NotebookLM | unknown | unknown | unknown-rate |
| block-web | wiki-card-extraction | NotebookLM | unknown | unknown | unknown-rate |
| blue-primordial | wiki-card-extraction | NotebookLM | unknown | unknown | unknown-rate |
| blue | wiki-card-extraction | NotebookLM | unknown | unknown | unknown-rate |
| boat-h | wiki-card-extraction | NotebookLM | unknown | unknown | unknown-rate |
