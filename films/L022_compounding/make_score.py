"""The film's quiet score, synthesised (no samples, nothing to license): python3 films/L022_compounding/make_score.py
-> audio/score.wav (48 kHz stereo). Deterministic: re-running writes the same file.

A sparse bed, felt not followed (cinematic-film references/sound.md): one held chord per chapter (pure sine voices with a
soft 2nd and 3rd partial, just intonation in D major, slow amplitude drift per voice) and a few long held notes on top
that change every 7-10 s with slow cross-fades. Each chapter's chord swells in after its first line starts and dies away
in the turn, so the section changes fall in silence. The finale resolves on D major under the last pull-back and holds
through the end screen (5 dB lower once the voice has ended, where the mix no longer ducks it).
mix_soundtrack.py ducks it under the voice and sets its level:
    mix_soundtrack.py --project films/L022_compounding --music audio/score.wav --music-db -5 --sfx-db -8 --duck-ratio 3 \
        --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4

    ch1 D   ch2 G   ch3 Em   ch4 Bm   ch5 G(6)   ch6 A (the dominant: which lever wins?)   finale D (resolution)
"""
import json
import math
import pathlib
import subprocess
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
SR = 48000
D3 = 146.83                                      # just-intonation ratios below are relative to D3

timing = json.loads((HERE / "audio" / "timing.json").read_text())
DUR = timing["total_duration"]
seg = {s["id"]: s for s in timing["segments"]}
LINES = {1: (1, 18), 2: (19, 28), 3: (29, 39), 4: (40, 52), 5: (53, 66), 6: (67, 78)}

# (pad voices: (ratio, gain)), (top notes: ratios in turn)
CHORDS = {
    1: ([(0.5, 0.42), (0.75, 0.30), (1.0, 0.30), (1.25, 0.24), (1.5, 0.20)], [2.5, 2.25, 2.0, 2.25]),          # D
    2: ([(2 / 3, 0.40), (1.0, 0.30), (4 / 3, 0.26), (5 / 3, 0.20)], [2.0, 5 / 3, 1.5, 2.0]),                         # G
    3: ([(0.5625, 0.40), (0.84375, 0.30), (1.125, 0.26), (4 / 3, 0.22), (1.6875, 0.18)], [8 / 3, 2.5, 2.25, 2.5]),  # Em
    4: ([(5 / 12, 0.36), (0.625, 0.30), (5 / 6, 0.30), (1.0, 0.24), (1.25, 0.20)], [2.0, 1.875, 5 / 3, 1.875]),     # Bm
    5: ([(2 / 3, 0.40), (1.0, 0.30), (4 / 3, 0.26), (5 / 3, 0.20)], [2.25, 2.0, 2.25, 8 / 3]),                       # G(6)
    6: ([(0.75, 0.40), (1.125, 0.30), (1.5, 0.26), (1.875, 0.20)], [2.25, 2.0, 1.875, 2.25]),                       # A
}
FINALE = ([(0.5, 0.42), (0.75, 0.32), (1.0, 0.30), (1.25, 0.26), (1.5, 0.22), (2.0, 0.16)], [2.5, 3.0])          # D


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
        f = D3 * r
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
        v = voice(tt, D3 * r, top_gain, seed + 50 + k) * e2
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
    t_fin = seg[79]["start"] - 0.25                                 # the last pull-back; holds through the end screen
    chord, top = FINALE
    fin = np.zeros_like(out)
    section(fin, t_fin, DUR, chord, top, seed=90, attack=2.2, release=3.0, top_gain=0.10)
    # once the voice has ended the mix stops ducking the score: bring the end-screen hold down ~5 dB so it stays a bed
    t_v = seg[80]["end"]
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
