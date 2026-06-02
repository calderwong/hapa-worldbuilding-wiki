---
title: Mechanics Glossary
type: mechanics-index
status: canon
created: 2026-05-18
updated: 2026-05-20
source: NotebookLM all-notebooks review & massivehistory audit
---

# Mechanics Glossary

## Core Data & Processing Loops

### 2026-05-19 architecture confirmation
*   **Source:** `massivehistory` chunk 0103 / pages 4696-4733.
*   **Canonical read:** Hapa's data model should be promoted as `Source -> Card -> Lineage -> Phamiliar traversal`, not as a conventional app database. Hypercore is the lossless memory substrate, SQLite is the query/projection layer, Wormhole is the ingestion/compression forge, Cards are self-describing memory objects, and Phamiliars act as mobile query/compression agents over the graph.
*   **Implementation consequence:** Any UI, API, or wiki page that presents Card state should name whether it is showing source truth, append-only log truth, projection truth, or curated/canonized truth.

### Wormhole Ingest
*   **Operational Definition:** The high-dimensional ingestion pipeline that captures raw, unstructured human outputs (breath streams, voice notes, media assets, chat logs, and digital exhaust) and transforms them into content-addressed, immutable **Cards**.
*   **Technical Pipeline:**
    1.  *Ingest:* Raw input is received via drag-and-drop (Electron UI) or local microphone streams.
    2.  *Transcription & Classification:* Audio/text is parsed by local AI models, generating semantic vectors.
    3.  *Card Minting:* The data is written to an append-only Hypercore feed, sealed with an immutable cryptographic hash, and registered within the local SQLite FTS5 semantic index.
    4.  *Visualization:* The minted card is instantly mapped in 3D space within the React-Three-Fiber Nexus view.

### Infinite Sharpening Loop
*   **Operational Definition:** The recursive human-AI cultivation cycle designed to transform raw experience into structured wisdom.
*   **Flow:** `Raw Breath Stream` $\rightarrow$ `AI Cultivation (Aethel)` $\rightarrow$ `Card/Artifact Minting` $\rightarrow$ `Human Re-integration & Action (Conviction)`.

### Zero-Copy Pipeline
*   **Operational Definition:** The high-performance spatial-audio and graphics rendering pathway within `Project Cymatica_Vision`, engineered specifically for unified memory architectures (Apple Silicon).
*   **Technical Specification:**
    *   Volumetric audio waveform data captured via `AVAudioEngine` and analyzed on the CPU (`vDSP/Accelerate` framework) is mapped directly to a shared system heap.
    *   This data is loaded into `MTLBuffer` GPU memory instances with **zero memory copies**, eliminating bus transfer overhead and achieving sub-16ms end-to-end rendering latency.
    *   Coordinates tracked from 21 hand keypoints at 60fps (Apple Vision Neural Engine) are raycast directly into the shared buffer, translating manual gestures (e.g., *Pinch to Tether*, *Fist to Snuff*) to real-time audio filters and bioluminescent Metal shader animations (*Magma Geodes* & *Plasma Ribbons*) with zero lag.

---

## Cryptographic & Memory Mechanics

### Sovereign Memory
*   **Operational Definition:** Local-first, user-owned memory storage built on top of a peer-to-peer decentralized file structure (Hypercore Block-Web).
*   **Defense Mechanism:** By eliminating a central "Delete" or "Overwrite" database button, Sovereign Memory protects the operator from digital gaslighting, censorship, and silent corporate ledger manipulation. It implements the absolute mandate of **Roll the Tapes** (provenance integrity).

### hearthHash
*   **Operational Definition:** The unique, deterministic cryptographic signature generated at the successful completion of the physical **Campfire Ritual**, serving as the root of authority for local governance.
*   **Technical Specification:**
    *   *Proximity Proof:* Three devices belonging to a **Triadic Consul** must prove co-location within $10\text{ meters}$ for $60\text{ seconds}$ using local Bluetooth Low Energy (BLE) or Ultra-Wideband (UWB) cryptographic nonce beacons (enforcing latency thresholds of $\Delta \le 50\text{ milliseconds}$ to prevent internet-based relay spoofing).
    *   *Fire Verification:* Simultaneous multi-angle video bursts are captured. On-device photogrammetry compiles these frames into a sparse 3D point-cloud of the fire's active geometry.
    *   *Hash Calculation:* The resulting point-cloud is hashed as $\text{sha256}(\text{vertices} \parallel \text{edges})$, yielding the unique `hearthHash`.
    *   *Sovereign Key:* The authority is sharded via Shamir's Secret Sharing (3-of-N). Without the active reconstruction of the `hearthHash`, the node refuses all root upgrades and ledger modifications.

---

## Governance & Social Mechanics

### Triadic Consul
*   **Operational Definition:** The foundational 3-member decisive unit of local Hapa governance, designed to optimize decision-making speed while preventing single-key capture.
*   **Technical Specification:** Requires a 3-author signature quorum recorded on the Tri-Sig Feed (`/gov/tri`). Decisions follow a 2/3 agreement rule where two members must fully align, and the third acts as a stabilizer/modifier to prevent gridlock.

### The Fourth Leaf
*   **Operational Definition:** The deadlock-resolution mechanism triggered when the Triadic Consul is permanently split. An external perspective or "oracle" is invited into a temporary 4-person cell to break the deadlock and harmonize the foundation.

### Rainbow Audit & Filter
*   **Operational Definition:** The mandatory ethical and inclusion failsafe that scans proposed system modifications before they are merged into the protocol.
*   **Mathematical Engine:** Governance proposals are scored using the conviction function $\pi(c)$, which is a weighted mathematical sum derived from the local node's active Empathy, Love, and Truth vectors. High-conviction, high-empathy proposals are automatically prioritized at the top of the Consul's queue.

---

## Economic Mechanics

### uCredits ($\mu$Credits / $\mu\Xi$)
*   **Operational Definition:** The native, non-inflationary value unit minted strictly upon the verified fulfillment of real human needs.
*   **Defense Mechanism:** By decoupling currency generation from speculative debt, leverage, and rent-seeking bank credit, $\mu$Credits serve as the primary economic defense against Dominator OS extraction.
*   **Dual Economy:** The bridging mechanism that allows Hapa operators to trade value between legacy fiat financial networks and the local-first, need-backed Hapa ledger.

---

## Playable LitRPG & Symbolic Mechanics

### The Skid
*   **Operational Definition:** A core pedagogical and psychological mechanic within the Wontessori Skool. Realizing that one was fooled by a Dominator OS glamour (e.g., predatory marketing or corporate gaslighting) is reframed as a high-value learning event.
*   **Aesthetic Effect:** Instead of shame, the user is rewarded with $+50\text{ XP}$ and invited to laugh at the absurdity of the scam. Laughter serves as the physical "buffer flush" that clears cognitive malware.

### Prime Harmonic Encoding
*   **Operational Definition:** The symbolic system where integers and prime values represent specific mathematical and narrative vibrational channels (e.g., Prime 1 = Love/Source, Prime 2 = Truth/Reflect, Prime 3 = Conviction/Vector).

---
## Visual & Interface Mechanics

### Mode Gravity
*   **Operational Definition:** A behavior-first interface protocol where the interface dynamically re-weights its visual and layout parameters to match the operator’s active workflow and cognitive state.
*   **Technical Specification:** Governed by a Zustand global store (`useUiModeStore`) distributing six visual parameters: `panelOpacity` (panel visual weight), `backgroundBlurPx` (backdrop filter blur), `animationSpeed` (transition easing curves), `panelLocking` (navigation route constraints), `inputDensity` (spacing scale of control elements), and `dataDensity` (procedural metadata details). It transitions between six canonical modes: `Browse` (indexing), `Inspect` (triage/attributes), `Navigate` (3D orbital tracking), `Forge` (ritual creation), `Compose` (prompting/drafting), and `Lore` (timeline chronicling). Backed by a high-priority Esc-key escape protocol sandboxed against active input focuses to safely return the workspace to `Browse` mode.

### Hapa UI Layer Cake
*   **Operational Definition:** The structural three-tier UI architecture that allows spatial 3D canvas representations, high-density system components, and local-first sovereign behaviors to coexist without style pollution, visual clutter, or rendering conflicts.
*   **Structural Stack:**
    1.  *Layer A (Hapa Doctrine/Behavior):* Truth-aware validation, progressive disclosure rules, global escape protocols, and the active visual rules of Mode Gravity.
    2.  *Layer B (Component Framework):* High-density space-operations Astro UXDS custom Web Components (`rux-*`) for control cabins, or shadcn/ui custom components for public-facing onboarding.
    3.  *Layer C (Spatial Canvas):* Multi-axis 3D relational nodes, constellations, vector tethers, and camera rigs built with React Three Fiber and WebGL.

---

## Wiki Cards & Vector Associations
*   **Core Protagonists:** [[Names/Calder CJ Wong]], [[Names/Mimi Phan Falka]], [[Names/Blue]], [[Names/Thor]]
*   **Cosmology Bible:** [[Canon/World Bible]], [[Canon/Timeline]]
*   **System Guides:** [[Systems/Phamiliars Field Guide]], [[Nodes/Existing/hapa-dev-proto|Hapa Node Developer Guide]], [[Systems/Astro & Gravity Design System|Astro & Gravity Design System]]
