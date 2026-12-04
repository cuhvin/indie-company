# Demo key moments (offsets into the raw screen recordings in ~/)

These were found by lining up the agents' session-log timestamps (UTC, minus 8 h for Pacific time) with each recording's start time, then checked frame by frame.

## R1: `~/2026-12-04 09-55-57.mp4` (26:02, main team run)
| Offset | Moment | Voiceover section |
|---|---|---|
| 0:00–0:15 | Studio open, all 5 agents briefed, board empty | 1–2 (studio overview) |
| 0:18 | Boss types "We're launching our first game next month…" in the producer pane | 3 |
| 0:56 | `dispatch.sh creative`; producer writes task files | 3 |
| 3:15 | **Parallel**: animator, sound and QA dispatched together; board shows creative DONE, others IN_PROGRESS | 3 |
| 8:00 | Creative v1 PASS on the board; sound working | 3/4 |
| 15:00 | QA round 2 dispatched (animation + audio) | 4 |
| 17:08 | **Board: sound REVISE**; sound re-dispatched for v2 (sound-v1 REVISE: two missed cut accents) | 5 |
| 24:37 | Release built: trailer.mp4, index.html, RELEASE_NOTES.md | 6 |
| 25:30 | Producer's final summary table | 6 |

## R2: `~/2026-12-04 10-43-45.mp4` (10:36, Boss-feedback music revision)
| Offset | Moment | Voiceover section |
|---|---|---|
| 0:20 | **Boss feedback pasted into the producer** ("the music is just sparse chirps and beeps…") | 5 |
| 0:42–1:04 | `notify.sh sound` + `dispatch.sh sound` (v4 rescore) | 5 |
| 7:14 | QA round 5 dispatched under the new rules | 5 |
| 9:48 | v4 PASS, 7% silence, release notes updated | 5 |

## R3: `~/2026-12-04 11-19-16.mp4` (29:33, clean single-AI baseline; only the first ~12 min are relevant, the rest is the recording left running)
| Offset | Moment | Voiceover section |
|---|---|---|
| 0:02 | One prompt sent to a single Claude Code session (isolated folder) | 7 |
| 11:40 | Baseline finished (Tidebell summary) | 7 |

## Other assets
- Team trailer: `output/final/trailer.mp4` (36 s). Store page: `output/final/index.html`
- Clean baseline trailer: `baseline/out/trailer.mp4` (42 s)
- Silence before/after: v1 42%, v4 7% (`scripts/audio-check.py`)
- Review files: `reviews/sound-v1.md` (REVISE), `reviews/sound-v4.md` (PASS)

The recordings are 1920×1080 captures of a 2560×1440 screen, so terminal text is small. Crop or zoom into individual panes (producer, board, sound, qa) for readability.
