---
title: Hermes Desktop Node
node: Hermes local checkout
repo_path: $HAPA_DESKTOP_ROOT/Hermes
repo_display_name: Hermes local checkout
kind: desktop-operator-console
status: documented
updated: 2026-05-21T22:24:33Z
provenance:
  - $HAPA_DESKTOP_ROOT/Hermes/README.md
  - $HAPA_DESKTOP_ROOT/Hermes/package.json
  - $HAPA_DESKTOP_ROOT/Hermes/src/main/hermes.ts
  - $HAPA_DESKTOP_ROOT/Hermes/src/main/config.ts
  - $HAPA_DESKTOP_ROOT/Hermes/CAMPFIRE.md
license: MIT under Hapa.ai / Calder Wong
---

# Hermes Desktop Node

[[Repository State Matrix]] entry: Hermes at `$HAPA_DESKTOP_ROOT/Hermes`.

## Claim

Hermes Desktop is the local Hapa operator-console node for installing, configuring, and chatting with [[Hermes Agent]] profiles through a desktop UI.

## Verified from repo

- Path: `$HAPA_DESKTOP_ROOT/Hermes`.
- Package: `hermes-desktop` version `0.4.3`.
- Stack: Electron, React, TypeScript, Vite/electron-vite, Tailwind CSS, better-sqlite3, i18next, Vitest.
- Primary run/check commands: `npm run dev`, `npm run test`, `npm run lint`, `npm run typecheck`, `npm run build`.
- Local Hermes home defaults to `~/.hermes`; profile directories live under `~/.hermes/profiles/`.
- Local API endpoint is `http://127.0.0.1:8642`; remote mode uses a configured remote URL plus optional bearer API key; SSH mode can forward remote API access to loopback.
- The repo now has a local `CAMPFIRE.md` note documenting Hapa role, I/O, ports/auth, license, and next smoke test.

## Inferred Hapa role

This is a human-facing control surface for Hapa.ai work, not the canonical lore store. It can operate as a launch/configuration layer for Hapa-aligned Hermes profiles that work with [[Phamiliars]], [[Names]], [[Cards]], [[Hapa Protocol]], and related repository nodes when those tools and skills are configured.

## Data map

Inputs:

- Provider and model configuration.
- API credentials stored through Hermes config/env mechanisms.
- Local, remote, or SSH connection settings.
- Chat prompts, session selections, profile selections, tool/skill/memory choices, schedules, and gateway settings.

Outputs:

- Hermes config and env files under `~/.hermes`.
- Desktop state such as `~/.hermes/desktop.json`.
- Chat streams, token usage, tool progress, logs, debug dumps, and Electron build artifacts.

## Licensing / Bananas

Project-level licensing was documented as MIT under Hapa.ai / Calder Wong. Contributors may opt into Bananas work-contribution tracking for attribution; Bananas is optional and does not change the MIT license grant. Third-party package licenses remain separately governed by their respective packages.

## What changed in the docs sweep

- Added Hapa node context to `README.md`.
- Added repository data-input/output and ports/auth notes to `README.md`.
- Added Bananas attribution option and project-level license note to `README.md`.
- Updated `LICENSE` copyright line to Hapa.ai / Calder Wong.
- Added repository-local `CAMPFIRE.md`.
- Created this wiki note with provenance back to the local repo.

## Next sharpening test

Run `npm run dev` and perform an interactive local-mode smoke check against a configured Hermes Agent profile. The documentation should not be read as proof that a Hermes API server is currently running.
