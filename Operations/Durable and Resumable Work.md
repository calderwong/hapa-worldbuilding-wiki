---
title: Durable and Resumable Work
type: operations-protocol
status: active
created: 2026-10-23
updated: 2026-10-23
protocol_id: hapa-durable-work-v1
source: Calder's October 23 correction following Raw Library recovery-copy failures
tags: [operations, durability, resumability, timeouts, pipelines, recovery]
related:
  - "[[Operations/Hapa Protocol Standards]]"
  - "[[Cards/Protocol Cards/Process Boundary Safety]]"
---

# Durable and Resumable Work

Status: user-authorized design and operating requirement. Runtime adoption must
be demonstrated per owner; this document does not retrofit existing services.
Applies to every Hapa process and pipeline, including short tools, imports,
exports, inference, indexing, backups, validation, publication and maintenance.

**Assume interruption from the design phase. Estimate the entire task. Preserve
completed work across every execution boundary. A timeout limits an execution
lease; it must not erase the task's accumulated progress.**

## 1. Admission starts with the whole workload

Before launch or material input growth, record the complete intended corpus:
asset/file/record counts, bytes or media hours, size distribution, output growth,
dependencies, concurrent producers and backlog. Include discovery, startup,
database snapshots, enumeration, inference, validation, hashing, transfer,
readback, publication, cleanup and recovery. Do not estimate only the next item.

Use representative measured throughput and slower cases, not a tiny canary or
the fastest run. Separate measured values, assumptions and unknowns. Record a
range, safety margin, hardware/resource contention, measurement date, expected
completion and the point at which the forecast must be revised.

For sequential stages, estimate total time as startup plus the sum of stage
work divided by conservative stage throughput, plus fixed publication and
cleanup costs. For overlapping stages, name the bottleneck and measured overlap;
do not add nested timing percentages or assume perfect parallelism. For a live
queue, compare arrival rate with service rate and estimate backlog drain only
when service exceeds arrivals. Unknown/unbounded input requires bounded
admission and incremental processing, never an atomic whole-corpus gamble.

Distinguish the authorized overall deadline, execution lease, per-unit timeout,
no-progress watchdog, transport timeout and cleanup grace. Admit a unit only
when its conservative cost plus durable commit and cleanup fits the remaining
lease. Stop admitting new work before that reserve is consumed. If one indivisible
unit cannot fit, redesign/split it or obtain an authorized, evidence-backed
limit change before dispatch. Do not silently extend a user's deadline, reset
consumed retries, disable safeguards or remove verification.

Choose and revise internal timeouts within existing resource authority using
that forecast, or partition the work into durable units; routine authorized
adjustments do not need repeated generic approval. Revise estimates and scheduling when observations exceed the range. No estimate
can guarantee wall time during outages or hardware faults: durable recovery is
mandatory even when timing was correctly estimated. A successful small run is
not proof that the entire intended workload fits.

## 2. Durable progress is part of the first design

Before processing valuable input, name the authoritative store, stable job and
unit identities, source/configuration/model revisions, commit boundary, durable
result reference/digest, resume cursor or per-unit ledger, transaction/flush
semantics, retry counters, retention policy and maximum uncommitted work.

Persist valuable accepted output and its reference together, or provide a
recoverable journal for the gap. Persist progress at bounded units. Never keep
the only mapping from an expensive result or verified copied pack in process
memory until the end of the corpus. Atomic promotion alone does not make a
long operation resumable. Completed units must survive timeout, process death,
Codex/token loss, sleep, reboot, network loss and drive removal, subject to the
declared storage failure model.

Declare the maximum replay/loss bound in units, bytes and compute time.
Completed, accepted units have zero intentional replay/loss. Bound in-flight
work and preserve usable partial results where possible; if a tool cannot
resume internally, declare that unit and its maximum cost before launch.
Do not describe volatile work as durable or promise survival of simultaneous
loss of every storage device.

## 3. Resume the same work safely

On restart, verify source identity/revision, configuration, durable receipts and
exact prior-child cleanup. Reclaim abandoned leases without resetting attempts,
budgets, deadlines or completed state. Respect pauses, revocations, access gates
and integrity quarantine.

Make retries idempotent with stable keys and deduplicated result references.
Inspect receipts before replaying an ambiguous external write. Reuse completed
outputs; quarantine/recompute only affected invalid units with provenance.
A cursor may advance only after the referenced output and required journal are
durable. Handle crashes before output, after output but before cursor, and after
cursor but before acknowledgment. A second interruption must resume again without
starting a fresh corpus, losing the first run's progress or duplicating accepted
side effects.

Bind a backup/export to a fixed, consistent source inventory or high-water mark.
New work belongs to a later delta, so a running producer cannot move the finish
line forever. Save verified pack/member/digest mappings incrementally. Partial
transfer evidence and a complete restorable recovery point remain distinct.
Publish the latest complete pointer only after its required inventory verifies;
retain the last good pointer while the next delta is unfinished.

## 4. One logical corpus, intentional redundancy

Keep a canonical logical result/history store and reuse content by stable
identity/digest. Maintain the independent copies explicitly required by the
user, with incremental replication, small manifests/journals and a finite,
justified retention policy. Do not create a new full corpus snapshot on every
retry, handoff or monitoring check. A necessary consistent database snapshot
must have an explicit lifetime and reuse/retention policy.

Deduplication never deletes meaningful repetitions, occurrence order, grouping,
timing, source provenance, corrections or append-only history. Separate physical
payload reuse from logical occurrences and revisions. Storage cleanup requires
owner authority, reference checks and verified retained recovery coverage;
preserve originals, accepted AI work and the last good backup. This protocol
does not authorize deleting existing snapshots or orphaned packs.

## 5. Health means durable outcomes and protection

Expose independently: intended total; committed/partial/failed/pending work;
last durable advancement; oldest uncommitted unit; stage timing; current lease
and remaining budget; actual rates and ETA confidence; restart/retry consumption;
and, for required copies, the latest verified recovery point at each location.

Show protected assets/bytes/media hours, protection lag in time and units, the
unprotected backlog, copy throughput versus new-output arrival, and the oldest
unprotected result. CPU activity, heartbeat freshness, files visited, queued
copies and repeated intermediate counters are liveness evidence only. A growing
gap or no new verified recovery coverage must remain degraded/blocked even if
a worker is active. Choose workload-specific finite lag and no-durable-progress
limits before launch; do not let each retry restart the health clock.

## 6. A known failure requires action, not indefinite observation

After the first unexpected timeout/stall, preserve results and diagnostics,
inspect exact children and durable boundaries, and determine whether the
current workload can complete under the current design. Repeat only a declared
recoverable interruption whose next attempt resumes preserved progress within
the same allocation and current authority. Do not blindly replay a known
whole-corpus timeout. A repeated failure with no durable advancement is an
incident, not healthy recovery.

The responsible agent must take already-authorized precautions and correct the
design through the owner's safe change path. Stop futile retries when safe and
authorized; protect the only good copy and preserve unaffected productive work.
If mutation is forbidden or authority/access is missing, immediately report the
specific conflict, affected protection gap, accountable owner and next action.
Record an open repair obligation and hand it off; do not quietly mark the
service healthy, wait for a generic user reminder, or evade a monitoring-only
restriction. Notification deduplication suppresses repeated alerts, never the
unresolved incident state.

## 7. Proportionate acceptance before scale

Use small real or representative file-based fixtures to target recovery seams;
do not hand-test the whole corpus or repeatedly run broad suites. Before the
full workload, prove:

- interruption at output/journal/cursor/acknowledgment boundaries preserves
  accepted units and resumes the same task without duplicate side effects;
- two successive interruptions retain progress and consumed limits;
- a unit too large for the remaining lease is deferred/split before dispatch;
- drive/service loss waits or stops durably and resumes only with matching
  identity, required authority and prior-child cleanup;
- a growing producer cannot prevent a frozen copy target from completing;
- repeated timeout with unchanged protected coverage reports an incident,
  even while CPU and per-attempt counters advance;
- recovery from the retained copy reconstructs the required results and
  provenance, not merely valid JSON or a successful scan;
- retention reuses payloads and cannot remove the last good referenced copy.

Then use a bounded representative measurement to project the full task and
observe real committed/protected coverage. Keep implementation, deployment,
interruption proof, full coverage and quality qualification separate.

## Design receipt and review questions

The owner's design record must name scope/units/growth; measured timing range
and whole-task forecast; all timeout types; commit and loss/replay bounds;
stable identities and resume journal; authority/cleanup; deduplication/retention;
protection targets and escalation triggers; recovery proof; and exact resume
instructions. Link the record from README/AGENTS or the task before launch.

Review: Can any accepted input outgrow the lease? What remains after power loss
at the most expensive point? Can the next worker locate and reuse it? Can it
resume twice? How do we know required copies actually protect the work? What
forces corrective action when protection stops advancing?

## Origin and adoption boundary

Calder's October 23, 2026 correction followed Raw Library's repeated external
checkpoint deadline failures. The copier kept native results but failed to
preserve an interrupted pack mapping for useful resumption; monitoring confused
active attempts with current recovery protection. This sharpened an existing
stop-before-retry/process-safety rule, not permission to bypass it.

Owner-specific incident and unresolved runtime repair:
Raw Library Intelligence, docs/EXTERNAL_COPY_INCIDENT_20261023.md.
App-facing gate: $HAPA_FRONT_DOOR_ROOT/docs/DURABLE_WORK.md.
Source authority: Calder's direct request in the current Codex conversation;
message ID not exposed. Authored by Codex /root; no alternate identity adopted.
Protocol publication is not evidence of fleet enforcement or copier repair.

## Storage placement and bounded working sets — 2026-10-29

Additive clarification: [[Operations/Storage Placement and Bounded Working Sets]]
defines where durable bytes belong and how local working sets stay bounded.
Preserve analysis lineage without repeated input copies. For Silicon Nexus,
retain full media externally, compact index/provenance locally, use shared
reservations and selective recovery, and distinguish replicas on one device
from independent protection. The original durability requirements remain;
neither document grants cleanup or proves existing runtime migration.

## Durable task authorization — 2026-11-08

Reuse the existing authorization for the same task. When permission is
actually needed, request a durable session/project grant or narrow reusable
command prefix, bundle related access, and keep executable/helper paths stable.
Do not ask again for each poll, batch, restart or context continuation. Preserve
the grant's confirmed scope/duration and original authorization in the existing
handoff without secrets. New scope, revocation, actual expiry and mandatory
action-time controls remain distinct reasons to ask; explain the exact reason.
Do not claim persistence that the platform has not confirmed or weaken controls
to suppress prompts. See Hapa Protocol Standards, **Durable task authorization —
2026-11-08**. This adds no new approval gate or recurring audit.
