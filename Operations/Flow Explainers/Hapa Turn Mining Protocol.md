# Hapa Turn Mining Protocol

## Flow Claim

The Hapa network now treats exported AI conversations as a durable timeline of Calder/CJ's collaboration with models. Each Hapa Turn preserves the source platform and thread while adding objective, taxonomy, neighboring context, attribution, and a generated card prompt.

## Flow

1. Export files land under `$HAPA_ARTIFACTS_ROOT`.
2. The importer reads ChatGPT `conversations-*.json`, NotebookLM `Chat History/*.html`, Gemini Takeout fragments, Antigravity brain trajectories, Windsurf Cascade session metadata, Windsurf native `Download Trajectory` Markdown exports, Hermes base/profile state DBs, Grok Chrome DOM captures, and Codex Desktop rollout JSONL sessions.
3. Raw source files are registered in `ai_chat_sources`.
4. Conversations/notebooks become `ai_chat_threads`.
5. User, assistant, and tool messages become `ai_chat_messages`.
6. A user message plus the following model response becomes an `ai_chat_turns` row.
7. ChatGPT and Antigravity images, files, audio, video, and text payloads become `ai_chat_assets` rows when local export files, attachment metadata, or IDE artifact media are available.
8. Every turn receives previous/next links, objective text, platform/model/thread context, topic labels, knowledge labels, work/decision/reusable-signal fields, Hapa relevance, and asset counts.
9. Every turn scaffolds a `hapa_turn_cards` row with an image-generator prompt.
10. `ai_turn_fts` makes prompts, summaries, taxonomy, and card prompts fast to search.
11. `information_timeline_events` adds `ai_turn_prompted` and `ai_turn_responded` events with `target_type='ai_turn'`.
12. Attribution marks Calder/CJ as prompt creator and response consumer, the AI platform as response creator, and Hapa Second Brain plus `Calder.agents()` as card creators.

## Source Separation

- ChatGPT export JSON is not flattened into NotebookLM HTML.
- NotebookLM chat sessions are ordered by notebook metadata plus message order because per-turn timestamps are absent.
- Gemini is registered from the fragments currently present; if a future Takeout contains full Gemini conversations, agents should add a parser that emits the same message shape.
- Antigravity brain folders are imported as `antigravity` when task/planning/walkthrough artifacts are readable. `task.md` is an objective proxy when the exact user prompt is absent.
- Windsurf Cascade sessions are imported as `windsurf` source inventory from ACP metadata. Native `Download Trajectory` Markdown files in `hapa-artifacts/windsurf-exports` are parsed into exact user/model turns; local `.pb` Cascade payloads are registered separately and marked opaque when no plaintext turn transcript can be decoded.
- Hermes local state databases are imported as `hermes` from the base agent and every profile under `~/.hermes/profiles/*`. The profile label, state DB, and session JSON path stay in metadata so Love/Truth/Conviction and other profile-agent turns remain source-separated without becoming separate platform silos.
- Grok browser conversations are imported as `grok` only from explicit Chrome DOM capture JSON files under `hapa-artifacts/grok-exports`; those captures keep the Grok URL and capture time and mark per-message timestamps as unavailable.
- Hapa Turn Cards are derived artifacts, not raw source truth.

## Query Surfaces

```text
GET /api/turns?q=...&platform=...&turn_type=...
GET /api/turns/sources?platform=...&q=...
GET /api/turns/profile
GET /api/turns/{turn_id}
GET /api/turns/{turn_id}/full
GET /api/turns/{turn_id}/response.txt
GET /api/assets/{asset_id}
GET /api/context?q=...
GET /api/timeline?source_system=ai_chat_history
```

```bash
python3 hapa_second_brain/second_brain.py import-ai-chats
python3 hapa_second_brain/second_brain.py turns --query "Hapa protocol"
python3 hapa_second_brain/second_brain.py turns --query "Hermes profile" --platform hermes
python3 hapa_second_brain/second_brain.py turns --query "Grok" --platform grok
python3 hapa_second_brain/second_brain.py turn-profile
python3 hapa_second_brain/second_brain.py turn-response <turn_id>
python3 hapa_second_brain/second_brain.py turn-assets <turn_id>
python3 hapa_second_brain/second_brain.py timeline --source-system ai_chat_history
```

## Hapa Card Prompt Rule

Each Hapa Turn Card prompt must include source platform, model, turn type, objective, thread context, topic motifs, and the core response insight. The prompt should visualize the turn as an archival operator card, not as a replacement for the raw conversation.

## Agent Contract

When an agent uses a Hapa Turn to make a downstream artifact, it should cite `turn_id`, `thread_id`, `platform`, `model_slug`, `full_response_ref`, and any `asset_id` values it relied on, then register the new artifact through the creation/derivation API so future agents can see what the turn actually produced.
