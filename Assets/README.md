# Asset Vault Pointer

`Assets/` contains local visual/media payloads used by the wiki and companion Hapa apps. Most files here are generated images, thumbnails, videos, source media, or rendered artifacts and should live in `$HAPA_VAULT_ROOT/wiki/assets/` rather than public Git.

Git candidates are limited to lightweight source-facing indexes and small SVG diagrams that explain architecture or navigation. Binary media should be represented by vault manifests, content hashes, prompt provenance, or rebuild instructions.

See `docs/PUBLICATION_BOUNDARY.md` for the current source/vault split.
