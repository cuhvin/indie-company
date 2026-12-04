# Review: sound v3
Verdict: PASS

## Scores (1–5)
| Criterion | Score | Evidence |
|---|---|---|
| Meets the brief | 5 | Final MP4 is a complete 36-second launch trailer with all eight storyboard sections, title card, and launch CTA. |
| Quality bar compliance | 5 | Technical video/audio properties, crisp rendering, sync, and screenshot requirements all pass below. |
| Craft / polish | 5 | Contact sheet shows clean nearest-neighbour pixel art, readable overlays, coherent shot progression, and a strong final sunburst CTA. |
| Consistency with other deliverables | 5 | Final video matches the passed animation/audio reviews, 36-second storyboard, approved palette, title, and store-copy still descriptions. |

## Quality bar check
- [x] Final MP4 is 1280×720, 30 fps, has video and audio streams, and is 30–45 s — independent `ffprobe` of `output/video/trailer.mp4` reports H.264 video 1280×720 at 30/1 fps, AAC audio at 44.1 kHz, both streams starting at 0.000 s, and 36.000 s duration.
- [x] Crisp nearest-neighbour upscale — independently generated and viewed `reviews/final-sheet.png` from `output/video/trailer.mp4`; the 18 frames at 2-second intervals show hard pixel edges with no blur and the approved 320×180 artwork upscaled to 1280×720.
- [x] All eight shots, title, and CTA are present — `reviews/final-sheet.png` shows shots 1–8 across timestamps 0–34 s: shortcut, town, illuminate, swap, delivery, escalation, title card at 28–30 s, and CTA at 34 s. Title text is visible at 28/30 s and wishlist CTA at 34 s.
- [x] Audio/video sync spot-checks pass — audio extracted from the muxed MP4 was independently scanned: onset 7.99966 s near the 8.0 s visual cut, 27.00063 s near the 27.0 s title cut, and 35.98005 s for the final hit at the 36.0 s boundary; all are within ±33 ms. Extracted video frames at 8.0, 27.0, and 35.0 s correspond to the expected shot-3, title-card, and CTA visuals.
- [x] Store screenshots are 1280×720 and match their alt-texts — `file` reports all three PNGs as 1280×720 RGB. `screenshot-1.png` shows Nix aiming the lantern at a rooftop crate with the shadow bridge; `screenshot-2.png` shows the awakened bell machine with the daylight bottle; `screenshot-3.png` shows Nix and the post shadow at the closed gate, matching `output/creative/store-copy.md:25-27`.
- [x] Phase B contract is satisfied — `output/video/probe.txt` records video, audio, 1280×720, and 36.000 s; the independent probe confirms the same properties and the rendered video plays through its end boundary.

## Required fixes (only if REVISE; numbered, each testable)

## Nice-to-have (never blocks PASS)
- Preserve the current final-frame CTA treatment when generating alternate store encodes; it gives the launch message the clearest contrast in the sheet.
