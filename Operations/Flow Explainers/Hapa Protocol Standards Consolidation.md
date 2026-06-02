---
title: Hapa Protocol Standards Consolidation
type: flow-explainer
status: active
created: 2026-05-27
updated: 2026-05-27
source: $HAPA_FRONT_DOOR_ROOT/site/generated/protocol-flows/hapa-protocol-standards-consolidation.json
tags:
  - flow-explainer
  - protocol
  - standards
  - second-brain
  - node-space
related:
  - "[[Operations/Hapa Protocol Standards]]"
  - "[[Operations/Hapa Node App Standards]]"
  - "[[Operations/Hapa Flow Explainer Protocol]]"
---

# Hapa Protocol Standards Consolidation

## Objective

Gather the scattered Hapa standards from hapa-dev-proto, Second Brain, the wiki, Hermes, avatar nodes, and Node Space, then promote them into a single protocol standard that can be reused by humans, AI agents, CLIs, UIs, and inter-node flows.

## Route Script

1. `hapa-dev-proto -> Hapa Protocol Standards [DATA]`: API references, validation notes, cluster topology, and Love/Truth/Conviction language provide the technical and mythic spine.
2. `Hapa Wiki -> Hapa Protocol Standards [DATA]`: Node app standards, Overwatch protocols, Flow Explainer rules, wiki schema, and raw source mirrors provide canon, status language, and documentation rules.
3. `Hapa Second Brain -> Hapa Protocol Standards [API|CLI|DATA]`: context, sharpening, sync, lineage, agents, node skills, and capability bridges define retrieval and enrichment expectations.
4. `Hermes -> Hapa Protocol Standards [API|CLI|UI]`: profiles, skills, memory, schedules, gateways, and harness identity define long-running agent parity.
5. `Hapa Avatars -> Hapa Protocol Standards [DATA|API]`: avatar indexes, lineage manifests, generated interpretations, and Trellis prep decisions define identity and media provenance.
6. `Hapa Protocol Standards -> Node Space [DATA]`: the consolidated route becomes a generated protocol-flow JSON and registry entry for app discovery.
7. `Hapa Protocol Standards -> Second Brain [DATA]`: the standard becomes an indexed article and enrichment target for future context queries.

## Blue Architect Narration

The scattered rules were already there. The work was to stop treating them as separate documents and turn them into a spine. A Hapa capability should know where truth lives, how humans use it, how agents use it, how scripts use it, how nodes exchange it, and how the system proves the result. Once that spine is visible, Love can gather context, Truth can verify it, and Conviction can ship it into durable memory.

## Card Hooks

- Protocol Spine: One capability, many surfaces, one truth contract.
- Parity Gate: UI/API/CLI must agree or declare a gap.
- Roll The Tapes: append-only records and generated sidecars preserve what happened.
- Sharpening Pass: Second Brain gets better after every deployment.
- Avatar Lineage Lock: identity media cannot move downstream without provenance.
- Hermes Delegation Seal: long-running agent work requires profile, capability, and writeback target.

## Record Rule

The wiki owns canonical protocol language. Node Space owns the generated flow sidecar and registry. Second Brain owns searchable retrieval, enrichment, lineage, and deployment opportunities. Individual node repos own their runnable implementations and tests.
