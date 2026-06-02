---
title: hapa-crypto-node
display_name: Hapa Crypto Node
type: cryptography / identity node
status: implemented / locally scaffolded
source_path: "$HAPA_FRONT_DOOR_ROOT-crypto-node"
last_verified: 2026-05-21T22:26:02Z
license: MIT under Hapa.ai / Calder Wong
tags: [hapa, node, crypto, trust, keys, identity, swift, hummingbird, bananas]
---

# Hapa Crypto Node

## Summary

Hapa Crypto Node is the local Swift-native cryptography boundary for the Hapa ecosystem. It provides a focused service/library for encryption, signing, hashing, key exchange, and identity key generation so wallet, provenance, identity, and node-to-node verification flows can depend on a dedicated trust surface instead of burying crypto directly in UI layers.

## Verified repository facts

- Repository: `$HAPA_FRONT_DOOR_ROOT-crypto-node`
- Display name: Hapa Crypto Node
- SwiftPM package: `hapa-crypto-node`
- Products: executable `hapa-crypto-node`, library `HapaCrypto`
- Main implementation: `Sources/HapaCrypto` and `Sources/hapa-crypto-node/App.swift`
- Tests: `Tests/hapa-crypto-nodeTests/CryptoNodeTests.swift`
- Dashboard: `web/index.html`
- Default host/port: `127.0.0.1:8736`
- HTTP auth: `/v1/*` routes require `Authorization: Bearer <token>`; `/` and `/health` are public
- Token sources: `HAPA_CRYPTO_NODE_TOKEN`, `.node_token`, or generated `.node_token`

## Capabilities

- AES-GCM symmetric encrypt/decrypt
- Ed25519 identity generation, signing, and verification
- P256 key agreement / shared secret generation
- SHA-256 and SHA-512 hashing
- Hummingbird HTTP control plane
- Swift Argument Parser CLI operations
- Local Lore Mode dashboard for capabilities/auth connection checks

## Hapa ecosystem role

Verified role: standalone cryptography service and reusable Swift library.

Inferred role: trust/keys/crypto substrate for future Hapa wallet, provenance seals, identity claims, and protected local-first node communication. The repo should not yet be called a complete wallet/NFT/P2P runtime unless those surfaces are implemented and smoke-tested.

## Interfaces

Public:

- `GET /`
- `GET /health`

Bearer-token gated:

- `GET /v1/capabilities`
- `POST /v1/identity/generate`
- `POST /v1/encrypt`
- `POST /v1/decrypt`
- `POST /v1/sign`
- `POST /v1/verify`
- `POST /v1/hash`
- `POST /v1/exchange`

## Local commands

```bash
swift build
swift test
swift run hapa-crypto-node serve --port 8736 --cwd $HAPA_FRONT_DOOR_ROOT-crypto-node
```

## Data and security notes

Inputs and outputs use JSON/base64 for cryptographic bytes. Private keys, symmetric keys, shared secrets, and bearer tokens are secret material. `.node_token` is local runtime state and should not be committed.

## License and attribution

Project-level license is MIT under `Hapa.ai / Calder Wong`.

Contributors may opt into Bananas work-contribution tracking for attribution. Bananas records contribution credit and does not restrict the MIT license grant or replace third-party dependency license notices.

## Related links

- [[Capabilities/By Node/hapa-crypto-node/trust-keys-crypto|Trust / Keys / Crypto]]
- [[Capabilities/By Node/hapa-crypto-node/name-identity|Name / Identity]]
- [[Operations/Overwatch Node Registry and Status Board|Overwatch Node Registry and Status Board]]
- [[Development/Development Tasks Feature States and Gaps|Development Tasks Feature States and Gaps]]
- [[Canon/Living Canon Map|Living Canon Map]]

## Provenance

Updated during documentation/licensing sweep on 2026-05-21 from repository-local evidence in `README.md`, `Package.swift`, `Sources/HapaCrypto`, `Sources/hapa-crypto-node/App.swift`, `Tests/hapa-crypto-nodeTests`, and `web/index.html`. The sweep also added/updated repository docs (`README.md`, `CAMPFIRE.md`, `SECURITY.md`), project MIT license (`LICENSE`), and git hygiene (`.gitignore`).

<!-- HAPA-NODE-ICON:START -->
## Node Icon

![hapa-crypto-node node icon](../../Cards/Node Icon Cards/Media/hapa-crypto-node/card.svg)

Icon card: [hapa-crypto-node Icon Card](../../Cards/Node Icon Cards/Cards/hapa-crypto-node.md)

Icon slug: `hapa-crypto-node`
<!-- HAPA-NODE-ICON:END -->
