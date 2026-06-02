---
title: Hermes
type: agent platform / tooling
status: implemented / actively scaffolded
source_path: "$HAPA_DESKTOP_ROOT/Hermes"
scanned_at: 2026-05-18T19:13:42
tags: [agent, name, memory, node, registry, keys, tasks, vision, union, thor]
---

# Hermes

## Feature Demo

<video controls preload="metadata" src="../../Assets/Videos/Node Demos/hermes-demo.mp4"></video>

## Node Classification

- Type: agent platform / tooling
- Status: implemented / actively scaffolded
- Source path: `$HAPA_DESKTOP_ROOT/Hermes`
- Markers: package.json, README.md, README.MD
- Code files counted: 446
- Markdown docs sampled: 11

## Purpose / Reasoning

<a href="https://hermes-agent.nousresearch.com/docs/"><img src="https://img.shields.io/badge/Docs-hermes--agent.nousresearch.com-FFD700?style=for-the-badge" alt="Documentation"></a> <a href="https://t.me/hermes_agent_desktop"><img src="https://img.shields.io/badge/Telegram-2CA5E0?style=for-the-badge&logo=telegram&logoColor=white" alt="Telegram"></a>

This node belongs in the Hapa wiki as a distinct capability surface: it either implements a Hapa service, records design/lore for a future service, or provides supporting tooling/infrastructure for the broader local-first Hapa ecosystem.

## Capabilities Observed

- <a href="https://hermes-agent.nousresearch.com/docs/"><img src="https://img.shields.io/badge/Docs-hermes--agent.nousresearch.com-FFD700?style=for-the-badge" alt="Documentation"></a>
- <a href="https://t.me/hermes_agent_desktop"><img src="https://img.shields.io/badge/Telegram-2CA5E0?style=for-the-badge&logo=telegram&logoColor=white" alt="Telegram"></a>
- Hermes Desktop is a native desktop app for installing, configuring, and chatting with [Hermes Agent](https://github.com/NousResearch/hermes-agent) — a self-improving AI assistant with tool use, multi-platform messaging, and a closed learning loop.
- - **Guided first-run install** for Hermes Agent with progress tracking and dependency resolution
- - **14 toolsets** — web, browser, terminal, file, code execution, vision, image gen, TTS, skills, memory, session search, clarify, delegation, MoA, and task planning
- - **Memory system** — view/edit memory entries, user profile memory, capacity tracking, and discoverable memory providers (Honcho, Hindsight, Mem0, RetainDB, Supermemory, ByteRover)
- - **Persona editor** — edit and reset your agent's SOUL.md personality
- - **Scheduled tasks** — cron job builder (minutes, hourly, daily, weekly, custom cron) with 15 delivery targets
- - **Log viewer** — view gateway and agent logs directly from the Settings screen
- 5. Saves provider config and API keys through Hermes config files.

## Lore / History Signals

- Instead of managing the CLI by hand, the app walks through install, provider setup, and day-to-day usage in one place. It uses the official Hermes install script, stores Hermes in `~/.hermes`, and gives you a GUI for chat, sessions, profiles, memory, skills, t
- - **22 slash commands** — `/new`, `/clear`, `/fast`, `/web`, `/image`, `/browse`, `/code`, `/shell`, `/usage`, `/help`, `/tools`, `/skills`, `/model`, `/memory`, `/persona`, `/version`, `/compact`, `/compress`, `/undo`, `/retry`, `/debug`, `/status`, and more
- - **14 toolsets** — web, browser, terminal, file, code execution, vision, image gen, TTS, skills, memory, session search, clarify, delegation, MoA, and task planning
- - **Memory system** — view/edit memory entries, user profile memory, capacity tracking, and discoverable memory providers (Honcho, Hindsight, Mem0, RetainDB, Supermemory, ByteRover)
- | **Memory** | View/edit memory entries, user profile, and configure memory providers |
- > **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.
- **Architecture:** Two new jobs added to `.github/workflows/release.yml` (Windows build + winget manifest generator), one existing job extended (Linux gets rpm), one job gated on a new `dry_run` input. Winget manifests are filled from YAML templates by a tested
- - Automated PR submission to `microsoft/winget-pkgs` (would require a GitHub PAT in upstream secrets, which the PR author does not control).

## Subnodes / Internal Surfaces

- [[Nodes/Existing/Hermes#docs|docs]] — 2 md, 0 code files
- [[Nodes/Existing/Hermes#out|out]] — 0 md, 199 code files
- [[Nodes/Existing/Hermes#scripts|scripts]] — 0 md, 2 code files
- [[Nodes/Existing/Hermes#src|src]] — 0 md, 211 code files
- [[Nodes/Existing/Hermes#tests|tests]] — 0 md, 19 code files

## Documentation Anchors

- README.md (13926 chars). Headings: Languages, Install, Windows (winget), Fedora (RPM), Preview
- README.zh-CN.md (2635 chars). Headings: Hermes Desktop, 语言, 安装, 功能包含, 工作方式
- docs/superpowers/plans/2026-04-30-windows-winget-fedora-rpm-release.md (38227 chars). Headings: Windows (winget) and Fedora (RPM) Release Implementation Plan, Pre-flight: confirm starting state, Task 0: Confirm we're on the right branch with a clean tree, Phase 1: electron-builder configuration, Task 1: Add RPM target and Linux packaging metadata to electron-builder.yml
- docs/superpowers/specs/2026-04-30-windows-winget-fedora-rpm-release-design.md (15296 chars). Headings: Windows (winget) and Fedora (RPM) release automation, Goal, Non-goals, Architecture, Triggers
- .agents/skills/electron-pro/SKILL.md (4532 chars). Headings: Electron Desktop Developer, Purpose, When to Use, 2. Decision Framework, Architecture Selection
- .agents/skills/hermes-agent/SKILL.md (74284 chars). Headings: Hermes Agent - Complete Project Guide (A-Z), Table of Contents, 1. Project Overview, 2. Key Features Summary, 3. Installation & Getting Started
- .claude/skills/hermes-agent/SKILL.md (74284 chars). Headings: Hermes Agent - Complete Project Guide (A-Z), Table of Contents, 1. Project Overview, 2. Key Features Summary, 3. Installation & Getting Started
- .agents/skills/typescript-expert/SKILL.md (14445 chars). Headings: TypeScript Expert, When invoked:, Advanced Type System Expertise, Type-Level Programming Patterns, Performance Optimization Strategies
- .agents/skills/typescript-expert/references/typescript-cheatsheet.md (7404 chars). Headings: TypeScript Cheatsheet, Type Basics, Type Aliases & Interfaces, Generics, Utility Types
- CONTRIBUTING.md (3103 chars). Headings: Contributing to Hermes Desktop, Languages, Getting Started, Making Changes, Submitting a Pull Request
- CONTRIBUTING.zh-CN.md (1589 chars). Headings: 为 Hermes Desktop 做贡献, 语言, 快速开始, 修改代码, 提交 Pull Request

## Wiki Links

- [[Systems/Phamiliars Field Guide|Phamiliars Field Guide]]
- [[Development/Development Tasks Feature States and Gaps|Development Tasks]]

## Notes for Future Expansion

- Promote stable contracts, endpoints, schemas, and runtime ports into a formal node spec.
- Split mythopoetic lore from implementation facts when a page starts mixing both.
- Add relations to Cards, Phamiliars, Names, and Tasks once this node produces or consumes them.

<!-- NODE_CONTEXT_EXPANSION_V2 -->
## Context Expansion v2

- Inferred node layer: Unsorted / bridge node
- Primary wiki role: bridge implementation evidence, lore rationale, and app-facing retrieval into one navigable node profile.
- Card evidence hits: 0 Hapa Dev Proto cards matched by node/topic keywords.

### Why this node matters

This node should be read in three simultaneous registers:

1. Product capability: what the repository or proposed component can do for Hapa users and agents.
2. Protocol logic: what problem-solution loop it stabilizes inside the Hapa operating system.
3. Lore/canon surface: what symbolic role it plays in the worldbuilding layer, so Phamiliars and future app interfaces have a memorable reason to exist.

### App/navigation hooks

- Stable page slug: `Nodes/Existing/Hermes`
- Suggested node key: `hermes`
- Link this node from related Cards when a card captures operating wisdom, test-run history, or retrieval instructions.


### Useful outgoing links

- [[Cards/Hapa Dev Proto Cards/Operational Synthesis|Card-forge operational synthesis]]
- [[Development/Development Tasks Feature States and Gaps|Feature states and gaps]]
- [[Systems/Mechanics Glossary|Mechanics Glossary]]
- [[Canon/Living Canon Map|Living Canon Map]]

<!-- NODE_CAPABILITY_PROFILES -->
## Capability Profiles

- [[Capabilities/By Node/hermes/developer-workbench-agent-comms|Developer Workbench / Agent Comms]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.
- [[Capabilities/By Node/hermes/agents-phamiliars|Agents / Phamiliars]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.
- [[Capabilities/By Node/hermes/tasks-coordination|Tasks / Coordination]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.

See also: [[Capabilities/Index|Capabilities Index]].

<!-- HAPA-NODE-ICON:START -->
## Node Icon

![Hermes node icon](../../Cards/Node Icon Cards/Media/hermes/card.svg)

Icon card: [Hermes Icon Card](../../Cards/Node Icon Cards/Cards/hermes.md)

Icon slug: `hermes`
<!-- HAPA-NODE-ICON:END -->
