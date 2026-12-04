---
agent: sound
status: DONE          # TODO | IN_PROGRESS | DONE | REVISE | BLOCKED
version: 2            # bumped by the Producer on each revision
phase: A-music
depends_on: [tasks/creative.md]
---
# Task: Phase A: compose the trailer's chiptune theme

## Creative brief
Launch trailer for Pixel Forge Studio's first game, which ships next month. Write an original
chiptune track, synthesised in stdlib Python, that follows the storyboard's structure (intro →
build → drop at the twist → title-card sting → short tail) and puts an accent on every cut.
Tone: confident, punchy, catchy.

## Inputs
- `output/creative/storyboard.md` — shot times, music cues, `## Beat map` (cut times + BPM)
- `output/creative/concept.md` — mood and setting
- `AGENTS.md`, `agents/sound-editor.md` — music rules + Quality bar

## Deliverables
- `output/audio/make_music.py` — stdlib only; `python3 output/audio/make_music.py` regenerates the WAV
- `output/audio/theme.wav` — 44.1 kHz, 16-bit, length = storyboard total ±0.5 s
- `output/audio/cue-sheet.md` — time (s) | event | storyboard shot, covering every beat-map cut

## Acceptance criteria
- [ ] `make_music.py` runs from the repo root with no third-party packages.
- [ ] WAV duration matches the storyboard total ±0.5 s; peak < 32767 (≈ −1 dBFS, no clipping).
- [ ] 2× pulse, 1× triangle, 1× noise; short envelopes, no clicks.
- [ ] Every beat-map cut has an accent within ±33 ms, and the code places it there.
- [ ] Original melody, not a known tune.

## Notes from the Producer
- This is phase A only. Phase B (final render) is a later task after the animation passes QA.
- The animator works in parallel from the same beat map. Treat the storyboard as the timing source of truth.
- QA reviews the storyboard in parallel too. If it changes, I'll notify you. Adjust before marking DONE.

## Revision request (v2)
- Review: `reviews/sound-v1.md`. Fix every numbered item (2 fixes: audible accent at 27.000 s ±33 ms; final hit onset within 35.967–36.000 s).
- Keep the title-card contrast (QA nice-to-have): a short, sparse accent at 27.0 s, then let the sting breathe.
- Regenerate `theme.wav` and update `cue-sheet.md`. Duration stays 36.0 s ±0.5, peak < 32767.

## Handoff note (v1)
- Composed an original 36-second, 120 BPM chiptune with two pulse channels, triangle bass, and noise-style drums.
- Deliverables: `output/audio/make_music.py`, `output/audio/theme.wav`, and `output/audio/cue-sheet.md`.
- Every storyboard cut is represented in the cue sheet and accented in code at the exact beat-map time; the 27.0-second title cut is an intentional hard silence.
- Verified 44.1 kHz, 16-bit mono WAV, exactly 36.0 seconds, and peak −1.2 dBFS with no clipping.

## Handoff note
- Fix 1: Added a clearly audible, sparse high-square title-card tick at exactly 27.000 s in `output/audio/make_music.py`; waveform peak in 26.95–27.05 s is 9,580, with onset at 27.0001 s.
- Fix 2: Moved the final kick onset from 35.920 s to 35.980 s, inside the required 35.967–36.000 s window; the regenerated waveform shows a strong rise immediately after 35.980 s and stays within the WAV boundary.
- Regenerated `output/audio/theme.wav` and updated `output/audio/cue-sheet.md` to document both corrected cues.
- Re-verified 36.000 seconds, 44.1 kHz, 16-bit mono, and −1.2 dBFS peak with no clipping; `git diff --check` passes.
