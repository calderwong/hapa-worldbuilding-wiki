# Avatar Sheet To Trellis 3D Asset

## Objective

Turn Avatar Dashboard character sheets and concept photos into provenance-bearing 3D asset jobs through `hapa-avatar-3d-node` and `.hapaTrellis`.

## Route Script

1. `hapa-avatar-dashboard -> hapa-avatar-3d-node [DATA]`: the node reads `$HAPA_AVATAR_DASHBOARD_ROOT/data/avatar-index.json`, including OCR, image kinds, visual extraction, source folders, and existing model records.
2. `hapa-avatar-3d-node -> agent skill [API]`: the node returns a plan. The agent accepts `use_existing`, inspects `use_existing_review`, or generates a missing clean full-body source when the plan says `needs_generation`.
3. `agent skill -> hapa-avatar-3d-node [DATA]`: usable source images are cropped, normalized to `trellis_source.png`, and recorded in `manifest.json` with avatar id, selected source image, crop method, and hashes.
4. `hapa-avatar-3d-node -> hapa-trellis [API]`: the queue submits a `generate.3d_asset` command with the prepared image path and avatar provenance.
5. `hapa-trellis -> Hapa asset/card layer [DATA]`: Trellis writes the generated `.glb` or `.obj`, validates it, and mints a card that points back to the prepared image and generation command.

## Blue Architect Explanation

The Avatar Dashboard is the memory surface: it knows where the sheets live and what text was found inside them. The 3D pipeline does not treat every image as usable, because many avatar files are beautiful but structurally wrong for image-to-3D. A dossier with text blocks, portraits, and kit callouts is canon-rich, but it is a poor mesh seed.

The avatar 3D node acts as the staging brain. It looks for useful OCR labels like `full figure`, `full body`, `front view`, `side view`, and `back view`, then creates a clean square `trellis_source.png`. If the best image is only a portrait or a crowded sheet, the node stops and returns a generation prompt. That lets an agent create the missing source view before spending Trellis time.

Trellis remains the 3D generator and card minter. It receives only prepared source images plus provenance. The final asset therefore remembers the avatar id, original sheet, crop method, manifest, and Trellis task, so later nodes can inspect whether the 3D object came from a direct sheet crop or from a generated bridge image.

## Flow Card

- `verb`: EMBODY
- `type`: Avatar Asset Pipeline
- `rank`: Rare
- `grade`: A
- `description`: Converts Hapa avatar character sheets into Trellis-ready source images and queued 3D asset jobs.
- `effect`: Produces a staged source image, manifest, Trellis task, and generated model card when the engine is ready.
- `risk`: Bad source views can produce low-quality meshes; the node blocks weak cases and asks for a generated full-body source instead.
- `stats`: impact 9, reliability 7, complexity 7, cost 6, speed 5, teaching 9

## Record Rule

- Avatar Dashboard keeps the source record.
- `hapa-avatar-3d-node` keeps staging decisions, prepared sources, manifests, and queue status.
- `.hapaTrellis` keeps task, asset, validation, and card records.
- Atlas or the card layer should index the final relationship: avatar -> prepared source -> Trellis task -> 3D asset card.
