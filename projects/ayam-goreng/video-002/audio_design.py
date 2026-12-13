#!/usr/bin/env python3
"""Original, royalty-free cinematic music and sound effects for AYAM GORENG Video 002.
Uses only Python standard library; outputs a 43-second mono 48 kHz WAV.
"""
import math, random, wave
from array import array

SR = 48000
DURATION = 43.0
TOTAL = int(SR * DURATION)
rng = random.Random(22002)

# Original cinematic bed: warm minor-key pad, slow pulse and restrained high notes.
chords = [
    (0.0, 8.0, (110.00, 130.81, 164.81)),
    (8.0, 16.0, (98.00, 123.47, 146.83)),
    (16.0, 25.0, (87.31, 110.00, 130.81)),
    (25.0, 34.0, (98.00, 123.47, 146.83)),
    (34.0, 43.0, (110.00, 138.59, 164.81)),
]
events = [
    # time, kind, duration, strength
    (0.15, "impact", 1.25, 0.75),
    (4.65, "whoosh", 0.85, 0.38),
    (5.15, "chime", 0.90, 0.30),
    (12.75, "whoosh", 0.95, 0.42),
    (14.0, "engine", 2.8, 0.42),
    (18.4, "wind", 3.8, 0.38),
    (21.7, "whoosh", 1.0, 0.34),
    (22.15, "chime", 0.75, 0.24),
    (33.55, "whoosh", 1.0, 0.38),
    (34.15, "impact", 1.0, 0.32),
    (40.6, "chime", 1.6, 0.40),
]
# Precompute event parameters to avoid random calls in the sample loop.
prepared = []
for start, kind, dur, strength in events:
    prepared.append((int(start*SR), int(dur*SR), kind, strength))

out = array('h')
two_pi = 2.0 * math.pi
for n in range(TOTAL):
    t = n / SR
    # Smoothly changing chord pad.
    chord = next((freqs for a,b,freqs in chords if a <= t < b), chords[-1][2])
    pad = 0.0
    for j, f in enumerate(chord):
        pad += math.sin(two_pi*f*t + j*0.7) * (0.020 if j == 0 else 0.012)
        pad += math.sin(two_pi*(f*2.003)*t + j) * 0.003
    # Slow pulsing low-end rhythm, deliberately subtle under speech.
    pulse = (0.5 + 0.5*math.sin(two_pi*1.35*t)) ** 3
    bass = math.sin(two_pi*55*t) * (0.018 + 0.020*pulse)
    # Gentle repeating high notes add forward movement without sounding like a song.
    beat = t % 2.0
    note_freq = (220.0, 261.63, 293.66, 329.63)[int(t/2.0) % 4]
    note_env = math.exp(-beat*2.8) * min(1.0, beat*8.0)
    melody = math.sin(two_pi*note_freq*t) * 0.008 * note_env
    music = (pad + bass + melody) * 0.78

    fx = 0.0
    for start, length, kind, strength in prepared:
        k = n - start
        if k < 0 or k >= length:
            continue
        u = k / max(1, length)
        if kind == "impact":
            env = math.exp(-u*7.0)
            fx += strength * env * (0.22*math.sin(two_pi*48*t) + 0.10*math.sin(two_pi*83*t))
        elif kind == "whoosh":
            env = (math.sin(math.pi*u) ** 1.4)
            noise = rng.uniform(-1.0, 1.0)
            sweep = math.sin(two_pi*(260 + 900*u)*t)
            fx += strength * env * (0.045*noise + 0.018*sweep)
        elif kind == "chime":
            env = math.exp(-u*4.0)
            fx += strength * env * (0.055*math.sin(two_pi*659.25*t) + 0.035*math.sin(two_pi*987.77*t))
        elif kind == "engine":
            env = (1.0-u)**1.5
            freq = 95.0 - 45.0*u
            fx += strength * env * (0.10*math.sin(two_pi*freq*t) + 0.025*math.sin(two_pi*freq*2*t))
        elif kind == "wind":
            env = math.sin(math.pi*u) ** 0.8
            noise = rng.uniform(-1.0, 1.0)
            fx += strength * env * 0.055 * noise

    # Gentle fade-in and fade-out for the whole designed soundtrack.
    fade = min(1.0, t/0.8, (DURATION-t)/2.0)
    sample = max(-0.88, min(0.88, (music + fx) * max(0.0, fade)))
    out.append(int(sample * 32767))

with wave.open("audio-design.wav", "wb") as wav:
    wav.setnchannels(1)
    wav.setsampwidth(2)
    wav.setframerate(SR)
    wav.writeframes(out.tobytes())
print("Created 43-second original music + sound-effects bed: audio-design.wav\n# Build revision: ensure soundtrack generator is present in render commit")
