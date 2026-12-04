#!/usr/bin/env python3
"""TIDEBELL — "Saltmarrow Chimes" (launch trailer theme).

Original chiptune, Python standard library only. Writes theme.wav next to this file.
120 BPM, D minor (i - VI - III - VII: Dm Bb F C), 42 s = 21 bars of 2 s.
Bell hits land exactly on the trailer's bell rings (BELL_HITS mirrors trailer.html).

Voices (NES-style): 2 pulse (lead + arpeggio), triangle bass, LFSR noise drums,
plus an inharmonic "tidebell" voice for the on-screen bell.
"""
import math
import os
import struct
import wave
from array import array

SR = 22050
BPM = 120
BEAT = 60.0 / BPM          # 0.5 s
BAR = 4 * BEAT             # 2.0 s
EIGHTH = BEAT / 2
SIXTEENTH = BEAT / 4
DUR = 42.0
N = int(SR * DUR)

BELL_HITS = [(0.5, 'D5'), (12, 'A4'), (14, 'D5'), (19, 'A4'), (24.5, 'D5'), (25.0, 'A4'),
             (34, 'D5'), (36, 'A4'), (38, 'D5'), (40, 'D4')]

CH = {k: array('d', bytes(8 * N)) for k in ('lead', 'harm', 'arp', 'bass', 'drum', 'bell', 'fx')}

# ---------------------------------------------------------------- notes
NAMES = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}


def note(s):
    n, i = NAMES[s[0]], 1
    if s[i] in '#b':
        n += 1 if s[i] == '#' else -1
        i += 1
    return 12 * (int(s[i:]) + 1) + n


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def env(t, dur, a, d, s, r):
    if t < a:
        return t / a
    if t < a + d:
        return 1 - (1 - s) * (t - a) / d
    if t < dur:
        return s
    return max(0.0, s * (1 - (t - dur) / r))


# ---------------------------------------------------------------- oscillators
def pulse(buf, t0, dur, m, vol, duty=0.5, a=0.004, d=0.1, s=0.7, r=0.04, vib=0.0):
    f, i0, ph = hz(m), int(t0 * SR), 0.0
    for k in range(int((dur + r) * SR)):
        i = i0 + k
        if i >= N:
            break
        tt = k / SR
        ff = f * (1 + vib * math.sin(2 * math.pi * 5.5 * tt) * min(1.0, tt / 0.2))
        ph = (ph + ff / SR) % 1.0
        buf[i] += vol * env(tt, dur, a, d, s, r) * (1.0 if ph < duty else -1.0)


def tri(buf, t0, dur, m, vol, a=0.003, d=0.05, s=0.9, r=0.03, f_end=None):
    f, i0, ph = hz(m), int(t0 * SR), 0.0
    n = int((dur + r) * SR)
    for k in range(n):
        i = i0 + k
        if i >= N:
            break
        ff = f if f_end is None else f * (f_end / f) ** (k / n)
        ph = (ph + ff / SR) % 1.0
        v = 4 * abs(ph - 0.5) - 1
        v = round(v * 7.5) / 7.5  # 4-bit stepped triangle
        buf[i] += vol * env(k / SR, dur, a, d, s, r) * v


def noise(buf, t0, dur, vol, decay, step=1, short=False, step_end=None, rise=False):
    i0, lfsr, out = int(t0 * SR), 1, 1.0
    n = int(dur * SR)
    for k in range(n):
        i = i0 + k
        if i >= N:
            break
        st = step if step_end is None else max(1, round(step + (step_end - step) * k / n))
        if k % st == 0:
            fb = (lfsr ^ (lfsr >> (6 if short else 1))) & 1
            lfsr = (lfsr >> 1) | (fb << 14)
            out = 1.0 if lfsr & 1 else -1.0
        tt = k / SR
        amp = (tt / dur) ** 2 if rise else math.exp(-tt / decay)
        buf[i] += vol * amp * out


def kick(t0, vol=0.55):
    i0, ph = int(t0 * SR), 0.0
    for k in range(int(0.18 * SR)):
        i = i0 + k
        if i >= N:
            break
        tt = k / SR
        f = 45 + 125 * math.exp(-tt / 0.03)
        ph = (ph + f / SR) % 1.0
        CH['drum'][i] += vol * math.exp(-tt / 0.07) * (4 * abs(ph - 0.5) - 1)


def snare(t0, vol=0.3):
    noise(CH['drum'], t0, 0.18, vol, 0.06)
    tri(CH['drum'], t0, 0.05, note('G3'), vol * 0.6, s=0.3, r=0.03)


def hat(t0, vol=0.10, open_=False):
    noise(CH['drum'], t0, 0.12 if open_ else 0.04, vol, 0.05 if open_ else 0.012, short=True)


def crash(t0, vol=0.22):
    noise(CH['drum'], t0, 1.6, vol, 0.5, step=2)


def tidebell(t0, name, vol=0.32):
    """Inharmonic bell: stacked partials with quantised output for a chippy edge."""
    f, i0 = hz(note(name)), int(t0 * SR)
    partials = [(1.0, 1.0, 1.6), (2.0, 0.55, 1.0), (2.76, 0.4, 0.7), (5.40, 0.22, 0.35), (0.5, 0.3, 2.2)]
    for k in range(int(2.8 * SR)):
        i = i0 + k
        if i >= N:
            break
        tt = k / SR
        v = sum(a * math.exp(-tt / dcy) * math.sin(2 * math.pi * f * mul * tt) for mul, a, dcy in partials)
        CH['bell'][i] += vol * round(v * 12) / 12 * min(1.0, tt / 0.002)


# ---------------------------------------------------------------- harmony
CHORDS = {
    'Dm': (['D4', 'F4', 'A4'], 'D2'), 'Bb': (['Bb3', 'D4', 'F4'], 'Bb1'),
    'F': (['F4', 'A4', 'C5'], 'F2'), 'C': (['C4', 'E4', 'G4'], 'C2'),
    'Gm': (['G3', 'Bb3', 'D4'], 'G1'),
}
PROG = ['Dm', 'Bb', 'F', 'C']
# per-bar chord override (bar index -> chord)
CHORD_AT = {b: PROG[b % 4] for b in range(21)}
CHORD_AT.update({16: 'Dm', 17: 'Dm', 18: 'Bb', 19: 'Gm', 20: 'Dm'})

# melodies: 8 eighth-note slots per bar; '-' holds, '.' rests
MEL_A = ['A4 - D5 - E5 F5 E5 D5', 'F5 - - D5 - - C5 D5', 'C5 - A4 - C5 - F5 -', 'E5 - - - G5 - E5 C5']
MEL_B = ['A4 - D5 - E5 F5 G5 A5', 'Bb5 - A5 - F5 - D5 -', 'A5 - G5 F5 - - C5 -', 'E5 - G5 - E5 - D5 C5']
MEL_T = ['D5 - - A5 - - G5 F5', 'F5 - E5 D5 - - C5 D5']
MEL_OUT = ['A4 - - - D5 - - -', 'D5 - - - - - . .']


def play_melody(bar0, bars, vol=0.17, harm=True):
    for b, line in enumerate(bars):
        toks = line.split()
        t_bar = (bar0 + b) * BAR
        j = 0
        while j < len(toks):
            tok = toks[j]
            if tok in '-.':
                j += 1
                continue
            ln = 1
            while j + ln < len(toks) and toks[j + ln] == '-':
                ln += 1
            t0, dur = t_bar + j * EIGHTH, ln * EIGHTH * 0.92
            m = note(tok)
            pulse(CH['lead'], t0, dur, m, vol, duty=0.5, d=0.12, s=0.65, r=0.06, vib=0.006)
            if harm:
                pulse(CH['harm'], t0, dur, m - 12, vol * 0.45, duty=0.125, d=0.1, s=0.5, r=0.05)
            j += ln


def arp_bar(b, vol=0.07, rate=SIXTEENTH):
    tones, _ = CHORDS[CHORD_AT[b]]
    seq = [note(x) + 12 for x in tones] + [note(tones[0]) + 24]
    order = [0, 1, 2, 3, 2, 1, 0, 1]
    steps = int(BAR / rate)
    for k in range(steps):
        pulse(CH['arp'], b * BAR + k * rate, rate * 0.85, seq[order[k % 8]], vol, duty=0.125, d=0.05, s=0.35, r=0.02)


def bass_bar(b, style, vol=0.32):
    root = note(CHORDS[CHORD_AT[b]][1])
    t = b * BAR
    if style == 'long':
        tri(CH['bass'], t, BAR * 0.95, root + 12, vol, r=0.1)
    elif style == 'half':
        for k in range(2):
            tri(CH['bass'], t + k * 2 * BEAT, 2 * BEAT * 0.9, root + 12, vol)
    elif style == 'eighths':
        for k in range(8):
            tri(CH['bass'], t + k * EIGHTH, EIGHTH * 0.8, root + (12 if k % 2 else 0) + 12, vol)


def drums_bar(b, style):
    t = b * BAR
    if style == 'kick':
        kick(t)
        kick(t + 2 * BEAT)
    elif style in ('full', 'busy'):
        for k in range(4):
            if k % 2 == 0:
                kick(t + k * BEAT)
            else:
                snare(t + k * BEAT)
        kick(t + 3.5 * BEAT, 0.4)
        n = 16 if style == 'busy' else 8
        for k in range(n):
            hat(t + k * BAR / n, 0.08 if k % 2 else 0.11, open_=(k == n - 2))
    elif style == 'half':
        kick(t)
        snare(t + 2 * BEAT)
        for k in range(4):
            hat(t + k * BEAT, 0.07)


# ---------------------------------------------------------------- arrangement (bar = 2 s)
# 0-1   ident          : bell, soft pad
# 2-5   drowned town   : arpeggio + long bass
# 6-7   bell tower     : + kick, half-note bass
# 8-11  gameplay       : full groove, melody A
# 12-15 drain / eel    : melody B, busier hats
# 16    the eye        : drop to drone + noise riser + snare roll
# 17-18 title          : crash, title melody, full groove
# 19-20 wishlist       : half-time outro, final bell, fade

tri(CH['bass'], 0.5, 3.3, note('D3'), 0.18, a=0.4, r=0.4)
pulse(CH['harm'], 1.0, 2.8, note('A4'), 0.05, duty=0.25, a=0.5, s=0.6, r=0.5)
pulse(CH['harm'], 1.0, 2.8, note('F4'), 0.04, duty=0.25, a=0.5, s=0.6, r=0.5)

for b in range(2, 16):
    arp_bar(b, vol=0.05 if b < 6 else 0.065)
for b in range(2, 6):
    bass_bar(b, 'long', 0.26)
for b in range(6, 8):
    bass_bar(b, 'half', 0.3)
    drums_bar(b, 'kick')
for b in range(8, 16):
    bass_bar(b, 'eighths')
    drums_bar(b, 'full' if b < 12 else 'busy')
play_melody(8, MEL_A)
play_melody(12, MEL_B)

# bar 16: the eye beneath
tri(CH['bass'], 32.0, 1.9, note('D2'), 0.4, a=0.3, r=0.05)
tri(CH['bass'], 32.0, 1.9, note('Eb2'), 0.12, a=0.6, r=0.05)
noise(CH['fx'], 32.0, 1.95, 0.22, 1.0, step=10, step_end=1, rise=True)
for k in range(8):
    snare(33.0 + k * SIXTEENTH, 0.08 + 0.03 * k)

# bars 17-18: title
crash(34.0)
for b in (17, 18):
    arp_bar(b, vol=0.07)
    bass_bar(b, 'eighths', 0.34)
    drums_bar(b, 'full')
play_melody(17, MEL_T, vol=0.19)

# bars 19-20: outro
arp_bar(19, vol=0.05, rate=EIGHTH)
bass_bar(19, 'half', 0.28)
drums_bar(19, 'half')
tri(CH['bass'], 40.0, 1.6, note('D3'), 0.28, r=0.3)
play_melody(19, MEL_OUT, vol=0.15)

for t0, name in BELL_HITS:
    tidebell(t0, name, 0.34 if t0 in (0.5, 34, 40) else 0.26)

# ---------------------------------------------------------------- mix
GAIN = {'lead': 1.0, 'harm': 0.9, 'arp': 1.0, 'bass': 1.0, 'drum': 0.9, 'bell': 1.0, 'fx': 1.0}
DELAY = int(0.375 * SR)  # dotted-eighth echo on the lead
out = array('d', bytes(8 * N))
lead = CH['lead']
for i in range(N):
    v = sum(CH[k][i] * g for k, g in GAIN.items())
    if i >= DELAY:
        v += 0.28 * lead[i - DELAY]
    out[i] = v

peak = max(abs(v) for v in out) or 1.0
fade_in, fade_out = int(0.05 * SR), int(1.5 * SR)
frames = bytearray()
for i, v in enumerate(out):
    v = math.tanh(1.1 * v / peak) / math.tanh(1.1) * 0.92
    if i < fade_in:
        v *= i / fade_in
    if i > N - fade_out:
        v *= (N - i) / fade_out
    frames += struct.pack('<h', int(max(-1, min(1, v)) * 32767))

path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'theme.wav')
with wave.open(path, 'wb') as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes(bytes(frames))
print(f'wrote {path}: {DUR:.1f}s @ {SR} Hz, {BPM} BPM')
