---
title: ComfyUI Local Install
type: repository / local media node
status: documented local install
node_key: comfyui-local-install
source_path: "$HAPA_HOME/comfy-ui"
scanned_at: 2026-05-21T22:25:24Z
license_posture: "Hapa-local additions MIT under Hapa.ai / Calder Wong; upstream ComfyUI GPL-3.0 preserved in repo THIRD_PARTY_NOTICES.md"
tags:
  - Hapa
  - node
  - ComfyUI
  - local-ai
  - media-forge
---

# ComfyUI Local Install

## Node Classification

- Type: repository / local media node
- Source path: `$HAPA_HOME/comfy-ui`
- Related existing node scaffold: [[Nodes/Existing/hapa-cu|hapa-cu]]
- Repo docs updated: `$HAPA_HOME/comfy-ui/README.md`, `$HAPA_HOME/comfy-ui/CAMPFIRE.md`, `$HAPA_HOME/comfy-ui/LICENSE`, `$HAPA_HOME/comfy-ui/THIRD_PARTY_NOTICES.md`

## Verified Facts

- The repository is a ComfyUI checkout on git branch `master` tracking `origin/master`.
- `pyproject.toml` names the project `ComfyUI`, version `0.3.76`, Python `>=3.9`, and points documentation to `https://docs.comfy.org/`.
- `README.md` describes ComfyUI as a graph/node/flowchart interface for advanced Stable Diffusion and generative media workflows.
- `comfy/cli_args.py` defines default serving as `--listen 127.0.0.1` and `--port 8188`; `--listen` without a value listens on all IPv4/IPv6 interfaces.
- CLI args expose data roots for `models`, `input`, `output`, `temp`, `custom_nodes`, and `user` through base/input/output/temp directory flags.
- `comfy_api_nodes/README.md` documents external API nodes and staging/prod Comfy API codegen flows; `--disable-api-nodes` disables API nodes and prevents frontend internet communication.
- Tests documented in-repo include `pytest tests-unit/` and `pytest tests/inference` after installing their requirements; this host currently has `python3` but no `python` shim and no `pytest` module installed.

## Hapa Role

ComfyUI Local Install is the Hapa media forge: a local graph runtime for making and inspecting images, video, audio, workflow JSON, prompt experiments, and generated files that can become Hapa cards, canon illustrations, Phamiliar visual references, and app assets.

Use it when Hapa needs:

- Card art or visual studies for [[Cards/Hapa Dev Proto Cards/Index|Hapa Dev Proto Cards]].
- Reproducible visual workflow captures with seeds and embedded metadata.
- Local model tests before turning a render pattern into a product affordance.
- Media artifacts that should be linked back into the wiki with provenance.

## Inputs / Outputs

- Inputs: model files under `models/`, uploads or source images under `input/`, workflow JSON, prompts, custom nodes, API-node credentials/config where applicable.
- Outputs: generated media under `output/`, temporary intermediates under `temp/`, workflow metadata embedded in supported generated files, and user state under `user/`.

## Ports / Auth

- Default local URL: `http://127.0.0.1:8188`.
- Network exposure: `--listen` can expose the app beyond localhost; no repository-local auth guarantee was verified in this sweep.
- TLS: `--tls-keyfile` and `--tls-certfile` switch access to HTTPS when configured.

## License / Bananas

- Hapa-local documentation and orchestration additions are MIT under Hapa.ai / Calder Wong.
- Contributors may opt into Bananas work-contribution tracking for attribution of Hapa-local docs, workflows, prompt packs, node wrappers, and integration glue.
- Upstream and third-party notices are not to be removed; this sweep preserved the upstream GPL-3.0 text in `$HAPA_HOME/comfy-ui/THIRD_PARTY_NOTICES.md` and left nested frontend/litegraph licenses in place.

## Provenance

- Created/updated by Kanban task `t_6ee1d5a5` during the Hapa.ai workspace documentation/licensing sweep.
- Repository-local changes added Hapa context, CAMPFIRE routing notes, MIT/Bananas attribution language, and third-party notice preservation.

## Related

- [[Nodes/Index|Nodes Index]]
- [[Nodes/Existing/hapa-cu|hapa-cu]]
- [[Cards/Hapa Dev Proto Cards/Index|Hapa Dev Proto Cards]]
- [[Canon/Living Canon Map|Living Canon Map]]

<!-- HAPA-NODE-ICON:START -->
## Node Icon

![ComfyUI Local Install node icon](../../Cards/Node Icon Cards/Media/comfyui-local-install/card.svg)

Icon card: [ComfyUI Local Install Icon Card](../../Cards/Node Icon Cards/Cards/comfyui-local-install.md)

Icon slug: `comfyui-local-install`
<!-- HAPA-NODE-ICON:END -->
