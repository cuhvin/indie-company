# Review: animator v1
Verdict: PASS

## Scores (1–5)
| Criterion | Score | Evidence |
|---|---|---|
| Meets the brief | 5 | The rendered trailer follows all eight storyboard shots from 0.0–36.0 s and ends with the launch CTA. |
| Quality bar compliance | 5 | Duration, motion, text, palette, rendering, and hero checks all pass below. |
| Craft / polish | 4 | Strong parallax, readable pixel typography, purposeful swaps, particles, shakes, and title/CTA reveals; shot 6 is intentionally fast but remains legible in the 1 fps review. |
| Consistency with other deliverables | 5 | Nix, Gloamwick, shadow copies, bottled daylight, title, palette, and shot order match the creative package. |

## Quality bar check
- [x] `window.TRAILER.duration` equals storyboard total; shot boundaries match — `output/animation/trailer.html:26-50` lists the 0/3/8/13/18/23/27/32/36 s shot table; `:58-59` sets 30 fps and duration 36; `:958` defines the same shot intervals. The rendered file is 36.000 s at 30 fps.
- [x] Every shot has motion; no static slide over 1.5 s except subtly animated title card — `output/animation/trailer.html:487-838` animates movement, swaps, parallax, effects, and whip-pans across shots 1–6; `:847-886` animates the title clock/glint; `:891-940` animates parcel, burst, CTA reveal, and icon. Contact sheet `reviews/animator-v1-sheet.png` viewed at 1 fps confirms changing scene content throughout.
- [x] Every storyboard text appears exactly spelled, legible at ≥8 px, and ≥2 s — caption strings appear at `output/animation/trailer.html:515,552,603,662,736,838`; title text is `DUSKBOUND` + `DELIVERY` at `:862-878`; CTA is exact at `:927-934`. Captions use 2× 5×7 font (14 px high) at `:176-187`, title uses 3× (21 px) at `:876-878`, and the 1 fps contact sheet shows all overlays readable for their shot durations.
- [x] ≤16 colours, all from palette; crisp pixels — palette is pasted from the 14-colour source at `output/animation/trailer.html:52-57`; canvas is 320×180 at `:22` and image smoothing is disabled at `:61-63`. Render completed successfully with no page errors; contact sheet shows crisp nearest-neighbour pixels.
- [x] Renders with zero page errors — `node scripts/render-trailer.mjs output/animation/trailer.html - reviews/.qa-preview.mp4` completed 1080 frames and produced a 36.000 s render with no reported page errors.
- [x] Main character recognisable as the same character in every shot — Nix’s shared sprite palette/grid is defined at `output/animation/trailer.html:191-216` and reused by shot functions; contact sheet shows the same pink hood, face, scarf, satchel, and lantern silhouette across shots.

## Required fixes (only if REVISE; numbered, each testable)

## Nice-to-have (never blocks PASS)
- Consider giving Nix a slightly larger treatment in one mid-trailer shot; the 1× sprite is readable but small compared with the title/CTA scale.
