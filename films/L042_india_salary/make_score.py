"""The film's quiet score, synthesised (no samples, nothing to license): python3 films/L042_india_salary/make_score.py
-> audio/score.wav (48 kHz stereo). Deterministic: re-running writes the same file. Reads audio/timing.json and
audio/words.json.

THE PLATFORMS AT 7:40's score: "a platform in the morning". A SOFT NYLON-STRING-GUITAR-LIKE FIGURE in a gentle two-beat RAIL
RHYTHM (ta-ta ... ta-ta: two quick plucks on beat 1, two on beat 3, like a train's wheels over the rail joints; Karplus-Strong
strings with a soft thumb and a warm low-passed body, under 2.5 kHz), a WARM LOW-PASSED SARANGI-LIKE SUSTAINED LINE for the still
moments (a bowed tone: additive harmonics with two soft formants near 650 and 1,300 Hz, a glide up into each note from a
semitone below, a slow late vibrato, low-passed at 2.2 kHz), a SOFT MUTED-PIANO-LIKE CHORD on every bar's first beat (felt
hammers: a few partials with fast decays, low-passed at 1.6 kHz) and a VERY QUIET FELT-HAMMER TICK LIKE RAIL JOINTS (a small
muffled knock pair on beat 4, the joint under the wheels), in E MAJOR at 88 beats a minute. Each chapter is its own section
(from its J numeral to its last word); in the 2.8 s turns one muted-piano chord rings under the payoff (the tin plates) and
the guitar's low string takes the next chapter's root as its numeral lights.
The arc: the first line is the voice alone (the score enters after it); I bright and curious (E - B/D# - C#m7 - Amaj7, the
full rail figure, the piano, the tick); II the same brightness (A - E/G# - F#m7 - B7sus4); III thoughtful (C#m7 - Amaj7 - E -
B, the figure halved: one pair a bar; the sarangi's long notes; no tick); IV TURNS TO C-SHARP MINOR WITH FEWER NOTES for the
gaps and the paperwork (C#m - A - F#m7 - G#sus4: the low string on 1 only, a softer piano, no tick; the sarangi low), never sad
or alarming: the gender lines 58-61 held LEVEL (the sarangi alone, no new chord, the pre-duck held; mix_final.py's steady duck
key); V steady (E - A/E - B/D# - E, the rail figure and the tick back); VI calm and practical (Amaj7 - B - G#m7 - C#m7, the
figure and a soft tick; the sarangi for the habits, from line 87); the finale: Amaj7 under the lift-off, F#m9 on "Twenty-two"
(line 93), B7sus4 on "fourteen" (line 94), Amaj7 on "hundred" (line 95), and it RESOLVES WARMLY to Emaj9 on "all" (the last
word): a slow strum up the chord, a low E and the sarangi's G#, held, 4 dB lower once the voice ends, fading with the picture.
Not L041's flugelhorn, electric bass, guitar swells and woodblock (D major, 76), not L040's handpan, viola and clay pot (A
major, 72), not L039's vibraphone, upright bass and brushes (B-flat major, 84), not L038's muted plucks, harmonium, bansuri and
shaker (G major, 92), not L037's celesta / music-box bells over strings (F major, 64), not L036's clarinet and muted bass (E
minor, 72), not L035's muted piano, cello drone and pizzicato (A minor to C major, 78: here the piano is one soft chord a bar
and the bowed line moves), not L034's kalimba, pad and sub-bass (E-flat major, 96), not L033's kantele, reed organ and bowed
drone (D Dorian, 66), not L032's tanpura and santoor (80), not L031's fingerpicked steel guitar (70: here nylon, in the rail
rhythm), not L030's 6/8 electric piano, L029's mallet bells, L028's arpeggio with felt piano, L027's wooden mallet ostinato,
L026's 3/4 or L025's circuit pulse. Calm, never dramatic or anthemic: no drums, no big swell; nothing harsh; energy above 4 kHz
negligible (low-passed at 3.2 kHz).
Vocal care (L031-L041's method): an 8 dB pre-duck from 0.35 s before every line; under every word the band above 650 Hz steps
down a further 20 dB; under a soft word (its 1-4 kHz energy 7 dB under the median word's) the whole bed 12 dB lower still; no
new chord attack in the 0.45 s before a line starts or near a soft word.
    python3 films/L042_india_salary/mix_final.py --project films/L042_india_salary --music audio/score.wav \\
        --music-db -6 --sfx-db -8 --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4
"""
import json
import math
import pathlib
import re
import subprocess
import sys
import wave

import numpy as np
from scipy.signal import butter, lfilter, sosfilt, sosfiltfilt

HERE = pathlib.Path(__file__).resolve().parent
SR = 48000
BPM = 88.0
BEAT = 60.0 / BPM
BAR = 4 * BEAT
LP = 3200.0

timing = json.loads((HERE / "audio" / "timing.json").read_text())
words = json.loads((HERE / "audio" / "words.json").read_text())["lines"]
DUR = timing["total_duration"]
seg = {s_["id"]: s_ for s_ in timing["segments"]}
L_ = lambda i: seg[i]["start"]                                       # noqa: E731
E_ = lambda i: seg[i]["end"]                                         # noqa: E731
LINES = {1: (1, 25), 2: (26, 40), 3: (41, 54), 4: (55, 67), 5: (68, 79), 6: (80, 92)}


def W_(i, word, nth=0):
    ws = seg[i]["vo"].split()
    hits = [k for k, w in enumerate(ws) if word.lower() in re.sub(r"[^\w'-]", "", w.lower())]
    return words[str(i)][hits[nth]][0]


T_LIFT = E_(92) + 1.30                                               # the lift-off begins (finale.py t_go)
T_93 = W_(93, "Twenty-two") - 0.05                                   # F#m9 on "Twenty-two"
T_94 = W_(94, "fourteen") - 0.05                                     # B7sus4 on "fourteen"
T_95 = W_(95, "hundred") - 0.05                                      # Amaj7 on "hundred"
T_RES = W_(95, "all") - 0.05                                         # the resolve: Emaj9 on "all" (the film's last word)
T_SAR3 = L_(41) - 0.30                                               # III: the sarangi enters
T_HABITS = L_(87) - 0.30                                             # VI: the habits (the sarangi's long notes)
CALM = [(L_(58) - 0.35, E_(61) + 0.05)]                              # level: IV's gender lines (never alarming)
STARTS = [s_["start"] for s_ in timing["segments"]]
PAYOFFS = [E_(b) + 0.35 for ch, (a, b) in LINES.items()]

# name: (bass midi, chord voicing midi)
C = {"E": (40, (52, 56, 59, 64, 68)), "B/D#": (39, (51, 54, 59, 63, 66)), "C#m7": (37, (49, 56, 59, 64, 68)),
     "Amaj7": (45, (52, 57, 61, 64, 68)), "A": (45, (52, 57, 61, 64, 69)), "E/G#": (44, (52, 56, 59, 64)),
     "F#m7": (42, (54, 57, 61, 64, 69)), "B7sus4": (47, (54, 59, 64, 66, 69)), "B": (47, (54, 59, 63, 66, 71)),
     "C#m": (37, (49, 56, 61, 64, 68)), "F#m": (42, (54, 57, 61, 66)), "G#sus4": (44, (51, 56, 61, 63, 68)),
     "A/E": (40, (52, 57, 61, 64, 69)), "G#m7": (44, (51, 56, 59, 63, 66)), "F#m9": (42, (52, 56, 57, 61, 64)),
     "Emaj9": (40, (51, 54, 56, 59, 63, 66))}
I_ = ["E", "B/D#", "C#m7", "Amaj7"]
II_ = ["A", "E/G#", "F#m7", "B7sus4"]
III_ = ["C#m7", "Amaj7", "E", "B"]
IV_ = ["C#m", "A", "F#m7", "G#sus4"]
V_ = ["E", "A/E", "B/D#", "E"]
VI_ = ["Amaj7", "B", "G#m7", "C#m7"]
NEXT_ROOT = {1: 45, 2: 37, 3: 37, 4: 40, 5: 45}                      # the next chapter's first chord's root (its numeral)


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12.0)


# ---------------------------------------------------------------- instruments
_CACHE = {}


def nylon(m, dur=2.2, seed=0, bright=0.5):
    """a soft nylon-string-like pluck: Karplus-Strong (a delay line with a gentle averaging low-pass in the loop), excited
    by a short, soft (low-passed) thumb burst; a warm body resonance near 110 and 220 Hz; low-passed at 2.5 kHz"""
    key = ("ny", m, round(dur, 2), seed % 4, round(bright, 2))
    if key in _CACHE:
        return _CACHE[key]
    f = hz(m)
    n = int(dur * SR)
    N = max(2, int(round(SR / f)))
    rng = np.random.default_rng(900 + seed % 4)
    burst = rng.standard_normal(N)
    burst = sosfilt(butter(2, min(0.95, (900 + 2200 * bright) / (SR / 2)), output="sos"), burst)
    damp = 0.996 ** (440.0 / max(f, 60.0)) * 0.5
    x = np.zeros(n)
    x[:N] = burst
    den = np.zeros(N + 2)
    den[0], den[N], den[N + 1] = 1.0, -damp, -damp
    out = lfilter([1.0], den, x)                                    # y[i] = x[i] + damp * (y[i-N] + y[i-N-1])
    y = out * np.clip((dur - np.arange(n) / SR) / 0.25, 0, 1)
    y = y + 0.25 * sosfilt(butter(2, [90 / (SR / 2), 260 / (SR / 2)], btype="band", output="sos"), y)
    y = sosfilt(butter(3, 2500 / (SR / 2), output="sos"), y)
    _CACHE[key] = y / (np.max(np.abs(y)) + 1e-9)
    return _CACHE[key]


def sarangi(m, dur, seed=0):
    """a warm sarangi-like bowed line: harmonics 1..12 with two soft formants (about 650 and 1,300 Hz), a glide up from a
    semitone below into the note (0.12 s), a slow 0.25 s bow attack and a 0.5 s release, a late 5.2 Hz vibrato, a little bow
    noise; low-passed at 2.2 kHz"""
    key = ("sa", m, round(dur, 2), seed % 3)
    if key in _CACHE:
        return _CACHE[key]
    f = hz(m)
    n = int(dur * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(700 + seed % 3)
    glide = 2 ** (-1.0 / 12 * np.exp(-t / 0.05))
    vib = 1 + 0.0035 * np.clip((t - 0.6) / 0.8, 0, 1) * np.sin(2 * np.pi * 5.2 * t + rng.uniform(0, 6))
    ph = 2 * np.pi * np.cumsum(f * glide * vib) / SR
    y = np.zeros(n)
    for k in range(1, 13):
        fk = f * k
        if fk > 2600:
            break
        form = 0.5 + 0.9 * math.exp(-((fk - 650) / 260) ** 2) + 0.5 * math.exp(-((fk - 1300) / 380) ** 2)
        y += np.sin(k * ph + rng.uniform(0, 6)) * form / k ** 0.9
    bow = sosfilt(butter(2, [max(300, f) / (SR / 2), 2200 / (SR / 2)], btype="band", output="sos"), rng.standard_normal(n))
    y += bow * 0.04
    env = np.minimum(1.0, (t / 0.25) ** 1.2) * np.clip((dur - t) / 0.5, 0, 1)
    y = sosfilt(butter(3, 2200 / (SR / 2), output="sos"), y * env)
    _CACHE[key] = y / (np.max(np.abs(y)) + 1e-9)
    return _CACHE[key]


def mpiano(voicing, dur=2.4, seed=0):
    """a soft muted-piano-like chord (felt hammers): each note a few partials with fast decays (the higher, the faster), a
    soft hammer thump, the notes a few ms apart; low-passed at 1.6 kHz"""
    key = ("mp", tuple(voicing), round(dur, 2), seed % 3)
    if key in _CACHE:
        return _CACHE[key]
    n = int(dur * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(1300 + seed % 3)
    y = np.zeros(n)
    for j, m in enumerate(voicing):
        f = hz(m)
        d = int(j * 0.006 * SR)
        tt = t[: n - d]
        note = np.zeros(n - d)
        for k, (p, dec) in enumerate(((1.0, 0.9), (2.0, 0.35), (3.0, 0.18), (4.01, 0.09))):
            note += np.sin(2 * np.pi * f * p * tt + rng.uniform(0, 6)) * np.exp(-tt / dec) * (0.55 ** k)
        note += sosfilt(butter(2, [80 / (SR / 2), 500 / (SR / 2)], btype="band", output="sos"),
                        rng.standard_normal(n - d)) * np.exp(-tt / 0.012) * 0.15
        y[d:] += note * (1.0 if j == 0 else 0.75)
    y *= np.minimum(1.0, t / 0.004) * np.clip((dur - t) / 0.3, 0, 1)
    y = sosfilt(butter(3, 1600 / (SR / 2), output="sos"), y)
    _CACHE[key] = y / (np.max(np.abs(y)) + 1e-9)
    return _CACHE[key]


def joint(seed=0, accent=1.0):
    """a very quiet felt-hammer tick like a rail joint: a small muffled knock (about 200 Hz) with a faint felt click"""
    key = ("jt", seed % 4, round(accent, 2))
    if key in _CACHE:
        return _CACHE[key]
    n = int(0.10 * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(1500 + seed % 4)
    f = 200.0 * (1 + 0.03 * (seed % 3 - 1))
    y = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.025) + 0.3 * np.sin(2 * np.pi * f * 2.7 * t) * np.exp(-t / 0.01)
    y += sosfilt(butter(2, [500 / (SR / 2), 1500 / (SR / 2)], btype="band", output="sos"), rng.standard_normal(n)) * np.exp(-t / 0.003) * 0.2
    y = sosfilt(butter(3, 1800 / (SR / 2), output="sos"), y * np.minimum(1.0, t / 0.001))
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
    """(chords, rail pairs a bar, piano, joint tick, sarangi) at time t in chapter ch: the arc"""
    if in_calm(t):
        return IV_, 0, False, False, True
    if ch == 1:
        return I_, 2, True, True, False
    if ch == 2:
        return II_, 2, True, True, False
    if ch == 3:
        return III_, 1, True, False, t >= T_SAR3
    if ch == 4:
        return IV_, 1, True, False, t >= (L_(62) - 0.3)
    if ch == 5:
        return V_, 2, True, True, False
    return VI_, 2, True, True, t >= T_HABITS


def main():
    n = int(DUR * SR) + 1
    G, P, SA, JT, FIN = (np.zeros((n, 2), np.float32) for _ in range(5))
    secs = sections()
    for ch, s0, s1 in secs:
        b0, bar_i = s0, 0
        while b0 < s1 - 0.2:
            chords, pairs, piano, tick, sar = plan(ch, b0 + BAR / 2)
            name = chords[bar_i % 4]
            root, voicing = C[name]
            soft = ch == 4
            gsc = 0.75 if ch == 6 else 1.0
            if sar:                                                  # the sarangi: one long chord tone a bar (the top voice,
                ln = min(BAR + 0.9, s1 - b0 + 0.9)                   # then the third on alternate bars)
                m = voicing[-1] if bar_i % 2 == 0 else voicing[-2]
                if ch == 4:
                    m -= 12 if m > 60 else 0                          # IV: low
                if not (near_line(b0, 0.30) and pairs != 0):
                    add(SA, sarangi(m, ln, bar_i), b0, 0.17 if pairs == 0 else 0.20, 0.2)
            if piano and not (near_line(b0) or near_soft(b0)):      # the muted piano: one soft chord on the bar's first beat
                add(P, mpiano(voicing[1:], 2.4, bar_i), b0, (0.22 if not soft else 0.15), -0.1)
            for k in range(pairs):                                   # the rail figure: ta-ta on beat 1 (and on beat 3)
                at = b0 + k * 2 * BEAT
                if at >= s1 - 0.3:
                    continue
                for j, dt in enumerate((0.0, BEAT / 2)):
                    tt = at + dt
                    if near_line(tt, 0.25):
                        continue
                    m = (root + 12 if j == 0 else voicing[2 + (bar_i + k) % 2]) if k == 0 else (voicing[1] if j == 0 else voicing[3])
                    g = (0.30 if j == 0 else 0.22) * gsc * (0.7 if soft else 1.0)
                    add(G, nylon(m, 2.0, bar_i + j + k, 0.45 if j == 0 else 0.35), tt, g, -0.2 + 0.15 * j)
            if soft and not near_line(b0, 0.25):                     # IV: the low string on 1 only
                add(G, nylon(root + 12, 2.4, bar_i, 0.3), b0, 0.26, -0.1)
            if tick:                                                 # the rail joint: a quiet pair on beat 4, never near a line
                for dt in (3 * BEAT, 3 * BEAT + 0.13):
                    at = b0 + dt
                    if at < s1 - 0.1 and not near_line(at, 0.2):
                        add(JT, joint(bar_i, 1.0 if dt == 3 * BEAT else 0.7), at, 0.10 if ch != 6 else 0.08, 0.3)
            b0 += BAR; bar_i += 1
    # the turns: one muted-piano chord under each payoff (the tin plates), the next chapter's root on the low string (its numeral)
    for k, ((ch, s0, s1), (ch2, t0, t1)) in enumerate(zip(secs, secs[1:])):
        add(P, mpiano(C["E"][1][1:] if ch2 != 4 else C["C#m"][1][1:], 3.0, 20 + k), PAYOFFS[k], 0.16, 0.0)
        add(G, nylon(NEXT_ROOT[ch], 2.6, 7, 0.3), t0 - 0.05, 0.34, 0.0)
    add(P, mpiano(C["Amaj7"][1][1:], 3.0, 27), E_(92) + 0.30, 0.16, 0.0)          # U6's payoff
    # the finale: Amaj7 under the lift-off, F#m9 on "Twenty-two", B7sus4 on "fourteen", Amaj7 on "hundred", Emaj9 on "all"
    marks = [(T_LIFT, "Amaj7"), (T_93, "F#m9"), (T_94, "B7sus4"), (T_95, "Amaj7"), (T_RES, "Emaj9")]
    for (ta, nm), (tb, _) in zip(marks, marks[1:] + [(DUR, None)]):
        root, voicing = C[nm]
        d = tb - ta + 1.4
        top = 68 if nm in ("Emaj9", "B7sus4") else voicing[-1]
        add(FIN, sarangi(top, min(d, DUR - ta), int(ta)), ta + 0.05, 0.20, 0.2)
        add(FIN, nylon(root + 12, min(2.6, d), int(ta), 0.3), ta, 0.36, 0.0)
        if nm != "Emaj9":
            add(FIN, mpiano(voicing[1:], min(3.2, d + 0.8), 30 + int(ta)), ta, 0.18, -0.1)
    for j, m in enumerate(C["Emaj9"][1]):                                         # the resolve: a slow strum up the chord
        add(FIN, nylon(m, 5.0, 50 + j, 0.35), T_RES + 0.09 * j, 0.13, -0.25 + 0.1 * j)
    add(FIN, nylon(40, 5.0, 3, 0.25), T_RES, 0.34, 0.0)                          # and a low E
    out = (G * 0.62 + P * 0.60 + SA * 0.50 + JT * 0.22 + FIN * 0.30).astype(np.float64)
    del G, P, SA, JT, FIN
    # after the voice ends the bed steps 4 dB down; it fades with the picture over the last 3 s
    g = np.ones(n)
    i0_, i1_ = int((E_(92) - 0.1) * SR), int((L_(93) - 0.3) * SR)         # the lift-off stays as quiet as a turn (no swell)
    g[i0_:i1_] = 10 ** (-8 / 20)
    g = smooth(g, int(0.6 * SR))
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
          f"sarangi III {T_SAR3:.2f} s, level {CALM[0][0]:.2f}-{CALM[0][1]:.2f} s, habits {T_HABITS:.2f} s, "
          f"lift-off {T_LIFT:.2f} s, Emaj9 on 'all' at {T_RES:.2f} s")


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
