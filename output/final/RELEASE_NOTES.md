# Release Notes: Duskbound Delivery launch kit

**Contents:** `trailer.mp4` (36.0 s, 1280×720, 30 fps, H.264 + AAC) · `index.html` (single-file store page, works offline, video plays from `trailer.mp4` alongside it)

## The game (invented by Creative; the Boss gave no game details)
*Duskbound Delivery*: deliver bottled daylight through Gloamwick, a clockwork town frozen at midnight,
by lighting objects to cast solid shadow copies and swapping places with them. Hero: Nix, a night courier.

## Who did what
| Agent | Delivered | Versions | Final review |
|---|---|---|---|
| creative (Codex) | Concept, 14-colour palette, 8-shot 36 s storyboard at 120 BPM, store copy | v1 | `reviews/creative-v1.md`: PASS |
| animator (Claude Code) | `output/animation/trailer.html`: deterministic canvas trailer with pixel font and one consistent Nix sprite | v1 | `reviews/animator-v1.md`: PASS |
| sound (Codex) | `output/audio/theme.wav` + `make_music.py`: a D Dorian chiptune song with a written motif, clock-tick groove and shadow call-and-response. Also `output/video/trailer.mp4` + 3 store stills | v1→v2 (accents), v3 (render), v4 (Boss rescore + re-render) | `reviews/sound-v4.md`: PASS (music + final video, new rules) |
| qa (Codex) | 5 review rounds, independent renders, waveform onset checks, `audio-check.py` | rounds 1–5 | — |
| producer (Claude Code) | Brief, task files, dispatch, status board, store page, these notes | — | — |

## Revision rounds: 2 (both on the music)
- **sound phase A v1 → REVISE (2 fixes)** (`reviews/sound-v1.md`). The music had deliberate silence at the
  27.0 s title-card cut, and the final hit landed 80 ms before the 36.0 s cut. Both broke the "every cut gets an
  accent within ±33 ms" rule. v2 added a sparse tick at 27.000 s and moved the last hit to 35.980 s.
  QA verified both independently in the waveform → **PASS** (`reviews/sound-v2.md`).
- **Boss feedback after the first release → sound v4 (rescore).** *"Sparse chirps and beeps, not a tune, and it doesn't
  feel like this game."* The Boss tightened the music rules (`agents/sound-editor.md`, `agents/qa-critic.md`, `AGENTS.md`)
  and added `scripts/audio-check.py`. The old track measured **42% silence** (limit 15%). v4 is a real song: D Dorian,
  `Dm7 | G | C | Am`, a 2-bar lantern-rise / shadow-answer motif played 7 times and returned in full under the title,
  continuous bass and drums with clock-tick hats, and **7% silence**. All 9 cut accents were kept (±33 ms).
  QA re-reviewed under the new rules → **PASS** (`reviews/sound-v4.md`). Lesson: QA's old bar checked sync but not
  musicality, so a track of blips passed rounds 2–4. The new bar fixes that.
- Creative and animation both passed on the first review. The creative review ran **in parallel** with animation
  and music production, so it didn't hold either up.

## Known weaknesses / notes
- At 1× scale Nix is 16 px tall, so the face reads best in the 2× title and CTA shots (animator handoff note; QA nice-to-have).
- Shot 6 (escalation) is fast: about 1 s per sub-beat.
- The store page's **Wishlist** button is a placeholder that only shows a thank-you message. Link it to the real store page before going live.
- Release date shows as "next month". No specific date was invented.
- Process hiccups: animator, QA and sound (twice) paused for a permission approval in their panes. One phase B
  dispatch was refused because the task file was stale, and it was fixed and re-sent with no work lost.
