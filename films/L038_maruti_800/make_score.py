"""The film's quiet score, synthesised (no samples, nothing to license): python3 films/L038_maruti_800/make_score.py
-> audio/score.wav (48 kHz stereo). Deterministic: re-running writes the same file. Reads audio/timing.json and
audio/words.json.

THE LINE's score: a morning on the line. A light, optimistic, gently motorik pulse of SOFT MUTED PLUCKS (a palm-muted
string, additive partials that die fast, low-passed at 2.2 kHz) on the eighths or the quarters, a ROUND SOFT BASS (sine with
a little second harmonic, under 400 Hz), a BANSURI-LIKE FLUTE line (a breathy sine with a slow vibrato and gliding meends
between notes on the G major pentatonic: the Indian colour without a sitar, low-passed at 2.8 kHz), a SOFT SHAKER-LIKE TICK
on the eighths at the belt's rhythm (band-limited to 1.4-3.4 kHz, very quiet), and for the still moments a GLOW pad (stacked
soft sines, a slow swell, under 1.2 kHz), in G MAJOR at 92 beats a minute. Each chapter is its own section (from its J
numeral to its last word); the 2.8 s turns hold an open fifth under one flute note on the payoff (each U plate's stencil).
The arc: the first line is the voice alone (the score enters after it); I curious (quarter plucks, the bass once a bar, a
flute note now and then: G - Em7 - Cmaj7 - D); II building (eighth plucks, the bass on 1 and 3, a flute phrase every two
bars: G - D/F# - Em - C); III building more (the shaker enters); IV steady and busy (eighths with accents, a walking bass,
the shaker, the flute more active: G - D - Em - C); V measured (quarter plucks, no shaker: Em - C - G - D); VI reflective and
warm (soft quarter plucks: C - G/B - Am7 - D) until the line stops at 6B ("Firebrick"): there the pulse falls away with the
belt and the glow pad holds (Cmaj7 - G/B - Am7 - Dsus4), long flute notes; LEVEL under lines 82-86 (6D-6E: today's
figures and the market value: the glow pad alone, no new note, the pre-duck held steady; mix_final.py's steady duck key
holds the ducking steady too); the plucks come back softly, in quarters, for the lessons (6F); the finale: the pulse stops
at the lift-off, C under it, Am7 on "Forty", D on "six" and it RESOLVES on G major on "many hands" (a slow pluck arpeggio
G - B - D - G and a long flute G), held, 4 dB lower once the voice ends, fading with the picture.
Not L037's celesta / music-box bells over strings (F major, 64 bpm), not L036's clarinet and muted bass (E minor, 72), not
L035's muted piano, cello drone and pizzicato (A minor to C major, 78), not L034's kalimba, pad and sub-bass (E-flat major,
96), not L033's kantele, reed organ and bowed drone (D Dorian, 66), not L032's tanpura and santoor (80), not L031's
fingerpicked steel guitar (70), not L030's 6/8 electric piano, not L029's mallet bells, not L028's arpeggio with felt
piano, not L027's wooden mallets, not L026's 3/4, not L025's circuit pulse. Hopeful, never anthemic or patriotic: no brass,
no drums, no swell; nothing harsh; energy above 4 kHz negligible (low-passed at 3.2 kHz).
Vocal care (L031-L037's method): an 8 dB pre-duck from 0.35 s before every line; under every word the band above 650 Hz
steps down a further 20 dB; under a soft word (its 1-4 kHz energy 7 dB under the median word's) the whole bed 12 dB lower
still; no new flute note in the 0.45 s before a line starts or near a soft word.
    python3 films/L038_maruti_800/mix_final.py --project films/L038_maruti_800 --music audio/score.wav \\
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
BPM = 92.0
BEAT = 60.0 / BPM
BAR = 4 * BEAT
LP = 3200.0

timing = json.loads((HERE / "audio" / "timing.json").read_text())
words = json.loads((HERE / "audio" / "words.json").read_text())["lines"]
DUR = timing["total_duration"]
seg = {s_["id"]: s_ for s_ in timing["segments"]}
L_ = lambda i: seg[i]["start"]                                       # noqa: E731
E_ = lambda i: seg[i]["end"]                                         # noqa: E731
LINES = {1: (1, 22), 2: (23, 33), 3: (34, 47), 4: (48, 59), 5: (60, 74), 6: (75, 94)}


def W_(i, word, nth=0):
    toks = [re.sub(r"[^a-z0-9'-]", "", t.lower()) for t in seg[i]["vo"].split()]
    hits = [k for k, t in enumerate(toks) if t == word] or [k for k, t in enumerate(toks) if word in t]
    return words[str(i)][hits[nth]][0]


T_FIRE = W_(77, "firebrick") - 0.03                                  # the line winds down (chapters/ch06.py)
T_LESSON = L_(87) - 0.30                                             # the quarter plucks come back for the lessons
T_LIFT = E_(94) + 1.00                                               # the lift-off begins (finale.py t_go)
T_AM, T_D = W_(95, "forty") - 0.10, W_(96, "six") - 0.10             # Am7 on "Forty", D on "six"
T_RES = W_(96, "many") - 0.05                                        # "many hands": the resolve
CALM = [(L_(82) - 0.35, E_(86) + 0.05)]                              # level: 6D-6E (today's figures, the market value)
STARTS = [s_["start"] for s_ in timing["segments"]]
PAYOFFS = [E_(b) + 0.30 for ch, (a, b) in LINES.items() if ch < 6] + [E_(94) + 0.10]

# chords: (name, bass root MIDI, pluck voicing MIDI, flute pool MIDI)   G major; the flute stays on the pentatonic G A B D E
PENTA = (67, 69, 71, 74, 76, 79, 81)
I_ = [("G", 43, (55, 59, 62), (71, 74, 79)), ("Em7", 40, (55, 59, 62), (67, 71, 74)),
      ("Cmaj7", 36, (55, 59, 64), (67, 71, 76)), ("D", 38, (54, 57, 62), (69, 74, 81))]
II_ = [("G", 43, (55, 59, 62), (71, 74, 79)), ("D/F#", 42, (54, 57, 62), (69, 74, 76)),
       ("Em", 40, (55, 59, 64), (67, 71, 76)), ("C", 36, (55, 60, 64), (67, 72, 76))]
IV_ = [("G", 43, (55, 59, 62), (71, 74, 79, 81)), ("D", 38, (54, 57, 62), (69, 74, 76, 81)),
       ("Em", 40, (55, 59, 64), (67, 71, 76, 79)), ("C", 36, (55, 60, 64), (67, 72, 76, 79))]
V_ = [("Em", 40, (55, 59, 64), (71, 76)), ("C", 36, (55, 60, 64), (67, 72)), ("G", 43, (55, 59, 62), (71, 74)),
      ("D", 38, (54, 57, 62), (69, 74))]
VI_ = [("C", 36, (55, 60, 64), (67, 72, 76)), ("G/B", 35, (55, 59, 62), (67, 71, 74)), ("Am7", 33, (55, 60, 64), (69, 72, 76)),
       ("D", 38, (54, 57, 62), (69, 74, 78))]
STILL = [("Cmaj7", 36, (55, 59, 64, 67), (76,)), ("G/B", 35, (55, 59, 62, 67), (74,)), ("Am7", 33, (55, 60, 64, 67), (72,)),
         ("Dsus4", 38, (55, 57, 62, 67), (74,))]
CHORD = {"C": (36, (55, 60, 64, 67)), "Am7": (33, (55, 60, 64, 69)), "D": (38, (54, 57, 62, 66)), "G": (43, (55, 59, 62, 67))}


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12.0)


# ---------------------------------------------------------------- instruments
_CACHE = {}


def pluck(m, dur=0.9, mute=0.6, seed=0):
    """a soft muted pluck: additive string partials whose decay quickens with the partial number and with `mute` (palm
    muting), a short soft pick noise, low-passed at 2.2 kHz"""
    key = ("p", m, round(dur, 2), round(mute, 2), seed % 3)
    if key in _CACHE:
        return _CACHE[key]
    f = hz(m)
    n = int(dur * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(300 + seed % 3)
    y = np.zeros(n)
    k = 1
    while f * k < 2400 and k <= 14:
        dec = 1.0 / (0.9 + 2.2 * mute + 0.55 * k * (0.6 + mute))
        y += np.sin(2 * np.pi * f * k * t * (1 + 0.0004 * k * k) + rng.uniform(0, 6)) * np.exp(-t / dec) / k ** 1.15
        k += 1
    pick = rng.standard_normal(n) * np.exp(-t / 0.004) * 0.25
    y = (y + pick) * np.minimum(1.0, t / 0.002) * np.clip((dur - t) / 0.05, 0, 1)
    y = sosfilt(butter(2, 2200 / (SR / 2), output="sos"), y)
    _CACHE[key] = y / (np.max(np.abs(y)) + 1e-9)
    return _CACHE[key]


def bass(m, dur=1.2):
    """a round soft bass: a sine and a little second harmonic, 10 ms attack, 0.7 s decay, low-passed at 400 Hz"""
    key = ("b", m, round(dur, 2))
    if key in _CACHE:
        return _CACHE[key]
    f = hz(m)
    n = int(dur * SR); t = np.arange(n) / SR
    y = (np.sin(2 * np.pi * f * t) + 0.28 * np.sin(4 * np.pi * f * t)) * np.minimum(1.0, t / 0.010) * np.exp(-t / 0.7)
    y *= np.clip((dur - t) / 0.08, 0, 1)
    y = sosfilt(butter(2, 400 / (SR / 2), output="sos"), y)
    _CACHE[key] = y / (np.max(np.abs(y)) + 1e-9)
    return _CACHE[key]


def glow(notes, dur, seed=0):
    """a soft glow pad: per note three gently detuned sines (and a quiet octave), a 1.6 s swell and a 1.8 s release, a
    slow shimmer; low-passed at 1.2 kHz"""
    key = ("g", tuple(notes), round(dur, 2), seed % 3)
    if key in _CACHE:
        return _CACHE[key]
    n = int(dur * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(700 + seed % 3)
    y = np.zeros(n)
    for m in notes:
        f0 = hz(m)
        for det in (-4.0, 0.0, 5.0):
            f = f0 * 2 ** (det / 1200.0)
            y += np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) * (1 + 0.15 * np.sin(2 * np.pi * rng.uniform(0.1, 0.25) * t))
        y += 0.25 * np.sin(4 * np.pi * f0 * t + rng.uniform(0, 6))
    env = np.minimum(1.0, (t / 1.6) ** 1.4) * np.clip((dur - t) / 1.8, 0, 1)
    y = sosfilt(butter(3, 1200 / (SR / 2), output="sos"), y * env)
    _CACHE[key] = y / (np.max(np.abs(y)) + 1e-9)
    return _CACHE[key]


def flute(phrase, seed=0):
    """a bansuri-like flute phrase [(start_offset, midi, length)]: one breath, a sine with a little second and third
    harmonic, breath noise round the second harmonic, a vibrato that grows into each note, a meend (a 0.12 s glide) into
    each new note, soft attacks and a soft release; low-passed at 2.8 kHz. Returns (signal, length)"""
    total = phrase[-1][0] + phrase[-1][2] + 0.5
    n = int(total * SR); t = np.arange(n) / SR
    f = np.zeros(n); amp = np.zeros(n)
    for k, (o, m, ln) in enumerate(phrase):
        i0, i1 = int(o * SR), min(n, int((o + ln) * SR))
        f[i0:] = hz(m)
        if k > 0:                                                    # the meend: glide from the previous note
            g = min(int(0.12 * SR), i1 - i0)
            f0 = hz(phrase[k - 1][1])
            f[i0:i0 + g] = f0 + (hz(m) - f0) * (0.5 - 0.5 * np.cos(np.linspace(0, math.pi, g)))
        tt = np.arange(i1 - i0) / SR
        a = np.minimum(1.0, tt / (0.09 if k == 0 else 0.05)) * (0.85 + 0.15 * np.exp(-tt / 0.3))
        amp[i0:i1] = np.maximum(amp[i0:i1], a)
    rel = int(0.45 * SR)
    end = int((phrase[-1][0] + phrase[-1][2]) * SR)
    amp[end:end + rel] = np.linspace(amp[end - 1] if end > 0 else 0, 0, len(amp[end:end + rel]))
    vib = 1 + 0.0045 * np.sin(2 * np.pi * 5.2 * t) * np.clip((t - phrase[0][0]) / 0.6, 0, 1)
    ph = 2 * np.pi * np.cumsum(f * vib) / SR
    rng = np.random.default_rng(900 + seed)
    y = np.sin(ph) + 0.12 * np.sin(2 * ph + 0.4) + 0.04 * np.sin(3 * ph + 1.1)
    br = sosfilt(butter(2, [900 / (SR / 2), 2600 / (SR / 2)], btype="band", output="sos"), rng.standard_normal(n)) * 0.10
    y = (y + br) * amp
    y = sosfilt(butter(4, 2800 / (SR / 2), output="sos"), y)
    return y / (np.max(np.abs(y)) + 1e-9), total


def shaker(seed=0, accent=1.0):
    """one soft shaker grain: band noise 1.4-3.4 kHz, 35 ms, a quick attack"""
    key = ("s", seed % 4, round(accent, 2))
    if key in _CACHE:
        return _CACHE[key]
    n = int(0.06 * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(1200 + seed % 4)
    y = rng.standard_normal(n) * np.minimum(1.0, t / 0.006) * np.exp(-t / 0.018) * accent
    y = sosfilt(butter(2, [1400 / (SR / 2), 3400 / (SR / 2)], btype="band", output="sos"), y)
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
    """(chords, plucks, bass, flute, shaker) at time t in chapter ch: the arc"""
    if in_calm(t):
        return STILL, "none", "none", "none", False
    if ch == 1:
        return I_, "quarter", "bar", "sparse", False
    if ch == 2:
        return II_, "eighth", "half", "phrase", False
    if ch == 3:
        return II_, "eighth", "half", "phrase", True
    if ch == 4:
        return IV_, "busy", "walk", "active", True
    if ch == 5:
        return V_, "quarter", "half", "sparse", False
    if t < T_FIRE:
        return VI_, "quarter", "bar", "long", False
    if t < T_LESSON:
        return STILL, "none", "none", "long", False
    return VI_, "soft", "bar", "long", False


def main():
    n = int(DUR * SR) + 1
    P, B, Fl, G, S, FIN = (np.zeros((n, 2), np.float32) for _ in range(6))
    rng = np.random.default_rng(2038)
    secs = sections()
    for ch, s0, s1 in secs:
        b0, bar_i = s0, 0
        while b0 < s1 - 0.2:
            chords, pl, ba, fl, sh = plan(ch, b0 + BAR / 2)
            name, root, voicing, pool = chords[bar_i % 4]
            still = pl == "none"
            if still or ch == 6:                                     # the glow pad: the still moments and chapter VI
                ln = min(BAR + 2.0, s1 - b0 + 1.4)
                add(G, glow(voicing, ln, bar_i), b0, 0.30 if still else 0.16, 0.0)
            # the plucks
            steps = {"quarter": [(b, 0.5) for b in range(4)], "eighth": [(e * 0.5, 0.45 if e % 2 else 0.6) for e in range(8)],
                     "busy": [(e * 0.5, 0.7 if e in (0, 3, 6) else 0.45) for e in range(8)],
                     "soft": [(b, 0.40) for b in range(4)], "none": []}[pl]
            for k, (bt, g) in enumerate(steps):
                at = b0 + bt * BEAT
                if at >= s1 - 0.15 or (T_FIRE - 0.05 < at < T_LESSON and ch == 6):
                    continue
                if pl == "busy" and T_FIRE <= at:
                    continue
                notes = voicing if k % 2 == 0 else voicing[1:]
                for j, m in enumerate(notes):
                    add(P, pluck(m, 0.85, 0.55 + 0.15 * (k % 2), k + j), at + 0.008 * j, g * 0.24, -0.35 + 0.35 * j)
            # the bass
            bs = {"bar": [(0, 0)], "half": [(0, 0), (2, 7)], "walk": [(0, 0), (1, 7), (2, 12), (3, 7)], "none": []}[ba]
            for bt, iv in bs:
                at = b0 + bt * BEAT
                if at >= s1 - 0.2 or near_line(at, 0.25) or (ch == 6 and T_FIRE - 0.05 < at < T_LESSON):
                    continue
                add(B, bass(root + iv, 1.1), at, 0.50 if bt == 0 else 0.36, 0.0)
            # the shaker at the belt's rhythm (eighths)
            if sh:
                for e in range(8):
                    at = b0 + e * 0.5 * BEAT
                    if at < s1 - 0.1:
                        add(S, shaker(e + bar_i, 1.0 if e % 2 == 0 else 0.65), at, 0.12, 0.25)
            # the flute: a short phrase on the pentatonic, starting on beat 1 or 3
            want = {"sparse": bar_i % 2 == 1, "phrase": bar_i % 2 == 0, "active": True, "long": bar_i % 2 == 0,
                    "none": False}[fl]
            if want:
                st = b0 + (0 if bar_i % 4 != 2 else 2) * BEAT + rng.uniform(-0.01, 0.01)
                if fl == "long":
                    ph = [(0.0, pool[bar_i % len(pool)], 2.6 * BEAT), (2.7 * BEAT, pool[(bar_i + 1) % len(pool)], 1.2 * BEAT)]
                elif fl == "sparse":
                    ph = [(0.0, pool[bar_i % len(pool)], 1.6 * BEAT)]
                else:
                    a_ = pool[bar_i % len(pool)]
                    nxt = PENTA[(PENTA.index(a_) + (1 if bar_i % 3 else -1)) % len(PENTA)] if a_ in PENTA else a_
                    ph = [(0.0, a_, 0.9 * BEAT), (1.0 * BEAT, nxt, 0.9 * BEAT), (2.0 * BEAT, pool[(bar_i + 2) % len(pool)], 1.4 * BEAT)]
                ok = st + ph[-1][0] + ph[-1][2] < s1 - 0.1 and not near_line(st) and not near_soft(st)
                if ok and not (ch == 6 and T_FIRE - 0.3 < st < T_FIRE + 1.0):
                    sig, _ = flute(ph, bar_i)
                    add(Fl, sig, st, 0.26 if fl != "active" else 0.22, 0.15)
            b0 += BAR; bar_i += 1
    # the turns: an open fifth (G - D; into VI on C - G) from the chapter's end to the next numeral; a flute note on the payoff
    for k, ((ch, s0, s1), (ch2, t0, t1)) in enumerate(zip(secs, secs[1:])):
        root = 48 if ch2 == 6 else 43
        add(G, glow((root, root + 7, root + 12), t0 - s1 + 1.8, 9 + k), s1 - 0.3, 0.30, 0.0)
        sig, _ = flute([(0.0, 79 if ch2 != 6 else 76, 1.4)], 40 + k)
        add(Fl, sig, PAYOFFS[k], 0.20, 0.25)
    sig, _ = flute([(0.0, 74, 1.4)], 47)
    add(Fl, sig, PAYOFFS[5], 0.18, 0.25)                             # U6's payoff (D)
    # the line stops (6B, "Firebrick"): one soft low G under the wind-down, the pulse falls away
    add(B, bass(43, 2.0), T_FIRE, 0.30, 0.0)
    # the finale: C under the lift-off, Am7 on "Forty", D on "six", G major on "many hands"
    marks = [(T_LIFT, "C"), (T_AM, "Am7"), (T_D, "D"), (T_RES, "G")]
    for (ta, nm), (tb, _) in zip(marks, marks[1:] + [(DUR, None)]):
        root, voicing = CHORD[nm]
        d = tb - ta + 1.8
        add(FIN, glow(voicing, d, int(ta)), ta, 0.32, 0.0)
        add(FIN, bass(root, min(2.4, d)), ta, 0.36, 0.0)
    for j, m in enumerate((55, 59, 62, 67)):                         # the resolve: a slow pluck arpeggio G - B - D - G
        add(FIN, pluck(m, 2.2, 0.25, 60 + j), T_RES + 0.30 * j, 0.30, -0.3 + 0.2 * j)
    sig, _ = flute([(0.0, 74, 0.8), (0.85, 79, 3.4)], 61)            # and a long flute G (D -> G), a meend between
    add(FIN, sig, T_RES + 0.15, 0.24, 0.1)
    out = (P * 0.62 + B * 0.55 + Fl * 0.60 + G * 0.58 + S * 0.35 + FIN * 0.78).astype(np.float64)
    del P, B, Fl, G, S, FIN
    # after the voice ends the bed steps 4 dB down; it fades with the picture over the last 3 s
    g = np.ones(n)
    t_v = E_(96)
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
          f"line stops {T_FIRE:.2f} s, level {CALM[0][0]:.2f}-{CALM[0][1]:.2f} s, G major on 'many hands' at {T_RES:.2f} s")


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
