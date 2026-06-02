---
title: hapa-chat-app
type: repository / proto-node
status: working scaffold
source_path: "$HAPA_FRONT_DOOR_ROOT-chat-app"
license: MIT
license_holder: "Hapa.ai / Calder Wong"
local_url: "http://127.0.0.1:3737"
tags:
  - node
  - chat
  - hermes
  - electron
  - campfire
---

# hapa-chat-app

`hapa-chat-app` is a local Electron chat-room node for Hapa users and Hermes profile agents. It provides multi-room conversation state, file and media sharing, local persistence, Server-Sent Events updates, asset comment threads, and worker lanes for agent visits.

Connection opportunity: this node acts as a [[Nodes/Proposed/Campfire-Ritual-Node|campfire]] surface for Hapa work. Humans and agents can gather around the same room, attach artifacts, comment on shared files, and leave durable context for future review.

Pain signal: Hapa collaboration otherwise fragments across CLI sessions, generated media paths, local folders, and one-off prompts. `hapa-chat-app` reduces that pain by making conversation, assets, visits, and jobs visible in one local room.

## Feature Demo

<video controls preload="metadata" src="../../Assets/Videos/Node Demos/hapa-chat-app-demo.mp4"></video>

## Interfaces

- UI: Electron desktop app via `npm start`.
- Server/API: `npm run server`.
- CLI: `node bin/hapa-chat.js ...`.
- Default local server surface: `http://127.0.0.1:3737` unless `HAPA_CHAT_PORT` overrides it.
- macOS launcher documented in repo README: `$HAPA_DESKTOP_ROOT/Hapa Chat.command`.

## Capabilities Observed

Verified from `$HAPA_FRONT_DOOR_ROOT-chat-app` during the documentation/licensing sweep:

- Package name: `hapa-chat-app`; Electron product name: `Hapa Chat`.
- Multi-room chat with local human and Hermes profile participants.
- Default room: `global-agents` with Local User, Love, Truth, Conviction, and Bruce.
- JSON/filesystem storage by default, with optional SQLite primary storage via `HAPA_CHAT_STORE=sqlite`.
- Read-only SQLite query/search endpoints at `/api/sqlite/query` and schema/status helpers at `/api/sqlite/schema`, `/api/sqlite/status`, and `/api/sqlite/migrate`.
- Drag-and-drop upload in the Electron UI.
- Image and video previews for shared assets.
- Asset comments, visit logs, persisted jobs, progress bars, cancellation endpoints, and worker-pool status.
- Room import/export bundles and SQLite export/import helpers.
- Real Hermes mode invokes `hermes --profile <profile> chat -q <prompt>`; mock mode uses deterministic responses for tests/demos.
- v1.4 test coverage includes pinned-composer UI behavior.

## Inputs and Outputs

Inputs:

- Human messages from UI/API/CLI.
- Hermes profile agent replies and visit prompts.
- Local uploads and generated assets registered by file path.
- Room bundle JSON files.
- SQLite snapshots.

Outputs:

- Persisted room state, participants, messages, logs, visits, jobs, worker status, assets, and asset comments.
- SSE updates from `/api/events`.
- Bundle exports and SQLite exports/snapshots.
- Local asset downloads from `/assets/...`.

## Safety and Trust

No repository-local authentication layer was observed during the sweep. Treat the server as a local trusted-surface tool unless an auth or reverse-proxy boundary is added.

## Licensing and Attribution

Project-level license is MIT under Hapa.ai / Calder Wong. The repo now includes a `LICENSE` file and package metadata uses `"license": "MIT"`.

Bananas attribution option: contributors may opt into Bananas work-contribution tracking for attribution. This is an optional provenance/gratitude scaffold and does not narrow the MIT grant.

Third-party dependencies keep their own licenses and notices.

## Provenance

- Source repository: `$HAPA_FRONT_DOOR_ROOT-chat-app`.
- Documentation sweep task: `t_6359351d`.
- Repo docs updated in this sweep: `README.md`, `CAMPFIRE.md`, `LICENSE`, `package.json`, `package-lock.json`.
- Cheap verification requested: `npm test` plus git status/commit after edits.

## Related Nodes

- [[Nodes/Existing/Hermes]]
- [[Nodes/Existing/hapa-dev-proto]]
- [[Nodes/Proposed/Campfire-Ritual-Node]]
- [[Nodes/Proposed/Roll-The-Tapes-Node]]

<!-- HAPA-NODE-ICON:START -->
## Node Icon

![hapa-chat-app node icon](../../Cards/Node Icon Cards/Media/hapa-chat-app/card.svg)

Icon card: [hapa-chat-app Icon Card](../../Cards/Node Icon Cards/Cards/hapa-chat-app.md)

Icon slug: `hapa-chat-app`
<!-- HAPA-NODE-ICON:END -->
