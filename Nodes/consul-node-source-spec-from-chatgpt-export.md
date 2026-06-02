---
title: Consul Node Source Spec from ChatGPT Export
kind: ChatGPT Export Source Digest
status: generated-source-digest
source_export_id: b14b73f
---

# Consul Node Source Spec from ChatGPT Export

## Source-backed concept

The b14b export describes Consul as a decision-node primitive with triadic deliberation and seven-layer memory visibility.

## Invariants

- Three instances can run with different configs.
- Each instance may contain three models/configs.
- Memory visibility layers: A, B, C, AB, BC, CA, ABC.
- Hypercores are source-of-truth append-only logs.
- Faster indexes/projections are derived views.
- Model/config/prompt/source context must not be lost.

## Deliberation loop

Memory retrieves context; Conviction proposes action under stakes; Truth audits evidence, logic, and uncertainty; the referee loops until a stable explainable consensus appears.

## Source conversations
- [[Artifacts/ChatGPT Export b14b73f/Conversations/consul-node-design-6955c456|Consul Node Design]] (`6955c456-8cb0-832e-9d7c-f847ab4f1dfa`, conversations-003.json)
- [[Artifacts/ChatGPT Export b14b73f/Conversations/the-consul-of-three-dialogue-simulation-694b03bd|The Consul of Three: Dialogue Simulation]] (`694b03bd-e914-832d-a4bb-a7b4f92d6a45`, conversations-002.json)
- [[Artifacts/ChatGPT Export b14b73f/Conversations/cultivation-process-summary-68fee520|Cultivation process summary]] (`68fee520-a18c-832f-8269-b524c5c4012b`, conversations-002.json)

## Provenance
- Raw index: `$HAPA_WIKI_ROOT/Raw/ChatGPT Exports/b14b73f77d4141680830322e7fdf0360e254b97c92ec00cacb3bc97196af74c7/hapa_relevant_conversations.json`
- Generated from b14b ChatGPT export; review before canon promotion.

<!-- HAPA-NODE-ICON:START -->
## Node Icon

![Consul Node Source Spec from ChatGPT Export node icon](../Cards/Node Icon Cards/Media/consul-node-source-spec-from-chatgpt-export/card.svg)

Icon card: [Consul Node Source Spec from ChatGPT Export Icon Card](../Cards/Node Icon Cards/Cards/consul-node-source-spec-from-chatgpt-export.md)

Icon slug: `consul-node-source-spec-from-chatgpt-export`
<!-- HAPA-NODE-ICON:END -->
