---
title: Overwatch Agent Identity and Task Protocol
type: operations-protocol
status: draft
source: $HAPA_OVERWATCH_ROOT
tags:
  - agents
  - identity
  - tasks
---

# Overwatch Agent Identity and Task Protocol

Overwatch contains an emerging agent operating system: agents have profiles, overlays, claims, tasks, validation responsibilities, and eventually loadable profiles via API.

## Profiles and overlays

A profile is a stable, reusable skill bundle. An overlay scopes that bundle to a project/repo. A session identity is the temporary “who I am right now” declaration for a task.

Recommended composition order:

1. Overwatch invariants.
2. One primary expert profile.
3. Zero or more project overlays.
4. Task brief and definition of done.

## Conflict resolution

- Constraints always win.
- Overlays can narrow scope.
- Prefer the profile with explicit validation steps, closer domain relevance, and newer update date.

## Task Inbox

`TASK_INBOX.md` is the canonical cross-agent handoff queue. Its protocol is a 2-minute loop:

- Pick one open task.
- Mark it claimed with agent ID and timebox.
- Create repo-local claim note before touching hot files.
- Complete with pass/fail validation signals.

## Multi-agent Kanban orchestration

For project slices that need multiple simultaneous Codex threads, use [[Operations/Flow Explainers/Overwatch Multi-Agent Kanban Orchestration]].

Default avatar grammar:

- Blue: source truth, data contracts, repo facts, manifests, provenance.
- Red: build surface, Unity/web scene, visual system, runtime integration.
- Green: interaction, demo loop, phone/controller readiness, QA path.
- Overwatch: card tracking, append-only comms, blocker recording, reconciliation, integration smoke.

The Kanban board is a projection from append-only events. Agents may move cards only when they can name the verification evidence or honestly record the missing piece. Overwatch periodically reconciles the board against live source files, endpoints, tests, and generated artifacts.

## Active agent names observed

- Overwatch / Cascade
- CASCADE
- Blue.null, seen as a claimant on Gravity UI Phase 6 task
- TEMP agents for one-off sessions

## Wiki implications

The identity protocol should feed:

- [[Names/Index of Names|Names]]
- [[Systems/Phamiliars Field Guide]]
- [[Capabilities/Index|Capabilities]]
- [[Operations/Blue Architect Operating Pattern]]
- [[Operations/Flow Explainers/Overwatch Multi-Agent Kanban Orchestration]]
- future Profile API routes in [[Nodes/Existing/hapa-telemetry-node|hapa-telemetry-node]]

## Source anchors

- `$HAPA_OVERWATCH_ROOT/ecosystem/IDENTITY_SKILLS_INHERITANCE_PROTOCOL.md`
- `$HAPA_OVERWATCH_ROOT/agents/`
- `$HAPA_OVERWATCH_ROOT/ecosystem/TASK_INBOX.md`
