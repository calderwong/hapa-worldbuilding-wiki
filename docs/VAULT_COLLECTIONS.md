# Wiki Vault Collections

The wiki source package is the map; the companion vault carries the heavy terrain. Use `manifests/wiki-vault-collections.json` as the machine-readable collection list for tools, transfer scripts, and future Hapa node consumers.

## Current Split

| Collection | Source token | Vault token | Git policy |
| --- | --- | --- | --- |
| Raw exports and generated indexes | `$HAPA_WIKI_ROOT/Raw` | `$HAPA_VAULT_ROOT/wiki/raw` | Pointer only |
| Visual/media assets | `$HAPA_WIKI_ROOT/Assets` | `$HAPA_VAULT_ROOT/wiki/assets` | Pointer only, except tiny source indexes/SVGs |
| Artifact notes and projections | `$HAPA_WIKI_ROOT/Artifacts` | `$HAPA_VAULT_ROOT/wiki/artifacts` | Top-level indexes only |
| YouTube corpus | `$HAPA_WIKI_ROOT/YouTube` | `$HAPA_VAULT_ROOT/wiki/youtube` | Index and knowledge-atlas pages only |
| MassiveHistory chunks | `$HAPA_WIKI_ROOT/MassiveHistory` | `$HAPA_VAULT_ROOT/wiki/massivehistory` | Index pages only |
| Generated card corpora | `$HAPA_WIKI_ROOT/Cards` | `$HAPA_VAULT_ROOT/wiki/cards-generated` | Curated root/protocol cards only |
| Avatar Skill CMS data | `$HAPA_WIKI_ROOT/Avatar Skill CMS/_data` | `$HAPA_VAULT_ROOT/wiki/avatar-skill-cms/data` | Pointer only |

## Hypercore Transfer Plan

Each vault collection should become a Hypercore feed or feed group with a pointer manifest checked into source Git. The pointer manifest should include:

- Collection id and source node id.
- Source path token and target vault path token.
- File count, byte count, and content hash tree root.
- Feed discovery key once a transfer feed exists.
- Rebuild command or source export command.
- Consumer nodes that can read the collection.

Do not put raw feed keys, private auth state, or live writable keys in this repository.
