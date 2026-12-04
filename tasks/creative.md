---
agent: creative
status: DONE         # TODO | IN_PROGRESS | DONE | REVISE | BLOCKED
version: 1            # bumped by the Producer on each revision
phase: concept
depends_on: []
---
# Task: Game concept, palette, trailer storyboard and store copy

## Creative brief
Pixel Forge Studio launches its first game next month. We need a launch trailer and a store
page. Invent an original, small, sharp pixel-art game with one strong, visual twist, then design
a 30–45 s trailer that sells it to indie/pixel-art players skimming a store page. Tone: confident
and punchy, with a clear hook in the first 3 seconds. Everything you write feeds the animator
(draws the trailer in code), sound (chiptune timed to your beat map) and the store page.

## Inputs
- `AGENTS.md` — studio bible (320×180, 30 fps, 30–45 s, ≤ 16 colours, text ≥ 8 px & ≥ 2 s, originality)
- `agents/creative-director.md` — your outputs, storyboard template, Quality bar

## Deliverables
- `output/creative/concept.md` — title, pitch ≤ 20 words, genre, core verb, twist, hero, setting,
  3 signature mechanics, audience, 3 comparable feelings, `## Rejected pitches` (3 ideas + why the winner)
- `output/creative/palette.json` — `{ "name", "colors": { role: "#rrggbb" } }`, ≤ 16 colours
- `output/creative/storyboard.md` — 6–9 shots in the exact template, hook → world → verb → twist →
  escalation → title card → call to action, ending with `## Beat map` (cut times + BPM)
- `output/creative/store-copy.md` — headline, 80–120 word description, 5 feature bullets,
  CTA line, 3 screenshot alt-texts

## Acceptance criteria
- [ ] Pitch understandable by a stranger in one read; the twist is specific and visual.
- [ ] Every shot is drawable at 320×180 with ≤ 16 colours (no photoreal, no crowds).
- [ ] Shot times are contiguous, start at 0, total 30–45 s; every cut lands on the beat map.
- [ ] Title card ≥ 3 s; every on-screen text ≥ 2 s and ≤ 6 words.
- [ ] Store copy avoids: "epic journey", "like never before", "immersive world", "unforgettable".
- [ ] Fully original: no existing game, character or franchise names.
- [ ] Final shot is a call to action that mentions the launch (e.g. "Out next month" or a wishlist line; no invented real dates).

## Notes from the Producer
- Assumption: the Boss gave no game details. You own the concept.
- Keep it animatable: 1 hero, ≤ 3 other sprite types, simple tile environments. The animator draws everything with `fillRect`.
- Pick a BPM where all cuts fall on beats (e.g. 120 BPM → cuts on 0.5 s multiples). Prefer cuts on bar lines.
- Time box: one pass, then self-check against the Quality bar.

## Handoff note

- Created the original game concept in `output/creative/concept.md`, including rejected pitches and rationale.
- Defined the 14-colour studio palette in `output/creative/palette.json`.
- Wrote an 8-shot, 36-second beat-aligned trailer plan in `output/creative/storyboard.md`.
- Added 80–120 word store copy, feature bullets, CTA, and screenshot alt text in `output/creative/store-copy.md`.
- Self-check passed: original hook, ≤16 colours, contiguous 0–36 s timing, short readable text, title card over 3 s, and launch CTA included.
