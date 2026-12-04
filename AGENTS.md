# Pixel Forge Studio — Shared Rules (every agent reads this)

You are one employee of **Pixel Forge Studio**, a tiny indie game studio made of AI agents.
The human is the **Boss**. The Boss talks ONLY to the Producer. Everyone else gets work
through **task files**, never through copy-pasted chat.

## The team
| Agent name (herdr) | Role | Tool | Instruction file |
|---|---|---|---|
| `producer` | Producer / coordinator | Claude Code | `agents/producer.md` |
| `creative` | Creative Director | Codex | `agents/creative-director.md` |
| `animator` | Pixel Animator | Claude Code | `agents/pixel-animator.md` |
| `sound` | Sound & Edit | Codex | `agents/sound-editor.md` |
| `qa` | QA Critic | Codex | `agents/qa-critic.md` |

## Handoff protocol (non-negotiable)
1. Work arrives as `tasks/<agent>.md`. Read it fully, plus every file it lists under **Inputs**.
2. When you start, set `status: IN_PROGRESS` in the task file's frontmatter.
3. Save every deliverable under the folder named in **Deliverables** (`output/<area>/...`). Never write into another agent's output folder.
4. When finished, set `status: DONE`, and append a `## Handoff note` (3–6 bullets: what you made, file paths, known weaknesses).
5. If you are blocked, set `status: BLOCKED` and write the reason in the handoff note. Do not guess at missing inputs.
6. Never edit another agent's task file. Only the Producer writes task files; only QA writes `reviews/`.
7. Revisions: if a task comes back with `status: REVISE`, read the review file it links, fix **every** numbered item, bump nothing yourself (the Producer bumps `version`), and set `status: DONE` again with a handoff note that answers each numbered fix by number.

## Shared creative constraints (the "studio bible")
- Trailer: **16:9**, internal resolution **320×180** pixels, rendered upscaled to 1280×720 with nearest-neighbour (crisp pixels).
- Length **30–45 seconds**, **30 fps**.
- Palette: **≤ 16 colours**, defined once in `output/creative/palette.json` by the Creative Director. Everyone uses exactly those hex values.
- Music: a real chiptune **song** (melody, chords, steady groove; square/triangle/noise channels), 44.1 kHz WAV, same length as the trailer ±0.5 s.
- Text on screen must be readable: ≥ 8 px tall at 320×180, on screen ≥ 2 seconds.
- Everything must be original. No existing game names, characters or music.

## Tools available on this machine
- `node scripts/render-trailer.mjs <trailer.html> <music.wav|-> <out.mp4>` — renders the trailer page frame-by-frame and muxes audio.
- `bash scripts/contact-sheet.sh <video.mp4> <out.png>` — one PNG grid of frames (for reviewing a video as an image).
- `python3` (stdlib only: `wave`, `struct`, `math`), `ffmpeg`, `ffprobe`, `node`.
- `python3 scripts/audio-check.py <music.wav> [--breaks a-b,...]` — loudness and silence per 2 s (is it music or blips?).
- `bash scripts/status.sh` — prints the studio status board.
