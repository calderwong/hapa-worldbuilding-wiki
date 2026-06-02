---
title: "Overwatch Multi-Agent Kanban Orchestration"
type: hapa-skill-evidence
status: active
skill_id: "hapa-skill:overwatch-multi-agent-kanban-orchestration"
retrieval_id: "hapa:skill-evidence:overwatch-multi-agent-kanban-orchestration"
tags: [skill, evidence, overwatch, kanban, codex, agent-orchestration, protocol, hapa]
topics: [multi-agent-coordination, append-only-logs, codex-cli, unity-mvp, project-management]
updated: "2026-05-29T00:00:00Z"
---

# Overwatch Multi-Agent Kanban Orchestration

## Definition

Overwatch Multi-Agent Kanban Orchestration is the capability to coordinate multiple Codex avatar threads toward one Hapa objective using scoped prompts, owned paths, append-only Kanban events, communications, telemetry, and verification gates.

## First Evidence

The first full application coordinated Blue, Red, Green, and Overwatch toward the Hapa Black Horizon Unity MVP:

- Blue compiled Hapa node/repo state into a 10-node ship manifest.
- Red built the Unity Black Horizon fleet scene and visual treatments.
- Green was assigned the interaction and Telemetry Patrol lane.
- Overwatch reconciled stale board state against actual files, verified compiler/Unity status, and recorded next steps back into the board.

## Source Artifacts

| Artifact | Role |
|---|---|
| `$HAPA_OVERWATCH_KANBAN_ROOT` | Reusable append-only Kanban app. |
| `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/HAPA_MVP_EXECUTION_PLAN_BLUE_RED_GREEN.md` | Initial Blue/Red/Green execution split. |
| `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/HAPA_BLACK_HORIZON_MVP_NEXT_STEPS.md` | Consolidated next-step checkpoint after board reconciliation. |
| `$HAPA_WIKI_ROOT/Operations/Flow Explainers/Overwatch Multi-Agent Kanban Orchestration.md` | Canonical flow explainer. |
| `$HAPA_FRONT_DOOR_ROOT/site/generated/protocol-flows/overwatch-multi-agent-kanban-orchestration.json` | Node Space protocol sidecar. |

## Operating Pattern

1. Name one shared objective.
2. Split work into avatar lanes with owned paths.
3. Create Kanban cards with acceptance checks.
4. Run Codex CLI threads with prompt-level writeback instructions.
5. Require all agents to append progress, blockers, handoffs, and verification notes.
6. Have Overwatch periodically reconcile board state against live files and endpoints.
7. Promote proven orchestration patterns into wiki, Second Brain, process cards, and protocol sidecars.

## App Build Registration Rule

Every Hapa app build should get an Overwatch Kanban project before implementation spreads across agents. Register the board in the owning app's `AGENTS.md`, seed the initial backlog, and require agents to write progress, blockers, handoffs, and verification evidence to the event log. Current reusable project examples include `hapa-black-horizon-mvp` for Unity and `qwen-creative-writer-agent` for local MLX agent work.

## Hapa Value

- Makes parallel agent work legible to humans.
- Prevents board drift by checking live source truth.
- Preserves provenance across terminals and context resets.
- Provides a game-ready metaphor: agents as crew, cards as duties, board columns as operational state.
- Can be reused for Unity, web apps, media generation, wiki enrichment, and node repair work.

## Promotion Notes

This skill evidence is active because it produced a working coordination app, protocol docs, generated flow sidecar, and Kanban event history. It should become a full Skill Card after at least three different Hapa projects reuse the pattern.

## Related

- [[Skills/Hapa Board Keeper]]
- [[Operations/Flow Explainers/Hapa Board Keeper]]
- [[Operations/Flow Explainers/Overwatch Multi-Agent Kanban Orchestration]]
- [[Operations/Hapa Protocol Standards]]
- [[Operations/Overwatch Agent Identity and Task Protocol]]
- [[Skills/Second Brain Operating Stack]]
