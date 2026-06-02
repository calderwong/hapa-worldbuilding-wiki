---
title: Workspace Docs License Flowchart Consistency Review - 2026-05-27
type: operations-review
status: review
created: 2026-05-27
source: Kanban task t_5f4df397
---

# Workspace Docs License Flowchart Consistency Review - 2026-05-27

## Scope

Reviewed the completed 2026 Hapa workspace documentation/licensing sweeps and the global flowchart for consistency across:

- repo README/CAMPFIRE/wiki backlinks,
- project-level MIT wording under `Hapa.ai / Calder Wong`,
- optional Bananas attribution language,
- truth-safe runtime status wording, and
- the global [[Systems/Hapa Node Data and Decision Flow|Hapa Node Data and Decision Flow]] map.

## Current decision

The workspace is consistent enough to treat the docs/licensing normalization pass as materially complete. The strongest invariant is documentation/provenance convergence; the remaining uncertainty is live runtime status, which the flowchart correctly keeps out of global architecture claims.

## Findings

1. Flowchart posture is good.
   - The flowchart explicitly says it is an architecture/maintenance map, not a live health report.
   - It routes runtime truth to self-tests, `/health`, `/capabilities`, `.Overwatch/ecosystem/STATUS_BOARD.md`, and node-local evidence instead of overclaiming current health.

2. Wiki backlinks were mostly present, but several review products were hard to discover from index surfaces.
   - Fixed in this pass: linked this review from [[Operations/Index]].
   - Fixed in this pass: linked the global flowchart and docs-sweep sibling pages from [[Nodes/Index]].
   - Fixed in this pass: changed README's literal bracketed wikilink example to plain `wikilinks` so a link checker does not treat it as a missing page.

3. License and Bananas language is broadly converged.
   - The wiki README/NOTICE use `MIT under Hapa.ai / Calder Wong` and state that Bananas attribution is optional and does not replace MIT.
   - Most reviewed repo READMEs/CAMPFIRE/LICENSE files have matching Hapa.ai / Calder Wong + Bananas language.

4. Small repo-local wording gaps remain, but they were not changed here because this task's safe-edit scope was the wiki.
   - `$HAPA_DESKTOP_ROOT/massivehistory_chunks/CAMPFIRE.md` documents purpose and risks well, but does not mention Bananas or `Hapa.ai / Calder Wong` directly.
   - `$HAPA_FRONT_DOOR_ROOT-llada-node/CAMPFIRE.md` mentions Hapa ecosystem and Bananas, but not the exact `Hapa.ai / Calder Wong` license phrase; its parent task reported LICENSE/README consistency already.

5. Wiki note duplication should be consolidated later.
   - Hapa Keys has both [[Nodes/Existing/hapa-keys-node]] and [[Development/Nodes/Hapa Keys Node]], with the latter holding the docs/license sweep detail.
   - Hermes has both [[Nodes/Existing/Hermes]] and [[Development/Hermes Desktop Node]], with the latter holding the docs/license sweep detail.
   - ComfyUI has both [[Nodes/Existing/hapa-cu]] and [[Nodes/Existing/ComfyUI Local Install]], where `hapa-cu` is historical/stale and ComfyUI Local Install is the current local install note.

## Punchlist

Priority 1 — small repo doc wording cleanup:

- Add a short `License / Bananas` section to `$HAPA_DESKTOP_ROOT/massivehistory_chunks/CAMPFIRE.md` matching the README/LICENSE posture.
- Add the exact phrase `MIT under Hapa.ai / Calder Wong` to `$HAPA_FRONT_DOOR_ROOT-llada-node/CAMPFIRE.md` for grep-level consistency.

Priority 2 — wiki consolidation:

- Decide whether docs-sweep node pages should live under `Nodes/Existing/` only, or whether `Development/Nodes/` notes remain accepted deep-dive companions.
- If `Nodes/Existing/` is canonical, merge [[Development/Nodes/Hapa Keys Node]] into [[Nodes/Existing/hapa-keys-node]] and [[Development/Hermes Desktop Node]] into [[Nodes/Existing/Hermes]].
- If companion pages remain, keep explicit crosslinks from [[Nodes/Index]] and each scaffold page to the current docs-sweep companion.

Priority 3 — runtime certainty:

- Do not promote any node to currently operational based only on the docs sweep.
- Use fresh node-local self-tests, `/health`, `/capabilities`, and `.Overwatch/ecosystem/STATUS_BOARD.md` timestamps before updating runtime status.

## Verification performed

- Checked README, Nodes index, and flowchart wikilink resolution for the edited surfaces.
- Checked key repo README/CAMPFIRE/LICENSE files for the `Hapa.ai / Calder Wong`, Bananas, and MIT patterns.
- Re-read the global flowchart to verify that it avoids current-runtime overclaims.
