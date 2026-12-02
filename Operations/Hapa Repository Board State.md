---
title: Hapa Repository Board State
type: operations-protocol
status: adopted-requirement-harness-pilot
created: 2026-12-02
protocol_id: hapa.repository-board-policy/v1
source: Calder's direct request for linear development strategies and repository-attached board visibility
---

# Hapa Repository Board State

Each individual Hapa app/node repository must carry a portable board binding
(`.hapa/board.json`) and README/AGENTS discovery links. Repository readers must be
able to inspect task state, intention, dependency relationships, alternative
proposed development orders and provenance without access to the author's Mac.
The canonical append-only owner remains Overwatch; GitHub is a read-only,
versioned projection. Source commits and board publications remain distinct.

Preserve stable task/project identity, multi-track grouping, acceptance gates,
actors, timestamps and a source-event watermark/digest. Show blocked, done and
unscheduled work. Plans express strategy; they do not change status, waive
prerequisites, grant authority or imply human acceptance. Exploratory probes
can precede a feature's full delivery when the distinction is explicit.

Visibility follows the authorized repository audience. Private logs, memory,
credentials, local evidence and media remain with their owners. A localhost URL
is only a same-machine convenience. Remote readers get a readable GitHub board,
structured snapshot and portable viewer. Publish ongoing changes through the
existing owner, with bounded attempts, durable receipts and pause/recovery;
show source time and stale/failed state rather than claiming perfect realtime.
A stopped/offline owner cannot keep GitHub current.

Implementation contract: `$HAPA_OVERWATCH_KANBAN_ROOT/docs/REPOSITORY_BOARDS.md`.
Front door: `$HAPA_FRONT_DOOR_ROOT/docs/REPOSITORY_BOARDS.md`.
Second Brain retrieval slug: `hapa-repository-board-policy-v1`.
Harness pilot: https://github.com/calderwong/hapa-harness/tree/hapa-board
(private, requires existing repository access).

The pilot implements this policy for Harness. Publishing this rule does not
retrofit or authorize publication of other boards. Node adoption reviews the
specific audience, fields, resource limits, source owner and current grant.
No new identity, task worker, cloud hosting or fleet schedule is created.
