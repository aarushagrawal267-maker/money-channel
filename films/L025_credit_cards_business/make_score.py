"""The film's quiet score, synthesised (no samples, nothing to license): python3 films/L025_credit_cards_business/make_score.py
-> audio/score.wav (48 kHz stereo). Deterministic: re-running writes the same file. (L023 / L024's method, re-voiced for this film.)

A sparse bed, felt not followed (cinematic-film references/sound.md): one held chord per chapter (pure sine voices with a
soft 2nd and 3rd partial, just intonation in D minor, slow amplitude drift per voice) and a few long held notes on top
that change every 7-10 s with slow cross-fades. Each chapter's chord swells in after its first line starts and dies away
in the turn, so the chapter changes fall in near-silence (the U chip's etch and the relay clicks are heard alone).
The finale swells in under the lift-off to the whole board and settles on E minor through the end screen (5 dB
lower once the voice has ended, where the mix no longer ducks it). mix_soundtrack.py ducks it under the voice:
    mix_soundtrack.py --project films/L025_credit_cards_business --music audio/score.wav --music-db -5 --sfx-db -8 \
        --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4

    I Em (one tap)   II C   III Am   IV B (the dominant: the interest engine)   V G   VI C   finale Em
"""
import json
import math
import pathlib
import subprocess
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
SR = 48000
A2 = 82.41                                       # E2; the just-intonation ratios below are relative to it (name kept)

timing = json.loads((HERE / "audio" / "timing.json").read_text())
DUR = timing["total_duration"]
seg = {s["id"]: s for s in timing["segments"]}
LINES = {1: (1, 20), 2: (21, 37), 3: (38, 50), 4: (51, 72), 5: (73, 90), 6: (91, 107)}

# (pad voices: (ratio, gain)), (top notes: ratios in turn); E minor: E 1, F# 9/8, G 6/5, A 4/3, B 3/2, C 8/5, D 9/5
CHORDS = {
    1: ([(1.0, 0.40), (1.5, 0.30), (2.0, 0.28), (2.4, 0.24), (3.0, 0.18)], [6.0, 4.8, 4.5, 4.8]),               # Em
    2: ([(0.8, 0.38), (1.6, 0.30), (2.0, 0.26), (2.4, 0.22), (3.2, 0.18)], [4.8, 6.4, 6.0, 4.8]),               # C
    3: ([(4 / 3, 0.38), (1.6, 0.30), (2.0, 0.26), (8 / 3, 0.22), (3.2, 0.16)], [16 / 3, 4.8, 4.0, 4.8]),        # Am
    4: ([(0.75, 0.40), (1.5, 0.30), (1.875, 0.24), (2.25, 0.20), (3.0, 0.16)], [6.0, 4.5, 6.0, 7.5]),           # B
    5: ([(1.2, 0.38), (1.8, 0.30), (2.4, 0.26), (3.0, 0.20), (3.6, 0.16)], [6.0, 7.2, 6.4, 6.0]),               # G
    6: ([(0.8, 0.38), (1.6, 0.30), (2.0, 0.26), (2.4, 0.22), (3.2, 0.18)], [4.8, 4.0, 4.8, 6.4]),               # C
}
FINALE = ([(1.0, 0.42), (1.5, 0.32), (2.0, 0.30), (2.4, 0.26), (3.0, 0.22), (4.0, 0.14)], [6.0, 4.0])          # Em


def voice(t, f, gain, seed):
    """one held note: a sine with soft 2nd / 3rd partials and a slow amplitude drift"""
    rng = np.random.default_rng(seed)
    lfo = 1 + 0.14 * np.sin(2 * math.pi * rng.uniform(0.04, 0.11) * t + rng.uniform(0, 6.28))
    ph = rng.uniform(0, 6.28)
    w = 2 * math.pi * f * t + ph
    return gain * lfo * (np.sin(w) + 0.22 * np.sin(2 * w + 0.3) + 0.06 * np.sin(3 * w + 1.1))


def envelope(n, a_n, r_n):
    e = np.ones(n)
    a_n, r_n = min(a_n, n // 2), min(r_n, n // 2)
    e[:a_n] = np.sin(np.linspace(0, math.pi / 2, a_n)) ** 2
    e[n - r_n:] = np.cos(np.linspace(0, math.pi / 2, r_n)) ** 2
    return e


def section(out, t0, t1, chord, top, seed, attack=2.6, release=2.2, top_gain=0.13):
    i0, i1 = max(0, int(t0 * SR)), min(out.shape[0], int(t1 * SR))
    n = i1 - i0
    if n <= 0:
        return
    t = np.arange(n) / SR + t0
    env = envelope(n, int(attack * SR), int(release * SR))
    for k, (r, g) in enumerate(chord):
        f = A2 * r
        g *= 0.55 if f < 80 else 1.0                                # very low voices: felt, not boomy
        v = voice(t, f, g, seed + k) * env
        pan = ((k % 3) - 1) * 0.35                                  # a little width
        out[i0:i1, 0] += v * math.sqrt(0.5 * (1 - pan))
        out[i0:i1, 1] += v * math.sqrt(0.5 * (1 + pan))
    # the few held notes on top: one after another, long cross-fades
    m = len(top)
    span = (t1 - t0) / m
    for k, r in enumerate(top):
        a, b = t0 + span * k - (1.6 if k else 0), t0 + span * (k + 1) + (1.6 if k < m - 1 else 0)
        j0, j1 = max(i0, int(a * SR)), min(i1, int(b * SR))
        if j1 <= j0:
            continue
        tt = np.arange(j1 - j0) / SR + j0 / SR
        e2 = envelope(j1 - j0, int(2.4 * SR), int(2.4 * SR)) * env[j0 - i0:j1 - i0]
        v = voice(tt, A2 * r, top_gain, seed + 50 + k) * e2
        pan = 0.25 if k % 2 else -0.25
        out[j0:j1, 0] += v * math.sqrt(0.5 * (1 - pan))
        out[j0:j1, 1] += v * math.sqrt(0.5 * (1 + pan))


def main():
    out = np.zeros((int(DUR * SR) + 1, 2))
    for ch, (a, b) in LINES.items():
        t0 = seg[a]["start"] - 0.3
        t1 = seg[b]["end"] + 1.3                                    # dies away inside the 2 s turn
        chord, top = CHORDS[ch]
        section(out, t0, t1, chord, top, seed=10 * ch)
    t_fin = seg[107]["end"] - 0.1                                   # the finale: swells under the lift-off, holds the end
    chord, top = FINALE
    fin = np.zeros_like(out)
    section(fin, t_fin, DUR, chord, top, seed=90, attack=2.6, release=3.0, top_gain=0.10)
    # once the voice has ended the mix stops ducking the score: bring the end-screen hold down ~5 dB so it stays a bed
    t_v = seg[109]["end"]
    g = np.ones(out.shape[0])
    i0, i1 = int(t_v * SR), int((t_v + 1.5) * SR)
    g[i0:i1] = np.linspace(1.0, 0.56, i1 - i0); g[i1:] = 0.56
    out += fin * g[:, None]
    peak = np.abs(out).max()
    out *= 0.5 / peak                                               # -6 dBFS peak; mix_soundtrack sets the level
    pcm = (out * 32767).astype(np.int16)
    path = HERE / "audio" / "score.wav"
    import wave
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True)
    lufs = [l for l in r.stderr.splitlines() if l.strip().startswith("I:")]
    print(path, f"{DUR:.2f} s", lufs[-1].strip() if lufs else "")


if __name__ == "__main__":
    sys.exit(main())
