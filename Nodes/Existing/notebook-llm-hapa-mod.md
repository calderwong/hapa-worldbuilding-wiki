---
title: notebook-llm-hapa-mod
type: NotebookLM integration/mod
status: implemented / actively scaffolded
source_path: "$HAPA_DESKTOP_ROOT/notebook-llm-hapa-mod"
scanned_at: 2026-05-18T19:13:42
tags: [name, memory, tasks, keys, thor, lore, vision, card, registry, node]
---

# notebook-llm-hapa-mod

## Feature Demo

<video controls preload="metadata" src="../../Assets/Videos/Node Demos/notebook-llm-hapa-mod-demo.mp4"></video>

## Node Classification

- Type: NotebookLM integration/mod
- Status: implemented / actively scaffolded
- Source path: `$HAPA_DESKTOP_ROOT/notebook-llm-hapa-mod`
- Markers: none detected
- Code files counted: 279
- Markdown docs sampled: 56

## Purpose / Reasoning

| **Privacy & Control** | Self-hosted, your data | Google cloud only | Complete data sovereignty | - **GitHub Container Registry**: `ghcr.io/lfnovo/open-notebook:v1-latest-single`

This node belongs in the Hapa wiki as a distinct capability surface: it either implements a Hapa service, records design/lore for a future service, or provides supporting tooling/infrastructure for the broader local-first Hapa ecosystem.

## Capabilities Observed

- - **GitHub Container Registry**: `ghcr.io/lfnovo/open-notebook:v1-latest-single`
- Explore Open Notebook's advanced capabilities and unique features.
- 3. **Explore Transformations** - Automate common research tasks
- - **Background processing** for time-intensive tasks
- 3. Set as default for specific tasks
- curl -s "${OLLAMA_API_BASE}/api/tags" | jq -r '.models[].name'
- - Smaller models for simple tasks
- - **Multiple Angles**: Ask questions that explore different aspects
- **Specialized Tasks**:
- - **Chat Templates**: Pre-configured chat setups for common tasks

## Lore / History Signals

- | **Privacy & Control** | Self-hosted, your data | Google cloud only | Complete data sovereignty |
- Explore Open Notebook's advanced capabilities and unique features.
- | **Privacy & Control** | Self-hosted, your data | Google cloud only | Complete data sovereignty |
- 3. **Explore Transformations** - Automate common research tasks
- free -h # Check available memory
- # Keep model in memory
- **macOS: Increase memory limits:**
- export OLLAMA_KEEP_ALIVE=5m # Keep models in memory

## Subnodes / Internal Surfaces

- [[Nodes/Existing/notebook-llm-hapa-mod#open-notebook|open-notebook]] — 56 md, 279 code files

## Documentation Anchors

- open-notebook/README.md (21350 chars). Headings: A private, multi-model, 100% local, full-featured alternative to Notebook LM, ⚠️ IMPORTANT: v1.0 Breaking Changes, 🆚 Open Notebook vs Google Notebook LM, Built With, 🚀 Quick Start
- open-notebook/tests/README.md (11 chars)
- open-notebook/scripts/README.md (1730 chars). Headings: Scripts Documentation, export_docs.py, What It Does, Usage, Using Makefile (recommended)
- open-notebook/setup_guide/README.md (636 chars). Headings: Open Notebook - Docker Setup Guide for Beginners
- open-notebook/.pytest_cache/README.md (302 chars). Headings: pytest cache directory #
- open-notebook/open_notebook/utils/README.md (5017 chars). Headings: ContextBuilder, Features, Basic Usage, Simple notebook context, Single source with insights
- open-notebook/frontend/src/components/sources/README.md (3782 chars). Headings: AddSourceDialog Component, Features, Usage, Basic Usage, With Default Notebook
- open-notebook/docs/index.md (6014 chars). Headings: Open Notebook Documentation, 🚀 Getting Started, 📚 **[Getting Started](getting-started/index.md)**, 📖 User Guide, 🎯 **[User Guide](user-guide/index.md)**
- open-notebook/docs/features/index.md (5429 chars). Headings: Features, 🤖 AI & Model Integration, 🧠 **[AI Models](ai-models.md)**, 🎛️ **[Context Management](context-management.md)**, 🔧 **[OpenAI-Compatible Providers](openai-compatible.md)**
- open-notebook/docs/features/ollama.md (15139 chars). Headings: Ollama Setup Guide, Why Choose Ollama?, Quick Start, 1. Install Ollama, 2. Pull Required Models
- open-notebook/docs/user-guide/chat.md (14982 chars). Headings: Chat User Guide, Chat Interface Basics, Starting Your First Chat, Understanding the Chat Layout, Basic Chat Commands and Interactions
- open-notebook/docs/deployment/index.md (5766 chars). Headings: Deployment Guide, 🚀 Quick Start, 📋 Deployment Options, 1. [Docker Deployment](docker.md), 2. [Single Container Deployment](single-container.md)

## Wiki Links

- [[Cards/Index of Cards|Cards]]
- [[Canon/Living Canon Map|Living Canon Map]]
- [[Development/Development Tasks Feature States and Gaps|Development Tasks]]

## Notes for Future Expansion

- Promote stable contracts, endpoints, schemas, and runtime ports into a formal node spec.
- Split mythopoetic lore from implementation facts when a page starts mixing both.
- Add relations to Cards, Phamiliars, Names, and Tasks once this node produces or consumes them.

<!-- NODE_CONTEXT_EXPANSION_V2 -->
## Context Expansion v2

- Inferred node layer: Unsorted / bridge node
- Primary wiki role: bridge implementation evidence, lore rationale, and app-facing retrieval into one navigable node profile.
- Card evidence hits: 5 Hapa Dev Proto cards matched by node/topic keywords.

### Why this node matters

This node should be read in three simultaneous registers:

1. Product capability: what the repository or proposed component can do for Hapa users and agents.
2. Protocol logic: what problem-solution loop it stabilizes inside the Hapa operating system.
3. Lore/canon surface: what symbolic role it plays in the worldbuilding layer, so Phamiliars and future app interfaces have a memorable reason to exist.

### App/navigation hooks

- Stable page slug: `Nodes/Existing/notebook-llm-hapa-mod`
- Suggested node key: `notebook-llm-hapa-mod`
- Link this node from related Cards when a card captures operating wisdom, test-run history, or retrieval instructions.

### High-signal related cards

- [[Cards/Hapa Dev Proto Cards/Cards/open-notebook-sovereignty-card-1767694831466-7pm8u8|Open Notebook Sovereignty]] — Phamiliars / Companions, Interface / Spaceship, Wormhole · `card-1767694831466-7pm8u8`
- [[Cards/Hapa Dev Proto Cards/Cards/open-notebook-deployment-protocol-card-1767694831525-t325cp|Open Notebook Deployment Protocol]] — Interface / Spaceship, Trust / Keys / Crypto, Cymatica / Media Generation · `card-1767694831525-t325cp`
- [[Cards/Hapa Dev Proto Cards/Cards/open-notebook-service-interlink-card-1767694831583-uu5jpz|Open Notebook Service Interlink]] — Interface / Spaceship, Phamiliars / Companions, Governance / Axioms · `card-1767694831583-uu5jpz`
- [[Cards/Hapa Dev Proto Cards/Cards/open-notebook-manifest-card-1767694831704-21bt6t|Open Notebook Manifest]] — Interface / Spaceship, Wormhole, Phamiliars / Companions · `card-1767694831704-21bt6t`
- [[Cards/Hapa Dev Proto Cards/Cards/open-notebook-foundational-weave-card-1767694831772-gmxxqp|Open Notebook Foundational Weave]] — Interface / Spaceship, Cymatica / Media Generation, Wormhole · `card-1767694831772-gmxxqp`

### Useful outgoing links

- [[Cards/Hapa Dev Proto Cards/Operational Synthesis|Card-forge operational synthesis]]
- [[Development/Development Tasks Feature States and Gaps|Feature states and gaps]]
- [[Systems/Mechanics Glossary|Mechanics Glossary]]
- [[Canon/Living Canon Map|Living Canon Map]]

<!-- NODE_CAPABILITY_PROFILES -->
## Capability Profiles

- [[Capabilities/By Node/notebook-llm-hapa-mod/notebook-corpus-synthesis|Notebook / Corpus Synthesis]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.
- [[Capabilities/By Node/notebook-llm-hapa-mod/memory-lore-provenance|Memory / Lore / Provenance]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.
- [[Capabilities/By Node/notebook-llm-hapa-mod/wormhole-ingestion|Wormhole / Ingestion]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.
- [[Capabilities/By Node/notebook-llm-hapa-mod/local-inference-compute|Local Inference / Compute]] — utility, context, canon/lore, architecture/location, and Card evidence for this node.

See also: [[Capabilities/Index|Capabilities Index]].

<!-- HAPA-NODE-ICON:START -->
## Node Icon

![notebook-llm-hapa-mod node icon](../../Cards/Node Icon Cards/Media/notebook-llm-hapa-mod/card.svg)

Icon card: [notebook-llm-hapa-mod Icon Card](../../Cards/Node Icon Cards/Cards/notebook-llm-hapa-mod.md)

Icon slug: `notebook-llm-hapa-mod`
<!-- HAPA-NODE-ICON:END -->
