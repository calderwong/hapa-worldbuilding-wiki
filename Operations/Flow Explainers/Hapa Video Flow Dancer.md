---
title: Hapa Video Flow Dancer
type: flow-explainer
status: prototype-skill
source_skill: $HAPA_HOME/.codex/skills/hapa-video-flow-dancer
source_folder: $HAPA_DESKTOP_ROOT/card-animations
generated_at: 2026-05-28T18:45:00Z
---

# Hapa Video Flow Dancer

## Objective

Analyze short avatar dancing, fighting, and pose-transition clips, match visually compatible first/last/middle frames, and build a continuous transition tree that a music-driven player can traverse.

## Route Beats

1. `card-animations folder -> video-flow scanner [DATA]`: local clips are probed with `ffprobe`, sampled with `ffmpeg`, hashed, and inserted into SQLite.
2. `video-flow scanner -> frame-match graph [DATA]`: first, last, and middle frames become comparable graph nodes; visual hash distance becomes match confidence.
3. `frame-match graph -> transition tree [DATA]`: any source frame that matches another video's first frame becomes a jump option.
4. `transition tree -> MVP player [UI]`: the browser reads `flow.json`, plays muted video clips, and switches clips at matched timestamps.
5. `music file -> audio intensity controller [UI]`: Web Audio estimates energy and high-frequency content, modulating playback speed and transition choice breadth.
6. `MVP run -> future Hapa app/node [API/CLI/UI]`: the SQLite schema and CLI become the app contract; the player becomes a UI surface.
7. `future Hapa app/node -> Second Brain / Wiki [DATA]`: stable flow records, provenance, and avatar/video relations should sync back to Hapa memory.

## Blue Architect Explanation

The flow starts with a folder of short generated avatar clips. Each clip is treated as an artifact with hidden doors: its first frame, its last frame, and sampled middle frames. The scanner turns those frames into perceptual hashes so Hapa can ask a practical question: where can this motion jump without breaking the visual spell?

Once those doors are found, the transition tree becomes a choreography map. A video does not have to wait until the end to continue. If the current pose matches the start of another clip, the player can jump there and keep the avatar moving. This is how many small first/last-frame generations become one larger continuous motion field.

The MVP player keeps the video muted and lets a local song lead. Quiet moments stay conservative and favor smooth loops. Intense moments increase playback speed and open a wider choice pool, so the avatar can branch harder with the music while staying inside the approved frame graph.

## Record Rule

The SQLite database is the prototype source of truth. The Hapa Wiki stores the flow explainer and future canon/provenance notes. Hapa Second Brain should eventually store run summaries, approved transition decisions, source avatar links, and app/node capability records.

## Flow Card

- Verb: `WEAVE`
- Type: `Avatar Motion Flow`
- Rank: `Mythic Prototype`
- Grade: `A-`
- Effect: Unlocks path choices from the currently playing frame to any clip whose start frame matches that moment.
- Risk: False-positive frame matches can create visual pops; sparse graphs can trap playback in a small loop.
