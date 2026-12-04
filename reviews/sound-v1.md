# Review: sound v1
Verdict: REVISE

## Scores (1–5)
| Criterion | Score | Evidence |
|---|---|---|
| Meets the brief | 4 | The 36-second original chiptune follows the trailer structure and covers the cue sheet, but two cut-accent requirements fail. |
| Quality bar compliance | 2 | Format, duration, peak, channels, and most accents pass; 27.0 s and 36.0 s do not have qualifying accents under the stated ±33 ms rule. |
| Craft / polish | 4 | Enveloped pulse/triangle/noise synthesis and sensible section changes are well constructed; the title silence is musically intentional but conflicts with the acceptance rule. |
| Consistency with other deliverables | 4 | The 120 BPM, 36-second structure and storyboard cues align, apart from the two cut-accent exceptions. |

## Quality bar check
- [x] `make_music.py` runs from repo root with no third-party packages — `output/audio/make_music.py:1-7` uses Python stdlib modules only; `python3 output/audio/make_music.py` completed and regenerated the WAV.
- [x] WAV duration matches trailer ±0.5 s; no clipping — measured `output/audio/theme.wav` at 44,100 Hz, 1,587,600 frames, 36.000 s; peak was 28,665 / −1.16 dBFS, below 32,767.
- [x] 2× pulse, 1× triangle, 1× noise with short envelopes — `output/audio/make_music.py:86-87` creates pulse1, pulse2, bass, and drums; square/triangle/noise-style functions are at `:30-36`, `:39-55`, `:57-84`; envelopes are applied at `:20-27` and in `add_note` at `:48`.
- [ ] Every beat-map cut has an accent within ±33 ms, and code places it there — cue sheet covers all cuts at `output/audio/cue-sheet.md:7-21`, and code accents 0, 3, 8, 13, 18, 23, 24, 25, 26, and 32 s at `output/audio/make_music.py:95-96,106,116,120-123,138-154`. However, 27.0 s is explicitly hard silence (`:141-144` and cue sheet `:18,23-24`), and the final kick is at 35.92 s (`:157`), 80 ms before the 36.0 s cut—outside the ±33 ms window.
- [x] Original melody, not a known tune — `output/audio/make_music.py:90-157` contains an original generated note schedule; no source or cue evidence indicates reuse of a known melody.

## Required fixes (only if REVISE; numbered, each testable)
1. The 27.0 s storyboard cut is a hard silence rather than an accent (`output/audio/make_music.py:141-144`, `output/audio/cue-sheet.md:18,23-24`) → add a clearly audible short accent at 27.000 s (or within 26.967–27.033 s) while preserving the title-card feel → Verify by inspecting the regenerated waveform/code schedule and listening around 26.95–27.05 s.
2. The final cut at 36.0 s is accented at 35.92 s (`output/audio/make_music.py:157`), 80 ms early → move/add the final hit so its onset is within 35.967–36.000 s, respecting the WAV boundary → Verify by checking the code onset and waveform around 35.967–36.000 s.

## Nice-to-have (never blocks PASS)
- Keep the title sting sparse after adding the required 27.0 s accent so the title-card drop remains audible as a deliberate contrast.
