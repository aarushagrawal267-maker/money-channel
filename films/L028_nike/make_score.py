"""The film's quiet score, synthesised (no samples, nothing to license): python3 films/L028_nike/make_score.py
-> audio/score.wav (48 kHz stereo). Deterministic: re-running writes the same file.

A workshop at dawn, a runner's even stride: a steady running-pace 4/4 at 96 beats a minute (a bar = 2.5 s) in D major.
Four layers, all soft: a PLUCKED arpeggio (nylon-string / harp-like: a bright-ish attack whose upper partials die fast,
eighth notes through the chord, a rest here and there, the bass string on beat 1), warm FELT-PIANO chords every two bars
(a muffled hammer, three slightly detuned strings, a long decay), a low PAD under each bar, and a soft BRUSHED tick on
beats 2 and 4 (filtered noise, rolled off well below 4 kHz). The strings keep no partial above 2.2 kHz, the brushes sit
under 2.6 kHz (and all but stop under a word), and the whole bed goes through a 2.8 kHz low-pass, so it never competes with the voice's consonants. Each chapter's
progression swells in after its first line starts and dies away inside the turn (the brass die is heard alone). Under the
1984 slump (card 5D, lines 62-63) it thins out: the brushes stop, the arpeggio plays only on the beats, the piano rests.
The finale lifts a little (the pad opens under the lift-off, the arpeggio doubles an octave up) over Gmaj7 | G | Em7 |
Asus4-A and resolves on D exactly on the last word ("trap"): a rolled pluck chord, a felt-piano D chord and the pad held
through the end screen, about 5 dB lower once the voice has ended, fading with the picture. An 8 dB pre-duck from 0.35 s
before every line as well, and under every word its upper band (above about 900 Hz) steps down a further 10 dB. mix_soundtrack.py ducks it:
    mix_soundtrack.py --project films/L028_nike --music audio/score.wav --music-db -5 --sfx-db -8 \\
        --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4

    I    D  Bm7  Gmaj7  Asus4-A          II   Bm7  G  D/F#  A
    III  G  A  F#m7  Bm7                 IV   Em7  Bm7  Gmaj7  Asus4-A
    V    D  A/C#  Bm7  G  Em7  F#m7  G  A                (the slump: Bm7  Em7, thinned)
    VI   Bm7  G  D  A  Em7  G  Asus4-A  A                finale  Gmaj7 | G | Em7 | Asus4-A | D (on "trap") ...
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
BPM = 96.0
BEAT = 60.0 / BPM
BAR = 4 * BEAT
FMAX = 3600.0                                    # no partial above this
FPLUCK = 2200.0                                  # the plucked and felt strings keep no partial above this
LP = 2800.0                                      # the bed's low-pass (the voice's presence band stays clear)
SPEECH = [(s_["start"] - 0.3, s_["end"] + 0.05) for s_ in json.loads((HERE / "audio" / "timing.json").read_text())["segments"]]

timing = json.loads((HERE / "audio" / "timing.json").read_text())
words = json.loads((HERE / "audio" / "words.json").read_text())["lines"]
DUR = timing["total_duration"]
seg = {s["id"]: s for s in timing["segments"]}
LINES = {1: (1, 18), 2: (19, 29), 3: (30, 41), 4: (42, 54), 5: (55, 69), 6: (70, 91)}
SLUMP = (seg[62]["start"] - 0.6, seg[63]["end"] + 0.4)

NOTE = {n: i for i, n in enumerate(["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"])}


def hz(name, octave):
    return 440.0 * 2 ** ((NOTE[name] + 12 * (octave + 1) - 69) / 12.0)


# chords: bass note, then the tones the arpeggio, the piano and the pad use
CH = {"D": ("D", ["D", "Gb", "A", "D"]), "Bm7": ("B", ["B", "D", "Gb", "A"]), "Gmaj7": ("G", ["G", "B", "D", "Gb"]),
      "G": ("G", ["G", "B", "D", "G"]), "Asus4": ("A", ["A", "D", "E", "A"]), "A": ("A", ["A", "Db", "E", "A"]),
      "D/F#": ("Gb", ["D", "Gb", "A", "D"]), "F#m7": ("Gb", ["Gb", "A", "Db", "E"]), "Em7": ("E", ["E", "G", "B", "D"]),
      "A/C#": ("Db", ["A", "Db", "E", "A"])}
PROG = {1: ["D", "Bm7", "Gmaj7", ("Asus4", "A")], 2: ["Bm7", "G", "D/F#", "A"], 3: ["G", "A", "F#m7", "Bm7"],
        4: ["Em7", "Bm7", "Gmaj7", ("Asus4", "A")], 5: ["D", "A/C#", "Bm7", "G", "Em7", "F#m7", "G", "A"],
        6: ["Bm7", "G", "D", "A", "Em7", "G", ("Asus4", "A"), "A"]}
SLUMP_PROG = ["Bm7", "Em7"]
# the arpeggio's eighth-note figures (index into the chord's tones, octave step; None = rest), one per bar in turn
FIGS = [[(0, 0), (1, 0), (2, 0), (3, 0), (2, 0), (1, 0), None, (2, 0)],
        [(0, 0), (2, 0), (1, 0), (3, 0), None, (2, 0), (1, 1), (2, 0)],
        [(0, 0), (1, 0), (2, 0), (1, 1), (3, 0), None, (2, 0), (1, 0)],
        [(0, 0), (2, 0), (3, 0), (2, 0), (1, 1), (2, 0), None, (3, 0)]]


def pluck(f, vel, seed, tau=None):
    """one plucked string (nylon / harp-like): harmonics 1..n with amplitudes falling ~1/k^1.3, upper ones dying much
    faster, a slight inharmonic stretch, a soft 3 ms attack and a tiny finger noise; nothing above FMAX"""
    rng = np.random.default_rng(seed)
    tau = tau or 1.1 * (220.0 / f) ** 0.35
    n = int((tau * 5 + 0.05) * SR)
    t = np.arange(n) / SR
    out = np.zeros(n)
    for k in range(1, 9):
        fk = f * k * (1 + 0.0006 * k * k)
        if fk > FPLUCK:
            break
        a = (1.0 / k ** 1.3) * (0.9 if k == 2 else 1.0)
        out += a * np.sin(2 * math.pi * fk * t + rng.uniform(0, 0.4)) * np.exp(-t * (1 / tau + 1.6 * (k - 1)))
    out *= np.minimum(1.0, t / 0.003)
    nz = rng.standard_normal(int(0.012 * SR)) * np.exp(-np.arange(int(0.012 * SR)) / (0.002 * SR))
    out[:len(nz)] += np.convolve(nz, np.ones(16) / 16, mode="same") * 0.05
    return out * vel


def felt(freqs, vel, seed, dur=3.4):
    """a warm felt-piano chord: per note three slightly detuned strings with stretched partials, a muffled hammer (upper
    partials weak), a soft 8 ms attack and a long decay; the notes rolled a few ms apart"""
    rng = np.random.default_rng(seed)
    n = int((dur + 0.4) * SR)
    t = np.arange(n) / SR
    out = np.zeros(n)
    for j, f in enumerate(freqs):
        d0 = int(j * 0.012 * SR)
        tt = t[: n - d0]
        x = np.zeros(n - d0)
        for det in (-0.0012, 0.0, 0.0014):
            for k, a in ((1, 1.0), (2, 0.34), (3, 0.12), (4, 0.05)):
                fk = f * k * (1 + 0.0004 * k * k) * (1 + det)
                if fk < FPLUCK:
                    x += a * np.sin(2 * math.pi * fk * tt + rng.uniform(0, 6.28)) * np.exp(-tt * (0.55 + 0.7 * (k - 1)))
        x *= np.minimum(1.0, tt / 0.008) * np.clip((dur + 0.35 - tt) / 0.35, 0, 1)
        out[d0:] += x
    return out * vel / (3 * max(1, len(freqs)))


def pad(freqs, dur, vel, seed, bright=0.0):
    """a low warm pad: each tone as three slightly detuned soft partials, a slow swell in and out (bright opens it)"""
    rng = np.random.default_rng(seed)
    n = int((dur + 1.4) * SR)
    t = np.arange(n) / SR
    out = np.zeros(n)
    for f in freqs:
        for d in (-0.003, 0.0, 0.0037):
            for k, a in ((1, 1.0), (2, 0.18 + 0.2 * bright), (3, 0.05 + 0.08 * bright)):
                fk = f * k * (1 + d)
                if fk < 1600:
                    out += a * np.sin(2 * math.pi * fk * t + rng.uniform(0, 6.28))
    env = np.minimum(1.0, t / 1.2) * np.clip((dur + 1.2 - t) / 1.2, 0, 1)
    return out * env * vel / max(1, len(freqs) * 3)


def brush(vel, seed):
    """a soft brushed tick: a short swish of filtered noise (about 600-2400 Hz), rolled off well below 4 kHz"""
    rng = np.random.default_rng(seed)
    n = int(0.16 * SR)
    t = np.arange(n) / SR
    x = rng.standard_normal(n)
    F = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1 / SR)
    F *= np.exp(-((np.log(np.maximum(f, 1) / 1100)) ** 2) / (2 * 0.45 ** 2)) * (f < 2600)
    x = np.fft.irfft(F, n)
    x /= np.abs(x).max() + 1e-9
    env = np.minimum(1.0, t / 0.006) * np.exp(-t / 0.045)
    return x * env * vel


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
    """the chord's tones as frequencies rising from the given octave"""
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


def bar(buf, tb, name, seed, b, lift=0.0, thin=False, piano=True, pluck_v=0.30, pad_v=0.26):
    """one bar of the bench at dawn: the bass string on beat 1, the pad under the bar, the plucked eighth-note figure,
    a felt-piano chord on the first bar of each pair, brushes on 2 and 4"""
    rng = np.random.default_rng(seed)
    names = name if isinstance(name, tuple) else (name,)
    half = BAR / len(names)
    for j, nm in enumerate(names):
        t0 = tb + j * half
        root = CH[nm][0]
        f_b = hz(root, 2) if NOTE[root] >= NOTE["E"] else hz(root, 3)
        if j == 0:
            add(buf, pluck(f_b, 0.36 if not thin else 0.26, seed + 1, tau=1.6), t0, -0.12)
        pf = [hz(x, 3) for x in CH[nm][1][:3]]
        add(buf, pad(pf, half * 0.98, pad_v * (1 + 0.5 * lift), seed + 2 + j, bright=lift), t0, 0.0)
    if piano and not thin and b % 2 == 0:
        pf = tones(names[0], 3)[:4]
        add(buf, felt(pf, 0.34 * (1 + 0.2 * lift), seed + 5), tb + 0.01, 0.08)
    fig = FIGS[b % len(FIGS)]
    for k, step in enumerate(fig):
        if step is None or (thin and k % 2 == 1):
            continue
        nm = names[min(len(names) - 1, int(k * len(names) / 8))]
        tn = tones(nm, 4)
        idx, oc = step
        f = tn[idx % len(tn)] * (2 ** oc)
        if f > FMAX * 0.5:
            f /= 2
        v = pluck_v * (0.82 + 0.3 * rng.random()) * (1.1 if k in (0, 4) else 0.9) * (0.8 if thin else 1.0)
        at = tb + k * BEAT / 2 + rng.uniform(-0.006, 0.006)
        pan = 0.22 * math.sin(1.3 * k + b)
        add(buf, pluck(f, v, seed + 10 + k), at, pan)
        if lift > 0 and f * 2 < FMAX * 0.5:
            add(buf, pluck(f * 2, v * 0.4 * lift, seed + 40 + k), at + 0.005, -pan)
    if not thin:
        for beat in (1, 3):
            tt = tb + beat * BEAT
            quiet = 0.3 if any(a_ <= tt <= b_ for a_, b_ in SPEECH) else 1.0      # under a word the brush all but stops
            add(buf, brush(0.05 * quiet * (0.9 + 0.2 * rng.random()), seed + 70 + beat), tt + rng.uniform(-0.004, 0.004),
                0.3 if beat == 1 else -0.3)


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
        tb = t0 + b * BAR
        thin = SLUMP[0] - BAR * 0.5 < tb < SLUMP[1]
        nm = SLUMP_PROG[b % 2] if thin else prog[b % len(prog)]
        bar(tmp, tb, nm, seed + 31 * b, b, thin=thin)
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
    # the finale: a bar grid anchored so the I chord (D) lands on the last word ("trap", the last word of line 93)
    t_trap = word_t(93, len(words["93"]) - 1)
    fin = np.zeros_like(out)
    plan = [("Gmaj7", 0.25, True), ("G", 0.35, False), ("Em7", 0.45, False), (("Asus4", "A"), 0.6, False)]
    t_start = t_trap - len(plan) * BAR
    for k, (nm, lift, pad_only) in enumerate(plan):
        tb = t_start + k * BAR
        if pad_only:                                                    # under the lift-off: the pad opens, nothing else
            add(fin, pad([hz(x, 3) for x in CH[nm][1][:3]], BAR, 0.34, 900, bright=lift), tb, 0.0)
            add(fin, pluck(hz(CH[nm][0], 2), 0.3, 901, tau=1.8), tb + BAR * 0.5, -0.12)
        else:
            bar(fin, tb, nm, 900 + 31 * k, k, lift=lift, pluck_v=0.30, pad_v=0.30 + 0.02 * k)
    # the I chord on "trap": a rolled pluck chord, a felt-piano D chord, the pad and the bass held through the end screen
    tg = t_trap
    add(fin, pluck(hz("D", 3), 0.42, 990, tau=2.6), tg, -0.1)
    add(fin, pad([hz("D", 3), hz("Gb", 3), hz("A", 3), hz("D", 4)], DUR - tg - 1.4, 0.40, 991, bright=0.3), tg, 0.0)
    add(fin, felt(tones("D", 3)[:4], 0.40, 992, dur=5.0), tg + 0.02, 0.06)
    for k, f in enumerate([hz("D", 4), hz("Gb", 4), hz("A", 4), hz("D", 5), hz("Gb", 5)]):
        add(fin, pluck(f, 0.32 - 0.03 * k, 993 + k, tau=1.6), tg + 0.06 * k, 0.18 * (k - 2) / 2)
    for k, f in enumerate([hz("A", 4), hz("Gb", 4), hz("D", 4)]):                 # a last quiet echo, two bars on
        add(fin, pluck(f, 0.15, 998 + k, tau=1.6), tg + 2 * BAR + 0.08 * k, -0.15)
    i0 = max(0, int((t_start - 0.6) * SR))
    env = np.zeros(out.shape[0]); env[i0:] = 1.0
    ramp_n = int(1.8 * SR)
    env[i0:i0 + ramp_n] = np.sin(np.linspace(0, math.pi / 2, ramp_n)) ** 2
    t_v = seg[93]["end"]                                             # once the voice has ended the mix stops ducking it
    g = np.ones(out.shape[0])
    j0, j1 = int(t_v * SR), int((t_v + 1.5) * SR)
    g[j0:j1] = np.linspace(1.0, 0.56, j1 - j0); g[j1:] = 0.56
    k0 = int((DUR - 2.2) * SR)                                       # fading with the picture
    g[k0:] *= np.cos(np.linspace(0, math.pi / 2, len(g) - k0)) ** 2
    out += fin * (env * g)[:, None]
    # a gentle pre-duck: 8 dB down while the narrator speaks (from 0.35 s before a line, ramps of 0.15 s), so a line's
    # first word never meets the score at full level before the mix's side-chain ducker has closed
    pre = np.ones(out.shape[0])
    for s_ in timing["segments"]:
        a_, b_ = int((s_["start"] - 0.35) * SR), int((s_["end"] + 0.05) * SR)
        pre[max(0, a_):max(0, b_)] = 10 ** (-8 / 20)
    k_ = int(0.15 * SR)
    pre = np.convolve(pre, np.ones(k_) / k_, mode="same")
    out *= pre[:, None]
    # and under every word the bed's upper band (above about 900 Hz, where the voice's intelligibility lives) steps down a
    # further 10 dB: the plucks and the piano keep their warm low notes, their brighter partials come back in the gaps
    gate = np.ones(out.shape[0])
    for s_ in timing["segments"]:
        a_, b_ = int((s_["start"] - 0.3) * SR), int((s_["end"] + 0.1) * SR)
        gate[max(0, a_):max(0, b_)] = 10 ** (-10 / 20)
    k_ = int(0.12 * SR)
    gate = np.convolve(gate, np.ones(k_) / k_, mode="same")
    low = lowpass(out, 900.0)
    out = low + (out - low) * gate[:, None]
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
          f"D chord at {t_trap:.2f} s", f"slump {SLUMP[0]:.1f}-{SLUMP[1]:.1f} s")


if __name__ == "__main__":
    sys.exit(main())
