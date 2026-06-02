---
title: Overwatch Development Protocols and Standards
type: operations-protocol
status: draft
source: $HAPA_OVERWATCH_ROOT
tags:
  - development
  - standards
  - protocols
---

# Overwatch Development Protocols and Standards

This page consolidates the process, protocols, and standards currently encoded in `.Overwatch`.

## Development standard

Overwatch’s standard is not “ship features fast”; it is “make local-first node work reproducible, source-linked, and safe for the next agent.” Work is expected to produce code or docs plus validation evidence.

## Non-negotiable engineering order

1. Integrity: stop and fix crashes, corruption, and incorrect truth.
2. Flow: long jobs need visible progress and no jank traps.
3. Form: small files, clear modules/hooks, reduced collision surfaces.
4. Decoration: polish only after the previous three hold.

## Primary-source validation

Agents are told to validate from primary sources:

- code
- live endpoints
- logs
- official or pinned docs

This is the core anti-hallucination rule for development. It is especially important around model IDs, endpoint shape, auth, and request/response contracts.

## Auth and security standard

The default posture is local-first and loopback-first:

- Bind dev services to `127.0.0.1` unless intentionally serving LAN.
- Treat bearer tokens as passwords.
- Keep `/health` public when useful, but protect `/capabilities` and `/v1/*` unless a node explicitly documents otherwise.
- Prefer LAN/VPN/SSH tunnel over public exposure.
- Never put API keys or secrets in frontends.

## Check-in bundle standard

Significant progress should produce:

1. Dated check-in note at `.Overwatch/CHECK_IN_YYYY-MM-DD_<TOPIC>.md`.
2. Officer’s Briefing section.
3. Test cards when applicable.
4. Validation story.
5. Comms ping for cross-repo impact.
6. Task Inbox ping for handoffs.
7. Lore record in Hapa Lore Node.

## Test card standard

Every test card should map to a runnable test case and include:

- stable ID
- short memorable name
- concepts it teaches
- invariant protected
- minimum run
- stretch run
- pass signals
- references

The key rule: if an agent cannot run it unattended, the operator probably cannot either.

## Protocol documents found

- `CHECK_IN_2026-01-03_BRIEFING_PROTOCOL.md` — Check In — 2026-01-03 — Briefing Protocol Standardization (Officer’s Briefings + Test Cards)
- `.overMind` — .overMind
- `README.md` — Overwatch — Hapa.ai Node Ecosystem Knowledgebase
- `ecosystem/TRI_SURFACE_UI_DELIVERY_PROTOCOL.md` — Tri-Surface UI Delivery Protocol — Capsule + Telemetry Command Center + Hapa AG
- `ecosystem/HAPA_NODE_APP_STANDARDS.md` — Hapa Node App Standards — human/AI docs, UI/API/CLI parity, and required UI README/Markdown viewer
- `ecosystem/ENVIRONMENT_SPOT_CHECK_PROTOCOL.md` — Environment Spot Check Protocol — Preflight before build/test (anti-hang)
- `ecosystem/HUMAN_PILOT_QUOTES_PROTOCOL.md` — Protocol — Quotes from the Human Pilot (HPQ)
- `ecosystem/ARTIFACT_VAULT_PROTOCOL.md` — Artifact Vault Protocol — /hapa_artifacts (owner-namespaced, not in Git)
- `ecosystem/CHECK_IN_PROTOCOL.md` — Check-In Protocol — Required tracking metadata (prevent drift)
- `ecosystem/GIT_UMBRELLA_PROTOCOL.md` — Git Umbrella Protocol — .Overwatch as umbrella superproject (submodules)
- `ecosystem/COMMS_PROTOCOL__CYMATICA_SURFACES_TO_PARITY.md` — Comms Protocol — Cymatica Surfaces → Parity (multi-agent)
- `ecosystem/GRAVITY_UI_PROTOCOL.md` — GRAVITY UI PROTOCOL (Hapa Node Ecosystem)
- `ecosystem/BRIEFING_PROTOCOL.md` — Protocol — Officer’s Briefing + Test Card Deck (standard)
- `ecosystem/LORE_PROTOCOL.md` — Protocol — Hapa Lore and Canon (LORE)
- `ecosystem/IDENTITY_SKILLS_INHERITANCE_PROTOCOL.md` — Identity/Skills Inheritance Protocol — Agent Profiles
- `protocols/TELEMETRY_PHASE_2_PLAN.md` — Telemetry Node Phase 2 Enhancement Plan
- `protocols/TELEMETRY_PROTOCOL.md` — Hapa Telemetry Node Protocol v1.0
- `protocols/NODE_REGISTRY_PROTOCOL.md` — Node Registry Protocol
- `reference/HAPA_MLX_SELF_TEST_PROTOCOL.md` — Hapa Media Node — Self-Test Protocol (Hub/Node/CLI/UI)
- `reference/HAPA_AG_COMMS_PROTOCOL.md` — Multi-Agent Collaboration Protocol
- `reference/HAPA_MLX_PROTOCOLS_SUMMARY.md` — Protocols Summary (Hapa AG-aligned)

## Connection to existing wiki logic

This process is the operating counterpart of [[Systems/Taxonomy v2]] and [[Capabilities/Capability Node Matrix v1]]. Capabilities should not be marked complete until they pass Overwatch-style source-linked validation.

## Source anchors

- `$HAPA_OVERWATCH_ROOT/.overMind`
- `$HAPA_OVERWATCH_ROOT/ecosystem/BRIEFING_PROTOCOL.md`
- `$HAPA_OVERWATCH_ROOT/ecosystem/TEST_CARD_DECK.md`
- `$HAPA_OVERWATCH_ROOT/ecosystem/ENVIRONMENT_SPOT_CHECK_PROTOCOL.md`
- `$HAPA_OVERWATCH_ROOT/ecosystem/ARTIFACT_VAULT_PROTOCOL.md`
