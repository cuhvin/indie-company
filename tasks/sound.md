---
agent: sound
status: DONE        # TODO | IN_PROGRESS | DONE | REVISE | BLOCKED
version: 4            # v1–v2 phase A, v3 phase B, v4 = Boss-requested rescore + re-render
phase: A-rescore+B-render
depends_on: [tasks/archive/sound-phaseA-v2.md, tasks/archive/sound-phaseB-v3.md]
---
# Task: Rescore the trailer as a real song, then re-render the final video

## Creative brief
Launch trailer for **Duskbound Delivery**, Pixel Forge Studio's first game, which ships next month.
The Boss listened to the released trailer: *"the music is just sparse chirps and beeps, not a tune,
and it doesn't feel like this game."* Replace the theme with a real chiptune **song** that someone could hum
and that sounds like *this* game: a night courier with a lantern in a clockwork town frozen at midnight,
where lighting objects makes solid shadows you swap places with. It must keep every cut accent. The
animation (`reviews/animator-v1.md`, PASS) does not change. Only the music changes, so you then re-render the video.

## Inputs
- `agents/sound-editor.md` — **updated by the Boss**: new Music design rules + Quality bar (re-read it fully)
- `AGENTS.md` — studio bible (music must be a song: melody, chords, steady groove)
- `output/creative/concept.md` — source for your `## Musical identity`
- `output/creative/storyboard.md` — shot times + `## Beat map` (fixed: 120 BPM, cuts 0/3/8/13/18/23/27/32/36 s)
- `output/audio/make_music.py`, `output/audio/cue-sheet.md` — your v2 track (rewrite as needed)
- `output/animation/trailer.html` — approved animation (do not change)
- `scripts/audio-check.py` — the density check QA will run too

## Deliverables
Phase A (`output/audio/`):
- `cue-sheet.md` — starts with `## Musical identity`, then key, chord progression, written lead motif,
  section map per shot, declared breaks, every beat-map cut accent, and the pasted `audio-check.py` output
- `make_music.py` — stdlib only, regenerates the WAV
- `theme.wav` — 44.1 kHz, 16-bit, 36.0 s ±0.5

Phase B (`output/video/`), only after phase A meets its bar:
- `trailer.mp4`, `contact-sheet.png`, `probe.txt` (same commands as `agents/sound-editor.md`)
- `screenshot-1.png`, `screenshot-2.png`, `screenshot-3.png` — regenerate at the same timestamps (10.5 s, 20.5 s, 15.5 s)

## Acceptance criteria
- [ ] Every item of the **updated** Quality bar in `agents/sound-editor.md` (fits the game, musicality, density, lead notes ≥ 0.2 s, stdlib, duration/peak, cut accents, final MP4).
- [ ] `python3 scripts/audio-check.py output/audio/theme.wav --breaks <declared>` exits 0 with silence ≤ 15%.
- [ ] Every beat-map cut still has an accent within ±33 ms (the 27.0 s and 36.0 s fixes from `reviews/sound-v1.md` must survive).
- [ ] Final MP4: 1280×720, 30 fps, video + audio, 36.0 s. Contact sheet viewed.
- [ ] `trailer.html` unchanged.

## Notes from the Producer
- The music cues in `storyboard.md` ("all channels cut for the title reveal", "drums drop out during each swap")
  were written for the old rules. Where they conflict with the updated `agents/sound-editor.md`, **the new rules win**:
  turn them into at most 2 declared breaks of ≤ 1.5 s each, or keep the groove under them. Cut **times** don't change.
- The title card (27–32 s) should bring the motif back in full, per the new rules. That's where the hum-able tune pays off.

## Handoff note
- Fix 1 — Too sparse: rewrote `output/audio/make_music.py` with continuous harmony, triangle bass, kick/snare groove, and clock-tick hats; `audio-check.py` passes at 7% overall silence (limit 15%), with no declared breaks.
- Fix 2 — Not a tune: added a written two-bar Dorian lead motif plus A', B, high shadow-answer, and title reprise in `output/audio/cue-sheet.md`; the motif is held mostly 0.23–0.46 s and appears throughout the song.
- Fix 3 — Game identity: added `## Musical identity` from the night courier, clockwork town, lantern, and shadow-swap concept; code uses D Dorian, gear arpeggios, clock-tick noise hats, and a wider octave transformation for the twist/title.
- Fix 4 — Sync: preserved accents at all storyboard cuts; waveform windows peak at 23,887 (8.0 s), 21,269 (27.0 s), and 13,212 (35.98 s), with the final hit still inside 35.967–36.000 s.
- Fix 5 — Re-render: regenerated `output/audio/theme.wav`, `output/video/trailer.mp4`, `contact-sheet.png`, `probe.txt`, and the three 1280×720 stills at 10.5 s, 20.5 s, and 15.5 s; final MP4 is 36.000 s, 1280×720, 30 fps, with synchronized 44.1 kHz audio, and the contact sheet was viewed.

## Revision request (v4)
Source: Boss feedback (quoted above), plus a Producer measurement with the Boss's new tool.
Fix every numbered item and answer each one by number in your handoff note.
1. **Too sparse.** `python3 scripts/audio-check.py output/audio/theme.wav` on v2 reports **42% overall silence** (limit 15%), exit 1;
   windows at 2–4 s, 14–18 s and 22–28 s are 64–82% silent → continuous groove + harmony throughout, ≤ 15% silence, exit 0.
2. **Not a tune.** There is no hum-able melody, only short accents → write a 2–4 bar lead motif, state it by ~4 s,
   repeat it with variation (A → A' → B) and return in full under the title card. Legato lead notes, mostly ≥ 0.2 s.
3. **Doesn't feel like this game.** → add `## Musical identity` from `concept.md` (mood, mode/key, a signature sound from
   the clockwork town or the lantern/shadow-swap mechanic, a transformation at the twist/climax). The code must really use them.
4. **Keep sync.** → all 9 beat-map cuts keep an accent within ±33 ms, now landing as part of the song (crash, fill, downbeat).
5. **Re-render.** → regenerate the phase B video, contact sheet, probe and the 3 store stills from the new WAV.
