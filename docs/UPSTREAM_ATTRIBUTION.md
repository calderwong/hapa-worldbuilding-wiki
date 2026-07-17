# Upstream Attribution and Ownership

Status: active
Updated: 2026-07-17

Hapa documentation must distinguish what Hapa **owns**, **adapts**, **integrates**, and receives from **upstream**. The complete app-facing register is [`hapa/docs/UPSTREAM_PROVENANCE.md`](../../hapa/docs/UPSTREAM_PROVENANCE.md).

| Label | Meaning |
| --- | --- |
| **Owned** | Hapa-specific code, contracts, Cards, adapters, UI/API/CLI surfaces, documentation, or independently evidenced results. |
| **Adapted** | A Hapa fork or derivative checkout that retains an original upstream project and history. |
| **Integrated** | A Hapa wrapper, adapter, launcher, or protocol surface around an external capability. |
| **Upstream** | The original engine, algorithm, model, format, release, benchmark, or product capability. |

A fork or wrapper page must link the original repository before making feature or performance claims. State what Hapa added and what remained upstream. Preserve the upstream license, notices, citation metadata, authorship, and release history.

## Benchmark rule

Copied evidence does not transfer ownership. An upstream benchmark must name and link upstream in the same paragraph and use language such as “upstream reports.” A result becomes a Hapa claim only when a separately labeled **Hapa replication** records hardware, commit, command/configuration, date, and raw evidence.

## MTPLX boundary

[MTPLX](https://github.com/youssofal/mtplx) is an upstream native-MTP speculative-decoding runtime by Youssof Altoukhi. The reported approximately 2.24x Apple Silicon result, runtime implementation, and v0.3.7 release evidence belong to upstream MTPLX.

The [Hapa publication fork](https://github.com/calderwong/mtplx) adds Hapa connectivity documentation, a launcher, related-node links, and ecosystem support. Approved wording:

> Hapa integrates with and contributes ecosystem support around MTPLX.

Do not say Hapa developed the speculative-decoding runtime or achieved the upstream 2.24x result unless a distinct Hapa replication is published with its own evidence.
