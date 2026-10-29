---
title: Storage Placement and Bounded Working Sets
type: operations-protocol
status: adopted-requirement-runtime-adoption-pending
created: 2026-10-29
updated: 2026-10-29
protocol_id: hapa-storage-placement-v1
source: Calder's direct October 29 correction of Raw Library local image duplication
tags: [storage, provenance, pipelines, indexing, deduplication, recovery]
---

# Storage Placement and Bounded Working Sets

**Store knowledge and how it was derived; do not preserve provenance by copying
the same input into every analysis folder.** User-authorized requirement for
new and changed Hapa pipelines. Existing services require explicit migration
and measured proof; publication does not make them compliant.

## Storage follows the operator's intended placement

For the Silicon Nexus / Mac Studio media-index workflow, originals and retained
full-size media belong on the registered external store. The internal SSD holds
the catalog, vectors, provenance, compact records and bounded previews/working
sets. “Local-first” does not mean “duplicate the external corpus on the SSD.”
Other owners must name their intended placement before large writes rather
than inheriting a hidden permanent local-copy default.

Before indexing, extraction, inference, backup, export, migration or recovery,
the owner MUST declare each storage class, authoritative location, intended
independent replicas, whole-corpus growth, peak simultaneous footprint, shared
byte ceiling, lifetime, eviction/retention and crash recovery. Include control
files, WAL/SHM, logs, caches, temporary outputs and abandoned attempts. Model
weights and build caches are also storage classes, not exempt hidden overhead.
Do not create a fresh corpus per agent, worktree, retry or checkpoint.

## Preserve lineage without multiplying payloads

Separate logical occurrences and history from physical content. Record source
revision/digest, extraction recipe, code/dependency/model versions, parameters,
prompts, selectors, coordinate/color transforms, evidence hashes, results,
limitations, validation and append-only review history. Several analyses can
reference one immutable object. Retries reuse accepted outputs.

Reuse exact encoded bytes by content digest and length. Reuse a verified
original directly when it is the required evidence object. Decoded equivalence
and visual similarity are different claims; never merge meaningful occurrences
or substitute a different encoding under an existing evidence hash. A recipe
alone does not guarantee reproducible pixels or nondeterministic AI results.
Retain exact required evidence externally when that contract requires it.

Decode once per admitted recipe and share its input across dependent stages.
Use memory/streaming when practical, otherwise declared bounded scratch. Persist
one external object only when needed, publish with concurrent deduplication,
and reference it. Do not retain one input copy per stage, receipt or attempt.

## Enforce limits before writes

Every producer and consumer shares persisted reservations and explicit byte
ceilings across concurrent jobs. Account for worst-case outputs and commit/
cleanup workspace before admission; cap actual writes and reconcile after
crashes. A free-space check or periodic poll alone is not a storage policy.
At a limit, evict only eligible verified cache replicas or hold work. Never
silently raise quotas, delete accepted results or reset consumed attempts.

Missing, wrong, read-only or full external storage produces a visible held
state. Validate volume/store identity; never create a mount-point lookalike on
the internal disk, silently fall back to SSD storage, or restore the entire
corpus to make one feature work. Unavailable evidence must not be labeled lost
analysis when its catalog/result remains intact.

Use one owner resolver for evidence streams/leased paths. Local caches have a
global byte cap, active-reader pins and bounded eviction. Previews are explicit
display derivatives with their own cap and lineage. Fetch only the admitted
object on a cache miss. Search on saved text/vectors should not require fetching
every source image. Direct filesystem paths must not become storage policy.

On macOS, use the installed capacity helper or Apple's important-usage capacity
semantics, report strictly free and managed available separately, and retain a
measured safety reserve. Never force purge by filling the disk. A permission or
capacity failure does not grant deletion or permission changes.

## Checkpoint references, not another media corpus

Use a frozen change high-water mark, durable incremental manifests and shared
immutable objects. Keep latest pointers small. Bound catalog snapshot/delta
chains and journal growth; prove restoration of retained generations. Do not
back up disposable cache/scratch or repeatedly serialize the same full mapping
without a measured necessity and a finite lifetime.

Independent protection is a failure-domain claim: two folders, an original and
a rendition, or two generations on one drive are not independent disk-failure
backups. Name required recovery locations separately from cache availability.
Do not silently recreate a local full mirror to conceal a protection gap.

## Migration and acceptance

Existing evidence and index remain authoritative until a versioned migration
maps their identities to verified retained locations. Preserve IDs, vectors,
results, reviews, source/recipe hashes and old-path aliases. Freshly verify each
external payload before authorized local eviction; filename, size or a saved
success receipt alone is insufficient. Inventory active writers and unfinished
jobs, cut over consumers first, then evict approved cohorts with race checks.
No bulk re-inference or whole-corpus local rollback. Do not move 762 GB into a
local quarantine and call it space recovery.

Reference-safe GC includes historical results, both retained recovery points,
unfinished intents and reader/migration pins. Never delete an archive because
one member is redundant. Compaction needs its own bounded workspace and durable
swap. These requirements do not authorize deleting existing media or snapshots.

Before rollout, prove concurrent deduplication; shared peak-byte limits; two
interruptions with reuse of accepted results; missing/wrong/full-drive holds;
corrupt-object rejection; catalog-only offline search; accurate preview/crop
behavior; selective exact-object recovery; and retained-point restoration.
Measure logical and allocated bytes separately, including clone/snapshot
effects, and report actual reclaimed space only after measuring it.

Handoffs MUST state policy/design, implemented code, installed enforcement,
verified migration coverage, remaining legacy debt and actual reclaimed bytes
separately. A policy file or passing unit test is not fleet enforcement.

## Origin, owner and routes

Calder's October 29 instruction requires preserving analysis and how the index
came from originals while preventing repeated full-image copies, especially on
the Mac. It explicitly permits full PNG evidence on external storage. Authored
by Codex /root from the direct human request; no alternate identity adopted.
Original conversation/message IDs are not exposed; no IDs are invented.

App-facing gate: `$HAPA_FRONT_DOOR_ROOT/docs/STORAGE_PLACEMENT.md`.
Project implementation design: Raw Library Intelligence,
`docs/STORAGE_CONTRACT.md`. Canonical related protocol:
[[Operations/Durable and Resumable Work]]. No runtime deployment, media deletion,
worker resumption or independent-backup purchase is implied by this publication.
