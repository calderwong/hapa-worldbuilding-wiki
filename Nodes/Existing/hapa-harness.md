---
title: Hapa Harness
node_id: hapa-harness
type: existing-node
status: experimental-local-integration
created: 2026-11-23
source: Hapa Harness native manifest and current implementation evidence
---

# Hapa Harness

Local supervisor for durable Avatar conversations and tasks, owner-backed
memory, native Pi execution and inspectable source/artifact receipts.

Source is the private repository https://github.com/calderwong/hapa-harness .
Native identity and routes belong to its `hapa-node.json`; current implementation
and gaps are in `docs/BUILD_STATE.md`, use in README, and owner boundaries in
`docs/DISCOVERY.md`. This is an experimental integration, not complete v0.2 or
human acceptance. The original source specifications remain separate.

The existing authorized operator UI is http://127.0.0.1:61237/ . Public health is
`GET /health`; capabilities and `/v1/harness/*` require the local API or browser
session. CLI: `node src/cli.mjs capabilities` from the native source root.
Start only through the existing reviewed supervisor; registration does not
install autostart, load models, grant corpus access or boot the fleet.

Harness owns operational coordination. [Second Brain](https://github.com/calderwong/hapa-second-brain-node)
owns canonical memory/capture; Avatar Builder owns identity/authoring; installed
upstream Pi0.80.2 owns its integrated agent loop. Source packaging preserves
upstream notices and excludes model weights, private journals and the corpus.
Overwind acknowledgment remains separate from canonical source commitment.

Track intention and unfinished outcomes on Overwatch project
`hapa-app-hapa-harness` at
http://127.0.0.1:5181/?project=hapa-app-hapa-harness .

Implementation evidence:61automated tests passed on2026-11-23 plus bounded real
local conversations/file tasks and UI readback. Real cross-Avatar/game routes,
full model performance/persona matrices, two actual optimizer improvements,
native hard-kill, independent restore and human acceptance remain unqualified.
The optimizer stage engine has no qualified production host configured.

This is an attributed technical discovery record, not a canon or production
readiness declaration. Second Brain's scoped node-registration and protocol
catalog receipts report source revisions separately from runtime state.
