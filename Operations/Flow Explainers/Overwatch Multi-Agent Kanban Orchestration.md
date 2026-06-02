---
title: Overwatch Multi-Agent Kanban Orchestration
type: flow-explainer
status: active
created: 2026-05-29
source: $HAPA_OVERWATCH_KANBAN_ROOT
tags:
  - operations
  - agents
  - overwatch
  - kanban
  - protocol
  - codex
  - unity
related:
  - "[[Operations/Flow Explainers/Hapa Board Keeper]]"
  - "[[Operations/Hapa Protocol Standards]]"
  - "[[Operations/Overwatch Agent Identity and Task Protocol]]"
  - "[[Operations/Overwatch Development Protocols and Standards]]"
  - "[[Skills/Hapa Board Keeper]]"
  - "[[Skills/Overwatch Multi-Agent Kanban Orchestration]]"
---

# Overwatch Multi-Agent Kanban Orchestration

## Objective

Coordinate multiple Codex agent threads toward one Hapa MVP by assigning each avatar a scoped lane, tracking work on an append-only Kanban board, and using Overwatch as the integration watcher that records truth, blockers, and handoffs.

The first applied example was the Hapa Black Horizon Unity MVP, where:

- Blue handled node truth, repo metrics, and the fleet manifest.
- Red handled Unity scene, ship visuals, orbit staging, and scene validation.
- Green handled interaction, phone-ready controls, and the Telemetry Patrol demo path.
- Overwatch reconciled the board, verified claims, appended checkpoint events, and consolidated next steps.

## Participating Nodes

- `Human`: sets priority, approves direction, and reviews the playable result.
- `Codex CLI`: runs scoped Blue, Red, and Green agent threads.
- `hapa-overwatch-kanban`: append-only Kanban, project communications, telemetry, and smoke surface.
- `hapa-space`: Unity project consuming generated repo-to-ship data.
- `hapa-fleet-compiler`: deterministic repo-to-ship manifest compiler.
- `$HAPA_FRONT_DOOR_ROOT`: front-door protocol registry, process-flow cards, and generated sidecars.
- `Hapa Worldbuilding Wiki`: canonical protocol explanation and agent-readable operating memory.
- `Hapa Second Brain`: retrieval/enrichment layer that should surface this orchestration pattern for future Hapa projects.

## Route Script

1. `Human -> Overwatch [UI]`: The project owner names the shared MVP objective and asks for avatar-scoped Codex work.
2. `Overwatch -> Kanban Event Log [DATA]`: Overwatch creates or updates cards for Blue, Red, Green, and integration smoke using append-only events.
3. `Overwatch -> Codex CLI [CLI]`: Overwatch issues distinct prompts for each avatar, including owned paths, verification gates, and writeback instructions.
4. `Blue -> Fleet Manifest [DATA]`: Blue scans live Hapa repo/node facts and writes deterministic manifest, metrics, schema, and compiler report artifacts.
5. `Red -> Unity Scene [DATA|UI]`: Red consumes the manifest, creates the Unity scene, spawns orbiting ships, and validates scene references.
6. `Green -> Interaction Layer [DATA|UI]`: Green wires semantic commands, focus, card panels, and safe duty-card hooks for phone-ready control.
7. `Agents -> Overwatch Kanban [CLI|API]`: Each agent appends progress, blockers, moves, and handoff notes to the shared event log.
8. `Overwatch -> Verification Gates [CLI|API]`: Overwatch checks compiler output, Unity compile state, scene validation, runtime review, and smoke results.
9. `Overwatch -> Wiki/Second Brain/Protocol Registry [DATA]`: Once the orchestration pattern proves useful, Overwatch registers it as a reusable Hapa protocol.

## Blue Architect Explanation

This protocol makes multi-agent work less like parallel chat and more like a fleet action. Each avatar gets a clear role, a bounded operating area, and a task card with acceptance criteria. The important part is not the color names. The important part is that agent identity, file ownership, verification, and handoff evidence become explicit before the work begins.

The Kanban board is a projection, not the truth. Truth lives in the append-only event log plus the owning source repos. That lets Overwatch reconcile mismatches: if Blue produced a manifest but the board still says Ready, Overwatch can inspect the real files, verify the command, move the card, and record exactly why. This keeps the board from becoming theater.

The pattern is reusable across Hapa projects. Blue, Red, and Green can be renamed or reskinned, but every future run should preserve the same shape: scoped avatars, owned paths, append-only coordination, source-truth hierarchy, verification gates, and a final checkpoint that names what is verified, inferred, blocked, or next.

For Hapa app builds, the board is now required setup rather than a late rescue artifact. Each app should create a project config and seed log in `hapa-overwatch-kanban`, then register that project in the app's `AGENTS.md` and manifest so all agents know where to write progress, blockers, handoffs, and proof.

For routine board refreshes, use `$hapa-board-keeper`. It runs Quest Keeper's coverage audit, fills boards from local docs, verifies the dashboard/test surface, and writes a current audit report without rewriting existing event history.

## Flow Card

- `verb`: ORCHESTRATE
- `type`: Multi-Agent Operations
- `rank`: Legendary
- `grade`: A
- `description`: Coordinates multiple Codex avatar threads toward one Hapa objective through append-only Kanban, scoped prompts, verification gates, and Overwatch reconciliation.
- `effect`: Allows Hapa to run Blue/Red/Green-style parallel work without losing provenance, blockers, or integration truth.
- `risk`: If agents do not append progress or Overwatch fails to verify claims against live files/endpoints, the board can drift from reality.

Stats:

- impact: 10
- reliability: 8
- complexity: 7
- cost: 4
- speed: 8
- teaching: 10

## Record Rule

- `hapa-overwatch-kanban` owns coordination facts through append-only events.
- Each owning repo owns implementation truth.
- Unity owns scene/runtime truth for game work.
- The wiki owns canonical protocol language after review.
- `$HAPA_FRONT_DOOR_ROOT/site/generated/protocol-flows` owns Node Space sidecars.
- Second Brain owns retrieval, skill evidence, and future redeployment memory.

## Failure Modes

- Board drift: source files changed, but cards were not moved.
- False completion: a card was marked done without a verification event.
- Path collision: agents edited each other's owned files.
- Silent blocker: an agent stalled without appending a block reason.
- Lore inflation: inferred design language was promoted as verified runtime behavior.

## First Application

Project: Hapa Black Horizon MVP.

Verified during registration:

- Overwatch Kanban app existed with UI/API/CLI/DATA surfaces.
- Blue generated a 10-node repo-to-ship manifest and metrics snapshot.
- Blue data was synced into `$HAPA_SPACE_ROOT/Assets/HapaBlackHorizon/Data/Generated`.
- Red created the Unity scene/runtime scripts/material treatments and scene validation passed with zero missing references.
- Green remained the next active lane for semantic input, focus camera, card socket, and Telemetry Patrol.

## Future Usage

Use this protocol whenever a Hapa effort needs two or more agents working in parallel toward one shared artifact, especially when:

- work crosses repo, Unity, wiki, and protocol boundaries;
- each agent needs a stable role and path ownership;
- progress needs to be visible to the human operator;
- proof must survive context resets;
- the result should become a replayable Node Space or game-board action later.
