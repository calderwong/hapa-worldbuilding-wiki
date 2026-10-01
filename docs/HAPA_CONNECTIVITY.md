<!-- HAPA-CONNECTIVITY-DOC:BEGIN -->

## Superseding local observation — 2026-10-01

The inspected Wiki checkout now has configured GitHub and GitLab remotes
(`calderwong/hapa-worldbuilding-wiki` and
`paramation-group1/hapa-worldbuilding-wiki`). The generated June 3 link mode,
79 dirty entries, and remote-creation gate below describe that historical scan;
they are not current worktree or remote-existence facts. Configured remotes do
not establish published branch contents, visibility, transfer integrity, or
approval for a future push. Re-check local Git state before an operation.

# Hapa Connectivity

Generated: 2026-06-03T23:17:21.541Z

This file is a publication-safe cross-link for humans and AIs. It describes how this repo fits into the Hapa system without embedding private local paths, secrets, heavy assets, DB payloads, or generated media.

## Identity

- Node id: `hapa-worldbuilding-wiki`
- Repo name: `Hapa_Worldbuilding_Wiki`
- Hapa system group: `canon/wiki` (Canon / Wiki)
- Target assembly path: `hapa-system/canon/wiki/hapa-worldbuilding-wiki`
- Link mode: `local_workspace_pointer_until_remote_exists`

## Role

This repo is the canonical wiki/content plane for Hapa worldbuilding, operations notes, node pages, and human-readable source truth.

## Reads From

- Hapa ecosystem docs and node manifests.
- Second Brain relation exports or memory summaries when this node needs durable recall.
- Private assets and generated media through `$HAPA_VAULT_ROOT`, not checked-in binaries.

## Writes To

- Source-safe docs, schemas, manifests, or small fixtures that can pass publication preflight.

## Related Hapa Nodes

| Node | Relationship |
| --- | --- |
| `hapa` | Front door and ecosystem map. |
| `hapa_second_brain` | Durable memory, SQLite relation exports, and recall surface. |
| `hapa-overwatch-kanban` | Append-only project board and event protocol. |
| `hapa-quest-keeper` | Consolidated Quest board overview and board coverage audit. |

## Shared Control Surfaces

- `hapa`: front door, operator map, and ecosystem entry point.
- `Hapa_Worldbuilding_Wiki`: canonical human-readable lore, operations, and node documentation.
- `hapa_second_brain`: durable memory, relation exports, and local-first recall surface.
- `hapa-overwatch-kanban`: append-only board/event protocol for node work.
- `hapa-quest-keeper`: consolidated board overview and app coverage audit.
- `$HAPA_VAULT_ROOT`: private companion root for heavy assets, runtime DBs, generated media, and relation exports.

## Publication Boundary

- Publication strategy: `publish_source_with_vault_pointers`
- Publication wave: `wave_3_large_dirty_or_archive`
- Current assembly gate: `local_pointer_after_review`

Source code, docs, schemas, and tiny fixtures are Git candidates after preflight. Runtime DBs, WAL/SHM files, local tokens, generated media, model weights, logs, app bundles, and vault exports stay out of public Git and should be represented by pointer manifests or rebuild instructions.

## Open Gates

- Review 79 dirty working-tree entries before pinning.
- Choose GitHub owner, repo name, and private/public visibility before remote creation.

## Safe Next Commands

- `git status --short`
- `Apply vault pointer manifests only after vault copy and hash verification.`
- `Commit only intentional docs/source changes after reviewing the dirty worktree.`
- `Choose GitHub owner, repo name, and private/public visibility before remote creation.`
- `Run gitleaks/history scan before public release.`
- `Do not move repos, create remotes, push, purge, copy heavy assets, or rewrite history without the matching approval gate.`

## Verification

Run the fastest local checks that exist for this repo before publication or assembly:

```bash
git status --short
```

<!-- HAPA-CONNECTIVITY-DOC:END -->
