"""The film's quiet score, synthesised (no samples, nothing to license): python3 films/L034_buy_a_stock/make_score.py
-> audio/score.wav (48 kHz stereo). Deterministic: re-running writes the same file. Reads audio/timing.json,
audio/words.json and sfx_cues.json (the carrier's slides and 3C's clock: run render.py --cues first).

THE RELAY's score: a Mumbai morning commute. A soft KALIMBA-like pattern (short FM tines: a sine carrier with a fast-decaying
modulation for the thumb's attack and a faint inharmonic overtone, low-passed) playing a light, steady eighth-note figure
in E-FLAT MAJOR at 96 beats a minute over a warm, slow PAD (detuned saw voices through a low-pass, a gentle swell each
chord) on Eb - Cm - Ab - Bb, a warm SUB-BASS note on the downbeats (a sine with a little second harmonic), and a soft
SHAKER-like roll (band-limited ticks under 3.4 kHz) that follows the carrier: it plays only while the tiffin carrier
slides along the runner (sfx_cues.json's jute cues), so the pulse travels with the order.
Each chapter is its own section: the pattern starts on Eb at the chapter's first words (its J numeral) and stops at its
last; the 2.8 s turns hold the pad on Bb (the V chord) with a three-note pickup into the next chapter's downbeat.
The arc: I light (half the eighths), II-III fuller (every eighth, the sub on every downbeat), III's night a gentle CLOCK
motif (tick ... tock on two tines, every beat, while 3C's clock sweeps through the night, the pattern resting), IV warm,
V moderate (nothing that gloats over the fees), VI: LEVEL and calm under the Karvy lines (86-91) and the IPF (97-99) (the
pad and one soft tine every two bars; the pre-duck held steady over those lines and mix_final.py's steady sidechain key
holds the ducking steady too), a gentle return under the dated rules (92-96), light under the lessons (100-104); in the
finale the pulse stops at the lift-off, a slow rising tine phrase carries the pull-back over Ab, then Bb under line 106,
and it RESOLVES warmly on Eb major (with its third) on "in your name": tines, pad and sub, held, lower once the voice ends,
fading with the picture.
Not L033's kantele, reed organ and bowed drone in D Dorian at 66 bpm, not L032's tanpura and santoor at 80 bpm with a hand
drum, not L031's D-major fingerpicked guitar at 70 bpm, not L030's 63-bpm 6/8 electric piano, not L029's 76-bpm F-major
mallet bells, not L028's 96-bpm plucked arpeggio with felt piano (no piano here; tines and a pad), not L027's 84-bpm
wooden mallet ostinato, not L026's 3/4, not L025's circuit pulse. No swell anywhere; nothing harsh; energy above 4 kHz
negligible.
Vocal care (L031-L033's method): an 8 dB pre-duck from 0.35 s before every line; under every word the band above 650 Hz
steps down a further 20 dB; under a soft word (its 1-4 kHz energy 7 dB under the median word's) the whole bed 12 dB lower
still; no new tine in the 0.45 s before a line starts or near a soft word; low-passed at 3 kHz.
    python3 films/L034_buy_a_stock/mix_final.py --project films/L034_buy_a_stock --music audio/score.wav --music-db -5 \\
        --sfx-db -8 --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4
"""
import json
import math
import pathlib
import subprocess
import sys
import wave

import numpy as np
from scipy.signal import butter, sosfilt, sosfiltfilt

HERE = pathlib.Path(__file__).resolve().parent
SR = 48000
BPM = 96.0
BEAT = 60.0 / BPM
BAR = 4 * BEAT
E8 = BEAT / 2
LP = 3000.0

timing = json.loads((HERE / "audio" / "timing.json").read_text())
words = json.loads((HERE / "audio" / "words.json").read_text())["lines"]
cues = json.loads((HERE / "sfx_cues.json").read_text())["cues"]
DUR = timing["total_duration"]
seg = {s_["id"]: s_ for s_ in timing["segments"]}
L_ = lambda i: seg[i]["start"]                                       # noqa: E731
E_ = lambda i: seg[i]["end"]                                         # noqa: E731
LINES = {1: (1, 25), 2: (26, 39), 3: (40, 56), 4: (57, 72), 5: (73, 85), 6: (86, 104)}
T_LIFT = E_(104) + 1.10                                              # the lift-off begins (finale.py t_go)
T_NAME = [a for a, b in words["106"]][-3]                            # "in your name": the word "in"
CALM = [(L_(86) - 0.35, E_(91) + 0.05), (L_(97) - 0.35, E_(99) + 0.05)]   # level: the Karvy lines; the IPF and its limits
STARTS = [s_["start"] for s_ in timing["segments"]]
JUTE = [(c["t"], c.get("dur", 1.0)) for c in cues if c["type"] == "jute"]
CLOCK = [(c["t"], c.get("dur", 6.0)) for c in cues if c["type"] == "clock"]

# E-flat major; MIDI numbers
CHORDS = [("Eb", [51, 58, 63, 67], 39, [63, 67, 70, 75]), ("Cm", [48, 55, 63, 67], 36, [60, 63, 67, 72]),
          ("Ab", [44, 56, 60, 63], 32, [60, 63, 68, 72]), ("Bb", [46, 53, 62, 65], 34, [62, 65, 70, 74])]
PAT_A = [0, 2, 3, 2, 1, 2, 3, 2]                                     # indices into the chord's four tines, per eighth
PAT_B = [3, 2, 0, 2, 1, 3, 2, 1]
MASKS = {8: [1, 1, 1, 1, 1, 1, 1, 1], 6: [1, 0, 1, 1, 1, 0, 1, 1], 5: [1, 0, 1, 1, 0, 0, 1, 1], 4: [1, 0, 1, 0, 1, 0, 1, 0],
         3: [1, 0, 0, 1, 0, 0, 1, 0], 0: [0] * 8}


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12.0)


# ---------------------------------------------------------------- instruments
_CACHE = {}


def tine(m, seed=0, dur=1.3):
    """a kalimba-like tine: FM (carrier f, modulator 3f, index decaying in 12 ms: the thumb's bright attack), a faint
    inharmonic overtone at 5.93 f (decaying in 50 ms), a 2 ms thumb click; the ring decays in about 0.5 s"""
    key = ("t", m, seed % 3, round(dur, 1))
    if key in _CACHE:
        return _CACHE[key]
    f = hz(m)
    n = int(dur * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(100 + seed % 3)
    idx = 2.0 * np.exp(-t / 0.012)
    y = np.sin(2 * np.pi * f * t + idx * np.sin(2 * np.pi * 3.0 * f * t))
    y += 0.22 * np.sin(2 * np.pi * 5.93 * f * t + rng.uniform(0, 6)) * np.exp(-t / 0.05)
    env = np.exp(-t / (0.62 - 0.004 * (m - 60))) * np.minimum(1.0, t / 0.0015)
    y *= env
    k = int(0.002 * SR)
    y[:k] += rng.uniform(-1, 1, k) * 0.15 * np.linspace(1, 0, k)
    y *= np.clip((dur - t) / 0.2, 0, 1)
    y = sosfilt(butter(2, 3200 / (SR / 2), output="sos"), y)
    _CACHE[key] = y / (np.max(np.abs(y)) + 1e-9)
    return _CACHE[key]


def pad(notes, dur, seed=0):
    """a warm pad chord: two detuned band-limited saws per note through a low-pass at 1.1 kHz, a 0.6 s attack, a gentle
    swell to mid-chord and a 0.9 s release"""
    key = ("p", tuple(notes), round(dur, 2))
    if key in _CACHE:
        return _CACHE[key]
    n = int(dur * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(seed + 7)
    out = np.zeros(n)
    for m in notes:
        f = hz(m)
        for det in (-6.0, 6.0):
            fr = f * (1 + det / 1200.0)
            ph = rng.uniform(0, 6)
            for k in range(1, 14):
                if fr * k > 2200:
                    break
                out += np.sin(2 * np.pi * fr * k * t + ph * k) / k
    out = sosfilt(butter(2, 1100 / (SR / 2), output="sos"), out)
    env = np.minimum(1.0, t / 0.6) * np.clip((dur - t) / 0.9, 0, 1)
    env *= 0.9 + 0.1 * np.sin(np.pi * np.clip(t / dur, 0, 1))
    out *= env
    _CACHE[key] = out / (np.max(np.abs(out)) + 1e-9)
    return _CACHE[key]


def sub(m, dur=0.9):
    """a warm sub-bass note: a sine with a little second harmonic, quick attack, about 0.4 s decay"""
    key = ("s", m, round(dur, 1))
    if key in _CACHE:
        return _CACHE[key]
    f = hz(m)
    n = int(dur * SR); t = np.arange(n) / SR
    y = np.sin(2 * np.pi * f * t) + 0.18 * np.sin(4 * np.pi * f * t)
    y *= np.minimum(1.0, t / 0.012) * np.exp(-t / 0.42) * np.clip((dur - t) / 0.1, 0, 1)
    _CACHE[key] = y / (np.max(np.abs(y)) + 1e-9)
    return _CACHE[key]


def shaker_roll(dur, seed):
    """a soft shaker-like roll: sixteenth-note ticks of band-limited noise (1.2-3.4 kHz), swelling and settling"""
    n = int((dur + 0.2) * SR)
    out = np.zeros(n)
    rng = np.random.default_rng(seed)
    step = BEAT / 4
    k = 0
    at = 0.0
    while at < dur:
        u = at / max(dur, 1e-6)
        a = math.sin(math.pi * min(1.0, u)) ** 0.8 * (1.0 if k % 2 == 0 else 0.6)
        m = int(0.035 * SR)
        x = rng.standard_normal(m) * np.exp(-np.arange(m) / (0.008 * SR))
        i = int(at * SR)
        out[i:i + m] += x[: n - i] * a
        at += step; k += 1
    return sosfilt(butter(2, [1200 / (SR / 2), 3400 / (SR / 2)], btype="band", output="sos"), out)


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


def in_clock(t):
    return any(a_ <= t < a_ + d_ for a_, d_ in CLOCK)


# ---------------------------------------------------------------- the plan
def sections():
    """each chapter a section: from its J numeral (L(first) - 0.30) to its last word + 0.30; chapter 6 to the lift-off"""
    out = []
    for ch, (a, b) in LINES.items():
        s0 = 0.0 if ch == 1 else L_(a) - 0.30
        s1 = T_LIFT if ch == 6 else E_(b) + 0.30
        out.append((ch, s0, s1))
    return out


def density(ch, t):
    """(eighths a bar, sub on the downbeat, pattern) at time t in chapter ch: the arc"""
    if in_calm(t):
        return "calm", False
    if in_clock(t):
        return "clock", False
    if ch == 1:
        return 4 if t > L_(7) - 0.3 else 3, False                     # I: light (the hook: 3 a bar)
    if ch in (2, 3):
        return 8, True                                               # II-III: fuller
    if ch == 4:
        return 6, True                                               # IV: warm
    if ch == 5:
        return 5, True                                               # V: moderate
    if t < L_(97) - 0.35:
        return 4, True                                               # VI: the dated rules (after the calm Karvy lines)
    return 3, False                                                  # VI: the lessons


def main():
    n = int(DUR * SR) + 1
    P, T, S, K, FIN = (np.zeros((n, 2), np.float32) for _ in range(5))
    rng = np.random.default_rng(2034)
    secs = sections()
    for ch, s0, s1 in secs:
        b0, bar_i = s0, 0
        while b0 < s1 - 0.2:
            name, pnotes, root, tines = CHORDS[bar_i % 4]
            calm_bar = in_calm(b0 + BAR / 2)
            add(P, pad(pnotes, min(BAR + 0.9, s1 - b0 + 0.9), seed=bar_i % 4), b0, 0.55 if calm_bar else 0.62, -0.05 + 0.1 * (bar_i % 2))
            d, sub_on = density(ch, b0 + BAR / 2)
            pat = PAT_B if bar_i % 4 == 3 else PAT_A
            if d == "calm":                                          # one soft tine every two bars, always the same place
                if bar_i % 2 == 0:
                    at = b0 + 4 * E8
                    if at < s1 and not near_line(at) and not near_soft(at):
                        add(T, tine(tines[2], bar_i), at, 0.16, 0.1)
                add(S, sub(root, 1.6), b0, 0.30 if bar_i % 2 == 0 else 0.0, 0.0)
            elif d == "clock":                                       # III's night: tick ... tock, every beat
                for b in range(4):
                    at = b0 + b * BEAT
                    if at < s1 and not near_soft(at):
                        add(T, tine(70 if b % 2 == 0 else 65, b, dur=0.8), at, 0.17, -0.25 if b % 2 == 0 else 0.25)
            else:
                mask = MASKS[d]
                for j in range(8):
                    at = b0 + j * E8 + rng.uniform(-0.004, 0.004)
                    if not mask[j] or at >= s1 - 0.05 or near_line(at) or near_soft(at):
                        continue
                    vel = (0.30 if j == 0 else 0.22 if j % 2 == 0 else 0.18) * rng.uniform(0.92, 1.0)
                    add(T, tine(tines[pat[j]], j + bar_i), at, vel, -0.3 + 0.6 * (pat[j] / 3))
                if sub_on:
                    add(S, sub(root), b0, 0.55, 0.0)
            b0 += BAR; bar_i += 1
    # the turns: the pad holds Bb (V) from the chapter's end to the next numeral; a three-note pickup into the downbeat
    for (ch, s0, s1), (ch2, t0, t1) in zip(secs, secs[1:]):
        add(P, pad(CHORDS[3][1], t0 - s1 + 1.2, seed=9), s1 - 0.3, 0.5, 0.0)
        for j, m in enumerate((58, 60, 62)):
            at = t0 - (3 - j) * E8
            if not in_speech(at, 0.2):
                add(T, tine(m, 40 + j), at, 0.15 + 0.03 * j, -0.15 + 0.15 * j)
    # the shaker follows the carrier: a soft roll while it slides along the runner (never in the calm spans)
    for k, (t0, d) in enumerate(JUTE):
        if in_calm(t0) or in_calm(t0 + d) or t0 > T_LIFT - 0.2:
            continue
        add(K, shaker_roll(min(1.6, d), 300 + k), t0, 0.22 if not in_speech(t0, d) else 0.10, 0.25 * (1 if k % 2 else -1))
    # the finale: the pulse stops at the lift-off; a slow rising tine phrase over Ab, Bb under line 106, Eb on "in your name"
    for j, m in enumerate((63, 65, 67, 70, 72, 75)):
        at = T_LIFT + 0.15 + j * 0.32
        if not near_line(at, 0.3):
            add(FIN, tine(m, 50 + j, dur=1.6), at, 0.20, -0.25 + 0.1 * j)
    t_bb = L_(106) - 0.35
    add(FIN, pad(CHORDS[2][1], t_bb - T_LIFT + 0.9, seed=3), T_LIFT, 0.55, 0.0)
    add(FIN, pad(CHORDS[3][1], T_NAME - t_bb + 0.9, seed=4), t_bb, 0.50, 0.0)
    tg = T_NAME
    add(FIN, pad([51, 58, 63, 67, 70], DUR - tg, seed=5), tg, 0.62, 0.0)        # Eb major, with its third (warm)
    for j, m in enumerate((63, 67, 70, 75)):
        add(FIN, tine(m, 60 + j, dur=2.4), tg + 0.07 * j, 0.24 - 0.02 * j, -0.3 + 0.2 * j)
    add(FIN, sub(39, 2.2), tg, 0.55, 0.0)
    for j, m in enumerate((75, 70, 67)):                              # a last quiet echo, two beats on
        add(FIN, tine(m, 70 + j, dur=1.8), tg + 2 * BEAT + 0.25 * j, 0.10, 0.25)
    # the mix of the instruments (float32 buffers; one float64 pass below)
    out = (P * 0.40 + T * 0.78 + S * 0.55 + K * 0.30 + FIN * 0.80).astype(np.float64)
    del P, T, S, K, FIN
    # after the voice ends the bed steps 4 dB down; it fades with the picture over the last 2.5 s
    g = np.ones(n)
    t_v = E_(106)
    j0, j1 = int(t_v * SR), int((t_v + 1.5) * SR)
    g[j0:j1] = np.linspace(1.0, 0.63, j1 - j0); g[j1:] = 0.63
    k0 = int((DUR - 2.5) * SR)
    g[k0:] *= np.cos(np.linspace(0, math.pi / 2, n - k0)) ** 2
    out *= g[:, None]
    out = np.tanh(out * 1.2) / np.tanh(1.2)
    # a gentle pre-duck: 8 dB down while the narrator speaks (from 0.35 s before a line, ramps of 0.15 s); over the two calm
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
          f"level {CALM[0][0]:.2f}-{CALM[0][1]:.2f} and {CALM[1][0]:.2f}-{CALM[1][1]:.2f} s, clock {CLOCK}, "
          f"{len(JUTE)} carrier slides, Eb on 'in your name' at {T_NAME:.2f} s")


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
