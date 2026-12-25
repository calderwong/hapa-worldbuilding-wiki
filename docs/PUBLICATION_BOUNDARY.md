# Hapa Wiki Publication Boundary

`Hapa_Worldbuilding_Wiki` is the source-facing map of Hapa canon, nodes, protocols, cards, names, operations notes, and provenance. It should publish portable Markdown, small source-facing manifests, source diagrams, and helper scripts while keeping the heavy companion corpus outside Git.

## Git Source Package

Git candidates after preflight:

- Curated Markdown pages under `Canon/`, `Capabilities/`, `Development/`, `Nodes/`, `Operations/`, `Opportunities/`, `Protocols/`, `Skills/`, `Systems/`, `Names/`, `Avatars/`, `Character Sheets/`, and top-level wiki docs.
- Small schema, graph, and source-facing JSON files that are needed for readers or apps to understand relationships.
- Small SVG diagrams and source-facing visual indexes.
- Tiny helper scripts that regenerate wiki pages or validate source manifests.
- Pointer manifests that name vault collections, expected paths, content hashes, source systems, and rebuild commands.

Source docs should use `$HAPA_*` path tokens from `docs/PATH_TOKENS.md` instead of private absolute checkout paths.

## Companion / Vault Material

Keep these out of public Git:

- `Raw/` payloads such as NotebookLM exports, ChatGPT exports, YouTube transcripts, Hypercore snapshots, app indexes, raw card snapshots, relation exports, and generated JSONL files.
- Runtime DBs, SQLite files, WAL/SHM files, RocksDB/Hypercore storage snapshots, queue logs, local locks, generated app indexes, and large manifests.
- `Assets/` thumbnails, images, videos, audio, generated media, rendered prompt outputs, PDFs, and binary artifacts.
- Large generated CMS exports and generated assignment maps such as `Avatar Skill CMS/_data/` and `Avatar Skill CMS/Assignments/`.
- Data-URI/base64-heavy generated Markdown cards, legacy generated OG card pages, and other pages whose primary payload is embedded media.
- Live `.env` files, tokens, private keys, credential JSON, bearer-token examples, and local-only auth state.

Represent companion material with a pointer manifest, source citation, content hash, or rebuild instruction instead of checking the payload into this repo.

### Current curated-page ignore posture

The current `.gitignore` also excludes broad curated areas such as `Operations/`, `Capabilities/`, `Skills/`, and most `Nodes/Existing/` pages. Those Markdown pages are useful local Wiki/Second Brain/viewer inputs, but they are not automatically Git publication candidates under the present rules. For example, `.hapaCatalog` is locally documented by `Nodes/Existing/hapa-catalog-node.md`, its capability pages, and `Operations/Hapa Catalog API CLI UI Protocol Surface Matrix.md`; the tracked `Nodes/Index.md` is their source-facing navigation anchor.

Do not force-add an ignored curated page merely to make it appear in a push. A publication pass must first choose one of two explicit routes: narrowly allow and review the portable Markdown page, or add a small tracked pointer manifest containing its vault-relative identity, source owner, content hash, and rebuild/index command. This decision must preserve the same source/runtime/privacy boundary as the owning node.

## Assembly Position

Current intended route:

- Source package: this repository on GitHub, always current.
- Companion content: `$HAPA_VAULT_ROOT/wiki/...` with stable collection manifests and hashes.
- App consumer: `$HAPA_WIKI_VIEWER_ROOT` reads the source package plus vault manifests; it should not require raw payloads to boot.
- Heavy transfer: Hypercore should transfer vault collections, not Git history.

Code and documentation sync to GitHub with every commit, without a gate. What is listed as excluded above is data and stays. The rule: [Code, documentation and data](https://github.com/calderwong/hapa/blob/main/docs/CODE_DOCS_AND_DATA.md). Rewriting history, purging files, copying the vault and Hypercore transfers still need a word.

## Verification

For this source-pointer checkout, validate the tracked collection manifest with
`python3 -m json.tool manifests/wiki-vault-collections.json` and check the diff.
The historical full-vault helper below is absent here; do not restore raw/private
payloads just to run it.

Historical full-vault checks before commit:

```bash
python3 -m py_compile Raw/hapa-dev-proto-card-snapshot/build_card_wiki_vector.py
git diff --check
```

Publication checks before a clean import or remote:

```bash
git status --short --ignored
gitleaks protect --staged --redact --exit-code 1
```

Then prove the HEAD archive has no raw private paths, runtime/env/DB/dependency payloads, oversized assets, or secret findings.
