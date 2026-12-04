---
agent: animator
status: DONE          # TODO | IN_PROGRESS | DONE | REVISE | BLOCKED
version: 1            # bumped by the Producer on each revision
phase: trailer
depends_on: [tasks/creative.md]
---
# Task: Draw the launch trailer as a deterministic canvas page

## Creative brief
Launch trailer for Pixel Forge Studio's first game, which ships next month. Turn the Creative
Director's storyboard into one self-contained HTML page that draws every shot on a 320×180 canvas,
frame-exact, so it renders to a crisp 1280×720 video. Its main job is to sell the twist and make
the hero memorable.

## Inputs
- `output/creative/storyboard.md` — shots, exact times, on-screen text, beat map
- `output/creative/palette.json` — the only colours you may use
- `output/creative/concept.md` — hero, setting, mechanics (for character consistency)
- `AGENTS.md`, `agents/pixel-animator.md` — technical contract + Quality bar

## Deliverables
- `output/animation/trailer.html` — single file, no network/external images, follows the contract
  (`#screen` 320×180, `window.TRAILER = {fps:30, duration}`, pure `window.drawFrame(t)`)
- `output/animation/preview.png` — contact sheet of your own render (delete `preview.mp4` after)

## Acceptance criteria
- [ ] `window.TRAILER.duration` equals the storyboard total; every shot starts and ends at its listed time (±1 frame).
- [ ] Every shot has motion (no static slide > 1.5 s, except a subtly animated title card).
- [ ] Every storyboard text appears exactly as spelled, ≥ 8 px tall, on screen ≥ 2 s.
- [ ] ≤ 16 colours, all from `palette.json`; crisp pixels, no anti-aliasing.
- [ ] Renders with zero page errors via `node scripts/render-trailer.mjs output/animation/trailer.html - output/animation/preview.mp4`.
- [ ] The hero is recognisably the same sprite in every shot.
- [ ] Normal page view plays in real time, pixelated upscale, black page, click-to-play `../audio/theme.wav` when it exists.

## Notes from the Producer
- Sound is composing the music in parallel from the same beat map, so stick to the cut times exactly.
- QA reviews the storyboard in parallel too. If it changes, I'll notify you. Adjust before marking DONE.
- Start with the `// SHOT TABLE` comment, then build helpers, then one function per shot.

## Handoff note
- **Made:** `output/animation/trailer.html` is one self-contained page that follows the contract (`#screen` 320×180, `window.TRAILER = {fps:30, duration:36}`, pure `drawFrame(t)` with a hash PRNG keyed on frame and pixel). It has a `// SHOT TABLE`, one function per shot, and cuts at 0/3/8/13/18/23/27/32/36 s, chosen by frame index so each cut is frame-exact. Opened without `?render=1` it plays in real time, pixelated on a black page, with a click-to-play button for `../audio/theme.wav` that appears only if the file loads.
- **Preview:** `output/animation/preview.png` is the contact sheet from `scripts/render-trailer.mjs`: 1080 frames, 36.000 s, zero page errors. `preview.mp4` has been deleted.
- **Checked:** I sampled 180 frames. Every pixel matched one of the 14 `palette.json` hex values at full opacity, and drawing the same `t` twice gave identical pixels. All 8 storyboard texts are in a built-in 5×7 pixel font, spelled exactly with the em dash. Captions are 2× (14 px tall), each fully on screen for at least 2.2 s. Per the QA tip, the title is a crisp 3× (21 px) pixel-font overlay. The lantern beam only reveals it, and it is fully drawn from 28.4 s to 32.0 s.
- **Hero:** Nix is the same 10×16 sprite in every shot: pink hood with a pointed tail, scarf, satchel and brass lantern. Shots 7 and 8 draw it at 2×. Usable shadow copies share one look everywhere: dark fill with a marching mint outline.
- **Known weaknesses:** At 1× Nix is small (16 px), so the face reads best in the 2× title and CTA shots. In shot 6 each sub-beat lasts only about 1 s after the whip-pan, so the key catch and the laser block go by fast. Frames exactly on a cut show the shot before its caption types on, which takes about 0.1–0.6 s.
