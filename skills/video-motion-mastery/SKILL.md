---
name: video-motion-mastery
description: >-
  Production pipeline for high-retention 9:16 short-form video motion design
  (Reels, Shorts, TikTok) using Python, OpenCV 3D homography, Pillow glassmorphism,
  FFmpeg, and collision-safe ASS kinetic subtitles.
---

# Video Motion Mastery & 5-Layer Kinetic Pipeline

Use this skill when generating, scripting, or auditing automated 9:16 vertical video pipelines (`1080x1920`, `30/60 fps`) in Python + FFmpeg + OpenCV.

## 5-Layer Compositing Architecture

Never render flat static slides. Compose every scene from five distinct depth layers:

1. **Layer 1 — Atmospheric Video Canvas:** Continuous background footage blurred (`GaussianBlur 51px`) and darkened (`0.30x` luma) so foreground typography maintains WCAG AAA contrast.
2. **Layer 2 — Ambient Particle Field:** 75–85 rising particles (`vy = -1.0..-3.0 px/frame`, `1.5px` blur) in scene accent colors (`#00f0ff` cyan / `#ffd700` gold) for continuous motion cues.
3. **Layer 3 — True-Aspect 3D Kinetic Card:**
   - Preserve native aspect ratios (`fit_cover` Lanczos resampling) — never stretch or squash source photography.
   - Apply smooth internal camera push (`1.00x -> 1.06x` over scene duration) using floating-point subpixel cropping to eliminate integer jitter.
   - Apply 3D spatial perspective (`warp_perspective_3d` via `Rz @ Ry @ Rx` rotation matrix and pinhole camera projection `f = 1600.0`) with harmonic sine-wave levitation (`+/- 12px`).
4. **Layer 4 — Detached Frosted HUD Plate:** Floating glassmorphic title container (`860x136px`) positioned `24px` below the card with category badge and 2-line headline.
5. **Layer 5 — Collision-Safe Word-Burst Subtitles (`.ass`):**
   - Positioned strictly below the HUD plate (`MarginV >= 260px` on `1080x1920` canvas).
   - `Montserrat ExtraBold` `50–52pt`, `4–5px` dark outline, `2px` drop shadow, 1–3 word micro-bursts aligned to Whisper word timestamps.

## Reference Scripts

- `scripts/spatial_3d_compositor.py` — 3D homography perspective warp and frosted glass card generator (`Pillow` + `OpenCV` + `NumPy`).
- `scripts/whisper_to_ass.py` — Converts word-level Whisper JSON timestamps into `1080x1920` ASS subtitle files.
