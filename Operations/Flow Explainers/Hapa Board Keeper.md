---
title: Hapa Board Keeper
type: flow-explainer
status: active
created: 2026-05-31
source: $HAPA_HOME/.codex/skills/hapa-board-keeper
tags:
  - operations
  - quest-keeper
  - overwatch
  - kanban
  - board-refresh
  - codex
related:
  - "[[Skills/Hapa Board Keeper]]"
  - "[[Operations/Flow Explainers/Overwatch Multi-Agent Kanban Orchestration]]"
  - "[[Operations/Hapa Protocol Standards]]"
---

# Hapa Board Keeper

## Objective

Keep the Hapa-wide Kanban memory current enough that humans and agents can discuss the same source-grounded work state.

The flow refreshes Quest Keeper, audits every Hapa app/node for an Overwatch Kanban board, fills boards from local docs, and reports the consolidated state back through the dashboard and audit artifacts.

## Participating Nodes

- `Human`: asks for refresh, reviews priorities, and decides whether to act on generated backlog.
- `Codex`: invokes `$hapa-board-keeper` and runs the local refresh runner.
- `hapa-quest-keeper`: owns inventory, rollups, board coverage audit, and docs enrichment.
- `hapa-overwatch-kanban`: owns append-only project configs and event logs.
- `Hapa app/node roots`: own source truth, README, AGENTS.md, manifests, tests, and runtime docs.
- `Hapa Worldbuilding Wiki`: owns reusable protocol memory.

## Route Script

1. `Human -> Codex`: Request board refresh, audit, or filling.
2. `Codex -> Skill`: Load `$hapa-board-keeper`.
3. `Skill -> Quest Keeper [CLI]`: Run `refresh_hapa_boards.sh`, or run `npm run refresh:boards` from Quest Keeper.
4. `Quest Keeper -> Node Map [DATA]`: Discover Hapa apps/nodes from `$HAPA_FRONT_DOOR_ROOT/docs/NODE_MAP.md` plus local known roots.
5. `Quest Keeper -> Overwatch Kanban [DATA]`: Create or repair missing board configs, seed logs, and Quest Keeper metadata.
6. `Quest Keeper -> App Docs [DATA]`: Scan local README, AGENTS.md, manifests, package metadata, docs, and protocol files.
7. `Quest Keeper -> Board Logs [DATA]`: Append deterministic source-labeled cards for docs pass, runtime/test audit, roadmap extraction, manifest gaps, and stack parity.
8. `Quest Keeper -> Tests [CLI]`: Run self-tests and desktop smoke.
9. `Quest Keeper -> Human/Agents [UI|API|CLI]`: Expose current rollup at `http://127.0.0.1:8768` and audit artifacts under `artifacts/audit/`.

## Record Rule

- Board event logs are append-only.
- Existing task history is preserved.
- Verified docs/source facts are labeled as local-doc scan truth.
- Missing docs create explicit gap cards instead of inferred feature claims.
- Runtime/test failures or unreachable endpoints should be reported rather than hidden.

## Flow Card

- `verb`: REFRESH
- `type`: Board Operations
- `rank`: Epic
- `grade`: A
- `description`: Audits and fills all Hapa Kanban boards through Quest Keeper and Overwatch event logs.
- `effect`: Gives humans and agents one current work-state surface for done, in-flight, scheduled/intended, and could-do work.
- `risk`: If app docs are stale or missing, generated cards describe protocol gaps rather than final app-specific roadmap truth.

Stats:

- impact: 9
- reliability: 9
- complexity: 5
- cost: 3
- speed: 8
- teaching: 9

## Canonical Command

```bash
$HAPA_HOME/.codex/skills/hapa-board-keeper/scripts/refresh_hapa_boards.sh
```

## Related Artifacts

- `$HAPA_QUEST_KEEPER_ROOT/artifacts/audit/hapa-node-kanban-audit.md`
- `$HAPA_QUEST_KEEPER_ROOT/artifacts/audit/hapa-board-doc-enrichment.md`
- `$HAPA_HOME/.codex/skills/hapa-board-keeper/SKILL.md`
