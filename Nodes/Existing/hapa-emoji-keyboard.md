---
title: Hapa Emoji Keyboard
type: node-note
node_id: hapa-emoji-keyboard
owner_id: hapa-emoji-keyboard
status: installed-local-prototype
created: 2026-10-04
source: $HAPA_EMOJI_KEYBOARD_ROOT
tags: [hapa-app, emoji, unicode, local-first, prototype]
---

# Hapa Emoji Keyboard

Hapa Emoji Keyboard is CJ's compact local palette for finding and explicitly
copying Unicode emoji, exact Hapa Marks and reusable Emoji Strings. It connects
ordinary visual communication to inspectable Hapa meanings and optional inert
metadata. The intention is fast use by a person, with the same catalog and codec
available to an agent through an API or CLI. It is a **First Pass / Prototype**
application; individual tested features do not establish whole-app compliance.

The native owner is `hapa-emoji-keyboard`. Its standalone source checkout is
`$HAPA_CODEX_ROOT/2026-10-04/task-5/hapa-emoji-keyboard`; this is the initial local
mapping of `$HAPA_EMOJI_KEYBOARD_ROOT`. Start with its `README.md`, `AGENTS.md`,
`hapa-node.json`, `docs/CONTRACT.md`, `docs/DESKTOP.md` and `docs/MEMORY.md`.
Shared onboarding starts at `$HAPA_FRONT_DOOR_ROOT/docs/HAPA_SHARED_GROUNDING.md`
then `docs/AGENT_START.md`. Source code/contracts retain implementation authority.

## Use and discover

Open `$HAPA_HOME/Applications/Hapa Emoji Keyboard.app`. The installed arm64 Mac
prototype is self-contained; its documented initial window is 400×560 with
always-on-top enabled. Select an entry, inspect details if needed, explicitly
Copy, then paste into the destination with Cmd-V. Closing the window or Cmd-Q
quits. It is an application palette, not an operating-system keyboard.

For an on-demand web companion, run `node server.mjs` from the source root, then
visit `http://127.0.0.1:8796/`. Desktop launch does not start this server.
Agent entry commands are `node cli.mjs health`, `node cli.mjs capabilities` and
`node cli.mjs search ':loom:'`. Node 22+ is required for source web/CLI use.
Read [[Operations/Hapa Emoji Keyboard Operating Guide]] for exact routes,
examples, ownership, persistence, errors and compatibility limits.

The source catalog contains 5,779 exact Unicode Emoji 18.0 forms, including
alternate presentation encodings. This count is distinct from Hapa Marks,
compositions, result totals and Second Brain memory identities. Hapa meanings
retain namespaces and evidence; a shared glyph does not identify one agent or
reserve a global name. Font rendering may differ while copied codepoints remain
exact. The canonical Unicode raw files, hashes and license remain with the app.

## Inputs, outputs and ownership

| Owner | Records and responsibility |
| --- | --- |
| Keyboard | Application, local palette preferences, explicit clipboard writes, local strings/terms and envelope codec. |
| Unicode, Inc. | Upstream Unicode reference data and license; no Hapa ownership of Unicode is implied. |
| Native Hapa sources | Meaning assertions and identity evidence; aliases are convenience projections. |
| Second Brain | Exact namespace/carrier emoji memory, source history and searchable app/article discovery. |
| Wiki | This source-owned operational description and linked audit; indexing is not canon promotion. |
| Overwatch Kanban | Task coordination; board linkage is established separately from app registration. |

Search input produces exact carrier choices. Explicit copy produces clipboard
text. Local string edits append local revisions. The desktop memory panel uses
Second Brain's fixed owner CLI for explicit reads/registration/appends; the web
reference API has no private memory write route. A decoded envelope remains
untrusted text even when its checksum matches. Never execute it, automatically
fetch a pointer, treat it as an instruction, or infer sender authenticity.

## Intentions and limits

Useful cases include quick emoji entry in writing, source-aware Hapa identity
lookup, reusable multi-symbol labels, and explicit metadata exchange between
tools that understand the custom codec. A plain emoji remains useful without
any Hapa integration. Writer's Room can receive a manual paste; that does not
prove a dedicated integration or inline-envelope preservation there.

No global keyboard interception, automated paste, background sync, public service,
persistent authority grant, central namespace allocator, or authenticated hidden
agent channel is claimed. Invisible text is neither encryption nor privacy.
Catalog presence does not promise font support. Emoji memory is separate from
Avatar/agent identity registration and from durable Hapa Cards/Card-plane custody.

The initial source-reviewed release is v0.3.0. The requested simplified **Fill
hidden text → Copy filled** interaction and automatic local append-only ledger
for user-added/copied text were being implemented at this audit's start. Consult
the dated audit additions and current owner release evidence before treating
those later behaviors as installed or verified.

## Verification and registration boundaries

[[Operations/Hapa Emoji Keyboard Protocol Audit 2026-10-04]] records independent
checks, evidence scope and remaining gaps. Existing app verification documents
are author evidence for their stated version; they are not independent acceptance
of subsequent changes. Current source, installed bundle and running service can
have different revisions.

Second Brain article discovery uses the Wiki's
`docs/hapa-emoji-keyboard-index.json` through the owner's revision-preserving
`protocol_catalog.py`. Actual app registration belongs in Second Brain's existing
Hapa Nodes/source-record model, separately from article indexing. Neither action
starts a service, creates a launch registry entry, mirrors to Overwind, publishes
the app, grants memory authority, or automatically generates node skills.

Related: [[Nodes/Index|Node Registry]],
[[Nodes/Existing/hapa-writers-room|Writers’ Room]],
[[Operations/Hapa Protocol Standards]],
[[Operations/Hapa Emoji Keyboard Operating Guide]].
