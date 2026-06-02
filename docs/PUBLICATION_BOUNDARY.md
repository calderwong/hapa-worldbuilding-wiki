# Hapa Worldbuilding Wiki Publication Boundary

`Hapa_Worldbuilding_Wiki` is the canon/content knowledge graph for Hapa. It is valuable because it preserves relationships, provenance, and narrative context, but most of its weight is content and artifact state rather than source code.

## Git Source Package

Keep the publication source package small and portable:

- `README.md`, `AGENTS.md`, `SECURITY.md`, `NOTICE.md`, `LICENSE`, and `docs/`.
- Node entry anchors such as `Nodes/Index.md` and `Nodes/Existing/Hapa Worldbuilding Wiki.md`.
- Small schemas, manifests, and pointer docs that explain how another node reads the wiki.
- Rebuild instructions, collection manifests, content hashes, and vault-relative paths.

Use `$HAPA_*` tokens from `docs/PATH_TOKENS.md`; do not commit private absolute checkout paths.

## Companion / Vault Material

Route these to `$HAPA_VAULT_ROOT/wiki/` or a Hypercore transfer batch:

- Raw NotebookLM, ChatGPT, YouTube, Suno, Overwatch, Hapa Dev Proto, and repository-scan exports.
- Generated Markdown corpora, notebook reviews, card pages, source mirrors, provenance mirrors, and massive-history pages.
- Media, thumbnails, screenshots, SVG/PNG/JPG files, videos, audio, PDFs, and generated visual assets.
- SQLite databases, WAL/SHM sidecars, JSONL dumps, graph seeds derived from private exports, and artifact-library projections.
- Avatar/character sheets and other personal or identity-rich content unless an operator marks a curated subset publishable.

## Pointer Contract

When a Git doc points into the companion vault, include:

- Vault-relative collection path.
- Source node or export name.
- Content hash or manifest ID when available.
- Sensitivity label: public-doc, private-canon, private-personal, generated-media, runtime-db, or raw-export.
- Reader expectation: rebuildable, copied payload, or live local-only source.

## Current Publication Position

- Current Git route: private-first source package or clean import after final preflight.
- Current vault route: keep raw/content/media payloads local until the vault root and Hypercore custody decisions are approved.
- Current GitHub rule: no real remotes, pushes, issues, history rewrites, asset moves, DB moves, vault copies, or Hypercore network actions without the operator gates from the packaging pack.

## Verification

Fast source checks:

```bash
git status --short --ignored
git ls-files | grep -Ei '(^|/)(\.env($|\.)|\.node_token$|.*\.pem$|.*\.key$|id_rsa|id_ed25519|.*credentials\.(json|yaml|yml|toml|ini)|.*secrets\.(json|yaml|yml|toml|ini))'
```

Before publication, also prove the `HEAD` archive has no private absolute paths, no runtime databases, no heavy media payloads, and no gitleaks findings.
