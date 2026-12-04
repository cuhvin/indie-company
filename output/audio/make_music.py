#!/usr/bin/env python3
"""Generate the original Duskbound Delivery song with four console channels."""

import math
import random
import struct
import wave

RATE = 44100
DURATION = 36.0
BPM = 120
BEAT = 60.0 / BPM
N = int(RATE * DURATION)
OUT = "output/audio/theme.wav"


def midi(note):
    return 440.0 * (2.0 ** ((note - 69) / 12.0))


def envelope(t, length, attack=0.012, release=0.045):
    if t < 0.0 or t >= length:
        return 0.0
    if t < attack:
        return t / attack
    if t > length - release:
        return max(0.0, (length - t) / release)
    return 1.0


def add_note(buf, start, length, note, volume, kind="square", duty=0.5, vibrato=0.0):
    """Add a held, enveloped pulse or triangle note."""
    first = max(0, int(start * RATE))
    last = min(N, int((start + length) * RATE))
    phase = 0.0
    for i in range(first, last):
        t = (i - first) / RATE
        freq = midi(note)
        if vibrato:
            freq *= 1.0 + vibrato * math.sin(2.0 * math.pi * 5.0 * t)
        phase += freq / RATE
        e = envelope(t, length)
        if kind == "triangle":
            x = 4.0 * abs((phase % 1.0) - 0.5) - 1.0
        else:
            x = 1.0 if phase % 1.0 < duty else -1.0
        buf[i] += volume * e * x


def add_kick(buf, start, volume=0.40, length=0.20):
    first = max(0, int(start * RATE))
    last = min(N, first + int(length * RATE))
    for i in range(first, last):
        t = (i - first) / RATE
        freq = 145.0 - 90.0 * min(1.0, t / 0.13)
        buf[i] += volume * math.exp(-20.0 * t) * math.sin(2.0 * math.pi * freq * t)


def add_snare(buf, start, volume=0.20):
    first = max(0, int(start * RATE))
    last = min(N, first + int(0.14 * RATE))
    rng = random.Random(4000 + int(start * 1000))
    for i in range(first, last):
        t = (i - first) / RATE
        noise = rng.random() * 2.0 - 1.0
        tone = math.sin(2.0 * math.pi * 190.0 * t)
        buf[i] += volume * math.exp(-27.0 * t) * (0.78 * noise + 0.22 * tone)


def add_hat(buf, start, volume=0.075):
    """Clock-tick noise hat: short enough to read as a mechanical tick."""
    first = max(0, int(start * RATE))
    last = min(N, first + int(0.055 * RATE))
    rng = random.Random(9000 + int(start * 1000))
    for i in range(first, last):
        t = (i - first) / RATE
        buf[i] += volume * math.exp(-72.0 * t) * (rng.random() * 2.0 - 1.0)


def add_crash(buf, start, volume=0.20):
    first = max(0, int(start * RATE))
    last = min(N, first + int(0.30 * RATE))
    rng = random.Random(12000 + int(start * 1000))
    for i in range(first, last):
        t = (i - first) / RATE
        noise = rng.random() * 2.0 - 1.0
        buf[i] += volume * math.exp(-11.0 * t) * noise


CHORDS = [
    (50, (62, 65, 69, 72)),  # Dm7: D F A C
    (55, (67, 71, 74, 79)),  # G: G B D G
    (48, (60, 64, 67, 72)),  # C: C E G C
    (45, (57, 60, 64, 69)),  # Am: A C E A
]


def chord_at_bar(bar):
    return CHORDS[bar % len(CHORDS)]


def add_lead_phrase(buf, start, phrase, volume=0.24, octave=0):
    """Phrase durations are quarter/eighth values; held notes stay legato."""
    cursor = start
    for note, beats in phrase:
        length = beats * BEAT * 0.92
        add_note(buf, cursor, length, note + octave, volume, "square", 0.5, 0.006 if beats >= 1 else 0.0)
        cursor += beats * BEAT


def add_harmony_bar(buf, bar, volume=0.105, octave_shift=0):
    start = bar * 4.0 * BEAT
    _, chord = chord_at_bar(bar)
    pattern = [chord[0], chord[1], chord[2], chord[3], chord[2], chord[1], chord[0] + 12, chord[2]]
    for eighth, note in enumerate(pattern):
        add_note(buf, start + eighth * BEAT / 2.0, BEAT * 0.43, note + octave_shift, volume, "square", 0.25)


def add_bass_bar(buf, bar, volume=0.22, octave_shift=0):
    start = bar * 4.0 * BEAT
    root, _ = chord_at_bar(bar)
    notes = [root, root + 7, root + 12, root + 7]
    for beat, note in enumerate(notes):
        add_note(buf, start + beat * BEAT, BEAT * 0.86, note + octave_shift, volume, "triangle", vibrato=0.002)


def schedule():
    lead, harmony, bass, drums = ([0.0] * N for _ in range(4))
    motif_a = [(74, 1), (77, 0.5), (79, 0.5), (81, 1), (84, 1),
               (81, 1), (79, 0.5), (77, 0.5), (76, 1), (74, 1)]
    motif_a_prime = [(77, 1), (79, 0.5), (81, 0.5), (84, 1), (86, 1),
                     (84, 1), (81, 0.5), (79, 0.5), (77, 1), (74, 1)]
    motif_b = [(86, 1), (84, 0.5), (81, 0.5), (79, 1), (77, 1),
               (74, 1), (76, 0.5), (77, 0.5), (81, 1), (79, 1)]

    for bar in range(18):
        add_harmony_bar(harmony, bar, 0.115 if bar >= 8 else 0.10, 12 if 8 <= bar < 16 else 0)
        add_bass_bar(bass, bar, 0.23 if bar >= 8 else 0.20)

    add_lead_phrase(lead, 0.0, motif_a, 0.235)
    add_lead_phrase(lead, 8.0, motif_a_prime, 0.245)
    add_lead_phrase(lead, 16.0, motif_a_prime, 0.245)
    add_lead_phrase(lead, 20.0, motif_b, 0.25)
    add_lead_phrase(lead, 24.0, motif_a, 0.27)
    add_lead_phrase(lead, 28.0, motif_b, 0.265, 12)
    add_lead_phrase(lead, 32.0, motif_a_prime, 0.25)

    # Steady groove: kick 1/3, snare 2/4, clock-tick hats on every eighth.
    for eighth in range(18 * 8):
        t = eighth * BEAT / 2.0
        add_hat(drums, t, 0.082 if eighth % 2 == 0 else 0.060)
        if eighth % 8 in (0, 4):
            add_kick(drums, t, 0.42)
        elif eighth % 8 in (2, 6):
            add_snare(drums, t, 0.20)

    for t in (0.0, 3.0, 8.0, 13.0, 18.0, 23.0, 32.0):
        add_kick(drums, t, 0.58)
    for t in (8.0, 18.0, 23.0, 27.0, 32.0):
        add_crash(drums, t, 0.22)
    for t, note in ((3.0, 81), (13.0, 86), (23.0, 86), (27.0, 84)):
        add_note(lead, t, 0.42, note, 0.24, "square", vibrato=0.004)
    add_kick(drums, 35.98, 0.72, 0.12)
    add_note(bass, 35.98, 0.02, 50, 0.26, "triangle")
    return lead, harmony, bass, drums


def main():
    channels = schedule()
    peak = 0.0
    with wave.open(OUT, "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(RATE)
        frames = bytearray()
        for i in range(N):
            sample = sum(channel[i] for channel in channels) * 0.58
            peak = max(peak, abs(sample))
            value = max(-32766, min(32766, int(sample * 32766)))
            frames.extend(struct.pack("<h", value))
        wav.writeframes(frames)
    print("wrote", OUT, "seconds=", DURATION, "peak=", round(peak, 4))


if __name__ == "__main__":
    main()
