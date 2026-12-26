"""The film's quiet score, synthesised (no samples, nothing to license): python3 films/L029_debt_payoff/make_score.py
-> audio/score.wav (48 kHz stereo). Deterministic: re-running writes the same file.

THE PUMP ROOM's score: steady progress, a tank draining. A calm, hopeful 4/4 at 76 beats a minute (a bar = 3.16 s) in
F major. Four layers, all soft: rounded MALLET-BELL tones (marimba / celesta-like: a 10 ms rounded attack, a strong
fundamental, a weak bar overtone at 3.93x that dies fast, everything low-passed; a dotted figure through the chord on
beats 1, 2-and, 3 and sometimes 4), a warm UPRIGHT BASS pulse on beats 1 and 3 (root, then fifth: a soft thumb pluck,
low partials only), a slow STRING-LIKE PAD (band-limited, a slow swell and a slow vibrato), and a soft SHAKER on the
eighth notes (filtered noise around 1.5-3 kHz, rolled off well below 4 kHz, silent under a word). The mallets
keep no partial above 2.4 kHz, the bed goes through a 2.8 kHz low-pass, so it never competes with the voice. (Not L028's
96-bpm plucked arpeggio with felt piano, not L027's 84-bpm wooden mallet ostinato, not L026's 3/4, not L025's pulse.)
Each chapter's progression swells in after its first line starts and dies away inside the turn (the brass clank of the
cover plate is heard alone). Under the minimum trap (6A-6C, lines 77-84) it darkens: D minor (Dm | Bb | Gm | A), no
shaker, the mallets on beats 1 and 3 only, the pad lower; it brightens at the four steps (6F, lines 93-96: the shaker
back, the mallet figure doubled softly an octave up between the lines, the pad opened) and resolves on F exactly on the last word
("start"): a rolled mallet chord, the bass F, the pad held through the end screen, about 5 dB lower once the voice has
ended, fading with the picture. An 8 dB pre-duck from 0.35 s before every line, and under every word its upper band
(above about 900 Hz) steps down a further 10 dB; no new mallet tone starts in the 0.45 s before a line. mix_soundtrack.py ducks it:
    mix_soundtrack.py --project films/L029_debt_payoff --music audio/score.wav --music-db -5 --sfx-db -8 \\
        --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4

    I    Fmaj7  Am7  Bbmaj7  C            II   Dm7  Bb  F/A  C
    III  Bb  C  Am7  Dm7                  IV   Gm7  Dm7  Bbmaj7  Csus4-C
    V    F  C/E  Dm7  Bb  Gm7  Am7  Bb  C
    VI   the trap (lines 77-84)  Dm  Bb  Gm  A  ·  help (85-92)  Bb  F/A  Gm7  C  ·  the plan (93-96)  F  C/E  Dm7  Bbmaj7
    finale  Bbmaj7 (pad, the lift-off) | Gm7 | Csus4-C | F on "start" ...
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
BPM = 76.0
BEAT = 60.0 / BPM
BAR = 4 * BEAT
FMAX = 2400.0                                    # the mallets keep no partial above this
LP = 2800.0                                      # the bed's low-pass (the voice's presence band stays clear)

timing = json.loads((HERE / "audio" / "timing.json").read_text())
words = json.loads((HERE / "audio" / "words.json").read_text())["lines"]
DUR = timing["total_duration"]
seg = {s["id"]: s for s in timing["segments"]}
SPEECH = [(s_["start"] - 0.3, s_["end"] + 0.05) for s_ in timing["segments"]]
LINES = {1: (1, 16), 2: (17, 28), 3: (29, 46), 4: (47, 58), 5: (59, 76), 6: (77, 96)}
TRAP = (seg[77]["start"] - 0.6, seg[84]["end"] + 0.5)          # 6A-6C: darker
HELP = (TRAP[1], seg[92]["end"] + 0.4)                         # 6D-6E: plain
PLAN = (HELP[1], seg[96]["end"] + 0.6)                         # 6F: brighter

NOTE = {n: i for i, n in enumerate(["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"])}


def hz(name, octave):
    return 440.0 * 2 ** ((NOTE[name] + 12 * (octave + 1) - 69) / 12.0)


# chords: bass note, the fifth (beat 3), then the tones the mallets and the pad use
CH = {"F": ("F", "C", ["F", "A", "C", "F"]), "Fmaj7": ("F", "C", ["F", "A", "C", "E"]), "Am7": ("A", "E", ["A", "C", "E", "G"]),
      "Bbmaj7": ("Bb", "F", ["Bb", "D", "F", "A"]), "Bb": ("Bb", "F", ["Bb", "D", "F", "Bb"]), "C": ("C", "G", ["C", "E", "G", "C"]),
      "Csus4": ("C", "G", ["C", "F", "G", "C"]), "Dm7": ("D", "A", ["D", "F", "A", "C"]), "Dm": ("D", "A", ["D", "F", "A", "D"]),
      "F/A": ("A", "C", ["F", "A", "C", "F"]), "C/E": ("E", "G", ["C", "E", "G", "C"]), "Gm7": ("G", "D", ["G", "Bb", "D", "F"]),
      "Gm": ("G", "D", ["G", "Bb", "D", "G"]), "A": ("A", "E", ["A", "Db", "E", "A"])}
PROG = {1: ["Fmaj7", "Am7", "Bbmaj7", "C"], 2: ["Dm7", "Bb", "F/A", "C"], 3: ["Bb", "C", "Am7", "Dm7"],
        4: ["Gm7", "Dm7", "Bbmaj7", ("Csus4", "C")], 5: ["F", "C/E", "Dm7", "Bb", "Gm7", "Am7", "Bb", "C"]}
PROG_TRAP = ["Dm", "Bb", "Gm", "A"]
PROG_HELP = ["Bb", "F/A", "Gm7", "C"]
PROG_PLAN = ["F", "C/E", "Dm7", "Bbmaj7"]
# the mallets' figure: (beat position in beats, index into the chord's tones, octave step); one per bar in turn
FIGS = [[(0.0, 0, 0), (1.5, 2, 0), (2.0, 1, 0), (3.0, 3, 0)],
        [(0.0, 1, 0), (1.5, 2, 0), (2.0, 3, 0), (3.5, 2, 0)],
        [(0.0, 0, 0), (1.5, 1, 0), (2.0, 2, 0), (3.0, 1, 1)],
        [(0.0, 2, 0), (1.5, 1, 0), (2.0, 0, 1), (3.0, 2, 0)]]


def mallet(f, vel, seed, tau=None):
    """one rounded mallet-bell tone (marimba / celesta-like, soft): a strong fundamental, a weak octave, the bar's
    3.93x overtone very weak and quick, a 10 ms raised-cosine attack (no click); nothing above FMAX"""
    rng = np.random.default_rng(seed)
    tau = tau or 0.95 * (300.0 / f) ** 0.25
    n = int((tau * 5 + 0.05) * SR)
    t = np.arange(n) / SR
    out = np.sin(2 * math.pi * f * t + rng.uniform(0, 0.3)) * np.exp(-t / tau)
    if 2 * f < FMAX:
        out += 0.16 * np.sin(2 * math.pi * 2.0 * f * t) * np.exp(-t / (tau * 0.45))
    if 3.93 * f < FMAX:
        out += 0.07 * np.sin(2 * math.pi * 3.93 * f * t) * np.exp(-t / (tau * 0.18))
    att = int(0.010 * SR)
    out[:att] *= 0.5 - 0.5 * np.cos(np.linspace(0, math.pi, att))
    return out * vel


def bass(f, vel, seed, dur=1.2):
    """a warm upright-bass note (a thumb pluck): low partials 1-3 only, a 15 ms attack, a woody decay, a tiny pitch sag"""
    rng = np.random.default_rng(seed)
    n = int((dur + 0.3) * SR)
    t = np.arange(n) / SR
    sag = 1.0 + 0.006 * np.exp(-t / 0.05)
    ph = 2 * math.pi * np.cumsum(f * sag) / SR
    out = (np.sin(ph) + 0.35 * np.sin(2 * ph + 0.3) + 0.12 * np.sin(3 * ph + 0.7)) * np.exp(-t / 0.55)
    out *= np.minimum(1.0, t / 0.015) * np.clip((dur + 0.25 - t) / 0.25, 0, 1)
    out += rng.standard_normal(n) * np.exp(-t / 0.006) * 0.03
    return out * vel


def pad(freqs, dur, vel, seed, bright=0.0):
    """a slow string-like pad: per tone a band-limited saw (partials 1..6, 1/k), three slightly detuned voices, a slow
    vibrato, a 1.5 s swell in and out (bright opens the upper partials)"""
    rng = np.random.default_rng(seed)
    n = int((dur + 1.6) * SR)
    t = np.arange(n) / SR
    out = np.zeros(n)
    vib = 1.0 + 0.0025 * np.sin(2 * math.pi * 4.6 * t + rng.uniform(0, 6))
    for f in freqs:
        for d in (-0.004, 0.0, 0.0045):
            ph = 2 * math.pi * np.cumsum(f * (1 + d) * vib) / SR + rng.uniform(0, 6.28)
            for k in range(1, 7):
                if f * k > 1500:
                    break
                a = (1.0 / k) * (1.0 if k <= 2 else (0.35 + 0.65 * bright))
                out += a * np.sin(k * ph)
    env = np.minimum(1.0, t / 1.5) ** 2 * np.clip((dur + 1.5 - t) / 1.5, 0, 1)
    return out * env * vel / max(1, len(freqs) * 3 * 2)


def shaker(vel, seed):
    """a soft shaker grain: a short swish of noise band-passed around 1.5-3 kHz, nothing above about 3.6 kHz"""
    rng = np.random.default_rng(seed)
    n = int(0.09 * SR)
    t = np.arange(n) / SR
    x = rng.standard_normal(n)
    F = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1 / SR)
    F *= np.exp(-((np.log(np.maximum(f, 1) / 2100)) ** 2) / (2 * 0.35 ** 2)) * (f < 3600)
    x = np.fft.irfft(F, n)
    x /= np.abs(x).max() + 1e-9
    env = np.minimum(1.0, t / 0.012) * np.exp(-t / 0.028)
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
    for nm in CH[name][2]:
        oc = octave
        f = hz(nm, oc)
        while f <= prev * 1.01:
            oc += 1
            f = hz(nm, oc)
        out.append(f)
        prev = f
    return out


def low(name, which=0):
    nm = CH[name][which]
    return hz(nm, 1) if NOTE[nm] >= NOTE["E"] else hz(nm, 2)


def quiet_at(tt):
    return any(a_ <= tt <= b_ for a_, b_ in SPEECH)


def bar(buf, tb, name, seed, b, mode="plain", lift=0.0):
    """one bar: the bass on beats 1 and 3 (root, fifth), the pad under the bar, the mallet figure, the shaker on the
    eighths. mode: 'plain', 'dark' (the trap: no shaker, mallets on 1 and 3 only, the pad lower), 'bright' (the plan)"""
    rng = np.random.default_rng(seed)
    names = name if isinstance(name, tuple) else (name,)
    half = BAR / len(names)
    for j, nm in enumerate(names):
        t0 = tb + j * half
        add(buf, bass(low(nm, 0), 0.42, seed + 1 + j, dur=BEAT * 1.6), t0, -0.08)
        if len(names) == 1:
            add(buf, bass(low(nm, 1) * (2 if low(nm, 1) < low(nm, 0) else 1), 0.32, seed + 3, dur=BEAT * 1.6), t0 + 2 * BEAT, -0.08)
        oc = 2 if mode == "dark" else 3
        pf = [hz(x, oc) if NOTE[x] >= NOTE["F"] else hz(x, oc + 1) for x in CH[nm][2][:3]]
        pv = 0.30 if mode == "dark" else 0.26
        add(buf, pad(pf, half * 0.98, pv * (1 + 0.4 * lift), seed + 5 + j, bright=0.6 if mode == "bright" else lift), t0, 0.0)
    fig = FIGS[b % len(FIGS)]
    for k, (pos, idx, ocs) in enumerate(fig):
        if mode == "dark" and pos not in (0.0, 2.0):
            continue
        nm = names[min(len(names) - 1, int(pos * len(names) / 4))]
        tn = tones(nm, 4)
        f = tn[idx % len(tn)] * (2 ** ocs)
        while f > 1050:
            f /= 2
        v = 0.30 * (0.85 + 0.25 * rng.random()) * (1.08 if pos in (0.0, 2.0) else 0.9) * (0.85 if mode == "dark" else 1.0)
        at = tb + pos * BEAT + rng.uniform(-0.005, 0.005)
        if any(s_["start"] - 0.45 < at < s_["start"] + 0.12 for s_ in timing["segments"]):
            continue                                       # no new mallet tone just before a line's first word
        pan = 0.25 * math.sin(1.7 * k + b)
        add(buf, mallet(f, v, seed + 10 + k), at, pan)
        if (mode == "bright" or lift > 0) and f * 2 < FMAX * 0.5 and not quiet_at(at):     # (not under a word)
            add(buf, mallet(f * 2, v * (0.32 if mode == "bright" else 0.4 * lift), seed + 40 + k), at + 0.004, -pan)
    if mode != "dark":
        for e in range(8):
            tt = tb + e * BEAT / 2
            acc = 1.0 if e % 2 == 1 else 0.55
            q = 0.0 if quiet_at(tt) else 1.0                   # under a word the shaker stops (it could pass for a consonant)
            add(buf, shaker(0.045 * acc * q * (0.9 + 0.2 * rng.random()), seed + 70 + e), tt + rng.uniform(-0.004, 0.004),
                0.35 if e % 4 < 2 else -0.35)


def envelope(n, a_n, r_n):
    e = np.ones(n)
    a_n, r_n = min(a_n, n // 2), min(r_n, n // 2)
    e[:a_n] = np.sin(np.linspace(0, math.pi / 2, a_n)) ** 2
    e[n - r_n:] = np.cos(np.linspace(0, math.pi / 2, r_n)) ** 2
    return e


def section(out, t0, t1, prog_fn, seed, attack=2.6, release=2.2):
    """bars from t0 to t1; prog_fn(tb, b) -> (chord, mode)"""
    tmp = np.zeros_like(out)
    b = 0
    while t0 + b * BAR < t1:
        tb = t0 + b * BAR
        nm, mode = prog_fn(tb, b)
        bar(tmp, tb, nm, seed + 31 * b, b, mode=mode)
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
        if ch < 6:
            prog = PROG[ch]
            section(out, t0, t1, lambda tb, b_, p=prog: (p[b_ % len(p)], "plain"), seed=100 * ch)
        else:
            def vi(tb, b_):
                if tb < TRAP[1] - BAR * 0.5:
                    return PROG_TRAP[b_ % 4], "dark"
                if tb < PLAN[0] - BAR * 0.5:
                    return PROG_HELP[b_ % 4], "plain"
                return PROG_PLAN[b_ % 4], "bright"
            section(out, t0, t1, vi, seed=600)
    # the finale: a bar grid anchored so the F chord lands on the last word ("start", the last word of line 98)
    t_start = word_t(98, len(words["98"]) - 1)
    fin = np.zeros_like(out)
    plan = [("Bbmaj7", 0.3, True), ("Gm7", 0.35, False), (("Csus4", "C"), 0.5, False)]
    t_first = t_start - len(plan) * BAR
    for k, (nm, lift, pad_only) in enumerate(plan):
        tb = t_first + k * BAR
        if pad_only:                                                    # under the lift-off: the pad opens, the bass once
            add(fin, pad([hz(x, 3) for x in CH[nm][2][:3]], BAR, 0.36, 900, bright=lift), tb, 0.0)
            add(fin, bass(low(nm), 0.36, 901, dur=BEAT * 2.5), tb + BAR * 0.5, -0.08)
        else:
            bar(fin, tb, nm, 900 + 31 * k, k, mode="plain", lift=lift)
    # the F chord on "start": a rolled mallet chord, the bass F, the pad held through the end screen
    tg = t_start
    add(fin, bass(hz("F", 1), 0.46, 990, dur=3.6), tg, -0.08)
    add(fin, pad([hz("F", 3), hz("A", 3), hz("C", 4), hz("F", 4)], DUR - tg - 1.4, 0.40, 991, bright=0.3), tg, 0.0)
    for k, f in enumerate([hz("F", 4), hz("A", 4), hz("C", 5), hz("F", 5)]):
        add(fin, mallet(f if f < 1050 else f / 2, 0.30 - 0.03 * k, 993 + k, tau=1.4), tg + 0.07 * k, 0.18 * (k - 1.5) / 1.5)
    for k, f in enumerate([hz("C", 5), hz("A", 4), hz("F", 4)]):                 # a last quiet echo, a bar on
        add(fin, mallet(f if f < 1050 else f / 2, 0.13, 998 + k, tau=1.3), tg + BAR + 0.10 * k, -0.15)
    i0 = max(0, int((t_first - 0.6) * SR))
    env = np.zeros(out.shape[0]); env[i0:] = 1.0
    ramp_n = int(1.8 * SR)
    env[i0:i0 + ramp_n] = np.sin(np.linspace(0, math.pi / 2, ramp_n)) ** 2
    t_v = seg[98]["end"]                                             # once the voice has ended the mix stops ducking it
    g = np.ones(out.shape[0])
    j0, j1 = int(t_v * SR), int((t_v + 1.5) * SR)
    g[j0:j1] = np.linspace(1.0, 0.56, j1 - j0); g[j1:] = 0.56
    k0 = int((DUR - 2.2) * SR)                                       # fading with the picture
    g[k0:] *= np.cos(np.linspace(0, math.pi / 2, len(g) - k0)) ** 2
    out += fin * (env * g)[:, None]
    # a gentle pre-duck: 8 dB down while the narrator speaks (from 0.35 s before a line, ramps of 0.15 s)
    pre = np.ones(out.shape[0])
    for s_ in timing["segments"]:
        a_, b_ = int((s_["start"] - 0.35) * SR), int((s_["end"] + 0.05) * SR)
        pre[max(0, a_):max(0, b_)] = 10 ** (-8 / 20)
    k_ = int(0.15 * SR)
    pre = np.convolve(pre, np.ones(k_) / k_, mode="same")
    out *= pre[:, None]
    # under every word the bed's upper band (above about 900 Hz) steps down a further 10 dB
    gate = np.ones(out.shape[0])
    for s_ in timing["segments"]:
        a_, b_ = int((s_["start"] - 0.3) * SR), int((s_["end"] + 0.1) * SR)
        gate[max(0, a_):max(0, b_)] = 10 ** (-10 / 20)
    k_ = int(0.12 * SR)
    gate = np.convolve(gate, np.ones(k_) / k_, mode="same")
    lo = lowpass(out, 900.0)
    out = lo + (out - lo) * gate[:, None]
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
          f"F chord at {t_start:.2f} s", f"trap {TRAP[0]:.1f}-{TRAP[1]:.1f} s, plan {PLAN[0]:.1f}-{PLAN[1]:.1f} s")


if __name__ == "__main__":
    sys.exit(main())
