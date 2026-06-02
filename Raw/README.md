# Raw Vault Pointer

`Raw/` is the local staging area for imported exports, generated relation data, app indexes, DB snapshots, transcript collections, and Hypercore/SQLite card snapshots. It is treated as companion/vault material, not Git source.

Git should keep source-facing rebuild scripts or tiny manifests only. Full payloads should move to `$HAPA_VAULT_ROOT/wiki/raw/` with content hashes and collection manifests.

Primary local collections currently observed:

- NotebookLM and Takeout exports.
- ChatGPT export mining outputs.
- Hapa Dev Proto Hypercore and SQLite card snapshots.
- YouTube transcript and watch-history libraries.
- Suno/music registry exports.
- Artifact library SQLite and media projection data.
- Wiki viewer generated app index.

Use `docs/PUBLICATION_BOUNDARY.md` and `docs/PATH_TOKENS.md` when adding new raw-source references.
