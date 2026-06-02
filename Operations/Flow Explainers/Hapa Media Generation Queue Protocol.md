# Hapa Media Generation Queue Protocol

## Purpose

This protocol turns Hapa media prompts into throttled generation jobs. It keeps prompts, claims, generated files, provenance, UI state, and wiki records connected so images created from turn-skill, node, capability, and general-skill prompts return to the Hapa Second Brain instead of living as loose files.

## Current Coverage

- Queue jobs: 1,055
- Queued image jobs: 325
- Generated image jobs: 443
- Video direction jobs: 287

## Data Structures

- `hapa_visual_assets`: canonical media slots for nodes, node skills, general skills, turn skills, and style seeds.
- `media_generation_queue`: one job per visual asset and media type, including prompt, status, priority, throttle bucket, and output path.
- `media_generation_throttle_state`: bucket-level limits such as jobs per window and minimum seconds between claims.
- `media_generation_runs`: claim, complete, fail, and throttle reset audit trail.

## Operating Protocol

1. Seed prompts into the queue with `seed-media-queue`. Include video direction jobs only when a provider handoff is intended.
2. Claim work with `claim-media-jobs`; the claim step enforces the active throttle bucket before exposing prompts.
3. Generate only the claimed prompt. Do not bypass `running` state when a job has been claimed.
4. Save or locate the generated image, then complete the job with `complete-media-job`.
5. Completion copies the file into `public/generated/media-queue`, updates `hapa_visual_assets`, unlocks dependent video direction jobs, and records attribution/derivation.
6. Refresh the UI or query `/api/media-queue` to verify the job moved from `running` to `generated`.

## Bruce Lee Compression

Use the queue as the form. Absorb the prompt. Generate one claimed asset. Discard loose files and duplicate work. Add the image back to the Second Brain with provenance, throttling, and a clear path for the next agent.

## Current Work Surface

- **Hapa Node Capability Style Seed** `image` / `generated` / `image:gpt-image` -> /generated/node-assets/hapa-node-capability-style-seed.png
- **Build: Design System / Operator UX** `image` / `generated` / `image:gpt-image` -> /generated/media-queue/turn-skill/build-design-system-operator-ux/skill-hero-de1b0873e8d0fe8b.png
- **Build: Hapa Ecosystem Architecture** `image` / `generated` / `image:gpt-image` -> /generated/media-queue/turn-skill/build-hapa-ecosystem-architecture/skill-hero-9725c5252a638a92.png
- **Build: Local Runtime / DevOps** `image` / `generated` / `image:gpt-image` -> /generated/media-queue/turn-skill/build-local-runtime-devops/skill-hero-8e4a66899b919dd1.png
- **Build: Worldbuilding / Lore Taxonomy** `image` / `generated` / `image:gpt-image` -> /generated/media-queue/turn-skill/build-worldbuilding-lore-taxonomy/skill-hero-d83140867e6795ba.png
- **Build: Frontend Dashboard Composition** `image` / `generated` / `image:gpt-image` -> /generated/media-queue/turn-skill/build-frontend-dashboard-composition/skill-hero-e83b1551c5965189.png
- **Build: Test Automation / Smoke Validation** `image` / `generated` / `image:gpt-image` -> /generated/media-queue/turn-skill/build-test-automation-smoke-validation/skill-hero-5417b38cded01a2a.png
- **Build: API Contract / Payload Design** `image` / `generated` / `image:gpt-image` -> /generated/media-queue/turn-skill/build-api-contract-payload-design/skill-hero-56d8007840d17abc.png
- **Build: Narrative Systems / Game Mechanics** `image` / `generated` / `image:gpt-image` -> /generated/media-queue/turn-skill/build-narrative-systems-game-mechanics/skill-hero-68b1ce0fa567ab13.png
- **Debug: Local Runtime / DevOps** `image` / `generated` / `image:gpt-image` -> /generated/media-queue/turn-skill/debug-local-runtime-devops/skill-hero-0a0243103f67129b.png
- **Build: Data Visualization / Sensemaking UI** `image` / `generated` / `image:gpt-image` -> /generated/media-queue/turn-skill/build-data-visualization-sensemaking-ui/skill-hero-8ea870447ada206f.png
- **Debug: Test Automation / Smoke Validation** `image` / `generated` / `image:gpt-image` -> /generated/media-queue/turn-skill/debug-test-automation-smoke-validation/skill-hero-0ddb9b7b311d287c.png
- **Design: Design System / Operator UX** `image` / `generated` / `image:gpt-image` -> /generated/media-queue/turn-skill/design-design-system-operator-ux/skill-hero-73e0e4900f17e774.png
- **Build: Hapa Card / Artifact System Design** `image` / `generated` / `image:gpt-image` -> /generated/media-queue/turn-skill/build-hapa-card-artifact-system-design/skill-hero-a2c8ea8165bbbef8.png
- **Build: Technical Writing / Documentation** `image` / `generated` / `image:gpt-image` -> /generated/media-queue/turn-skill/build-technical-writing-documentation/skill-hero-4cd76c54f27ca969.png
- **Build: Browser QA / Screenshot Verification** `image` / `generated` / `image:gpt-image` -> /generated/media-queue/turn-skill/build-browser-qa-screenshot-verification/skill-hero-4fdac81415c40a74.png

## CLI

```bash
python3 hapa_second_brain/second_brain.py seed-media-queue --include-video
python3 hapa_second_brain/second_brain.py media-queue --status queued --media-type image
python3 hapa_second_brain/second_brain.py claim-media-jobs --limit 1
python3 hapa_second_brain/second_brain.py complete-media-job <job_id> --local-path /path/to/generated.png
```

## API

```text
GET /api/media-queue
POST /api/media-queue/seed
POST /api/media-queue/claim
POST /api/media-queue/complete
```
