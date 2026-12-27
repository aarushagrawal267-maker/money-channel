"""The film's quiet score, synthesised (no samples, nothing to license): python3 films/L030_upi/make_score.py
-> audio/score.wav (48 kHz stereo). Deterministic: re-running writes the same file.

THE EXCHANGE's score: a 1970s room after hours, a warm ELECTRIC PIANO. Slow chords in 6/8 at 63 dotted quarters a minute
(a bar = 1.905 s) in E-flat. Three layers, all soft and low-passed: a soft, rounded tine piano (a gentle FM tone: a
little bark at the attack that dies in a tenth of a second, a round sustain, a slow 'suitcase' tremolo that sways a
little between the speakers; nothing above about 2.4 kHz), a ROUND SINE BASS on the downbeats (a touch of second harmonic
so phone speakers carry it), and a soft BRUSHED SWISH (noise rolled off well below 4 kHz: a long swish across beat one, a
light tap on beat two; silent under a word); a faint tape-like warmth (a gentle saturation and a slow wow on the piano's
pitch). Not L029's 76-bpm F-major mallet bells with upright bass and shaker, not L028's 96-bpm plucked arpeggio with felt
piano, not L027's 84-bpm wooden mallet ostinato, not L026's homely 3/4, not L025's circuit pulse.
Each chapter's progression swells in after its first line starts and dies away inside the turn (the drop shutter's clack
is heard alone). Under chapter VI's cracks (6A-6D, lines 83-95) it darkens: C minor (Cm9 | Abmaj7 | Fm9 | G7sus4), the
piano an octave lower on beat one only, no brush; on 6A's "disrupted" it drops to silence for the half second the board is
dark and comes back over a second; it opens at the three lessons (lines 96-100: Abmaj9 | Eb/G | Fm9 | Bbsus4-Bb, the brush
back, a soft high figure between the lines) and resolves on E-flat exactly on the last word ("run"): a rolled Ebmaj9, the
bass Eb, held through the end screen, about 5 dB lower once the voice ends, fading with the picture. An 8 dB pre-duck from
0.35 s before every line; under every word the band above about 900 Hz steps down a further 10 dB; no new piano onset in
the 0.45 s before a line or on a spelled acronym, and under a spelled acronym (and the half second before it) the whole bed is 15 dB lower still. mix_soundtrack.py ducks it:
    mix_soundtrack.py --project films/L030_upi --music audio/score.wav --music-db -5 --sfx-db -8 \\
        --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4

    I    Ebmaj9  Cm9  Abmaj9  Bb7sus4           II   Abmaj7  Bb6  Gm7  Cm9
    III  Fm9  Bb7sus4  Ebmaj7  Abmaj7           IV   Ebmaj9  Bb/D  Cm9  Abmaj9  Fm9  Gm7  Abmaj7  Bb7sus4
    V    Abmaj7  Gm7  Fm9  Bb7sus4
    VI   the cracks (83-95)  Cm9  Abmaj7  Fm9  G7sus4  ·  the lessons (96-100)  Abmaj9  Eb/G  Fm9  Bbsus4-Bb
    finale  Abmaj9 (the lift-off) | Fm9 | Bbsus4-Bb | Ebmaj9 on "run" ...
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
BPM = 63.0                                       # dotted quarters a minute
BEAT = 60.0 / BPM                                # a dotted quarter
EIGHTH = BEAT / 3
BAR = 2 * BEAT                                   # 6/8
FMAX = 2400.0
LP = 2800.0

timing = json.loads((HERE / "audio" / "timing.json").read_text())
words = json.loads((HERE / "audio" / "words.json").read_text())["lines"]
DUR = timing["total_duration"]
seg = {s_["id"]: s_ for s_ in timing["segments"]}
SPEECH = [(s_["start"] - 0.3, s_["end"] + 0.05) for s_ in timing["segments"]]
LINES = {1: (1, 17), 2: (18, 35), 3: (36, 48), 4: (49, 67), 5: (68, 82), 6: (83, 100)}
CRACKS = (seg[83]["start"] - 0.6, seg[95]["end"] + 0.5)          # 6A-6D: darker
LESSONS = (CRACKS[1], seg[100]["end"] + 0.6)                     # 6E-6F: opens up
_tok83 = seg[83]["vo"].split()
DIP = words["83"][_tok83.index("disrupted")][0] + 0.04            # 6A: the board dark for half a second
DIP = (DIP, DIP + 0.52)

NOTE = {n: i for i, n in enumerate(["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"])}


def hz(name, octave):
    return 440.0 * 2 ** ((NOTE[name] + 12 * (octave + 1) - 69) / 12.0)


# chords: the bass root, then the piano's voicing (rising from the given octave)
CH = {"Ebmaj9": ("Eb", ["Eb", "G", "Bb", "D", "F"]), "Ebmaj7": ("Eb", ["Eb", "G", "Bb", "D"]),
      "Cm9": ("C", ["C", "Eb", "G", "Bb", "D"]), "Abmaj9": ("Ab", ["Ab", "C", "Eb", "G", "Bb"]),
      "Abmaj7": ("Ab", ["Ab", "C", "Eb", "G"]), "Bb7sus4": ("Bb", ["Bb", "Eb", "F", "Ab"]),
      "Bb6": ("Bb", ["Bb", "D", "F", "G"]), "Gm7": ("G", ["G", "Bb", "D", "F"]), "Fm9": ("F", ["F", "Ab", "C", "Eb", "G"]),
      "Bb/D": ("D", ["Bb", "D", "F", "Ab"]), "G7sus4": ("G", ["G", "C", "D", "F"]), "Eb/G": ("G", ["Eb", "G", "Bb", "D"]),
      "Bbsus4": ("Bb", ["Bb", "Eb", "F", "Bb"]), "Bb": ("Bb", ["Bb", "D", "F", "Bb"])}
PROG = {1: ["Ebmaj9", "Cm9", "Abmaj9", "Bb7sus4"], 2: ["Abmaj7", "Bb6", "Gm7", "Cm9"], 3: ["Fm9", "Bb7sus4", "Ebmaj7", "Abmaj7"],
        4: ["Ebmaj9", "Bb/D", "Cm9", "Abmaj9", "Fm9", "Gm7", "Abmaj7", "Bb7sus4"], 5: ["Abmaj7", "Gm7", "Fm9", "Bb7sus4"]}
PROG_CRACKS = ["Cm9", "Abmaj7", "Fm9", "G7sus4"]
PROG_LESSONS = ["Abmaj9", "Eb/G", "Fm9", ("Bbsus4", "Bb")]


def epiano(f, vel, seed, dur=None):
    """one soft electric-piano note: a gentle FM tine (index decaying from a small bark to a round sustain), a slow
    'suitcase' tremolo and a tape-like wow on the pitch; low partials only"""
    rng = np.random.default_rng(seed)
    tau = 1.5 * (220.0 / f) ** 0.3
    L = dur if dur is not None else tau * 4
    n = int((L + 0.4) * SR)
    t = np.arange(n) / SR
    wow = 1.0 + 0.0022 * np.sin(2 * math.pi * 0.55 * t + rng.uniform(0, 6))
    ph = 2 * math.pi * np.cumsum(f * wow) / SR
    idx = 1.1 * np.exp(-t / 0.09) + 0.28
    x = np.sin(ph + idx * np.sin(ph + rng.uniform(0, 0.4)))
    if 2 * f < FMAX:
        x += 0.18 * np.sin(2 * ph) * np.exp(-t / (tau * 0.5))
    env = np.minimum(1.0, t / 0.006) * np.exp(-t / tau)
    if dur is not None:
        env *= np.clip((L + 0.35 - t) / 0.35, 0, 1)
    return x * env * vel


def bass(f, vel, seed, dur=1.6):
    """a round sine bass note on a downbeat: a sine with a touch of second harmonic, a soft 20 ms attack"""
    n = int((dur + 0.3) * SR)
    t = np.arange(n) / SR
    ph = 2 * math.pi * f * t
    x = (np.sin(ph) + 0.12 * np.sin(2 * ph + 0.4)) * np.exp(-t / 0.9)
    x *= np.minimum(1.0, t / 0.02) * np.clip((dur + 0.25 - t) / 0.25, 0, 1)
    return x * vel


def brush(vel, seed, dur=0.5, tap=False):
    """a soft brushed swish (or a light tap): noise band-passed about 250-2400 Hz, nothing above about 3.5 kHz"""
    rng = np.random.default_rng(seed)
    d = 0.09 if tap else dur
    n = int(d * SR)
    t = np.arange(n) / SR
    x = rng.standard_normal(n)
    F = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1 / SR)
    F *= np.exp(-((np.log(np.maximum(f, 1) / 1100)) ** 2) / (2 * 0.55 ** 2)) * (f < 3400) * (f > 180)
    x = np.fft.irfft(F, n)
    x /= np.abs(x).max() + 1e-9
    if tap:
        env = np.minimum(1.0, t / 0.008) * np.exp(-t / 0.03)
    else:
        env = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.5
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


def voicing(name, octave):
    out, prev = [], 0.0
    for nm in CH[name][1]:
        oc = octave
        f = hz(nm, oc)
        while f <= prev * 1.01:
            oc += 1
            f = hz(nm, oc)
        out.append(f)
        prev = f
    return [f for f in out if f < 1100]


def low(name):
    nm = CH[name][0]
    return hz(nm, 1) if NOTE[nm] >= NOTE["E"] else hz(nm, 2)


def quiet_at(tt):
    return any(a_ <= tt <= b_ for a_, b_ in SPEECH)


# the spelled acronyms (U-P-I, N-P-C-I ...): no new piano onset on one (a chord's attack blurred line 16's "N" into "and")
ACRO = [(w_[0], w_[1]) for i_, s_ in seg.items() for tk, w_ in zip(s_["vo"].split(), words[str(i_)])
        if len(tk.strip(".,:;?!").split("-")) > 2 and all(len(p_) == 1 for p_ in tk.strip(".,:;?!").split("-"))]


def near_line(at):
    return any(s_["start"] - 0.45 < at < s_["start"] + 0.12 for s_ in timing["segments"]) or \
        any(a_ - 0.2 < at < b_ + 0.05 for a_, b_ in ACRO)


def bar(buf, tb, name, seed, b, mode="plain"):
    """one 6/8 bar: the bass on beat one, a rolled chord on beat one, its top two notes again on beat two (not 'dark'),
    the brush (not 'dark', silent under words), a soft high figure between the lines ('bright')"""
    rng = np.random.default_rng(seed)
    names = name if isinstance(name, tuple) else (name,)
    half = BAR / len(names)
    for j, nm in enumerate(names):
        t0 = tb + j * half
        add(buf, bass(low(nm), 0.40 if mode != "dark" else 0.34, seed + 1 + j, dur=half * 0.95), t0, -0.05)
        oc = 3 if (mode == "dark" or CH[nm][1][0] not in ("C", "D", "Eb", "E")) else 4    # warm: about Ab3 .. Bb4
        vs = voicing(nm, oc)
        if not near_line(t0):
            for k, f in enumerate(vs):
                v = (0.24 if mode != "dark" else 0.22) * (0.9 + 0.2 * rng.random()) * (1.0 - 0.07 * k)
                add(buf, epiano(f, v, seed + 10 + 7 * j + k), t0 + 0.016 * k + rng.uniform(-0.003, 0.003),
                    0.3 * math.sin(1.3 * k + b))
        if mode != "dark" and len(names) == 1:
            t2 = t0 + BEAT
            if not near_line(t2):
                for k, f in enumerate(vs[-2:]):
                    add(buf, epiano(f, 0.13 * (0.9 + 0.2 * rng.random()), seed + 40 + k), t2 + 0.012 * k, -0.2 + 0.4 * k)
    if mode == "bright":
        vs = voicing(names[0], 4)
        for e_, k in ((2, 0), (5, 1)):
            at = tb + e_ * EIGHTH
            if not quiet_at(at) and not near_line(at):
                f = vs[(b + k) % len(vs)] * 2
                while f > 1050:
                    f /= 2
                add(buf, epiano(f, 0.10, seed + 60 + k), at, 0.35 * (1 if k else -1))
    if mode != "dark":
        for e_, kind in ((0, "swish"), (3, "tap"), (4, "swish")):
            at = tb + e_ * EIGHTH
            q = 0.0 if quiet_at(at) else 1.0
            if q == 0.0:
                continue
            add(buf, brush(0.05 if kind == "swish" else 0.035, seed + 70 + e_, dur=EIGHTH * 1.8, tap=(kind == "tap")),
                at + rng.uniform(-0.004, 0.004), 0.3 if e_ else -0.3)


def envelope(n, a_n, r_n):
    e = np.ones(n)
    a_n, r_n = min(a_n, n // 2), min(r_n, n // 2)
    e[:a_n] = np.sin(np.linspace(0, math.pi / 2, a_n)) ** 2
    e[n - r_n:] = np.cos(np.linspace(0, math.pi / 2, r_n)) ** 2
    return e


def section(out, t0, t1, prog_fn, seed, attack=2.6, release=2.2):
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


def main():
    out = np.zeros((int(DUR * SR) + 1, 2))
    for ch, (a, b) in LINES.items():
        t0 = max(0.0, seg[a]["start"] - 0.3) if ch > 1 else 0.0
        t1 = seg[b]["end"] + 1.3 if ch < 6 else seg[b]["end"] + 0.6
        if ch < 6:
            prog = PROG[ch]
            section(out, t0, t1, lambda tb, b_, p=prog: (p[b_ % len(p)], "plain"), seed=100 * ch,
                    attack=(1.2 if ch == 1 else 2.6))
        else:
            def vi(tb, b_):
                if tb < CRACKS[1] - BAR * 0.5:
                    return PROG_CRACKS[b_ % 4], "dark"
                return PROG_LESSONS[b_ % 4], "bright"
            section(out, t0, t1, vi, seed=600)
    # the finale: a bar grid anchored so the Eb chord lands on the last word ("run")
    t_run = words["102"][-1][0]
    fin = np.zeros_like(out)
    plan = [("Abmaj9", "pad"), ("Fm9", "plain"), (("Bbsus4", "Bb"), "plain")]
    t_first = t_run - len(plan) * BAR
    for k, (nm, mode) in enumerate(plan):
        tb = t_first + k * BAR
        if mode == "pad":                                              # under the lift-off: one long rolled chord, the bass once
            for j, f in enumerate(voicing(nm, 3)):
                add(fin, epiano(f, 0.20 - 0.02 * j, 900 + j, dur=BAR * 1.1), tb + 0.05 * j, 0.25 * (j - 2) / 2)
            add(fin, bass(low(nm), 0.34, 901, dur=BAR), tb, -0.05)
        else:
            bar(fin, tb, nm, 900 + 31 * k, k, mode="plain")
    # Ebmaj9 on "run": a rolled chord, the bass Eb, held through the end screen
    tg = t_run
    add(fin, bass(hz("Eb", 2), 0.44, 990, dur=4.0), tg, -0.05)
    for k, f in enumerate(voicing("Ebmaj9", 3) + [hz("G", 5) if hz("G", 5) < 1100 else hz("G", 4)]):
        add(fin, epiano(f, 0.24 - 0.025 * k, 993 + k, dur=DUR - tg - 1.0), tg + 0.03 * k, 0.2 * (k - 2) / 2)
    for k, f in enumerate([hz("Bb", 4), hz("G", 4), hz("Eb", 4)]):                # a last quiet echo, a bar on
        add(fin, epiano(f, 0.10, 998 + k, dur=3.0), tg + BAR + 0.12 * k, -0.15)
    i0 = max(0, int((t_first - 0.6) * SR))
    env = np.zeros(out.shape[0]); env[i0:] = 1.0
    ramp_n = int(1.8 * SR)
    env[i0:i0 + ramp_n] = np.sin(np.linspace(0, math.pi / 2, ramp_n)) ** 2
    t_v = seg[102]["end"]
    g = np.ones(out.shape[0])
    j0, j1 = int(t_v * SR), int((t_v + 1.5) * SR)
    g[j0:j1] = np.linspace(1.0, 0.56, j1 - j0); g[j1:] = 0.56
    k0 = int((DUR - 2.2) * SR)
    g[k0:] *= np.cos(np.linspace(0, math.pi / 2, len(g) - k0)) ** 2
    out += fin * (env * g)[:, None]
    # 6A: "disrupted": the board dark for half a second, the score silent with it, back over a second
    dg = np.ones(out.shape[0])
    a_, b_ = int(DIP[0] * SR), int(DIP[1] * SR)
    dg[a_ - int(0.05 * SR):a_] = np.linspace(1, 0, int(0.05 * SR)); dg[a_:b_] = 0.0
    r_ = int(1.0 * SR); dg[b_:b_ + r_] = np.sin(np.linspace(0, math.pi / 2, r_)) ** 2
    out *= dg[:, None]
    # tape-like warmth: a gentle saturation
    out = np.tanh(out * 1.6) / np.tanh(1.6)
    # a gentle pre-duck: 8 dB down while the narrator speaks (from 0.35 s before a line, ramps of 0.15 s)
    pre = np.ones(out.shape[0])
    for s_ in timing["segments"]:
        a_, b_ = int((s_["start"] - 0.35) * SR), int((s_["end"] + 0.05) * SR)
        pre[max(0, a_):max(0, b_)] = 10 ** (-8 / 20)
    k_ = int(0.15 * SR)
    pre = np.convolve(pre, np.ones(k_) / k_, mode="same")
    out *= pre[:, None]
    # under a spelled acronym (N-P-C-I, U-P-I ...) and the half second before it the whole bed steps down a further 15 dB
    # (single letters are fragile: with the score in the pause before it, line 16 "N-P-C-I" was heard "and PCI")
    ag = np.ones(out.shape[0])
    for a_, b_ in ACRO:
        ag[max(0, int((a_ - 0.5) * SR)):int((b_ + 0.05) * SR)] = 10 ** (-15 / 20)
    k_ = int(0.06 * SR)
    ag = np.convolve(ag, np.ones(k_) / k_, mode="same")
    out *= ag[:, None]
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
    out *= 0.5 / peak                                                # -6 dBFS peak; mix_soundtrack sets the level
    pcm = (out * 32767).astype(np.int16)
    path = HERE / "audio" / "score.wav"
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True)
    lufs = [l_ for l_ in r.stderr.splitlines() if l_.strip().startswith("I:")]
    spec = np.abs(np.fft.rfft(out[:, 0][::4][:2 ** 22]))
    fr = np.fft.rfftfreq(min(len(out[:, 0][::4]), 2 ** 22), 4 / SR)
    above = float((spec[fr > 4000] ** 2).sum() / (spec ** 2).sum())
    print(path, f"{DUR:.2f} s", lufs[-1].strip() if lufs else "", f"energy above 4 kHz: {above:.2e}",
          f"Eb chord at {t_run:.2f} s", f"cracks {CRACKS[0]:.1f}-{CRACKS[1]:.1f} s, lessons {LESSONS[0]:.1f}-{LESSONS[1]:.1f} s",
          f"dip {DIP[0]:.2f}-{DIP[1]:.2f} s")


if __name__ == "__main__":
    sys.exit(main())
