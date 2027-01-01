"""The film's quiet score, synthesised (no samples, nothing to license): python3 films/L044_nirma/make_score.py
-> audio/score.wav (48 kHz stereo). Deterministic: re-running writes the same file. Reads audio/timing.json and
audio/words.json.

THE SALT WORKS AT NOON's score: "the salt works at noon". A RUBAB-LIKE PLUCKED LUTE FIGURE (Karplus-Strong with a bright, short
plectrum attack, a skin-bellied body resonance near 250 and 900 Hz, a short ring, low-passed under 3 kHz); a SOFT ACCORDION-LIKE
REED PAD (two dry reeds a hair apart, a slow bellows swell, under 2 kHz) that swells at the chapter turns; a LOW TABLA-BAYAN-LIKE
PULSE on beats 1 and 3 (a low skin with the bayan's gentle upward pitch glide, 62 -> 88 Hz, under 700 Hz); and a GLASSY SHIMMER
(soft two-operator bell tones, under 3 kHz) only at the turns; in C MIXOLYDIAN at 82 beats a minute. Each chapter is its own
section (from its J numeral to its last word).
The arc: the first line is the voice alone (the score enters after it); I bright and curious (C - Bb - F - C, the lute figure up and
back in eighths, the bayan on 1 and 3); II the same brightness (F - C/E - Gm7 - C); III curious (C - Gm7 - Bb - F, six notes a bar);
IV steady and building (Fmaj7 - C - Bb - Csus4, the reed pad entering under the lute); V steady and building (C - F/C - Bb/C - C,
the full figure, the pad, the pulse); VI A THOUGHTFUL TURN TO A MINOR WITH FEWER NOTES (Am - Fmaj7 - C - G: four notes a bar, the
pulse on beat 1 only, the pad low), never sad or alarming (the same level, no minor swell); the finale: F under the lift-off (held
8 dB down: no swell), Dm7 on "first" (line 92), G7sus4 on "outsold" (line 93), and it RESOLVES WARMLY to Cadd9 on "cost" (line
94): a slow lute roll up the chord, a low C on the reed, held, 4 dB lower once the voice ends, fading over the last 3 s.
Not L043's harp arpeggios, low whistle, bowed bass and hand drum (A major, 74), not L042's nylon-string figure, sarangi, muted
piano and felt tick (E major, 88), not L041's flugelhorn, electric bass, guitar swells and woodblock (D major, 76), not L040's
handpan and viola (A major, 72), L039's vibraphone, L038's bansuri and shaker (G major, 92), L037's celesta, L036's clarinet, L035's
piano, L034's kalimba, L033's kantele (D Dorian, 66), L032's santoor and tanpura (80), L031's steel guitar, L030-L025. Calm, never
dramatic or anthemic: no big swell, no drum kit; nothing harsh; energy above 4 kHz negligible (low-passed at 3.0 kHz).
Vocal care (L031-L043's method): an 8 dB pre-duck from 0.35 s before every line; under every word the band above 650 Hz steps
down a further 20 dB; under a soft word (its 1-4 kHz energy 7 dB under the median word's) or a word with a "p" or a "b" the
whole bed 12 dB lower still; no
new attack in the 0.45 s before a line starts or near a soft word.
    python3 films/L044_nirma/mix_final.py --project films/L044_nirma --music audio/score.wav \\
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
BPM = 82.0
BEAT = 60.0 / BPM
BAR = 4 * BEAT
LP = 3000.0

timing = json.loads((HERE / "audio" / "timing.json").read_text())
words = json.loads((HERE / "audio" / "words.json").read_text())["lines"]
DUR = timing["total_duration"]
seg = {s_["id"]: s_ for s_ in timing["segments"]}
L_ = lambda i: seg[i]["start"]                                       # noqa: E731
E_ = lambda i: seg[i]["end"]                                         # noqa: E731
LINES = {1: (1, 22), 2: (23, 34), 3: (35, 47), 4: (48, 60), 5: (61, 75), 6: (76, 91)}


def W_(i, word, nth=0):
    ws = seg[i]["vo"].split()
    hits = [k for k, w in enumerate(ws) if word.lower() in re.sub(r"[^\w'-]", "", w.lower())]
    return words[str(i)][hits[nth]][0]


T_LIFT = E_(91) + 1.35                                               # the lift-off begins (finale.py t_go)
T_92 = W_(92, "first") - 0.05                                        # Dm7 on "first"
T_93 = W_(93, "outsold") - 0.05                                      # G7sus4 on "outsold"
T_RES = W_(94, "cost") - 0.05                                        # the resolve: Cadd9 on "cost"
T_PAD4 = L_(54) - 0.30                                               # IV: the reed pad enters under the lute
CALM = []
STARTS = [s_["start"] for s_ in timing["segments"]]
PAYOFFS = [E_(b) + 0.35 for ch, (a, b) in LINES.items()]

# name: (bass midi, chord voicing midi) in C Mixolydian / A minor
C = {"C": (36, (55, 60, 64, 67, 72)), "Bb": (34, (53, 58, 62, 65, 70)), "F": (41, (53, 57, 60, 65, 69)),
     "Gm7": (43, (55, 58, 62, 65, 70)), "C/E": (40, (55, 60, 64, 67, 72)), "Fmaj7": (41, (57, 60, 64, 65, 69)),
     "Csus4": (36, (55, 60, 65, 67, 72)), "F/C": (36, (53, 57, 60, 65, 69)), "Bb/C": (36, (53, 58, 62, 65, 70)),
     "Am": (45, (57, 60, 64, 69, 72)), "Dm7": (38, (57, 60, 62, 65, 69)), "G": (43, (55, 59, 62, 67, 71)),
     "G7sus4": (43, (55, 60, 62, 65, 67)), "Cadd9": (36, (55, 60, 62, 64, 67, 72))}
I_ = ["C", "Bb", "F", "C"]
II_ = ["F", "C/E", "Gm7", "C"]
III_ = ["C", "Gm7", "Bb", "F"]
IV_ = ["Fmaj7", "C", "Bb", "Csus4"]
V_ = ["C", "F/C", "Bb/C", "C"]
VI_ = ["Am", "Fmaj7", "C", "G"]
NEXT_ROOT = {1: 41, 2: 36, 3: 41, 4: 36, 5: 45}                      # the next chapter's first chord's root (the reed swell)


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12.0)


# ---------------------------------------------------------------- instruments
_CACHE = {}


def rubab(m, dur=1.5, seed=0, bright=0.6):
    """a rubab-like pluck: Karplus-Strong with a bright, short plectrum attack (a short burst with a high cutoff, plucked near the
    bridge: the burst minus a close copy), a loop that loses its highs fast (a short ring), a skin-bellied body (resonances near
    250 and 900 Hz); low-passed at 2.9 kHz"""
    key = ("rb", m, round(dur, 2), seed % 4, round(bright, 2))
    if key in _CACHE:
        return _CACHE[key]
    f = hz(m)
    n = int(dur * SR)
    N = max(2, int(round(SR / f)))
    rng = np.random.default_rng(700 + seed % 4)
    burst = rng.standard_normal(N)
    burst = sosfilt(butter(2, min(0.95, (1600 + 2400 * bright) / (SR / 2)), output="sos"), burst)
    burst = burst - np.roll(burst, max(1, N // 7))
    damp = 0.9955 ** (440.0 / max(f, 60.0)) * 0.5
    x = np.zeros(n)
    x[:N] = burst
    den = np.zeros(N + 2)
    den[0], den[N], den[N + 1] = 1.0, -damp, -damp
    out = lfilter([1.0], den, x)
    y = out * np.clip((dur - np.arange(n) / SR) / 0.25, 0, 1)
    y = y + 0.25 * sosfilt(butter(2, [200 / (SR / 2), 320 / (SR / 2)], btype="band", output="sos"), y)
    y = y + 0.12 * sosfilt(butter(2, [780 / (SR / 2), 1050 / (SR / 2)], btype="band", output="sos"), y)
    y = sosfilt(butter(3, 2900 / (SR / 2), output="sos"), y)
    _CACHE[key] = y / (np.max(np.abs(y)) + 1e-9)
    return _CACHE[key]


def reed(m, dur, seed=0):
    """a soft accordion-like reed: two dry reeds a hair apart (+-1.5 cents), each a bright buzz (harmonics 1..12 falling off),
    a slow bellows swell (0.6 s) and a 0.8 s release, a gentle bellows breath in the level; low-passed at 2 kHz"""
    key = ("rd", m, round(dur, 2), seed % 3)
    if key in _CACHE:
        return _CACHE[key]
    f = hz(m)
    n = int(dur * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(900 + seed % 3)
    y = np.zeros(n)
    for det in (-1.5, 1.5):
        ff = f * 2 ** (det / 1200.0)
        ph = 2 * np.pi * ff * t + rng.uniform(0, 6)
        for k in range(1, 13):
            y += np.sin(k * ph) / k ** 1.25 * (0.9 if k % 2 == 0 else 1.0)
    breath = 1 + 0.06 * np.sin(2 * np.pi * 0.35 * t + rng.uniform(0, 6))
    env = np.minimum(1.0, (t / 0.6) ** 1.3) * np.clip((dur - t) / 0.8, 0, 1) * breath
    y = sosfilt(butter(3, 2000 / (SR / 2), output="sos"), y * env)
    _CACHE[key] = y / (np.max(np.abs(y)) + 1e-9)
    return _CACHE[key]


def bayan(seed=0, accent=1.0):
    """a low tabla-bayan-like stroke: a low skin (about 62 Hz) with the bayan's gentle upward pitch glide to about 88 Hz, a soft
    palm noise; low-passed at 700 Hz"""
    key = ("by", seed % 4, round(accent, 2))
    if key in _CACHE:
        return _CACHE[key]
    n = int(0.7 * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(1300 + seed % 4)
    f = 62.0 * (1 + 0.02 * (seed % 3 - 1))
    glide = f * (1 + 0.42 * (1 - np.exp(-t / 0.12)))
    y = np.sin(2 * np.pi * np.cumsum(glide) / SR) * np.exp(-t / 0.22)
    y += sosfilt(butter(2, [100 / (SR / 2), 500 / (SR / 2)], btype="band", output="sos"), rng.standard_normal(n)) * np.exp(-t / 0.015) * 0.2
    y = sosfilt(butter(3, 700 / (SR / 2), output="sos"), y * np.minimum(1.0, t / 0.003))
    _CACHE[key] = y / (np.max(np.abs(y)) + 1e-9) * accent
    return _CACHE[key]


def shimmer(m, dur=2.5, seed=0):
    """a glassy shimmer: a soft two-operator bell (carrier at the note, a modulator at 3.5x with a falling index), a slow 0.08 s
    attack and a long decay; low-passed at 3 kHz"""
    key = ("sh", m, round(dur, 2), seed % 3)
    if key in _CACHE:
        return _CACHE[key]
    f = hz(m)
    n = int(dur * SR); t = np.arange(n) / SR
    idx = 1.2 * np.exp(-t / 0.6)
    y = np.sin(2 * np.pi * f * t + idx * np.sin(2 * np.pi * 3.5 * f * t))
    env = np.minimum(1.0, t / 0.08) * np.exp(-t / (dur * 0.35))
    y = sosfilt(butter(3, 3000 / (SR / 2), output="sos"), y * env)
    _CACHE[key] = y / (np.max(np.abs(y)) + 1e-9)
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
    """(chords, lute notes a bar, bayan strokes (beats), reed pad) at time t in chapter ch: the arc"""
    if ch == 1:
        return I_, 8, (0, 2), False
    if ch == 2:
        return II_, 8, (0, 2), False
    if ch == 3:
        return III_, 6, (0, 2), False
    if ch == 4:
        return IV_, 8, (0, 2), t >= T_PAD4
    if ch == 5:
        return V_, 8, (0, 2), True
    return VI_, 4, (0,), True


def main():
    n = int(DUR * SR) + 1
    RB, RD, BY, SH, FIN = (np.zeros((n, 2), np.float32) for _ in range(5))
    secs = sections()
    for ch, s0, s1 in secs:
        b0, bar_i = s0, 0
        while b0 < s1 - 0.2:
            chords, notes, strokes, pad = plan(ch, b0 + BAR / 2)
            name = chords[bar_i % 4]
            root, voicing = C[name]
            if pad and not near_line(b0, 0.30):                      # the reed pad: the chord's middle three, one bar held
                ln = min(BAR + 0.8, s1 - b0 + 0.8)
                for j, m in enumerate(voicing[1:4]):
                    add(RD, reed(m - (12 if ch == 6 else 0), ln, bar_i + j), b0, 0.08 if ch != 6 else 0.07, -0.3 + 0.3 * j)
            # the lute: a figure up the chord and back in eighths (I, II, IV, V); six notes in III; four in VI
            seq = [root + 12] + list(voicing)
            if notes == 8:
                seq = seq[:5] + seq[3:0:-1]
            seq = seq[:notes]
            step = BEAT / 2 if notes >= 6 else BEAT
            for j, m in enumerate(seq):
                at = b0 + j * step
                if at >= s1 - 0.3 or near_line(at, 0.25) or (j == 0 and near_soft(at)):
                    continue
                g = (0.30 if j == 0 else 0.20) * (0.85 if ch == 6 else 1.0) * (1.05 if ch in (4, 5) else 1.0)
                add(RB, rubab(m, 1.5, bar_i + j, 0.65 if j == 0 else 0.5), at, g, -0.3 + 0.6 * j / max(1, len(seq) - 1))
            for bt in strokes:                                       # the bayan on beats 1 and 3 (beat 1 only in VI)
                at = b0 + bt * BEAT
                if at < s1 - 0.2 and not near_line(at, 0.3):
                    add(BY, bayan(bar_i * 2 + bt, 1.0 if bt == 0 else 0.75), at, 0.18 * (0.7 if ch == 6 else 1.0), -0.05)
            b0 += BAR; bar_i += 1
    # the turns: the reed swells on the next chapter's root from the payoff through the numeral; a glassy shimmer at the payoff
    for k, ((ch, s0, s1), (ch2, t0, t1)) in enumerate(zip(secs, secs[1:])):
        d = t0 - PAYOFFS[k] + 1.6
        add(RD, reed(NEXT_ROOT[ch] + 12, d, k), PAYOFFS[k] - 0.2, 0.16, -0.1)
        add(RD, reed(NEXT_ROOT[ch] + 19, d, k + 1), PAYOFFS[k] - 0.1, 0.10, 0.1)
        top = C[{1: "F", 2: "C", 3: "Fmaj7", 4: "C", 5: "Am"}[ch]][1]
        for j, m in enumerate(top[2:5]):
            add(SH, shimmer(m + 12, 2.6, k + j), PAYOFFS[k] + 0.12 * j, 0.06, -0.3 + 0.3 * j)
    add(RD, reed(53, 2.6, 7), E_(91) + 0.15, 0.14, 0.0)                           # U6's payoff (F: the lift-off's chord)
    for j, m in enumerate((69, 72, 77)):
        add(SH, shimmer(m, 2.6, 9 + j), E_(91) + 0.5 + 0.12 * j, 0.05, -0.3 + 0.3 * j)
    # the finale: F under the lift-off, Dm7 on "first", G7sus4 on "outsold", Cadd9 on "cost"
    marks = [(T_LIFT, "F"), (T_92, "Dm7"), (T_93, "G7sus4"), (T_RES, "Cadd9")]
    for (ta, nm), (tb, _) in zip(marks, marks[1:] + [(DUR, None)]):
        root, voicing = C[nm]
        d = tb - ta + 1.4
        add(FIN, reed(root + 12, min(d, DUR - ta), int(ta)), ta, 0.16, 0.0)
        add(FIN, reed(voicing[2], min(d, DUR - ta), int(ta) + 1), ta + 0.05, 0.10, 0.2)
        if nm != "Cadd9":
            for j, m in enumerate(voicing[:4]):
                add(FIN, rubab(m, 1.6, 30 + int(ta) + j, 0.5), ta + 0.09 * j, 0.15, -0.2 + 0.13 * j)
    for j, m in enumerate(C["Cadd9"][1]):                                         # the resolve: a slow lute roll up the chord
        add(FIN, rubab(m, 2.2, 50 + j, 0.5), T_RES + 0.13 * j, 0.14, -0.25 + 0.1 * j)
    add(FIN, reed(36, DUR - T_RES, 3), T_RES, 0.14, 0.0)                          # and a low C on the reed
    add(FIN, shimmer(76, 3.0, 5), T_RES + 0.6, 0.04, 0.2)
    out = (RB * 0.60 + RD * 0.55 + BY * 0.45 + SH * 0.40 + FIN * 0.34).astype(np.float64)
    del RB, RD, BY, SH, FIN
    # the lift-off stays as quiet as a turn (no swell); after the voice ends the bed steps 4 dB down; it fades over the last 3 s
    g = np.ones(n)
    i0_, i1_ = int((E_(91) - 0.1) * SR), int((L_(92) - 0.3) * SR)
    g[i0_:i1_] = 10 ** (-8 / 20)
    g = smooth(g, int(0.6 * SR))
    t_v = E_(94)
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
    # soft words, and words with a "p" or a "b" (review: low notes under the closure of a "p" made Whisper hear "rupees" as
    # "rubies" in lines 2 and 79): the whole bed 12 dB lower under them
    dip = np.ones(n)
    for a_, b_ in soft_words(7.0) + plosive_words():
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
          f"pad IV {T_PAD4:.2f} s, lift-off {T_LIFT:.2f} s, Dm7 {T_92:.2f}, G7sus4 {T_93:.2f}, Cadd9 on 'cost' at {T_RES:.2f} s")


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


def plosive_words():
    """(review) the spans of every spoken word with a 'p' or a 'b' in it"""
    out = []
    for lid, ws in words.items():
        vo = seg[int(lid)]["vo"].split()
        for (a_, b_), w_ in zip(ws, vo):
            if any(ch in w_.lower() for ch in "pb"):
                out.append((a_, max(b_, a_ + 0.08)))
    return out


def lowpass(x, fc, order=4):
    return sosfiltfilt(butter(order, fc / (SR / 2), btype="low", output="sos"), x, axis=0)


def highpass(x, fc, order=2):
    return sosfiltfilt(butter(order, fc / (SR / 2), btype="high", output="sos"), x, axis=0)


if __name__ == "__main__":
    sys.exit(main())
