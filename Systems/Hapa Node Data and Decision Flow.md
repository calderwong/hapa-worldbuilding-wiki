---
title: Hapa Node Data and Decision Flow
status: working map
created: 2026-05-27
updated: 2026-05-27
type: system-map
source:
  - $HAPA_OVERWATCH_ROOT/ecosystem/WORKSPACE_INVENTORY.md
  - $HAPA_OVERWATCH_ROOT/ecosystem/STATUS_BOARD.md
  - Kanban parent summaries for 2026-05 repository docs/licensing/wiki normalization pass
  - Nodes/Existing, Capabilities, Systems, and Development wiki pages
---

# Hapa Node Data and Decision Flow

This page is the current global flowchart for how data, decisions, provenance, and feedback move through the local Hapa node ecosystem.

Scope: this is an architecture and maintenance map, not a live health report. Runtime status still belongs in `.Overwatch/ecosystem/STATUS_BOARD.md`, node-local READMEs/CAMPFIRE files, and fresh `/health`, `/capabilities`, or self-test evidence.

Related pages:

- [[README|Hapa Worldbuilding Wiki Seed]]
- [[Nodes/Index]]
- [[Capabilities/Index]]
- [[Capabilities/Capability Node Matrix v1]]
- [[Systems/Hapa Documentation Connection Map]]
- [[Development/Repository State Matrix]]
- [[Development/Hapa Dev Proto Documentation Index]]
- [[Development/Hapa Wiki Viewer App]]

## Executive claim

Hapa's current node ecosystem is best treated as a local-first mesh with several separate source-of-truth boundaries:

1. Human/canon truth lives in Markdown wiki pages, source notebook records, MassiveHistory chunks, and explicit repo documentation.
2. Operational truth lives in node-local repositories, `.Overwatch` inventory/status/runbooks, and node self-test output.
3. Event truth for app/work queues often lives in Hypercore or append-only logs, with SQLite as a rebuildable projection.
4. Generated artifact truth lives in asset folders plus manifests, not in chat/UI state alone.
5. Decisions become trustworthy only after they round-trip through verification, documentation, and a receiving surface: wiki page, node README/CAMPFIRE, task card, test report, or app manifest.

## Mermaid overview

```mermaid
flowchart TD
  %% Human and planning layer
  Human[Human operator / Calder]
  Agents[Hapa agents: Truth, Love, Conviction, Hermes workers]
  Tasks[Task systems: Hermes Kanban, Hapa Open Tasks Node]
  Chat[Hapa Chat / Campfire rooms]

  %% Source/canon layer
  Wiki[Hapa Worldbuilding Wiki\nMarkdown, wikilinks, graph seeds]
  Notebook[NotebookLM exports and source reviews]
  Massive[MassiveHistory chunks\n341 chunks / 9,667 pages]
  Overwatch[.Overwatch knowledgebase\ninventory, status board, runbooks]
  RepoDocs[Node repos\nREADME, CAMPFIRE, LICENSE, SECURITY]

  %% Workbench and app layer
  HapaAG[Hapa AG / hapa-dev-proto\noperator workbench]
  Viewer[hapa-wiki-viewer\nlocal wiki UI/search]
  Lance[hapa-lance-node\nindexes, projections, embeddings]
  Telemetry[hapa-telemetry-node\ndiscovery, health, capabilities]
  Registry[hapa-agent-registry-node\nagent/avatar registry and jobs]

  %% Capability nodes
  Keys[hapa-keys-node\nlocal credential vault]
  Crypto[hapa-crypto-node\nidentity, hashes, encryption]
  LLaDA[hapa-llada-node\nlocal LLM inference]
  Lore[hapa-lore-node\nchronicle and canon API]
  Anvil[hapa-anvil-node\ncard standards/evaluate/forge]
  Media[Hapa MLX Station / Media Hub\nimage and media generation]
  Avatar[hapa-avatar-node\navatar/phamiliar variants]
  Song[hapa-song-registry\nsongs, stems, lyric timings]
  Lumina[Hapa LuminaStem / Cymatica\nstems to 3D/spatial artifacts]
  Janus[Hapa Janus / Spaceship Desktop\nworld state and desktop shell]
  Consul[Consul Node Proto\nwarden/heap/river proofs]

  %% Artifact layer
  Cards[Cards and capability pages]
  Assets[Generated assets\nimages, video, audio, manifests]
  SQLite[SQLite projections and local indexes]
  Hypercore[Hypercore / append-only event logs]

  Human -->|intent, review, priorities| Tasks
  Human -->|chat, feedback, files| Chat
  Agents -->|research, edits, tests| Tasks
  Tasks -->|assigned work and handoffs| Agents
  Chat -->|shared context and attachments| Wiki

  Notebook -->|source notes and synthesis| Wiki
  Massive -->|chunk refs and evidence| Wiki
  RepoDocs -->|verified node facts| Wiki
  Overwatch -->|inventory/status/runbooks| Wiki
  Wiki -->|canon, node map, task specs| Agents
  Wiki -->|content source| Viewer
  Wiki -->|chunks and metadata| Lance

  HapaAG -->|cards, workspace state, pipelines| Hypercore
  Hypercore -->|rebuildable projection| SQLite
  SQLite -->|fast lookup/search/RAG| HapaAG
  HapaAG -->|docs/source mirror and card snapshots| Wiki
  HapaAG -->|debug/status when enabled| Telemetry

  Telemetry -->|health/capability observations| Overwatch
  Telemetry -->|node discovery and launcher facts| HapaAG
  Registry -->|agent records and avatar jobs| HapaAG
  Registry -->|agent/job provenance| Wiki

  Keys -->|tokens for authenticated local nodes| Telemetry
  Keys -->|tokens for generation/provider nodes| Media
  Keys -->|tokens for inference/provider nodes| LLaDA
  Crypto -->|hash/sign/encrypt/identity support| HapaAG
  Crypto -->|integrity evidence| Wiki

  LLaDA -->|local completions and summaries| Agents
  LLaDA -->|draft text/canon proposals| Wiki
  Lore -->|daily progress, wisdom, canon entries| Wiki
  Wiki -->|canon context| Lore

  Wiki -->|raw cards, canon, standards| Anvil
  Anvil -->|evaluated/forged cards and artifacts| Cards
  Cards -->|wiki pages and app manifests| Wiki
  Cards -->|play/workbench data| HapaAG

  Wiki -->|prompts, references, canon brief| Media
  Media -->|generated visual/audio assets| Assets
  Avatar -->|Phamiliar/avatar variants| Assets
  Song -->|song/stem registries and timing data| Assets
  Lumina -->|3D/spatial music artifacts| Assets
  Assets -->|provenance + embeds| Wiki
  Assets -->|playable/renderable artifacts| Viewer
  Assets -->|media cards and embodiment surfaces| HapaAG

  Janus -->|world events/snapshots| Wiki
  Janus -->|desktop/world UI context| HapaAG
  Consul -->|guardrails, proof harnesses, environment-up checks| Overwatch
  Consul -->|standards/proof language| Wiki

  Wiki -->|drift questions and missing links| Tasks
  Overwatch -->|status drift and repo changes| Tasks
  Tasks -->|maintenance pass updates| RepoDocs
  Tasks -->|maintenance pass updates| Wiki
```

## Source-of-truth boundaries

| Boundary | Source of truth | Projection / interface | Do not overclaim |
|---|---|---|---|
| Canon and worldbuilding | Markdown wiki pages, source notebooks, MassiveHistory chunk refs, explicit synthesis pages | `hapa-wiki-viewer`, graph seeds, Obsidian wikilinks, generated indexes | A generated index or viewer search result is not canon unless the linked source page supports it. |
| Node existence and role | Node-local repo README/CAMPFIRE/SECURITY/LICENSE plus wiki node page | `.Overwatch` inventory, `Nodes/Index`, capability matrix | A wiki page can summarize a node, but runtime health needs fresh validation. |
| Runtime health | Node self-test, `/health`, authed `/capabilities`, smoke tests, status board timestamps | Telemetry node, `.Overwatch/ecosystem/STATUS_BOARD.md` | Old `VERIFIED` labels decay; if no recent check exists, mark unverified or stale. |
| App/event state | Hypercore or node append-only event log where present | SQLite projections, UI state, JSON manifests | SQLite is usually a cache/projection unless a node explicitly declares it canonical. |
| Secrets | Hapa Keys Node, `.node_token`, operator environment, local secret files | Authenticated bearer-token requests | Never write raw secrets into wiki, task metadata, README examples, screenshots, or generated assets. |
| Identity/integrity | Hapa Crypto Node, repo commits, hashes, signatures, provenance manifests | Wiki changelogs, SECURITY notes, audit reports | Hashes/signatures only prove a specific artifact, not a broad claim about all data. |
| Generated media | Asset directories and manifests with prompts/inputs/provider/model provenance | Wiki embeds, cards, viewer media rendering, app manifests | A rendered image/video/audio file needs its source prompt/input and storage path recorded. |
| Tasks and decisions | Hermes Kanban, Hapa Open Tasks Node, comments/handoffs, repo commits | README/CAMPFIRE updates, wiki maintenance pages, status board | A chat decision is incomplete until captured in a durable task, doc, or commit. |

## Decision flow

1. Intent enters through human direction, Hapa Chat/Campfire, a Kanban card, or a repo-local TODO.
2. Truth-style sharpening separates known facts, assumptions, unknowns, tests, and source boundaries.
3. The responsible node or repo is chosen by capability:
   - Knowledge/canon: wiki, Lore Node, LLaDA for local draft assistance, Lance for retrieval/indexing.
   - Tasking/status: Hermes Kanban, Open Tasks Node, Telemetry, Overwatch status board.
   - Card standardization: Anvil, Cards pages, Hapa AG card libraries.
   - Media embodiment: MLX Station/Media Hub, Avatar Node, Song Registry, LuminaStem/Cymatica.
   - Security/identity: Keys Node and Crypto Node.
   - World/desktop simulation: Janus World Node and Spaceship Desktop Hijack.
4. Work produces an artifact: code change, wiki page, manifest, generated media, card, status update, or test output.
5. Verification checks the narrow claim: compile/test/self-test, `/health`, `/capabilities`, manifest JSON parsing, wiki link checks, or human review.
6. The result is reflected back into the durable map: node README/CAMPFIRE, wiki node page, capability matrix, Overwatch inventory/status board, and any relevant task handoff.
7. Drift becomes a new task rather than hidden uncertainty.

## Capability routing map

| Need / question | Primary node(s) | Durable output |
|---|---|---|
| What nodes exist and what do they claim? | `.Overwatch`, [[Nodes/Index]], node-local README/CAMPFIRE | Updated inventory, node page, capability matrix |
| Is a node currently healthy? | Hapa Telemetry Node, node CLI/self-test, status board | Status board timestamp and verification note |
| What is canonical Hapa lore/canon? | Hapa Worldbuilding Wiki, Hapa Lore Node, source notebooks | Markdown page with source links/changelog |
| How do we retrieve related cards/pages quickly? | Hapa AG, Hapa Lance Node, wiki viewer index | SQLite/Lance/index manifests, generated graph seeds |
| How do raw cards become standard artifacts? | Hapa Anvil Node, Cards pages, capability pages | Evaluated/forged card pages and artifact records |
| How do prompts become images/audio/video? | Hapa MLX Station, Media Hub, ComfyUI/LTX, Avatar Node, Song Registry | Asset folder, manifest, wiki embed, provenance note |
| How are credentials and identity protected? | Hapa Keys Node, Hapa Crypto Node, SECURITY.md files | Auth boundary docs, token storage, hashes/signatures |
| How does world state evolve? | Janus World Node, Spaceship Desktop, Hapa AG | Event log, snapshot, wiki/world page update |
| How do humans and agents coordinate? | Hermes Kanban, Hapa Open Tasks Node, Hapa Chat/Campfire | Task comments, handoffs, README/CAMPFIRE/wiki updates |

## Feedback loops

### Documentation loop

Repo change -> README/CAMPFIRE/SECURITY update -> wiki node page -> capability/index link -> Overwatch inventory/status board -> next task.

### Runtime loop

Node start/check -> `/health` + `/capabilities` + smoke/self-test -> Telemetry/status board -> wiki verification note if the result changes a durable claim.

### Canon loop

Source notebook/MassiveHistory/repo evidence -> wiki synthesis -> Lore entry or card -> Anvil evaluation if card-like -> app/viewer index -> human/agent review -> revised wiki page.

### Media loop

Prompt/canon brief -> generation node -> asset + manifest -> wiki/card embed -> viewer/Hapa AG surface -> human selection/rejection -> prompt/process refinement.

### Task loop

Drift or opportunity -> Kanban/Open Tasks card -> worker/repo change -> verification -> handoff -> global map/index update.

## Maintenance process

Run this process whenever a repo doc, node capability, port/auth boundary, source-of-truth boundary, generated manifest, or verification status changes.

1. Identify the changed surface.
   - Repo-local docs: README, CAMPFIRE, SECURITY, LICENSE, package manifests, runbooks.
   - Wiki surfaces: node page, capability page, system map, development note, README/index.
   - Operations surfaces: `.Overwatch/ecosystem/WORKSPACE_INVENTORY.md`, `.Overwatch/ecosystem/STATUS_BOARD.md`, task inbox/runbooks.
2. Classify the change.
   - New node or retired node.
   - Capability added/removed/renamed.
   - Port/auth/trust boundary changed.
   - Source-of-truth boundary changed.
   - Generated artifact or manifest format changed.
   - Verification status changed.
3. Update the local source first.
   - Runtime implementation changes should be reflected in the node repo README/CAMPFIRE/SECURITY before the wiki overclaims them.
   - Canon/source changes should be reflected in the wiki page with source links before app indexes depend on them.
4. Update this page if the change alters any arrow, node, boundary, or maintenance rule.
5. Update indexes as needed.
   - [[README|Wiki README]] for global entrypoints.
   - [[Nodes/Index]] for node additions or moves.
   - [[Capabilities/Index]] and [[Capabilities/Capability Node Matrix v1]] for reusable powers.
   - `.Overwatch/ecosystem/WORKSPACE_INVENTORY.md` for repo/node inventory changes.
   - `.Overwatch/ecosystem/STATUS_BOARD.md` for runtime validation changes.
6. Reflect on drift with the questions below.
7. Run verification and record the narrow result.

### Drift reflection questions

- Did a UI, SQLite DB, generated index, or chat thread start acting like a source of truth when the durable source is elsewhere?
- Does the wiki claim a node is verified when the latest evidence only proves docs compile, JSON parses, or help text prints?
- Did a port, bearer-token rule, host binding, or secret boundary change?
- Did a generated asset lose prompt/input/model/path provenance?
- Did a new node duplicate an existing capability without a routing note?
- Did a task finish without updating the receiving README, wiki node page, capability page, or Overwatch status row?

### Verification checklist for this map

Minimum cheap checks after editing this page:

```bash
cd $HAPA_WIKI_ROOT
python3 - <<'PY'
from pathlib import Path
import re
for rel in [
    'README.md',
    'Systems/Hapa Node Data and Decision Flow.md',
    'Nodes/Index.md',
    'Capabilities/Index.md',
    'Capabilities/Capability Node Matrix v1.md',
]:
    p = Path(rel)
    assert p.exists(), f'missing {rel}'
    text = p.read_text()
    assert text.strip(), f'empty {rel}'
print('ok: key wiki files exist and are non-empty')
text = Path('Systems/Hapa Node Data and Decision Flow.md').read_text()
fence = '`' * 3
assert text.count(fence) % 2 == 0, 'unbalanced fenced code blocks'
assert fence + 'mermaid' in text
assert 'flowchart TD' in text
assert '## Maintenance process' in text
print('ok: flowchart and maintenance sections present')
PY
```

Optional stronger checks:

- Rebuild or refresh the wiki viewer index if the viewer workflow is in scope.
- Run a link checker that understands Obsidian wikilinks.
- Re-read `.Overwatch/ecosystem/WORKSPACE_INVENTORY.md` and `STATUS_BOARD.md` and compare each core service against this map.
- For any runtime-status claim, run the node's documented `/health`, `/capabilities`, or self-test command before marking it verified.

## Five-vector Truth pass

- Possibility: the mesh can support robust human/agent collaboration if each output has a durable receiving surface and each projection names its source.
- Absolute: raw secrets must never be moved into wiki pages, task metadata, screenshots, or public docs; source-of-truth boundaries must be stated before claims are trusted.
- Relative: if a node's self-test/capabilities check is fresh, then status-board claims may be treated as operational; otherwise treat runtime health as stale or unknown.
- Probability: based on the 2026 docs/licensing/wiki normalization summaries, the strongest current invariant is documentation/provenance convergence, while the weakest is live multi-node runtime certainty.
- Impossibility: if only a UI screenshot, old README, or generated projection exists, then it is not enough to assert current runtime health.

## Next sharpening tests

1. Compare this map against every node row in `.Overwatch/ecosystem/STATUS_BOARD.md` after the next live telemetry sweep.
2. Add machine-readable relation edges if the wiki/app graph needs to route `consumes`, `produces`, `registers-with`, `reports-to`, `secures`, `renders`, `embodies`, and `remembers` relationships.
3. Decide whether `.Overwatch` or this wiki is the canonical home for the global node-flow diagram, then keep the other as a linked mirror rather than a divergent duplicate.
