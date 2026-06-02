---
title: gemy-hapa-project-dragon
type: repository / proto-node
status: design/lore material
source_path: "$HAPA_DESKTOP_ROOT/gemy-hapa-project-dragon"
scanned_at: 2026-05-18T19:13:42
tags: [memory, agent, vision, hapa, node, mimi, lore, anvil, tasks, name]
---

# gemy-hapa-project-dragon

## Node Classification

- Type: repository / proto-node
- Status: design/lore material
- Source path: `$HAPA_DESKTOP_ROOT/gemy-hapa-project-dragon`
- Markers: none detected
- Code files counted: 0
- Markdown docs sampled: 1

## Purpose / Reasoning

I want you to envision what the MOST fast and optimal "game/physics/AI" engine could look like if it was designed from the ground up for Apple Silicon m3 Ultras 512GB unified memory using the CPU, NPU, and GPU to their maximum capacity for a game engine that i This is a vision for "SINGULARITY"—a theoretical game engine designed to treat the M3 Ultra Mac Studio not as a computer, but as a holistic "Simulation Organism."

This node belongs in the Hapa wiki as a distinct capability surface: it either implements a Hapa service, records design/lore for a future service, or provides supporting tooling/infrastructure for the broader local-first Hapa ecosystem.

## Capabilities Observed

- I want you to envision what the MOST fast and optimal "game/physics/AI" engine could look like if it was designed from the ground up for Apple Silicon m3 Ultras 512GB unified memory using the CPU, NPU, and GPU to their maximum capacity for a game engine that i
- This is a vision for "SINGULARITY"—a theoretical game engine designed to treat the M3 Ultra Mac Studio not as a computer, but as a holistic "Simulation Organism."
- The "Memoryless" G-Buffer: We mark our geometry buffers (Normals, Albedo, Depth) as MTLStorageMode.memoryless. This means the heavy rendering data never leaves the GPU die. It lives in the L1 cache and is discarded after the pixel is colored, saving ~400GB/s o
- Latent Texturing: The engine does not store 500GB of textures. It stores tiny "latent seeds" (prompts/vectors). As you approach a generic wall, the NPU runs a micro-Diffusion model to generate the 4K texture and roughness map in real-time, writing it directly
- Traditional triangles are inefficient for AI-generated content. SINGULARITY abandons meshes for 3D Gaussian Splats (clouds of colored, data-rich blobs).
- We reject malloc, new, and standard memory management. We abolish the concept of "copying" data between devices.

## Lore / History Signals

- I want you to envision what the MOST fast and optimal "game/physics/AI" engine could look like if it was designed from the ground up for Apple Silicon m3 Ultras 512GB unified memory using the CPU, NPU, and GPU to their maximum capacity for a game engine that i
- The 400GB Monolith: On startup, the engine allocates a single contiguous memory block (MTLBuffer with MTLStorageMode.shared) that maps almost the entire available RAM.
- The "Memoryless" G-Buffer: We mark our geometry buffers (Normals, Albedo, Depth) as MTLStorageMode.memoryless. This means the heavy rendering data never leaves the GPU die. It lives in the L1 cache and is discarded after the pixel is colored, saving ~400GB/s o
- The Crazy Optimization: We run particle simulations (rain, sparks, blood) inside the render pass. Because the particles are simulated in the same on-chip tile memory where they are drawn, we achieve infinite bandwidth. We can render millions of particles that
- Direct Memory Access: The LLM doesn't just "chat." It reads the Entity Component System (ECS) memory directly. It "knows" you are holding a gun because it reads the Player.Weapon.IsEquipped boolean in RAM. It decides NPC reactions based on the actual physics s
- Traditional triangles are inefficient for AI-generated content. SINGULARITY abandons meshes for 3D Gaussian Splats (clouds of colored, data-rich blobs).
- The Workflow: The NPU "dreams" a forest as a Neural Radiance Field (NeRF) and decodes it into Gaussian Splats in the unified memory. The CPU sorts them. The GPU renders them. This allows for "movie quality" assets (fur, moss, dense foliage) that would choke a
- Lighting Bandwidth Heavy Memoryless (On-Chip SRAM)

## Subnodes / Internal Surfaces

- No subnodes detected by this pass.

## Documentation Anchors

- campfire-readme.md (120000 chars). Headings: Install Apple's MLX framework (fastest inference on Silicon), Launch the server (Consumes ~140GB RAM), This model is a Mixture-of-Experts (MoE) beast that excels at C++, PROJECT SINGULARITY: THE DOCTRINE, 1. MEMORY IS HOLY

## Wiki Links

- [[Cards/Index of Cards|Cards]]
- [[Canon/Living Canon Map|Living Canon Map]]
- [[Systems/Phamiliars Field Guide|Phamiliars Field Guide]]
- [[Development/Development Tasks Feature States and Gaps|Development Tasks]]

## Notes for Future Expansion

- Promote stable contracts, endpoints, schemas, and runtime ports into a formal node spec.
- Split mythopoetic lore from implementation facts when a page starts mixing both.
- Add relations to Cards, Phamiliars, Names, and Tasks once this node produces or consumes them.

<!-- NODE_CONTEXT_EXPANSION_V2 -->
## Context Expansion v2

- Inferred node layer: Unsorted / bridge node
- Primary wiki role: bridge implementation evidence, lore rationale, and app-facing retrieval into one navigable node profile.
- Card evidence hits: 29 Hapa Dev Proto cards matched by node/topic keywords.

### Why this node matters

This node should be read in three simultaneous registers:

1. Product capability: what the repository or proposed component can do for Hapa users and agents.
2. Protocol logic: what problem-solution loop it stabilizes inside the Hapa operating system.
3. Lore/canon surface: what symbolic role it plays in the worldbuilding layer, so Phamiliars and future app interfaces have a memorable reason to exist.

### App/navigation hooks

- Stable page slug: `Nodes/Existing/gemy-hapa-project-dragon`
- Suggested node key: `gemy-hapa-project-dragon`
- Link this node from related Cards when a card captures operating wisdom, test-run history, or retrieval instructions.

### High-signal related cards

- [[Cards/Hapa Dev Proto Cards/Cards/dragon-glass-the-monolith-card-1767625417852-mhbfjv|DRAGON GLASS: THE MONOLITH]] — Interface / Spaceship, Apple Silicon / Singularity, Phamiliars / Companions · `card-1767625417852-mhbfjv`
- [[Cards/Hapa Dev Proto Cards/Cards/the-dragonglass-limb-card-1767625417975-2ndaj1|The DragonGlass Limb]] — Apple Silicon / Singularity, Phamiliars / Companions, Sovereign Memory / Roll the Tapes · `card-1767625417975-2ndaj1`
- [[Cards/Hapa Dev Proto Cards/Cards/the-monolith-dragon-glass-reality-card-1767627026713-xz0ha6|The Monolith: Dragon Glass Reality]] — Apple Silicon / Singularity, Phamiliars / Companions, Interface / Spaceship · `card-1767627026713-xz0ha6`
- [[Cards/Hapa Dev Proto Cards/Cards/dragon-glass-gateway-card-1767694775949-qfll0s|Dragon Glass Gateway]] — Trust / Keys / Crypto, Hapa Protocol, Apple Silicon / Singularity · `card-1767694775949-qfll0s`
- [[Cards/Hapa Dev Proto Cards/Cards/dragon-glass-gravity-weave-card-1767694791113-36jn1i|Dragon Glass Gravity Weave]] — Agent Operations / Overwatch, Interface / Spaceship, Hapa Protocol · `card-1767694791113-36jn1i`
- [[Cards/Hapa Dev Proto Cards/Cards/dragon-glass-adaptive-truth-mode-card-1767694791361-wi653s|Dragon Glass: Adaptive Truth-Mode]] — Agent Operations / Overwatch, Interface / Spaceship, Hapa Protocol · `card-1767694791361-wi653s`
- [[Cards/Hapa Dev Proto Cards/Cards/dragon-glass-render-root-card-1767694797081-ztz2za|Dragon Glass Render Root]] — Interface / Spaceship, Hapa Protocol, Apple Silicon / Singularity · `card-1767694797081-ztz2za`
- [[Cards/Hapa Dev Proto Cards/Cards/dragon-glass-feature-affirmation-card-1767694814181-n5j13d|Dragon Glass Feature Affirmation]] — Cymatica / Media Generation, Interface / Spaceship, Hapa Protocol · `card-1767694814181-n5j13d`

### Useful outgoing links

- [[Cards/Hapa Dev Proto Cards/Operational Synthesis|Card-forge operational synthesis]]
- [[Development/Development Tasks Feature States and Gaps|Feature states and gaps]]
- [[Systems/Mechanics Glossary|Mechanics Glossary]]
- [[Canon/Living Canon Map|Living Canon Map]]

<!-- NODE_CAPABILITY_PROFILES -->
## Capability Profiles

- [[Capabilities/By Node/gemy-hapa-project-dragon/developer-workbench-agent-comms|Developer Workbench / Agent Comms]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.

See also: [[Capabilities/Index|Capabilities Index]].

<!-- HAPA-NODE-ICON:START -->
## Node Icon

![gemy-hapa-project-dragon node icon](../../Cards/Node Icon Cards/Media/gemy-hapa-project-dragon/card.svg)

Icon card: [gemy-hapa-project-dragon Icon Card](../../Cards/Node Icon Cards/Cards/gemy-hapa-project-dragon.md)

Icon slug: `gemy-hapa-project-dragon`
<!-- HAPA-NODE-ICON:END -->
