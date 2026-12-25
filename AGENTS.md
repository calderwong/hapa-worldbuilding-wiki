# Hapa Worldbuilding Wiki Agent Guide

## Storage placement and bounded working sets — 2026-10-29

Before storage-affecting designs, read
[Storage Placement and Bounded Working Sets](Operations/Storage%20Placement%20and%20Bounded%20Working%20Sets.md).
Lineage is not repeated payload copying. Full Silicon Nexus media belongs
externally; local previews/cache/scratch require shared byte caps. Wiki pages
hold provenance and pointers, not duplicate media. Runtime adoption is separate.

## Common Hapa grounding

For Hapa work, read `$HAPA_FRONT_DOOR_ROOT/docs/HAPA_SHARED_GROUNDING.md`, then
`docs/AGENT_START.md` in that root. Understand the intentions, protocol purposes
and invitation to contribute or challenge before task-specific retrieval.
`docs/PROTOCOL_AWARENESS.md` distinguishes exact revision/context exposure from
internalization. Changed or uncertain context requires reading again; current
instructions and gates always win. The Wiki remains the canon/source owner.

<!-- HAPA_ECOSYSTEM_AGENT_CONTEXT_START -->
## Ecosystem stage and claim discipline

- Treat this repository's Hapa-facing work as **First Pass / Prototype Stage** unless the owning docs explicitly declare a narrower, evidence-backed maturity for the capability in scope. Never imply a general stability, compatibility, availability, support, or production-readiness guarantee.
- `Core` means important to current ecosystem operation, not production-ready. Preserve explicit local states such as released, verified, MVP, scaffold, deprecated, or archive/reference, and keep each claim bounded to its evidence.
- Use Hapa as an artist kit: apps/nodes are work surfaces or specialized paints, Cards/Decks are reusable swatches and recipes, agents are paintbrushes, and protocols keep the canvas attributable and reversible. Begin from the nearest existing app, Card, agent pattern, or protocol as a jump-off point; inspect it, adapt it, verify it, and write useful evidence back.
- Preserve origin ownership, custody, authority, privacy, licenses, upstream attribution, and lineage. Hapa presence or integration never transfers upstream ownership.
- The open invite to for-profit and nonprofit teams is exploratory. Do not imply partnership, endorsement, acceptance, compatibility, decentralization, funding, nonprofit status, commerce capability, or commercial terms without separate evidence and explicit human approval.
- Canonical guidance: `$HAPA_FRONT_DOOR_ROOT/docs/ECOSYSTEM_STAGE_AND_PARTICIPATION.md` ([public copy](https://github.com/calderwong/hapa/blob/main/docs/ECOSYSTEM_STAGE_AND_PARTICIPATION.md)).
<!-- HAPA_ECOSYSTEM_AGENT_CONTEXT_END -->

**Ecosystem entry reminder:** The wiki is the deep canon layer. For the running services map, practical quickstart (including nodes that feed or consume wiki content), architecture, glossary, and fleet visualization, go to the **Hapa front door** first:

- `$HAPA_DESKTOP_ROOT/hapa/README.md`
- `docs/NEW_AGENT_QUICKSTART.md`
- `docs/ECOSYSTEM_ARCHITECTURE.md`, `docs/GLOSSARY.md`, `docs/BLACK_HORIZON_FLEET_OPERATOR_GUIDE.md`

## Node Role

`Hapa_Worldbuilding_Wiki` is the canonical Markdown/Obsidian source map for Hapa lore, nodes, names, cards, protocols, source provenance, operational notes, and app-facing manifests. It is content infrastructure, not an app runtime, and it should publish with vault pointers rather than heavy payloads.

## Source Of Truth

- `README.md` is the current wiki entrypoint and explains the vault role.
- `Canon/`, `Systems/`, `Protocols/`, `Operations/`, `Nodes/`, `Cards/`, `Names/`, and `Development/` hold authored or curated knowledge.
- `Raw/` contains imported/exported source material and generated manifests; keep bulky/raw copies in `$HAPA_VAULT_ROOT/wiki/`.
- `Assets/` and related media folders contain visual/source assets that should be vault payloads with pointer references in Git.
- `SECURITY.md` defines pre-publication secret checks and private data boundaries.
- `docs/PUBLICATION_BOUNDARY.md`, `docs/VAULT_COLLECTIONS.md`, and `manifests/wiki-vault-collections.json` define what is safe Git source versus companion/vault material.
- `docs/PATH_TOKENS.md` defines portable root tokens used instead of private checkout paths.
- The sibling app `$HAPA_WIKI_VIEWER_ROOT` owns local UI/runtime behavior.

## Safe Edit Boundaries

- Preserve Obsidian wikilinks, frontmatter, source paths, provenance notes, and generated manifest relationships when editing pages.
- Clearly label technical fact, lore, metaphor, speculation, generated synthesis, and source-derived claims.
- Do not commit private raw exports, credentials, local DB sidecars, large storage snapshots, generated media, model artifacts, or personal source material unless a review task marks them safe.
- Keep companion material represented through pointer manifests, vault collection ids, source citations, content hashes, or rebuild instructions.
- Prefer adding new notes or indexes over rewriting history-heavy pages without a reason.
- Keep node notes linked back to the relevant repo, Quest board, wiki index, and vault collection when available.

## Hapa Connectivity

- Reads NotebookLM/source exports, repo audits, cards, generated graph seeds, operations notes, and human-authored canon.
- Produces linked Markdown pages, node indexes, canon summaries, graph seeds, asset indexes, and retrieval inputs for `hapa-wiki-viewer`, `hapa-lance-node`, and `hapa_second_brain`.
- Related nodes: `hapa`, `.Overwatch`, `hapa-wiki-viewer`, `hapa-lance-node`, `hapa-lore-node`, `hapa-anvil-node`, `hapa-quest-keeper`, and `hapa-overwatch-kanban`.
- Heavy raw sources, generated written corpora, relation DBs, and generated media should move to `$HAPA_VAULT_ROOT/wiki/` with stable manifest pointers left in wiki pages.

## Completion Commit Protocol

- A source or documentation task is not complete until its intended changes are verified and recorded in a focused commit.
- Before committing, inspect the worktree and staged diff, then stage only the files intended for the task.
- Never commit credentials, runtime databases, logs, generated media, build outputs, private payloads, or workstation-specific absolute paths.
- Use a focused commit message, preserve the repository's configured identity, and never rewrite global Git identity settings.
- Push what you commit, at once. Code and documentation always sync to this repository's home on GitHub, public or private, and nobody asks Calder about it. Data that a running copy made follows `.hapa/sync.json`; without a rule it stays. Keys never go. Never force. The rule: [Code, documentation and data](https://github.com/calderwong/hapa/blob/main/docs/CODE_DOCS_AND_DATA.md).
- If required verification fails, the task is not complete: keep the failure visible and report the blocker.

## Verification

This source-pointer checkout omits the `Raw/` payloads and generated files in
the historical full-vault example below. For source-only documentation work,
validate `manifests/wiki-vault-collections.json` with `python3 -m json.tool`,
check changed local link targets and run `git diff --check`. The commands below
remain a reference for the original complete vault, not a reason to copy private
material into this checkout or claim that an omitted helper was tested.


```bash
python3 -m py_compile Raw/hapa-dev-proto-card-snapshot/build_card_wiki_vector.py
python3 - <<'PY'
import json
from pathlib import Path
for name in [
    'Raw/app-index/hapa-wiki-viewer-index.json',
    'Raw/hapa-dev-proto-card-snapshot/hapa_dev_proto_card_manifest.json',
    'Systems/cards_graph_seed.json',
]:
    with Path(name).open() as f:
        json.load(f)
    print(f'ok {name}')
PY
```

Before a commit, look at the source candidates after `.gitignore`, and see that ignored vault material is represented by pointer manifests rather than Git payloads.


## New Application Build Gate

Whenever an agent picks up, resumes, or receives a handoff for a new application build task, it MUST complete this gate before implementation:

1. Re-read `$HAPA_FRONT_DOOR_ROOT/docs/HAPA_PROTOCOL_STANDARDS.md` on every pickup, resume, or handoff; a prior task review does not carry forward.
2. Confirm the intended app root and repository boundary. Every new standalone app MUST be initialized as its own Git repository before implementation files are created. If the app intentionally belongs in a monorepo, verify that the app path is tracked by that repository before implementation; do not create an accidental nested repository.
3. Inspect `git status --short --branch`, then establish or update the app README and `AGENTS.md` so Hapa standards remain visible inside the repository.
4. Record the standards review and verified repository root in the task, handoff, session note, or append-only board evidence.

## Process Boundary Safety Gate

Before executing any new or changed process, worker, shell, or thread path, read `$HAPA_FRONT_DOOR_ROOT/docs/PROCESS_BOUNDARY_SAFETY.md` and statically review the spawn graph.

- Make the executable/module, arguments, inherited environment, role, maximum fan-out/depth/retries, timeouts, and cleanup owner explicit.
- Node `fork()` workers use `execArgv: []` or a documented allowlist and a worker-role recursion sentinel; do not blacklist a single parent flag and leave paired executable input behind.
- Create children inside a cleanup boundary and use bounded cooperative shutdown, termination, and force-kill.
- Do not invoke a forking/spawning module through `node -e`, `python -c`, or another inline evaluator.
- If the command stalls, inspect its process tree and temporary footprint before retrying.
- A pass includes return to the pre-run process/temp-path baseline with zero unowned descendants and a durable task/Card, postmortem, or Second Brain writeback.

<!-- HAPA_REQUIREMENT_BATCH_PILOT_V1 -->
## Requirement completion workflow pilot — 2026-09-06

For Echo Album continuation, read `$HAPA_FRONT_DOOR_ROOT/docs/REQUIREMENT_COMPLETION_BATCH_PILOT.md` and `$HAPA_AVATAR_BUILDER_ROOT/docs/ECHO_WORKFLOW_PILOT.md` before choosing work. Calder authorized coherent requirement batches with targeted checks during implementation and broad acceptance at the completed batch boundary. The method is **active-pilot**, not proven ecosystem-wide. Preserve required coverage, source integrity, process safety, human gates and existing mutation authority. Update the app's pilot state at meaningful batch events and append short postmortems; do not rerun broad suites merely because a checkpoint changed. Documentation-only methodology changes use document/link/schema/retrieval verification. See the canonical method for evidence reuse, failure escalation and adoption scope.

## Every-cycle delivery efficiency — 2026-11-05

Every work cycle, reassess build order against the full requested outcome,
missing behavior and actual dependencies. Change priorities when evidence warrants.
Explicitly challenge acceptance-testing perfectionism on unfinished workflows,
repeated tests of locked requirements, and telemetry/documentation detours.
Build the missing end-to-end behavior; use targeted checks while building and
broad acceptance at the completed boundary. Reuse valid evidence. Before an
expensive rerun, name the relevant change, failure, freshness requirement or
uncovered final gate that invalidated it. Unrelated edits and context changes
alone do not invalidate a passed requirement. Keep the decision brief in the
existing handoff; no new audit, tracker or mandatory report per cycle.

Canonical rule: [[Operations/Hapa Protocol Standards#Every-cycle delivery efficiency — 2026-11-05]].

## Durable task authorization — 2026-11-08

Reuse the existing authorization for the same task. When permission is
actually needed, request a durable session/project grant or narrow reusable
command prefix, bundle related access, and keep executable/helper paths stable.
Do not ask again for each poll, batch, restart or context continuation. Preserve
the grant's confirmed scope/duration and original authorization in the existing
handoff without secrets. New scope, revocation, actual expiry and mandatory
action-time controls remain distinct reasons to ask; explain the exact reason.
Do not claim persistence that the platform has not confirmed or weaken controls
to suppress prompts. See Hapa Protocol Standards, **Durable task authorization —
2026-11-08**. This adds no new approval gate or recurring audit.
