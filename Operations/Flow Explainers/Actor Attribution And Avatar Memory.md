# Actor Attribution And Avatar Memory

## Objective

Give the Hapa Second Brain a durable attribution layer that can distinguish information consumed by Calder/CJ, information created by external creators, and information created, curated, summarized, planned, or applied by Calder plus `Calder.agents()`.

## Participating Nodes

- Hapa Second Brain: local datastore, API, CLI, UI, and derived context packs.
- Hapa Agent Registry Node: future actor registration and agent identity bridge.
- Hapa Avatar Node: future avatar embodiment and profile-generation bridge.
- Hapa Lance Node: future projection/index surface for attribution-enriched retrieval.
- Hapa Telemetry Node: future operational health and attribution/benefit telemetry surface.
- Hapa Worldbuilding Wiki: protocol/canon record and human-readable source of truth.

## Route Script

1. External media -> Hapa Second Brain [DATA]: YouTube, books, Audible, Prime, Spotify, and YouTube Music are imported as content items.
2. Hapa Second Brain -> Actor Registry [DATA]: content creators, channels, authors, Calder/CJ, `Calder.agents()`, and Prototype-Calder-Avatar become `information_actors`.
3. Import attribution -> Attribution Ledger [DATA]: external creators receive `information_created`; Calder receives `information_consumed`.
4. Hapa artifacts -> Attribution Ledger [DATA]: wiki pages, cards, source artifacts, and Hapa songs receive Calder + `Calder.agents()` creation/curation links.
5. Agent query -> Memory Ledger [API]: when an agent queries context, retrieved items, chunks, and articles are marked as consumed by that agent with active session memory.
6. Agent output -> Derivation Ledger [API]: summaries, product plans, applications, cards, and wiki pages can be registered as created outputs derived from source evidence.
7. Prototype avatar -> Avatar Profiles [DATA]: Prototype-Calder-Avatar inherits attribution rules, priority defaults, memory policy, and skill-focus metadata that specialized `calder.based()` avatars can clone.

## Blue Architect Explanation

The second brain is moving from a library into a provenance engine. It does not only ask what information exists. It asks who made it, who encountered it, what memory state that encounter produced, and what later work transformed it into a plan, artifact, product, or avatar capability.

This matters because a Calder-based avatar should not merely imitate a pile of media. It needs a lineage graph. YouTube transcript knowledge should remain attributed to the creator and marked as consumed by Calder. Hapa artifacts should remain co-created by Calder and the agents involved. Agent-generated summaries and applications should be registered as new created information derived from earlier consumed information.

## Flow Card

- Verb: ATTRIBUTE
- Type: Identity / Knowledge Provenance
- Rank: Rare
- Grade: A
- Description: Separates creator, consumer, curator, agent, and avatar memory roles across the second brain.
- Effect: Every retrieved or created object can answer who created it, who consumed it, who transformed it, and which avatar/agent can still use it.
- Risk: Thin source metadata can overstate authorship; confidence and source-system fields must remain visible.
- Stats: impact 10, reliability 8, complexity 8, cost 4, speed 6, teaching 9

## Record Rule

- `information_actors`: humans, agents, avatars, collectives, channels, authors, creators, and systems.
- `information_attributions`: `information_created`, `information_consumed`, `information_curated`, `information_applied`, and related roles.
- `actor_memory_states`: whether an actor/avatar/agent has encountered a target and whether memory is active, session, durable, evicted, or unknown.
- `information_derivations`: source evidence to summary, plan, product, app, card, or wiki output.
- `avatar_profiles`: Prototype-Calder-Avatar and future specialized `calder.based()` instances.

## Agent Contract

Agents should register consumed context when they query. They should register created outputs when they summarize, plan, build, or apply information. They should update memory state when the data is no longer in active context or has been promoted into durable avatar memory.
