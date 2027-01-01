"""The film's quiet score, synthesised (no samples, nothing to license): python3 films/L041_home_loan/make_score.py
-> audio/score.wav (48 kHz stereo). Deterministic: re-running writes the same file. Reads audio/timing.json and
audio/words.json.

THE STAIRWELL AT NIGHT's score: "a stairwell at night". A SOFT FLUGELHORN-LIKE LINE for the still moments (warm brass: additive
harmonics with a broad formant near 900 Hz, a breathy noise, a small scoop into each note, a slow late vibrato, low-passed at
2 kHz), a ROUND ELECTRIC-BASS-LIKE PULSE on the downbeats (a thumbed sine with a little second and third harmonic, under
800 Hz), SOFT HOLLOW GUITAR-LIKE CHORD SWELLS (plucked partials that decay faster the higher they are, a hollow body near
200 and 400 Hz, played with a volume swell: each chord fades IN over 0.4 s and rings away) and a QUIET CLOCK-LIKE WOODBLOCK
TICK (a small hollow knock, one on each beat: one tick per EMI, month after month), in D MAJOR at 76 beats a minute. Each
chapter is its own section (from its J numeral to its last word); in the 2.8 s turns one soft guitar swell rings under the
payoff (the U board's chalk) and the bass takes the next chapter's root as its numeral lights.
The arc: the first line is the voice alone (the score enters after it); I clear and measured (D - A/C# - Bm7 - Gmaj7, a swell
a bar, the bass on 1 and 3, the clock tick); II the tenure trade (Gmaj7 - D/F# - Em7 - A7sus4, the bass on 1, the flugelhorn's
long notes from line 33); III steady (D - Bm7 - G - A, two swells a bar, the tick); IV TURNS TO B MINOR with a SLOWER PULSE
for the tenure-creep trap (Bm - G - Em7 - F#sus4: the bass on 1 only, softer swells, no tick, the flugelhorn low), never
alarming: the 50-year stair of lines 55-58 held LEVEL (the flugelhorn alone, no new chord, the pre-duck held; mix_final.py's
steady duck key); V relieved (D - G/D - A/C# - D, the tick back, light); VI calm and practical (Gmaj7 - A - F#m7 - Bm7, the
tick; the flugelhorn's long notes for the habits, lines 88-92); the finale: Gmaj7 under the lift-off, Em9 on "Fifty" (line
93), A7sus4 on "One", Gmaj7 on "Between" (line 94), and it RESOLVES WARMLY to Dmaj9 on "early" (the end of line 94): a slow
swell up the chord, a low D and the flugelhorn's A, held, 4 dB lower once the voice ends, fading with the picture.
Not L040's handpan, viola and clay pot (A major, 72), not L039's vibraphone, upright bass and brushes (B-flat major, 84), not
L038's muted plucks, harmonium, bansuri and shaker (G major, 92), not L037's celesta / music-box bells over strings (F major,
64), not L036's clarinet and muted bass (E minor, 72), not L035's muted piano, cello drone and pizzicato (A minor to C major,
78), not L034's kalimba, pad and sub-bass (E-flat major, 96), not L033's kantele, reed organ and bowed drone (D Dorian, 66),
not L032's tanpura and santoor (80), not L031's steel guitar (70: here the guitar never picks, it only swells), not L030's 6/8
electric piano, not L029's mallet bells, not L028's arpeggio with felt piano, not L027's wooden mallet ostinato, not L026's
3/4, not L025's circuit pulse. Calm, never dramatic or anthemic: no drums, no big swell; nothing harsh; energy above 4 kHz
negligible (low-passed at 3.2 kHz).
Vocal care (L031-L040's method): an 8 dB pre-duck from 0.35 s before every line; under every word the band above 650 Hz steps
down a further 20 dB; under a soft word (its 1-4 kHz energy 7 dB under the median word's) the whole bed 12 dB lower still; no
new chord attack in the 0.45 s before a line starts or near a soft word.
    python3 films/L041_home_loan/mix_final.py --project films/L041_home_loan --music audio/score.wav \\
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
from scipy.signal import butter, sosfilt, sosfiltfilt

HERE = pathlib.Path(__file__).resolve().parent
SR = 48000
BPM = 76.0
BEAT = 60.0 / BPM
BAR = 4 * BEAT
LP = 3200.0

timing = json.loads((HERE / "audio" / "timing.json").read_text())
words = json.loads((HERE / "audio" / "words.json").read_text())["lines"]
DUR = timing["total_duration"]
seg = {s_["id"]: s_ for s_ in timing["segments"]}
L_ = lambda i: seg[i]["start"]                                       # noqa: E731
E_ = lambda i: seg[i]["end"]                                         # noqa: E731
LINES = {1: (1, 26), 2: (27, 38), 3: (39, 51), 4: (52, 65), 5: (66, 75), 6: (76, 92)}


def W_(i, word, nth=0):
    ws = seg[i]["vo"].split()
    hits = [k for k, w in enumerate(ws) if word.lower() in re.sub(r"[^\w'-]", "", w.lower())]
    return words[str(i)][hits[nth]][0]


T_LIFT = E_(92) + 1.30                                               # the lift-off begins (finale.py t_go)
T_93F = W_(93, "Fifty") - 0.05                                       # Em9 on "Fifty"
T_93O = W_(93, "One") - 0.05                                         # A7sus4 on "One"
T_94B = W_(94, "Between") - 0.05                                     # Gmaj7 on "Between"
T_RES = W_(94, "early") - 0.05                                       # the resolve: Dmaj9 on "early" (the film's last word)
T_FLUG2 = L_(33) - 0.30                                              # II: the flugelhorn enters (the rate grid, the RBI's cap)
T_HABITS = L_(88) - 0.30                                             # VI: the habits (the flugelhorn's long notes)
CALM = [(L_(55) - 0.35, E_(58) + 0.05)]                              # level: IV's 50-year stair (never alarming)
STARTS = [s_["start"] for s_ in timing["segments"]]
PAYOFFS = [E_(b) + 0.35 for ch, (a, b) in LINES.items()]

# name: (bass midi, guitar voicing midi)
C = {"D": (38, (50, 57, 62, 66, 69)), "A/C#": (37, (49, 57, 61, 64, 69)), "Bm7": (35, (47, 54, 57, 62, 66)),
     "Gmaj7": (43, (55, 59, 62, 66, 71)), "D/F#": (42, (54, 57, 62, 66)), "Em7": (40, (52, 55, 59, 62, 67)),
     "A7sus4": (45, (52, 57, 62, 64, 67)), "A": (45, (52, 57, 61, 64, 69)), "G": (43, (55, 59, 62, 67)),
     "G/D": (38, (55, 59, 62, 67)), "Bm": (35, (54, 59, 62, 66)), "F#sus4": (42, (54, 59, 61, 66)),
     "F#m7": (42, (52, 57, 61, 64)), "Em9": (40, (54, 55, 59, 62, 66)), "Dmaj9": (38, (54, 57, 61, 64, 69))}
I_ = ["D", "A/C#", "Bm7", "Gmaj7"]
II_ = ["Gmaj7", "D/F#", "Em7", "A7sus4"]
III_ = ["D", "Bm7", "G", "A"]
IV_ = ["Bm", "G", "Em7", "F#sus4"]
V_ = ["D", "G/D", "A/C#", "D"]
VI_ = ["Gmaj7", "A", "F#m7", "Bm7"]
NEXT_ROOT = {1: 43, 2: 38, 3: 35, 4: 38, 5: 43}                      # the next chapter's first chord's root (its numeral)


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12.0)


# ---------------------------------------------------------------- instruments
_CACHE = {}


def flugel(m, dur, seed=0):
    """a soft flugelhorn-like note: harmonics 1..10 (about 1/k, a broad formant near 900 Hz), a breathy noise, a 20-cent scoop
    into the note, a slow 0.14 s attack and a 0.45 s release, a gentle 4.8 Hz vibrato that comes in late, low-passed at 2 kHz"""
    key = ("fl", m, round(dur, 2), seed % 3)
    if key in _CACHE:
        return _CACHE[key]
    f = hz(m)
    n = int(dur * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(700 + seed % 3)
    scoop = 2 ** (-0.20 / 12 * np.exp(-t / 0.06))
    vib = 1 + 0.0025 * np.clip((t - 0.55) / 0.9, 0, 1) * np.sin(2 * np.pi * 4.8 * t + rng.uniform(0, 6))
    ph = 2 * np.pi * np.cumsum(f * scoop * vib) / SR
    y = np.zeros(n)
    for k in range(1, 11):
        fk = f * k
        if fk > 2400:
            break
        form = 0.6 + 0.9 * math.exp(-((fk - 900) / 450) ** 2)
        y += np.sin(k * ph + rng.uniform(0, 6)) * form / k ** 1.1
    breath = sosfilt(butter(2, [max(200, f * 0.9) / (SR / 2), 2400 / (SR / 2)], btype="band", output="sos"), rng.standard_normal(n))
    y += breath * 0.05 * (0.6 + 0.4 * np.exp(-t / 0.2))
    env = np.minimum(1.0, (t / 0.14) ** 1.4) * np.clip((dur - t) / 0.45, 0, 1)
    y = sosfilt(butter(3, 2000 / (SR / 2), output="sos"), y * env)
    _CACHE[key] = y / (np.max(np.abs(y)) + 1e-9)
    return _CACHE[key]


def ebass(m, dur=1.6, seed=0):
    """a round electric-bass-like note: a thumbed sine with a little second and third harmonic, a soft thumb thump, a quick
    attack and a 0.9 s decay, under 800 Hz"""
    key = ("eb", m, round(dur, 2), seed % 2)
    if key in _CACHE:
        return _CACHE[key]
    f = hz(m)
    n = int(dur * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(300 + seed % 2)
    ph = 2 * np.pi * f * t
    y = (np.sin(ph) + 0.22 * np.sin(2 * ph + 0.3) + 0.06 * np.sin(3 * ph + 0.9)) * np.exp(-t / 0.9)
    y += sosfilt(butter(2, [60 / (SR / 2), 400 / (SR / 2)], btype="band", output="sos"), rng.standard_normal(n)) * np.exp(-t / 0.01) * 0.12
    y *= np.minimum(1.0, t / 0.006) * np.clip((dur - t) / 0.25, 0, 1)
    y = sosfilt(butter(3, 800 / (SR / 2), output="sos"), y)
    _CACHE[key] = y / (np.max(np.abs(y)) + 1e-9)
    return _CACHE[key]


def gnote(m, dur=3.0, seed=0):
    """one hollow guitar-like string: partials 1..9 that decay faster the higher they are, a hollow body near 200 and 400
    Hz, a soft pick noise, low-passed at 2.4 kHz (the swell envelope is applied by the chord)"""
    key = ("gn", m, round(dur, 2), seed % 3)
    if key in _CACHE:
        return _CACHE[key]
    f = hz(m)
    n = int(dur * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(1100 + seed % 3)
    y = np.zeros(n)
    for k in range(1, 10):
        fk = f * k * (1 + 0.0004 * k * k)
        if fk > 2600:
            break
        body = 1.0 + 0.7 * math.exp(-((fk - 210) / 90) ** 2) + 0.5 * math.exp(-((fk - 420) / 140) ** 2)
        y += np.sin(2 * np.pi * fk * t + rng.uniform(0, 6)) * np.exp(-t / (2.2 / k ** 0.8)) * body / k
    y *= np.clip((dur - t) / 0.4, 0, 1)
    y = sosfilt(butter(3, 2400 / (SR / 2), output="sos"), y)
    _CACHE[key] = y / (np.max(np.abs(y)) + 1e-9)
    return _CACHE[key]


def swell(voicing, dur=3.4, seed=0, rise=0.40, roll=0.03):
    """a soft hollow guitar-like chord swell: the strings rolled lightly (roll s apart), the whole chord faded IN over `rise`
    seconds (a volume-pedal swell, no attack), then ringing away"""
    key = ("sw", tuple(voicing), round(dur, 2), seed % 3, round(rise, 2))
    if key in _CACHE:
        return _CACHE[key]
    n = int((dur + roll * len(voicing)) * SR)
    y = np.zeros(n)
    for j, m in enumerate(voicing):
        g = gnote(m, dur, seed + j)
        i = int(j * roll * SR)
        y[i:i + len(g)] += g[: n - i] * (0.9 if j == 0 else 0.75)
    t = np.arange(n) / SR
    y *= (np.sin(np.pi / 2 * np.clip(t / rise, 0, 1)) ** 2)
    _CACHE[key] = y / (np.max(np.abs(y)) + 1e-9)
    return _CACHE[key]


def clock(seed=0, accent=1.0):
    """one quiet clock-like woodblock tick: a small hollow knock (about 620 Hz, 30 ms) and a faint click"""
    key = ("ck", seed % 4, round(accent, 2))
    if key in _CACHE:
        return _CACHE[key]
    n = int(0.12 * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(1500 + seed % 4)
    f = 620.0 * (1 + 0.03 * (seed % 3 - 1))
    y = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.03) + 0.35 * np.sin(2 * np.pi * f * 2.3 * t) * np.exp(-t / 0.012)
    y += sosfilt(butter(2, [800 / (SR / 2), 2000 / (SR / 2)], btype="band", output="sos"), rng.standard_normal(n)) * np.exp(-t / 0.004) * 0.25
    y = sosfilt(butter(3, 2200 / (SR / 2), output="sos"), y * np.minimum(1.0, t / 0.0008))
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
    """(chords, guitar swells a bar, bass beats, clock tick, flugelhorn) at time t in chapter ch: the arc"""
    if in_calm(t):
        return IV_, 0, (), False, True
    if ch == 1:
        return I_, 1, (0, 2), True, False
    if ch == 2:
        return II_, 1, (0,), False, t >= T_FLUG2
    if ch == 3:
        return III_, 2, (0, 2), True, False
    if ch == 4:
        return IV_, 1, (0,), False, t >= (L_(59) - 0.3)
    if ch == 5:
        return V_, 2, (0, 2), True, False
    return VI_, 1, (0, 2), True, t >= T_HABITS


def main():
    n = int(DUR * SR) + 1
    G, B_, FL, CK, FIN = (np.zeros((n, 2), np.float32) for _ in range(5))
    secs = sections()
    for ch, s0, s1 in secs:
        b0, bar_i = s0, 0
        while b0 < s1 - 0.2:
            chords, sw, bass, tick, flg = plan(ch, b0 + BAR / 2)
            name = chords[bar_i % 4]
            root, voicing = C[name]
            soft = ch == 4
            if flg:                                                  # the flugelhorn: one long chord tone a bar (the top
                ln = min(BAR + 0.8, s1 - b0 + 0.8)                   # voice, then the third on alternate bars)
                m = voicing[-1] if bar_i % 2 == 0 else voicing[-2]
                if ch == 4:
                    m -= 12 if m > 64 else 0                          # IV: low
                gf = 0.30 if sw == 0 else 0.20
                if not (near_line(b0, 0.30) and sw != 0):
                    add(FL, flugel(m, ln, bar_i), b0, gf, 0.18)
            for k in range(sw):                                      # the guitar swells (no attack: they fade in)
                at = b0 + k * 2 * BEAT
                if at >= s1 - 0.4 or near_line(at) or near_soft(at):
                    continue
                add(G, swell(voicing, 3.4, bar_i + k), at, (0.24 if k == 0 else 0.17) * (0.7 if soft else 1.0), -0.15 + 0.1 * k)
            for bt in bass:                                          # the bass on the downbeats (root, then the fifth)
                at = b0 + bt * BEAT
                if at >= s1 - 0.2 or near_line(at, 0.25):
                    continue
                m = root if bt == 0 else root + 7
                add(B_, ebass(m, 1.6 if bt == 0 else 1.2, bar_i), at, (0.50 if bt == 0 else 0.36) * (0.8 if soft else 1.0), 0.0)
            if tick:                                                 # one quiet tick a beat (one EMI a month), never near a line
                for bt in range(4):
                    at = b0 + bt * BEAT
                    if at < s1 - 0.1 and not near_line(at, 0.2):
                        add(CK, clock(bt + bar_i, 1.0 if bt == 0 else 0.7), at, 0.08 if ch != 6 else 0.065, 0.3)
            b0 += BAR; bar_i += 1
    # the turns: one soft guitar swell under each payoff (the chalk), the next chapter's root on the bass (its numeral)
    for k, ((ch, s0, s1), (ch2, t0, t1)) in enumerate(zip(secs, secs[1:])):
        add(G, swell(C["D"][1] if ch2 != 4 else C["Bm"][1], 3.6, 20 + k, rise=0.55), PAYOFFS[k], 0.16, 0.0)
        add(B_, ebass(NEXT_ROOT[ch], 2.0, 7), t0 - 0.05, 0.40, 0.0)
    add(G, swell(C["Gmaj7"][1], 3.6, 27, rise=0.55), E_(92) + 0.30, 0.16, 0.0)    # U6's payoff
    # the finale: Gmaj7 under the lift-off, Em9 on "Fifty", A7sus4 on "One", Gmaj7 on "Between", Dmaj9 on "early"
    marks = [(T_LIFT, "Gmaj7"), (T_93F, "Em9"), (T_93O, "A7sus4"), (T_94B, "Gmaj7"), (T_RES, "Dmaj9")]
    for (ta, nm), (tb, _) in zip(marks, marks[1:] + [(DUR, None)]):
        root, voicing = C[nm]
        d = tb - ta + 1.4
        top = 69 if nm in ("Dmaj9", "A7sus4") else voicing[-1]
        add(FIN, flugel(top, min(d, DUR - ta), int(ta)), ta + 0.05, 0.20, 0.18)
        add(FIN, ebass(root, min(2.4, d), int(ta)), ta, 0.42, 0.0)
        if nm != "Dmaj9":
            add(FIN, swell(voicing, min(4.0, d + 1.0), 30 + int(ta), rise=0.6), ta, 0.16, -0.1)
    add(FIN, swell(C["Dmaj9"][1] + (74,), 6.0, 50, rise=0.9, roll=0.16), T_RES, 0.22, 0.0)   # the resolve: a slow swell up
    add(FIN, ebass(26, 4.0, 3), T_RES, 0.40, 0.0)                                        # and a low D
    out = (G * 0.70 + B_ * 0.55 + FL * 0.50 + CK * 0.22 + FIN * 0.80).astype(np.float64)
    del G, B_, FL, CK, FIN
    # after the voice ends the bed steps 4 dB down; it fades with the picture over the last 3 s
    g = np.ones(n)
    t_v = E_(94)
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
          f"flugelhorn II {T_FLUG2:.2f} s, level {CALM[0][0]:.2f}-{CALM[0][1]:.2f} s, habits {T_HABITS:.2f} s, "
          f"lift-off {T_LIFT:.2f} s, Dmaj9 on 'early' at {T_RES:.2f} s")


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
