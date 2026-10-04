---
title: Hapa Emoji Keyboard Protocol Audit 2026-10-04
type: protocol-audit
status: partial-prototype-audit
created: 2026-10-04
owner_id: hapa-emoji-keyboard
source: source code, owner contracts, bounded independent CLI checks
---

# Hapa Emoji Keyboard Protocol Audit — 2026-10-04

The app has a real desktop palette, reference HTTP implementation and codec CLI.
This audit establishes source discovery and eight independent CLI checks. It
does **not** certify complete Hapa UI/API/CLI parity or acceptance of a later
release. The installed bundle reported `0.3.0` at inspection; the active writer
was preparing further changes. New evidence belongs in dated additions below.

Purpose: make [[Nodes/Existing/hapa-emoji-keyboard|Hapa Emoji Keyboard]] useful and
discoverable to people and agents while preserving source ownership, old records
and accurate status. The [[Operations/Hapa Emoji Keyboard Operating Guide|operating guide]]
contains usage and recovery details. The audit lane owns Wiki/docs/registration
evidence; the app writer owns source/package changes and Second Brain owns its
memory and registration implementations. No app source was edited by this lane.

## Grounding and governing sources

Read on this pickup: Wiki, Second Brain and app `AGENTS.md`; front-door
`HAPA_SHARED_GROUNDING.md`, `AGENT_START.md`, `HAPA_PROTOCOL_STANDARDS.md`,
`PROTOTYPE_LIFECYCLE.md`, `NODE_DEVELOPMENT_LIFECYCLE.md`,
`SECOND_BRAIN_CONTINUITY.md`, `PROTOCOL_AWARENESS.md` and
`PROCESS_BOUNDARY_SAFETY.md`; canonical [[Operations/Hapa Protocol Standards]].
This records exposure in this task, not a claim of internalization or a saved
protocol-awareness receipt. Wiki path-token and publication boundaries apply.

The current scoped continuity protocol supersedes the older broad-refresh
cadence for this work: index only changed approved documents, preserve revision
history, check exact readback. A app's registration is neither canon approval,
runtime health, launch authority nor a security grant.

## Independent evidence

Run `emoji-doc-audit-20261004T230427Z` at `2026-10-04T23:04:27Z` performed eight
sequential Node CLI checks from the native app root. All passed. Source hashes
were unchanged across that run. The private task receipt is
`$HAPA_CODEX_ROOT/2026-10-04/task-7/evidence/keyboard-cli-audit.json`; it includes
`ok`, `run_id`, `steps_results`, timings, errors and provenance. Sample fixtures
contain public audit text; no clipboard, saved user data or live owner mutation
was exercised.

| Check | Observed result |
| --- | --- |
| `health` | JSON `ok:true`, Unicode version 18.0, catalog total 5,779. |
| `capabilities` | `hapa.emoji.keyboard/v1`, prototype, public reference routes, no mutation endpoints. |
| `search ':loom:'` | Exact 🧵 result, provenance/namespace and source assertion retained. |
| `compose` | Produced explicit sidecar and experimental inline output from public sample. |
| `inspect` | Recovered exact sample content with valid integrity, sender unverified. |
| `strip` | Returned exact 🧵 carrier. |
| Unknown command | Exit 1 with machine-readable failure. |
| Malformed sidecar inspection | Exit 0 for completed inspection, `state:malformed`, `recoverable:false`. |

The harness owns one child at a time, depth one, eight total invocations, no
retries, `shell:false`, environment allowlist and five-second timeout with
kill/wait on timeout. Every direct child exited. Static review found no child
creation in the invoked CLI/import path and no server launch on import. An OS
process-tree snapshot was unavailable under the execution sandbox; no measured
whole-machine cleanup certification is claimed.

`GET http://127.0.0.1:8796/health` returned a transport connection failure during
this audit. No service was started/restarted, and no other task's live writer
was interrupted. HTTP routes below are source-reviewed, not live verified.
The native bundle's Info.plist reported v0.3.0; that is package identity evidence,
not visual acceptance or proof of source/package parity.

| Source at the CLI check | SHA-256 |
| --- | --- |
| `hapa-node.json` | `f82208d9748f0b8c50817f0431eb64b18f8e6dd311b58121d5ef80e574191506` |
| `package.json` | `c57364dc8b3f6879517ad610fcc7c2cb0bc001ab97fc57fd38b77384bf5a2f2b` |
| `server.mjs` | `5ca4091e8c378e4219e3307028d2f756f1dcdfec3aec6d7b489f973c0e9d8c6b` |
| `cli.mjs` | `8256f9e303a8072eac6191a1f43a2270b7a7a82ba4b3562c5f9d0f03a2f4d85e` |
| `docs/CONTRACT.md` | `68b345538235065b48dcce2895d6863dd1611a77583a36bd5117d0a4b0cea42a` |

## Protocol gap matrix

“Source-reviewed” means present in inspected files. “Owner-reported” means the
writer's receipts were read, not independently rerun. P1 means a material
correctness/authority/discovery gap; P2 means a follow-up parity/docs gap.

| Requirement | Evidence/status at initial audit | Gap / responsible next step |
| --- | --- | --- |
| Shared grounding and fresh app gate | Source repo exists independently; README/AGENTS reference standards. | P2: link shared grounding → Agent Start directly; source revision and current gates remain explicit. App owner. |
| Stable native ownership | `id` and owner `hapa-emoji-keyboard` in manifest. | P1: complete lifecycle `owner_id`, kind, intention/use cases/non-goals, revision, docs, interfaces/activation, dependencies, write_owner, privacy, launch eligibility, verification, limits, supersedes and board_ref. App owner. |
| UI/API/CLI common spine | UI/CLI/server share catalog/envelope modules. Eight CLI checks pass. | Partial: browser-local strings/terms/preferences and native memory bridge do not have equivalent public HTTP/CLI operations. Explicitly document boundaries. |
| Public health | Source route + CLI health. | Live HTTP unavailable here; source health lacks full package/contract-version distinction. |
| Capability discovery | CLI exposes catalog, meanings, marks, reference strings and codec. | P2: enumerate per-surface capabilities, memory availability, strings/terms, docs and pending features accurately; `contract` exists, canonical `contract_version` not in initial reply. |
| API auth | Reference-only service has exact Host/origin checks, no mutations/private data; app CONTRACT documents public/no-auth scope. | Bounded API exception possible under canonical Wiki wording; stricter front-door summary differs. No blanket security compliance claim. See auth note below. |
| Same-machine browser session | Native app uses custom protocol, no HTTP port. Optional browser UI has no session route. | Session standard for first-party loopback UI is not demonstrated; owner/human policy decision required before broader protected behavior. No new credential/grant installed. |
| Versioned HTTP routes | `/api/*` source-reviewed. | P2: no `/v1/*` feature route in initial implementation; document or add version-compatible alias through owner. |
| CLI machine-readable outcomes | Success JSON; invalid command nonzero; inspection status semantics verified. | Partial: explicit operation applicability and error categories needed; no write dry-run for purely read/compose CLI is necessary. |
| Human docs viewer | In-app Guide and allowlisted Markdown routes exist in source. | P2: full current README/API/CLI/parity docs visibility and missing-doc behavior require UI check. |
| Provenance and exact text | Unicode raw/license/hash files, scoped meaning assertions, no sequence normalization. | Owner completeness tests support catalog; this audit checks summary/search only, not every glyph/rendering. |
| Append-only local records | Strings/terms source contract preserves revisions, supersedes and corruption/conflict behavior. | Owner-reported tests; cross-session recovery/edits not independently exercised here. |
| Emoji memory ownership | Fixed desktop CLI, namespace/exact-text identities, explicit read/register/append contract. | Source-reviewed; backend task owns live data and import proof. Counts of memory identities must not be equated with Unicode entries. |
| Loading and partial states | Memory docs describe loading/offline/unlinked/partial/paging. | P2: verify visible >1s action/recovery behavior in final UI. |
| Schema and compatibility | Keyboard/envelope/string/memory v1 identifiers and exact schemas documented. | `kind:json` is a v0.3 extension rejected by some older v1 clients; negotiation/compatibility must remain explicit. |
| Hidden payload safety | Inert decoding, pointer nonfetch, integrity≠authenticity, explicit strip rules and budgets. | Cross-app stripping/rendering and actual destination acceptance remain unverified. |
| New Fill/Copy and local copy ledger | Requested by CJ; writer actively implementing. | Pending at initial audit. Do not claim installed or verified until source/package/behavior evidence arrives. |
| Canonical smoke report | Owner Node tests and versioned verification docs exist; this audit uses canonical-shaped receipt. | P2: app-owned discoverable smoke command should provide canonical report; audit receipt is not a replacement for release checks. |
| Process boundaries | CLI audited; desktop bridge spawn policy documented separately. | Native Electron helpers/bridge cleanup evidence belongs to writer's desktop checks, not this CLI audit. |
| NeonBlade/reduced motion | Source imports adapted design tokens and documents reduced motion. | Owner assessment 8/10 B in earlier receipt; no independent Design Guild or accessibility acceptance here. |
| Wiki lifecycle/discovery | Node brief, operating guide, dated audit and additive index links prepared. | Readback/indexing evidence appended separately; no silent overwrite of earlier pages. |
| Actual Second Brain app registration | Existing model is `content_items` kind `hapa_node` plus derived `hapa_nodes`; no separate Apps table found. | Initially pending narrow owner route. Articles alone do not fulfill app registration. Backend owner handles new insert-only registration. |
| Board/task evidence | Delegated lanes separated by owner paths; parent received early gaps. | No app board config found at initial audit. Parent coordinates board registration; avoid invented ready/done state. |
| Front-door/Telemetry/runbook | Native manifest exists; no launch enabled by this lane. | P2: exact-source Node Map pointer, reviewed optional launcher/runbook and scope-specific flow discovery remain separately owned integration work. |
| Cross-node flow / Card plane | Explicit desktop → fixed owner CLI → Second Brain route documented. No durable Card claim. | Flow Explainer/sidecar/registry entry not verified. Do not infer Card-plane, Overwind mirror or canon from memory registration. |
| Publication boundary | Local prototype; private state excluded by docs. | Source-safe paths use tokens here. No push, merge, deployment, security expansion or public license inference. |

## Authentication interpretation

The canonical Wiki API standard permits a protocol to document an exception to
bearer protection. The app's CONTRACT explicitly describes a read-only shipped
reference service with no private endpoints, credentials or grants. That is an
explicit limited contract; it is not proof of the separate mandatory browser
session standard. The front-door summary states authenticated capabilities
without repeating the exception. Preserve both source statements and resolve
the adoption decision with the owner instead of inventing a security waiver or
silently installing credentials. Native custom-protocol and optional HTTP UI
surfaces must be evaluated separately.

## Registration and preservation method

Article ingestion uses existing Second Brain `protocol_catalog.py` with only
`docs/hapa-emoji-keyboard-index.json`: default dry-run, explicit apply, read-only
check, exact source/readback. It archives immutable content in
`protocol_document_revisions`, then maintains a current article/FTS projection.
The manager refuses unmanaged slugs and outside projection changes. Projection
maintenance is not erasure of prior source/revision evidence; this task inserts
new article slugs and preserves existing article rows.

Actual app registration is separate. Initial owner inspection found no keyboard
row among 169 `hapa_nodes`, nor a `hapa_wiki` node source record. Broad
`import_hapa_knowledge` uses mutable upserts; `refresh_ecosystem_connection_map`
deletes/rebuilds the node/connection projection. Those routes were not executed.
The backend owner is implementing/testing the specifically authorized narrow
new-record route, with immutable registration provenance and no old-row changes.
Until owner receipt/readback is appended, actual registry status is **pending**.

Planned canonical identities are owner/node key `hapa-emoji-keyboard`, Wiki
external ID `Nodes/Existing/hapa-emoji-keyboard.md`, content item
`hapa_wiki:ff049fac49c8b877`, and derived node
`hapa_node:905b9eec3bbe740c`, calculated by the existing owner's stable-ID rules.
These planned IDs are not themselves evidence that a write occurred.

## Useful lesson

Maintain three separate receipts: a native source/manifest, searchable
revision-preserving documentation, and an actual app/node registry record.
Successful article indexing establishes only the second. The same principle
separates source-built, installed, running, independently verified and accepted
states, and keeps an in-progress feature from becoming a false capability claim.


## Additive v0.3.1 evidence — 2026-10-04

The original matrix above is the initial snapshot, not the final open-gap list.
Subsequent source inspection and CLI `--help`/`capabilities` checks establish:

| Initial finding | New evidence / current disposition |
| --- | --- |
| Grounding links | README now links Shared Grounding → Agent Start → Standards. Source documentation gap closed. |
| Lifecycle manifest fields | `owner_id`, kind/tool, use cases, non-goals, source revision, docs, dependencies, write ownership, privacy, activation, verification, limitations and supersedes added. `board_ref:null` remains an honest gap. |
| Per-surface capabilities | CLI response now distinguishes reference HTTP, CLI and native desktop v0.3.1. It declares saved strings, terms, real variants, Fill/Uncover, copy ledger/outbox and memory bridge; private memory stays unavailable through HTTP. Independently read back. |
| API/CLI/parity documentation | `docs/API.md`, `CLI.md`, `FEATURE_PARITY.md`, connectivity/publication docs and `V031_VERIFICATION.md` now exist. CLI help lists primary docs. Source gap closed; in-app route availability tracked separately. |
| Fill/Copy + ledger implementation | Owner source/contract now describes the authorized user-added-text copy flow and immutable retry journal. Writer reports browser/native UI and temporary-owner checks. This audit did not add test records to live memory. |
| Release identity | Source package and installed Info.plist both report `0.3.1` at follow-up. Bundle identity was checked independently; visual acceptance remains owner-reported. |
| Smoke discovery | `node scripts/smoke.mjs` exists and its owner receipt is `evidence/v031-smoke.json`, scoped to reference API and codec. Owner reports regression TAP; this lane did not repeat unrelated suites. |
| HTTP authentication/session | Public-reference exception and missing first-party session are now explicit in API, manifest, capabilities and parity docs. Policy boundary remains; no credentials or grants introduced. |

The follow-up operating section documents that only explicit copying of
user-added payload text is logged, exact copied text is private persisted data,
clipboard success is separate from ledger success, offline queue state remains
visible, and uncertain retries cannot be silently rebased. These details are
essential to understanding what Add/Copy does, not generic warnings.

Source commitments at this follow-up:

- `hapa-node.json`: `911cf92cd2f647181060876db5a796f6904eb8b9c7a8f68c3e797b874bb97a18`.
- `docs/V031_VERIFICATION.md`: `d0c8fe5f43290381fc38506d351f82d1a0e9f5d872f521b09251076811b1db60`.
- `docs/MEMORY.md`: `46eebc955e404864d70eb0d14ea6e2d7a82ff5ce6b8edbf2f2f253a30cdc343f`.

Final source may evolve beyond these exact hashes. Check owner receipts before
describing a later package as this tested revision. The original native node
brief remains unchanged for its initial app-registration commitment; later
behavior/evidence is append-documented here and in the operating guide.

Registration-kind correction: the legacy Desktop scanner uses `hapa_node`,
whereas curated Wiki sources use `hapa_wiki_page`. Both feed the existing native
node model through source-system/external-path identity. The initial matrix's
single-kind shorthand was incomplete. The backend registration owner follows
the exact curated source convention rather than introducing a competing Apps
namespace. Actual written IDs/status are established by the receipt below.


## Final registration and installed-release readback — 2026-10-04

**Actual native app registration is complete.** This supersedes the pending
status above. The Second Brain owner installed the narrow
`node_registration.py` route (`hapa.node-registration/v1`; source commit
`514cb5a`) and registered the exact frozen app manifest and unchanged Wiki node
brief. The route's owner contract is
`$HAPA_SECOND_BRAIN_ROOT/docs/NODE_REGISTRATION.md`.

| Record | Verified value |
| --- | --- |
| Native owner/node key | `hapa-emoji-keyboard` |
| Source item | `hapa_wiki:ff049fac49c8b877` |
| Native Hapa node | `hapa_node:905b9eec3bbe740c` |
| Source classification | `hapa_wiki` / `hapa_wiki_page` / `wiki` |
| Node classification | `existing_node` |
| Wiki external ID | `Nodes/Existing/hapa-emoji-keyboard.md` |
| Registration revision | `1` |
| Registration digest | `15515d2b37aeb037dfebf0e9db561f06ba7cede5dbcbc046cb470732c4bb0482` |
| Registered at | `2026-10-04T23:15:56.756880Z` |
| Wiki source SHA-256 | `df5ab29a6bc9c98d4e6ea07d5d04d8d51c02a961b25d2d3e595a595427a565fc` |
| App manifest SHA-256 | `46f08b2a260ed416baafe92dc32c8a75f89a4381823744b0b097627265f29e6b` |

The owner receipt inserted one each of `content_items`, `content_texts`,
logical `item_fts` document, `hapa_nodes`, and immutable
`node_registration_revisions`. Native nodes increased from 169 to 170.
The existing Wiki source row was reused without mutation. No broad import,
ecosystem-map rebuild, grant, topic/skill refresh or owner-memory write was
performed by registration. An initial attempt refused source-digest drift when
the app advanced from v0.3.1 to v0.3.3; it wrote nothing. After source pinning,
the new operation succeeded. Exact replay returned the original receipt without
another insertion.

This audit independently invoked the installed owner's query-only `check` with
`{"nodeId":"hapa-emoji-keyboard"}`. It returned `ok:true`, source revision 1,
`sourceFilesChecked:true`, `projectionCurrent:true` and
`projectionMatchesGenesis:true`. The receipt is
`$HAPA_CODEX_ROOT/2026-10-04/task-7/evidence/native-node-check.json`.
The native row, source linkage and exact-phrase search are independently
readable. These are actual native registry records, not a new competing Apps
namespace or a claim that indexing an article alone registered an application.

Future source revisions append complete source snapshots and parent-linked
history; the narrow route intentionally retains the original native projection.
Its read/check reports source and projection revisions separately. Broader
projection evolution is an explicit future owner operation. SQLite search-index
internals may change while old logical source records remain intact; this is
source-preserving registration, not a byte-append-only SQLite file guarantee.

### Installed release and current capability evidence

At `2026-10-04T23:15:35Z`, this audit independently read **v0.3.3** from both the
source package and installed bundle Info.plist, and verified the manifest hash
above. The app writer's final addition to `docs/V031_VERIFICATION.md` reports
33/33 tests, canonical smoke success, strict/deep code-signature verification,
the native 400×560 Fill copy controls visible without scrolling, and successful
local Uncover/Reveal of the public 623-byte / 156-codepoint fixture. Those UI,
signature and regression claims remain explicitly owner-reported here.

Source inspection confirms the HTTP and native allowlists now include API,
CLI, feature-parity, connectivity and publication-boundary Markdown, with
capability links. This closes the earlier missing-doc-route source finding;
the writer reports route checks and private-path refusal. The optional preview
is stopped at handoff. This audit did not launch it or disturb the native app.

The app is intentionally left with a harmless prepared Fill draft for the
human's real chat test. Preparation is not a copy or a live ledger write. Do not
restart, replace or quit the app as a documentation side effect. The separate
browser QA queue stayed local/offline; ledger mutation tests used a temporary
owner database. Real human chat-paste preservation/acceptance is still pending.

### Article indexing and preservation proof

The three documentation slugs and stable article identities are:

- `hapa-emoji-keyboard-local-prototype` → `article:4db3ca689d8b2b96`.
- `hapa-emoji-keyboard-operating-guide` → `article:f0085ce739ab66b8`.
- `hapa-emoji-keyboard-protocol-audit-2026-10-04` → `article:7782d161e9810700`.

Initial dry-run/apply/check matched all three exact bodies and source hashes;
FTS exact-phrase search retrieved them. Subsequent guide/audit additions use
the same scoped manifest and immutable revision ledger. The initial three
keyboard revisions remain stored. Private exact receipts and the verifier are
in the task-7 `evidence/` directory; they are not Git source or publication data.

The immediate post-index snapshot proved all 159 pre-existing article rows,
121 historical protocol revisions and 169 node rows identical. Later shared-DB
comparison found one concurrent change outside this task's manifest:
`hapa-writers-room-history-echo`, owner `hapa-writers-room`, updated at
`2026-10-04T23:12:06.626515Z` to revision
`801fe871ac2fc4e1e4d6d41de45cd9a3bbe54acd4338d6f02494a6359a87487e`.
This is an attributed owner projection update, not database stasis.

The verifier reconstructed its **exact original article row** from immutable
revision `944b6a9ce4a21c5b9163f1df393bba76fe633898fc90ee4e349c8b2b3163bd5f`
and matched the initial row SHA-256
`9b75bce9f14f914a66edbebc020559b50fcd61a623e700460124e71672cd44b5`.
Thus the current check proves 158 original article projections unchanged, that
one original article preserved in immutable history, all 121 original revision
rows unchanged, and all 169 original node rows unchanged. No Writer's Room
content was edited by this lane. The backend's registration preservation audit
also fingerprints its existing source/content/node/search/connection rows;
its scope must be read with the same concurrent-owner qualification.

Five existing Wiki discovery/token files received append-only suffixes with
prefix hashes verified. The original node brief remains byte-identical to its
registration commitment. New guide/audit evidence is appended, not substituted.
Only the three reviewed portable new pages are narrowly allowed in Git; the
older ignored local index corpus remains local with hash pointers in
`manifests/hapa-emoji-keyboard-documentation.json`.

### Remaining constraints at handoff

- Prototype status remains; no blanket Hapa compliance or production claim.
- Optional HTTP first-party browser-session parity remains unimplemented.
  Public shipped-reference capabilities have a documented limited exception;
  it grants no private endpoint or persistent authority.
- No verified app board ID exists here: `board_ref:null` is preserved. Native
  registration does not fill Front Door/Telemetry/runbook/Flow Explainer/skill
  or fleet coverage automatically.
- HTTP `/v1/*` aliases and canonical `contract_version` spelling remain initial
  parity gaps; existing `contract` v1 and `/api/*` are explicitly documented.
- Human ChatGPT paste preservation, all destination/font compatibility,
  accessibility acceptance and broader fleet integration remain unverified.
- The app's source-control completion status belongs to its owner; a source
  manifest describing an uncommitted working tree is not an immutable release
  commit. Wiki source is committed separately, with no remote publication.

No keyboard source/profile, clipboard, emoji memory, grants or existing Wiki
body was changed by this audit lane. No push, merge, deployment or automation
was performed.
