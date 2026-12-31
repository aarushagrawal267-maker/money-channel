"""The film's quiet score, synthesised (no samples, nothing to license): python3 films/L037_retirement_number/make_score.py
-> audio/score.wav (48 kHz stereo). Deterministic: re-running writes the same file. Reads audio/timing.json and
audio/words.json.

THE HOURGLASS SHELVES' score: an evening of calm. A slow, warm CELESTA / MUSIC-BOX-like melody (soft FM bells: a sine
carrier with a modulator at 3.5x whose index falls from 2.2 to 0.2 in half a second, a long soft decay, low-passed at
2.6 kHz) over a gentle STRING-LIKE PAD (detuned additive saw voices, 1.4 s swells, a slow shimmer of chorus, low-passed
at 1.5 kHz) and a soft HEARTBEAT-LIKE LOW PULSE (two low sine thumps, lub-dub, 58 / 50 Hz, low-passed at 220 Hz), in
F MAJOR at 64 beats a minute. Each chapter is its own section (from its J numeral to its last word); the 2.8 s turns hold
an open fifth under a single high bell on the payoff (each U plate's brush stroke).
The arc: the first line is the voice alone (the score enters after it); I-III contemplative: F - Dm7 - Bbmaj7 - Csus4/C,
the pulse once a bar, a bell note or two a bar; IV a little more motion: Dm - Bb - F - C with the bells in a slow
arpeggio and the pulse on beats 1 and 3; V calm: Bbmaj7 - F/A - Gm7 - C, the bells sparse, the pulse once every two bars;
CALM AND LEVEL under lines 82-85 (5D-5E: the tail, EPS-95): the pad alone, no new bell, the pre-duck held steady
(mix_final.py's steady sidechain key holds the ducking steady too); VI warm and settled: F - Bb - F/A - C, a gentle
rising melody; the finale: the pulse stops at the lift-off, the pad moves C -> F on "Twenty-five" -> Dm on
"thirty-three" -> Bb on "inflation" -> C on "flexibility" and RESOLVES on F major on "in a year" (a bell arpeggio F - A -
C - F), held, 4 dB lower once the voice ends, fading with the picture.
Not L036's clarinet-like tone and muted bass (E minor, 72 bpm), not L035's muted piano, cello drone and pizzicato (A minor
to C major, 78), not L034's kalimba tines, pad and sub-bass (E-flat major, 96), not L033's kantele, reed organ and bowed
drone (D Dorian, 66), not L032's tanpura and santoor (80), not L031's fingerpicked guitar (70), not L030's 63-bpm 6/8
electric piano, not L029's mallet bells (76 bpm, struck bars: here FM celesta bells over strings at 64), not L028's arpeggio
with felt piano, not L027's wooden mallets, not L026's 3/4, not L025's circuit pulse. No swell, no sting, nothing harsh;
energy above 4 kHz negligible (low-passed at 3 kHz).
Vocal care (L031-L036's method): an 8 dB pre-duck from 0.35 s before every line; under every word the band above 650 Hz
steps down a further 20 dB; under a soft word (its 1-4 kHz energy 7 dB under the median word's) the whole bed 12 dB lower
still; no new bell in the 0.45 s before a line starts or near a soft word.
    python3 films/L037_retirement_number/mix_final.py --project films/L037_retirement_number --music audio/score.wav \\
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
BPM = 64.0
BEAT = 60.0 / BPM
BAR = 4 * BEAT
LP = 3000.0

timing = json.loads((HERE / "audio" / "timing.json").read_text())
words = json.loads((HERE / "audio" / "words.json").read_text())["lines"]
DUR = timing["total_duration"]
seg = {s_["id"]: s_ for s_ in timing["segments"]}
L_ = lambda i: seg[i]["start"]                                       # noqa: E731
E_ = lambda i: seg[i]["end"]                                         # noqa: E731
LINES = {1: (1, 25), 2: (26, 40), 3: (41, 58), 4: (59, 71), 5: (72, 86), 6: (87, 107)}


def W_(i, word, nth=0):
    toks = [re.sub(r"[^a-z0-9'-]", "", t.lower()) for t in seg[i]["vo"].split()]
    hits = [k for k, t in enumerate(toks) if t == word] or [k for k, t in enumerate(toks) if word in t]
    return words[str(i)][hits[nth]][0]


T_LIFT = E_(107) + 1.10                                              # the lift-off begins (finale.py t_go)
T_F1, T_DM = W_(108, "twenty") - 0.10, W_(108, "thirty") - 0.10      # F on "Twenty-five", Dm on "thirty-three"
T_BB, T_C = W_(109, "inflation") - 0.10, W_(109, "flexibility") - 0.10
T_RES = W_(110, "in") - 0.05                                      # "in a year": the resolve
CALM = [(L_(82) - 0.35, E_(85) + 0.05)]                              # level: 5D-5E (the tail, EPS-95)
STARTS = [s_["start"] for s_ in timing["segments"]]
PAYOFFS = [E_(b) + 0.30 for ch, (a, b) in LINES.items() if ch < 6] + [E_(107) + 0.10]

# chords: (name, bass root MIDI, pad voicing MIDI, bell line [(beat, midi, beats)])
I_III = [("F", 41, (53, 57, 60, 65), [(0, 81, 2.0), (2, 77, 2.0)]),
         ("Dm7", 38, (53, 57, 60, 62), [(1, 74, 3.0)]),
         ("Bbmaj7", 34, (53, 57, 62, 65), [(0, 74, 1.5), (1.5, 77, 2.5)]),
         ("C", 36, (52, 55, 60, 64), [(2, 76, 2.0)])]
IV = [("Dm", 38, (53, 57, 62, 65), [(0, 74, 1), (1, 77, 1), (2, 81, 1), (3, 77, 1)]),
      ("Bb", 34, (53, 58, 62, 65), [(0, 74, 1), (1, 77, 1), (2, 82, 1), (3, 77, 1)]),
      ("F", 41, (53, 57, 60, 65), [(0, 72, 1), (1, 77, 1), (2, 81, 1), (3, 77, 1)]),
      ("C", 36, (52, 55, 60, 64), [(0, 72, 1), (1, 76, 1), (2, 79, 2)])]
V = [("Bbmaj7", 34, (53, 57, 62, 65), [(0, 77, 4)]), ("F/A", 33, (53, 57, 60, 65), []),
     ("Gm7", 31, (53, 58, 62, 65), [(2, 74, 2)]), ("C", 36, (52, 55, 60, 64), [])]
VI = [("F", 41, (53, 57, 60, 65), [(0, 72, 1.5), (1.5, 77, 0.5), (2, 81, 2)]),
      ("Bb", 34, (53, 58, 62, 65), [(0, 82, 1.5), (1.5, 81, 0.5), (2, 77, 2)]),
      ("F/A", 33, (53, 57, 60, 65), [(0, 79, 1), (1, 81, 1), (2, 84, 2)]),
      ("C", 36, (52, 55, 60, 64), [(0, 79, 2), (2, 76, 2)])]
CHORD = {"C": (36, (52, 55, 60, 64)), "F": (41, (53, 57, 60, 65)), "Dm": (38, (53, 57, 62, 65)), "Bb": (34, (53, 58, 62, 65))}


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12.0)


# ---------------------------------------------------------------- instruments
_CACHE = {}


def bell(m, dur=3.2, seed=0):
    """a soft celesta / music-box bell: FM (carrier f, modulator 3.5 f, index 2.2 -> 0.2 in about 0.5 s), a second quiet
    partial at 2 f, a 3 ms attack, a long soft decay (1.4 s), low-passed at 2.6 kHz"""
    key = ("b", m, round(dur, 1), seed % 2)
    if key in _CACHE:
        return _CACHE[key]
    f = hz(m)
    n = int(dur * SR); t = np.arange(n) / SR
    idx = 0.2 + 2.0 * np.exp(-t / 0.18)
    y = np.sin(2 * np.pi * f * t + idx * np.sin(2 * np.pi * 3.5 * f * t + 0.3 * (seed % 2)))
    y += 0.18 * np.sin(2 * np.pi * 2.0 * f * t) * np.exp(-t / 0.35)
    env = np.minimum(1.0, t / 0.003) * np.exp(-t / 1.4) * np.clip((dur - t) / 0.4, 0, 1)
    y = sosfilt(butter(2, 2600 / (SR / 2), output="sos"), y * env)
    _CACHE[key] = y / (np.max(np.abs(y)) + 1e-9)
    return _CACHE[key]


def pad(notes, dur, seed=0):
    """a string-like pad: per note three detuned additive saw voices (harmonics to 1.6 kHz, -1 / 0 / +1.2 cents x 6), a
    1.4 s swell and a 1.6 s release, a slow chorus shimmer; low-passed at 1.5 kHz"""
    key = ("p", tuple(notes), round(dur, 2), seed % 3)
    if key in _CACHE:
        return _CACHE[key]
    n = int(dur * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(700 + seed % 3)
    y = np.zeros(n)
    for m in notes:
        f0 = hz(m)
        for det in (-6.0, 0.0, 7.0):
            f = f0 * 2 ** (det / 1200.0)
            wob = 1 + 0.0012 * np.sin(2 * np.pi * rng.uniform(0.15, 0.35) * t + rng.uniform(0, 6))
            ph = 2 * np.pi * f * np.cumsum(wob) / SR + rng.uniform(0, 6)
            k = 1
            while f * k < 1600 and k <= 12:
                y += np.sin(k * ph) / k * (0.92 ** k)
                k += 1
    env = np.minimum(1.0, (t / 1.4) ** 1.5) * np.clip((dur - t) / 1.6, 0, 1)
    y = sosfilt(butter(4, 1500 / (SR / 2), output="sos"), y * env)
    _CACHE[key] = y / (np.max(np.abs(y)) + 1e-9)
    return _CACHE[key]


def pulse(seed=0):
    """a soft heartbeat-like low pulse: lub (58 Hz falling to 46) and dub (50 Hz falling to 42) 0.17 s later, each gone in
    a tenth of a second; low-passed at 220 Hz"""
    key = ("h", seed % 2)
    if key in _CACHE:
        return _CACHE[key]
    n = int(0.6 * SR); t = np.arange(n) / SR
    y = np.zeros(n)
    for at, f0, f1, a in ((0.0, 58.0, 46.0, 1.0), (0.17, 50.0, 42.0, 0.62)):
        i = int(at * SR); tt = t[: n - i]
        f = f0 + (f1 - f0) * np.clip(tt / 0.12, 0, 1)
        y[i:] += a * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / 0.095) * np.minimum(1.0, tt / 0.006)
    y = sosfilt(butter(2, 220 / (SR / 2), output="sos"), y)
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
    """(chords, bell density, pulse) at time t in chapter ch: the arc"""
    if in_calm(t):
        return V, "none", "none"
    if ch in (1, 2, 3):
        return I_III, ("sparse" if ch == 1 else "line"), "bar"
    if ch == 4:
        return IV, "arp", "half"
    if ch == 5:
        return V, "sparse", "two"
    return VI, "line", "bar"


def main():
    n = int(DUR * SR) + 1
    B, P, H, FIN = (np.zeros((n, 2), np.float32) for _ in range(4))
    rng = np.random.default_rng(2037)
    secs = sections()
    for ch, s0, s1 in secs:
        b0, bar_i = s0, 0
        while b0 < s1 - 0.2:
            chords, dens, pul = plan(ch, b0 + BAR / 2)
            name, root, voicing, line = chords[bar_i % 4]
            ln = min(BAR + 1.8, s1 - b0 + 1.2)
            add(P, pad(voicing, ln, bar_i), b0, 0.30, 0.0)
            add(P, pad((root + 12,), ln, bar_i + 1), b0, 0.20, -0.1)
            if dens != "none":
                for j, (bt, m, nb) in enumerate(line):
                    if dens == "sparse" and j > 0:
                        continue
                    at = b0 + bt * BEAT + rng.uniform(-0.006, 0.006)
                    if at >= s1 - 0.4 or near_soft(at) or near_line(at):
                        continue
                    add(B, bell(m, min(3.2, nb * BEAT + 2.0), bar_i + j), at, 0.30 if dens != "arp" else 0.22,
                        -0.25 + 0.5 * ((m - 72) / 12.0))
            beats = {"bar": (0,), "half": (0, 2), "two": (0,) if bar_i % 2 == 0 else (), "none": ()}[pul]
            for bt in beats:
                at = b0 + bt * BEAT
                if at >= s1 - 0.3 or near_line(at, 0.3) or near_soft(at):
                    continue
                add(H, pulse(bar_i + bt), at, 0.55, 0.0)
            b0 += BAR; bar_i += 1
    # the turns: an open fifth (F - C; into VI on C - G) from the chapter's end to the next numeral; a bell on the payoff
    for k, ((ch, s0, s1), (ch2, t0, t1)) in enumerate(zip(secs, secs[1:])):
        root = 48 if ch2 == 6 else 41
        add(P, pad((root, root + 7, root + 12), t0 - s1 + 1.6, 9 + k), s1 - 0.3, 0.30, 0.0)
        add(B, bell(84 if ch2 != 6 else 79, 3.0, k), PAYOFFS[k], 0.24, 0.3)
    add(B, bell(81, 3.0, 7), PAYOFFS[5], 0.22, 0.3)                    # U6's payoff (A)
    # the finale: the pulse stops at the lift-off; C under the lift-off, F on "Twenty-five", Dm on "thirty-three", Bb on
    # "inflation", C on "flexibility", then F major on "in a year"
    marks = [(T_LIFT, "C"), (T_F1, "F"), (T_DM, "Dm"), (T_BB, "Bb"), (T_C, "C"), (T_RES, "F")]
    for (ta, nm), (tb, _) in zip(marks, marks[1:] + [(DUR, None)]):
        root, voicing = CHORD[nm]
        d = tb - ta + 1.6
        add(FIN, pad(voicing, d, int(ta)), ta, 0.32, 0.0)
        add(FIN, pad((root + 12,), d, int(ta) + 1), ta, 0.22, -0.1)
    for j, m in enumerate((67, 72, 76)):                              # a slow rising bell phrase in the lift-off (C)
        at = T_LIFT + 0.25 + j * 0.62
        if not near_line(at, 0.3):
            add(FIN, bell(m + 12, 3.0, 40 + j), at, 0.20, -0.2 + 0.2 * j)
    tr = T_RES
    for j, m in enumerate((77, 81, 84, 89)):                          # the resolve: F - A - C - F, one after another
        add(FIN, bell(m, 4.5, 60 + j), tr + 0.32 * j, 0.24 - 0.02 * j, -0.3 + 0.2 * j)
    add(FIN, pulse(0), tr, 0.35, 0.0)
    out = (B * 0.70 + P * 0.62 + H * 0.55 + FIN * 0.78).astype(np.float64)
    del B, P, H, FIN
    # after the voice ends the bed steps 4 dB down; it fades with the picture over the last 3 s
    g = np.ones(n)
    t_v = E_(110)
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
          f"level {CALM[0][0]:.2f}-{CALM[0][1]:.2f} s, F major on 'in a year' at {T_RES:.2f} s")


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
