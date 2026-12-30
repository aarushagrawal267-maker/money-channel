"""The film's quiet score, synthesised (no samples, nothing to license): python3 films/L036_scam_1992/make_score.py
-> audio/score.wav (48 kHz stereo). Deterministic: re-running writes the same file. Reads audio/timing.json and
audio/words.json.

THE ROOFTOPS' score: a sober explainer. A soft, low CLARINET-like tone (additive: strong odd partials, weak even ones, a
slow 0.45 s attack like a bowed glass, a breath of air, a late slow vibrato, low-passed) holds long notes over a gentle
walking PULSE of MUTED PLUCKED BASS (a palm-muted string: three partials gone in a quarter of a second, a soft thump,
low-passed at 700 Hz), in E MINOR at 72 beats a minute, on i - VI - iv - V (Em - Cmaj7 - Am7 - B); a high, sparse
VIBRAPHONE-like ping (a struck bar: partials 1 : 4 : 9.8, a slow motor tremolo, low-passed) only on the payoffs (each U
plate's stamp) and at the resolve. Each chapter is its own section (from its J numeral to its last word); the 2.8 s turns
hold an open fifth on B (into VI: on D) under the ping.
The arc: the first line is the voice alone (the score enters after it); I two markets: the bass on beats 1 and 3, long
clarinet tones; II the paper: the bass walks (four a bar, soft);
III the boom: a slight lift without excitement (III - VII - i - VI: G - D - Em - C), a second clarinet a third below, the
bass walking; IV the break: thinning (the bass on 1 and 3, then one note a bar); CALM AND LEVEL under lines 66-71 (the
fall; "investors did nothing wrong"): a held low clarinet and one soft bass note every two bars, the pre-duck held steady
(mix_final.py's steady sidechain key holds the ducking steady too); V what was found: near-still (a low drone, a bass note
every two bars); under lines 84-86 (the courts) ONLY a very soft held drone, 6 dB lower still and level; VI what changed: a
steady, hopeful turn to G MAJOR (I - V - vi - IV: G - D - Em - C), the bass walking gently, the clarinet's line rising;
calm under the limits (105-107); in the finale the pulse stops at the lift-off, a slow rising clarinet phrase on a D pedal,
Em under "956, to 4,467", C under "and down again", D under the start of line 109, and it RESOLVES in G major on "nobody
held" (clarinets G - B - D, the bass's G, the ping), held, 4 dB lower once the voice ends, fading with the picture.
Not L035's muted piano, cello drone and pizzicato (A minor to C major, 78 bpm), not L034's kalimba tines, pad and sub-bass
(E-flat major, 96), not L033's kantele, reed organ and bowed drone (D Dorian, 66), not L032's tanpura and santoor (80), not
L031's fingerpicked guitar (D major, 70), not L030's 63-bpm 6/8 electric piano, not L029's 76-bpm mallet bells, not L028's
96-bpm arpeggio, not L027's 84-bpm wooden mallets, not L026's 3/4, not L025's circuit pulse. No swell, no sting, nothing
harsh; energy above 4 kHz negligible (low-passed at 3 kHz).
Vocal care (L031-L035's method): an 8 dB pre-duck from 0.35 s before every line; under every word the band above 650 Hz
steps down a further 20 dB; under a soft word (its 1-4 kHz energy 7 dB under the median word's) the whole bed 12 dB lower
still; no new note in the 0.45 s before a line starts or near a soft word.
    python3 films/L036_scam_1992/mix_final.py --project films/L036_scam_1992 --music audio/score.wav --music-db -5 \\
        --sfx-db -8 --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4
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
LP = 3000.0

timing = json.loads((HERE / "audio" / "timing.json").read_text())
words = json.loads((HERE / "audio" / "words.json").read_text())["lines"]
DUR = timing["total_duration"]
seg = {s_["id"]: s_ for s_ in timing["segments"]}
L_ = lambda i: seg[i]["start"]                                       # noqa: E731
E_ = lambda i: seg[i]["end"]                                         # noqa: E731
LINES = {1: (1, 27), 2: (28, 44), 3: (45, 55), 4: (56, 72), 5: (73, 87), 6: (88, 107)}


def W_(i, word):
    toks = [re.sub(r"[^a-z0-9'-]", "", t.lower()) for t in seg[i]["vo"].split()]
    return words[str(i)][toks.index(word)][0]


T_LIFT = E_(107) + 1.10                                              # the lift-off begins (finale.py t_go)
T_RES = W_(109, "nobody")                                            # "nobody held": the resolve
T_EM, T_C, T_D = L_(108) - 0.35, W_(108, "and") - 0.25, L_(109) - 0.35
CALM = [(L_(66) - 0.35, E_(71) + 0.05), (L_(84) - 0.35, E_(86) + 0.05)]   # level: the fall, line 71; the courts
HUSH = (L_(84) - 0.6, E_(86) + 0.3)                                  # the courts: only a very soft drone, 6 dB lower still
STARTS = [s_["start"] for s_ in timing["segments"]]
# payoffs: each U plate's stamp (E(last) + 0.30); U6 at E(107) + 0.10 (scene.py)
PAYOFFS = [E_(b) + 0.30 for ch, (a, b) in LINES.items() if ch < 6] + [E_(107) + 0.10]

# chords: (name, bass root MIDI, clarinet line [(beat, midi, beats)])
EM = [("Em", 40, [(0, 71, 2), (2, 67, 2)]), ("Cmaj7", 36, [(0, 64, 4)]), ("Am7", 45, [(0, 72, 2), (2, 69, 2)]),
      ("B", 47, [(0, 66, 2), (2, 63, 2)])]
III = [("G", 43, [(0, 71, 4)]), ("D", 38, [(0, 69, 2), (2, 66, 2)]), ("Em", 40, [(0, 67, 4)]), ("C", 36, [(0, 64, 2), (2, 67, 2)])]
GMAJ = [("G", 43, [(0, 67, 2), (2, 71, 2)]), ("D", 38, [(0, 69, 4)]), ("Em", 40, [(0, 71, 2), (2, 67, 2)]),
        ("C", 36, [(0, 64, 2), (2, 72, 2)])]
WALK = {"Em": [40, 43, 45, 47], "Cmaj7": [36, 40, 43, 40], "Am7": [45, 43, 40, 43], "B": [47, 45, 43, 42],
        "G": [43, 47, 45, 42], "D": [38, 42, 45, 42], "C": [36, 40, 43, 45]}


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12.0)


# ---------------------------------------------------------------- instruments
_CACHE = {}


def clar(m, dur, seed=0):
    """a soft clarinet-like tone: odd partials 1, 3, 5, 7, 9 (1, .45, .24, .12, .06), weak even ones (2: .07, 4: .03), a
    slow 0.45 s attack (a bowed glass), a 0.9 s release, a little breath (band noise 900-2000 Hz), a late slow vibrato
    (4.6 Hz, 5 cents, from 0.9 s); low-passed at 2.2 kHz"""
    key = ("c", m, round(dur, 2), seed % 3)
    if key in _CACHE:
        return _CACHE[key]
    f = hz(m)
    n = int(dur * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(500 + seed % 3)
    vib = 1 + (5.0 / 1200.0) * np.sin(2 * np.pi * 4.6 * t + rng.uniform(0, 6)) * np.clip((t - 0.9) / 1.0, 0, 1)
    ph = 2 * np.pi * f * np.cumsum(vib) / SR
    y = np.zeros(n)
    for k, a in ((1, 1.0), (2, 0.07), (3, 0.45), (4, 0.03), (5, 0.24), (7, 0.12), (9, 0.06)):
        if f * k > 2600:
            break
        y += a * np.sin(k * ph + rng.uniform(0, 6))
    br = rng.standard_normal(n) * 0.035
    br = sosfilt(butter(2, [900 / (SR / 2), 2000 / (SR / 2)], btype="band", output="sos"), br)
    y = y + br
    env = (1 - np.exp(-t / 0.18)) * np.minimum(1.0, t / 0.45) * np.clip((dur - t) / 0.9, 0, 1)
    y = sosfilt(butter(2, 2200 / (SR / 2), output="sos"), y * env)
    _CACHE[key] = y / (np.max(np.abs(y)) + 1e-9)
    return _CACHE[key]


def mbass(m, seed=0):
    """a muted plucked bass note: partials 1, 2, 3 (1, .35, .15) damped in .28 / .10 / .05 s (a palm on the strings), a
    3 ms soft thump; low-passed at 700 Hz"""
    key = ("b", m, seed % 2)
    if key in _CACHE:
        return _CACHE[key]
    f = hz(m)
    n = int(0.9 * SR); t = np.arange(n) / SR
    y = np.zeros(n)
    for k, (a, d) in enumerate(((1.0, 0.28), (0.35, 0.10), (0.15, 0.05)), start=1):
        y += a * np.sin(2 * np.pi * f * k * t + 0.4 * k) * np.exp(-t / d)
    h = int(0.003 * SR)
    rng = np.random.default_rng(900 + seed % 2)
    y[:h] += rng.uniform(-1, 1, h) * 0.08 * np.linspace(1, 0, h)
    y *= np.minimum(1.0, t / 0.004)
    y = sosfilt(butter(2, 700 / (SR / 2), output="sos"), y)
    _CACHE[key] = y / (np.max(np.abs(y)) + 1e-9)
    return _CACHE[key]


def vib(m, seed=0, dur=3.0):
    """a vibraphone-like ping: a struck bar (partials 1 : 4.0 : 9.8 with decays 2.4 / 0.5 / 0.12 s), a slow motor tremolo
    (5 Hz, depth .2); low-passed at 2.8 kHz"""
    key = ("v", m, seed % 2, round(dur, 1))
    if key in _CACHE:
        return _CACHE[key]
    f = hz(m)
    n = int(dur * SR); t = np.arange(n) / SR
    y = np.zeros(n)
    for r_, a, d in ((1.0, 1.0, 2.4), (4.0, 0.22, 0.5), (9.8, 0.06, 0.12)):
        if f * r_ < 4000:
            y += a * np.sin(2 * np.pi * f * r_ * t + 0.2 * r_) * np.exp(-t / d)
    y *= 1 - 0.2 * (0.5 + 0.5 * np.sin(2 * np.pi * 5.0 * t))
    y *= np.minimum(1.0, t / 0.002) * np.clip((dur - t) / 0.3, 0, 1)
    y = sosfilt(butter(2, 2800 / (SR / 2), output="sos"), y)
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


SPEECH = [(s_["start"] - 0.1, s_["end"] + 0.1) for s_ in timing["segments"]]


def in_speech(at, dur=0.3):
    return any(a_ < at + dur and at < b_ for a_, b_ in SPEECH)


_SOFT = []


def near_soft(at):
    if not _SOFT:
        _SOFT.extend(soft_words(7.0))
    return any(a_ - 0.3 < at < b_ + 0.05 for a_, b_ in _SOFT)


def near_line(at, before=0.45):
    return any(0 <= s_ - at < before for s_ in STARTS)


def in_calm(t):
    return any(a_ <= t < b_ for a_, b_ in CALM)


def in_hush(t):
    return HUSH[0] <= t < HUSH[1]


# ---------------------------------------------------------------- the plan
def sections():
    """each chapter a section: from its J numeral (L(first) - 0.30) to its last word + 0.30; chapter 6 to the lift-off;
    chapter 1 from the end of line 1 (the film opens on the voice alone: a low bed under the first line made Whisper hear
    "Sensex" as "Send 6" in the mix)"""
    out = []
    for ch, (a, b) in LINES.items():
        s0 = E_(1) + 0.15 if ch == 1 else L_(a) - 0.30                # (the hook's first line: the voice alone)
        s1 = T_LIFT if ch == 6 else E_(b) + 0.30
        out.append((ch, s0, s1))
    return out


def plan(ch, t):
    """(chords, bass pattern, clarinet on, second clarinet) at time t in chapter ch: the arc"""
    if in_hush(t):
        return EM, "hush", False, False
    if in_calm(t):
        return EM, "calm", False, False
    if ch == 1:
        return EM, "halves", True, False                             # I: the two markets
    if ch == 2:
        return EM, "walk", True, False                               # II: the paper
    if ch == 3:
        return III, "walk", True, True                               # III: the boom: a slight lift
    if ch == 4:
        return EM, ("halves" if t < L_(66) else "ones"), True, False  # IV: thinning
    if ch == 5:
        return EM, "still", False, False                             # V: near-still
    if t >= L_(105) - 0.35:
        return GMAJ, "halves", True, False                           # VI: the limits, calm
    if L_(100) - 0.35 <= t:
        return GMAJ, "halves", True, False                           # VI: the lessons, light
    return GMAJ, "walk", True, False                                 # VI: the fix


def main():
    n = int(DUR * SR) + 1
    C, B, V, FIN = (np.zeros((n, 2), np.float32) for _ in range(4))
    rng = np.random.default_rng(2036)
    secs = sections()
    for ch, s0, s1 in secs:
        b0, bar_i = s0, 0
        while b0 < s1 - 0.2:
            chords, pat, clar_on, second = plan(ch, b0 + BAR / 2)
            name, root, line = chords[bar_i % 4]
            if pat in ("hush", "calm", "still"):                    # a held low drone on E (or B), no new attacks in hush
                if pat == "hush":
                    if bar_i % 2 == 0 or b0 == s0:
                        add(C, clar(52, min(2 * BAR + 1.0, s1 - b0 + 1.0), bar_i), b0, 0.16, -0.05)
                else:
                    add(C, clar(52 if bar_i % 2 == 0 else 59, BAR + 1.0, bar_i), b0, 0.30, -0.05)
                    if bar_i % 2 == 0:
                        at = b0
                        if not near_line(at) and not near_soft(at):
                            add(B, mbass(40, bar_i), at, 0.30, 0.0)
            else:
                if clar_on:
                    for (bt, m, nb) in line:
                        at = b0 + bt * BEAT
                        if at >= s1 - 0.3 or near_soft(at):
                            continue
                        if near_line(at):                            # no new note just before a line: start it after
                            at = max(s_ for s_ in STARTS if s_ - at < 0.45 and s_ >= at) + 0.15
                            if at >= b0 + (bt + nb) * BEAT - 0.5:
                                continue
                        ln = min(nb * BEAT + 0.9, s1 - at + 0.9)
                        add(C, clar(m, ln, bar_i + bt), at, 0.34, -0.15 + 0.06 * (m - 64) / 4)
                        if second:
                            add(C, clar(m - (4 if name in ("G", "C") else 3), ln, bar_i + bt + 1), at + 0.12, 0.17, 0.2)
                beats = {"walk": (0, 1, 2, 3), "halves": (0, 2), "ones": (0,)}[pat]
                for b in beats:
                    at = b0 + b * BEAT + rng.uniform(-0.004, 0.004)
                    if at >= s1 - 0.05 or near_line(at, 0.3) or near_soft(at):
                        continue
                    m = WALK[name][b] if pat == "walk" else root
                    vel = (0.42 if b == 0 else 0.33) * rng.uniform(0.92, 1.0)
                    add(B, mbass(m, b + bar_i), at, vel, 0.0)
            b0 += BAR; bar_i += 1
    # the turns: an open fifth on B (into VI: on D) from the chapter's end to the next numeral; a ping on the payoff
    for k, ((ch, s0, s1), (ch2, t0, t1)) in enumerate(zip(secs, secs[1:])):
        root = 50 if ch2 == 6 else 47
        add(C, clar(root - 12, t0 - s1 + 1.4, 9), s1 - 0.3, 0.30, -0.05)
        add(C, clar(root - 5, t0 - s1 + 1.4, 10), s1 - 0.2, 0.18, 0.10)
        add(V, vib(83 if ch2 != 6 else 78, k), PAYOFFS[k], 0.30, 0.25)
    add(V, vib(79, 7), PAYOFFS[5], 0.28, 0.25)                       # U6's payoff (G)
    # the finale: the pulse stops at the lift-off; a slow rising phrase on a D pedal; Em, C, D, then G major on "nobody"
    add(FIN, clar(38, T_EM - T_LIFT + 1.2, 3), T_LIFT, 0.30, -0.05)                 # D pedal under the lift-off
    for j, m in enumerate((62, 66, 69)):
        at = T_LIFT + 0.2 + j * 0.62
        if not near_line(at, 0.3):
            add(FIN, clar(m, 1.6, 50 + j), at, 0.22, -0.2 + 0.2 * j)
    add(FIN, clar(40, T_C - T_EM + 1.0, 4), T_EM, 0.30, -0.05)                      # Em under "956, to 4,467"
    add(FIN, clar(59, T_C - T_EM + 1.0, 5), T_EM + 0.1, 0.16, 0.1)
    add(FIN, clar(36, T_D - T_C + 1.0, 6), T_C, 0.30, -0.05)                        # C under "and down again"
    add(FIN, clar(55, T_D - T_C + 1.0, 7), T_C + 0.1, 0.16, 0.1)
    add(FIN, clar(38, T_RES - T_D + 1.0, 8), T_D, 0.30, -0.05)                      # D under the start of line 109
    add(FIN, clar(57, T_RES - T_D + 1.0, 9), T_D + 0.1, 0.16, 0.1)
    tr = T_RES
    for j, (m, g) in enumerate(((43, 0.32), (55, 0.20), (59, 0.20), (62, 0.18), (67, 0.20))):   # G major: G, G, B, D, G
        add(FIN, clar(m, DUR - tr - 0.05 * j, 11 + j), tr + 0.05 * j, g, -0.2 + 0.1 * j)
    add(FIN, mbass(43, 0), tr, 0.40, 0.0)
    add(FIN, vib(79, 1, dur=4.5), tr + 0.02, 0.26, 0.25)
    add(FIN, vib(74, 0, dur=4.0), tr + 2 * BEAT, 0.12, -0.2)                        # a last quiet echo (D), two beats on
    out = (C * 0.80 + B * 0.62 + V * 0.42 + FIN * 0.80).astype(np.float64)
    del C, B, V, FIN
    # after the voice ends the bed steps 4 dB down; it fades with the picture over the last 2.5 s
    g = np.ones(n)
    t_v = E_(109)
    j0, j1 = int(t_v * SR), int((t_v + 1.5) * SR)
    g[j0:j1] = np.linspace(1.0, 0.63, j1 - j0); g[j1:] = 0.63
    k0 = int((DUR - 2.5) * SR)
    g[k0:] *= np.cos(np.linspace(0, math.pi / 2, n - k0)) ** 2
    # the courts (84-86): 6 dB lower still, level
    h0, h1 = int(HUSH[0] * SR), int(HUSH[1] * SR)
    hush = np.ones(n); hush[h0:h1] = 10 ** (-6 / 20)
    g *= smooth(hush, int(0.4 * SR))
    out *= g[:, None]
    out = np.tanh(out * 1.2) / np.tanh(1.2)
    # a gentle pre-duck: 8 dB down while the narrator speaks (from 0.35 s before a line, ramps of 0.15 s); over the calm
    # spans it holds down without lifting between lines (level: the care rules)
    pre = np.ones(n)
    for s_ in timing["segments"]:
        a_, b_ = int((s_["start"] - 0.35) * SR), int((s_["end"] + 0.05) * SR)
        pre[max(0, a_):max(0, b_)] = 10 ** (-8 / 20)
    for a_, b_ in CALM:
        pre[int(a_ * SR):int(b_ * SR)] = 10 ** (-8 / 20)
    pre = smooth(pre, int(0.15 * SR))
    out *= pre[:, None]
    # soft words: the whole bed 12 dB lower under them (not in the calm spans: they stay level)
    dip = np.ones(n)
    for a_, b_ in soft_words(7.0):
        if in_calm(a_):
            continue
        i0_, i1_ = int((a_ - 0.08) * SR), int((b_ + 0.05) * SR)
        dip[max(0, i0_):i1_] = 10 ** (-12 / 20)
    out *= smooth(dip, int(0.06 * SR))[:, None]
    # under every word the bed's upper band (above 650 Hz) steps down a further 20 dB (the calm spans: held down)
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
    out = highpass(out, 35.0)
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
          f"level {CALM[0][0]:.2f}-{CALM[0][1]:.2f}, hush {HUSH[0]:.2f}-{HUSH[1]:.2f} s, G major on 'nobody' at {T_RES:.2f} s")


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
