#!/usr/bin/env python3
"""Measure a WAV the same way for the composer and QA: is it music or blips?

Usage: python3 scripts/audio-check.py output/audio/theme.wav [--breaks 27.0-28.0,14.0-14.5]

Prints duration, peak, and per-2-second loudness (RMS) and silence ratio
(share of 10 ms slices quieter than -40 dBFS). Windows that overlap a declared
deliberate break are marked and excluded from the overall silence figure.
Exit code 1 if overall silence > 15% or peak clips.
"""
import struct
import sys
import wave

if len(sys.argv) < 2:
    sys.exit(__doc__)
path = sys.argv[1]
breaks = []
if "--breaks" in sys.argv:
    spec = sys.argv[sys.argv.index("--breaks") + 1]
    for part in spec.split(","):
        a, b = part.split("-")
        breaks.append((float(a), float(b)))

w = wave.open(path)
sr, ch, n = w.getframerate(), w.getnchannels(), w.getnframes()
if w.getsampwidth() != 2:
    sys.exit("expected 16-bit PCM")
samples = struct.unpack("<%dh" % (n * ch), w.readframes(n))[::ch]
dur = n / sr
peak = max(abs(x) for x in samples)
slice_len = sr // 100  # 10 ms
quiet = 328  # about -40 dBFS

def in_break(t0, t1):
    return any(t0 < b and t1 > a for a, b in breaks)

print(f"file: {path}\nduration: {dur:.3f} s   peak: {peak} ({'CLIPS' if peak >= 32767 else 'ok'})")
print(" window     rms   silence  bar")
tot = sil = 0
for s in range(0, int(dur + 0.999), 2):
    seg = samples[s * sr:min(n, (s + 2) * sr)]
    if not seg:
        break
    rms = (sum(x * x for x in seg) / len(seg)) ** 0.5
    slices = [seg[i:i + slice_len] for i in range(0, len(seg), slice_len)]
    q = sum(1 for sl in slices if max(abs(x) for x in sl) < quiet)
    ratio = q / len(slices)
    brk = in_break(s, s + 2)
    if not brk:
        tot += len(slices)
        sil += q
    bar = "#" * int(rms / 400)
    print(f"{s:3}-{s + 2:<3}s {rms:6.0f}  {ratio:6.0%}  {bar}{'  (declared break)' if brk else ''}")
overall = sil / tot if tot else 0
print(f"overall silence outside declared breaks: {overall:.0%} (limit 15%)")
sys.exit(1 if overall > 0.15 or peak >= 32767 else 0)
