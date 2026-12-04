# Pixel Forge Studio: a one-person AI game studio

**CS 4680 Prompt Engineering, multi-agent project.** I'm the Boss. A team of five AI agents,
each running in its own terminal inside one [Herdr](https://github.com/herdrdev/herdr)
workspace, turns a one-line request into an **original game concept, an 8-bit launch trailer
(MP4) and a store page**. The same request goes to a single AI in one prompt as a baseline,
and [COMPARISON.md](COMPARISON.md) compares the two.

## Scenario
Small indie studios rarely have a marketing team. A launch trailer needs a concept writer, an
artist, a composer, an editor and someone to check quality. This project uses that real
workflow as the test case.

## The team
| Agent | Role | AI tool | Instruction file | Produces |
|---|---|---|---|---|
| `producer` | Coordinator. The only agent I talk to | Claude Code | [agents/producer.md](agents/producer.md) | `tasks/*.md`, `STATUS.md`, `output/final/` |
| `creative` | Creative Director | Codex | [agents/creative-director.md](agents/creative-director.md) | concept, palette, storyboard, store copy |
| `animator` | Pixel Animator | Claude Code | [agents/pixel-animator.md](agents/pixel-animator.md) | `output/animation/trailer.html` |
| `sound` | Sound & Edit | Codex | [agents/sound-editor.md](agents/sound-editor.md) | chiptune `theme.wav`, final `trailer.mp4` |
| `qa` | QA Critic (reviewer) | Codex | [agents/qa-critic.md](agents/qa-critic.md) | `reviews/<role>-vN.md` verdicts |

Each instruction file defines the agent's **persona, job, inputs, outputs, process and quality bar**.
[AGENTS.md](AGENTS.md) holds the rules all agents share: the handoff protocol and the "studio bible" of resolution, palette, length and readability.

## Workflow (task handoff + review loop)
```
Boss ──request──▶ producer ──writes──▶ tasks/creative.md ──dispatch──▶ creative ──▶ output/creative/
                     │
                     │   (all three start together as soon as the creative package is DONE)
                     ├──▶ tasks/animator.md ─▶ animator ─▶ output/animation/trailer.html
                     ├──▶ tasks/sound.md    ─▶ sound    ─▶ output/audio/theme.wav
                     ├──▶ tasks/qa.md       ─▶ qa reviews the storyboard early ── REVISE? ─▶ creative v2
                     │                                                         └─ notify.sh → animator, sound
                     ├──▶ tasks/qa.md       ─▶ qa ─▶ reviews/*-v1.md ── REVISE? ──▶ task back to author (v2)
                     ├──▶ tasks/sound.md (phase B: edit) ─▶ output/video/trailer.mp4 ─▶ qa
                     └──▶ output/final/ (trailer.mp4 + index.html store page + RELEASE_NOTES.md)
```
- **Task files** (`tasks/<agent>.md`, from [templates/task.md](templates/task.md)) carry a status
  `TODO → IN_PROGRESS → DONE`, or `REVISE` / `BLOCKED`, plus a version number. Agents mark their own tasks done.
- **No copying by hand.** The producer runs [`scripts/dispatch.sh <agent>`](scripts/dispatch.sh),
  which runs `herdr agent prompt` to point that agent at its task file. The script then waits
  until the agent marks the task DONE. All content moves through files.
- **Review loop.** QA scores every deliverable against its author's quality bar. A `REVISE` verdict
  lists numbered, testable fixes. The producer sets the task to `REVISE` with version N+1 and
  re-dispatches it, and the author answers each fix by number.
- **Pipelined review.** QA checks the storyboard while the animator and composer are already
  working. If it changes, [`scripts/notify.sh`](scripts/notify.sh) tells them without restarting them.
- **Status board.** [`scripts/status.sh`](scripts/status.sh) runs live in its own pane.

## Prompt-engineering techniques used
| Technique | Where |
|---|---|
| Persona / role prompting | the "Persona" section of every `agents/*.md` |
| Output templates / fixed schemas | storyboard shot template, review template, task template, STATUS board |
| Explicit quality-bar checklists | the "Quality bar" section of every role. QA checks these |
| Plan-then-act (visible reasoning) | Creative "Rejected pitches", Animator `// SHOT TABLE`, Sound cue sheet, Producer pipeline plan |
| Few-shot examples | storyboard example shot (creative), required-fix example (QA) |
| Constraints as a shared "bible" | `AGENTS.md`: 320×180, ≤ 16 colours, 30–45 s, text ≥ 8 px and ≥ 2 s |
| Rubric-based critique with verdict rules | `agents/qa-critic.md`: scores 1–5, PASS/REVISE rules, max 6 prioritised fixes |
| Negative constraints | banned clichés, no existing IP, no `Math.random()` in renders |
| Grounding and measurable taste | sound must derive a `## Musical identity` from `concept.md` (mode, signature sound, climax change); `scripts/audio-check.py` turns "is it music?" into a number (≤ 15% silence) |
| STATUS-block pattern (from my Assignment 2 Dungeon Master pattern) | `STATUS.md` board kept by the producer |

## Rendering pipeline
The animator writes the trailer as a canvas page with a pure `drawFrame(t)`.
[`scripts/render-trailer.mjs`](scripts/render-trailer.mjs) steps through it frame by frame in
headless Firefox, so frame timing is exact, upscales it with nearest-neighbour scaling to
1280×720, and muxes in the WAV with ffmpeg.
[`scripts/contact-sheet.sh`](scripts/contact-sheet.sh) turns a video into one image grid so the
QA agent can review a video by looking at a single picture.
[`scripts/audio-check.py`](scripts/audio-check.py) measures loudness and silence per 2 seconds,
so "is this music or just blips?" becomes a number that the composer and QA both check.

## Setup
Requirements: Linux or macOS, Node 18+, Python 3, ffmpeg, jq, Firefox (or Chrome with BROWSER=chrome), Claude Code and Codex CLI.
```bash
npm install                                      # puppeteer-core for the renderer
curl -fsSL https://herdr.dev/install.sh | sh     # Herdr
codex login                                      # sign in with a ChatGPT account
herdr integration install claude
herdr integration install codex                  # accurate agent status in Herdr
```
Run the studio:
```bash
herdr                                 # start Herdr (opens its UI)
# in any Herdr pane:
bash scripts/start-studio.sh          # opens the "pixel-forge" workspace with all agents (re-run = restart)
```
Then type your request into the **producer** pane, for example:
> We're launching our first game next month. Make the launch trailer and store page.

Baseline (single AI, one prompt): run it in an **isolated folder**. At the repo root, Claude Code would
auto-load `CLAUDE.md` → `AGENTS.md` and see the team's rules. The first baseline run did exactly that and is
kept as `baseline/out-with-studio-rules/`.
```bash
mkdir -p ../indie-company-baseline/{scripts,baseline/out} && cd ../indie-company-baseline
cp ../indie-company/baseline/PROMPT.md baseline/
cp ../indie-company/scripts/{render-trailer.mjs,contact-sheet.sh} scripts/
ln -s ../indie-company/node_modules node_modules
claude --permission-mode acceptEdits "$(cat baseline/PROMPT.md)"   # send no follow-ups
```

## Results
- Team output: `output/final/` (trailer, store page, release notes) and `reviews/` (the review loop)
- Baseline output: `baseline/out/` (clean, isolated) and `baseline/out-with-studio-rules/` (accidentally saw `AGENTS.md`)
- Comparison: [COMPARISON.md](COMPARISON.md)
- Demo video: _link_
