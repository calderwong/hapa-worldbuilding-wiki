---
title: Wiki Schema
type: wiki-note
status: seed
created: 2026-05-18
source: NotebookLM synthesis
---

# Wiki Schema

## Recommended frontmatter

```yaml
title:
type: character|protocol|place|event|artifact|institution|concept|source-note|card|name-card|phamiliar|node|task|lore-entry|capability
status: canon|inferred|speculative|deprecated|working|scaffold|operational-seed|canonical
aliases: []
source_notebooks: []
source_chunks: []
source_repositories: []
related: []
canon_status: lived-history|technical-architecture|mythopoetic-lore|game-layer|speculative-future|mixed
created:
updated:
```

## 2026-05-19 schema convergence target

The current project review identifies schema convergence as the highest-leverage wiki/app alignment task. Use these shared object types across wiki pages, Cards, Overwatch docs, telemetry/registry records, lore entries, and task nodes:

| Object | Purpose | Minimum fields |
|---|---|---|
| Source | Raw notebook, PDF chunk, repo file, media file, or conversation export. | `id`, `path`, `kind`, `created_or_seen`, `provenance`, `hash_or_locator` |
| Card | Self-describing memory/artifact object distilled from sources. | `id`, `title`, `summary`, `source_ids`, `canon_status`, `lineage`, `relations`, `completion_state` |
| Name-Card | Identity object for a person, agent, Phamiliar, role, or archetype. | `id`, `display_name`, `aliases`, `entity_kind`, `relationships`, `capabilities`, `boundaries`, `source_ids` |
| Phamiliar | Persistent AI companion/profile, usually a specialized Name-Card. | `name_card_id`, `role`, `voice`, `memory_scope`, `trust_level`, `tools`, `avatar_lineage`, `active_tasks` |
| Lore Entry | Attributed canon/progress/reflection record. | `id`, `type`, `title`, `attribution`, `tags`, `source_ids`, `canon_status`, `created` |
| Task | Auditable next action or work item. | `id`, `title`, `state`, `owner_or_agent`, `source_ids`, `repo`, `validation`, `created` |
| Node | Repository/proto-node/service or proposed capability node. | `id`, `path`, `status`, `health_endpoint`, `capabilities_endpoint`, `auth_policy`, `runbook`, `reports_to` |
| Capability | Problem-solution power exposed by one or more nodes. | `id`, `name`, `problem`, `solution`, `nodes`, `inputs`, `outputs`, `validation` |

Promotion path: raw Source -> rough Card -> Anvil/standard review -> canonical Card or Name-Card -> wiki page -> Lore Entry and/or Task -> telemetry/registry update.

Source anchors: [[Development/Current Project Review - 2026-05-19]], [[MassiveHistory/Chunk Reviews/massivehistory_chunk_0103_review]], [[MassiveHistory/Chunk Reviews/massivehistory_chunk_0329_review]].

## Character profile template

- One-line description
- Aliases / titles
- Domain / prime / color / archetype
- Origin
- Personality
- Capabilities
- Constraints / refusal rules
- Relationship graph
- Development arc
- Canon quotes or source references
- Open questions

## Protocol page template

- Operational definition
- Mythic definition
- Inputs / outputs
- Actors
- Failure modes
- Verification method
- Current implementation status
- Future story/game mechanic

## Naming rules

- Prefer stable display names: `Calder CJ Wong`, `Mimi Phan Falka`, `Thor`, `Tom`.
- Put variants in aliases rather than duplicating pages.
- Use redirects later if the wiki engine supports them.
- Use `Phamiliars` for persistent AI companions with memory, personality, mechanics, and relational duties.
