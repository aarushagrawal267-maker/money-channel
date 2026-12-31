"""The film's quiet score, synthesised (no samples, nothing to license): python3 films/L039_rupee_vs_dollar/make_score.py
-> audio/score.wav (48 kHz stereo). Deterministic: re-running writes the same file. Reads audio/timing.json and
audio/words.json.

THE GADDI's score: an afternoon in the exchange house. SOFT VIBRAPHONE-LIKE CHORDS (struck bars: a fundamental, a quiet
fourth partial two octaves up and a faint tenth, soft mallets, the high partials dying fast, a SLOW motor tremolo at 3.4 Hz,
low-passed at 3 kHz), a PLUCKED UPRIGHT-BASS-LIKE line (additive string partials with a woody thump, under 900 Hz), a VERY
SOFT BRUSHED SWISH on the off-beats at the coin rhythm (band noise 700-2600 Hz, a slow 60 ms attack, very quiet), and for
the still moments a FELT PAD (stacked soft sines, a slow swell, under 1.1 kHz), in B-FLAT MAJOR at 84 beats a minute. Each
chapter is its own section (from its J numeral to its last word); in the 2.8 s turns one soft vibraphone chord rings under
the payoff (each U plaque's engraving) and the bass takes the next chapter's root.
The arc: the first line is the voice alone (the score enters after it); I curious (Bbmaj7 - Gm7 - Ebmaj7 - F6, half-note
chords, the bass on 1 and 3); II tense, 1991 (Gm - Eb - Cm - D7, the tremolo a little quicker, the bass in quarters, no brush);
III questioning (Ebmaj7 - Dm7 - Cm7 - F7sus4, chords broken into rising arpeggios, the brush enters); IV watchful, the turn to
G MINOR (Gm - Gm/F - Ebmaj7 - D7sus4 -> D, sparse: a chord a bar, the bass on 1 only); V measured (Bb - F/A - Gm7 - Ebmaj7,
quarter chords, the brush on 2 and 4); VI warm and steady (Ebmaj7 - Bb/D - Cm7 - F, half notes and the brush) with the
dated figures of 6D (lines 89-90) held LEVEL (the felt pad alone, no new note, the pre-duck held; mix_final.py's steady duck
key); the finale: Ebmaj7 under the lift-off, Cm7 on "Seventy-nine", F on "twenty-eight" and it RESOLVES to Bbmaj9 on
"prices" (the end of line 97): a slow vibraphone roll up the chord and a low Bb in the bass, held, 4 dB lower once the voice
ends, fading with the picture.
Not L038's muted plucks, bansuri-like flute and shaker (G major, 92 bpm), not L037's celesta / music-box bells over strings
(F major, 64), not L036's clarinet and muted bass (E minor, 72), not L035's muted piano, cello drone and pizzicato (A minor to
C major, 78), not L034's kalimba, pad and sub-bass (E-flat major, 96), not L033's kantele, reed organ and bowed drone (D
Dorian, 66), not L032's tanpura and santoor (80), not L031's steel guitar (70), not L030's 6/8 electric piano, not L029's
mallet bells, not L028's arpeggio with felt piano, not L027's wooden mallets, not L026's 3/4, not L025's circuit pulse. Calm,
never dramatic or anthemic: no brass, no drums, no swell; nothing harsh; energy above 4 kHz negligible (low-passed at 3.2 kHz).
Vocal care (L031-L038's method): an 8 dB pre-duck from 0.35 s before every line; under every word the band above 650 Hz steps
down a further 20 dB; under a soft word (its 1-4 kHz energy 7 dB under the median word's) the whole bed 12 dB lower still; no
new chord attack in the 0.45 s before a line starts or near a soft word.
    python3 films/L039_rupee_vs_dollar/mix_final.py --project films/L039_rupee_vs_dollar --music audio/score.wav \\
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
BPM = 84.0
BEAT = 60.0 / BPM
BAR = 4 * BEAT
LP = 3200.0

timing = json.loads((HERE / "audio" / "timing.json").read_text())
words = json.loads((HERE / "audio" / "words.json").read_text())["lines"]
DUR = timing["total_duration"]
seg = {s_["id"]: s_ for s_ in timing["segments"]}
L_ = lambda i: seg[i]["start"]                                       # noqa: E731
E_ = lambda i: seg[i]["end"]                                         # noqa: E731
LINES = {1: (1, 24), 2: (25, 37), 3: (38, 51), 4: (52, 67), 5: (68, 80), 6: (81, 95)}


def W_(i, word, nth=0):
    toks = [re.sub(r"[^a-z0-9'-]", "", t.lower()) for t in seg[i]["vo"].split()]
    hits = [k for k, t in enumerate(toks) if t == word] or [k for k, t in enumerate(toks) if word in t]
    return words[str(i)][hits[nth]][0]


T_LIFT = E_(95) + 1.00                                               # the lift-off begins (finale.py t_go)
T_CM, T_F = W_(96, "seventy-nine") - 0.10, W_(96, "twenty-eight") - 0.10   # Cm7 on "Seventy-nine", F on "twenty-eight"
T_RES = W_(97, "prices") - 0.05                                      # the resolve: Bbmaj9 at the end of line 97
CALM = [(L_(89) - 0.35, E_(90) + 0.05)]                              # level: 6D's dated figures (CPI, Fed, repo)
STARTS = [s_["start"] for s_ in timing["segments"]]
PAYOFFS = [E_(b) + 0.30 for ch, (a, b) in LINES.items() if ch < 6] + [E_(95) + 0.10]

# chords: (name, bass root MIDI, vibraphone voicing MIDI)   B-flat major (G minor in IV)
I_ = [("Bbmaj7", 34, (57, 62, 65, 69)), ("Gm7", 31, (58, 62, 65, 67)), ("Ebmaj7", 39, (58, 62, 63, 67)), ("F6", 41, (57, 60, 62, 65))]
II_ = [("Gm", 31, (55, 58, 62, 67)), ("Eb", 39, (55, 58, 63, 67)), ("Cm", 36, (55, 60, 63, 67)), ("D7", 38, (54, 57, 60, 66))]
III_ = [("Ebmaj7", 39, (55, 58, 62, 63)), ("Dm7", 38, (57, 60, 62, 65)), ("Cm7", 36, (55, 58, 60, 63)), ("F7sus4", 41, (58, 60, 63, 65))]
IV_ = [("Gm", 31, (55, 58, 62, 67)), ("Gm/F", 29, (55, 58, 62, 65)), ("Ebmaj7", 39, (55, 58, 62, 63)), ("D7sus4", 38, (55, 57, 60, 62))]
V_ = [("Bb", 34, (58, 62, 65, 70)), ("F/A", 33, (57, 60, 65, 69)), ("Gm7", 31, (58, 62, 65, 67)), ("Ebmaj7", 39, (58, 62, 63, 67))]
VI_ = [("Ebmaj7", 39, (58, 62, 63, 67)), ("Bb/D", 38, (58, 62, 65, 69)), ("Cm7", 36, (58, 60, 63, 67)), ("F", 41, (57, 60, 65, 69))]
STILL = [("Ebmaj7", 39, (55, 58, 62, 63)), ("Bb/D", 38, (53, 58, 62, 65)), ("Cm7", 36, (55, 58, 60, 63)), ("Fsus4", 41, (53, 58, 60, 65))]
CHORD = {"Ebmaj7": (39, (55, 58, 62, 63, 67)), "Cm7": (36, (55, 58, 60, 63, 67)), "F": (41, (57, 60, 65, 69)),
         "Bbmaj9": (34, (57, 60, 62, 65, 69))}


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12.0)


# ---------------------------------------------------------------- instruments
_CACHE = {}


def vibe(m, dur=2.6, rate=3.4, depth=0.30, seed=0):
    """a soft vibraphone-like bar: a fundamental (decay 1.6 s), a quiet partial at 4x (decay 0.35 s) and a faint one at
    ~9.9x (0.08 s), a soft mallet thump, a slow motor tremolo (rate Hz, depth), low-passed at 3 kHz"""
    key = ("v", m, round(dur, 2), round(rate, 2), round(depth, 2), seed % 3)
    if key in _CACHE:
        return _CACHE[key]
    f = hz(m)
    n = int(dur * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(400 + seed % 3)
    y = np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) * np.exp(-t / 1.6)
    if f * 4 < 3000:
        y += 0.16 * np.sin(2 * np.pi * f * 4.0 * t + rng.uniform(0, 6)) * np.exp(-t / 0.35)
    if f * 9.9 < 3000:
        y += 0.05 * np.sin(2 * np.pi * f * 9.92 * t + rng.uniform(0, 6)) * np.exp(-t / 0.08)
    thump = sosfilt(butter(2, [200 / (SR / 2), 900 / (SR / 2)], btype="band", output="sos"), rng.standard_normal(n))
    y += thump * np.exp(-t / 0.006) * 0.10
    trem = 1 - depth * (0.5 + 0.5 * np.sin(2 * np.pi * rate * t + seed))
    y = y * trem * np.minimum(1.0, t / 0.004) * np.clip((dur - t) / 0.25, 0, 1)
    y = sosfilt(butter(3, 3000 / (SR / 2), output="sos"), y)
    _CACHE[key] = y / (np.max(np.abs(y)) + 1e-9)
    return _CACHE[key]


def ubass(m, dur=1.4):
    """a plucked upright-bass-like note: additive string partials (1..8, decays quickening with the partial), a woody
    thump at the attack, low-passed at 900 Hz"""
    key = ("b", m, round(dur, 2))
    if key in _CACHE:
        return _CACHE[key]
    f = hz(m)
    n = int(dur * SR); t = np.arange(n) / SR
    y = np.zeros(n)
    for k in range(1, 9):
        if f * k > 1200:
            break
        y += np.sin(2 * np.pi * f * k * t * (1 + 0.0006 * k)) * np.exp(-t / (0.9 / (1 + 0.55 * (k - 1)))) / k ** 1.3
    rng = np.random.default_rng(77)
    thump = sosfilt(butter(2, [80 / (SR / 2), 400 / (SR / 2)], btype="band", output="sos"), rng.standard_normal(n))
    y += thump * np.exp(-t / 0.012) * 0.35
    y *= np.minimum(1.0, t / 0.006) * np.clip((dur - t) / 0.10, 0, 1)
    y = sosfilt(butter(3, 900 / (SR / 2), output="sos"), y)
    _CACHE[key] = y / (np.max(np.abs(y)) + 1e-9)
    return _CACHE[key]


def pad(notes, dur, seed=0):
    """a felt pad: per note two gently detuned sines and a quiet octave, a 1.8 s swell and a 2 s release, under 1.1 kHz"""
    key = ("p", tuple(notes), round(dur, 2), seed % 3)
    if key in _CACHE:
        return _CACHE[key]
    n = int(dur * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(700 + seed % 3)
    y = np.zeros(n)
    for m in notes:
        f0 = hz(m)
        for det in (-3.0, 4.0):
            y += np.sin(2 * np.pi * f0 * 2 ** (det / 1200.0) * t + rng.uniform(0, 6))
        y += 0.2 * np.sin(4 * np.pi * f0 * t + rng.uniform(0, 6))
    env = np.minimum(1.0, (t / 1.8) ** 1.4) * np.clip((dur - t) / 2.0, 0, 1)
    y = sosfilt(butter(3, 1100 / (SR / 2), output="sos"), y * env)
    _CACHE[key] = y / (np.max(np.abs(y)) + 1e-9)
    return _CACHE[key]


def brush(seed=0, accent=1.0):
    """one very soft brushed swish: band noise 700-2600 Hz, a 60 ms attack, a 180 ms decay"""
    key = ("s", seed % 4, round(accent, 2))
    if key in _CACHE:
        return _CACHE[key]
    n = int(0.32 * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(1300 + seed % 4)
    env = np.minimum(1.0, t / 0.06) * np.exp(-np.maximum(0.0, t - 0.06) / 0.18)
    y = sosfilt(butter(2, [700 / (SR / 2), 2600 / (SR / 2)], btype="band", output="sos"), rng.standard_normal(n)) * env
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
    """(chords, vibes pattern, bass pattern, brush, tremolo rate) at time t in chapter ch: the arc"""
    if in_calm(t):
        return STILL, "none", "none", False, 3.4
    return {1: (I_, "half", "half", False, 3.4), 2: (II_, "half", "quarter", False, 4.2),
            3: (III_, "arp", "half", True, 3.4), 4: (IV_, "bar", "bar", False, 3.0),
            5: (V_, "quarter", "half", True, 3.4), 6: (VI_, "half", "half", True, 3.2)}[ch]


def main():
    n = int(DUR * SR) + 1
    V, B, P, S, FIN = (np.zeros((n, 2), np.float32) for _ in range(5))
    secs = sections()
    for ch, s0, s1 in secs:
        b0, bar_i = s0, 0
        while b0 < s1 - 0.2:
            chords, vp, bp, br, rate = plan(ch, b0 + BAR / 2)
            name, root, voicing = chords[bar_i % 4]
            if vp == "none" or ch in (4, 6):                         # the felt pad: the still span, IV (watchful), VI (warm)
                ln = min(BAR + 2.0, s1 - b0 + 1.4)
                add(P, pad(voicing[:3], ln, bar_i), b0, 0.30 if vp == "none" else 0.13, 0.0)
            # the vibraphone chords: (beat offset, gain, notes rolled by 12 ms each or arpeggiated)
            pats = {"half": [(0, 0.55), (2, 0.42)], "quarter": [(b, 0.42 if b % 2 else 0.5) for b in range(4)],
                    "bar": [(0, 0.55)], "arp": [(0.5 * k, 0.40) for k in range(4)], "none": []}[vp]
            for k, (bt, g) in enumerate(pats):
                at = b0 + bt * BEAT
                if at >= s1 - 0.25 or near_line(at) or near_soft(at):
                    continue
                if vp == "arp":
                    m = voicing[k % len(voicing)]
                    add(V, vibe(m, 2.2, rate, 0.28, k), at, g * 0.30, -0.3 + 0.2 * (k % 4))
                else:
                    for j, m in enumerate(voicing):
                        add(V, vibe(m, 2.6, rate, 0.30, j + bar_i), at + 0.012 * j, g * 0.20, -0.35 + 0.23 * j)
            # the upright bass
            bs = {"half": [(0, 0), (2, 7)], "quarter": [(0, 0), (1, 0), (2, 7), (3, 5)], "bar": [(0, 0)], "none": []}[bp]
            for bt, iv in bs:
                at = b0 + bt * BEAT
                if at >= s1 - 0.2 or near_line(at, 0.25):
                    continue
                add(B, ubass(root + iv, 1.3), at, 0.55 if bt == 0 else 0.42, 0.05)
            # the brush, on the off-beats (2 and 4), very soft
            if br:
                for e in (1, 3):
                    at = b0 + e * BEAT
                    if at < s1 - 0.1:
                        add(S, brush(e + bar_i, 1.0), at, 0.10, 0.3)
            b0 += BAR; bar_i += 1
    # the turns: one soft vibraphone chord on each payoff (the engraving), the next chapter's root in the bass
    nxt_root = {1: 31, 2: 39, 3: 31, 4: 34, 5: 39}
    for k, ((ch, s0, s1), (ch2, t0, t1)) in enumerate(zip(secs, secs[1:])):
        _, voicing = (34, (57, 62, 65, 69)) if ch2 != 4 else (31, (55, 58, 62, 67))
        for j, m in enumerate(voicing):
            add(V, vibe(m, 2.8, 3.2, 0.30, 20 + k), PAYOFFS[k] + 0.03 * j, 0.11, -0.3 + 0.2 * j)
        add(B, ubass(nxt_root[ch], 1.8), t0 - 0.05, 0.40, 0.05)
        add(P, pad(voicing[:3], t0 - s1 + 1.6, 9 + k), s1 - 0.3, 0.20, 0.0)
    for j, m in enumerate((58, 62, 65, 69)):                         # U6's payoff (Bbmaj7)
        add(V, vibe(m, 2.8, 3.2, 0.30, 27), PAYOFFS[5] + 0.03 * j, 0.10, -0.3 + 0.2 * j)
    # the finale: Ebmaj7 under the lift-off, Cm7 on "Seventy-nine", F on "twenty-eight", Bbmaj9 on "prices"
    marks = [(T_LIFT, "Ebmaj7"), (T_CM, "Cm7"), (T_F, "F"), (T_RES, "Bbmaj9")]
    for (ta, nm), (tb, _) in zip(marks, marks[1:] + [(DUR, None)]):
        root, voicing = CHORD[nm]
        d = tb - ta + 1.8
        add(FIN, pad(voicing[:4], d, int(ta)), ta, 0.30, 0.0)
        add(FIN, ubass(root, min(2.4, d)), ta, 0.42, 0.05)
        if nm != "Bbmaj9":
            for j, m in enumerate(voicing[:4]):
                add(FIN, vibe(m, 2.6, 3.0, 0.28, 30 + j), ta + 0.02 * j, 0.10, -0.3 + 0.2 * j)
    for j, m in enumerate((57, 60, 62, 65, 69, 74)):                 # the resolve: a slow vibraphone roll up Bbmaj9
        add(FIN, vibe(m, 4.2, 2.8, 0.30, 50 + j), T_RES + 0.22 * j, 0.15, -0.35 + 0.14 * j)
    add(FIN, ubass(22 + 12, 3.0), T_RES, 0.40, 0.05)                 # and a low Bb
    out = (V * 0.70 + B * 0.62 + P * 0.55 + S * 0.30 + FIN * 0.80).astype(np.float64)
    del V, B, P, S, FIN
    # after the voice ends the bed steps 4 dB down; it fades with the picture over the last 3 s
    g = np.ones(n)
    t_v = E_(97)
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
          f"level {CALM[0][0]:.2f}-{CALM[0][1]:.2f} s, lift-off {T_LIFT:.2f} s, Bbmaj9 on 'prices' at {T_RES:.2f} s")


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
