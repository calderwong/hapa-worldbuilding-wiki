---
title: Astro & Gravity Design System
type: design-system-spec
status: canon
created: 2026-05-20
updated: 2026-05-20
source: Overwatch UI Systems Playbook, Gravity UI Protocol & hapa-dev-proto ASTRO_UXDS_NOTES
tags: [design-system, astro-uxds, gravity-ui, spacing-system, layout, layer-cake, mode-gravity, motion, typography, space-operations, local-first]
---

# The Astro & Gravity Design System

The visual design system of the Hapa.ai ecosystem represents a high-density convergence of **Space-Systems Telemetry Aesthetics** (optimized for deep space monitoring and orbital execution) with **Sovereign, Local-First Protocols** (designed to ensure cognitive integrity and prevent central ledger capture).

This unified system coexists across all Hapa nodes through a strict architectural hierarchy known as the **Hapa UI Layer Cake** and is governed behaviorally by the **Mode Gravity Protocol**.

---

## 1. The Hapa UI Layer Cake (Coexistence Stack)

To prevent style conflicts and visual jank when combining spatial, operator, and consumer-facing components, Hapa implements a three-tier structural stack:

```
┌────────────────────────────────────────────────────────┐
│  LAYER A: HAPA DOCTRINE (Behavior & Truth)             │
│  - Mode Gravity, anchors, escape protocol, truth-safe  │
├────────────────────────────────────────────────────────┤
│  LAYER B: COMPONENT FRAMEWORK (Astro vs. shadcn)        │
│  - Dense Operator UI (Astro) vs. Public consumer (shadcn)│
├────────────────────────────────────────────────────────┤
│  LAYER C: SPATIAL CANVAS (3D Nexus)                    │
│  - Volumetric node constellation, camera rigs, tethers │
└────────────────────────────────────────────────────────┘
```

*   **Layer A — Hapa Doctrine (Behavior + Truth)**: Governs visual honesty, state integrity, and progressive disclosure rules. It dictates *how* the UI behaves and guarantees that the interface never misrepresents database state.
*   **Layer B — Component Framework (Astro UXDS or shadcn/ui)**: Exposes structural layout grids, input forms, buttons, and telemetry lists.
    *   *Astro UXDS* is the primary system for operator/admin cockpits where information density and sub-second feedback matter.
    *   *shadcn/ui* is selected for public-facing onboarding and standard document consumption.
*   **Layer C — Spatial Canvas (3D Nexus)**: Manages three-dimensional relational focus, node connections, and multi-axis camera orbits using WebGL (`three.js` and React Three Fiber).

---

## 2. Core Invariant: Integrity > Flow > Form > Decoration

Every interface layer across Hapa is designed around a non-negotiable hierarchy of execution:

1.  **Integrity (Honest UI)**: The UI is an *observer*, not an oracle. It must never confidently display a mock completion state if background processes are partial. If connection status or card indexing is incomplete, the UI explicitly displays `UNKNOWN` or `PARTIAL` rather than simulating success.
2.  **Flow (Frictionless Observability)**: Layouts are designed as dense, keyboard-drivable instrument control boards. Operators must be able to navigate, scan, filter, and inspect complex systems with sub-second latency.
3.  **Form (Spatial Structure)**: Functional layouts prioritize space-flight telemetry grids, split panels, sidebars, and clean node groupings over decorative padding.
4.  **Decoration (Ambient Styling)**: Visual cues (glowing neon lines, backdrop blurs, audio chimes) are used strictly to heighten emotional focus and demarcate system states, never as meaningless filler.

---

## 3. Hapa's Version of the "Astro" UXDS Spacing System

The core operator surfaces of the `hapa-dev-proto` workbench leverage the space-systems design language of **Astro UXDS (astrouxds.com)**, developed under US government public-domain contracts (by Rocket Communications) for satellite tracking, orbital dynamics, and high-stakes monitoring.

### 3.1 Web Component Integration & Shadow DOM
*   **Encapsulation Boundaries**: Built upon Stencil-powered Web Components custom elements (`rux-*`) mapping directly into the Electron/React 19 single-page app.
*   **Encapsulated Integrity**: Shadow DOM boundaries isolate component styling, ensuring that global CSS rules do not bleed in and cause visual regressions during layout transitions.

### 3.2 Spacing, Grids & Typography Tokens
*   **The Spacing Scale**: Astro standardizes on a dense, grid-aligned spacing hierarchy using Roboto as its typographical anchor for data fields, transaction histories, and terminal lines.
*   **Color Token Bridging**: Tailwind CSS custom configurations map directly to Astro's semantic token variables:
    *   `--hapa-bg`: Dark space-operations backdrop.
    *   `--hapa-surface` & `--hapa-surface-2`: Muted glassmorphic panels.
    *   `--hapa-border`: High-contrast border lines.
    *   `--hapa-primary`, `--hapa-success`, `--hapa-warning`, `--hapa-danger`: Space-standard status indicators.
*   **Telemetry Monospace**: ID hashes, cryptographic signatures, frame counts, and network latency times are strictly rendered in monospaced fonts to allow rapid vertical scanning.

### 3.3 Auditory Spatial Anchors (Soundscapes)
To heighten spatial awareness, standard Astro elements are paired with a localized auditory feedback scheme. Custom spatial chimes trigger on button clicks, dropdown expansions, and hover events:
*   **Hover Chime**: A high-frequency, low-amplitude click signaling structural target alignment.
*   **Action Chime**: A rounded, resonant synthesis confirming state transition.
*   **Mute Override**: Sound schemes are strictly bound to local on-device settings; volume parameters are written persistently via `electron-store`, allowing instant, un-blocking mutes.

---

## 4. The Gravity UI Design Philosophy (Mode Gravity)

At the heart of the Hapa visual language is **Mode Gravity**—a behavior-first protocol where the interface dynamically re-weights its visual components to match the operator’s active workflow.

Rather than hiding panels behind rigid modal overlays, Mode Gravity dims, blurs, and shifts non-essential controls into the background, focusing attention on the active vector while retaining structural context.

```
┌────────────────────────────────────────────────────────┐
│                        MAIN HUD                        │
│ ┌──────────────┐   ┌───────────────┐   ┌─────────────┐ │
│ │  Browse (1)  │   │  Navigate (2) │   │  Forge (3)  │ │
│ └──────────────┘   └───────────────┘   └─────────────┘ │
├────────────────────────────────────────────────────────┤
│  ⬤ MODE: INSPECT                                       │
│    - Panel Opacity: 0.85                               │
│    - Background Blur: 10px                             │
│    - Data Density: High                                │
│    - Panel Locking: Partial                            │
└────────────────────────────────────────────────────────┘
```

### 4.1 The Six Canonical Modes
*   **Browse**: Scan, filter, and triage massive node indexes.
    *   *UI Weight*: virtualized grids, high data density, de-emphasized inspector.
*   **Inspect**: Deep dive into the details, properties, and lineage of a single node.
    *   *UI Weight*: the right-hand inspector panel becomes the primary action hub; the main grid dims.
*   **Navigate**: Traverse multidimensional knowledge graphs in three dimensions.
    *   *UI Weight*: spatial R3F canvas captures full-screen, orbits are activated, toolbars fade out.
*   **Forge**: Dedicated creation and ingestion pipeline.
    *   *UI Weight*: focused "forward path" canvas, navigation links are locked to prevent state loss.
*   **Compose**: Multimodal prompt drafting and chat execution.
    *   *UI Weight*: editor center-stage, side-panels de-emphasized.
*   **Lore**: Low-density chronicle and timeline reading.
    *   *UI Weight*: focused typography, maximum background blurs to isolate the chronicle from system noise.

### 4.2 The Mode Gravity Variables Matrix
Zustand stores (`useUiModeStore`) manage and distribute the active mode state across six global visual variables:

| Visual Mode | Panel Opacity | Blur Radius | Anim Speed | Panel Locking | Input Density | Data Density |
|---|---:|---:|---|---|---|---|
| **Browse** | `1.00` | `0px` | Medium | None | Medium | Medium |
| **Inspect** | `0.85` | `10px` | Slow | Partial | Low | High |
| **Navigate** | `0.70` | `16px` | Sharp | None | Low | Low |
| **Forge** | `0.90` | `12px` | Sharp | Full | High | Ritual |
| **Compose** | `0.95` | `6px` | Medium | Partial | High | High |
| **Lore** | `0.80` | `20px` | Slow | Partial | Low | Low |

*   `panelOpacity`: Opacity of secondary workspace panels.
*   `backgroundBlurPx`: Backdrop filter blur radius applied to de-emphasized regions.
*   `animationSpeed`: Transition durations and easing curves.
*   `panelLocking`: Constraints on sidebar navigation to protect active workflows.
*   `inputDensity`: Spacing density of input fields and control buttons.
*   `dataDensity`: Procedural label details and status affixes shown.

---

## 5. Smart Transitions & Accessibility Failsafes

### 5.1 Non-Linear Easing
Transitions between visual states are animated using custom non-linear easing (cubic-bezier curves) inside a tight **$180\text{ms}$ to $420\text{ms}$** window. This ensures that visual transitions feel snapping and instantaneous, avoiding layout thrashing.

### 5.2 The Escape Hatch Protocol
The universal escape protocol guarantees that the operator always has a safe, deterministic path back to default states:
*   Pressing **`Esc`** immediately resets the global state back to **`Browse`** mode, collapses all side panel inspectors, and exits three-dimensional orbit modes.
*   The event handler is strictly sandboxed; it checks active DOM selection, ignoring `Esc` presses if the cursor is focused inside an input, textarea, or content-editable field.

### 5.3 Systematic Reduced Motion Override
To guarantee comfort and performance across diverse hardware configurations, a global media listener watches `prefers-reduced-motion: reduce`:
*   **Gated Shimmers**: Ambient tier glows, rarity shimmers, and pulse animations are automatically frozen.
*   **Zero-Blur Fallback**: Backdrop blurs are forced to `0px` to prevent GPU performance bottlenecks on legacy graphics chips.
*   **Nexus Easing**: 3D camera orbits and panning shifts instantly discard interpolation curves, snapping directly to coordinates with zero transition delays.

---

## 6. Progressive Information Disclosure (Card Tiles)

Within the Card Library and the 3D Nexus, visual information is revealed progressively to protect cognitive bandwidth:
*   **Layer 0 (Default Scan)**: Renders the asset thumbnail, short content ID, and type icon (e.g. video, audio).
*   **Layer 1 (Focus / Hover)**: Displays the custom quality tier badge (Tiers 0-5) and active affixes (e.g. `SUMMARY`, `WIKI`).
*   **Layer 2 (Selection)**: Highlights Parent/Child lineage links and truth-aware index states.
*   **Layer 3 (Inspect Mode)**: Shifts deep technical metadata, system logs, and transactional options into the main inspector canvas.

---

## 7. Cross-Wiki Navigational Links
*   **Technical Workbench**: Review the complete census of the main console at [[Nodes/Existing/hapa-dev-proto|hapa-dev-proto]].
*   **Vocabulary & Symbols**: Consult the [[Systems/Mechanics Glossary|Mechanics Glossary]] to see how *hearthHash* and *uCredits* tie into this architecture.
*   **Ontology Framework**: Review the complete system layouts in the [[Canon/World Bible|World Bible]] and [[Nodes/Node Capability Matrix|Node Capability Matrix]].

## 8. 2026-05-22 Source Mirror Additions

The import pass added source-level UI/UX design notes that should be promoted into this page over time:

- [[Raw/Overwatch Source Mirror/ecosystem/UI_SYSTEMS_PLAYBOOK|Overwatch UI Systems Playbook]]
- [[Raw/Overwatch Source Mirror/ecosystem/GRAVITY_UI_PROTOCOL|Gravity UI Protocol]]
- [[Raw/Overwatch Source Mirror/ecosystem/GRAVITY_UI_ADOPTION_PLAN__HAPA_DEV_PROTO|Gravity UI Adoption Plan for Hapa Dev Proto]]
- [[Raw/Hapa Dev Proto Docs/docs/ANIME_ANIMATION_GUIDE|Anime.js Animation Guide for Hapa Card System]]
- [[Raw/Hapa Dev Proto Docs/docs/3D_NEXUS_REDESIGN|3D Nexus Redesign]]
- [[Raw/Hapa Dev Proto Docs/docs/CARD_3D_VIEWER_DESIGN|Card 3D Viewer Design]]
- [[Raw/Hapa Dev Proto Docs/docs/DRAG_SYSTEM_V2|Drag System v2]]
