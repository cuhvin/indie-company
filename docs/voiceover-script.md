# Demo voiceover script (target: about 1:45, at most 2:00)

**How to record**
- Read at a relaxed, natural pace and rephrase freely, but keep the **7 sections in order**.
- **Pause about 1 second between sections** (where you see ⏸). The editor splits the audio on those pauses and cuts the video to fit each section.
- One take is fine. If you flub a line, pause, then re-read the whole section; tell me and I'll cut the bad take.
- A quiet room and a phone voice memo are good enough. Save it as `~/Videos/indie-voiceover.m4a` (or .wav/.mp3).

---

**1. Scenario** (about 12 s), on screen: title card → the Herdr studio with six panes
> This is Pixel Forge Studio, my one-person AI game studio. I'm the boss, and a team of five AI agents turns one request into a launch trailer and a store page for a brand-new indie game.

⏸

**2. Team design** (about 15 s), on screen: zoom across the panes with role labels
> Every agent runs in its own terminal inside one Herdr workspace, using two AI tools. Claude Code runs the producer and the pixel animator; Codex runs the creative director, the composer, and QA. I only ever talk to the producer.

⏸

**3. Task handoff** (about 15 s), on screen: typing the request → task files appear → the status board changes
> I give it one sentence. The producer writes a task file for each role, and every agent picks up its task, saves its work to an output folder, and marks it done. Nothing gets copied between agents by hand.

⏸

**4. Prompt engineering** (about 14 s), on screen: an agent instruction file → its quality bar → a QA review
> Each role has its own instruction file: a persona, inputs, outputs, a fixed template, and a quality bar. QA checks that bar with real evidence: it renders the video and measures the audio itself.

⏸

**5. Review loop** (about 18 s), on screen: QA's REVISE → my Boss-feedback message → the silence chart going from 42 to 7%
> QA sent the music back once for missed beats. But even after it passed, it still sounded like chirps, so as the boss I sent it back again. We added real music requirements and a measurable check, and the silence dropped from forty-two percent to seven.

⏸

**6. Result** (about 4 s, then the trailer plays about 12 s with the music up), on screen: the trailer playing inside the store page
> Here's the final launch trailer: Duskbound Delivery.

⏸

**7. Comparison** (about 22 s), on screen: team vs. single-AI trailers side by side → the comparison table
> Then I gave the same request to a single AI in one prompt. Honestly, its trailer is just as good as the team's, and it took eleven minutes instead of twenty-six. So the team didn't make a better trailer. It made a better process: every decision saved in a file, a reviewer checking the work, and I could fix just the music with one message instead of starting over.

_Re-record of section 7 only: save it as `~/Videos/indie-voiceover-s7.m4a`. The build uses it in place of the original section 7._
