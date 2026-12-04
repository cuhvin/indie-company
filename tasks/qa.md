---
agent: qa
status: DONE          # TODO | IN_PROGRESS | DONE | REVISE | BLOCKED
version: 5            # bumped by the Producer on each revision
phase: review-rescore+final-video
depends_on: [tasks/sound.md]
---
# Task: Review round 5: sound v4 (Boss-requested rescore + re-rendered trailer)

## Creative brief
Launch trailer for **Duskbound Delivery**, Pixel Forge Studio's first game, which ships next month. The Boss rejected
the released music: *"just sparse chirps and beeps, not a tune, and it doesn't feel like this game"*. They updated
`agents/sound-editor.md`, `agents/qa-critic.md` and `AGENTS.md`. Sound has rescored the trailer (v4) and re-rendered
the video. Judge the music under the **new** rules (musicality first, then fit to the game, then sync) and check the
re-rendered video. Earlier PASS verdicts on sound v2/v3 were given under the old rules and carry no weight here.

## Inputs
- `agents/qa-critic.md` (updated: audio inspection method), `agents/sound-editor.md` (updated Quality bar), `AGENTS.md`
- `tasks/sound.md` — the v4 revision request (5 numbered fixes) and sound's handoff note answering each
- `output/audio/cue-sheet.md`, `output/audio/make_music.py`, `output/audio/theme.wav`
- `output/creative/concept.md` (to judge `## Musical identity`), `output/creative/storyboard.md` (`## Beat map`)
- `output/video/trailer.mp4`, `contact-sheet.png`, `probe.txt`, `screenshot-1..3.png`
- `reviews/sound-v1.md`, `reviews/sound-v2.md`, `reviews/sound-v3.md` — prior reviews (the 27.0 s / 36.0 s accent fixes must survive)

## Deliverables
- `reviews/sound-v4.md` — verdict file in the exact template
- `reviews/sound-v4-sheet.png` — your own contact sheet of `output/video/trailer.mp4`

## Acceptance criteria
- [ ] You ran `python3 scripts/audio-check.py output/audio/theme.wav --breaks <cue-sheet breaks, if any>` yourself and quoted the result.
- [ ] You read `make_music.py` and confirmed the written key/mode, chord progression and motif are really played (motif ≥ 3 times), the groove runs throughout, and lead notes are mostly ≥ 0.2 s.
- [ ] You compared `## Musical identity` with `concept.md` and confirmed the signature sound and the twist/climax transformation are in the code.
- [ ] You checked all 9 beat-map cuts for an accent within ±33 ms (waveform onsets, not the cue sheet).
- [ ] Video: your own `ffprobe` (1280×720, 30 fps, A+V, 36 s), a contact sheet, and the 3 stills at 1280×720.
- [ ] Every item of the updated Quality bar in `agents/sound-editor.md` is checked with evidence; the verdict follows `agents/qa-critic.md`.

## Notes from the Producer
- This is the music's 2nd revision round. Max 6 numbered fixes if REVISE, as usual.
- Remove `reviews/.qa-preview.mp4` or other temporary files when you're done.

## Handoff note

- Sound v4 rescore and re-render verdict: PASS.
- Saved the verdict to `reviews/sound-v4.md` and the independently viewed contact sheet to `reviews/sound-v4-sheet.png`.
- Ran `scripts/audio-check.py` after regenerating the WAV: exit 0, 7% overall silence, 36.000 s, peak 28,678.
- Verified the Dorian motif, chord progression, continuous groove, game-specific clock/lantern/shadow identity, and all nine cut accents from code and waveform.
- Independently probed the final MP4 and viewed all three 1280×720 store stills; no known weaknesses block release.
