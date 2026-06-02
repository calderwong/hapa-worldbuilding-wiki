---
title: Hapa Node App Standards
type: operations-protocol
status: active
source: $HAPA_OVERWATCH_ROOT/ecosystem/HAPA_NODE_APP_STANDARDS.md
tags:
  - development
  - node-apps
  - documentation
  - cli
  - api
  - ui
  - markdown-viewer
---

# Hapa Node App Standards

This is the wiki mirror of the active Overwatch standard at `$HAPA_OVERWATCH_ROOT/ecosystem/HAPA_NODE_APP_STANDARDS.md`.

## Core standard

Every Hapa node app should be understandable to a human and an AI-agent from inside the repository and from inside the UI.

Minimum expected state:

- Human-readable `README.md` with purpose, current status, inputs, outputs, interfaces, quickstart, verification, related Hapa nodes, and operating contract.
- AI-agent context through `AGENTS.md` or an equivalent README section with source-of-truth files, safe edit boundaries, known pitfalls, and verification gates.
- Feature parity matrix for API, CLI, and UI.
- Truth-safe statuses: `verified`, `partial`, `scaffold`, `blocked`, `unknown`, `deprecated`.
- Built-in UI documentation reader that renders at least the repo README.

## UI README / Markdown viewer requirement

All active Hapa node app UIs must include a `Docs`, `README`, `Protocol`, or `Help` surface in the primary shell.

The view must:

- render `README.md` at minimum;
- preferably list `docs/API.md`, `docs/CLI.md`, `docs/UI.md`, `docs/FEATURE_PARITY.md`, and protocol files when present;
- show source/provenance for each document;
- provide safe raw/open/copy access where appropriate;
- sanitize Markdown rather than execute arbitrary HTML/scripts;
- show `DOCS UNKNOWN` or `DOCS MISSING` instead of a blank panel when files are unavailable.

## API / CLI / UI parity requirement

Core capabilities should be implemented once in a canonical feature spine and exposed through:

| Surface | Required role |
| --- | --- |
| API | loopback-first endpoints, `/health`, `/capabilities`, `/v1/*`, auth when appropriate |
| CLI | scriptable commands that hit the same feature spine |
| UI | Hapa/Astro/Gravity operator surface with visible truth/status and docs |

A capability should not be called complete unless the README or `docs/FEATURE_PARITY.md` maps:

| Capability | API | CLI | UI | Data source | Auth | Verification | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |

## Verification gates

Before claiming protocol compliance:

1. README/doc coverage check passes.
2. API health/capabilities smoke passes.
3. CLI smoke passes.
4. UI smoke passes.
5. README/Markdown viewer smoke passes.
6. Feature parity matrix has no unmarked missing surfaces.

## Exceptions

- Archive/wiki folders do not need UI/API/CLI parity unless they are packaged as apps.
- Libraries may expose docs through examples/storybook/docs site instead of an app UI, but must be marked as libraries.
- Production run folders may be records rather than active apps, but must say so.
- External forks may be marked as upstream/adapted/not-yet-Hapaized.

## Source anchors

- `$HAPA_OVERWATCH_ROOT/ecosystem/HAPA_NODE_APP_STANDARDS.md`
- `$HAPA_OVERWATCH_ROOT/ecosystem/TRI_SURFACE_UI_DELIVERY_PROTOCOL.md`
- `$HAPA_OVERWATCH_ROOT/protocols/NODE_REGISTRY_PROTOCOL.md`
