#!/usr/bin/env python3
"""Gullwick Light: TIDEWRIGHT trailer theme. Original chiptune, Python stdlib only.

A minor, 120 BPM, 4/4. One bar = 2.0 s, 20 bars = 40.0 s (exactly the trailer length).
Channels: pulse 1 (lead, 50% duty + echo), pulse 2 (arpeggio, 25% duty),
triangle (bass, 4-bit), noise (drums, crashes).

Cue sheet (the trailer cuts on these bar lines):
  0  s  intro (pads, no drums)        3 s  lighthouse dies: falling blip
  6  s  drums in, crash (pier)        10 s crash, tide drains, melody A
  18 s  crash, melody B (flood)       24/26/28 s crashes, montage cuts (double-time hats)
  29 s  lightning hit                 30 s snare build on E
  32 s  crash, lamp relights          34 s crash, title card
  38 s  final A minor chord rings out to 40 s

Usage: python3 make_music.py [out.wav]
"""
import math
import random
import struct
import sys
import wave

SR = 44100
BPM = 120
BEAT = 60 / BPM
BAR = 4 * BEAT
E8 = BEAT / 2
E16 = BEAT / 4
DUR = 40.0
N = int(SR * DUR)
buf = [0.0] * N
rng = random.Random(1407)
NOISE = [rng.uniform(-1, 1) for _ in range(SR)]


def mtof(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def tone(start, dur, midi, vol, kind="sq", duty=0.5, vib=0.0, decay=0.25, sus=0.6, rel=0.04):
    f = mtof(midi)
    s0 = int(start * SR)
    n = int((dur + rel) * SR)
    ph = 0.0
    for i in range(n):
        idx = s0 + i
        if idx >= N:
            break
        t = i / SR
        env = min(1.0, t / 0.004) * (sus + (1 - sus) * math.exp(-t / decay))
        if t > dur:
            env *= max(0.0, 1 - (t - dur) / rel)
        fi = f * (1 + vib * math.sin(6.2832 * 5.5 * t)) if (vib and t > 0.15) else f
        ph += fi / SR
        ph -= int(ph)
        if kind == "sq":
            v = 1.0 if ph < duty else -1.0
        else:  # 4-bit triangle
            v = round((4 * abs(ph - 0.5) - 1) * 7.5) / 7.5
        buf[idx] += v * vol * env


def noise(start, dur, vol, decay, hold=1):
    s0 = int(start * SR)
    for i in range(int(dur * SR)):
        idx = s0 + i
        if idx >= N:
            break
        t = i / SR
        buf[idx] += NOISE[(i // hold) % SR] * vol * math.exp(-t / decay)


def kick(start, vol=0.55):
    s0 = int(start * SR)
    ph = 0.0
    for i in range(int(0.16 * SR)):
        idx = s0 + i
        if idx >= N:
            break
        t = i / SR
        f = 45 + 110 * math.exp(-t / 0.025)
        ph += f / SR
        ph -= int(ph)
        v = round((4 * abs(ph - 0.5) - 1) * 7.5) / 7.5
        buf[idx] += v * vol * math.exp(-t / 0.07)


def snare(start, vol=0.3):
    noise(start, 0.18, vol, 0.05, hold=2)
    tone(start, 0.04, 50, vol * 0.4, "tri", decay=0.03, sus=0.0, rel=0.01)


def hat(start, vol=0.07):
    noise(start, 0.05, vol, 0.012)


def crash(start, vol=0.22):
    noise(start, 1.6, vol, 0.45)


def sweep_down(start):  # "the light goes out"
    for k in range(8):
        tone(start + k * 0.05, 0.05, 84 - k * 3, 0.12, "sq", duty=0.125, decay=0.2, sus=0.8, rel=0.01)


CHORDS = ["Am", "F", "G", "Am", "G", "Am", "F", "C", "G", "Am",
          "F", "G", "Am", "F", "C", "E", "Am", "F", "G", "Am"]
TONES = {"Am": (69, 72, 76), "F": (65, 69, 72), "C": (67, 72, 76), "G": (67, 71, 74), "E": (68, 71, 76)}
ROOT = {"Am": 45, "F": 41, "C": 48, "G": 43, "E": 40}

# melody: bar -> list of (start_in_8ths, len_in_8ths, midi)
MEL = {
    3: [(0, 2, 69), (2, 2, 72), (4, 2, 76), (6, 2, 74)],
    4: [(0, 4, 71), (4, 2, 74), (6, 2, 79)],
    # melody A (tide drains)
    5: [(0, 2, 76), (2, 1, 72), (3, 1, 74), (4, 2, 76), (6, 2, 81)],
    6: [(0, 2, 81), (2, 1, 79), (3, 1, 77), (4, 3, 76), (7, 1, 72)],
    7: [(0, 1, 76), (1, 1, 79), (2, 2, 84), (4, 1, 83), (5, 1, 79), (6, 2, 76)],
    8: [(0, 3, 74), (3, 1, 71), (4, 2, 74), (6, 2, 79)],
    # melody B (flood)
    9: [(0, 3, 81), (3, 1, 83), (4, 2, 84), (6, 2, 88)],
    10: [(0, 2, 84), (2, 2, 81), (4, 2, 77), (6, 2, 81)],
    11: [(0, 2, 79), (2, 2, 74), (4, 2, 71), (6, 2, 74)],
    # montage (melody A again)
    12: [(0, 2, 76), (2, 1, 72), (3, 1, 74), (4, 2, 76), (6, 2, 81)],
    13: [(0, 2, 81), (2, 1, 79), (3, 1, 77), (4, 3, 76), (7, 1, 72)],
    14: [(0, 1, 76), (1, 1, 79), (2, 2, 84), (4, 1, 83), (5, 1, 79), (6, 2, 76)],
    # climax and title
    16: [(0, 2, 88), (2, 2, 84), (4, 4, 81)],
    17: [(0, 3, 84), (3, 1, 81), (4, 2, 84), (6, 2, 89)],
    18: [(0, 3, 86), (3, 1, 83), (4, 2, 79), (6, 2, 83)],
}


def lead(start, dur, midi, vol):
    tone(start, dur, midi, vol, "sq", duty=0.5, vib=0.006, decay=0.3, sus=0.65)
    tone(start + 0.375, dur, midi, vol * 0.3, "sq", duty=0.5, decay=0.3, sus=0.65)  # echo


for b, ch in enumerate(CHORDS):
    t0 = b * BAR
    tones = TONES[ch]
    root = ROOT[ch]

    # ---- pulse 2: arpeggio
    if b == 19:
        for m in tones:
            tone(t0, 1.9, m - 12, 0.07, "sq", duty=0.25, decay=0.7, sus=0.0)
    elif b < 3:
        for k in range(8):
            tone(t0 + k * E8, E8 * 0.9, tones[[0, 1, 2, 1][k % 4]], 0.07, "sq", duty=0.25, decay=0.15, sus=0.3)
    else:
        for k in range(16):
            tone(t0 + k * E16, E16 * 0.8, tones[[0, 1, 2, 1, 2, 0, 1, 2][k % 8]], 0.055, "sq", duty=0.25, decay=0.08, sus=0.3)

    # ---- triangle: bass
    if b < 3:
        tone(t0, BAR * 0.95, root, 0.32, "tri", decay=1.0, sus=0.7)
    elif b == 19:
        tone(t0, 1.9, root, 0.36, "tri", decay=0.9, sus=0.0)
    elif b == 15:
        for k in range(8):
            tone(t0 + k * E8, E8 * 0.8, root + (12 if k % 2 else 0), 0.34, "tri", decay=0.2, sus=0.6)
    else:
        pat = [0, 0, 12, 0, 0, 12, 0, 7]
        for k in range(8):
            tone(t0 + k * E8, E8 * 0.85, root + pat[k], 0.34, "tri", decay=0.2, sus=0.6)

    # ---- pulse 1: lead
    if b in MEL:
        vol = 0.10 if b < 5 else 0.15
        for s8, l8, m in MEL[b]:
            lead(t0 + s8 * E8, l8 * E8 * 0.92, m, vol)
    if b == 15:  # build: rising E-major 16ths
        for k in range(16):
            tone(t0 + k * E16, E16 * 0.8, [76, 80, 83, 88][k % 4], 0.06 + 0.07 * k / 15, "sq", duty=0.5, decay=0.1, sus=0.5)
    if b == 19:
        lead(t0, 1.85, 81, 0.15)
        tone(t0, 1.85, 76, 0.08, "sq", duty=0.25, decay=0.8, sus=0.0)

    # ---- noise + kick: drums
    if b == 2:
        for k in range(8):
            hat(t0 + k * E8, 0.04)
        for k in range(4):
            snare(t0 + 3 * BEAT + k * E16, 0.12 + 0.04 * k)
    elif 3 <= b <= 18 and b != 15:
        for beat in (0, 2):
            kick(t0 + beat * BEAT)
        kick(t0 + 1.5 * BEAT, 0.4)
        for beat in (1, 3):
            snare(t0 + beat * BEAT)
        dense = b >= 12
        for k in range(16 if dense else 8):
            hat(t0 + k * (E16 if dense else E8), 0.06 if k % 2 == 0 else 0.035)
        if b in (4, 8, 11, 18):  # fills into section changes
            for k in range(4):
                snare(t0 + 3 * BEAT + k * E16, 0.18 + 0.04 * k)
    elif b == 15:
        for beat in range(4):
            kick(t0 + beat * BEAT, 0.5)
        for k in range(16):
            snare(t0 + k * E16, 0.06 + 0.22 * k / 15)
    elif b == 19:
        kick(t0, 0.6)

# accents on the trailer's cuts
for c in (6, 10, 18, 24, 26, 28, 32, 34, 38):
    crash(c, 0.26 if c in (32, 34) else 0.2)
sweep_down(3.0)
kick(29.0, 0.5)
snare(29.0, 0.3)  # lightning
noise(0.0, 6.0, 0.012, 3.0, hold=6)  # sea hiss under the intro

peak = max(abs(x) for x in buf)
gain = 0.89 / peak
out = sys.argv[1] if len(sys.argv) > 1 else "theme.wav"
with wave.open(out, "wb") as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(b"".join(struct.pack("<h", int(max(-1, min(1, x * gain)) * 32767)) for x in buf))
print(f"wrote {out}: {DUR:.1f} s, {SR} Hz, peak gain {gain:.2f}")
