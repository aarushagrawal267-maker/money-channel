"""The film's quiet score, synthesised (no samples, nothing to license): python3 films/L027_mcdonalds/make_score.py
-> audio/score.wav (48 kHz stereo). Deterministic: re-running writes the same file.

An architect's studio at work: an unhurried, clean 4/4 at 84 beats a minute (a bar = 2.86 s) in G major, its chords with
soft sevenths and ninths. Three layers: a soft wooden MALLET ostinato (marimba-like: a round fundamental, the bar's
quiet 4th partial, a felt-soft attack with a little wooden knock) playing eighth-note figures through the chord, never
all eight; a warm low PAD (detuned soft partials, slow in and out); and a gentle BASS note on the first beat of every bar
(a round plucked root). Nothing above about 3.6 kHz: partials past it are left out and the whole bed goes through a
low-pass, so it never competes with the voice's consonants. Each chapter's progression swells in after its first line
starts and dies away inside the turn (the U plate's laser is heard alone); the finale lifts a little (the mallet doubles
an octave up, the pad opens) under the lift-off and lines 115-116, and resolves on the I chord on the last word ("rent"),
which it holds through the end screen, about 5 dB lower once the voice has ended (a 6 dB pre-duck under every line as well), fading with the picture.
mix_soundtrack.py ducks it:
    mix_soundtrack.py --project films/L027_mcdonalds --music audio/score.wav --music-db -5 --sfx-db -8 \
        --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4

    I    Gmaj7  Em7  Cmaj9  Dsus4-D          II   Em7  Cmaj7  G/B  D
    III  Am7  D  Gmaj7  Cmaj7                IV   Cmaj7  G  Am7  Dsus4-D
    V    G  Bm7  Cmaj7  D  Em7  Am7  Cmaj7  D
    VI   Em7  Cmaj7  Am7  D  Cmaj7  D  G  G         finale  Em7 | Cmaj9 | Dsus4-D | G (on "rent") ...
"""
import json
import math
import pathlib
import subprocess
import sys
import wave

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
SR = 48000
BPM = 84.0
BEAT = 60.0 / BPM
BAR = 4 * BEAT
FMAX = 3600.0                                    # no partial above this
LP = 3000.0                                      # the bed's low-pass (the voice's presence band stays clear)

timing = json.loads((HERE / "audio" / "timing.json").read_text())
words = json.loads((HERE / "audio" / "words.json").read_text())["lines"]
DUR = timing["total_duration"]
seg = {s["id"]: s for s in timing["segments"]}
LINES = {1: (1, 21), 2: (22, 34), 3: (35, 51), 4: (52, 69), 5: (70, 90), 6: (91, 114)}

NOTE = {n: i for i, n in enumerate(["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"])}


def hz(name, octave):
    return 440.0 * 2 ** ((NOTE[name] + 12 * (octave + 1) - 69) / 12.0)


# chords: root (the bass), then the tones the mallet and the pad use
CH = {"Gmaj7": ("G", ["G", "B", "D", "Gb"]), "Em7": ("E", ["E", "G", "B", "D"]), "Cmaj9": ("C", ["C", "E", "G", "D"]),
      "Cmaj7": ("C", ["C", "E", "G", "B"]), "Dsus4": ("D", ["D", "G", "A", "D"]), "D": ("D", ["D", "Gb", "A", "D"]),
      "G/B": ("B", ["G", "B", "D", "G"]), "Am7": ("A", ["A", "C", "E", "G"]), "G": ("G", ["G", "B", "D", "G"]),
      "Bm7": ("B", ["B", "D", "Gb", "A"])}
PROG = {1: ["Gmaj7", "Em7", "Cmaj9", ("Dsus4", "D")], 2: ["Em7", "Cmaj7", "G/B", "D"], 3: ["Am7", "D", "Gmaj7", "Cmaj7"],
        4: ["Cmaj7", "G", "Am7", ("Dsus4", "D")], 5: ["G", "Bm7", "Cmaj7", "D", "Em7", "Am7", "Cmaj7", "D"],
        6: ["Em7", "Cmaj7", "Am7", "D", "Cmaj7", "D", "G", "G"]}
# the mallet's eighth-note figures (index into the chord's tones, octave step; None = rest), one per bar in turn
FIGS = [[(0, 0), None, (2, 0), (1, 0), None, (2, 0), (3, 0), None],
        [(0, 0), None, (1, 0), None, (2, 0), (1, 0), None, (3, 0)],
        [None, (2, 0), (0, 1), None, (1, 0), None, (2, 0), (1, 0)],
        [(0, 0), (2, 0), None, (1, 0), None, (3, 0), (2, 0), None]]


def mallet(f, vel, seed, tau=None):
    """one soft wooden mallet note: a round fundamental, the bar's 4th partial (x 3.93) quiet and quick, a felt attack
    and a small low wooden knock; partials above FMAX are left out"""
    rng = np.random.default_rng(seed)
    tau = tau or 0.55 * (440.0 / f) ** 0.35
    n = int((tau * 6 + 0.05) * SR)
    t = np.arange(n) / SR
    out = np.sin(2 * math.pi * f * t + rng.uniform(0, 6.28)) * np.exp(-t / tau)
    for r, a, k in ((3.93, 0.08, 0.16), (2.0, 0.07, 0.5)):
        if f * r < FMAX:
            out += a * np.sin(2 * math.pi * f * r * t + rng.uniform(0, 6.28)) * np.exp(-t / (tau * k))
    out *= np.minimum(1.0, t / 0.004) ** 1.2
    kn = rng.standard_normal(int(0.02 * SR)) * np.exp(-np.arange(int(0.02 * SR)) / (0.003 * SR))
    kn = np.convolve(kn, np.ones(24) / 24, mode="same") * 0.08
    out[:len(kn)] += kn
    return out * vel


def pad(freqs, dur, vel, seed):
    """a warm low pad: each tone as three slightly detuned soft partials, a slow swell in and out"""
    rng = np.random.default_rng(seed)
    n = int((dur + 1.4) * SR)
    t = np.arange(n) / SR
    out = np.zeros(n)
    for f in freqs:
        for d in (-0.0035, 0.0, 0.0042):
            for k, a in ((1, 1.0), (2, 0.22), (3, 0.06)):
                fk = f * k * (1 + d)
                if fk < 1800:
                    out += a * np.sin(2 * math.pi * fk * t + rng.uniform(0, 6.28))
    env = np.minimum(1.0, t / 1.3) * np.clip((dur + 1.2 - t) / 1.2, 0, 1)
    return out * env * vel / max(1, len(freqs) * 3)


def bass(f, dur, vel, seed):
    """a round plucked root: a sine and a soft second harmonic, a slow decay"""
    n = int((dur + 0.4) * SR)
    t = np.arange(n) / SR
    out = np.sin(2 * math.pi * f * t) + 0.25 * np.sin(2 * math.pi * 2 * f * t) + 0.06 * np.sin(2 * math.pi * 3 * f * t)
    env = np.minimum(1.0, t / 0.012) * np.exp(-t / 1.6)
    rel = np.clip((dur + 0.35 - t) / 0.35, 0, 1)
    return out * env * rel * vel


def add(buf, sig, at, pan):
    i0 = int(at * SR)
    if i0 >= buf.shape[0] or i0 + len(sig) <= 0:
        return
    s0 = max(0, -i0)
    i0 = max(0, i0)
    i1 = min(buf.shape[0], i0 + len(sig) - s0)
    x = sig[s0:s0 + (i1 - i0)]
    buf[i0:i1, 0] += x * math.sqrt(0.5 * (1 - pan))
    buf[i0:i1, 1] += x * math.sqrt(0.5 * (1 + pan))


def tones(name, octave):
    """the chord's tones as frequencies rising from the given octave (G4 .. about D6)"""
    out, prev = [], 0.0
    for nm in CH[name][1]:
        oc = octave
        f = hz(nm, oc)
        while f <= prev * 1.01:
            oc += 1
            f = hz(nm, oc)
        out.append(f)
        prev = f
    return out


def bar(buf, tb, name, seed, b, lift=0.0, figs=FIGS, mel_oct=4, pad_v=0.30, mallet_v=0.30):
    """one bar of the studio: the bass on beat 1, the pad under the bar, the mallet's eighth-note figure"""
    rng = np.random.default_rng(seed)
    names = name if isinstance(name, tuple) else (name,)
    half = BAR / len(names)
    for j, nm in enumerate(names):
        t0 = tb + j * half
        root = CH[nm][0]
        f_b = hz(root, 2) if NOTE[root] >= NOTE["E"] else hz(root, 3)
        if j == 0:
            add(buf, bass(f_b, BAR * 0.95, 0.42, seed + 1), t0, -0.1)
        pf = [hz(x, 3) for x in CH[nm][1][:3]]
        add(buf, pad(pf, half * 0.98, pad_v * (1 + 0.6 * lift), seed + 2 + j), t0, 0.0)
    fig = figs[b % len(figs)]
    for k, step in enumerate(fig):
        if step is None:
            continue
        nm = names[min(len(names) - 1, int(k * len(names) / 8))]
        tn = tones(nm, mel_oct)
        idx, oc = step
        f = tn[idx % len(tn)] * (2 ** oc)
        v = mallet_v * (0.85 + 0.3 * rng.random()) * (1.08 if k in (0, 4) else 0.92)
        at = tb + k * BEAT / 2 + rng.uniform(-0.008, 0.008)
        pan = 0.25 * math.sin(1.7 * k + b)
        add(buf, mallet(f, v, seed + 10 + k), at, pan)
        if lift > 0 and f * 2 < FMAX * 0.5:
            add(buf, mallet(f * 2, v * 0.45 * lift, seed + 40 + k), at + 0.004, -pan)


def envelope(n, a_n, r_n):
    e = np.ones(n)
    a_n, r_n = min(a_n, n // 2), min(r_n, n // 2)
    e[:a_n] = np.sin(np.linspace(0, math.pi / 2, a_n)) ** 2
    e[n - r_n:] = np.cos(np.linspace(0, math.pi / 2, r_n)) ** 2
    return e


def section(out, t0, t1, prog, seed, attack=2.6, release=2.2):
    tmp = np.zeros_like(out)
    b = 0
    while t0 + b * BAR < t1:
        bar(tmp, t0 + b * BAR, prog[b % len(prog)], seed + 31 * b, b)
        b += 1
    i0, i1 = max(0, int(t0 * SR)), min(out.shape[0], int(t1 * SR))
    env = np.zeros(out.shape[0])
    env[i0:i1] = envelope(i1 - i0, int(attack * SR), int(release * SR))
    out += tmp * env[:, None]


def lowpass(x, fc, order=4):
    from scipy.signal import butter, sosfiltfilt
    sos = butter(order, fc / (SR / 2), btype="low", output="sos")
    return sosfiltfilt(sos, x, axis=0)


def word_t(i, k):
    return words[str(i)][k][0]


def main():
    out = np.zeros((int(DUR * SR) + 1, 2))
    for ch, (a, b) in LINES.items():
        t0 = seg[a]["start"] - 0.3
        t1 = seg[b]["end"] + 1.3 if ch < 6 else seg[b]["end"] + 0.6       # dies away inside the turn
        section(out, t0, t1, PROG[ch], seed=100 * ch)
    # the finale: a bar grid anchored so the I chord lands on the last word ("rent", the last word of line 116)
    t_rent = word_t(116, len(words["116"]) - 1)
    fin = np.zeros_like(out)
    plan = [("Em7", 0.3), ("Cmaj9", 0.45), (("Dsus4", "D"), 0.6)]
    t_start = t_rent - len(plan) * BAR
    for k, (nm, lift) in enumerate(plan):
        bar(fin, t_start + k * BAR, nm, 900 + 31 * k, k, lift=lift, mallet_v=0.30, pad_v=0.32 + 0.02 * k)
    # the I chord on "rent": one soft mallet roll of the chord, the pad and the bass held through the end screen
    tg = t_rent
    add(fin, bass(hz("G", 2), DUR - tg, 0.5, 990), tg, -0.1)
    add(fin, pad([hz("G", 3), hz("B", 3), hz("D", 4), hz("Gb", 4)], DUR - tg - 1.0, 0.42, 991), tg, 0.0)
    for k, f in enumerate([hz("G", 4), hz("B", 4), hz("D", 5), hz("Gb", 5), hz("G", 5)]):
        add(fin, mallet(f, 0.34 - 0.03 * k, 992 + k, tau=0.9), tg + 0.07 * k, 0.2 * (k - 2) / 2)
    for k, f in enumerate([hz("D", 5), hz("B", 4), hz("G", 4)]):                  # a last quiet echo, two bars on
        add(fin, mallet(f, 0.16, 995 + k, tau=0.9), tg + 2 * BAR + 0.09 * k, -0.15)
    i0 = max(0, int((t_start - 0.8) * SR))
    env = np.zeros(out.shape[0]); env[i0:] = 1.0
    ramp_n = int(1.8 * SR)
    env[i0:i0 + ramp_n] = np.sin(np.linspace(0, math.pi / 2, ramp_n)) ** 2
    t_v = seg[116]["end"]                                            # once the voice has ended the mix stops ducking it
    g = np.ones(out.shape[0])
    j0, j1 = int(t_v * SR), int((t_v + 1.5) * SR)
    g[j0:j1] = np.linspace(1.0, 0.56, j1 - j0); g[j1:] = 0.56
    out += fin * (env * g)[:, None]
    # a gentle pre-duck: 6 dB down while the narrator speaks (from 0.35 s before a line, ramps of 0.15 s), so a line's
    # first word never meets the score at full level before the mix's side-chain ducker has closed
    pre = np.ones(out.shape[0])
    for s_ in timing["segments"]:
        a_, b_ = int((s_["start"] - 0.35) * SR), int((s_["end"] + 0.05) * SR)
        pre[max(0, a_):max(0, b_)] = 10 ** (-6 / 20)
    k_ = int(0.15 * SR)
    pre = np.convolve(pre, np.ones(k_) / k_, mode="same")
    out *= pre[:, None]
    out = lowpass(out, LP)
    peak = np.abs(out).max()
    out *= 0.5 / peak                                               # -6 dBFS peak; mix_soundtrack sets the level
    pcm = (out * 32767).astype(np.int16)
    path = HERE / "audio" / "score.wav"
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True)
    lufs = [l for l in r.stderr.splitlines() if l.strip().startswith("I:")]
    spec = np.abs(np.fft.rfft(out[:, 0][::4][:2 ** 22]))
    fr = np.fft.rfftfreq(min(len(out[:, 0][::4]), 2 ** 22), 4 / SR)
    above = float((spec[fr > 4000] ** 2).sum() / (spec ** 2).sum())
    print(path, f"{DUR:.2f} s", lufs[-1].strip() if lufs else "", f"energy above 4 kHz: {above:.2e}",
          f"I chord at {t_rent:.2f} s")


if __name__ == "__main__":
    sys.exit(main())
