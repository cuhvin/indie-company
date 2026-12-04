---
agent: qa
status: DONE          # TODO | IN_PROGRESS | DONE | REVISE | BLOCKED
version: 4            # bumped by the Producer on each revision
phase: review-final-video
depends_on: [tasks/sound.md]
---
# Task: Review round 4: final trailer video (sound phase B, v3)

## Creative brief
Launch trailer for **Duskbound Delivery**, Pixel Forge Studio's first game, which ships next month.
Sound has rendered the approved animation (`reviews/animator-v1.md`, PASS) together with the approved
music (`reviews/sound-v2.md`, PASS). This MP4 and its stills go straight onto the store page. Judge the
final video against the phase B Quality bar and the studio bible.

## Inputs
- `output/video/trailer.mp4`, `output/video/contact-sheet.png`, `output/video/probe.txt`
- `output/video/screenshot-1.png`, `screenshot-2.png`, `screenshot-3.png` + alt-texts in `output/creative/store-copy.md`
- `tasks/sound.md` — phase B criteria + handoff note (timestamps used)
- `output/creative/storyboard.md` — beat map; `AGENTS.md` — studio bible
- `agents/sound-editor.md` (phase B Quality bar), `agents/qa-critic.md` (template + verdict rules)

## Deliverables
- `reviews/sound-v3.md` — verdict file in the exact template
- `reviews/final-sheet.png` — your own contact sheet of `output/video/trailer.mp4`

## Acceptance criteria
- [ ] Run `ffprobe` yourself: 1280×720, 30 fps, video + audio streams, 30–45 s.
- [ ] Contact sheet made and viewed: crisp pixels, all 8 shots and the title/CTA present.
- [ ] A/V sync spot-checked at 8.0, 27.0 and 36.0 s (for example, extract audio with ffmpeg and check onsets).
- [ ] Screenshots are 1280×720 and match their alt-texts.
- [ ] Verdict follows the rules in `agents/qa-critic.md`.

## Notes from the Producer
- This is the last review before release.

## Handoff note

- Final trailer v3 verdict: PASS.
- Saved the release verdict to `reviews/sound-v3.md`.
- Generated and viewed the independent final contact sheet at `reviews/final-sheet.png`; all eight shots, title, and CTA are present with crisp pixels.
- Independently verified MP4 properties: 1280×720, 30 fps, 36.000 s, video + audio streams; muxed audio onsets at 8.0, 27.0, and 36.0 s pass sync tolerance.
- Verified all three 1280×720 screenshots against their store alt-texts.
