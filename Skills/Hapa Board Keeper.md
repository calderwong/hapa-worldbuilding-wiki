---
title: "Hapa Board Keeper"
type: hapa-skill-evidence
status: active
skill_id: "hapa-skill:hapa-board-keeper"
retrieval_id: "hapa:skill-evidence:hapa-board-keeper"
tags: [skill, evidence, overwatch, kanban, quest-keeper, board-refresh, protocol, hapa]
topics: [board-refresh, kanban-audit, app-state, local-doc-enrichment, quest-keeper]
updated: "2026-05-31T00:00:00Z"
---

# Hapa Board Keeper

## Definition

Hapa Board Keeper is the reusable skill for refreshing Quest Keeper, auditing Hapa Kanban coverage, creating or repairing missing app boards, and filling board backlog from local app documentation.

Codex skill path:

```text
$HAPA_HOME/.codex/skills/hapa-board-keeper
```

Primary runner:

```bash
$HAPA_HOME/.codex/skills/hapa-board-keeper/scripts/refresh_hapa_boards.sh
```

## Operating Pattern

1. Run Quest Keeper's board audit to ensure every app/node has an Overwatch Kanban project.
2. Run the docs enrichment pass to append source-labeled cards for docs, runtime/test, roadmap, and protocol parity.
3. Run self-tests and desktop smoke.
4. Check Quest Keeper and Overwatch endpoints.
5. Report the consolidated rollup and paths to the audit artifacts.

## Source Artifacts

| Artifact | Role |
|---|---|
| `$HAPA_QUEST_KEEPER_ROOT` | Consolidated Quest Keeper app and board refresh implementation. |
| `$HAPA_QUEST_KEEPER_ROOT/scripts/audit-and-seed-boards.mjs` | Creates or repairs missing app boards. |
| `$HAPA_QUEST_KEEPER_ROOT/scripts/enrich-boards-from-docs.mjs` | Fills boards from local docs and manifests. |
| `$HAPA_QUEST_KEEPER_ROOT/artifacts/audit/hapa-node-kanban-audit.md` | Latest board coverage audit. |
| `$HAPA_QUEST_KEEPER_ROOT/artifacts/audit/hapa-board-doc-enrichment.md` | Latest docs enrichment report. |
| `$HAPA_OVERWATCH_KANBAN_ROOT` | Append-only Kanban registry and event logs. |

## Board Keeper Rule

Any request to refresh board states, audit Hapa Kanban coverage, fill app boards, or prepare a human/AI-visible work rollup should use `$hapa-board-keeper`.

The skill may append board events and write audit artifacts. It should not mutate app source files unless the human explicitly asks for implementation fixes.

## Related

- [[Operations/Flow Explainers/Hapa Board Keeper]]
- [[Operations/Flow Explainers/Overwatch Multi-Agent Kanban Orchestration]]
- [[Operations/Hapa Protocol Standards]]
- [[Skills/Overwatch Multi-Agent Kanban Orchestration]]
