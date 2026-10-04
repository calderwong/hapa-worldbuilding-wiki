---
title: Shared Avatar Character Layers
type: flow-explainer
status: installed-local-prototype
updated: 2026-10-04
owners: [hapa-avatar-builder, hapa-second-brain, hapa-writers-room]
---

# Shared Avatar Character Layers

One authoritative character-layer history appears in two editable local views.
Builder owns native Avatar identity, existing Mind and visual references. Second
Brain owns the new Canon, Memory, Development and Lore text revisions. Writer’s
Room owns working story drafts and explicit portrayal bindings. The initial
integration used `hapa.writer-characters/v1` and `hapa.character-memory/v1`.
The v0.4 extension uses both contracts at v2, adding sourced historical reads,
restores and explicit project checkpoints. Live acceptance is recorded
separately from the original installation proof.

## Route

1. Human opens Writer’s Room or **Open shared layers** in the selected Builder
   Mind panel. The connected view establishes a bounded same-origin session on
   literal loopback; browser-readable credentials are never required.
2. Builder resolves one exact native Avatar ID and returns bounded source Mind
   context and supported owner-served visual references, with a source revision.
   Names, portraits, Soul/Self portrayals and consciousness copies are distinct.
3. Builder’s finite adapter asks Second Brain for that exact Avatar and
   project/branch/scene scope. An unavailable owner stays unavailable; it does
   not become an empty or successfully synced record.
4. Save carries the current Builder revision, expected memory revision/digest,
   derived actor/instance, structured sources, reason and operation ID. Second
   Brain atomically appends
   and reads back one revision. A stale head refuses while the UI retains the
   unsaved draft. Exact retries reconcile the existing operation receipt.
5. Refresh in either view reads the same Second Brain head and current Builder
   context. A direct authorized owner edit appears on the next refresh. No
   second writable copy of the four layers is kept in Builder’s Avatar JSON.
6. History returns a metadata page. Reading an exact revision or UTC timestamp
   retrieves saved layer text; exact restore validates its hash and content,
   then appends against the current head. Old records remain unchanged. Native
   Mind and visuals remain current owner context, not historical asset copies.
7. Writer’s Room explicitly checkpoints exact story JSON and pinned scoped
   character/song commitments in Second Brain. A checkpoint has its own
   project/branch key and revision checks. Restoring the plot into a working
   draft does not silently restore every character head.
8. Builder’s authenticated Echo extension supplies read-only songs, lyrics,
   references and recognized local audio. Pinned lyric excerpts preserve the
   selected text and digest without mutating the album.

```mermaid
flowchart LR
  W[Writer’s Room] --> B[Builder protected adapter]
  V[Builder selected Mind view] --> B
  N[Native Avatar IDs, Mind and visuals] --> B
  B --> S[Second Brain character owner CLI]
  S --> H[Scoped character revisions and explicit plot checkpoints]
  E[Builder Echo album sources] --> B
  H --> S
  S --> B
  B --> W
  B --> V
```

## Truth and scope

The key is `{owner:"hapa-avatar-builder",avatarId,scope}`. Scope is the exact
project, branch and scene tuple, with explicit global scope. It is never a name
join or an implicit `agent:` namespace. Native Mind classifications remain
source-labeled. Character Memory may be belief; Canon is local authoring, not
Wiki approval. Actual specialist agent memory remains separately granted and
must not automatically enter restricted performer or audience context.

All 75 native Avatar IDs at installation received empty global revision-1
layers, with exact owner readback. Empty provisioning does not copy private
Mind or claim learning. New native IDs require an explicit access update.
The original owner CLI receipt had 27 focused checks; that historical count
is not the v0.4 total. Initial live integration evidence belongs
in `$HAPA_DESKTOP_ROOT/hapa-writers-room/docs/CHARACTER_SYNC_VERIFICATION.md`.

## Runtime and recovery

Builder’s narrow `server/writer-room-server.mjs` owns literal loopback port
8795. The Writer launcher opens or starts that recognized foreground service;
Ctrl-C stops a service it owns. The shared route also has an API/CLI bearer
path whose authority stays in private local configuration. No model, album
worker, subscriber drain, background schedule or external publication is part
of this flow.

Original story drafts remain in browser storage and explicit JSON files.
Offline file origin and connected HTTP origin are separate. Export from the
old origin and Open JSON in the new one to migrate deliberately. Shared layers
do not turn the fixture model into a continuously synchronized manuscript
service. V0.4 checkpoints add explicit history for selected working drafts;
unsaved browser changes are not implied to exist there.

## Source owners and learning

- `$HAPA_DESKTOP_ROOT/hapa-writers-room/docs/INTEGRATION.md` and `docs/CHARACTERS.md`.
- `$HAPA_AVATAR_BUILDER_ROOT/docs/WRITER_CHARACTERS.md` and `server/writer-characters.mjs`.
- `$HAPA_SECOND_BRAIN_ROOT/docs/CHARACTER_MEMORY.md` and `character_memory.py`.
- Boards `hapa-app-hapa-writers-room` and `hapa-app-hapa-avatar-builder`.

Discovery rejected a name-keyed legacy ledger as an identity join and two
independently writable text copies as a sync design. The reusable lesson is
one field-family owner, exact identities, separate source context and explicit
revision conflicts. This operational record does not ratify new canon or
establish an autonomous agent or durable Hapa Card.

## V0.4 record and verification rule

New character revisions and project checkpoints preserve structured sources,
caller/instance, UTC timestamp, operation ID, change reason/type, parent hash,
record version and canonicalization. Restore is appended, never a history
update or deletion. Older v1 records retain their original hashes. Metadata
listing differs from verifying selected payloads and parent links; the owner
provides explicit reads and page verification.

There is no fixed authoring-layer length cap. Transfers use configurable
resource budgets; exceeding one refuses without truncating text. Owner output
validation occurs before transaction commit. An ambiguous disconnect requires
refreshing the head rather than automatic save replay.

A historical Builder source digest does not reconstruct the old Mind or visual
body. Exact history here covers stored layers, checkpoint JSON and pinned
references. Echo material stays attributed to its source owner, and reference
use does not become accepted character canon through repetition.

Current extension sources: Writer’s Room `docs/HISTORY_AND_ECHO.md`, Builder
`docs/WRITER_ECHO.md` and `docs/WRITER_CHARACTERS.md`, and Second Brain
`docs/CHARACTER_MEMORY.md`. This registration reflects implemented source and
focused tests. Use `$HAPA_DESKTOP_ROOT/hapa-writers-room/docs/HISTORY_ECHO_VERIFICATION.md`
for current live acceptance and limits; the original v1 receipt is preserved
above and is not that evidence. The Node Space sidecar is a teaching/discovery
projection, not a published Hapa Card or runtime authority.
