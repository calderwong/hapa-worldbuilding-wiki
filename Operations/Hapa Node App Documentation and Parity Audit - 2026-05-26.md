---
title: Hapa Node App Documentation and Parity Audit - 2026-05-26
type: audit
status: draft
tags: [hapa, node-apps, documentation, parity, cli, api, ui, markdown-viewer]
---

# Hapa Node App Documentation and Parity Audit - 2026-05-26

## Scope

Static audit of Hapa-named repositories and known Hapa workspaces under Desktop and selected Codex paths. This pass checks repository documentation signals and likely CLI/API/UI surface evidence. It does not prove live feature parity; live parity still requires per-app smoke tests.

## Standard added during this pass

A new active standard now requires every active Hapa node app UI to include a built-in README/Markdown viewer so first-time users and AI agents can understand the app from inside the UI. Source files:

- `$HAPA_OVERWATCH_ROOT/ecosystem/HAPA_NODE_APP_STANDARDS.md`

- `$HAPA_WIKI_ROOT/Operations/Hapa Node App Standards.md`

- Updated: `.Overwatch/ecosystem/TRI_SURFACE_UI_DELIVERY_PROTOCOL.md`

- Updated: `.Overwatch/protocols/NODE_REGISTRY_PROTOCOL.md`


## Audit table

| Repo | Scope | Docs | AI ctx | CLI | UI | API | Parity | Markdown/README UI signal | Priority / gaps |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `capsule` | active/local repo candidate | thorough | yes | yes | yes | yes | full | signal only | appears ok by static audit: none from static audit |
| `hapa` | active/local repo candidate | thorough | yes | yes | yes | partial | partial | partial/static | healed 2026-05-26: minimal CLI and optional read-only loopback HTTP API added; remaining gaps: persistent service manifest and Node Space desktop Docs/README panel not yet verified |
| `hapa-agent-registry-node` | active/local repo candidate | thorough | yes | yes | yes | yes | full | signal only | appears ok by static audit: none from static audit |
| `hapa-anvil-node` | active/local repo candidate | thorough | yes | yes | yes | yes | full | signal only | appears ok by static audit: none from static audit |
| `hapa-avatar-node` | active/local repo candidate | thorough | yes | yes | yes | yes | full | signal only | appears ok by static audit: none from static audit |
| `hapa-chat-app` | active/local repo candidate | thorough | yes | yes | yes | yes | full | signal only | appears ok by static audit: none from static audit |
| `hapa-crypto-node` | active/local repo candidate | thorough | yes | yes | yes | yes | full | signal only | appears ok by static audit: none from static audit |
| `hapa-cultivation-suite` | active/local repo candidate | thorough | yes | yes | yes | yes | full | signal only | appears ok by static audit: none from static audit |
| `hapa-dev-proto` | active/local repo candidate | thorough | yes | yes | yes | yes | full | signal only | appears ok by static audit: none from static audit |
| `hapa-drama` | active/local repo candidate | thorough | yes | yes | yes | yes | partial | signal only | healed 2026-05-26: README/AGENTS/FEATURE_PARITY added or expanded; UI/API/CLI README docs path added; remaining partials are explicitly documented in repo parity matrix |
| `hapa-janus-world-node` | active/local repo candidate | thorough | yes | yes | yes | yes | full | signal only | appears ok by static audit: none from static audit |
| `hapa-keys-node` | active/local repo candidate | thorough | yes | yes | yes | yes | full | signal only | appears ok by static audit: none from static audit |
| `hapa-lance-node` | active/local repo candidate | thorough | yes | yes | yes | yes | full | signal only | appears ok by static audit: none from static audit |
| `hapa-living-comic` | active/local repo candidate | thorough | yes | yes | yes | yes | partial verified | built-in Docs/README viewer added | healed 2026-05-26: SwiftUI UI verified in repo, docs viewer/API allowlist added; remaining partial parity: issue list not yet CLI/UI library |
| `hapa-llada-node` | active/local repo candidate | thorough | yes | yes | yes | yes | full | signal only | appears ok by static audit: none from static audit |
| `hapa-lore-node` | active/local repo candidate | thorough | yes | yes | yes | yes | full | signal only | appears ok by static audit: none from static audit |
| `hapa-luminastem-station` | active/local repo candidate | thorough | yes | yes | yes | yes | full | signal only | appears ok by static audit: none from static audit |
| `hapa-og` | active/local repo candidate | thorough | yes | yes | yes | yes | full | signal only | appears ok by static audit: none from static audit |
| `hapa-open-tasks-node` | active/local repo candidate | thorough | yes | yes | yes | yes | full | signal only | appears ok by static audit: none from static audit |
| `hapa-song-registry` | active/local repo candidate | thorough | yes | yes | yes | yes | full | signal only | appears ok by static audit: none from static audit |
| `hapa-spaceship-desktop-hijack` | active/local repo candidate | thorough | yes | yes | yes | yes | full | signal only | appears ok by static audit: none from static audit |
| `hapa-spec-scaffold` | spec/test scaffold exception | thorough | yes | scaffold harness | n/a | n/a | exception | n/a: no UI shell | healed 2026-05-26: not active node app runtime; no fake API added; see repo `docs/FEATURE_PARITY.md` |
| `hapa-telemetry-node` | active/local repo candidate | thorough | yes | yes | yes | yes | full | signal only | appears ok by static audit: none from static audit |
| `hapa-wiki-growth-agent` | local agent/CLI exception | thorough | yes | yes | exception | exception | exception | docs-only | healed 2026-05-26: API/UI not appropriate; documented CLI-only parity exception in README, AGENTS.md, docs/FEATURE_PARITY.md |
| `hapa-wiki-viewer` | active/local repo candidate | thorough | yes | yes | yes | yes | full | signal only | appears ok by static audit: none from static audit |
| `open-notebook` | active/local repo candidate | thorough | yes | yes | yes | yes | full | compile/type-verified `/docs` README viewer | healed partial: Hapa README context, `AGENTS.md`, `docs/FEATURE_PARITY.md`, and `/docs` UI route added; live full-stack smoke still pending |
| `hapa-cultivation-duel` | codex snapshot/upstream runtime | adequate | yes | no | yes | no | partial / exception documented | no | healed repo docs; remaining: scriptable CLI absent, loopback API absent, UI README/Markdown viewer absent, deterministic headless smoke absent |
| `hapa-dev-proto` | codex snapshot/upstream runtime | adequate | yes | yes | yes | yes | full | signal only | needs pass: README lacks full human/agent context |
| `hapa-dev-proto` | codex snapshot/upstream runtime | adequate | yes | yes | yes | yes | full | signal only | needs pass: README lacks full human/agent context |
| `ltx-2-mlx` | codex snapshot/upstream runtime | adequate | yes | yes | exception | exception | exception | N/A: no in-repo UI | healed/verified 2026-05-27: upstream-adapted MLX runtime/library, not active Hapa node app; added `AGENTS.md` and `docs/FEATURE_PARITY.md` exception/wrapper guidance; local Markdown links, CLI help, and `tests/test_release_scripts.py` passed; broader MLX tests blocked by missing `mlx` package |
| `.Overwatch` | knowledgebase/protocol corpus | thorough | yes | yes | yes | yes | full | signal only | appears ok by static audit: none from static audit |
| `Hapa_Worldbuilding_Wiki` | knowledgebase/protocol corpus | thorough | yes | yes | yes | yes | full | signal only | appears ok by static audit: none from static audit |
| `2026-05-21-huemon-trainer-thor` | production run record exception | thorough | yes | exception | partial static tracker | exception | exception/partial | n/a: no active app shell | healed 2026-05-26: README, AGENTS.md, and docs/FEATURE_PARITY.md document production-record status, replay/verification notes, and explicit API/CLI/UI/Markdown-viewer exception; render remains blocked on Hyperframes/LTX tooling |

## Highest-priority remediation queue

- `open-notebook` — healed partial: Hapa README/agent context, parity matrix, and compile/type-verified `/docs` README viewer route added; live full-stack smoke still pending
- `hapa` — partial parity after CLI/API remediation. Optional read-only loopback HTTP API now answers `/health`, `/capabilities`, and `/v1/provider-costs/rows`; remaining gaps: persistent service manifest and Node Space desktop Docs/README panel not yet live-smoked
- `hapa-spec-scaffold` — healed 2026-05-26 as spec/test scaffold exception; API/UI parity not applicable until promoted into a real node app runtime.
- `hapa-drama` — healed 2026-05-26 to partial verified Hapa node-app compliance: repo now has expanded README operating context, AGENTS.md, docs/FEATURE_PARITY.md, API `/docs/readme`, CLI `hapa-drama docs`, and UI Docs/README panel. Remaining caveats are explicit parity partials rather than undocumented gaps.
- `hapa-wiki-growth-agent` — exception / verified CLI-only. Gap healed: API/UI parity not appropriate for this local Python agent; documented in repo-local README, AGENTS.md, and docs/FEATURE_PARITY.md.
- `hapa-living-comic` — healed to partial verified parity: SwiftUI UI exists and now includes built-in Docs/README viewer; remaining gap is issue library/list parity across CLI/UI.
- `2026-05-21-huemon-trainer-thor` — healed 2026-05-26 as production-run record exception. Docs/agent context now present; API/CLI/UI/Markdown-viewer parity not forced because this is not an active app; render remains blocked on Hyperframes/LTX tooling.
- `ltx-2-mlx` — exception verified: upstream-adapted MLX runtime/library, not active Hapa node app; Hapa agent context and parity/exception docs added; local Markdown links, CLI help, and `tests/test_release_scripts.py` passed; full MLX runtime tests still require an environment with `mlx` installed
- `hapa-cultivation-duel` — partial parity, thin docs. Gaps: README lacks full human/agent context, API not evident, AI-agent operating context thin/missing
- `hapa-dev-proto` — full parity, adequate docs. Gaps: README lacks full human/agent context
- `hapa-dev-proto` — full parity, adequate docs. Gaps: README lacks full human/agent context

## Notes and caveats

- `Markdown/README UI signal` is intentionally conservative as a static-search flag; it should be replaced with live UI smoke evidence for each active app.

- Several Codex paths are snapshots or upstream runtimes, not necessarily canonical active Hapa apps. They are included because their paths contain Hapa work and may need either standards adoption or explicit exception labels.

- Knowledgebases and production-run folders should document consumption/operation, but they do not automatically need full API/CLI/UI parity unless packaged as node apps.


## Required next verification pass per app

For each active app: run README/doc coverage check, API health/capabilities smoke, CLI smoke, UI smoke, and Docs/README viewer smoke. Then update this audit row from `static signal` to `verified`.


## Healing note - hapa-cultivation-duel (t_c9803e96)

Repo-readable docs were healed to adequate with README, AGENTS.md, and docs/FEATURE_PARITY.md. Determination remains partial / Codex snapshot exception: scriptable CLI, loopback API, UI README/Markdown viewer, and deterministic headless smoke remain absent.
