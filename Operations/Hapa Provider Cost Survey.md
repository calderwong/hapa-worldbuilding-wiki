---
title: Hapa Provider Cost Survey
type: operations
kind: provider-cost-survey
status: source-backed
created: 2026-05-27
updated: 2026-05-27
source: Codex local survey
retrieval_id: hapa-provider-cost-survey-2026-05-27
tags: [providers, costs, api, local-compute, mac-studio]
---

# Hapa Provider Cost Survey

This is the Second Brain copy of the provider and local-compute cost survey. It is designed to be read by humans in the wiki and by Hapa Node Space through API calls.

Source report: `$HAPA_CODEX_ROOT/2026-05-27/can-you-do-a-servey-of/hapa-provider-cost-survey.md`

Refresh cycle: `refresh-hapa-provider-cost-survey`

## Retrieval Contract

- Purpose: compare hosted API providers and local Mac Studio lanes by task, cost, latency, queue limits, and constraints.
- App owner: Hapa Node Space feature spine, `$HAPA_FRONT_DOOR_ROOT/electron/hapa-local.js`.
- API record id: `hapa-provider-cost-survey`.
- Safe update rule: refresh public pricing from primary provider docs; refresh local timing from non-destructive health checks, metadata summaries, or tiny probes; never print secrets.

## Local Inventory

| Surface | Providers / models found | Hapa status |
| --- | --- | --- |
| Hapa Dev Proto chat | Gemini, OpenAI, AIMLAPI, local llama/OpenAI-compatible | Active UI surface. Current code refs include `gpt-5.5`, `gpt-4.1-mini`, `gpt-4o`, `gemini-pro`, and `gemini-2.5-*`. |
| Hapa Dev Proto video loop queue | local `hapa-ltx`, OpenAI `sora-2`, OpenAI `sora-2-pro`, xAI `grok-imagine-video`, OpenRouter `google/veo-3.1` | Active queue path. Default caps: 100 each for local LTX, Sora 2, xAI, OpenRouter; Sora 2 Pro cap 0. Default concurrency: local LTX 1, Sora 4, Sora Pro 2, xAI 4, OpenRouter 4. |
| Hapa LTX node | local MLX `LTX-2.3`, `dgrauet/ltx-2.3-mlx-q8`, Z-Image helper path | Running on `127.0.0.1:8753`, healthy during the survey, `job_count=1149`. |
| Hapa Media / MLX Station | local `mflux`, `FLUX.1-schnell`, `FLUX.1-dev`, `Z-Image Turbo`, `Fibo`, LoRA paths | Running on `127.0.0.1:8723`, healthy. Default worker count is 1 unless `HAPA_MEDIA_NODE_MAX_WORKERS` is raised. |
| Hapa Game Generation / image-blaster | OpenGame, OpenRouter, World Labs Marble, FAL Hunyuan3D, ElevenLabs SFX | Running on `127.0.0.1:8746`, image-blaster mode enabled. Real runs require keyed hosted services. |
| Local OpenAI-compatible Qwen/MTPLX | `mtplx-qwen36-27b-optimized-speed`, 262144 context | Running on `127.0.0.1:8000`. Tiny probe returned server elapsed 0.709s, TTFT 0.527s, decode 43.15 tok/s. |
| Ollama | no local tags returned | Running on `127.0.0.1:11434`, but no models available through Ollama at survey time. |
| Hapa LLaDA node | local MLX `mlx-community/LLaDA2.0-mini-4bit` | Available code path, not confirmed running in this pass. |
| ComfyUI local install | local ComfyUI plus OpenRouter, Replicate, Groq, Claude, ElevenLabs, Runway node surfaces | Installed surface, not benchmarked in this pass. Treat remote-node availability as possible connectors, not active Hapa integrations. |

## Hosted Provider Cost Table

Representative text task cost assumes 4,000 input tokens and 1,000 output tokens. Representative video loop cost assumes 4 seconds at 720p unless otherwise noted.

| Provider | Model / route | Task | Parameters | Published price | Representative cost | Queue / return constraints |
| --- | --- | --- | --- | --- | --- | --- |
| OpenAI | `gpt-5.5` | high-end chat, coding, agent work | text/image input, text output | $5.00 input / $30.00 output per 1M tokens | about $0.050 for 4k in + 1k out | Rate limits depend on account tier. Batch can discount but returns async. |
| OpenAI | `gpt-5.4` | cheaper professional chat/coding | text/image input, text output | $2.50 input / $15.00 output per 1M tokens | about $0.025 | Same account-tier rate limit pattern. |
| OpenAI | `gpt-5.4-mini` | cheap fast subagent work | text/image input, text output | $0.75 input / $4.50 output per 1M tokens | about $0.0075 | Good default for routine classification/summarization. |
| OpenAI | `gpt-4.1` | legacy Hapa-compatible smart chat/tooling | 1M context, text/image input | $2.00 input / $8.00 output per 1M tokens | about $0.016 | Current docs recommend newer GPT-5 family for complex tasks. |
| OpenAI | `gpt-4.1-mini` | older cheap Hapa default/test model | 1M context, text/image input | $0.40 input / $1.60 output per 1M tokens | about $0.0032 | Still useful as low-cost compatibility path. |
| OpenAI | `gpt-4o` | older multimodal chat | 128k context, text/image input | $2.50 input / $10.00 output per 1M tokens | about $0.020 | Replaced in many workflows by newer GPT-5 family. |
| OpenAI | `gpt-4o-mini` | older fast cheap multimodal chat | 128k context, text/image input | $0.15 input / $0.60 output per 1M tokens | about $0.0012 | Lowest-cost older OpenAI text/image-input option found in Hapa refs. |
| OpenAI | `gpt-image-2` | image generation / image edit option | image + text tokens | Image tokens: $8 input / $30 output per 1M; text input $5 per 1M | depends on generated image token count | OpenAI image pricing is tokenized, so size/detail determine exact cost. |
| OpenAI | `sora-2` | paid 4s loop video | 720p portrait/landscape | $0.10/sec standard, $0.05/sec batch | $0.40 standard, $0.20 batch | Hapa queue default concurrency 4. |
| OpenAI | `sora-2-pro` | higher quality paid loop video | 720p, 1024p, 1080p | $0.30/sec 720p, $0.50/sec 1024p, $0.70/sec 1080p | $1.20 at 720p | Hapa default cap is 0, concurrency 2 if enabled. |
| OpenAI | `gpt-4o-transcribe`, `gpt-4o-mini-transcribe` | audio transcription | audio to text | $0.006/min and $0.003/min estimated cost | 10 min costs $0.06 or $0.03 | Refresh should map current OpenAI speech-to-text routes. |
| Google Gemini API | `gemini-2.5-pro` | smart LLM, coding, reasoning | standard prompts <= 200k | $1.25 input / $10 output per 1M; higher over 200k | about $0.015 | Free tier exists; paid tier rate limits vary. |
| Google Gemini API | `gemini-2.5-flash` | fast LLM, multimodal prompt work | text/image/video input, audio higher | $0.30 input / $2.50 output per 1M | about $0.0037 | Good Hapa default for cheap multimodal cognition. |
| Google Gemini API | `gemini-2.5-flash-lite` | very cheap batch/scale work | text/image/video input | $0.10 input / $0.40 output per 1M | about $0.0008 | Cheapest Google text/image route in this survey. |
| Google / Vertex / Gemini | `imagen-4-fast`, `imagen-4`, `imagen-4-ultra` | image generation | per generated image | $0.02, $0.04, $0.06 per image | 4 images: $0.08, $0.16, $0.24 | Per-image billing is simpler than tokenized image pricing. |
| Google Gemini API | `gemini-3-pro-image-preview` | native image generation preview | 1K/2K or 4K output images | output image equivalent $0.134 per 1K/2K, $0.24 per 4K | 4 x 1K/2K images: about $0.536 | Preview model, more restrictive limits likely. |
| Google Gemini API / Vertex | `veo-3.1` | video with or without audio | standard 720p/1080p | Gemini API with audio: $0.40/sec; Vertex no-audio: $0.20/sec | 4s: $1.60 with audio or $0.80 no audio | Google charges only for successful generated video in Gemini API docs. |
| Google Gemini API / Vertex | `veo-3.1-fast` | faster cheaper video | 720p/1080p/4K | Vertex no-audio: $0.08/sec 720p, $0.10/sec 1080p; Gemini API with audio: $0.10/sec 720p | 4s: $0.32 no-audio 720p or $0.40 with audio 720p | Good hosted comparison point for local LTX. |
| Google Gemini API / Vertex | `veo-3.1-lite` | cheapest Google video | 720p/1080p | Vertex no-audio: $0.03/sec 720p, $0.05/sec 1080p; Gemini API with audio: $0.05/sec 720p | 4s: $0.12 no-audio 720p or $0.20 with audio | 4K output not supported in Google Gemini API Lite line. |
| OpenRouter | `google/veo-3.1` | paid loop video in Hapa | Hapa sends duration, 720p, 16:9, no audio, first-frame image | OpenRouter page says from $0.40/sec; Hapa code estimates $0.50/sec | current page: $1.60 for 4s; Hapa estimate: $2.00 | Hapa queue default concurrency 4 and polls every 15s with 30 min timeout. This is a drift point. |
| xAI | `grok-imagine-video` | paid loop video | first frame + prompt + duration; xAI supports 480p/720p | 480p $0.05/sec, 720p $0.07/sec; image input $0.002 | 4s 720p image-to-video about $0.282 | xAI model page lists 70 requests/min; guide says max 15s. Hapa estimates $0.05/sec flat, so refresh should flag 720p. |
| fal | `fal-ai/z-image/turbo` | hosted text-to-image / edit fallback | 1-8 steps, up to 4MP, batch 1-4 | $0.005/MP, optional prompt expansion +$0.0025 | 1MP: $0.005; 4MP: $0.020 | fal bills successful outputs only; queue wait is not charged. Concurrency scales with prepaid credit history. |
| fal | `fal-ai/flux/schnell` | hosted fast image generation alternative | billed rounded to nearest MP | $0.003/MP | 1MP: $0.003 | Cheap hosted image route if Hapa connects it. |
| fal | `fal-ai/hunyuan3d/v2/turbo` | image-blaster object mesh generation | input image to 3D mesh | $0.14 per generation | 3 objects: $0.42 | Used by image-blaster object path. Queue wait not billed by fal. |
| fal / ElevenLabs | `fal-ai/elevenlabs/sound-effects/v2` | image-blaster ambient/object SFX | text to SFX | ElevenLabs API SFX: 100 credits default or 20 credits/sec if duration set; fal exact endpoint price should be refreshed when keyed | depends on duration/credit plan | Hapa script is `fal-elevenlabs-sfx.mjs`; keyed refresh should pull exact endpoint pricing. |
| World Labs | `marble-1.1` | image-blaster world generation | pano/text/image/multi-image/video input to world | API credits: $1 per 1,250 credits; standard world 1,500 credits plus pano generation if needed | image non-pano: 1,580 credits = about $1.264 | World API billing is separate from Marble app credits. |
| World Labs | `marble-1.1-plus` | larger world generation | 1,500 base + 0-1,500 variable world credits | image non-pano: 1,580-3,080 credits | about $1.264-$2.464 | Variable world generation can double the world cost. |
| World Labs | `marble-1.0-draft` | draft world iteration | draft generation | image non-pano: 230 credits | about $0.184 | Good cheap preflight path before standard world generation. |

## Local Mac Studio Capability Table

Hardware snapshot: Mac Studio `Mac15,14`, Apple M3 Ultra, 32 CPU cores, 80 GPU cores, 512 GB unified memory, Metal 4. Local dollar cost means API cost is $0; real cost is wall time, GPU/RAM occupancy, queue delay, and electricity.

| Local provider | Task comparable to hosted | Model / engine | Parameters observed | Queue / concurrency | Return time evidence | Constraints |
| --- | --- | --- | --- | --- | --- | --- |
| Hapa LTX Node | image-to-video / first-last-frame 4s loop | `LTX-2.3`, `dgrauet/ltx-2.3-mlx-q8`, two-stage local MLX | 704x480, 4s, 24fps, image_steps 9, quantize 4 | Hapa card loop queue uses concurrency 1 for local LTX. The LTX node itself starts a thread per submitted job. | Inferred from 1,069 local artifact request-to-output filesystem deltas: p50 194.7s, p90 206.5s, min 12.0s, max 367.5s. | Slower than hosted video, but no per-video API charge and good for sovereign/high-volume overnight runs. |
| Hapa Media / MLX Station | text-to-image / image-to-image | `mflux`, `Tongyi-MAI/Z-Image-Turbo`, FLUX options | observed 1024x1024, 9 steps, quantize 4 | Default `HAPA_MEDIA_NODE_MAX_WORKERS=1`; worker count can be raised, but memory/GPU contention dominates. | 18 metadata rows for 1024x1024 9-step Z-Image Turbo: median 41.48s, p90 70.46s. 256x256 1-step smoke samples: 1.32s to 6.4s. | Good local substitute for fal Z-Image when latency can be tens of seconds. |
| Local MTPLX Qwen server | text/chat/coding | `mtplx-qwen36-27b-optimized-speed` | OpenAI-compatible `/v1/chat/completions`, 262144 context | Current server process appears single-model; concurrency not stress-tested. | Tiny 23-token probe: server elapsed 0.709s, TTFT 0.527s, decode 43.15 tok/s, active memory about 18.9 GB, peak memory about 43.9 GB. | Strong local text lane with large memory footprint. Needs fuller benchmark for long prompts and parallel users. |
| Hapa Game Generation Node | game generation / image-to-scene pipeline | OpenGame + image-blaster wrapper | image-blaster mode enabled; upstream World Labs/FAL scripts present | Worker fetches one queued task at a time (`limit=1`). | Local health is green, but current real DB rows failed due missing/invalid source image or missing `WORLD_LABS_API_KEY`; no successful real timing available. | Not fully local: real image-blaster uses World Labs, FAL, and ElevenLabs. Stub mode is local and cheap for workflow validation. |
| Hapa LLaDA Node | local completion experimentation | `mlx-community/LLaDA2.0-mini-4bit` | default port 8085, local MLX | Not measured | Not running/benchmarked in this pass | Candidate local research model, not a production lane yet. |
| Ollama | local chat | none loaded | `/api/tags` returned empty model list | Not applicable | Not applicable | Install/pull models before counting it as a usable Hapa local lane. |
| ComfyUI local | image/video/audio workflows | local ComfyUI plus custom nodes | workflows vary | Not measured | Not measured | Huge connector surface, but needs per-workflow benchmark and installed-model inventory. |

## Suggested Routing By Task

| Task | Cheapest hosted lane | Fast hosted lane | Sovereign local lane | Notes |
| --- | --- | --- | --- | --- |
| Cheap text summarization/classification | Gemini 2.5 Flash-Lite or GPT-4o-mini | Gemini 2.5 Flash / GPT-5.4-mini | MTPLX Qwen | Local Qwen is effectively free per call but uses 19-44 GB memory in the observed probe. |
| Strong coding/reasoning | Gemini 2.5 Pro / GPT-5.4 | GPT-5.5 / Gemini 2.5 Pro priority | MTPLX Qwen, then hosted cross-check | Use hosted for final high-stakes reasoning, local for drafts and batch digestion. |
| Card image generation | fal Z-Image Turbo or Imagen 4 Fast | Imagen 4 / GPT-Image-2 | Hapa Media mflux Z-Image | Local image median around 41s for 1024x1024; fal is cheap if quality is acceptable. |
| 4s card loop video | xAI 480p/720p, Veo Lite/Fast no-audio | Sora 2 or Veo Fast | Hapa LTX | Local LTX is minutes; hosted is paid but usually faster. |
| Image-to-3D object | fal Hunyuan3D | fal Hunyuan3D | Trellis local path, not benchmarked here | Benchmark local Trellis before routing production. |
| Image-to-3D world | World Labs Marble draft/standard | World Labs Marble Plus | none equivalent yet | Hapa game node wraps this but real cost is hosted credits. |
| SFX / voice | fal/ElevenLabs | fal/ElevenLabs | local TTS adapter stubs, not benchmarked | Need a keyed fal pricing pull for exact SFX endpoint cost. |

## Source Links

- OpenAI API pricing: https://openai.com/api/pricing/
- OpenAI platform pricing: https://platform.openai.com/docs/pricing
- Google Gemini API pricing: https://ai.google.dev/gemini-api/docs/pricing
- OpenRouter `google/veo-3.1`: https://openrouter.ai/google/veo-3.1/api
- fal pricing docs: https://docs.fal.ai/documentation/model-apis/pricing
- xAI Grok Imagine Video: https://docs.x.ai/models/grok-imagine-video
- xAI video generation guide: https://docs.x.ai/docs/guides/video-generations
- World Labs API pricing: https://docs.worldlabs.ai/api/pricing

## Refresh Checklist

- Re-scan Hapa provider strings and queue constants in local repos.
- Refresh published pricing from primary provider docs.
- Refresh local health checks for Hapa Media, Hapa LTX, Hapa Game Generation, MTPLX Qwen, Ollama, and ComfyUI.
- Recompute representative task costs for text, image, video, 3D, world generation, audio transcription, and SFX.
- Flag drift between Hapa hardcoded price constants and provider pricing pages.
- Preserve this wiki page as the API-readable source of truth and keep the raw survey report linked above.
