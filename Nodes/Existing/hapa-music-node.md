---
title: Hapa YuE2 Music
node_id: music-node
canonical_id: hapa-music-node
type: local music generation node
status: prototype / local-qualified
source_path: "$HAPA_MUSIC_NODE_ROOT"
updated: 2026-09-20
upstream_model: m-a-p/YuE2-3B
tags: [node, music, yue2, mlx, local-first, desktop-launcher]
---

# Hapa YuE2 Music

Hapa YuE2 Music is the desktop identity for `hapa-music-node`, a local-first
Apple Silicon song-generation node. It turns lyrics and style text into an
editable ABC plan, semantic tokens, acoustic latents, and a 48 kHz stereo WAV.
The Hapa layer owns the local launcher, job and artifact persistence, API, CLI,
UI, export bundle, and operational documentation.

## Identity and provenance

- Canonical node: `hapa-music-node` at `$HAPA_MUSIC_NODE_ROOT`.
- Desktop app: `$HAPA_DESKTOP_ROOT/Hapa YuE2 Music.app`.
- Loopback service: `http://127.0.0.1:8745/`.
- Upstream model family: `m-a-p/YuE2-3B`.
- MLX adapter/model source: `ahmadw/YuE2-3B-MLX` revision `fe0a905`.
- Hapa does not own the YuE2 research, upstream implementation, or model weights.

The name is intentionally distinct from the older **Hapa Music** launcher,
which resolves to [[Nodes/Existing/hapa-song-registry|hapa-song-registry]].

## Model truth

Two local profiles are installed, and both use the same 3-billion-parameter
base model:

| Profile | Local directory | Approximate disk size | Role |
| --- | --- | ---: | --- |
| BF16 | `$HOME/Models/yue2-mlx/bf16` | 7.0 GB | default on this M3 Ultra |
| 8-bit | `$HOME/Models/yue2-mlx/8bit` | 4.2 GB | selectable alternate |

The 7.0 GB figure is storage size, not a 7B parameter count. No YuE2 7B model
is installed or selected by this node.

## Interfaces

- Desktop: open `Hapa YuE2 Music.app`.
- Launcher: `./launch_hapa_music_desktop.command start|status|doctor|stop`.
- UI: `GET /` after the service passes `GET /health`.
- Public probes: `GET /health`, `GET /ready`.
- Protected API: `/v1/*` with the node-local bearer token.
- CLI: `.venv/bin/python cli/hapa-music`.
- State: node-local SQLite/WAL plus `data/runs/<job_id>/` artifacts.

## Contracts and artifacts

- Job: `hapa.music.job.v1`.
- Run artifact: `hapa.music.run.v1`.
- Portable export: `hapa.music.bundle.v1` (proposed Hapa-local bundle contract).
- Artifact types include WAV audio, ABC score, semantic tokens, NumPy latents,
  lyrics, and style text.
- Generated media is not automatically published or uploaded.

## Desktop process boundary

```text
Hapa YuE2 Music.app
  -> launch_hapa_music_desktop.command start
     -> .venv/bin/python -m services.server
        -> MusicWorker
           -> services/worker_run.py (one child for a claimed inference job)
```

The launcher reuses a healthy service, refuses a foreign listener on port 8745,
polls readiness for at most 40 seconds, records the server PID it starts, and
stops only that recorded/listening PID. It installs no login item. Removing the
desktop app does not remove the model weights or generated artifacts.

## Ecosystem relationships

- [[Nodes/Existing/hapa-mlx-station|hapa-mlx-station]] supplied the loopback,
  bearer, job, artifact, and local-custody conventions; it is not a runtime host
  for this node today.
- [[Nodes/Existing/hapa-song-registry|hapa-song-registry]] is a candidate consumer
  for explicitly exported songs and metadata. No automatic write path is active.
- `hapa-music-viz` is a candidate consumer for explicitly selected WAV artifacts.
  No automatic write path is active.
- This wiki and Hapa Second Brain are derived documentation/search surfaces, not
  runtime dependencies and not authorities over the node's artifacts.
- Hapa Media Hub runtime registration remains unverified.

## Security, license, and publication boundaries

- The service binds to loopback by default and rejects foreign browser Origins.
- API access uses a local bearer token in `.node_token`.
- The current UI receives that bearer token through server-rendered same-origin
  HTML. This is a known parity gap against the newer Hapa HttpOnly-session browser
  standard; it is not described as full browser-auth conformance.
- Model weights remain outside Git. Generated media and the SQLite database remain
  ignored local data.
- Upstream code and weight terms are documented in the node's `LICENSE_NOTES.md`
  and `THIRD_PARTY_NOTICES.md`. The model-weight boundary is CC BY-NC 4.0 plus the
  documented individual-creator permission. The Hapa adapter's final project-level
  license is not represented as settled beyond those existing notices.

## Verification evidence

- Real BF16 and 8-bit full-plan generations completed on the qualified M3 Ultra.
- API lifecycle, cancellation, restart recovery, export/import, CLI, and browser
  playback were previously verified in the owning repository.
- The desktop launcher has a file-based start/health/stop lifecycle test.
- Node Space discovery, desktop identity, wiki registration, and Second Brain
  retrieval are verified in [[Operations/Hapa YuE2 Music Registration and Operations]].

## Retrieval handles

`hapa-music-node`, `Hapa YuE2 Music`, `YuE2-3B`, `YuE2 MLX`, `port 8745`,
`hapa.music.job.v1`, `hapa.music.bundle.v1`, `BF16`, `8-bit`.

## Related

- [[Operations/Hapa YuE2 Music Registration and Operations]]
- [[Nodes/Existing/hapa-mlx-station]]
- [[Nodes/Existing/hapa-song-registry]]
- [[Nodes/Proposed/Media-Generation-Node]]
