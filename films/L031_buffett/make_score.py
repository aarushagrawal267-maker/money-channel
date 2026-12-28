"""The film's quiet score, synthesised (no samples, nothing to license): python3 films/L031_buffett/make_score.py
-> audio/score.wav (48 kHz stereo). Deterministic: re-running writes the same file.

THE MILL AT FIRST LIGHT's score: a New England morning. A FINGERPICKED STEEL-STRING GUITAR (Karplus-Strong plucks: a
soft thumb on the bass strings, fingers on the trebles, a small wooden body resonance, the strings ringing over) in
D MAJOR, 4/4 at 70 beats a minute (a bar = 3.43 s); a slow BOWED-STRING PAD (a few filtered harmonics, a slow bow attack
and a slow vibrato) that enters with the first grey of the sky on "float" (line 27); a LOW CELLO-LIKE DRONE on D and A
underneath, bowed, barely there. It grows with the sky: sparse in I-II (the night: the thumb on beats one and three, one
treble note a beat; the drone alone, then the pad), fuller at dawn and sunrise in III-IV (a travis-style picking pattern
in eighths), open and bright in the morning of V-VI (higher voicings with added ninths, a soft high harmonic now and then),
resolving on D exactly on the last word ("time"). Not L030's 63-bpm 6/8 electric piano with sine bass and brushes, not
L029's 76-bpm F-major mallet bells with upright bass and shaker, not L028's 96-bpm plucked arpeggio with felt piano, not
L027's 84-bpm wooden mallet ostinato, not L026's homely 3/4, not L025's circuit pulse.
Each chapter's progression swells in after its first line starts and dies away inside the turn (the sign-writer's brush is
heard alone); at the end of chapter V the dying-away starts only once line 75 has ended, so nothing changes under it (the
care rules: no score change, no silence, no swell at line 75; the turn after it is the normal turn). An 8 dB pre-duck from 0.35 s before every line; under
every word the band above about 900 Hz steps down a further 16 dB; no new pluck in the 0.45 s before a line starts;
under a soft word (its 1-4 kHz energy 10 dB under the median word's) the whole bed 12 dB lower still;
low-passed at 3 kHz (nothing harsh, nothing above about 4 kHz competing with the voice). mix_soundtrack.py ducks it:
    mix_soundtrack.py --project films/L031_buffett --music audio/score.wav --music-db -5 --sfx-db -8 \\
        --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4

    I    D  Bm7  Gmaj7  Asus4-A                 II   G  D/F#  Em7  A7sus4
    III  Bm  G  D  Asus4                        IV   D  A/C#  Bm  G  Em7  D/F#  G  Asus4-A
    V    Gmaj7  A  F#m7  Bm7  Gmaj7  D/F#  Em7  Asus4
    VI   Dadd9  G/D  Bm7  Asus4-A  (open, bright)
    finale  Gmaj7 (the lift-off) | Em7 | Asus4-A | D on "time" ...
"""
import json
import math
import pathlib
import subprocess
import sys
import wave

import numpy as np
from scipy.signal import butter, iirpeak, lfilter, sosfilt, sosfiltfilt

HERE = pathlib.Path(__file__).resolve().parent
SR = 48000
BPM = 70.0
BEAT = 60.0 / BPM
BAR = 4 * BEAT
LP = 3000.0

timing = json.loads((HERE / "audio" / "timing.json").read_text())
words = json.loads((HERE / "audio" / "words.json").read_text())["lines"]
DUR = timing["total_duration"]
seg = {s_["id"]: s_ for s_ in timing["segments"]}
SPEECH = [(s_["start"] - 0.3, s_["end"] + 0.05) for s_ in timing["segments"]]
LINES = {1: (1, 20), 2: (21, 33), 3: (34, 45), 4: (46, 58), 5: (59, 75), 6: (76, 91)}
_t27 = seg[27]["vo"].split()
T_FLOAT = words["27"][[i for i, w in enumerate(_t27) if w.lower().startswith("float")][0]][0]   # the sky's first grey
T_TIME = words["93"][-1][0]                                                                    # the last word, "time"

NOTE = {n: i for i, n in enumerate(["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"])}


def hz(name, octave):
    return 440.0 * 2 ** ((NOTE[name] + 12 * (octave + 1) - 69) / 12.0)


# chords: (bass notes: root, alternate), the treble voicing (names, rising from octave 3/4), pad voicing
CH = {"D": (("D", "A"), ["D", "F#", "A", "D"]), "Bm7": (("B", "F#"), ["B", "D", "F#", "A"]),
      "Bm": (("B", "F#"), ["B", "D", "F#", "B"]), "Gmaj7": (("G", "D"), ["G", "B", "D", "F#"]),
      "G": (("G", "D"), ["G", "B", "D", "G"]), "Asus4": (("A", "E"), ["A", "D", "E", "A"]),
      "A": (("A", "E"), ["A", "C#", "E", "A"]), "A7sus4": (("A", "E"), ["A", "D", "E", "G"]),
      "D/F#": (("F#", "A"), ["D", "F#", "A", "D"]), "Em7": (("E", "B"), ["E", "G", "B", "D"]),
      "A/C#": (("C#", "E"), ["A", "C#", "E", "A"]), "F#m7": (("F#", "C#"), ["F#", "A", "C#", "E"]),
      "Dadd9": (("D", "A"), ["D", "F#", "A", "E"]), "G/D": (("D", "G"), ["G", "B", "D", "G"])}
PROG = {1: ["D", "Bm7", "Gmaj7", ("Asus4", "A")], 2: ["G", "D/F#", "Em7", "A7sus4"], 3: ["Bm", "G", "D", "Asus4"],
        4: ["D", "A/C#", "Bm", "G", "Em7", "D/F#", "G", ("Asus4", "A")],
        5: ["Gmaj7", "A", "F#m7", "Bm7", "Gmaj7", "D/F#", "Em7", "Asus4"],
        6: ["Dadd9", "G/D", "Bm7", ("Asus4", "A")]}
# the density of each chapter (the sky's arc): 0 sparse (night) .. 2 open and bright (morning)
MODE = {1: "sparse", 2: "sparse", 3: "full", 4: "full", 5: "bright", 6: "bright"}


def low_hz(name):
    f = hz(name, 2)
    return f if f <= hz("A", 2) * 1.01 else f / 2                     # the bass between about E2 and A2 ... D2


def voicing(name, octave=3, top=880.0):
    out, prev = [], 0.0
    for nm in CH[name][1]:
        oc = octave
        f = hz(nm, oc)
        while f <= prev * 1.01 or f < 140:
            oc += 1
            f = hz(nm, oc)
        out.append(f)
        prev = f
    return [f for f in out if f < top]


_KS = {}


def ks_pluck(f, vel, seed, dur=3.0, bright=0.5):
    """a pluck (cached: three variants per pitch, brightness and length), scaled by vel"""
    key = (round(f, 2), round(bright, 2), round(dur, 2), seed % 3)
    if key not in _KS:
        _KS[key] = _ks(f, 1.0, 7 + seed % 3, dur, bright)
    return _KS[key] * vel


def _ks(f, vel, seed, dur=3.0, bright=0.5):
    """one Karplus-Strong pluck (a steel string): a soft noise burst through a loop delay with a fractional all-pass and
    an averaging low-pass; the loop gain sets the ring (higher notes ring shorter). lfilter runs the loop in C."""
    rng = np.random.default_rng(seed)
    P = SR / f
    rho = float(np.clip(0.5 - 0.35 * math.log2(max(f, 150.0) / 150.0) / 2.0, 0.12, 0.5))   # the loop low-pass's weight
    N = int(math.floor(P - rho - 1e-6))
    d = P - rho - N
    c = (1 - d) / (1 + d)
    g = 0.9985 - 0.0006 * max(0.0, math.log2(f / 110.0))
    n = int(dur * SR)
    ex = np.zeros(n)
    L = N + 1
    burst = rng.uniform(-1, 1, L)
    sos = butter(2, min(0.95, (1200 + 2600 * bright) / (SR / 2)), output="sos")
    burst = sosfilt(sos, burst)
    k = max(1, int(L * 0.18))                                         # the plucking point (a comb on the burst)
    burst[k:] -= 0.6 * burst[:-k]
    ex[:L] = burst * vel
    # y = x + g * z^-N * A(z) * ((1 - rho) + rho z^-1) * y,  A(z) = (c + z^-1)/(1 + c z^-1)
    a = np.zeros(N + 3)
    a[0] = 1.0
    a[1] = c
    a[N] -= g * c * (1 - rho)
    a[N + 1] -= g * (c * rho + 1 - rho)
    a[N + 2] -= g * rho
    b = np.array([1.0, c])
    y = lfilter(b, a, ex)
    t = np.arange(n) / SR
    y *= np.clip((dur - t) / 0.4, 0, 1)
    return y


def bowed(freqs, amp, dur, seed, attack=1.4, release=1.6, harm=8, vib=4.6, bright=1300.0):
    """a bowed-string chord: a few harmonics of each note (a sawtooth's 1/k), a slow bow attack and release, a slow
    vibrato and a faint bow noise; low-passed (bright = the cut-off)"""
    rng = np.random.default_rng(seed)
    n = int((dur + release) * SR)
    t = np.arange(n) / SR
    env = np.minimum(1.0, (t / attack)) ** 1.5 * np.clip((dur + release - t) / release, 0, 1)
    out = np.zeros(n)
    for j, f in enumerate(freqs):
        ph0 = rng.uniform(0, 6)
        v = 1.0 + 0.0035 * np.sin(2 * math.pi * (vib + 0.3 * j) * t + rng.uniform(0, 6)) * np.minimum(1.0, t / 1.5)
        ph = 2 * math.pi * np.cumsum(f * v) / SR + ph0
        for k in range(1, harm + 1):
            if f * k > bright * 1.6:
                break
            out += np.sin(k * ph + 0.3 * k) / k * (1.0 if k == 1 else 0.6)
    out += rng.standard_normal(n) * 0.02
    sos = butter(2, bright / (SR / 2), output="sos")
    out = sosfilt(sos, out)
    return out * env * amp / max(1, len(freqs))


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


def near_line(at):
    return any(s_["start"] - 0.45 < at < s_["start"] + 0.10 for s_ in timing["segments"])


def quiet_at(tt):
    return any(a_ <= tt <= b_ for a_, b_ in SPEECH)


def guitar_bar(buf, tb, name, seed, b, mode):
    """one 4/4 bar of fingerpicking. sparse: the thumb on beats 1 and 3 (root, then the alternate bass), one treble note
    on beats 2 and 4; full: a travis pattern (thumb on every beat alternating, trebles on the off-eighths); bright: the
    full pattern a register higher with an added ninth on top, a soft harmonic on the last off-beat now and then"""
    rng = np.random.default_rng(seed)
    names = name if isinstance(name, tuple) else (name,)
    half = BAR / len(names)
    for j, nm in enumerate(names):
        t0 = tb + j * half
        root, alt = CH[nm][0]
        bass = [low_hz(root), low_hz(alt) * (2 if low_hz(alt) < low_hz(root) else 1)]
        oc = 4 if mode == "bright" else 3
        tr = voicing(nm, oc, top=1050.0 if mode == "bright" else 800.0)
        if mode == "bright" and len(tr) >= 2:
            ninth = tr[0] * 2 ** (14 / 12)
            if ninth < 1180:
                tr = tr + [ninth]
        beats = int(round(half / BEAT))
        for k in range(beats):
            tk = t0 + k * BEAT
            # the thumb
            if mode == "sparse" and k % 2 == 1:
                pass
            elif not near_line(tk):
                f = bass[(k // (1 if mode != "sparse" else 2)) % 2]
                add(buf, ks_pluck(f, 0.55 * (1.0 if k == 0 else 0.85), seed + 10 * k, dur=3.2, bright=0.25), tk + rng.uniform(0, 0.008), -0.15)
            # the fingers
            if mode == "sparse":
                if k % 2 == 1 and not near_line(tk):
                    f = tr[(b + k) % len(tr)]
                    add(buf, ks_pluck(f, 0.30, seed + 10 * k + 3, dur=2.6, bright=0.4), tk + rng.uniform(0, 0.01), 0.25)
            else:
                ta = tk + BEAT / 2
                if not near_line(ta):
                    f = tr[(k * 2 + b) % len(tr)] if k % 2 == 0 else tr[-1 - (k % len(tr))]
                    add(buf, ks_pluck(f, 0.30 if mode == "full" else 0.27, seed + 10 * k + 5, dur=2.4,
                                      bright=0.45 if mode == "full" else 0.55), ta + rng.uniform(0, 0.012), 0.3)
                if k == 0 and not near_line(tk + 0.01):                # a pinch on the downbeat: the top note with the thumb
                    add(buf, ks_pluck(tr[-1], 0.22, seed + 7, dur=2.6, bright=0.5), tk + 0.012, 0.35)
        if mode == "bright" and b % 2 == 1:
            ta = t0 + half - BEAT / 2
            if not quiet_at(ta) and not near_line(ta):
                f = tr[-1] * 2
                while f > 1250:
                    f /= 2
                add(buf, ks_pluck(f, 0.12, seed + 99, dur=2.0, bright=0.2), ta, 0.45)


def envelope(n, a_n, r_n):
    e = np.ones(n)
    a_n, r_n = min(a_n, n // 2), min(r_n, n // 2)
    e[:a_n] = np.sin(np.linspace(0, math.pi / 2, a_n)) ** 2
    e[n - r_n:] = np.cos(np.linspace(0, math.pi / 2, r_n)) ** 2
    return e


def bars_of(t0, t1):
    out, b = [], 0
    while t0 + b * BAR < t1:
        out.append((b, t0 + b * BAR))
        b += 1
    return out


def section(gtr, pad, drone, t0, t1, prog, mode, seed, ch, attack=2.6, release=2.2, pad_on=True, gen_end=None):
    """bars from t0 (generated while a bar starts before gen_end, default t1), the whole section under an envelope from
    t0 to t1 (attack, release)"""
    g_ = np.zeros_like(gtr); p_ = np.zeros_like(pad); d_ = np.zeros_like(drone)
    for b, tb in bars_of(t0, gen_end if gen_end is not None else t1):
        nm = prog[b % len(prog)]
        guitar_bar(g_, tb, nm, seed + 31 * b, b, mode)
        first = nm[0] if isinstance(nm, tuple) else nm
        if pad_on:
            amp = {"sparse": 0.18, "full": 0.24, "bright": 0.26}[mode]
            vs = voicing(first, 3, top=700.0)
            add(p_, bowed(vs, amp, BAR * 0.98, seed + 500 + b, bright=1100.0 if mode != "bright" else 1500.0),
                tb - 0.2, 0.0)
        root = CH[first][0][0]
        add(d_, bowed([low_hz(root) / (2 if low_hz(root) > 100 else 1)], 0.16, BAR * 0.98, seed + 900 + b, attack=1.8,
                      release=1.8, harm=6, vib=3.2, bright=500.0), tb - 0.3, -0.05)
    i0, i1 = max(0, int(t0 * SR)), min(gtr.shape[0], int(t1 * SR))
    env = np.zeros(gtr.shape[0])
    env[i0:i1] = envelope(i1 - i0, int(attack * SR), int(release * SR))
    gtr += g_ * env[:, None]
    pad += p_ * env[:, None]
    drone += d_ * env[:, None]


def body(x):
    """the guitar's small wooden body: two soft resonances (about 105 and 220 Hz) and an air bump (420 Hz)"""
    out = x * 0.8
    for f0, q, g in ((105.0, 3.0, 0.35), (220.0, 4.5, 0.25), (420.0, 4.0, 0.12)):
        b, a = iirpeak(f0, q, fs=SR)
        out = out + lfilter(b, a, x, axis=0) * g
    return out


def soft_words(margin_db=10.0):
    """the spoken words (audio/words.json) whose 1-4 kHz energy in the bare voice is more than margin_db under the median
    word's: the bed steps down further under them"""
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(HERE / "audio" / "narration.m4a"), "-ac", "1", "-ar", "16000",
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    v = np.frombuffer(pcm, np.float32)
    sos = butter(4, [1000, 4000], btype="band", fs=16000, output="sos")
    vb = sosfilt(sos, v)
    spans, lev = [], []
    for ws in words.values():
        for a_, b_ in ws:
            b_ = max(b_, a_ + 0.08)
            x = vb[int(a_ * 16000):int(b_ * 16000)]
            if len(x):
                spans.append((a_, b_)); lev.append(10 * np.log10((x ** 2).mean() + 1e-12))
    med = float(np.median(lev))
    return [sp for sp, l_ in zip(spans, lev) if l_ < med - margin_db]


def lowpass(x, fc, order=4):
    sos = butter(order, fc / (SR / 2), btype="low", output="sos")
    return sosfiltfilt(sos, x, axis=0)


def main():
    n = int(DUR * SR) + 1
    gtr, pad, drone = np.zeros((n, 2)), np.zeros((n, 2)), np.zeros((n, 2))
    for ch, (a, b) in LINES.items():
        t0 = max(0.0, seg[a]["start"] - 0.3) if ch > 1 else 0.0
        gen = None
        if ch == 5:                                                    # line 75 (care rules): nothing changes under it; the
            t1 = seg[b]["end"] + 2.2                                   # normal dying-away starts only once it has ended
        elif ch < 6:
            t1 = seg[b]["end"] + 1.3
        else:
            t1 = seg[b]["end"] + 0.6
        mode = MODE[ch]
        att = 1.2 if ch == 1 else 2.6
        rel = 2.2
        if ch == 2:                                                    # II: the pad enters with the first grey ("float")
            section(gtr, pad, drone, t0, T_FLOAT - 0.2, PROG[2], mode, 200, ch, attack=att, release=0.05, pad_on=False)
            pad_part = np.zeros_like(pad)
            g0 = np.zeros_like(gtr); d0 = np.zeros_like(drone)
            section(g0, pad_part, d0, T_FLOAT - 0.2, t1, PROG[2], mode, 260, ch, attack=0.05, release=rel)
            ramp_ = np.zeros(n); i_ = int((T_FLOAT - 0.2) * SR); ramp_[i_:] = 1.0
            k_ = int(4.0 * SR); ramp_[i_:i_ + k_] = np.linspace(0, 1, k_) ** 2
            pad += pad_part * ramp_[:, None]
            gtr += g0; drone += d0
        else:
            section(gtr, pad, drone, t0, t1, PROG[ch], mode, 100 * ch, ch, attack=att, release=rel, pad_on=(ch >= 3),
                    gen_end=gen)
    # the finale: a bar grid anchored so the D chord lands on the last word ("time")
    fin_g, fin_p, fin_d = np.zeros_like(gtr), np.zeros_like(pad), np.zeros_like(drone)
    plan = ["Gmaj7", "Em7", ("Asus4", "A")]
    t_first = T_TIME - len(plan) * BAR
    for k, nm in enumerate(plan):
        tb = t_first + k * BAR
        guitar_bar(fin_g, tb, nm, 900 + 31 * k, k, "full" if k else "sparse")
        first = nm[0] if isinstance(nm, tuple) else nm
        add(fin_p, bowed(voicing(first, 3, top=700.0), 0.24, BAR * 0.98, 950 + k, bright=1400.0), tb - 0.2, 0.0)
        add(fin_d, bowed([low_hz(CH[first][0][0])], 0.15, BAR, 980 + k, harm=6, vib=3.2, bright=500.0), tb - 0.3, -0.05)
    # D on "time": a slow rolled chord (D2 A2 D3 F#3 A3 D4), the pad and the drone on D, held through the end screen
    tg = T_TIME
    hold = DUR - tg
    strum = [hz("D", 2), hz("A", 2), hz("D", 3), hz("F#", 3), hz("A", 3), hz("D", 4)]
    for k, f in enumerate(strum):
        add(fin_g, ks_pluck(f, 0.50 - 0.04 * k, 990 + k, dur=min(hold, 7.0), bright=0.35), tg + 0.045 * k, -0.3 + 0.12 * k)
    add(fin_p, bowed([hz("D", 3), hz("F#", 3), hz("A", 3), hz("D", 4)], 0.26, hold - 1.5, 995, attack=1.0, release=2.0,
                     bright=1400.0), tg - 0.05, 0.0)
    add(fin_d, bowed([hz("D", 2) / 2 * 2, hz("A", 2)], 0.15, hold - 1.5, 996, attack=1.2, release=2.0, harm=6, vib=3.0,
                     bright=500.0), tg - 0.05, -0.05)
    for k, f in enumerate([hz("A", 4), hz("F#", 4), hz("D", 4)]):          # a last quiet echo on the trebles, a bar on
        add(fin_g, ks_pluck(f, 0.16, 998 + k, dur=3.5, bright=0.3), tg + BAR * 0.75 + 0.15 * k, 0.3)
    i0 = max(0, int((t_first - 0.6) * SR))
    env = np.zeros(n); env[i0:] = 1.0
    ramp_n = int(1.8 * SR)
    env[i0:i0 + ramp_n] = np.sin(np.linspace(0, math.pi / 2, ramp_n)) ** 2
    t_v = seg[93]["end"]
    g = np.ones(n)
    j0, j1 = int(t_v * SR), int((t_v + 1.5) * SR)
    g[j0:j1] = np.linspace(1.0, 0.56, j1 - j0); g[j1:] = 0.56
    k0 = int((DUR - 2.2) * SR)
    g[k0:] *= np.cos(np.linspace(0, math.pi / 2, n - k0)) ** 2
    fe = (env * g)[:, None]
    gtr += fin_g * fe; pad += fin_p * fe; drone += fin_d * fe
    # the guitar's body; the mix of the three; a gentle warmth
    gtr = body(gtr)
    out = gtr * 1.0 + pad * 0.55 + drone * 0.5
    out = np.tanh(out * 1.3) / np.tanh(1.3)
    # a gentle pre-duck: 8 dB down while the narrator speaks (from 0.35 s before a line, ramps of 0.15 s)
    pre = np.ones(n)
    for s_ in timing["segments"]:
        tail = 1.8 if s_["id"] == LINES[5][1] else 0.05                # line 75: the bed stays down after it (no lift)
        a_, b_ = int((s_["start"] - 0.35) * SR), int((s_["end"] + tail) * SR)
        pre[max(0, a_):max(0, b_)] = 10 ** (-8 / 20)
    k_ = int(0.15 * SR)
    pre = np.convolve(pre, np.ones(k_) / k_, mode="same")
    out *= pre[:, None]
    # soft words (a word whose own 1-4 kHz energy is more than 10 dB under the median word's, e.g. "born" in line 42):
    # the whole bed steps down a further 12 dB under them, so even a soft word keeps its margin over the score
    for a_, b_ in soft_words():
        i0_, i1_ = int((a_ - 0.08) * SR), int((b_ + 0.05) * SR)
        dip = np.ones(n); dip[max(0, i0_):i1_] = 10 ** (-12 / 20)
        k_ = int(0.06 * SR)
        out *= np.convolve(dip, np.ones(k_) / k_, mode="same")[:, None]
    # under every word the bed's upper band (above about 900 Hz) steps down a further 16 dB
    gate = np.ones(n)
    for s_ in timing["segments"]:
        a_, b_ = int((s_["start"] - 0.3) * SR), int((s_["end"] + 0.1) * SR)
        gate[max(0, a_):max(0, b_)] = 10 ** (-16 / 20)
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
          f"pad from {T_FLOAT:.2f} s ('float'), D chord at {T_TIME:.2f} s ('time')")


if __name__ == "__main__":
    sys.exit(main())
