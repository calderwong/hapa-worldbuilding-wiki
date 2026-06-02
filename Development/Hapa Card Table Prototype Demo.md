---
title: Hapa Card Table Prototype Demo
type: prototype demo
status: recorded
recorded: 2026-05-27
source_app: http://127.0.0.1:5177/
---

# Hapa Card Table Prototype Demo

This page preserves the recorded walkthrough of the Hapa card table prototype for human reference and content use. It captures the current design direction for Hapa cards as futuristic, stateful, metallic game objects rather than flat cardboard cards.

![[Assets/Videos/Node Demos/hapa-card-table-feature-demo-poster.png]]

Video: ![[Assets/Videos/Node Demos/hapa-card-table-feature-demo-2026-05-27.mp4]]

## What It Shows

- A futuristic tabletop with Creation, Active, and Archive snap sockets.
- A card forge materializing a metallic Hapa card with neon rarity/state feedback.
- Three different cards staged and merged into a new composite card.
- A looping Hapa signal video embedded into a 3D card surface.
- Dragging the video card like a tabletop game object and snapping it into Active state.
- Ship cards constructing rotating procedural ships: Void Skiff, Archive Frigate, and Flow Runner.
- Replacing the active ship card to swap the constructed ship in place.

## Shot List

| Time | Beat | Use |
|---|---|---|
| 00:00-00:02 | Overview of the Hapa 3D card table, forge, sockets, ship hand, and video hand. | Establishing shot for content or product reference. |
| 00:02-00:06 | Assemble Card animation materializes a metallic Hapa card into the Creation socket. | Shows the card generation fantasy. |
| 00:06-00:09 | Stage Trio loads three distinct cards onto the surface. | Shows input set before a merge. |
| 00:09-00:15 | Merge Cards fractures the staged cards and recombines them into a new card. | Shows synthesis, fusion, and pack-opening style energy. |
| 00:15-00:17 | Reset returns the board to neutral. | Transition beat. |
| 00:17-00:19 | Embedded Hapa signal video card is shown in the video hand. | Shows cards as active media containers. |
| 00:19-00:22 | The video card is dragged from hand to board. | Shows tabletop manipulation. |
| 00:22-00:24 | Video card holds Active socket state and keeps looping. | Shows stateful media card behavior. |
| 00:24-00:29 | Void Skiff card constructs the first ship. | Shows card-to-object projection. |
| 00:29-00:34 | Archive Frigate replaces the active ship. | Shows card replacement updating the constructed object. |
| 00:34-00:39 | Flow Runner replaces the ship and rotates in the final state. | Closing hero beat. |

## Flow Script

- Codex browser recorder -> Hapa card table prototype [UI]: records the actual local prototype at `http://127.0.0.1:5177/`.
- Prototype animation states -> captioned video frames [DATA]: captures feature beats as labeled frames for later content editing.
- Captioned frames -> H.264 demo MP4 [DATA]: encodes a browser-compatible reference video.
- Demo package -> Hapa wiki [DATA]: stores the media and this page as canon/provenance.
- Demo package -> Hapa Second Brain [DATA]: stores a searchable retrieval article and agent note for future humans and agents.

## Flow Card

- Verb: DEMONSTRATE
- Type: Prototype Capture
- Rank: Rare
- Grade: A-
- Description: Records a playable Hapa card table prototype as a reusable content artifact and design reference.
- Effect: Turns an experimental game UI into a referenceable demo package with video, poster, shot list, provenance, and retrieval metadata.
- Risk: The demo captures a prototype state, not final product behavior. Future iterations should re-record after interaction, lighting, or game-rule changes.
- Stats: impact 8, reliability 8, complexity 5, cost 3, speed 7, teaching 9.

## Content Notes

Use this video as teaser/B-roll for the Hapa card object direction. The strongest content beats are the merge sequence, the active video card, and the card-to-ship construction loop. For a public-facing cut, add a shorter edit that opens directly on the card forge, jumps to merge, then ends on ship projection.

## Provenance

- Source app: `$HAPA_CODEX_ROOT/2026-05-27/can-you-generate-me-some-concept/hapa-card-table-prototype`
- Browser URL during capture: `http://127.0.0.1:5177/`
- Local video asset: `$HAPA_WIKI_ROOT/Assets/Videos/Node Demos/hapa-card-table-feature-demo-2026-05-27.mp4`
- Local poster asset: `$HAPA_WIKI_ROOT/Assets/Videos/Node Demos/hapa-card-table-feature-demo-poster.png`
- Capture date: 2026-05-27
- Recording method: scripted browser interaction and screenshot capture, then `ffmpeg` H.264 encode.
- Verification: video probed at 39.17 seconds, 1582x1224, 24 fps, 940 frames.
