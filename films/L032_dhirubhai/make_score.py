"""The film's quiet score, synthesised (no samples, nothing to license): python3 films/L032_dhirubhai/make_score.py
-> audio/score.wav (48 kHz stereo). Deterministic: re-running writes the same file.

THE THAAN's score: a Mumbai morning in a cloth market. A soft TANPURA-like drone on Sa and Pa (its four strings plucked in a
slow cycle, Pa - Sa - Sa - low Sa, each note an additive string tone whose bright partials shimmer slowly, as a tanpura's
jawari does), with a low sine bed on Sa and Pa under it; over it a gentle SANTOOR-like line (short Karplus-Strong strikes
of hammered strings, often struck twice, low-passed so nothing competes with the voice) on the major pentatonic S R G P D
in C (C D E G A), 80 beats a minute, in cycles of eight beats (6 s); from Naroda (chapter II, line 19) a soft HAND-DRUM
pulse (a low synthesised thump and a muted tap, a keherwa-like eight-beat cycle) as the business starts to make things.
It is sparse in I (the drone and a few notes), the drum enters in II and stays light in III, fuller at THE CHAIN in IV
(lines 41-52: the taps fill in, a second santoor voice an octave up from line 50, rising as the links light on line 52),
then lighter for 53-54; from LINE 55 it thins to the drone and one soft note a cycle and stays exactly so, LEVEL, through
lines 58-62 (the care rules: no swell, no dip, no silence, no change at 58: the pre-duck holds steady from line 55 to line
63 and the mix's sidechain key holds the ducking steady there too: mix_final.py); in VI it returns warmly (the drum light
again, a lyrical line), and in the finale the drum stops at the lift-off, a slow rising phrase carries the pull-back, and
it RESOLVES on Sa on the last word ("copying"): a struck Sa chord, the tanpura on Sa, held through the end screen, lower once
the voice ends, fading with the picture. Not L031's D-major fingerpicked guitar at 70 bpm with a bowed pad and cello drone,
not L030's 63-bpm 6/8 electric piano, not L029's 76-bpm F-major mallets, not L028's 96-bpm plucked arpeggio and felt piano,
not L027's 84-bpm wooden mallet ostinato, not L026's homely 3/4, not L025's circuit pulse.
Vocal care (L031's method): an 8 dB pre-duck from 0.35 s before every line; under every word the band above about 900 Hz
(above about 650 Hz) steps down a further 20 dB; under a soft word (its 1-4 kHz energy 7 dB under the median word's) the whole bed 12 dB lower
still; no new santoor strike in the 0.45 s before a line starts; low-passed at 3 kHz.
    python3 films/L032_dhirubhai/mix_final.py --project films/L032_dhirubhai --music audio/score.wav --music-db -5 \\
        --sfx-db -8 --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4
"""
import json
import math
import pathlib
import subprocess
import sys
import wave

import numpy as np
from scipy.signal import butter, lfilter, sosfilt, sosfiltfilt

HERE = pathlib.Path(__file__).resolve().parent
SR = 48000
BPM = 80.0
BEAT = 60.0 / BPM
CYCLE = 8 * BEAT
LP = 3000.0

timing = json.loads((HERE / "audio" / "timing.json").read_text())
words = json.loads((HERE / "audio" / "words.json").read_text())["lines"]
DUR = timing["total_duration"]
seg = {s_["id"]: s_ for s_ in timing["segments"]}
LINES = {1: (1, 18), 2: (19, 29), 3: (30, 40), 4: (41, 54), 5: (55, 63), 6: (64, 81)}
L_ = lambda i: seg[i]["start"]                                       # noqa: E731
E_ = lambda i: seg[i]["end"]                                         # noqa: E731
T_LAST = words["83"][-1][0]                                          # the last word, "copying"
T_LIFT = E_(81) + 1.10                                               # the lift-off begins (finale.py t_go)
T_CALM0, T_CALM1 = L_(55) - 0.35, E_(63) + 0.05                      # lines 55-63: level (the care rules)
STARTS = [s_["start"] for s_ in timing["segments"]]

NOTE = {"C": 0, "D": 2, "E": 4, "G": 7, "A": 9}
PENTA = ["C", "D", "E", "G", "A"]


def hz(name, octave):
    return 440.0 * 2 ** ((NOTE[name] + 12 * (octave + 1) - 69) / 12.0)


def deg(k, base_oct=4):
    """pentatonic degree k (0 = Sa in base_oct; may be negative or above 4)"""
    o, d = divmod(k, 5)
    return hz(PENTA[d], base_oct + o)


# ---------------------------------------------------------------- instruments
_CACHE = {}


def tanpura_note(f, seed, dur=4.6):
    """a tanpura-like string: additive partials 1..14 with 1/k amplitudes; a slow 'jawari' shimmer moves a soft formant up
    through the partials as the note rings; 10 ms attack, a long decay"""
    key = ("tan", round(f, 2), seed % 2)
    if key in _CACHE:
        return _CACHE[key]
    rng = np.random.default_rng(seed % 2 + 11)
    n = int(dur * SR); t = np.arange(n) / SR
    out = np.zeros(n)
    centre = 3.0 + 7.0 * (1 - np.exp(-t / 1.4))                      # the formant drifts up the partials
    for k in range(1, 15):
        fk = f * k
        if fk > 2600:
            break
        w = np.exp(-((k - centre) ** 2) / 6.0)
        amp = (1.0 / k) * (0.35 + 0.9 * w)
        out += np.sin(2 * np.pi * fk * (1 + rng.uniform(-0.0006, 0.0006)) * t + rng.uniform(0, 6)) * amp * np.exp(-t / (3.2 / (1 + 0.08 * k)))
    out *= np.minimum(1.0, t / 0.010) * np.clip((dur - t) / 0.6, 0, 1)
    _CACHE[key] = out / np.max(np.abs(out))
    return _CACHE[key]


def _ks(f, seed, dur=1.6, bright=0.55):
    """one Karplus-Strong strike (a hammered steel string): a short noise burst through a tuned loop (fractional all-pass,
    averaging low-pass); the loop gain sets a shortish ring"""
    rng = np.random.default_rng(seed)
    P = SR / f
    rho = 0.45
    N = int(math.floor(P - rho - 1e-6))
    d = P - rho - N
    c = (1 - d) / (1 + d)
    g = 0.9962 - 0.0008 * max(0.0, math.log2(f / 260.0))
    n = int(dur * SR)
    ex = np.zeros(n)
    Lb = N + 1
    burst = rng.uniform(-1, 1, Lb)
    burst = sosfilt(butter(2, min(0.95, (1500 + 2400 * bright) / (SR / 2)), output="sos"), burst)
    k = max(1, int(Lb * 0.12))                                       # the hammer's strike point
    burst[k:] -= 0.5 * burst[:-k]
    ex[:Lb] = burst
    a = np.zeros(N + 3); a[0] = 1.0; a[1] = c
    a[N] -= g * c * (1 - rho); a[N + 1] -= g * (c * rho + 1 - rho); a[N + 2] -= g * rho
    y = lfilter(np.array([1.0, c]), a, ex)
    t = np.arange(n) / SR
    y *= np.clip((dur - t) / 0.3, 0, 1)
    return y / (np.max(np.abs(y)) + 1e-9)


def santoor(f, seed):
    key = ("san", round(f, 2), seed % 3)
    if key not in _CACHE:
        _CACHE[key] = _ks(f, 31 + seed % 3)
    return _CACHE[key]


def thump(seed):
    """the hand drum's low stroke: a pitched thump falling 120 -> 66 Hz, a soft skin noise"""
    key = ("thump", seed % 2)
    if key not in _CACHE:
        n = int(0.6 * SR); t = np.arange(n) / SR
        f = 66 + 54 * np.exp(-t / 0.05)
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.22)
        rng = np.random.default_rng(7 + seed % 2)
        nz = sosfilt(butter(2, [80 / (SR / 2), 420 / (SR / 2)], btype="band", output="sos"), rng.standard_normal(n))
        x += nz / np.max(np.abs(nz)) * np.exp(-t / 0.03) * 0.15
        _CACHE[key] = x * np.minimum(1.0, t / 0.003)
    return _CACHE[key]


def tap(seed):
    """the hand drum's muted tap: a short damped tone and a little filtered noise (under 1.5 kHz)"""
    key = ("tap", seed % 3)
    if key not in _CACHE:
        n = int(0.2 * SR); t = np.arange(n) / SR
        rng = np.random.default_rng(17 + seed % 3)
        x = np.sin(2 * np.pi * rng.uniform(430, 520) * t) * np.exp(-t / 0.035) * 0.6
        nz = sosfilt(butter(2, [400 / (SR / 2), 1400 / (SR / 2)], btype="band", output="sos"), rng.standard_normal(n))
        x += nz / np.max(np.abs(nz)) * np.exp(-t / 0.012) * 0.35
        _CACHE[key] = x * np.minimum(1.0, t / 0.002)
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
    buf[i:i + len(s), 0] += s * gain * l_
    buf[i:i + len(s), 1] += s * gain * r_


SPEECH = [(s_["start"] - 0.1, s_["end"] + 0.1) for s_ in timing["segments"]]


def in_speech(at, dur=0.6):
    return any(a_ < at + dur and at < b_ for a_, b_ in SPEECH)


_SOFT = []


def near_soft(at):
    """a strike would start just before or under a quiet word (its 1-4 kHz energy 8 dB under the median word's)"""
    if not _SOFT:
        _SOFT.extend(soft_words(8.0))
    return any(a_ - 0.3 < at < b_ + 0.05 for a_, b_ in _SOFT)


def near_line(at, before=0.45):
    return any(0 <= s_ - at < before for s_ in STARTS)


# ---------------------------------------------------------------- the plan
def density(t):
    """santoor notes a cycle and drum level at time t (the arc of the film)"""
    if t < L_(19) - 0.3:                                             # I: drone and a few notes
        return 2.0, 0.0
    if t < L_(30) - 0.3:                                             # II: the drum enters at Naroda
        return 3.0, 0.7
    if t < L_(41) - 0.3:                                             # III
        return 3.5, 0.75
    if t < L_(50):                                                   # IV: fuller at the chain
        return 4.5, 0.9
    if t < E_(52) + 0.3:                                             # IV 50-52: rising as the links light
        return 6.0, 1.0
    if t < T_CALM0:                                                  # IV 53-54 and the 4->5 turn: lighter
        return 4.0, 0.8
    if t < L_(64) - 0.3:                                             # V from line 55: the drone and one note a cycle
        return 1.0, 0.0
    if t < T_LIFT:                                                   # VI: warmly again
        return 3.5, 0.6
    return 0.0, 0.0


def melody(rng, n, start_deg):
    """a short pentatonic phrase: mostly steps, a leap now and then, ending on Sa, Ga or Pa"""
    out = [start_deg]
    for _ in range(n - 1):
        step = rng.choice([-1, 1, 1, -1, 2, -2, 0], p=[0.25, 0.28, 0.12, 0.12, 0.08, 0.08, 0.07])
        out.append(int(np.clip(out[-1] + step, -2, 7)))
    end = min([0, 2, 3, 5, 7], key=lambda d: abs(d - out[-1]))
    out[-1] = end
    return out


def main():
    n = int(DUR * SR) + 1
    tan, bed, san, drum = (np.zeros((n, 2)) for _ in range(4))
    rng = np.random.default_rng(2027)
    # the tanpura: Pa, Sa, Sa, low Sa, one string every 1.5 s, from frame 0 to the end (the same all through)
    strings = [(hz("G", 2), -0.25), (hz("C", 3), 0.1), (hz("C", 3), 0.2), (hz("C", 2), -0.1)]
    k, t = 0, 0.0
    while t < DUR:
        f, p = strings[k % 4]
        add(tan, tanpura_note(f, k), t, 0.30 if k % 4 != 3 else 0.36, p)
        k += 1; t += 1.5
    # the low sine bed on Sa and Pa (very soft, steady)
    tt = np.arange(n) / SR
    s_bed = (np.sin(2 * np.pi * hz("C", 2) * tt) * 0.5 + np.sin(2 * np.pi * hz("G", 2) * tt) * 0.25
             + np.sin(2 * np.pi * hz("C", 3) * tt) * 0.2)
    bed[:, 0] += s_bed * 0.07; bed[:, 1] += s_bed * 0.07
    # the santoor and the drum, cycle by cycle
    c0 = 0.0
    while c0 < T_LIFT:
        notes, dlev = density(c0 + CYCLE / 2)
        # santoor: phrases on the eighth-note grid (0.375 s)
        if notes > 0:
            n_ph = max(1, int(round(notes + rng.uniform(-0.4, 0.4))))
            slots = sorted(rng.choice(16, size=min(16, n_ph), replace=False))
            if notes <= 1.0:
                slots = [4]                                           # V: one soft note a cycle, in the same place
            phrase = melody(rng, len(slots), int(rng.choice([0, 2, 3, 4])))
            base = 4 if not (L_(50) <= c0 < E_(52)) else 4
            for j, (sl, dg) in enumerate(zip(slots, phrase)):
                at = c0 + sl * BEAT / 2
                if near_line(at) or near_soft(at) or at >= T_LIFT:
                    continue
                f = deg(dg, base if notes > 1.0 else 4)
                vel = 0.32 if notes > 1.0 else 0.22
                add(san, santoor(f, j + int(c0)), at, vel, -0.15 + 0.3 * rng.random())
                if notes > 1.0 and rng.random() < 0.45:               # the santoor's double strike
                    add(san, santoor(f, j + 1 + int(c0)), at + 0.075, vel * 0.55, 0.1)
                if L_(50) <= at < E_(52) + 0.3 and rng.random() < 0.6 and not in_speech(at + BEAT / 4):   # IV: a second
                    # voice an octave up, only between the words (it would sit in the voice's band)
                    add(san, santoor(f * 2, j + 2 + int(c0)), at + BEAT / 4, vel * 0.35, 0.3)
        # the drum: a keherwa-like eight-beat cycle; the level is dlev
        if dlev > 0:
            pat_thump = [0, 5] if dlev >= 0.8 else [0, 4]
            pat_tap = [1, 2, 3, 6, 7] if dlev >= 0.85 else [2, 6, 7] if dlev >= 0.7 else [2, 6]
            for b in pat_thump:
                add(drum, thump(b), c0 + b * BEAT, 0.42 * dlev, -0.05)
            for b in pat_tap:
                if not near_soft(c0 + b * BEAT):
                    add(drum, tap(b + int(c0)), c0 + b * BEAT, 0.20 * dlev, 0.12)
            if dlev >= 1.0:                                           # 50-52: soft off-beat taps
                for b in (1.5, 3.5, 5.5, 7.5):
                    if not near_soft(c0 + b * BEAT):
                        add(drum, tap(int(b * 2) + int(c0)), c0 + b * BEAT, 0.10, 0.18)
        c0 += CYCLE
    # the drum fades in at Naroda (two cycles), out over the 4->5 turn, in again at VI, out at the lift-off
    dg = np.zeros(n)
    for a_, b_, fi, fo in ((L_(19) - 0.3, E_(54) + 2.0, 2 * CYCLE, 2.0), (L_(64) - 0.3, T_LIFT, CYCLE, 1.2)):
        i0, i1 = int(a_ * SR), int(b_ * SR)
        dg[i0:i1] = 1.0
        kf = int(fi * SR); dg[i0:i0 + kf] *= np.linspace(0, 1, kf) ** 2
        ko = int(fo * SR); dg[i1 - ko:i1] *= np.linspace(1, 0, ko)
    drum *= dg[:, None]
    # the finale: a slow rising phrase under the lift-off, then Sa on the last word ("copying")
    fin = np.zeros((n, 2))
    rise = [0, 2, 3, 4, 5, 7]
    for j, dg_ in enumerate(rise):
        at = T_LIFT + 0.1 + j * 0.42
        if near_line(at, 0.3):
            continue
        add(fin, santoor(deg(dg_, 4), 50 + j), at, 0.26, -0.2 + 0.08 * j)
    tg = T_LAST
    chord = [hz("C", 3), hz("G", 3), hz("C", 4), hz("E", 4), hz("G", 4)]
    for j, f in enumerate(chord):
        add(fin, _ks(f, 90 + j, dur=min(DUR - tg, 6.0), bright=0.4), tg + 0.04 * j, 0.30 - 0.03 * j, -0.3 + 0.15 * j)
        add(fin, _ks(f, 95 + j, dur=min(DUR - tg - 0.1, 5.5), bright=0.35), tg + 0.04 * j + 0.08, 0.14, 0.2)
    add(fin, tanpura_note(hz("C", 2), 0, dur=min(DUR - tg, 6.5)), tg, 0.36, 0.0)
    for j, f in enumerate([hz("G", 4), hz("E", 4), hz("C", 4)]):          # a last quiet echo, two beats on
        add(fin, santoor(f, 70 + j), tg + 2 * BEAT * 2 + 0.2 * j, 0.12, 0.25)
    # the mix of the instruments
    out = tan * 0.55 + bed * 1.0 + san * 0.75 + drum * 0.85 + fin * 0.80
    # after the voice ends the bed steps 5 dB down; it fades with the picture over the last 2.2 s
    g = np.ones(n)
    t_v = E_(83)
    j0, j1 = int(t_v * SR), int((t_v + 1.5) * SR)
    g[j0:j1] = np.linspace(1.0, 0.56, j1 - j0); g[j1:] = 0.56
    k0 = int((DUR - 2.2) * SR)
    g[k0:] *= np.cos(np.linspace(0, math.pi / 2, n - k0)) ** 2
    out *= g[:, None]
    out = np.tanh(out * 1.2) / np.tanh(1.2)
    # a gentle pre-duck: 8 dB down while the narrator speaks (from 0.35 s before a line, ramps of 0.15 s); from line 55 to
    # line 63 it holds down without lifting between lines (level: the care rules)
    pre = np.ones(n)
    for s_ in timing["segments"]:
        a_, b_ = int((s_["start"] - 0.35) * SR), int((s_["end"] + 0.05) * SR)
        pre[max(0, a_):max(0, b_)] = 10 ** (-8 / 20)
    pre[int(T_CALM0 * SR):int(T_CALM1 * SR)] = 10 ** (-8 / 20)
    kk = int(0.15 * SR)
    pre = smooth(pre, kk)
    out *= pre[:, None]
    # soft words: the whole bed 12 dB lower under them
    dip = np.ones(n)
    for a_, b_ in soft_words(7.0):
        if T_CALM0 < a_ < T_CALM1:
            continue                                                  # 55-63: level (these lines' words keep their margin by the steady duck)
        i0_, i1_ = int((a_ - 0.08) * SR), int((b_ + 0.05) * SR)
        dip[max(0, i0_):i1_] = 10 ** (-12 / 20)
    out *= smooth(dip, int(0.06 * SR))[:, None]
    # under every word the bed's upper band (above about 900 Hz) steps down a further 16 dB (55-63: held down throughout)
    gate = np.ones(n)
    for s_ in timing["segments"]:
        a_, b_ = int((s_["start"] - 0.3) * SR), int((s_["end"] + 0.1) * SR)
        gate[max(0, a_):max(0, b_)] = 10 ** (-20 / 20)
    gate[int(T_CALM0 * SR):int(T_CALM1 * SR)] = 10 ** (-20 / 20)
    kk = int(0.12 * SR)
    gate = smooth(gate, kk)
    lo = lowpass(out, 650.0)
    out = lo + (out - lo) * gate[:, None]
    out = lowpass(out, LP)
    out = highpass(out, 40.0)
    peak = np.abs(out).max()
    out *= 0.5 / peak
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
          f"drum from {L_(19):.2f} s, level {T_CALM0:.2f}-{T_CALM1:.2f} s, Sa chord at {T_LAST:.2f} s ('copying')")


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
