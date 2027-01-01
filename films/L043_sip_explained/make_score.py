"""The film's quiet score, synthesised (no samples, nothing to license): python3 films/L043_sip_explained/make_score.py
-> audio/score.wav (48 kHz stereo). Deterministic: re-running writes the same file. Reads audio/timing.json and
audio/words.json.

THE GODOWN AT DUSK's score: "a godown at dusk". SLOW HARP-LIKE ARPEGGIOS (long-decay plucked strings: Karplus-Strong with a
near-lossless loop, a soft finger, a wooden soundboard resonance, under 2.8 kHz) rising through each bar's chord; a BREATHY
LOW-WHISTLE-LIKE MELODY for the still moments (a sine with faint 2nd / 3rd partials and soft breath noise around the note, a slow
attack, a gentle late vibrato, under 2 kHz); a BOWED DOUBLE-BASS-LIKE PEDAL under the chapter turns (low harmonics with a little
rosin, a slow bow, under 900 Hz) on the next chapter's root; and a SOFT, LOW HAND-DRUM THUMP on beat 1, like a sack set down on
dunnage (a pitched 80 Hz skin with a short felt noise, under 800 Hz); in A MAJOR at 74 beats a minute. Each chapter is its own
section (from its J numeral to its last word).
The arc: the first line is the voice alone (the score enters after it); I curious and warm (A - E/G# - F#m7 - Dmaj7, the full
arpeggio up and back, the thump); II the same warmth (D - A/C# - Bm7 - E7sus4); III thoughtful (F#m7 - Dmaj7 - A - E, the
arpeggio halved, the whistle's long notes, the thump softer); IV TURNS TO F-SHARP MINOR WITH FEWER NOTES for the falls (F#m - D -
Bm7 - C#sus4: three notes a bar, no thump, the whistle low), never sad or alarming (no minor-key swell, the same level); V steady
(A - D/A - E/G# - A, the arpeggio and the thump back); VI calm and practical (Dmaj7 - E - C#m7 - F#m7, the whistle for the habits
from line 87); the finale: Dmaj7 under the lift-off (held 8 dB down: no swell), Bm9 on "forty" (line 94), E7sus4 on "eleven"
(line 95), and it RESOLVES WARMLY to Amaj9 on "all" (line 96): a slow harp roll up the chord, a low A on the bass, the
whistle's C#, held, 4 dB lower once the voice ends, fading with the picture.
Not L042's nylon-string figure in a two-beat rail rhythm, sarangi line, muted piano and felt-hammer tick (E major, 88), not L041's
flugelhorn, electric bass, guitar swells and woodblock (D major, 76), not L040's handpan, viola and clay pot (A major, 72: here
harp arpeggios, a low whistle, a bowed bass pedal and a hand drum, 74), not L039's vibraphone, upright bass and brushes, not
L038's bansuri (a flute with ornaments: this whistle is plain, breathy and low), not L037's celesta bells, L036's clarinet, L035's
piano and pizzicato, L034's kalimba, L033's kantele (short plucks: the harp here rings long), L032's tanpura and santoor, L031's
steel guitar, L030-L025. Calm, never dramatic or anthemic: no big swell, no drum kit; nothing harsh; energy above 4 kHz
negligible (low-passed at 3.0 kHz).
Vocal care (L031-L042's method): an 8 dB pre-duck from 0.35 s before every line; under every word the band above 650 Hz steps
down a further 20 dB; under a soft word (its 1-4 kHz energy 7 dB under the median word's) the whole bed 12 dB lower still; no
new attack in the 0.45 s before a line starts or near a soft word.
    python3 films/L043_sip_explained/mix_final.py --project films/L043_sip_explained --music audio/score.wav \\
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
BPM = 74.0
BEAT = 60.0 / BPM
BAR = 4 * BEAT
LP = 3000.0

timing = json.loads((HERE / "audio" / "timing.json").read_text())
words = json.loads((HERE / "audio" / "words.json").read_text())["lines"]
DUR = timing["total_duration"]
seg = {s_["id"]: s_ for s_ in timing["segments"]}
L_ = lambda i: seg[i]["start"]                                       # noqa: E731
E_ = lambda i: seg[i]["end"]                                         # noqa: E731
LINES = {1: (1, 24), 2: (25, 40), 3: (41, 53), 4: (54, 66), 5: (67, 77), 6: (78, 93)}


def W_(i, word, nth=0):
    ws = seg[i]["vo"].split()
    hits = [k for k, w in enumerate(ws) if word.lower() in re.sub(r"[^\w'-]", "", w.lower())]
    return words[str(i)][hits[nth]][0]


T_LIFT = E_(93) + 1.35                                               # the lift-off begins (finale.py t_go)
T_94 = W_(94, "forty") - 0.05                                        # Bm9 on "forty"
T_95 = W_(95, "eleven") - 0.05                                       # E7sus4 on "eleven"
T_RES = W_(96, "all") - 0.05                                         # the resolve: Amaj9 on "all"
T_WH3 = L_(41) - 0.30                                                # III: the whistle enters
T_HABITS = L_(87) - 0.30                                             # VI: the habits (the whistle's long notes)
CALM = []                                                            # (no held span in this film)
STARTS = [s_["start"] for s_ in timing["segments"]]
PAYOFFS = [E_(b) + 0.35 for ch, (a, b) in LINES.items()]

# name: (bass midi, chord voicing midi) in A major / F-sharp minor
C = {"A": (45, (57, 61, 64, 69, 73)), "E/G#": (44, (56, 59, 64, 68, 71)), "F#m7": (42, (57, 61, 64, 66, 69)),
     "Dmaj7": (38, (57, 61, 62, 66, 69)), "D": (38, (57, 62, 66, 69, 74)), "A/C#": (37, (57, 61, 64, 69, 73)),
     "Bm7": (47, (57, 59, 62, 66, 69)), "E7sus4": (40, (56, 59, 62, 64, 69)), "E": (40, (56, 59, 64, 68, 71)),
     "F#m": (42, (57, 61, 66, 69)), "C#sus4": (37, (56, 61, 66, 68)), "D/A": (45, (57, 62, 66, 69, 74)),
     "C#m7": (37, (56, 59, 64, 68, 71)), "Bm9": (47, (57, 59, 61, 62, 66)), "Amaj9": (45, (56, 59, 61, 64, 68, 71))}
I_ = ["A", "E/G#", "F#m7", "Dmaj7"]
II_ = ["D", "A/C#", "Bm7", "E7sus4"]
III_ = ["F#m7", "Dmaj7", "A", "E"]
IV_ = ["F#m", "D", "Bm7", "C#sus4"]
V_ = ["A", "D/A", "E/G#", "A"]
VI_ = ["Dmaj7", "E", "C#m7", "F#m7"]
NEXT_ROOT = {1: 38, 2: 42, 3: 42, 4: 45, 5: 38}                      # the next chapter's first chord's root (the bass pedal)


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12.0)


# ---------------------------------------------------------------- instruments
_CACHE = {}


def harp(m, dur=3.2, seed=0, bright=0.5):
    """a harp-like pluck that rings long: Karplus-Strong with a near-lossless loop (a long decay), excited by a soft finger
    (a short low-passed burst, plucked a third of the way along: the burst minus its delayed copy), a wooden soundboard
    resonance near 180 and 400 Hz; low-passed at 2.8 kHz"""
    key = ("hp", m, round(dur, 2), seed % 4, round(bright, 2))
    if key in _CACHE:
        return _CACHE[key]
    f = hz(m)
    n = int(dur * SR)
    N = max(2, int(round(SR / f)))
    rng = np.random.default_rng(300 + seed % 4)
    burst = rng.standard_normal(N)
    burst = sosfilt(butter(2, min(0.95, (700 + 2000 * bright) / (SR / 2)), output="sos"), burst)
    burst = burst - np.roll(burst, N // 3)
    damp = 0.9985 ** (440.0 / max(f, 60.0)) * 0.5
    x = np.zeros(n)
    x[:N] = burst
    den = np.zeros(N + 2)
    den[0], den[N], den[N + 1] = 1.0, -damp, -damp
    out = lfilter([1.0], den, x)
    y = out * np.clip((dur - np.arange(n) / SR) / 0.6, 0, 1)
    y = y + 0.2 * sosfilt(butter(2, [150 / (SR / 2), 450 / (SR / 2)], btype="band", output="sos"), y)
    y = sosfilt(butter(3, 2800 / (SR / 2), output="sos"), y)
    _CACHE[key] = y / (np.max(np.abs(y)) + 1e-9)
    return _CACHE[key]


def whistle(m, dur, seed=0):
    """a breathy low-whistle-like tone: a sine with faint 2nd and 3rd partials, soft breath noise band-passed around the
    note, a slow 0.3 s attack and a 0.6 s release, a gentle late 4.8 Hz vibrato; low-passed at 2 kHz"""
    key = ("wh", m, round(dur, 2), seed % 3)
    if key in _CACHE:
        return _CACHE[key]
    f = hz(m)
    n = int(dur * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(500 + seed % 3)
    vib = 1 + 0.003 * np.clip((t - 0.7) / 0.8, 0, 1) * np.sin(2 * np.pi * 4.8 * t + rng.uniform(0, 6))
    ph = 2 * np.pi * np.cumsum(f * vib) / SR
    y = np.sin(ph) + 0.08 * np.sin(2 * ph + 0.3) + 0.03 * np.sin(3 * ph + 0.7)
    br = sosfilt(butter(2, [max(200, f * 0.8) / (SR / 2), min(1900, f * 1.6) / (SR / 2)], btype="band", output="sos"),
                 rng.standard_normal(n))
    y += br * 0.10 * (1 + 0.5 * np.exp(-t / 0.25))
    env = np.minimum(1.0, (t / 0.3) ** 1.4) * np.clip((dur - t) / 0.6, 0, 1)
    y = sosfilt(butter(3, 2000 / (SR / 2), output="sos"), y * env)
    _CACHE[key] = y / (np.max(np.abs(y)) + 1e-9)
    return _CACHE[key]


def dbass(m, dur, seed=0):
    """a bowed double-bass-like pedal: harmonics 1..8 falling off, a little rosin noise, a slow 0.5 s bow and a 0.8 s
    release; low-passed at 900 Hz"""
    key = ("db", m, round(dur, 2), seed % 3)
    if key in _CACHE:
        return _CACHE[key]
    f = hz(m)
    n = int(dur * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(800 + seed % 3)
    ph = 2 * np.pi * f * t * (1 + 0.0015 * np.sin(2 * np.pi * 4.2 * t))
    y = np.zeros(n)
    for k in range(1, 9):
        y += np.sin(k * ph + rng.uniform(0, 6)) / k ** 1.3
    y += sosfilt(butter(2, [max(80, f) / (SR / 2), 700 / (SR / 2)], btype="band", output="sos"), rng.standard_normal(n)) * 0.05
    env = np.minimum(1.0, (t / 0.5) ** 1.2) * np.clip((dur - t) / 0.8, 0, 1)
    y = sosfilt(butter(3, 900 / (SR / 2), output="sos"), y * env)
    _CACHE[key] = y / (np.max(np.abs(y)) + 1e-9)
    return _CACHE[key]


def thump(seed=0, accent=1.0):
    """a soft, low hand-drum thump like a sack set down on dunnage: a pitched skin (about 80 Hz, falling a little) with a
    short felt noise; low-passed at 800 Hz"""
    key = ("th", seed % 4, round(accent, 2))
    if key in _CACHE:
        return _CACHE[key]
    n = int(0.5 * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(1100 + seed % 4)
    f = 80.0 * (1 + 0.03 * (seed % 3 - 1))
    y = np.sin(2 * np.pi * np.cumsum(f * (1 + 0.25 * np.exp(-t / 0.03))) / SR) * np.exp(-t / 0.16)
    y += sosfilt(butter(2, [120 / (SR / 2), 600 / (SR / 2)], btype="band", output="sos"), rng.standard_normal(n)) * np.exp(-t / 0.02) * 0.25
    y = sosfilt(butter(3, 800 / (SR / 2), output="sos"), y * np.minimum(1.0, t / 0.002))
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
    """(chords, arpeggio notes a bar, thump, whistle) at time t in chapter ch: the arc"""
    if ch == 1:
        return I_, 8, 1.0, False
    if ch == 2:
        return II_, 8, 1.0, False
    if ch == 3:
        return III_, 4, 0.7, t >= T_WH3
    if ch == 4:
        return IV_, 3, 0.0, t >= (L_(57) - 0.3)
    if ch == 5:
        return V_, 8, 1.0, False
    return VI_, 6, 0.8, t >= T_HABITS


def main():
    n = int(DUR * SR) + 1
    H, WH, DB, TH, FIN = (np.zeros((n, 2), np.float32) for _ in range(5))
    secs = sections()
    for ch, s0, s1 in secs:
        b0, bar_i = s0, 0
        while b0 < s1 - 0.2:
            chords, notes, thk, wh = plan(ch, b0 + BAR / 2)
            name = chords[bar_i % 4]
            root, voicing = C[name]
            if wh:                                                   # the whistle: one long chord tone a bar (the top voice,
                ln = min(BAR + 1.0, s1 - b0 + 1.0)                   # then the one under it on alternate bars)
                m = voicing[-1] if bar_i % 2 == 0 else voicing[-2]
                if ch == 4:
                    m -= 12 if m > 64 else 0                          # IV: low
                if not near_line(b0, 0.30):
                    add(WH, whistle(m, ln, bar_i), b0, 0.20, 0.15)
            # the harp: an arpeggio up the chord (and back down in I, II, V), eighth notes from beat 1; fewer notes in III / IV
            seq = [root + 12] + list(voicing)
            if notes == 8:
                seq = seq[:5] + seq[3:0:-1]
            seq = seq[:notes]
            step = BEAT / 2 if notes >= 6 else (BEAT if notes == 4 else BEAT * 1.2)
            for j, m in enumerate(seq):
                at = b0 + j * step
                if at >= s1 - 0.3 or near_line(at, 0.25) or (j == 0 and near_soft(at)):
                    continue
                g = (0.30 if j == 0 else 0.20) * (0.8 if ch == 4 else 1.0) * (0.85 if ch == 6 else 1.0)
                add(H, harp(m, 3.4, bar_i + j, 0.45 if j == 0 else 0.35), at, g, -0.25 + 0.5 * j / max(1, len(seq) - 1))
            if thk > 0 and not near_line(b0, 0.3):                    # the hand drum on beat 1, like a sack set down
                add(TH, thump(bar_i, 1.0), b0, 0.16 * thk, -0.05)
            b0 += BAR; bar_i += 1
    # the turns: a bowed bass pedal on the next chapter's root from the payoff through the numeral; a harp chord under the payoff
    for k, ((ch, s0, s1), (ch2, t0, t1)) in enumerate(zip(secs, secs[1:])):
        add(DB, dbass(NEXT_ROOT[ch], t0 - PAYOFFS[k] + 1.6, k), PAYOFFS[k] - 0.2, 0.30, 0.0)
        for j, m in enumerate(C["A" if ch2 != 4 else "F#m"][1][:4]):
            add(H, harp(m, 3.0, 20 + k + j, 0.3), PAYOFFS[k] + 0.07 * j, 0.12, -0.2 + 0.13 * j)
    add(DB, dbass(38, 2.6, 7), E_(93) + 0.15, 0.26, 0.0)                          # U6's payoff (D: the lift-off's chord)
    # the finale: Dmaj7 under the lift-off, Bm9 on "forty", E7sus4 on "eleven", Amaj9 on "all"
    marks = [(T_LIFT, "Dmaj7"), (T_94, "Bm9"), (T_95, "E7sus4"), (T_RES, "Amaj9")]
    for (ta, nm), (tb, _) in zip(marks, marks[1:] + [(DUR, None)]):
        root, voicing = C[nm]
        d = tb - ta + 1.4
        top = 61 if nm == "Amaj9" else voicing[-1]
        add(FIN, whistle(top, min(d, DUR - ta), int(ta)), ta + 0.05, 0.20, 0.15)
        add(FIN, dbass(root if root < 44 else root - 12, min(d, DUR - ta), int(ta)), ta, 0.22, 0.0)
        if nm != "Amaj9":
            for j, m in enumerate(voicing[:4]):
                add(FIN, harp(m, min(3.2, d + 0.8), 30 + int(ta) + j, 0.3), ta + 0.08 * j, 0.14, -0.2 + 0.13 * j)
    for j, m in enumerate(C["Amaj9"][1]):                                         # the resolve: a slow harp roll up the chord
        add(FIN, harp(m, 5.0, 50 + j, 0.35), T_RES + 0.11 * j, 0.13, -0.25 + 0.1 * j)
    add(FIN, harp(45, 5.0, 3, 0.25), T_RES, 0.30, 0.0)                           # and a low A
    out = (H * 0.62 + WH * 0.55 + DB * 0.45 + TH * 0.45 + FIN * 0.32).astype(np.float64)
    del H, WH, DB, TH, FIN
    # the lift-off stays as quiet as a turn (no swell); after the voice ends the bed steps 4 dB down; it fades over the last 3 s
    g = np.ones(n)
    i0_, i1_ = int((E_(93) - 0.1) * SR), int((L_(94) - 0.3) * SR)
    g[i0_:i1_] = 10 ** (-8 / 20)
    g = smooth(g, int(0.6 * SR))
    t_v = E_(96)
    j0, j1 = int(t_v * SR), int((t_v + 1.5) * SR)
    g[j0:j1] = np.linspace(1.0, 0.63, j1 - j0); g[j1:] = 0.63
    k0 = int((DUR - 3.0) * SR)
    g[k0:] *= np.cos(np.linspace(0, math.pi / 2, n - k0)) ** 2
    out *= g[:, None]
    out = np.tanh(out * 1.2) / np.tanh(1.2)
    # a gentle pre-duck: 8 dB down while the narrator speaks (from 0.35 s before a line, ramps of 0.15 s)
    pre = np.ones(n)
    for s_ in timing["segments"]:
        a_, b_ = int((s_["start"] - 0.35) * SR), int((s_["end"] + 0.05) * SR)
        pre[max(0, a_):max(0, b_)] = 10 ** (-8 / 20)
    pre = smooth(pre, int(0.15 * SR))
    out *= pre[:, None]
    # soft words: the whole bed 12 dB lower under them
    dip = np.ones(n)
    for a_, b_ in soft_words(7.0):
        i0_, i1_ = int((a_ - 0.08) * SR), int((b_ + 0.05) * SR)
        dip[max(0, i0_):i1_] = 10 ** (-12 / 20)
    out *= smooth(dip, int(0.06 * SR))[:, None]
    # under every word the bed's upper band (above 650 Hz) steps down a further 20 dB
    gate = np.ones(n)
    for s_ in timing["segments"]:
        a_, b_ = int((s_["start"] - 0.3) * SR), int((s_["end"] + 0.1) * SR)
        gate[max(0, a_):max(0, b_)] = 10 ** (-20 / 20)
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
          f"whistle III {T_WH3:.2f} s, habits {T_HABITS:.2f} s, lift-off {T_LIFT:.2f} s, Amaj9 on 'all' at {T_RES:.2f} s")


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
