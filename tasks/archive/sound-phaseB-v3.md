---
agent: sound
status: DONE          # TODO | IN_PROGRESS | DONE | REVISE | BLOCKED
version: 3            # bumped by the Producer on each revision (v1–v2 were phase A; v3 = phase B)
phase: B-edit
depends_on: [tasks/animator.md, tasks/archive/sound-phaseA-v2.md]
---
# Task: Phase B: render the final trailer video

## Creative brief
Launch trailer for **Duskbound Delivery**, Pixel Forge Studio's first game, which ships next month.
The animation (`reviews/animator-v1.md`) and your music (`reviews/sound-v2.md`) both passed QA.
Cut them together into the final 1280×720 trailer, which goes on the store page.

## Inputs
- `output/animation/trailer.html` — approved animation (animator v1, PASS)
- `output/audio/theme.wav` — approved music (sound v2, PASS)
- `output/creative/storyboard.md` — beat map, to spot-check sync
- `output/creative/store-copy.md` — the 3 screenshot alt-texts (for choosing stills)
- `agents/sound-editor.md` — phase B outputs + Quality bar

## Deliverables
- `output/video/trailer.mp4` — `node scripts/render-trailer.mjs output/animation/trailer.html output/audio/theme.wav output/video/trailer.mp4`
- `output/video/contact-sheet.png` — `bash scripts/contact-sheet.sh output/video/trailer.mp4 output/video/contact-sheet.png`
- `output/video/probe.txt` — `ffprobe -v error -show_entries format=duration:stream=codec_type,width,height -of compact output/video/trailer.mp4`
- `output/video/screenshot-1.png`, `screenshot-2.png`, `screenshot-3.png` — full-frame 1280×720 stills,
  one per moment described by the 3 alt-texts in `store-copy.md` (e.g. `ffmpeg -ss <t> -i output/video/trailer.mp4 -frames:v 1 <out>`).
  List the timestamps you used in your handoff note.

## Acceptance criteria
- [ ] MP4 is 1280×720, 30 fps, has a video and an audio stream, 30–45 s (expected 36.0 s), plays start to end.
- [ ] Crisp nearest-neighbour upscale (no blur) in the contact sheet.
- [ ] Audio in sync: accents land on the visual cuts (spot-check 8.0, 27.0 and 36.0 s).
- [ ] Three 1280×720 screenshots exist and match the store-copy alt-texts.
- [ ] Do not change `trailer.html` or `theme.wav`. If something is wrong with them, set BLOCKED and say why.

## Notes from the Producer
- Phase A is closed (PASS). Its record is in `tasks/archive/sound-phaseA-v2.md`. This task is the render only.
- The screenshots are a small brief-specific extra so the store page has real stills.

## Handoff note
- Rendered the final trailer to `output/video/trailer.mp4` using the approved animation and Phase A music; neither source file was changed.
- Generated `output/video/contact-sheet.png` and visually checked the 18-frame sheet: the 320×180 artwork remains crisp after nearest-neighbour upscale.
- Generated `output/video/probe.txt`; validation confirms 1280×720, 30 fps, 36.000 s, video + audio streams, and both streams start at 0.000 s and run 36.000 s.
- Generated 1280×720 store stills: `screenshot-1.png` at 10.5 s (crate shadow bridge), `screenshot-2.png` at 20.5 s (daylight bottle in the awakened bell machine), and `screenshot-3.png` at 15.5 s (post-shadow swap behind the closed gate).
- Spot-check timing follows the frame-exact 8.0/27.0/36.0 storyboard cuts and the muxed audio has no start offset; `git diff --check` passes.
