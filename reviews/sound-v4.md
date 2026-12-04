# Review: sound v4
Verdict: PASS

## Scores (1–5)
| Criterion | Score | Evidence |
|---|---|---|
| Meets the brief | 5 | The rescored track is a 36-second, original chiptune song with a recurring hummable lead, continuous groove, game-specific identity, and preserved cut sync; the re-rendered trailer is complete. |
| Quality bar compliance | 5 | Every updated music and phase-B quality-bar item is checked below with independent code, audio-tool, waveform, video, and still-image evidence. |
| Craft / polish | 5 | Dorian melody, chord movement, clock-tick hats, legato phrasing, octave transformation, fills, and title reprise form a coherent theme rather than a cue-effects track. |
| Consistency with other deliverables | 5 | The cue sheet derives its identity from Duskbound Delivery’s night courier, clockwork town, lantern, and shadow-swap mechanics; video timing and store stills remain aligned with the approved animation. |

## Quality bar check
- [x] Fits the game — `output/audio/cue-sheet.md:3-9` supplies the required musical identity: nocturnal/clever/hopeful mood, D Dorian, clock-tick/gear signature, lantern-versus-shadow call-and-response, octave/counterline transformation, and game-specific rationale. The code implements the identity with clock-tick hats at `output/audio/make_music.py:148-155`, gear-like chord arpeggios at `:111-116`, Dorian-compatible chord/motif material at `:90-94,129-134`, wider harmony at `:136-138`, and high-register title return at `:144-146`.
- [x] Musicality — the cue sheet states key, progression, written motif, and section map at `output/audio/cue-sheet.md:11-27`. `make_music.py` plays motif A/A'/B seven times at `:140-146`; lead phrases use 0.46 s quarter-note and 0.23 s eighth-note bodies via `:102-108`, so every written lead note is ≥0.2 s. Harmony arpeggiates every eighth at `:111-116`, bass walks every beat at `:119-124`, and the groove runs across all 18 bars at `:148-155`.
- [x] Density — I ran `python3 scripts/audio-check.py output/audio/theme.wav` myself with no declared breaks; it exited 0. Result: `duration: 36.000 s`, `peak: 28678 (ok)`, per-window silence 6–8%, and `overall silence outside declared breaks: 7% (limit 15%)`. The full pasted result is also present in `output/audio/cue-sheet.md:45-71`.
- [x] Lead notes are mostly ≥0.2 s — `output/audio/make_music.py:106-107` computes phrase lengths as 0.92 × beat duration: 0.46 s for one-beat notes and 0.23 s for half-beat notes at 120 BPM; the cut accents at `:161-162` are 0.42 s.
- [x] `make_music.py` runs from repo root with no third-party packages — `output/audio/make_music.py:1-7` uses only `math`, `random`, `struct`, and `wave`; rerunning `python3 output/audio/make_music.py` completed successfully.
- [x] WAV duration and peak — independent `wave` measurement after regeneration reports 44,100 Hz, 16-bit mono, 1,587,600 frames / 36.000 s, peak 28,678, below 32,767.
- [x] Cue sheet covers every beat-map cut and code places accents — `output/creative/storyboard.md:53-54` defines cuts 0, 3, 8, 13, 18, 23, 27, 32, and 36 s; `output/audio/cue-sheet.md:31-43` lists all nine. Code schedules accents at `output/audio/make_music.py:157-164`; independent waveform inspection found each scheduled post-cut transient at its code onset (0.00009, 3.00000, 8.00005, 13.00002, 18.00000, 23.00000, 27.00000, 32.00000, and 35.98007 s), all within ±33 ms. The prior 27.0 s and 35.967–36.0 s fixes remain present.
- [x] Final MP4 is 1280×720, 30 fps, has audio, 30–45 s, and plays through — independent `ffprobe` of `output/video/trailer.mp4` reports H.264 1280×720 at 30/1 fps, AAC 44.1 kHz mono, both streams starting at 0.000 s, and 36.000 s duration.
- [x] Crisp final render and visual coverage — I generated and viewed `reviews/sound-v4-sheet.png` with `bash scripts/contact-sheet.sh`; its 36 one-second frames show hard pixel edges and all eight shots, including title card and CTA.
- [x] Store stills — `file` reports `output/video/screenshot-1.png`, `screenshot-2.png`, and `screenshot-3.png` as 1280×720 RGB PNGs. I viewed all three: they match the crate-shadow bridge, awakened bell machine/daylight bottle, and closed-gate post-shadow alt-texts in `output/creative/store-copy.md:25-27`.

## Required fixes (only if REVISE; numbered, each testable)

## Nice-to-have (never blocks PASS)
- Preserve the motif’s octave return and clock-tick groove if future edits change the title-card mix; those are the clearest game-specific musical signatures.
