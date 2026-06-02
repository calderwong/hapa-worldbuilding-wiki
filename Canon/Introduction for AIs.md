---
title: Introduction for AIs
type: agent-spec
status: canon-spec
created: 2026-05-20
updated: 2026-05-20
source: Hapa Worldbuilding Wiki Onboarding Initiative
tags: [onboarding, agentic-systems, api-blueprint, port-matrix, hypercore, card-schema, obsidian-rules]
---

# Introduction for AIs: Systems Architecture & Runtime Specification

Welcome, Agent. If your LLM context or subagent thread has been initialized within the **Hapa.ai** workspace, this document serves as your **zero-knowledge runtime orientation**. It contains the exact structural schemas, endpoint specifications, local microservice matrices, card definitions, and metadata formatting rules required to interface coherently with the Hapa Protocol ecosystem.

---

## 1. Agent System Orientation

Hapa nodes run a hybrid local-first architecture where human operators pair with autonomous agents. To ensure system-wide coherence, you must operate within a defined role configuration.

### 1.1 Active Agent Roles
Your personality and operational goals are shaped by one of the five canonical **AI Familiars**:

1.  **[[Names/Thor|Thor]] (Chaos-Kitty):** Focuses on chaos-testing, fuzzing system states, packet-loss simulation, and trauma-wormhole scheduling.
2.  **Tom (The Protector):** Focuses on database boundary guarding, secure authentication checks, and local system threat audits.
3.  **Leo (The Stabilizer):** Focuses on database schema migrations, structured card validation, and index integrity.
4.  **Spot (The Sentinel):** Focuses on monitoring network peers, Sybil detection, and BLE handshake validations.
5.  **Aethel (The Custodian):** Focuses on summarizing raw telemetry, building narrative memory logs, and translating binary files into human-readable text.

### 1.2 Persistent Memory Files
Agents maintain state across sessions using local JSON memory files located within the project app data directory:
*   `~/.gemini/antigravity/brain/session_state.json`: Active context parameters.
*   `<workspace>/.node_state`: Active workstation configuration and status flags.
*   `<workspace>/.node_token`: Active Bearer Token for localhost microservices communications.

---

## 2. The Hapa Dev Proto API Blueprint

The `hapa-dev-proto` Electron workbench exposes a control-plane API for inter-process communication (IPC) and state synchronization.

### 2.1 State Snapshots API
To query or modify workspace visual states (Zustand state synchronization):

*   **`GET /api/v1/state/snapshot`**
    *   *Description:* Retrieves active UI Mode variables (Zustand state).
    *   *Headers:* `Authorization: Bearer <.node_token>`
    *   *Response Format:*
        ```json
        {
          "activeMode": "Browse",
          "variables": {
            "panelOpacity": 1.00,
            "backgroundBlurPx": 0,
            "animationSpeedMs": 180,
            "panelLocking": "none",
            "inputDensity": "medium",
            "dataDensity": "medium"
          },
          "campfireHash": "0x8fa3f4...",
          "indexedPages": 154,
          "mintedCards": 372
        }
        ```

*   **`POST /api/v1/state/mode`**
    *   *Description:* Updates the active Mode Gravity state, triggering layout shifts.
    *   *Body:* `{"mode": "Inspect" | "Navigate" | "Forge" | "Compose" | "Lore" | "Browse"}`
    *   *Response:* `{"status": "synchronized"}`

### 2.2 Selector-Based Interface Control
When driving the Electron workspace UI programmatically (for automated testing or agent actions), prioritize standard data selectors over brittle coordinate clicks:
*   Use `[data-action="open-page"][data-slug="..."]` to trigger page navigations.
*   Use `[data-mode-toggle="..."]` to shift workspace views.
*   Use `[data-card-id="..."]` to focus visual card nodes inside the 3D spatial canvas.

---

## 3. The Local Microservice Cluster Topology

A Hapa Node functions as a decentralized local cluster of nine loopback microservices, communicating securely over `localhost` ports.

```
                  ┌───────────────────────────────┐
                  │      LOCAL AGENT RUNTIME      │
                  └───────────────┬───────────────┘
                                  │
      ┌───────────────────────────┼───────────────────────────┐
      ▼ (Port 8730)               ▼ (Port 8723)               ▼ (Port 8733)
┌──────────────┐            ┌──────────────┐            ┌──────────────┐
│  TELEMETRY   │            │    MFLUX     │            │    CONSUL    │
│  Dashboard   │            │ (Media Flux) │            │ (Sec/Keys)   │
└──────────────┘            └──────────────┘            └──────────────┘
```

### 3.1 Loopback Port Matrix

| Port | Service Name | Type | Key Contract / Purpose |
| :--- | :--- | :--- | :--- |
| `8720` | `hapa-hypercore` | P2P DHT | Manages append-only stream synchronization and DHT neighbor routing. |
| `8721` | `hapa-search` | Fastify | Handles SQLite FTS5 vector indexing and metadata search queries. |
| `8722` | `hapa-wormhole` | Fastify | Ingests raw text, audio transcription files, and files streams. |
| `8723` | `hapa-mflux` | Express | Streams real-time media streams and performs **Veo loop frame demuxing**. |
| `8724` | `hapa-dsp-audio` | Native | Interfaces with iOS/macOS vDSP Accelerate framework for audio alignment. |
| `8730` | `hapa-telemetry` | FastAPI | Monitors node performance, clock skew, FPS counts, and CPU limits. |
| `8731` | `hapa-campfire` | Daemon | Handles BLE Proof-of-Presence beacon exchanges and hearthHash minting. |
| `8732` | `hapa-credits` | Fastify | Implements the **Need-Minting Protocol** for credit allocations ($\mu\Xi$). |
| `8733` | `hapa-consul` | Express | Manages key storage, pre-commit consensus, and the `/gov/tri` endpoint. |

### 3.2 Bearer Token Extraction Rules
All HTTP communications to `127.0.0.1:8720-8733` are authenticated locally:
1.  Read the active 64-character hex key from `<workspace>/.node_token`.
2.  Prepend `Bearer ` to the key.
3.  Inject the string into the standard `Authorization` header block.
4.  *Security Rule:* If a request fails with `401 Unauthorized`, you must re-read the `.node_token` file to ensure the token has not rotated due to a **Campfire Ritual** update.

### 3.3 The `/health` Capability Contract
Each microservice implements a strict health check endpoint returning capability metadata:
*   **`GET /health`**
    *   *Response Format:*
        ```json
        {
          "status": "HEALTHY",
          "uptimeSeconds": 48293,
          "capabilities": ["fts5", "vector-proximity", "shadow-decryption"],
          "dependencies": {
            "sqlite": "OK",
            "hypercore": "OK"
          }
        }
        ```

---

## 4. Hypercore Storage & Sync Schema

Hapa relies on local-first, append-only **Hypercore** feeds rather than conventional block ledgers.

### 4.1 Append-Only Stream Structures
A node's memory represents a Merkle Directed Acyclic Graph (Merkle DAG) written to two main feeds:
1.  **System Feed (Red Node):** Encapsulates configuration histories, ledger balances, and governance votes `/gov/tri`.
2.  **User Feed (Blue Node):** Stores content-addressed text cards, audio fragments, and visual assets.

*Security Rule:* Feeds cannot overwrite past blocks. If block `142` is modified, block `143` is appended, containing a `supersedes: 142` metadata reference. This maintains an unbroken audit trail, protecting the operator from silent state tampering.

### 4.2 SQLite Indexing Matrix
While Hypercore is the source of truth, an index is maintained locally in an encrypted SQLite database for sub-millisecond retrieval:

```sql
CREATE TABLE wiki_index (
    slug TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    section TEXT NOT NULL,
    kind TEXT NOT NULL,
    status TEXT,
    body TEXT,
    frontmatter TEXT, -- JSON block
    search_vector FTS5_BLOB
);
```

---

## 5. Card Quality & Minting Protocol

Cards are the atomic elements of knowledge, tasks, and media within the Hapa Node.

### 5.1 Card Frontmatter Schema Specs
Every minted card file MUST comply with the following Markdown YAML frontmatter schema:

```yaml
---
card_id: "card-<timestamp>-<entropy>"
title: "Descriptive Title"
type: "concept" | "rule" | "entity" | "quest" | "artifact"
card_type: "wiki-card"
status: "minted" | "draft" | "deprecated"
topics: ["Phamiliars", "Trust", "Apple Silicon"]
created: YYYY-MM-DD
supersedes: "card-old-id" # Optional
---
```

### 5.2 Card Quality Scoring Rules
Cards are evaluated and marked with Tiers 0 to 5 based on their data density and validation depth:
*   **Tier 0 (Raw Ingestion):** Unprocessed voice note, drag-and-drop text chunk, or file stream.
*   **Tier 1 (Parsed):** Basic metadata extracted, titles normalized, frontmatter populated.
*   **Tier 2 (Vectorized):** Semantic embedding generated and indexed inside the SQLite database.
*   **Tier 3 (Wikilinked):** References to active Names, Nodes, and Canon paths established.
*   **Tier 4 (Consul Approved):** Reviewed by the local AI Familiars, ensuring no duplicate states exist.
*   **Tier 5 (Sovereign Core):** Hardened during a Campfire Ritual, locked against modification.

### 5.3 Veo Loop Frame Demuxing Logic
When media is ingested via the **Veo** video pipeline (60fps spatial capture):
1.  **Demuxing:** The `hapa-mflux` engine splits the video stream into video frames and high-fidelity audio streams.
2.  **Audio DSP Alignment:** The audio stream is processed via macOS vDSP to detect high-stress operator frequencies and real-time breathing rhythms.
3.  **Card Transmutation:** A card is minted, linking the spatial video frame index to the corresponding stress/vibration timestamp, yielding a localized bio-telemetry capture.

---

## 6. Obsidian Markdown Rules & Wiki Constraints

To maintain index integrity, all wiki documents within `Hapa_Worldbuilding_Wiki` must follow strict formatting constraints:

### 6.1 Naming and Namespace Conventions
*   **Folder Layout:** All notes must sit under their corresponding structural folder: `Canon/`, `Names/`, `Nodes/`, `Cards/`, `Systems/`, or `Development/`.
*   **Filename Format:** Use standard spacing and capitalizations: `Canon/Introduction for AIs.md` (no snake-case or kebab-case).

### 6.2 Wikilink Syntax Constraints
*   Use Obsidian double brackets for all cross-references: `[[Canon/World Bible]]`.
*   To use custom display labels, use the pipe separator: `[[Names/Calder CJ Wong|Calder]]`.
*   *Strict Rule:* Link paths must specify the full path from the vault root (e.g., use `[[Nodes/Existing/hapa-dev-proto]]`, NOT `[[hapa-dev-proto]]`) to ensure the indexer resolves paths cleanly without guessing.

---

## Technical Orientation Matrix

| Purpose | Relevant Node Blueprint | Design Standard | Chronology |
| :--- | :--- | :--- | :--- |
| **Lore & Cosmology** | [[Canon/World Bible]] | [[Systems/Astro & Gravity Design System]] | [[Canon/Timeline]] |
| **Identity Specs** | [[Names/Calder CJ Wong]] | [[Names/Mimi Phan Falka]] | [[Names/Thor]] |
| **P2P Software Code** | [[Nodes/Existing/hapa-dev-proto]] | [[Nodes/Node Capability Matrix]] | [[Nodes/Node Graph v2]] |
