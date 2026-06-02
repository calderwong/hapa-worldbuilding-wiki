---
title: Hapa Protocol Standards
type: operations-protocol
status: active
created: 2026-05-27
updated: 2026-05-31
source: consolidated from hapa-dev-proto, Hapa Second Brain, Hapa wiki, Node Space, Hermes, and avatar nodes
tags:
  - operations
  - protocols
  - standards
  - api
  - cli
  - ui
  - testing
  - second-brain
  - agents
  - avatars
  - protocol-cards
related:
  - "[[Operations/Hapa Node App Standards]]"
  - "[[Operations/Overwatch Development Protocols and Standards]]"
  - "[[Operations/Hapa Flow Explainer Protocol]]"
  - "[[Operations/Blue Architect Operating Pattern]]"
  - "[[Systems/Wiki Schema]]"
  - "[[Operations/Flow Explainers/Hapa Protocol Standards Consolidation]]"
  - "[[Operations/Hapa Sequential Pass Protocol]]"
  - "[[Cards/Protocol Cards/Index]]"
---

# Hapa Protocol Standards

## Operational Definition

A Hapa protocol standard is a source-linked operating contract that makes a capability work the same way for a human operator, an AI agent, a CLI script, a UI surface, and a node-to-node integration. A standard is not complete until it names the source of truth, exposes the feature spine, describes the UI/API/CLI surfaces, defines a machine-readable pass condition, and records what changed back into the wiki, Second Brain, or an app protocol store.

## Mythic Definition

Hapa is a local-first civilization OS. Love gathers and connects context, Truth validates and records it, and Conviction ships the result into the world with lineage. Protocol standards keep those vectors from becoming vibes: they turn them into repeatable routes, testable outputs, and durable memory.

## Standard Stack

1. Source truth hierarchy: working source code and live endpoints outrank summaries; the wiki carries canon and operating language; `.Overwatch` carries ops status and handoff evidence; `$HAPA_FRONT_DOOR_ROOT` is the front door and routing layer; Second Brain is the retrieval, enrichment, and connection layer.
2. Feature spine: each capability should have one canonical contract, fixture set, and validation harness before it fans out into UI/API/CLI variants.
3. Control plane: HTTP is for health, capabilities, commands, jobs, progress, assets, and admin actions.
4. Data and comms plane: Hypercore, SQLite, append-only logs, markdown records, and generated JSON sidecars preserve durable state and replayable truth.
5. Surface parity: UI, API, and CLI should expose the same capability, status vocabulary, provenance, and failure states.
6. Documentation: every active node should have README, AI-agent context, API/CLI/UI or parity docs, and an in-app docs viewer when it has a UI.
7. Verification: every meaningful change needs a smallest useful smoke test plus a machine-readable success signal.
8. Multi-agent orchestration: when two or more agents work toward one artifact, scope avatars into lanes, give them owned paths, track them through append-only Kanban events, and require Overwatch reconciliation before claiming integration progress.
9. Sharpening: every retrieval or standard update should make future use easier by recording fit, benefit, gaps, and new connections.
10. Sequential pass selection: significant work should name whether it is running `for-the-throat`, `every-which-way`, `with-flair`, or the full sequential triad.
11. Protocol Cards: reusable operating protocols should be promoted into first-class card records with source context, card mechanics, record rules, and Second Brain retrieval hooks.

## Sequential Pass Standard

Hapa work can run through three sequential passes:

1. **For The Throat**: optimize for speed or efficiency under deadline, compute, or validation pressure. Ship the narrowest acceptable result while leaving future-ready Hapa foundations: UI/API/CLI intent, dependency notes, registry hooks, turn/card lineage, and local/open-source plus remote/paid lane awareness.
2. **Every Which Way**: when compute or time is available, reopen the problem. Compare alternatives, critique the first pass, test local/open-source and remote/paid options, append useful lanes, and redeploy when evidence supports the change.
3. **With Flair**: after the structure works, raise production value. Convert tribal knowledge into ecosystem wisdom with docs, demos, Protocol Cards, Skill Cards, Lore Cards, Song Cards, loops, and teaching artifacts.

Incremental case: every meaningful task record names the current pass, the minimum acceptable output, the next-pass trigger, and the record owner. The canonical page is [[Operations/Hapa Sequential Pass Protocol]].

## Protocol Card Standard

Protocol Cards are first-class operating cards. A protocol becomes card-ready when it can be played by a human or agent as an explicit operating contract.

A first-class Protocol Card should include:

- a stable card page under [[Cards/Protocol Cards/Index]];
- the protocol family and source context;
- when to play it;
- card mechanics such as verb, type, rank, effect, risk, and stats;
- record rules for wiki, Second Brain, app docs, node source, or generated sidecars;
- lineage to the flow, node, avatar, lore, song, skill, or turn that generated it.

Incremental case: every new Hapa protocol gets a Protocol Card when it is reusable across more than one task, agent, node, or production run.

## UI Standard

Hapa UI surfaces are operators, not decorations. A compliant UI should:

- Render the current README or docs bundle from disk, with provenance and missing-doc states visible.
- Use Hapa/Astro/Gravity visual language when applicable, but keep Integrity above Flow, Form, and Decoration.
- Show truth-safe states: `verified`, `partial`, `scaffold`, `blocked`, `unknown`, and `deprecated`.
- Make payloads, lineage, logs, source paths, and last validation time inspectable.
- Provide reduced-motion behavior and accessible escape hatches.
- Avoid silent partial states. If the UI only has a scaffold, it should say scaffold.

Incremental case: every new desktop node app gets a first-screen docs/status panel before advanced controls are added.

## API Standard

Hapa APIs are local-first control planes. A compliant API should:

- Bind to loopback by default.
- Expose public `GET /health`.
- Protect `/capabilities`, `/v1/*`, and mutation routes with a bearer token unless a protocol explicitly documents otherwise.
- Return explicit `ok`, `status`, `stage`, `progress`, `errors`, and provenance fields when relevant.
- Keep tokens out of frontend bundles, screenshots, markdown, and logs.
- Use versioned contracts and include `contract_version` when a feature spine exists.
- Separate synchronous health/capability checks from asynchronous jobs, artifacts, and event streams.

Incremental case: every node that has a UI gets at least `/health`, `/capabilities`, and one `/v1/*` route that mirrors a real UI action.

## CLI Standard

Hapa CLIs are scriptable operator handles. A compliant CLI should:

- Print JSON for health, capabilities, inventory, status, and flow commands.
- Exit `0` only when the requested action completed or the dry run was valid.
- Exit non-zero with a concise machine-readable error when an invariant fails.
- Provide `--dry-run` for write actions whenever practical.
- Reuse the same feature spine as the API and UI.

Incremental case: every API health/capability route gets a matching CLI command before adding complex orchestration commands.

## Automated Testing And Successful Output

A successful Hapa test output is explicit, deterministic, and replayable. The preferred report shape is:

```json
{
  "ok": true,
  "run_id": "stable-or-timestamped-run-id",
  "steps_results": [
    {
      "name": "health",
      "ok": true,
      "duration_seconds": 0.12,
      "error": null,
      "data": {}
    }
  ],
  "tasks": [],
  "downloads": []
}
```

Each test card should name a stable ID, invariant, minimum run, stretch run, pass signals, and source references. If a test cannot be run unattended, the protocol should say what the operator must do and what evidence counts.

Incremental case: every feature spine adds Gate 0 contract/fixture validation, Gate 1 API or CLI smoke, Gate 2 UI smoke when visual, and Gate 3 telemetry or memory writeback when durable.

## Documentation Style And Format

Hapa docs should be blunt about what is proven. Required conventions:

- Use frontmatter in wiki pages where the schema supports it.
- Separate verified runtime facts, repo/docs facts, inferred role, lore/metaphor, speculative future, and blocked/unverified claims.
- Link to source paths, generated sidecars, and test output locations.
- Keep README files node-local and practical: purpose, status, inputs, outputs, interfaces, related nodes, and operating contract.
- Keep flow explainers route-shaped: `source -> target [UI|API|CLI|DATA]: what moves and why`.
- Promote raw imports into canon pages only after provenance is clear.

Incremental case: every new protocol gets one canonical wiki page, one app-facing doc or generated JSON sidecar, and one Second Brain article or note when it should be retrievable by agents.

## Inter-Node Interoperability

Nodes interoperate through identity, capabilities, routes, jobs, artifacts, and durable records.

- Identity: each node should expose a stable node name, version, endpoint, and capability list.
- Route beats: every cross-node protocol should be explainable as ordered `source -> target [layer]` moves.
- Jobs: async work should expose job IDs, stages, progress, timestamps, errors, and artifact links.
- Artifacts: outputs should include enough metadata to trace source, generator, prompt/config, and downstream use.
- Records: the protocol must name which layer owns truth after the action completes.

Incremental case: any new two-node integration gets a Flow Explainer plus a JSON sidecar before it becomes an implicit habit.

## Human And AI Capability Parity

Hapa treats humans and AI agents as operators who need comparable handles.

- Humans get UI affordances, readable docs, status panels, and recovery paths.
- Agents get `AGENTS.md`, API/CLI handles, structured context, and machine-readable status.
- Harnesses such as Codex Desktop, Hermes, and Windsurf should be registered with known strengths, constraints, and tool access.
- Agent requests to Second Brain should include `agent_name`, `user_name`, `purpose`, `objective`, and `hapa_priority`.
- Delegated work should leave evidence in notes, telemetry, task inboxes, commits, flow explainers, or wiki updates.

Incremental case: every agent-facing node includes a human-facing route to perform the same action and an AI-facing route to inspect the same evidence.

## Multi-Agent Orchestration Standard

When Hapa uses multiple agent threads for one objective, the work should be run through the [[Operations/Flow Explainers/Overwatch Multi-Agent Kanban Orchestration|Overwatch Multi-Agent Kanban Orchestration]] protocol.

A compliant run should:

- name one shared artifact or MVP objective;
- assign each avatar a scoped lane and owned file paths;
- create Kanban cards with acceptance criteria;
- require CLI/API/UI/DATA writeback into an append-only event log;
- record blockers explicitly instead of silently stalling;
- let Overwatch reconcile the board against live files, endpoints, tests, and scene state;
- finish with a checkpoint that separates verified behavior, inferred behavior, blockers, and next actions.

Incremental case: use Blue for truth/data, Red for build/scene/visuals, Green for interaction/demo, and Overwatch for protocol/integration until a project needs a different avatar grammar.

## Syncing And Updating

Second Brain is the active enrichment loop for Hapa memory. Sync/update work should:

- Run source watchers or `sync-status` before claiming freshness.
- Refresh skill maps, topic maps, ecosystem maps, node skills, agent registries, turn lineage, and capability bridges after significant protocol updates.
- Record created artifacts with creation lineage.
- Prefer small, repeatable refresh commands over broad manual rewrites.
- Use Atlas, Lance, telemetry, wiki pages, and JSON sidecars as projections from canonical sources rather than competing truths.

Incremental case: every significant standards update ends with a sync/enrichment pass and records the new article, flow, or protocol as a deployable capability.

## Bruce Lee Compression

Bruce Lee compression is the Second Brain habit of absorbing what is useful, discarding what is not, and adding what is specifically Hapa. In protocol work it means:

- Compress repeated docs into a smaller rule.
- Drop decorative or stale language that does not change behavior.
- Add lived context: source paths, real endpoints, observed constraints, downstream uses, and next deployment hooks.
- Keep compressed cards linked to their source evidence.

Incremental case: every long protocol review should produce at least one compressed standard, one open gap, and one deployment opportunity.

## Continuous Sharpening Loop

The sharpening loop turns retrieval into a learning exchange. A compliant context request should capture purpose, objective, priority, sources returned, pending feedback, and later fit/benefit/improvement feedback. This prevents Second Brain from becoming a static archive.

Incremental case: after a protocol article is installed, query it through Second Brain, register the creation, and leave feedback or a note that improves future retrieval.

## Love / Truth / Conviction Vectors

Love, Truth, and Conviction are now operational vectors:

- Love: retrieves context, notices relationships, names human benefit, and keeps the route emotionally and practically coherent.
- Truth: validates through primary sources, live checks, append-only records, explicit statuses, and provenance.
- Conviction: finalizes, ships, records lineage, assigns next action, and turns a concept into an executable protocol.

Incremental case: every major flow card should name one Love signal, one Truth invariant, and one Conviction output.

## Hermes Agent Standard

Hermes should be treated as a long-running agent/harness layer, not merely a chat surface. Protocols involving Hermes should account for:

- Profiles, skills, memory, tools, schedules, gateways, and backups.
- Local API and remote access posture.
- Self-improving skill updates with provenance.
- Human-readable profile state and agent-readable capability state.
- Safe delegation boundaries when Hermes is asked to run unattended or on a schedule.

Incremental case: any Hermes-delegated task gets a profile/capability check, a target standard, and a writeback location before automation is trusted.

## Avatar Standard

Hapa avatars are identity artifacts with lineage, not generic images. Avatar protocols should:

- Separate seed/source images, generated variants, poses, interpretations, and canon-reviewed facts.
- Preserve lineage manifests and index cards.
- Mark OCR and character interpretations as generated until reviewed.
- Prepare clean single-subject source images for 3D pipelines.
- Never send raw dossier sheets, collages, or lookbook pages directly to Trellis or production 3D generation.

Incremental case: every avatar promoted into 3D gets a `use_existing`, `use_existing_review`, or `needs_generation` decision plus a manifest and source image.

## Adoption Checklist

- Does the feature have one source of truth?
- Does it expose UI/API/CLI or explicitly justify a missing surface?
- Does it have a machine-readable smoke test or self-test?
- Does successful output include `ok`, status/stage, errors, and provenance?
- Does the doc name verified, partial, scaffold, blocked, or unknown status?
- Does the inter-node route name source, target, layer, and record owner?
- Can a human and an AI agent both inspect and act on the capability?
- Was Second Brain refreshed or annotated after the change?
- Was the result compressed into a reusable rule, card, or flow?
- Did the final record include Love, Truth, and Conviction signals?

## Failure Modes

- UI-only feature with no API/CLI handle.
- API command that succeeds visually but leaves no durable record.
- CLI command that prints prose instead of JSON.
- Generated canon that is indexed before human review.
- Secrets pasted into docs, screenshots, logs, or frontend state.
- Node claims health without checking dependencies.
- Flow explainer with no JSON sidecar or registry entry.
- Agent delegation with no profile, capability, or writeback target.
- Avatar pipeline using a collage as a production source.
- Compression that loses source links or test evidence.

## Verification Method

A protocol standard is considered updated when:

1. The canonical wiki page exists with frontmatter and source-linked operating language.
2. The app-facing doc, registry entry, or generated sidecar is present.
3. The Second Brain article or note exists and can be found by search/context.
4. At least one validation command, JSON parse, smoke test, or retrieval check has been run.
5. Remaining gaps are labeled instead of hidden.

## Implementation Status

Active consolidation created on 2026-05-27. The standards are already partially implemented across Hapa Node App Standards, Overwatch protocols, hapa-dev-proto API references, Hapa Second Brain enrichment commands, Hermes agent profiles, and avatar node manifests. The next phase is enforcement: each active node should be checked against this page and receive a parity matrix update or gap ticket.

## Future Story And Game Mechanic

Protocol Standards can become a meta-card family. A player routes a capability through Love, Truth, and Conviction gates. Passing Love reveals relationships, passing Truth locks provenance, and passing Conviction makes the result deployable across UI/API/CLI surfaces.
