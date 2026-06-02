# Security and secret handling

<!-- HAPA_GITHUB_SECRET_SAFETY -->

This repository should be pushed to GitHub only after local secret checks pass. Do not commit real `.env` files, private keys, access tokens, API keys, local runtime tokens, database sidecars, or credential JSON.

Allowed examples: `.env.example`, `.env.sample`, `.env.template`, and documentation containing placeholder values only. Store live values in local untracked files or GitHub Actions secrets.

The wiki also contains companion/vault material. Keep raw exports, local DBs, generated app indexes, SQLite/WAL/SHM files, rendered media, images, videos, audio, large JSON/JSONL exports, and Hypercore/RocksDB snapshots out of Git. Use `docs/PUBLICATION_BOUNDARY.md`, `docs/PATH_TOKENS.md`, `docs/VAULT_COLLECTIONS.md`, and `manifests/wiki-vault-collections.json` to represent those payloads safely.

Before publishing, run:

```bash
git status --short
git ls-files | grep -Ei '(^|/)(\.env($|\.)|\.node_token$|.*\.pem$|.*\.key$|id_rsa|id_ed25519|.*credentials\.(json|yaml|yml|toml|ini)|.*secrets\.(json|yaml|yml|toml|ini))'
```

If a real credential was ever committed, rotate the credential and rewrite history before making the repository public.

Before a clean import or public push, also verify the HEAD archive has no private absolute paths, no oversized vault payloads, and no runtime DB/media material.
