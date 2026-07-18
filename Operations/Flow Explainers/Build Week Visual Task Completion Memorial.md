---
title: Build Week Visual Task Completion Memorial
type: flow-explainer
status: prototype
created: 2026-07-18
source: hapa-app-tarot-stargate-reference completion memorial policy
tags:
  - build-week
  - codex
  - kanban
  - gpt-image
  - krea-2
  - guild-bank
  - attribution
related:
  - "[[Operations/Flow Explainers/Hapa Board Keeper]]"
  - "[[Operations/Flow Explainers/Hapa Media Generation Queue Protocol]]"
  - "[[Operations/Flow Explainers/Hapa Turn Mining Protocol]]"
---

# Build Week Visual Task Completion Memorial

## Objective

Turn each Codex/agent-completed Build Week task into a replayable Hapa Card memory: implementation evidence plus a GPT Image visual, a paired local Krea 2 Open Quest, and optional human-approved non-monetary Guild contribution credit.

This protocol is project-gated and currently applies to `hapa-app-tarot-stargate-reference`. It does not retroactively change every Hapa board. The visual memorial teaches and celebrates the work, but the task's repository, commits, tests, and runtime evidence remain the implementation source of truth.

## Participating Nodes

- `Human`: sets the sprint rule, reviews the final result, approves local Krea use and any prototype Guild credit.
- `Codex`: performs work, assembles the truth-safe close packet, invokes GPT Image, and writes observed results back.
- `hapa-overwatch-kanban`: owns the append-only task/memorial event log, Done gate, runtime asset custody, and board projection.
- `GPT Image`: produces the primary artistic task memorial through the Codex image surface.
- `Local Krea 2 node`: may fulfill the paired provider-specific Open Quest on the Mac Studio.
- `Hapa Quest Keeper`: audits memorial coverage and Done-gate violations across boards.
- `Tarot Stargate Reference App`: renders the ordered visual history as a 3D execution corridor and links it to the Build Passport.
- `Guild Bank prototype`: records human-approved, explicitly non-monetary local-compute contribution receipts; it is not live financial settlement.
- `Second Brain / Card learning flywheel`: may index reviewed Lessons, Skills, Wisdom, Lore, and Experience derived from the execution history.

## Route Script

1. `Human -> Codex [UI]`: Enable the Build Week visual-close rule and define the attribution, privacy, image, and local-compute boundaries.
2. `Codex -> hapa-overwatch-kanban [CLI|API|DATA]`: Store implementation evidence, closer/harness/model disclosure, canonical visual brief, GPT Image request, and Krea 2 Open Quest atomically.
3. `Codex -> GPT Image [API]`: Generate one wordless artistic representation from the task-specific visual brief.
4. `GPT Image -> hapa-overwatch-kanban [DATA]`: Import the returned image or append an honest failure receipt with request/provider metadata.
5. `hapa-overwatch-kanban -> Board / Hapa Quest Keeper [API|UI]`: Enforce Done, show the image and deterministic credit chrome, and expose memorial coverage/violations.
6. `Krea 2 Open Quest -> Local Krea 2 node [API|CLI]`: Claim the paired prompt and generate a local counterpart on the Mac Studio.
7. `Local Krea 2 node -> hapa-overwatch-kanban / Guild Bank prototype [DATA]`: Attach the verified local asset, record human acceptance, and optionally issue non-monetary contribution credit.
8. `hapa-overwatch-kanban -> Tarot Stargate Reference App / Second Brain [API|DATA]`: Replay the ordered execution corridor and promote only reviewed, evidence-backed learning candidates.

## Beat Explanations

### 1. Human enables the bounded sprint rule

The human chooses a specific board and declares that Codex-completed work should leave a visual memory. The policy names grandfathered cards, exempt maintenance actors, required evidence, display credits, the Build Week epoch, and the non-monetary credit unit.

This is permission to create local task memorials, not permission to publish, spend money, expose secrets, imply OpenAI endorsement, or settle financial value. The policy remains visible in the project config and board event stream.

### 2. Codex stores one truth-safe close packet

Before calling an image model, Codex freezes the real result: task summary, commits/tests/artifacts, closer, harness, runtime-model disclosure, Build Week epoch, and one canonical visual intent. The same event contains a GPT Image request and a Krea-specific Open Quest so the local counterpart cannot be lost.

The language model, harness, and image model remain separate identities. A sprint-declared `GPT-5.6` label does not impersonate an observed runtime identifier, and an unexposed GPT Image model or setting remains explicitly unknown.

### 3. Codex requests the GPT Image memorial

Codex turns the canonical visual intent into a GPT Image prompt optimized for a strong thumbnail and a later 3D Card. The image depicts the task transformation through NeonBlade color, motion, intensity, event-thread, and task-specific motifs.

The art remains wordless. Provider, model, Build Week, and task credits are rendered later as deterministic Card chrome because generated logos and typography are not reliable provenance.

### 4. The provider outcome returns to the task

When an image returns, Overwatch copies it into bounded project runtime storage, hashes the bytes, and appends a stable local asset receipt. The source file path is not published into the event log or committed to Git.

If the call genuinely fails, Codex appends the error code/message, attempt time, provider surface, and retryability instead of inventing an image. This honest outcome can satisfy the provider portion of the Done gate while leaving the failure visibly unresolved and retryable.

### 5. Board and Quest Keeper project the visual close

Overwatch refuses a covered agent's bare move to Done. Once request, implementation evidence, provider outcome, and paired local quest exist, the Card may close and display the GPT image or failure with its exact credit strip and execution receipt.

Quest Keeper independently replays the events. It counts requests, attachments, failures, local quests, fulfillments, credits, and Done-gate violations; an enabled board with a violation is only partially protocol-complete.

### 6. The Mac Studio claims the local quest

The Krea prompt expresses the same canonical visual intent in a form suited to the local Krea 2 pipeline. The local job must show actual queue state and preserve the observed checkpoint, settings, seed, timing, hardware context, prompt digest, and asset digest when available.

The Krea result is an alternate fulfillment, not a replacement for the GPT Image footprint. A fixture, old benchmark, or pre-generated image cannot impersonate an on-demand Build Week run.

### 7. Local evidence can receive bounded credit

After the local asset is attached and verified, a human may accept it for the task memorial. Only then can the Guild Bank prototype record a positive contribution-point receipt naming the recipient, reason, human approver, and evidence.

This receipt values useful local compute and learning provisionally; it is explicitly non-monetary. It creates no currency, compensation, ownership, entitlement, or settlement claim.

### 8. The execution history becomes a teaching environment

The reference app orders memorial Cards by append-only event sequence and places them along a Tarot-derived 3D corridor. A viewer can play, pause, step, filter, inspect proof, compare GPT/Krea layers, and enter the same receipt through the Build Passport.

Repeated decisions and proven techniques may become Skill, Lesson, Wisdom, Lore, or Experience candidates, but publication stays review-gated. The history is valuable because future humans and agents can see not just what exists, but how it came to exist, what failed, what it cost, and what was learned.

## Record Rule

- Owning repositories and runtime tests own implementation truth.
- Overwatch Kanban owns task and completion-memorial event truth.
- Runtime memorial storage owns generated image bytes; Git owns schemas/docs/code, not generated outputs.
- GPT Image and Krea 2 keep separate provider receipts.
- Quest Keeper owns the cross-board audit projection.
- The Build Week app owns the 3D/text playback projection and Build Passport links.
- Human review owns local-result acceptance and any prototype Guild credit decision.
- Second Brain owns reviewed retrieval/learning projections, never silent canon promotion.

## Flow Card

- `verb`: MEMORIALIZE
- `type`: Attributed Execution Memory
- `rank`: Epic
- `grade`: A
- `description`: Convert a verified Build Week task close into a visual, replayable, dual-provider Hapa Card memory.
- `effect`: Makes board execution teachable, inspectable, and reusable while preserving implementation evidence and provider boundaries.
- `risk`: Image spectacle can outrun truth, leak private context, imply endorsement, confuse declared and observed models, or turn prototype contribution points into a financial claim.

Stats:

- impact: 9
- reliability: 8
- complexity: 8
- cost: 6
- speed: 6
- teaching: 10

## Truth Boundaries

- Current state is a prototype board/Quest Keeper protocol and planned Build Week app integration.
- The 3D Execution Memorial Corridor, automated Codex close hook inside the new app, live Krea fulfillment loop, and Guild Bank UI remain board work until their own tasks close with evidence.
- `GPT-5.6 (sprint-declared)` is a display label unless the harness exposes an exact observed runtime identifier.
- GPT Image exact model/settings must remain unknown when the tool does not return them.
- No public submission, endorsement, partnership, currency, or financial value is implied.

