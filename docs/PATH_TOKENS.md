# Hapa Wiki Path Tokens

The wiki has many provenance links to local Hapa nodes, raw exports, and companion media. Public-facing source docs should use these tokens instead of private absolute workstation paths.

## Core Tokens

| Token | Meaning |
| --- | --- |
| `$HAPA_HOME` | Operator home root. |
| `$HAPA_DESKTOP_ROOT` | Desktop parent containing most local Hapa repos. |
| `$HAPA_CODEX_ROOT` | Codex workspace parent. |
| `$HAPA_SYSTEM_ROOT` | Source/package root for Hapa node code, protocols, manifests, and publication scaffolding. |
| `$HAPA_VAULT_ROOT` | Private companion vault for heavy assets, generated media, DB exports, source exports, relation snapshots, and raw artifacts. |
| `$HAPA_FRONT_DOOR_ROOT` | Main `hapa` front-door repo. |
| `$HAPA_WIKI_ROOT` | This Hapa Worldbuilding Wiki source checkout. |
| `$HAPA_WIKI_VIEWER_ROOT` | Sibling wiki viewer app that renders/indexes this source checkout. |
| `$HAPA_SECOND_BRAIN_ROOT` | Hapa Second Brain source/runtime root. |
| `$HAPA_OVERWATCH_ROOT` | `.Overwatch` operations knowledgebase checkout. |
| `$HAPA_OVERWATCH_KANBAN_ROOT` | Append-only Hapa Overwatch Kanban board root. |
| `$HAPA_QUEST_KEEPER_ROOT` | Hapa Quest Keeper board overview root. |
| `$HAPA_WINDOWS_USERS_ROOT` | Mounted Windows users root, when available. |

## Companion Collections

| Token | Meaning |
| --- | --- |
| `$HAPA_ARTIFACTS_ROOT` | Local artifact export/source root before it is normalized into `$HAPA_VAULT_ROOT`. |
| `$HAPA_AVATAR_ASSETS_ROOT` | Local avatar source media and character-sheet asset root. |
| `$HAPA_AVATAR_DASHBOARD_ROOT` | Local avatar dashboard app/data root. |
| `$HAPA_SKILL_ASSETS_ROOT` | Local generated skill-card image and prompt asset root. |
| `$HAPA_SKILLS_APP_ROOT` | Local Hapa skills app root. |
| `$HAPA_YOUTUBE_LIBRARY_ROOT` | Local YouTube transcript/watch-history/raw library collection. |
| `$HAPA_NOTEBOOKLM_EXPORT_ROOT` | Local NotebookLM/Takeout export collection. |

## Common Node Tokens

| Token | Meaning |
| --- | --- |
| `$HAPA_DEV_PROTO_ROOT` | Hapa Dev Proto / Hapa AG working app. |
| `$HAPA_CATALOG_ROOT` | `.hapaCatalog` source repository. |
| `$HAPA_RED_TEAM_ROOT` | Hapa Red Team source checkout (`hapa-red-team-node`). |
| `$HAPA_RED_TEAM_STATE_ROOT` | Private Hapa Red Team runtime state, evidence, token, and outbox root; never Git source. |
| `$HAPA_MLX_STATION_ROOT` | Apple Silicon media generation station. |
| `$HAPA_SPACE_ROOT` | Hapa Space / Node Space Unity source package. |
| `$HAPA_OPEN_NOTEBOOK_ROOT` | Hapa-cut Open Notebook fork. |
| `$HAPA_TELEMETRY_NODE_ROOT` | Hapa Telemetry Node. |
| `$HAPA_KEYS_NODE_ROOT` | Hapa Keys Node. |
| `$HAPA_LORE_NODE_ROOT` | Hapa Lore Node. |
| `$HAPA_ANVIL_NODE_ROOT` | Hapa Anvil Node. |
| `$HAPA_JANUS_WORLD_NODE_ROOT` | Hapa Janus World Node. |
| `$HAPA_LANCE_NODE_ROOT` | Hapa Lance Node. |
| `$HAPA_LUMINASTEM_STATION_ROOT` | Hapa LuminaStem Station. |
| `$HAPA_SKILLS_APP_ROOT` | Hapa Skills app. |
| `$HAPA_CYMATICA_PROJECT_ROOT` | Cymatica project parent. |

## Rules

- Use tokens in source docs, node pages, manifests, and examples.
- Keep raw media paths, DB paths, generated app-index paths, and personal export paths behind `$HAPA_VAULT_ROOT` or the collection token that will move into it.
- Historical provenance can keep enough detail to recover source lineage, but the Git-facing form should avoid private absolute checkout paths.
- Add a token here before repeating a new stable local root across pages.


## Hapa Emoji Keyboard local prototype — 2026-10-04

| Token | Meaning |
| --- | --- |
| `$HAPA_EMOJI_KEYBOARD_ROOT` | Standalone Hapa Emoji Keyboard source. Initial local mapping: `$HAPA_CODEX_ROOT/2026-10-04/task-5/hapa-emoji-keyboard`. Verify the owning manifest if relocated. |
