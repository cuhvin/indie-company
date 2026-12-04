---
agent: qa
status: DONE          # TODO | IN_PROGRESS | DONE | REVISE | BLOCKED
version: 3            # bumped by the Producer on each revision
phase: review-audio-v2
depends_on: [tasks/sound.md]
---
# Task: Review round 3: sound phase A v2 (revision check)

## Creative brief
Launch trailer for **Duskbound Delivery**. You sent sound phase A v1 back for revision with 2 fixes
(`reviews/sound-v1.md`). Sound has delivered v2. Confirm each numbered fix was really made, and
re-check the full phase A Quality bar so the fixes didn't break anything else. The animation already
passed (`reviews/animator-v1.md`).

## Inputs
- `reviews/sound-v1.md` — your prior verdict and the 2 required fixes
- `tasks/sound.md` — revision request + the v2 handoff note answering each fix
- `output/audio/make_music.py`, `output/audio/theme.wav`, `output/audio/cue-sheet.md` — sound A v2
- `output/creative/storyboard.md` (`## Beat map`) — timing source of truth
- `agents/sound-editor.md` — Quality bar (phase A items); `agents/qa-critic.md` — template + verdict rules

## Deliverables
- `reviews/sound-v2.md` — verdict file in the exact template

## Acceptance criteria
- [ ] Fix 1 (accent at 27.000 s ±33 ms) and fix 2 (final onset within 35.967–36.000 s) are each verified independently in code and waveform, not taken from the handoff note.
- [ ] `make_music.py` re-run from the repo root; duration, sample rate and peak measured with Python `wave`.
- [ ] Every beat-map cut is re-checked for an accent within ±33 ms.
- [ ] Verdict follows the rules in `agents/qa-critic.md`.

## Notes from the Producer
- Review phase A only. The final MP4 (phase B) comes after this.

## Handoff note

- Sound phase A v2 verdict: PASS.
- Saved the revision verdict to `reviews/sound-v2.md`.
- Independently verified both fixes: 27.00063 s waveform onset for the 27.0 s tick and 35.98005 s onset for the final hit.
- Re-ran the generator and measured the WAV at 36.000 s, 44.1 kHz, 16-bit mono, peak −1.16 dBFS; all storyboard cuts pass the ±33 ms accent rule.
