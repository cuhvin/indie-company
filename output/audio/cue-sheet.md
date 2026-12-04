# Duskbound Delivery — Music Cue Sheet

## Musical identity

- Mood: nocturnal, clever, hopeful; D Dorian carries the cozy midnight setting with a bright, playable lift.
- Signature sound: short clock-tick hi-hats and gear-like off-beat square arpeggios mirror Gloamwick's frozen clockwork town.
- Lantern/shadow signature: the lead motif rises like a lantern beam, then answers itself one step lower like a solid shadow copy.
- At the shadow-swap twist, the harmony opens into a wider octave register and the lead gains a bright counterline; the title returns to the full motif.
- This would sound wrong for a different game because its clock-tick groove, Dorian night color, and call-and-response shadow melody are built around lighting objects and swapping with their copies.

## Composition

- Key/mode: D Dorian (D, E, F, G, A, B, C).
- Chord progression: `Dm7 | G | C | Am` (one chord per 2-second bar, repeated with voicing changes).
- Lead motif A, 2 bars (4 seconds, mostly legato): `D5♩ F5♪ G5♪ A5♩ C6♩ | A5♩ G5♪ F5♪ E5♩ D5♩`.
- Lead variation A': same rhythm with `F5 G5 A5 C6 D6 | C6 A5 G5 F5 D5`, then B answers in the higher octave with a descending shadow phrase.
- Pulse 2 continuously arpeggiates each chord on eighth notes; triangle bass walks root–fifth–octave on every beat; noise channel keeps kick 1/3, snare 2/4, and clock-tick hats on eighths throughout.

## Section map

| Time | Section | Shots | Musical action |
|---:|---|---|---|
| 0–8 s | Intro → A | 1–2 | Dorian motif A states by 4 s over the clockwork groove; lantern-like octave pickup at the opening. |
| 8–16 s | B / build | 3–4 | A' transposes upward, counterline enters, and fills emphasize each new shadow and gate landing. |
| 16–24 s | A' / twist | 5–6 | Full motif returns with wider harmony; octave shadow answers and brighter gear arpeggios drive the route escalation. |
| 24–32 s | Title / climax | 7 | Motif A returns in full twice under the title, with the 27 s cut marked by a sparse crash and the groove retained. |
| 32–36 s | Outro | 8 | Reprise compresses the motif into a confident final phrase; final sparkle and hit land at the trailer boundary. |

Declared breaks: none. The groove remains active under the swap and title visuals so there are no unlisted drop-outs.

## Beat-map cut accents

| Time (s) | Event | Storyboard shot |
|---:|---|---|
| 0.0 | Kick, clock-tick hat, and opening D5 motif downbeat | Shot 1 — The impossible shortcut |
| 3.0 | Bar-beat kick plus lead A5 accent in the continuing motif | Shot 2 — Midnight delivery |
| 8.0 | Crash fill, bass root, and A' motif restart | Shot 3 — Illuminate |
| 13.0 | Snare-to-kick fill and rising C6/D6 lead accent | Shot 4 — Swap |
| 18.0 | Crash, octave bass downbeat, and wide harmony entrance | Shot 5 — Wake the machine |
| 23.0 | Kick/crash fill and rapid B-phrase pickup | Shot 6 — One route, many shadows |
| 27.0 | Sparse title-cut crash plus sustained lead note; groove continues | Shot 7 — Title card |
| 32.0 | Full reprise downbeat: kick, bass root, and motif A return | Shot 8 — Call to action |
| 36.0 | Final kick begins at 35.980 s with bass/root tail at the WAV boundary | Shot 8 — Call to action |

## Density check

Command: `python3 scripts/audio-check.py output/audio/theme.wav`

```text
file: output/audio/theme.wav
duration: 36.000 s   peak: 28678 (ok)
 window     rms   silence  bar
  0-2  s   5073      7%  ############
  2-4  s   5457      7%  #############
  4-6  s   2662      8%  ######
  6-8  s   2714      8%  ######
  8-10 s   5184      7%  ############
 10-12 s   5103      7%  ############
 12-14 s   3605      8%  #########
 14-16 s   2712      8%  ######
 16-18 s   5185      7%  ############
 18-20 s   5372      7%  #############
 20-22 s   5339      7%  #############
 22-24 s   5915      7%  ##############
 24-26 s   5707      7%  ##############
 26-28 s   5925      7%  ##############
 28-30 s   5469      7%  #############
 30-32 s   5602      7%  ##############
 32-34 s   5440      7%  #############
 34-36 s   5439      6%  #############
overall silence outside declared breaks: 7% (limit 15%)
```
