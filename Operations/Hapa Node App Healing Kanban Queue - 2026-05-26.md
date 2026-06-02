---
title: Hapa Node App Healing Kanban Queue - 2026-05-26
type: kanban-run
status: running
board: hapa-node-app-healing
tags: [hapa, node-apps, kanban, documentation, parity, ui, api, cli]
---

# Hapa Node App Healing Kanban Queue - 2026-05-26

Board: `hapa-node-app-healing`

Goal: heal the documentation, AI-agent context, CLI/API/UI parity, and README/Markdown UI gaps found in the 2026-05-26 Hapa node-app audit.

## Task graph

Parent healing tasks:

| Task | Assignee | Target | Gap |
| --- | --- | --- | --- |
| `t_59137dd2` | default | `$HAPA_OPEN_NOTEBOOK_ROOT` | README lacks full Hapa human/agent context |
| `t_4bde75da` | bruce | `$HAPA_FRONT_DOOR_ROOT` | CLI not evident |
| `t_731adb81` | conviction | `$HAPA_FRONT_DOOR_ROOT-spec-scaffold` | API not evident |
| `t_5f5f581d` | truth | `$HAPA_FRONT_DOOR_ROOT-drama` | README / AI-agent operating context thin |
| `t_2f33cfe0` | love | `$HAPA_FRONT_DOOR_ROOT-wiki-growth-agent` | API not evident |
| `t_1fdec1ea` | default | `$HAPA_FRONT_DOOR_ROOT-living-comic` | UI not evident |
| `t_07a38400` | bruce | `$HAPA_FRONT_DOOR_ROOT-production-runs/2026-05-21-huemon-trainer-thor` | Healed 2026-05-26: production-run record exception documented; README/AGENTS/parity docs added; render remains blocked on Hyperframes/LTX tooling |
| `t_ac7f2859` | conviction | `$HAPA_CODEX_ROOT/2026-05-19/thoroughly-review-the-hapa-worldbuilding-wiki/hapa-ltx-node/runtimes/ltx-2-mlx` | Hapa context missing in upstream/Codex runtime |
| `t_c9803e96` | truth | `$HAPA_CODEX_ROOT/2026-05-24/you-are-an-expert-hapa-protocol/hapa-cultivation-duel` | Thin docs / API gap / agent context missing |
| `t_0806e0f6` | love | `$HAPA_CODEX_ROOT` | Codex hapa-dev-proto snapshot exception/context pass |

Fan-in synthesis task:

| Task | Assignee | Parents | Purpose |
| --- | --- | --- | --- |
| `t_69dacfd3` | truth | all healing tasks above | Refresh audit and summarize verified/partial/exception/blocked status |

## Execution status at creation

All 10 healing tasks were dispatched and moved to `running`.
The synthesis task is linked behind all 10 parent tasks and remains `todo` until parents complete.

## Watch commands

```bash
hermes kanban --board hapa-node-app-healing list
hermes kanban --board hapa-node-app-healing stats
hermes kanban --board hapa-node-app-healing watch
hermes kanban --board hapa-node-app-healing show t_59137dd2
hermes kanban --board hapa-node-app-healing log t_59137dd2
```

## Note

Initial dispatch exposed that extra forced skill names were not accepted by the kanban worker CLI. The cards were reclaimed, extra skills were cleared from task metadata, and the queue was relaunched cleanly.

## Healing notes

- `t_59137dd2` / `open-notebook`: Hapa README context, `AGENTS.md`, `docs/FEATURE_PARITY.md`, and a sidebar-linked `/docs` README viewer route were added. `uv run python -m compileall api open_notebook commands` and `npx tsc --noEmit` passed; `npm run build` compiled successfully but failed on pre-existing ESLint errors in unrelated Hapa-cut files, so final status is partial/compile-verified rather than full live compliance.

2026-05-26 update for `t_731adb81`: `$HAPA_FRONT_DOOR_ROOT-spec-scaffold` was determined to be a spec/test scaffold exception rather than an active node app runtime. Repo docs now record that API/UI parity and UI README viewer are not applicable until promotion into a real app; no fake API was added.

2026-05-27 update for `t_ac7f2859`: `$HAPA_CODEX_ROOT/2026-05-19/thoroughly-review-the-hapa-worldbuilding-wiki/hapa-ltx-node/runtimes/ltx-2-mlx` is confirmed as an upstream-adapted MLX runtime/library plus CLI, not an active Hapa node app. Hapa adapter docs now record the exception and wrapper guidance; local Markdown links, CLI help, and `tests/test_release_scripts.py` passed, while broader MLX tests remain environment-blocked because `mlx` is not installed.

## Healing note - t_2f33cfe0

`hapa-wiki-growth-agent` was inspected as a local-first Python agent/CLI, not a Node.js/web node app. The “API not evident” gap is healed by explicit parity exception documentation in repo-local README/AGENTS/FEATURE_PARITY; no fake API/UI was added.
