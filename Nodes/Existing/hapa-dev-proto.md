---
title: hapa-dev-proto
type: main-app / protocol-workbench
status: canon / active-development
source_path: "$HAPA_DEV_PROTO_ROOT"
scanned_at: 2026-05-21T22:24:49Z
tags: [workbench, electron, react, vite, ai-engine, local-inference, wormhole, nexus, microservices, p2p, hypercore, automation-api, design-system, astro-uxds, gravity-ui]
aliases: [Hapa Developer Workbench, Hapa Desktop Node, Hapa Core Shell]
---

# hapa-dev-proto: The Hapa Protocol Workbench

The `hapa-dev-proto` repository represents the core desktop environment of the Hapa Operating System. It functions as a local-first, highly sovereign developer workbench and agentic orchestrator that unites cloud APIs, local silicon inference, card-based knowledge ingestion, spatial visualizations, and decentralized peer-to-peer data distribution.

## Feature Demo

<video controls preload="metadata" src="../../Assets/Videos/Node Demos/hapa-dev-proto-demo.mp4"></video>

Short capture of the live Hapa Dev Proto workbench route running from the local desktop app surface. This demo is part of the node-demo evidence pack in [[Assets/Videos/Node Demos/README|Node Demo Video Index]].

> [!NOTE]
> This document acts as the definitive technical census of the `hapa-dev-proto` workbench capabilities, features, and underlying utility.

## 2026-05-21 repository documentation and license sweep

Provenance: repository path `$HAPA_DEV_PROTO_ROOT`, kanban task `t_968fc8a2`.

Verified local facts from the repo: root `package.json` names the app `hapa-ag`, marks it private, and exposes scripts `dev`, `electron`, `stress:memory`, `build`, `lint`, `preview`, `typecheck`, `test`, `test:openai`, `test:gemini`, `rebuild:native`, and `postinstall`. Root docs identify the stack as Electron 39, React 19, Vite 7, TypeScript 5.9, Tailwind, Hypercore/Hyperswarm, Google Gemini/Vertex/OpenAI provider layers, and local llama.cpp support. The opt-in debug API is loopback-only, read-only GET, bearer-token protected except public health, and enabled through `HAPA_DEBUG_API=1` or `--debug-api`.

Documentation changes made in the repo: `README.md` now marks this as the Mac-side Hapa AG / Hapa Dev Proto operator workbench, distinguishes verified facts from inferred ecosystem role, records inputs/outputs, links back to this wiki node and the Hapa Dev Proto card vector index, and documents MIT plus optional Bananas attribution. `CAMPFIRE.md` was added as a compressed operator handoff. Project licensing was aligned to MIT under Hapa.ai / Calder Wong, with Bananas documented as optional attribution rather than an added license condition.

---

## Documentation Source Mirror

Imported on 2026-05-22: root docs, `docs/.mind`, `docs/reference`, and node-level `docs`/`.mind` folders are mirrored under [[Development/Hapa Dev Proto Documentation Index]]. The mirror links source files to existing wiki anchors through [[Systems/Hapa Documentation Connection Map]].
## 1. Execution Shell & Core Architecture

The workbench is structured as a desktop application built upon a high-performance, local-first architecture combining **Electron 39**, **Vite 7**, and **React 19** with **TypeScript 5.9** and **Tailwind CSS**.

```mermaid
graph TD
    subgraph Host OS Layer
        A[Electron Main Process]
    end
    subgraph Isolated Preload Bridge
        B[preload.ts / window.electronAPI]
    end
    subgraph UI Render Surface
        C[Electron Renderer Process]
        D[React 19 / HashRouter]
        E[Tailwind / Neon Theme]
    end

    A -->|Secure IPC Channels| B
    B -->|Sandboxed Context Bridge| C
    C --> D
    D --> E
```

### 1.1 Process Model & Sandboxing
*   **Electron Main Process (`electron/main.ts`)**: Acts as the system supervisor. It possesses full access to native Node.js APIs, handles system process spawning (e.g., local `llama-server` nodes), manages local filesystem read/writes, coordinates cryptographic key storage, and hosts the local HTTP Debug API and P2P Hypercore layers.
*   **Preload Bridge (`electron/preload.ts`)**: An isolated context bridge exposing a rigorous, typed `window.electronAPI` interface to the frontend renderer. It prevents arbitrary shell execution from the UI layer by using strict request-reply and event-based IPC communication models.
*   **Renderer Process (`src/main.tsx`)**: Spawns the single-page React app served locally. Utilizes `HashRouter` to manage view routing safely within the Electron-controlled URI namespace.

### 1.2 Persistent Storage & Config
*   **Configuration Manager (`electron-store`)**: Stores and rotates API keys (OpenAI, Google Gemini / Vertex AI), localized path variables (paths to local `llama-server` binaries and GGUF models), and user preferences.
*   **Global Auditory Feedback System**: The interface integrates a custom spatial sound scheme featuring auditory feedback on mouse-hover, button click, and dropdown deployment (utilizing Astro-UX styled cues). Mute states and sound volume parameters are persisted natively to local storage via the renderer.

---

## 2. Unified Multi-Provider AI Chat Engine

The chat system (`src/pages/Chat.tsx`) implements a provider-agnostic, real-time message stream workspace supporting rapid, fluid model switching without context loss.

```
┌─────────────────────────────────────────────────────────────┐
│                       CHAT VIEW HEADER                      │
│ ┌──────────────────┐  ┌─────────────────┐  ┌──────────────┐ │
│ │  Gemini (Cloud)  │  │  OpenAI (Cloud) │  │ Local Llama  │ │
│ └──────────────────┘  └─────────────────┘  └──────────────┘ │
├─────────────────────────────────────────────────────────────┤
│ ⬤ unified_message_history_ui                                │
│   - Markdown rendering (remark-gfm)                        │
│   - Base64 Multimodal rendering                             │
│   - SSE Streaming text nodes                                │
└─────────────────────────────────────────────────────────────┘
```

### 2.1 Provider Layers & Model Registry
*   **Google Gemini (Cloud & Vertex AI)**: Interfaced directly via `@google/generative-ai` and `@google-cloud/vertexai`. Supports model tiers including `gemini-2.5-pro` (Smart LLM) and `gemini-2.5-flash` (Fast LLM).
*   **OpenAI API**: Custom HTTPS client wrapping the standard Chat Completions endpoint, allowing direct key entry in the Settings panel and dynamically displaying available model lists.
*   **Local Llama.cpp Inference**: Orchestrates a local GGUF server. The Electron backend manages model directories, allowing users to paste Hugging Face model download links, track download progression within the UI, delete local GGUF files, and spawn/kill the underlying `llama-server` process.

### 2.2 Streaming & Multimodal Ingestion Pipeline
*   **Streaming SSE Parser**: IPC event listener that streams Server-Sent Events (SSE) from the backend directly to the React message thread, ensuring instantaneous, word-by-word UI rendering.
*   **Base64 Media Ingestion**: Integrates file-picker and drag-and-drop capability. Images, audio tracks, and video clips are demuxed, converted to high-throughput Base64 data arrays, and packaged with structural model prompts before being passed over the IPC bridge.
*   **Whisper Voice Transcription**: Captures audio input from the local device microphone, translates the waveform using Whisper API nodes, and auto-hydrates the text input area.

---

## 3. Card Library & Ingestion Core (Wormhole)

The Card system (`src/pages/CardLibrary.tsx`) serves as the foundational data abstraction layer, turning imported assets, texts, logs, and processes into content-addressed, tradeable **Cards**.

### 3.1 Card Schema & Quality Progression Engine
Cards are scored procedurally using a gamified quality tier metric based on metadata completeness (max score of 13 points, translating to Tiers 0-5 and specialized Rare/Mythic status):

| Affix / Badges | Metric Weight | Purpose |
|---|---:|---|
| **MEDIA** | 2 pts | Presence of primary visual/auditory assets |
| **LOOP** | 2 pts | Native loop video or GIF animation attached |
| **SUMMARY** | 1 pt | Presence of verified AI-generated brief summary |
| **KEY_TERMS** | 1 pt | Extraction of technical/lore terms into the graph |
| **WIKI** | 1 pt | Linked Hapa Wiki canon files created |
| **TRANSCRIPT** | 2 pts | Audio/video files transcribed into text corpus |
| **NAMED** | 1 pt | Custom user-forged or agent-forged title |
| **LINKED** | 2 pts | Active parent/child lineage references mapped |

### 3.2 The Wormhole Pipeline
The **Wormhole** (`src/pages/Wormhole.tsx`) is an automated processing engine that consumes raw Cards and performs sequential semantic enrichment:

```
[Raw Asset/Text] ──> Ingestion ──> Text Chunking ──> LLM Summarization ──> Key Term Extraction ──> Wiki Node Creation
```

1.  **Summarization**: Generates high-density executive summaries.
2.  **Key Term Extraction**: Uses NLP and LLM prompt schemas to isolate technical concepts, vocabulary, and mythic alignments.
3.  **Wiki Node Generation**: Automatically formats, builds, and saves corresponding `.md` wiki files directly to the worldbuilding vault, instantly linking the new card into the Hapa knowledge graph.

### 3.3 Media Demuxing & Loop Engine
*   **First & Last Frame Extraction**: When video files are ingested, the backend automatically extracts the opening frame (as a cover card/thumbnail) and the final frame (essential for looping) as child card assets.
*   **Audio Separation**: Demuxes native video files, stripping the audio track to generate an independent sound card, complete with parent-child lineage tracking.
*   **Veo Loop Creator**: Combines the extracted start/end frames with an AI-generated motion prompt using the Google Veo engine to synthesize seamless, looping animation files.

---

## 4. 3D Nexus Constellation Viewer

The **3D Nexus** represents the spatial UI surface of Hapa, built on **Three.js** and **React Three Fiber (R3F)** to render the relational proximity of knowledge nodes.

```
                  [Sibling Card]
                        │
                        │ (Edge rendering)
                        │
  [Parent Card] ────── [Selected Card] ────── [Child Card]
                        │
                        │
                        │
                  [Cross-cutting Node]
```

### 4.1 Local vs. Global Layout Modes
*   **LOCAL Mode**: Arranges parent, sibling, child, and cross-cutting cards immediately around a selected central card. Forces dynamic camera focus transitions using smooth interpolation (lerping) to keep the structural lineage of the active card center-stage.
*   **GLOBAL Mode**: Arranges the entire library of cards in a sprawling logarithmic spiral constellation. Enables real-time searching and interactive edge pruning based on similarity coefficients.
*   **Level of Detail (LOD) Label Filtering**: Dynamically adjusts font size, opacity, and rendering of text labels based on the camera’s distance vector, keeping frame rates at a smooth 60fps even with thousands of nodes on screen.
*   **Deep-Linking Hook**: Employs URL query parameters (`/nexus?cardId=...`) enabling fluid transitions from chat threads, wiki pages, and inspector windows directly into the 3D canvas.

---

## 5. Hapa Forge Studio (Standalone Sub-App)

Located in `hapa-forge-studio/`, this standalone Vite-powered workspace provides localized crafting, persona tuning, and asset generation canvases.

```
hapa-forge-studio/src/features/
├── ships/            # Astra Forge App (chassis/hull engineering)
├── character/        # Character Studio Page (neural avatar generation)
├── media/            # Media Studio Page (Veo loops & audio soundboards)
└── port/             # Port to Hapa Page (workbench import tools)
```

### 5.1 Astra Forge (`AstraForgeApp.tsx`)
A technical UI allowing the user to forge customized spacecraft chassis templates, managing hardpoint layouts, core engines, and systems cards.

### 5.2 Character Studio (`CharacterStudioPage.tsx`)
A character generation interface that configures character bios, maps emotional traits, and configures neural persona contexts, exporting them directly to the Hapa profile hub.

### 5.3 Media Studio (`MediaStudioPage.tsx`)
Manages advanced media workflows, hosting direct integration with image loops, background removal toolkits (generating transparent sprite sheets), and audio-visual spatial mixing boards.

### 5.4 Port Helper (`PortToHapaPage.tsx`)
An exporter utility that bridges all forged ships, customized personas, and generated media assets back into the main Electron application's local Hypercore storage.

---

## 6. Local Microservice Node Cluster

The workbench acts as a command station that orchestrates a distributed mesh of 9 independent local microservices, each running as a modular python or node service bound to localhost.

### 6.1 IPC Topology

```mermaid
graph TD
    subgraph Client Application Shell
        A[hapa-dev-proto Workbench]
    end
    subgraph Observability Plane
        B[hapa-telemetry-node: Port 8730]
    end
    subgraph Secure Keys Plane
        C[hapa-keys-node: Port 8733]
    end
    subgraph Data & Tasks Plane
        D[hapa-open-tasks-node: Port 8733]
    end
    subgraph Local Inference Plane
        E[hapa-llada-node: Port 8085]
        F[hapa-mlx-station: Port 8723]
    end
    subgraph Identity & Media Plane
        G[hapa-avatar-node: Port 8734]
        H[hapa-luminastem-station: Port 8732]
        I[hapa-agent-registry-node: Port 8735]
    end

    A -->|Central Health & Observability| B
    B --> C
    B --> D
    B --> F
    F --> G
    G --> I
    A --> H
    H --> C
    E --> I
```

### 6.2 Microservice Registry Matrix

| Service Identifier | Default Port | Platform Stack | Core Responsibility & Capabilities |
|---|---|---|---|
| `hapa-telemetry-node` | `8730` | Python / FastAPI | Observability, health telemetry metrics, and local node discovery |
| `hapa-mlx-station` | `8723` | Python / MLX | Apple Silicon local image and asset generation (FLUX, mflux) |
| `hapa-keys-node` | `8733` | Python / FastAPI | Secure local credential storage and public key rotation schemas |
| `hapa-llada-node` | `8085` | Python / MLX | Local LLaDA 2.0 multi-agent conversational and code inference |
| `hapa-open-tasks-node` | `8733` | Node.js / Fastify | Shared task graph management and cross-agent task coordination |
| `hapa-avatar-node` | `8734` | Python / FastAPI | Local dynamic avatar asset creation and visual processing |
| `hapa-agent-registry-node` | `8735` | Node.js / Hypercore | Decentralized discovery of peer agent identities |
| `hapa-luminastem-station` | `8732` | Python + React | High-performance 3D music visualization and audio frequency analysis |
| `hapa-lore-node` | `N/A` | Python / Markdown | Local crawler parsing, syncing, and updating the worldbuilding wiki |

### 6.3 Standard Microservice Interface Contracts
Every service in the cluster adheres to the following unified interface specification:
*   **Security Context**: Bound exclusively to the loopback interface (`127.0.0.1`). Authentication is handled via bearer tokens generated on first boot and written to a secure, locally git-ignored `.node_token` file in the node directory.
*   **`/health` [GET]**: Unauthenticated endpoint returning standard ping signals, node uptime, and local status.
*   **`/capabilities` [GET]**: Bearer-token authenticated endpoint returning a JSON map detailing the node's API pathways, ML models loaded into memory, and device hardware utilization metrics.

---

## 7. Local Debug & Automation API

An opt-in, highly secured HTTP interface bound to loopback `127.0.0.1` (`electron/hapa-debug-api.ts`), designed to allow automation tools to query and drive the workbench renderer.

### 7.1 Activation
*   Enablement: Spawns only when `HAPA_DEBUG_API=1` is injected or when passed `--debug-api` via the terminal.
*   Tokens: Uses bearer tokens via `Authorization: Bearer <token>` or URL parameters `?token=<token>`.

### 7.2 Core Endpoints Census

*   **`GET /health`**: Unauthenticated health indicator.
*   **`GET /v1/renderer/state`**: Returns current path, hash, and a deep snapshot of `window.__HAPA_DEBUG_STATE__`.
*   **`GET /v1/renderer/dom?selector=<css>`**: Verifies selector existence and returns counts.
*   **`GET /v1/renderer/navigate?path=/operator`**: Modifies the application hash route directly.
*   **`GET /v1/renderer/click?text=<string>&selector=<css>`**: Automates pointer click events on matched DOM nodes.
*   **`GET /v1/renderer/scroll-virtual-grid?to=top|bottom`**: Drives the virtual scroll viewport within the card library.
*   **`GET /v1/renderer/text?selector=<css>`**: Extracts target text content from the DOM.
*   **`GET /v1/ipc/system-stats`**: Proxies system metrics from the core OS.
*   **`GET /v1/ipc/persistence-rebuild-card-library-index`**: Triggers a direct sync and rebuild of the local Hypercore index, bypassing UI dialog locks.

---

## 8. Experimental P2P Hypercore Sandbox

The P2P layer (`electron/p2p.ts`) utilizes **Hypercore** and **Hyperswarm** to build a local, decentralized event and data sharing mesh.

```mermaid
flowchart LR
    A[Local Node] <-->|Hyperswarm DHT Discovery| B((Swarm Network))
    A <-->|Append-Only Replicator| C[(Hypercore Storage)]
    D[Peer Node] <-->|Hyperswarm DHT Discovery| B
    D <-->|Append-Only Replicator| E[(Peer Hypercore)]
    C <-->|P2P Sync Replicate| E
```

### 8.1 Decentralized Append-Only Logs
All primary indexes (card-library index, wiki indices, and workspace sets) are written to local append-only Hypercore logs stored under the `./storage` folder. This ensures absolute history preservation and cryptographic verification of ledger blocks.

### 8.2 DHT Discovery & Sync Mechanics
*   **Hyperswarm DHT**: Uses a decentralized hash table to discover nodes sharing the same designated channel signature on the local network.
*   **Replication Pipeline**: Upon discovery, peers automatically replicate missing ledger slices via end-to-end stream piping.
*   **Sandbox State**: The active P2P layer does not employ encryption or client authorization layers out of the box, operating as an open local area network sandbox.

---

## 9. Visual Design Philosophy & The "Astro" Layer Cake

The visual design system of the `hapa-dev-proto` workbench balances high-density space systems telemetry aesthetics with the sovereign, local-first protocols of Hapa. This synthesis maps a core cognitive framework directly onto the local-first software stack, coexisting in a defined structural **Layer Cake** and driven behaviorally by the **Mode Gravity Protocol**.

For the definitive specifications, visual parameters, spacing systems, and detailed token tables of this design framework, refer to the consolidated systems guide at [[Systems/Astro & Gravity Design System|Astro & Gravity Design System]].

```
┌────────────────────────────────────────────────────────┐
│  LAYER A: HAPA DOCTRINE (Behavior & Truth)             │
│  - Mode Gravity, anchors, escape protocol, truth-safe  │
├────────────────────────────────────────────────────────┤
│  LAYER B: COMPONENT FRAMEWORK (Astro UXDS / Stencil)   │
│  - Dense Operator UI (Astro) vs. Public consumer (shadcn)│
├────────────────────────────────────────────────────────┤
│  LAYER C: SPATIAL CANVAS (3D Nexus / Three.js / R3F)   │
│  - Volumetric node constellation, camera rigs, tethers │
└────────────────────────────────────────────────────────┘
```

### 9.1 Core Design Invariant: Integrity > Flow > Form > Decoration
The interface enforces a strict hierarchy of visual execution:
1.  **Integrity (Honest UI)**: The UI must represent exact database state. If connection status or card indexing is incomplete, the UI explicitly renders `UNKNOWN` or `PARTIAL` states rather than presenting mock completions.
2.  **Flow (Frictionless Observability)**: Layouts are designed as dense, keyboard-drivable instrument control boards to support high-agency exploration.
3.  **Form (Spatial Structure)**: Functional layouts prioritize space-flight panels, telemetry logs, and structural node groupings.
4.  **Decoration (Ambient Styling)**: Aesthetic cues (glowing neon lines, background blurs, custom audio chimes) serve exclusively to heighten emotional focus and reduce ambient noise.

### 9.2 The "Astro" Spacing System & Web Components
The workbench integrates the space-systems design language of **Astro UXDS (astrouxds.com)**, utilizing Stencil-powered Web Components to ensure isolated shadow DOM encapsulation:
*   **Design Tokens**: Standardizes on the **Roboto** typography stack for data telemetry, mapping custom Tailwind tokens directly to Astro's spacing, layout grids, and color spectrums.
*   **Instrument Panels**: Uses `<rux-button>`, `<rux-status>`, and custom forms to present dense, structured data rows. Monospaced indicators display precise IDs, transaction times, and sync logs.
*   **Aesthetic Tone**: A custom audio feedback listener is mapped to standard elements, utilizing custom hover, click, and select chimes to anchor spatial actions. These chimes respect persistent, user-controlled system mute flags.

### 9.3 Mode Gravity Protocol (Gravity UI)
The workbench responds dynamically to the operator's focus through the **Mode Gravity** system—a behavior-first design model that re-weights the visual hierarchy of UI surfaces based on active user intent (Browse, Inspect, Navigate, Forge, Compose, Lore), reducing cognitive noise by dimming non-essential panels:

| Visual Mode | Operational Focus | Panel Opacity | Blur Radius | Anim Speed | Panel Locking | Data Density |
|---|---|---:|---:|---|---|---|
| **Browse** | Grid Triage & Search | `1.00` | `0px` | Medium | None | Medium |
| **Inspect** | Single Entity Detail | `0.85` | `10px` | Slow | Partial | High |
| **Navigate** | Spatial Graph Orbit | `0.70` | `16px` | Sharp | None | Low |
| **Forge** | Ingest & Card Creation | `0.90` | `12px` | Sharp | Full | Ritual |
| **Compose** | Chat & Media Prompts | `0.95` | `6px` | Medium | Partial | High |
| **Lore** | Chronicle Read | `0.80` | `20px` | Slow | Partial | Low |

*   **Smart Transitions**: Animates panels, overlays, and blurs within a tight `180ms – 420ms` window using smooth cubic-bezier easing to prevent visual disorientation.
*   **Reduced Motion Failsafe**: Listens to `prefers-reduced-motion` to automatically strip decorative animations, high-radius blurs, and cinematic orbits, keeping transitions snappier and less taxing.
*   **The Escape Protocol**: Maps a global typing-safe event listener (`Esc` priority) that instantly collapses overlays, cancels long-running visual actions, and returns the workspace to the home `Browse` mode state.

---

## 10. Integration Links

To trace how these features tie directly into Hapa lore, governance, and mechanics, explore these related wiki portals:
*   **Glossary of Primitives**: Check out [[Systems/Mechanics Glossary|Mechanics Glossary]] to understand how the *Wormhole Pipeline*, *$\mu$Credits*, and *hearthHash* sync natively with this workbench.
*   **AI Companions**: Read the [[Systems/Phamiliars Field Guide|Phamiliars Field Guide]] to see how *Thor's packet fuzzing* is deployed to test the network robustness of this shell.
*   **Architecture Mapping**: Review the complete [[Nodes/Node Graph v2|Node Graph v2]] and [[Nodes/Node Capability Matrix|Node Capability Matrix]] for visual layers connecting this workbench to proposed nodes.

<!-- HAPA-NODE-ICON:START -->
## Node Icon

![hapa-dev-proto node icon](../../Cards/Node Icon Cards/Media/hapa-dev-proto/card.svg)

Icon card: [hapa-dev-proto Icon Card](../../Cards/Node Icon Cards/Cards/hapa-dev-proto.md)

Icon slug: `hapa-dev-proto`
<!-- HAPA-NODE-ICON:END -->
