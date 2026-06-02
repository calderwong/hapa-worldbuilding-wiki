# Hapa Turn Skill Example Protocol

## Purpose

This protocol turns repeated AI asks into operational Hapa skills. It looks across Hapa Turn Cards and source turns, groups similar asks, links each group back to examples, and writes usage notes, Bruce Lee compression, image prompts, video direction, and agent/node sync routes.

## Current Coverage

- Turn-skill clusters: 409
- Repeated clusters: 323
- Example rows: 23,734
- Covered turns: 6,106
- Covered Hapa Turn Cards: 6,106
- Ecosystem links: 13,352
- Attached to existing master skills: 390
- Incremental turn-skill cards: 19

## Data Structures

- `turn_skill_clusters`: the reusable skill pattern, action type, ask/response pattern, compression, notes, image/video prompts, and sync protocols.
- `turn_skill_examples`: every linked turn/card example, ranked inside its skill cluster with usage notes and per-example compression.
- `turn_skill_links`: graph links from the cluster to source skills, example cards, example turns, topics, knowledge bodies, agents, and Hapa node skills.
- `turn_skill_fts`: full-text search over cluster labels, patterns, compression notes, and media prompts.

Clusters with `source_skill_id` are lore/examples for an existing master skill card. Clusters without `source_skill_id` are incremental turn-skill cards: keep them as candidate skills until repeat use, human review, or a new rule promotes them into `skill_inventory`.

## Example Usage Protocol

1. Query `turn-skills` or `/api/turn-skills` with the current ask.
2. Pick the closest cluster by action, skill label, topic mix, and examples.
3. Open the top example turns and cards.
4. Apply Bruce Lee compression: absorb the useful move, discard incidental platform/context noise, add the current Hapa node, provenance, validation, and Calder-specific taste.
5. Route the work through linked Hapa node skills and suitable agents.
6. Register new outputs as derived from the example turn/card.
7. Rerun `refresh-turn-skills`, `refresh-node-skills`, `refresh-agents`, and `refresh-capability-bridges` when the new output changes the pattern.

## High-Signal Clusters

- **Build: Hapa Ecosystem Architecture** (`build`): 1,300 turns, 1,300 cards. Absorb the Hapa Ecosystem Architecture move that actually advances the objective. Discard platform chatter, over-specific source details, and decorative reasoning. Add the current Hapa node, provenance links, validation, and Calder-specific taste.
- **Build: Hapa Card / Artifact System Design** (`build`): 968 turns, 968 cards. Absorb the Hapa Card / Artifact System Design move that actually advances the objective. Discard platform chatter, over-specific source details, and decorative reasoning. Add the current Hapa node, provenance links, validation, and Calder-specific taste.
- **Build: Design System / Operator UX** (`build`): 940 turns, 940 cards. Absorb the Design System / Operator UX move that actually advances the objective. Discard platform chatter, over-specific source details, and decorative reasoning. Add the current Hapa node, provenance links, validation, and Calder-specific taste.
- **Build: Frontend Dashboard Composition** (`build`): 903 turns, 903 cards. Absorb the Frontend Dashboard Composition move that actually advances the objective. Discard platform chatter, over-specific source details, and decorative reasoning. Add the current Hapa node, provenance links, validation, and Calder-specific taste.
- **Build: Data Visualization / Sensemaking UI** (`build`): 900 turns, 900 cards. Absorb the Data Visualization / Sensemaking UI move that actually advances the objective. Discard platform chatter, over-specific source details, and decorative reasoning. Add the current Hapa node, provenance links, validation, and Calder-specific taste.
- **Build: Responsive UI / Information Density** (`build`): 899 turns, 899 cards. Absorb the Responsive UI / Information Density move that actually advances the objective. Discard platform chatter, over-specific source details, and decorative reasoning. Add the current Hapa node, provenance links, validation, and Calder-specific taste.
- **Build: Knowledge Graph Modeling** (`build`): 888 turns, 888 cards. Absorb the Knowledge Graph Modeling move that actually advances the objective. Discard platform chatter, over-specific source details, and decorative reasoning. Add the current Hapa node, provenance links, validation, and Calder-specific taste.
- **Build: API Contract / Payload Design** (`build`): 861 turns, 861 cards. Absorb the API Contract / Payload Design move that actually advances the objective. Discard platform chatter, over-specific source details, and decorative reasoning. Add the current Hapa node, provenance links, validation, and Calder-specific taste.
- **Build: Worldbuilding / Lore Taxonomy** (`build`): 835 turns, 835 cards. Absorb the Worldbuilding / Lore Taxonomy move that actually advances the objective. Discard platform chatter, over-specific source details, and decorative reasoning. Add the current Hapa node, provenance links, validation, and Calder-specific taste.
- **Build: Schema / Data Modeling** (`build`): 818 turns, 818 cards. Absorb the Schema / Data Modeling move that actually advances the objective. Discard platform chatter, over-specific source details, and decorative reasoning. Add the current Hapa node, provenance links, validation, and Calder-specific taste.
- **Build: Local Runtime / DevOps** (`build`): 739 turns, 739 cards. Absorb the Local Runtime / DevOps move that actually advances the objective. Discard platform chatter, over-specific source details, and decorative reasoning. Add the current Hapa node, provenance links, validation, and Calder-specific taste.
- **Build: Browser QA / Screenshot Verification** (`build`): 653 turns, 653 cards. Absorb the Browser QA / Screenshot Verification move that actually advances the objective. Discard platform chatter, over-specific source details, and decorative reasoning. Add the current Hapa node, provenance links, validation, and Calder-specific taste.
- **Build: Test Automation / Smoke Validation** (`build`): 648 turns, 648 cards. Absorb the Test Automation / Smoke Validation move that actually advances the objective. Discard platform chatter, over-specific source details, and decorative reasoning. Add the current Hapa node, provenance links, validation, and Calder-specific taste.
- **Build: Hapa Wiki Curation** (`build`): 639 turns, 639 cards. Absorb the Hapa Wiki Curation move that actually advances the objective. Discard platform chatter, over-specific source details, and decorative reasoning. Add the current Hapa node, provenance links, validation, and Calder-specific taste.
- **Build: Context Engineering / Memory Packing** (`build`): 426 turns, 426 cards. Absorb the Context Engineering / Memory Packing move that actually advances the objective. Discard platform chatter, over-specific source details, and decorative reasoning. Add the current Hapa node, provenance links, validation, and Calder-specific taste.
- **Build: Narrative Systems / Game Mechanics** (`build`): 325 turns, 325 cards. Absorb the Narrative Systems / Game Mechanics move that actually advances the objective. Discard platform chatter, over-specific source details, and decorative reasoning. Add the current Hapa node, provenance links, validation, and Calder-specific taste.
- **Build: AI Conversation Mining** (`build`): 325 turns, 325 cards. Absorb the AI Conversation Mining move that actually advances the objective. Discard platform chatter, over-specific source details, and decorative reasoning. Add the current Hapa node, provenance links, validation, and Calder-specific taste.
- **Debug: Local Runtime / DevOps** (`debug`): 322 turns, 322 cards. Absorb the Local Runtime / DevOps move that actually advances the objective. Discard platform chatter, over-specific source details, and decorative reasoning. Add the current Hapa node, provenance links, validation, and Calder-specific taste.

## Incremental Skill Candidates

- **Build: Code Debugging** (`build`): 33 turns, 33 cards. Absorb the Code Debugging move that actually advances the objective. Discard platform chatter, over-specific source details, and decorative reasoning. Add the current Hapa node, provenance links, validation, and Calder-specific taste.
- **Debug: Code Debugging** (`debug`): 23 turns, 23 cards. Absorb the Code Debugging move that actually advances the objective. Discard platform chatter, over-specific source details, and decorative reasoning. Add the current Hapa node, provenance links, validation, and Calder-specific taste.
- **Apply: General Knowledge** (`apply`): 57 turns, 57 cards. Absorb the General Knowledge move that actually advances the objective. Discard platform chatter, over-specific source details, and decorative reasoning. Add the current Hapa node, provenance links, validation, and Calder-specific taste.
- **Build: Music Media** (`build`): 7 turns, 7 cards. Absorb the Music Media move that actually advances the objective. Discard platform chatter, over-specific source details, and decorative reasoning. Add the current Hapa node, provenance links, validation, and Calder-specific taste.
- **Build: Image Generation** (`build`): 6 turns, 6 cards. Absorb the Image Generation move that actually advances the objective. Discard platform chatter, over-specific source details, and decorative reasoning. Add the current Hapa node, provenance links, validation, and Calder-specific taste.
- **Build: Design** (`build`): 5 turns, 5 cards. Absorb the Design move that actually advances the objective. Discard platform chatter, over-specific source details, and decorative reasoning. Add the current Hapa node, provenance links, validation, and Calder-specific taste.
- **Sync: Design** (`sync`): 4 turns, 4 cards. Absorb the Design move that actually advances the objective. Discard platform chatter, over-specific source details, and decorative reasoning. Add the current Hapa node, provenance links, validation, and Calder-specific taste.
- **Sync: Wiki Curation** (`sync`): 5 turns, 5 cards. Absorb the Wiki Curation move that actually advances the objective. Discard platform chatter, over-specific source details, and decorative reasoning. Add the current Hapa node, provenance links, validation, and Calder-specific taste.
- **Build: Wiki Curation** (`build`): 4 turns, 4 cards. Absorb the Wiki Curation move that actually advances the objective. Discard platform chatter, over-specific source details, and decorative reasoning. Add the current Hapa node, provenance links, validation, and Calder-specific taste.
- **Build: Creative Writing** (`build`): 4 turns, 4 cards. Absorb the Creative Writing move that actually advances the objective. Discard platform chatter, over-specific source details, and decorative reasoning. Add the current Hapa node, provenance links, validation, and Calder-specific taste.
- **Map: Wiki Curation** (`map`): 3 turns, 3 cards. Absorb the Wiki Curation move that actually advances the objective. Discard platform chatter, over-specific source details, and decorative reasoning. Add the current Hapa node, provenance links, validation, and Calder-specific taste.
- **Build: Data Ingestion** (`build`): 3 turns, 3 cards. Absorb the Data Ingestion move that actually advances the objective. Discard platform chatter, over-specific source details, and decorative reasoning. Add the current Hapa node, provenance links, validation, and Calder-specific taste.

## Agent And Node Sync

Agents should treat these clusters as teaching surfaces, not static truth. The examples prove a repeated move; the node links say where the move can run; the cards provide compressed visual examples; and the protocol says how to write the learning back into Hapa.

CLI:

```bash
python3 hapa_second_brain/second_brain.py refresh-turn-skills --max-skills-per-turn 4
python3 hapa_second_brain/second_brain.py turn-skills --query "schema"
python3 hapa_second_brain/second_brain.py turn-skills --turn-skill-id <turn_skill_id>
```

API:

```text
GET /api/turn-skills?q=...
GET /api/turn-skills/<turn_skill_id>
POST /api/turn-skills/refresh
```
