# Team vs. Single Prompt: Comparison

**The same request to all three:**
> "We're launching our first game next month. Make the launch trailer and store page."

| Run | Setup | Output |
|---|---|---|
| **Team** | Pixel Forge Studio: 5 agents in Herdr (Claude Code ×2, Codex ×3), task files, QA review loop | `output/final/` |
| **Baseline (clean)** | One prompt ([baseline/PROMPT.md](baseline/PROMPT.md)) to one Claude Code session in an isolated folder, no follow-ups | `baseline/out/` |
| **Baseline + studio rules** | The same prompt, but run inside this repo, so Claude Code auto-loaded `AGENTS.md` (the team's shared rules) through `CLAUDE.md`. This happened by accident and is kept as a bonus data point. | `baseline/out-with-studio-rules/` |

All three had the same tools: the renderer, ffmpeg and stdlib Python.
The bonus run splits the team's advantage into two parts: **the shared rules** (clean vs. with rules) and **the roles and review loop** (with rules vs. team).

## What each one made
| | Team | Baseline (clean) | Baseline + rules |
|---|---|---|---|
| Game | *Duskbound Delivery*: a night courier lights objects and swaps places with their shadows | *Tidebell*: a bell-ringer raises and drains the tide in a sunken town | *Tidewright*: an apprentice raises and lowers the sea to relight a lighthouse |
| Trailer | 36 s, 8 shots | 42 s | 40 s |
| Contact sheet | [docs/team-sheet.png](docs/team-sheet.png) | [docs/baseline-clean-sheet.png](docs/baseline-clean-sheet.png) | [docs/baseline-rules-sheet.png](docs/baseline-rules-sheet.png) |
| Trailer code | 995 lines | 686 lines | 530 lines |

## Results
| Dimension | Team | Baseline (clean) | Baseline + rules |
|---|---|---|---|
| Concept | Specific, visual twist (light → shadow → swap). Rejected pitches are written down with reasons. | Strong, and the most detailed (districts, enemies, price, playtime). | Good and clear, close to the clean baseline's idea (a tide mechanic plus a lighthouse or bell). |
| Trailer structure | Hook → world → verb → twist → escalation → title → CTA, cut on a 120 BPM beat map | Studio ident → story → two mechanic shots → montage → title → CTA | Story captions → mechanic → montage → title → CTA |
| Main character | Nix, a recognisable red-hooded courier, consistent in every shot | Wren is small in gameplay shots | Wren is a tiny yellow blob that's hard to read |
| Visual problems | None found by QA or by me | **A one-frame black blink at every cut** (24, 28, 30, 32 s), a dark 4 s intro, a **full-screen white flash** at 34 s | Black first frame, **light-blue lightning flashes**, montage without captions |
| Music (silence, via `audio-check.py`) | v1: **42%**, sparse blips. v4 after Boss feedback: **7%**, a D Dorian theme | **2%**, D minor, synced bell hits | **0%**, A minor |
| Store page | Simple, fully offline | Richest (explainer, districts, requirements), but loads **Google Fonts**, so it's not offline | Good, also loads **Google Fonts** |
| Invented facts | Date "next month", Wishlist is a placeholder | Invented price ($14.99), platforms, studio name, Jan 2027 | Invented date (Jan 14, 2027) |
| **Overall polish (watched in full by the Boss)** | **Most polished in the details**: richer, more consistent backgrounds, clean cuts, readable hero | **Close behind**: strong scenes (eel chase, bell tower) and a richer store page, but less polished background design and small issues (blinks at cuts, a white flash) | Noticeably rougher (unreadable hero, flashes, uncaptioned montage) |
| Who checked the work | An independent QA agent rendered and measured everything itself; 5 review files | Self-checks only | Self-checks only ("nobody else reviewed this") |

## Measurements
_Usage was only recorded for the team run, so the comparison is based on time and output quality, not cost._

| Metric | Team | Baseline (clean) | Baseline + rules |
|---|---|---|---|
| Wall-clock time | **26 min** (main run; the later Boss-feedback music revision, ~13 min, is not counted) | **11 min** | **8.5 min** |
| Claude 5-hour window used | +12% (11% → 23%, includes the setup chat) | not measured | not measured |
| Claude weekly limit used | +2% (5% → 7%) | not measured | not measured |
| Producer session (Claude Opus 5.5) | ~$2.28 API-equivalent, 30.5k output tokens, 4.6M cached reads (98% cache hit) | n/a | n/a |
| Codex (creative, sound, qa) | 2% of the 5-hour limit, ~0% of the weekly limit (shared by all three agents) | n/a | n/a |
| Review rounds | 4 QA rounds + 1 Boss round; 2 REVISEs (music timing, then music quality) | none | none |
| Human interventions | 1 request + 3 permission approvals (+1 Boss feedback message) | 1 prompt + approvals | 1 prompt + approvals |

## What the team did better
- **Fixability.** One Boss message changed only the music (42% → 7% silence, plus a musical identity tied to the game) and left the other deliverables alone. Changing one part of the single-AI result means re-prompting it.
- **Independent verification.** QA re-rendered the trailer, measured the waveform and checked every quality-bar item with evidence (`reviews/`). The baselines only checked themselves, and they shipped small issues a reviewer would flag: one-frame black blinks at cuts and a full-screen white flash (clean), and flashing lightning plus an unreadable hero (with rules).
- **Traceability.** Every decision is in a file: rejected pitches, storyboard, beat map, cue sheet, reviews, release notes.
- **Consistency.** Same readable hero in every shot, no flashes, captions held ≥ 2 s by rule. The store page works fully offline.

## What the team did worse
- **Slower: about 2.4–3× the wall-clock time** (26 min vs 11 and 8.5 min), plus coordination overhead: agents waiting on each other, one stale task file, and three permission pauses.
- **The v1 music was worse than both baselines'.** It was 42% silence: short blips placed exactly on the cuts. The quality bar measured only what was easy to check (sync, length, clipping), so the composer optimised for sync and QA's REVISE pushed further in that direction. Both single agents, with no checklist, wrote fuller music. **A narrow quality bar can make a team worse than one agent.** Fix: musicality requirements and a measurable density check (`scripts/audio-check.py`, ≤ 15% silence) added to the sound and QA prompts, then one Boss-feedback round: **42% → 7% silence**. v4 is a D Dorian theme (Dm7–G–C–Am) with a 2-bar "lantern rises, shadow answers" motif and clock-tick hi-hats, re-measured independently by QA (`reviews/sound-v4.md`).
- **Only a modest quality lead.** Up close the team's trailer is more polished, especially the background design, but the clean single-AI trailer (*Tidebell*) is close behind, and its store page is richer.
- **A plainer store page** than the clean baseline's.
- **No real sound effects** in any run, only musical hits on cuts. A future role could add effects tied to on-screen events.

## What the studio rules alone did (clean vs. with rules)
- The rules made the single agent **faster** (8.5 vs 11 min) and enforced caption timing, but it still shipped flashes and an unreadable character, and it still skipped review.
- So most of the team's quality edge comes from **independent review and specialised roles**, not just from writing the rules down.

## Verdict
_Draft:_ The team's trailer is the most polished, especially in the details such as background design, consistency and clean cuts. But a single strong model with one clear prompt came surprisingly close in 11 minutes instead of 26, with a richer store page. So the team's edge in raw quality is real but modest. Its bigger advantage is **process**: every decision traceable in files, an independent reviewer catching problems the solo runs shipped, and the ability to fix one part (the music) from a single line of Boss feedback without redoing everything. The run also showed a team's main risk: it optimises for exactly what its quality bar measures, so a narrow checklist produced worse music than a single agent until the Boss widened it. Caveat: this is one run per setup, and the with-rules baseline came out much rougher than the clean one, so run-to-run variance is large.
