"""The film's quiet score, synthesised (no samples, nothing to license): python3 films/L040_amul/make_score.py
-> audio/score.wav (48 kHz stereo). Deterministic: re-running writes the same file. Reads audio/timing.json and
audio/words.json.

THE OTLA AT DAWN's score: "first light in the village". SOFT HANDPAN-LIKE TONES (struck steel: a fundamental, a quiet octave
a few cents sharp and a faint twelfth, a soft palm thump, the notes rolled one after another, low-passed at 2.6 kHz), a
lower handpan "ding" on the chord's root, a WARM BOWED VIOLA-LIKE LINE for the still moments (additive bowed partials with a
body resonance, a slow bow attack, a late gentle vibrato, under 2.4 kHz) and a VERY SOFT CLAY-POT (GHATAM-LIKE) TICK at the
can rhythm (a hollow 290 Hz body knock with a short slap, very quiet), in A MAJOR at 72 beats a minute. Each chapter is its
own section (from its J numeral to its last word); in the 2.8 s turns one soft rolled handpan chord rings under the payoff
(the U slate's chalk) and the ding takes the next chapter's root.
The arc: the first line is the voice alone (the score enters after it); I hopeful (A - E/G# - F#m7 - Dmaj7, two rolled chords
a bar, the ding on 1); II strained, the winter surplus (F#m - Dmaj7 - Bm7 - C#7sus4, one chord a bar, the viola holding
long notes) and RELIEVED from line 35 when the dryer works (A - Dmaj9 - E - A, the pot tick enters); III steady (A - D/A -
E/A - A over the A pedal, a rising arpeggio a half bar, the pot tick on the can rhythm); IV broad and building (Dmaj7 - E -
C#m7 - F#m7: two chords a bar in its first half, rising arpeggios in its second, the viola joining, broad); V measured (A -
E - D - E, a chord on each beat, quiet, the pot tick light); VI reflective and honest (Dmaj7 - A/C# - Bm7 - E with the viola),
TURNING TO F-SHARP MINOR for the limits (lines 82-87: F#m - D - Bm - C#m, one soft chord a bar and the viola; the board and
the dated squeeze of lines 85-87 held LEVEL: the viola alone, no new note, the pre-duck held; mix_final.py's steady duck
key), back to Dmaj7 - E - A/C# - D for Kurien's caution and the lessons; the finale: Dmaj7 under the lift-off, E on "two"
(line 94), F#m7 on "eighteen" and it RESOLVES WARMLY to Amaj9 on "hands" (the end of line 95): a slow roll up the chord, a
low ding on A and the viola's A, held, 4 dB lower once the voice ends, fading with the picture.
Not L039's vibraphone, upright bass and brushes (B-flat major, 84 bpm), not L038's muted plucks, harmonium-like chords, bansuri
and shaker (G major, 92), not L037's celesta / music-box bells over strings (F major, 64), not L036's clarinet and muted bass
(E minor, 72: a different key, mode and colour), not L035's muted piano, cello drone and pizzicato (A minor to C major, 78),
not L034's kalimba, pad and sub-bass (E-flat major, 96), not L033's kantele, reed organ and bowed drone (D Dorian, 66), not
L032's tanpura drone and santoor (80), not L031's steel guitar (70), not L030's 6/8 electric piano, not L029's mallet bells,
not L028's arpeggio with felt piano, not L027's wooden mallet ostinato, not L026's 3/4, not L025's circuit pulse. Calm,
never dramatic or anthemic: no brass, no drums, no swell; nothing harsh; energy above 4 kHz negligible (low-passed at 3.2 kHz).
Vocal care (L031-L039's method): an 8 dB pre-duck from 0.35 s before every line; under every word the band above 650 Hz steps
down a further 20 dB; under a soft word (its 1-4 kHz energy 7 dB under the median word's) the whole bed 12 dB lower still; no
new chord attack in the 0.45 s before a line starts or near a soft word.
    python3 films/L040_amul/mix_final.py --project films/L040_amul --music audio/score.wav \\
        --music-db -5 --sfx-db -8 --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4
"""
import json
import math
import pathlib
import re
import subprocess
import sys
import wave

import numpy as np
from scipy.signal import butter, sosfilt, sosfiltfilt

HERE = pathlib.Path(__file__).resolve().parent
SR = 48000
BPM = 72.0
BEAT = 60.0 / BPM
BAR = 4 * BEAT
LP = 3200.0

timing = json.loads((HERE / "audio" / "timing.json").read_text())
words = json.loads((HERE / "audio" / "words.json").read_text())["lines"]
DUR = timing["total_duration"]
seg = {s_["id"]: s_ for s_ in timing["segments"]}
L_ = lambda i: seg[i]["start"]                                       # noqa: E731
E_ = lambda i: seg[i]["end"]                                         # noqa: E731
LINES = {1: (1, 23), 2: (24, 38), 3: (39, 51), 4: (52, 68), 5: (69, 77), 6: (78, 93)}


def W_(i, word, nth=0):
    ws = seg[i]["vo"].split()
    hits = [k for k, w in enumerate(ws) if word.lower() in re.sub(r"[^\w'-]", "", w.lower())]
    return words[str(i)][hits[nth]][0]


T_LIFT = E_(93) + 1.00                                               # the lift-off begins (finale.py t_go)
T_E = W_(94, "two") - 0.05                                           # E on "two" (line 94)
T_FM = W_(95, "eighteen") - 0.05                                     # F#m7 on "eighteen"
T_RES = W_(95, "hands") - 0.05                                       # the resolve: Amaj9 at the end of line 95
T_RELIEF = L_(35) - 0.30                                             # II: the dryer works (the winter cans emptied)
LIMITS = (L_(82) - 0.30, E_(87) + 0.30)                              # VI: the turn to F-sharp minor (the limits)
CALM = [(L_(85) - 0.35, E_(87) + 0.05)]                              # level: the board, the dated squeeze (85-87)
STARTS = [s_["start"] for s_ in timing["segments"]]
PAYOFFS = [E_(b) + 0.30 for ch, (a, b) in LINES.items() if ch < 6] + [E_(93) + 0.10]

# (name, root midi for the ding, voicing midi)
I_ = [("A", 45, (57, 61, 64, 69)), ("E/G#", 44, (56, 59, 64, 68)), ("F#m7", 42, (57, 61, 64, 66)), ("Dmaj7", 38, (57, 61, 62, 66))]
II_ = [("F#m", 42, (54, 57, 61, 66)), ("Dmaj7", 38, (54, 57, 61, 62)), ("Bm7", 35, (54, 57, 62, 66)), ("C#7sus4", 37, (54, 56, 61, 66))]
IIR_ = [("A", 45, (57, 61, 64, 69)), ("Dmaj9", 38, (57, 61, 64, 66)), ("E", 40, (56, 59, 64, 68)), ("A", 45, (57, 61, 64, 69))]
III_ = [("A", 45, (57, 61, 64, 69)), ("D/A", 45, (57, 62, 66, 69)), ("E/A", 45, (56, 59, 64, 69)), ("A", 45, (57, 61, 64, 68))]
IV_ = [("Dmaj7", 38, (57, 61, 62, 66)), ("E", 40, (56, 59, 64, 68)), ("C#m7", 37, (56, 59, 61, 64)), ("F#m7", 42, (57, 61, 64, 66))]
V_ = [("A", 45, (57, 61, 64, 69)), ("E", 40, (56, 59, 64, 68)), ("D", 38, (57, 62, 66, 69)), ("E", 40, (56, 59, 64, 68))]
VI_ = [("Dmaj7", 38, (57, 61, 62, 66)), ("A/C#", 37, (57, 61, 64, 69)), ("Bm7", 35, (54, 57, 62, 66)), ("E", 40, (56, 59, 64, 68))]
LIM_ = [("F#m", 42, (54, 57, 61, 66)), ("D", 38, (54, 57, 62, 66)), ("Bm", 35, (54, 59, 62, 66)), ("C#m", 37, (56, 59, 61, 64))]
VIB_ = [("Dmaj7", 38, (57, 61, 62, 66)), ("E", 40, (56, 59, 64, 68)), ("A/C#", 37, (57, 61, 64, 69)), ("D", 38, (57, 62, 66, 69))]
STILL = [("F#m", 42, (54, 57, 61)), ("D", 38, (54, 57, 62)), ("Bm", 35, (54, 59, 62)), ("C#m", 37, (56, 59, 61))]
CHORD = {"Dmaj7": (38, (57, 61, 62, 66)), "E": (40, (56, 59, 64, 68)), "F#m7": (42, (57, 61, 64, 66)),
         "Amaj9": (45, (57, 61, 64, 68, 71))}


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12.0)


# ---------------------------------------------------------------- instruments
_CACHE = {}


def handpan(m, dur=3.0, seed=0, low=False):
    """a soft handpan-like tone (struck steel): a fundamental (decay 2.0 s; 3.0 s for the low ding), a quiet octave a few
    cents sharp (0.8 s) and a faint twelfth (0.35 s), a tiny pitch settle at the strike, a soft palm thump, low-passed at
    2.6 kHz"""
    key = ("h", m, round(dur, 2), seed % 3, low)
    if key in _CACHE:
        return _CACHE[key]
    f = hz(m)
    n = int(dur * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(500 + seed % 3)
    bend = 1 + 0.004 * np.exp(-t / 0.03)
    ph = 2 * np.pi * np.cumsum(f * bend) / SR
    y = np.sin(ph + rng.uniform(0, 6)) * np.exp(-t / (3.0 if low else 2.0))
    if f * 2 < 2600:
        y += 0.30 * np.sin(2 * ph * 1.0017 + rng.uniform(0, 6)) * np.exp(-t / 0.8)
    if f * 3 < 2600:
        y += 0.09 * np.sin(3 * ph * 0.9991 + rng.uniform(0, 6)) * np.exp(-t / 0.35)
    thump = sosfilt(butter(2, [90 / (SR / 2), 600 / (SR / 2)], btype="band", output="sos"), rng.standard_normal(n))
    y += thump * np.exp(-t / 0.008) * 0.10
    y *= np.minimum(1.0, t / 0.005) * np.clip((dur - t) / 0.3, 0, 1)
    y = sosfilt(butter(3, 2600 / (SR / 2), output="sos"), y)
    _CACHE[key] = y / (np.max(np.abs(y)) + 1e-9)
    return _CACHE[key]


def viola(m, dur, seed=0):
    """a warm bowed viola-like note: additive bowed partials (1..12, 1/k, a body resonance near 550 Hz and 1.1 kHz), a slow
    0.35 s bow attack and a 0.7 s release, a gentle 5.2 Hz vibrato that comes in late, a faint bow noise, under 2.4 kHz"""
    key = ("va", m, round(dur, 2), seed % 3)
    if key in _CACHE:
        return _CACHE[key]
    f = hz(m)
    n = int(dur * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(900 + seed % 3)
    vib = 1 + 0.0028 * np.clip((t - 0.45) / 0.8, 0, 1) * np.sin(2 * np.pi * 5.2 * t + rng.uniform(0, 6))
    ph = 2 * np.pi * np.cumsum(f * vib) / SR
    y = np.zeros(n)
    for k in range(1, 13):
        fk = f * k
        if fk > 2600:
            break
        body = 1.0 + 0.8 * math.exp(-((fk - 550) / 260) ** 2) + 0.5 * math.exp(-((fk - 1100) / 300) ** 2)
        y += np.sin(k * ph + rng.uniform(0, 6)) * body / k
    y += sosfilt(butter(2, [500 / (SR / 2), 1800 / (SR / 2)], btype="band", output="sos"), rng.standard_normal(n)) * 0.04
    env = np.minimum(1.0, (t / 0.35) ** 1.3) * np.clip((dur - t) / 0.7, 0, 1)
    y = sosfilt(butter(3, 2400 / (SR / 2), output="sos"), y * env)
    _CACHE[key] = y / (np.max(np.abs(y)) + 1e-9)
    return _CACHE[key]


def ghatam(seed=0, accent=1.0):
    """one very soft clay-pot tick: a hollow body knock (290 Hz, 50 ms) and a short slap (700-2200 Hz, 8 ms)"""
    key = ("g", seed % 4, round(accent, 2))
    if key in _CACHE:
        return _CACHE[key]
    n = int(0.18 * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(1500 + seed % 4)
    f = 290.0 * (1 + 0.04 * (seed % 3 - 1))
    y = np.sin(2 * np.pi * f * t * (1 + 0.05 * np.exp(-t / 0.01))) * np.exp(-t / 0.05)
    y += sosfilt(butter(2, [700 / (SR / 2), 2200 / (SR / 2)], btype="band", output="sos"), rng.standard_normal(n)) * \
        np.exp(-t / 0.008) * 0.35
    y = sosfilt(butter(3, 2400 / (SR / 2), output="sos"), y * np.minimum(1.0, t / 0.001))
    _CACHE[key] = y / (np.max(np.abs(y)) + 1e-9) * accent
    return _CACHE[key]


def add(buf, sig, at, gain, pan):
    i = int(at * SR)
    if i >= len(buf) or i + len(sig) <= 0 or gain <= 0:
        return
    s = sig
    if i < 0:
        s = s[-i:]; i = 0
    s = s[: len(buf) - i]
    l_, r_ = math.sqrt((1 - pan) / 2) * math.sqrt(2), math.sqrt((1 + pan) / 2) * math.sqrt(2)
    buf[i:i + len(s), 0] += (s * gain * l_).astype(buf.dtype)
    buf[i:i + len(s), 1] += (s * gain * r_).astype(buf.dtype)


_SOFT = []


def near_soft(at):
    if not _SOFT:
        _SOFT.extend(soft_words(7.0))
    return any(a_ - 0.3 < at < b_ + 0.05 for a_, b_ in _SOFT)


def near_line(at, before=0.45):
    return any(0 <= s_ - at < before for s_ in STARTS)


def in_calm(t):
    return any(a_ <= t < b_ for a_, b_ in CALM)


# ---------------------------------------------------------------- the plan
def sections():
    """each chapter a section: from its J numeral (L(first) - 0.30) to its last word + 0.30; chapter 6 to the lift-off;
    chapter 1 from the end of line 1 (the film opens on the voice alone)"""
    out = []
    for ch, (a, b) in LINES.items():
        s0 = E_(1) + 0.15 if ch == 1 else L_(a) - 0.30
        s1 = T_LIFT if ch == 6 else E_(b) + 0.30
        out.append((ch, s0, s1))
    return out


def plan(ch, t):
    """(chords, handpan pattern, ding pattern, pot tick, viola) at time t in chapter ch: the arc"""
    if in_calm(t):
        return STILL, "none", "none", False, True
    if ch == 2:
        return (II_, "bar", "half", False, True) if t < T_RELIEF else (IIR_, "half", "bar", True, False)
    if ch == 4:
        mid = (L_(52) + E_(68)) / 2
        return (IV_, "half", "half", True, False) if t < mid else (IV_, "arp", "half", True, True)
    if ch == 6:
        if LIMITS[0] <= t < LIMITS[1]:
            return LIM_, "bar", "bar", False, True
        return (VI_, "half", "bar", False, True) if t < LIMITS[0] else (VIB_, "half", "bar", False, True)
    return {1: (I_, "half", "bar", False, False), 3: (III_, "arp", "bar", True, False),
            5: (V_, "quarter", "half", True, False)}[ch]


def main():
    n = int(DUR * SR) + 1
    H, D, VA, G, FIN = (np.zeros((n, 2), np.float32) for _ in range(5))
    secs = sections()
    for ch, s0, s1 in secs:
        b0, bar_i = s0, 0
        while b0 < s1 - 0.2:
            chords, hp, dp, pot, vio = plan(ch, b0 + BAR / 2)
            name, root, voicing = chords[bar_i % 4]
            if vio:                                                  # the viola: one long chord tone a bar (the top
                ln = min(BAR + 0.9, s1 - b0 + 0.9)                   # voice, then the third on alternate bars)
                m = voicing[-1] if bar_i % 2 == 0 else voicing[1]
                gv = 0.34 if hp == "none" else 0.22
                if not (near_line(b0, 0.30) and hp != "none"):
                    add(VA, viola(m, ln, bar_i), b0, gv, 0.15)
                if hp == "none":                                     # the level span: a second, lower viola voice
                    add(VA, viola(voicing[0], ln, bar_i + 1), b0 + 0.05, 0.20, -0.2)
            # the handpan: (beat offset, gain); notes rolled 70 ms apart, or one arpeggio note per half beat
            pats = {"half": [(0, 0.55), (2, 0.42)], "quarter": [(b, 0.40 if b % 2 else 0.48) for b in range(4)],
                    "bar": [(0, 0.50)], "arp": [(0.5 * k, 0.36) for k in range(8)], "none": []}[hp]
            for k, (bt, g) in enumerate(pats):
                at = b0 + bt * BEAT
                if at >= s1 - 0.25 or near_line(at) or near_soft(at):
                    continue
                if hp == "arp":
                    m = voicing[k % len(voicing)] + (12 if k >= 4 and ch == 4 else 0)
                    add(H, handpan(m, 2.4, k), at, g * 0.30, -0.35 + 0.18 * (k % 5))
                else:
                    for j, m in enumerate(voicing):
                        add(H, handpan(m, 3.0, j + bar_i), at + 0.07 * j, g * 0.19, -0.35 + 0.23 * j)
            # the low ding on the root
            ds = {"half": [(0, 0), (2, 7)], "bar": [(0, 0)], "none": []}[dp]
            for bt, iv in ds:
                at = b0 + bt * BEAT
                if at >= s1 - 0.2 or near_line(at, 0.25):
                    continue
                add(D, handpan(root + 12 + iv, 3.6, bar_i, low=True), at, 0.50 if bt == 0 else 0.38, 0.05)
            # the clay pot at the can rhythm: "1 . & 2 . . & ." (soft), never near a line's start
            if pot:
                for e, acc in ((0.0, 1.0), (1.5, 0.7), (2.0, 0.85), (3.5, 0.6)):
                    at = b0 + e * BEAT
                    if at < s1 - 0.1 and not near_line(at, 0.2):
                        add(G, ghatam(int(e * 2) + bar_i, acc), at, 0.10 if ch != 5 else 0.07, 0.25)
            b0 += BAR; bar_i += 1
    # the turns: one soft rolled handpan chord on each payoff (the chalk), the next chapter's root on the ding
    nxt_root = {1: 42, 2: 45, 3: 38, 4: 45, 5: 38}
    for k, ((ch, s0, s1), (ch2, t0, t1)) in enumerate(zip(secs, secs[1:])):
        voicing = (57, 61, 64, 69) if ch2 not in (2, 6) else (57, 61, 62, 66)
        for j, m in enumerate(voicing):
            add(H, handpan(m, 3.2, 20 + k), PAYOFFS[k] + 0.08 * j, 0.10, -0.3 + 0.2 * j)
        add(D, handpan(nxt_root[ch] + 12, 3.6, 7, low=True), t0 - 0.05, 0.38, 0.05)
    for j, m in enumerate((57, 61, 64, 69)):                         # U6's payoff (A)
        add(H, handpan(m, 3.2, 27), PAYOFFS[5] + 0.08 * j, 0.10, -0.3 + 0.2 * j)
    # the finale: Dmaj7 under the lift-off, E on "two", F#m7 on "eighteen", Amaj9 on "hands"
    marks = [(T_LIFT, "Dmaj7"), (T_E, "E"), (T_FM, "F#m7"), (T_RES, "Amaj9")]
    for (ta, nm), (tb, _) in zip(marks, marks[1:] + [(DUR, None)]):
        root, voicing = CHORD[nm]
        d = tb - ta + 1.6
        add(FIN, viola(voicing[-1] if nm != "Amaj9" else 69, d, int(ta)), ta, 0.24, 0.15)
        add(FIN, handpan(root + 12, min(3.6, d), int(ta), low=True), ta, 0.40, 0.05)
        if nm != "Amaj9":
            for j, m in enumerate(voicing[:4]):
                add(FIN, handpan(m, 3.0, 30 + j), ta + 0.07 * j, 0.11, -0.3 + 0.2 * j)
    for j, m in enumerate((57, 61, 64, 68, 71, 76)):                 # the resolve: a slow roll up Amaj9
        add(FIN, handpan(m, 4.5, 50 + j), T_RES + 0.20 * j, 0.15, -0.35 + 0.14 * j)
    add(FIN, handpan(45, 4.5, 3, low=True), T_RES, 0.42, 0.05)        # and a low A
    out = (H * 0.70 + D * 0.60 + VA * 0.45 + G * 0.25 + FIN * 0.80).astype(np.float64)
    del H, D, VA, G, FIN
    # after the voice ends the bed steps 4 dB down; it fades with the picture over the last 3 s
    g = np.ones(n)
    t_v = E_(95)
    j0, j1 = int(t_v * SR), int((t_v + 1.5) * SR)
    g[j0:j1] = np.linspace(1.0, 0.63, j1 - j0); g[j1:] = 0.63
    k0 = int((DUR - 3.0) * SR)
    g[k0:] *= np.cos(np.linspace(0, math.pi / 2, n - k0)) ** 2
    out *= g[:, None]
    out = np.tanh(out * 1.2) / np.tanh(1.2)
    # a gentle pre-duck: 8 dB down while the narrator speaks (from 0.35 s before a line, ramps of 0.15 s); over the calm
    # span it holds down without lifting between lines (level: the care rules)
    pre = np.ones(n)
    for s_ in timing["segments"]:
        a_, b_ = int((s_["start"] - 0.35) * SR), int((s_["end"] + 0.05) * SR)
        pre[max(0, a_):max(0, b_)] = 10 ** (-8 / 20)
    for a_, b_ in CALM:
        pre[int(a_ * SR):int(b_ * SR)] = 10 ** (-8 / 20)
    pre = smooth(pre, int(0.15 * SR))
    out *= pre[:, None]
    # soft words: the whole bed 12 dB lower under them (not in the calm span: it stays level)
    dip = np.ones(n)
    for a_, b_ in soft_words(7.0):
        if in_calm(a_):
            continue
        i0_, i1_ = int((a_ - 0.08) * SR), int((b_ + 0.05) * SR)
        dip[max(0, i0_):i1_] = 10 ** (-12 / 20)
    out *= smooth(dip, int(0.06 * SR))[:, None]
    # under every word the bed's upper band (above 650 Hz) steps down a further 20 dB (the calm span: held down)
    gate = np.ones(n)
    for s_ in timing["segments"]:
        a_, b_ = int((s_["start"] - 0.3) * SR), int((s_["end"] + 0.1) * SR)
        gate[max(0, a_):max(0, b_)] = 10 ** (-20 / 20)
    for a_, b_ in CALM:
        gate[int(a_ * SR):int(b_ * SR)] = 10 ** (-20 / 20)
    gate = smooth(gate, int(0.12 * SR))
    lo = lowpass(out, 650.0)
    out = lo + (out - lo) * gate[:, None]
    del lo
    out = lowpass(out, LP)
    out = highpass(out, 32.0)
    peak = np.abs(out).max()
    out *= 0.5 / peak
    pcm = (out * 32767).astype(np.int16)
    path = HERE / "audio" / "score.wav"
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True)
    lufs = [l_ for l_ in r.stderr.splitlines() if l_.strip().startswith("I:")]
    x = out[:, 0][::4]
    m = min(len(x), 2 ** 22)
    spec = np.abs(np.fft.rfft(x[:m]))
    fr = np.fft.rfftfreq(m, 4 / SR)
    above = float((spec[fr > 4000] ** 2).sum() / (spec ** 2).sum())
    print(path, f"{DUR:.2f} s", lufs[-1].strip() if lufs else "", f"energy above 4 kHz: {above:.2e}",
          f"relief {T_RELIEF:.2f} s, limits {LIMITS[0]:.2f}-{LIMITS[1]:.2f} s, level {CALM[0][0]:.2f}-{CALM[0][1]:.2f} s, "
          f"lift-off {T_LIFT:.2f} s, Amaj9 on 'hands' at {T_RES:.2f} s")


def smooth(x, k):
    """a moving average of width k samples (cumulative sums: O(n)), centred"""
    c = np.cumsum(np.concatenate([np.zeros(1), x]))
    h = k // 2
    i = np.arange(len(x))
    a_, b_ = np.clip(i - h, 0, len(x)), np.clip(i - h + k, 0, len(x))
    return (c[b_] - c[a_]) / np.maximum(1, b_ - a_)


def soft_words(margin_db=10.0):
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(HERE / "audio" / "narration.m4a"), "-ac", "1", "-ar", "16000",
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    v = np.frombuffer(pcm, np.float32)
    vb = sosfilt(butter(4, [1000, 4000], btype="band", fs=16000, output="sos"), v)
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
    return sosfiltfilt(butter(order, fc / (SR / 2), btype="low", output="sos"), x, axis=0)


def highpass(x, fc, order=2):
    return sosfiltfilt(butter(order, fc / (SR / 2), btype="high", output="sos"), x, axis=0)


if __name__ == "__main__":
    sys.exit(main())
