"""The film's quiet score, synthesised (no samples, nothing to license): python3 films/L035_infosys/make_score.py
-> audio/score.wav (48 kHz stereo). Deterministic: re-running writes the same file. Reads audio/timing.json and
audio/words.json.

THE FOLD-OUT's score: a patient build. A soft MUTED PIANO (additive tones: slightly stretched partials, each damped faster
the higher it is, a felt hammer's short thud, low-passed: a piano with the felt down) plays a slow, steady eighth-note
ostinato in A MINOR at 78 beats a minute, over a warm CELLO-like drone (a bowed tone: band-limited harmonics with a slow,
late vibrato and a little bow noise, through a low-pass and a soft body resonance) on the chord roots A - F - C - G
(i - VI - III - VII); from chapter III a light PULSE of soft low pizzicato notes (a plucked string, quickly damped) joins on
the downbeats. Each chapter is its own section: the ostinato starts on A at the chapter's J numeral and stops at its last
word; the 2.8 s turns hold an open fifth on E (the dominant, no third) with a three-note pickup E - F# - G# into the next
chapter's downbeat.
The arc: I-II sparse and slow, the wait (two, then three notes a bar, the drone alone under the hook); III the issue: a
light pulse enters (four notes a bar, a pizzicato on the downbeat); IV-V the model, the shares: growing gently (six, then
all eight notes, pizzicato on beats 1 and 3, a second cello voice a fifth up); VI: 6A moderate; CALM AND LEVEL under the
market-value fall, the 100-share answer and its caveats (lines 82-89) and under the limits (95-97): the drone and one soft
note every two bars, the pre-duck held steady (mix_final.py's steady sidechain key holds the ducking steady too); light
under the lessons (90-94); in the finale the pulse stops at the lift-off, a slow rising piano phrase carries the pull-back,
F major under line 98, G under the start of line 99, and it RESOLVES warmly in C MAJOR on "built": piano, both cellos and a
low C, held, 4 dB lower once the voice ends, fading with the picture.
Not L034's kalimba tines, pad and sub-bass in E-flat major at 96 bpm, not L033's kantele, reed organ and bowed drone in D
Dorian at 66 bpm, not L032's tanpura and santoor at 80 bpm, not L031's D-major fingerpicked guitar at 70 bpm, not L030's
63-bpm 6/8 electric piano, not L029's 76-bpm F-major mallet bells, not L028's 96-bpm plucked arpeggio with felt piano (a
slow ostinato of single notes in A minor here, over a bowed drone), not L027's 84-bpm wooden mallet ostinato, not L026's
3/4, not L025's circuit pulse. No swell; nothing harsh; energy above 4 kHz negligible.
Vocal care (L031-L034's method): an 8 dB pre-duck from 0.35 s before every line; under every word the band above 650 Hz
steps down a further 20 dB; under a soft word (its 1-4 kHz energy 7 dB under the median word's) the whole bed 12 dB lower
still; no new note in the 0.45 s before a line starts or near a soft word; low-passed at 3 kHz.
    python3 films/L035_infosys/mix_final.py --project films/L035_infosys --music audio/score.wav --music-db -5 \\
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
BPM = 78.0
BEAT = 60.0 / BPM
BAR = 4 * BEAT
E8 = BEAT / 2
LP = 3000.0

timing = json.loads((HERE / "audio" / "timing.json").read_text())
words = json.loads((HERE / "audio" / "words.json").read_text())["lines"]
DUR = timing["total_duration"]
seg = {s_["id"]: s_ for s_ in timing["segments"]}
L_ = lambda i: seg[i]["start"]                                       # noqa: E731
E_ = lambda i: seg[i]["end"]                                         # noqa: E731
LINES = {1: (1, 17), 2: (18, 34), 3: (35, 49), 4: (50, 62), 5: (63, 78), 6: (79, 97)}
T_LIFT = E_(97) + 1.10                                               # the lift-off begins (finale.py t_go)
T_BUILT = [a for a, b in words["99"]][-2]                            # "built": the resolve
CALM = [(L_(82) - 0.35, E_(89) + 0.05), (L_(95) - 0.35, E_(97) + 0.05)]   # level: VI's fall, the 100 shares, the caveats
STARTS = [s_["start"] for s_ in timing["segments"]]

# A minor; MIDI numbers: (name, cello root, piano ostinato notes)
CHORDS = [("Am", 45, [57, 60, 64, 69]), ("F", 41, [57, 60, 65, 69]), ("C", 48, [55, 60, 64, 67]), ("G", 43, [55, 59, 62, 67])]
PAT_A = [1, 3, 2, 3, 0, 3, 2, 3]                                     # indices into the chord's four notes, per eighth
PAT_B = [3, 2, 1, 2, 0, 2, 1, 2]
MASKS = {8: [1, 1, 1, 1, 1, 1, 1, 1], 6: [1, 0, 1, 1, 1, 0, 1, 1], 4: [1, 0, 1, 0, 1, 0, 1, 0], 3: [1, 0, 0, 1, 0, 0, 1, 0],
         2: [1, 0, 0, 0, 1, 0, 0, 0], 0: [0] * 8}


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12.0)


# ---------------------------------------------------------------- instruments
_CACHE = {}


def mpiano(m, seed=0, dur=1.6):
    """a muted piano note: 8 slightly stretched partials (inharmonicity 0.0004), amplitudes falling as 1/k^1.3, each
    damped faster the higher it is (the felt), a 3 ms felt-hammer thud; low-passed at 2.4 kHz"""
    key = ("p", m, seed % 3, round(dur, 1))
    if key in _CACHE:
        return _CACHE[key]
    f = hz(m)
    n = int(dur * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(300 + seed % 3)
    y = np.zeros(n)
    for k in range(1, 9):
        fk = k * f * math.sqrt(1 + 0.0004 * k * k)
        if fk > 4500:
            break
        dk = 0.55 / (1 + 0.55 * (k - 1)) * (1.0 - 0.004 * (m - 60))
        y += np.sin(2 * np.pi * fk * t + rng.uniform(0, 6)) * np.exp(-t / max(0.05, dk)) / k ** 1.3
    y *= np.minimum(1.0, t / 0.004)
    h = int(0.003 * SR)
    y[:h] += rng.uniform(-1, 1, h) * 0.12 * np.linspace(1, 0, h)
    y *= np.clip((dur - t) / 0.25, 0, 1)
    y = sosfilt(butter(2, 2400 / (SR / 2), output="sos"), y)
    _CACHE[key] = y / (np.max(np.abs(y)) + 1e-9)
    return _CACHE[key]


def cello(m, dur, seed=0):
    """a warm cello-like bowed tone: band-limited harmonics (to 1.8 kHz) with a slow vibrato that starts late, a little bow
    noise, a 0.8 s attack and a 1.2 s release, a soft body resonance (250-500 Hz) and a low-pass at 1 kHz"""
    key = ("c", m, round(dur, 2), seed % 2)
    if key in _CACHE:
        return _CACHE[key]
    f = hz(m)
    n = int(dur * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(700 + seed % 2)
    vib = 1 + (4.0 / 1200.0) * np.sin(2 * np.pi * 5.0 * t + rng.uniform(0, 6)) * np.clip((t - 0.6) / 0.8, 0, 1)
    ph = 2 * np.pi * f * np.cumsum(vib) / SR
    y = np.zeros(n)
    for k in range(1, 30):
        if f * k > 1800:
            break
        y += np.sin(k * ph + rng.uniform(0, 6)) / k ** 1.1
    bow = rng.standard_normal(n) * 0.04
    bow = sosfilt(butter(2, [300 / (SR / 2), 1500 / (SR / 2)], btype="band", output="sos"), bow)
    y = y + bow
    body = sosfilt(butter(2, [250 / (SR / 2), 500 / (SR / 2)], btype="band", output="sos"), y)
    y = sosfilt(butter(2, 1000 / (SR / 2), output="sos"), y + 0.6 * body)
    env = np.minimum(1.0, t / 0.8) * np.clip((dur - t) / 1.2, 0, 1)
    y *= env
    _CACHE[key] = y / (np.max(np.abs(y)) + 1e-9)
    return _CACHE[key]


def pizz(m, seed=0):
    """a soft low pizzicato: a plucked string (a few partials, the higher ones gone in 40 ms), damped in about 0.3 s"""
    key = ("z", m, seed % 2)
    if key in _CACHE:
        return _CACHE[key]
    f = hz(m)
    n = int(0.9 * SR); t = np.arange(n) / SR
    y = np.zeros(n)
    for k, (a, d) in enumerate(((1.0, 0.32), (0.45, 0.10), (0.22, 0.05), (0.1, 0.03)), start=1):
        y += a * np.sin(2 * np.pi * f * k * t + 0.3 * k) * np.exp(-t / d)
    y *= np.minimum(1.0, t / 0.006)
    y = sosfilt(butter(2, 1100 / (SR / 2), output="sos"), y)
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
    """(notes a bar, pizzicato beats, second cello) at time t in chapter ch: the arc"""
    if in_calm(t):
        return "calm", (), False
    if ch == 1:
        return 2, (), False                                          # I: the start, sparse (the hook: the drone carries it)
    if ch == 2:
        return 3, (), False                                          # II: the wait
    if ch == 3:
        return 4, (0,), False                                        # III: the issue: a light pulse enters
    if ch == 4:
        return 6, (0, 2), True                                       # IV: the model: growing gently
    if ch == 5:
        return 8, (0, 2), True                                       # V: the share
    if t < L_(82) - 0.35:
        return 4, (0,), False                                        # VI: 6A, the dated figures
    return 4, (0,), False                                            # VI: the lessons (90-94)


def main():
    n = int(DUR * SR) + 1
    P, C, Z, FIN = (np.zeros((n, 2), np.float32) for _ in range(4))
    rng = np.random.default_rng(2035)
    secs = sections()
    for ch, s0, s1 in secs:
        b0, bar_i = s0, 0
        while b0 < s1 - 0.2:
            name, root, notes = CHORDS[bar_i % 4]
            d, pz, second = density(ch, b0 + BAR / 2)
            ln = min(BAR + 1.2, s1 - b0 + 1.2)
            add(C, cello(root, ln, bar_i), b0, 0.50 if d == "calm" else 0.58, -0.10)
            if second:
                add(C, cello(root + 7, ln, bar_i + 1), b0 + 0.15, 0.26, 0.15)
            pat = PAT_B if bar_i % 4 == 3 else PAT_A
            if d == "calm":                                          # one soft note every two bars, always the same place
                if bar_i % 2 == 0:
                    at = b0 + 4 * E8
                    if at < s1 and not near_line(at) and not near_soft(at):
                        add(P, mpiano(notes[2], bar_i), at, 0.16, 0.1)
            else:
                mask = MASKS[d]
                for j in range(8):
                    at = b0 + j * E8 + rng.uniform(-0.005, 0.005)
                    if not mask[j] or at >= s1 - 0.05 or near_line(at) or near_soft(at):
                        continue
                    vel = (0.30 if j == 0 else 0.23 if j % 2 == 0 else 0.19) * rng.uniform(0.92, 1.0)
                    add(P, mpiano(notes[pat[j]], j + bar_i), at, vel, -0.25 + 0.5 * (pat[j] / 3))
                for b in pz:
                    at = b0 + b * BEAT
                    if at < s1 - 0.05 and not near_soft(at):
                        add(Z, pizz(root, b + bar_i), at, 0.42, 0.0)
            b0 += BAR; bar_i += 1
    # the turns: an open fifth on E (the dominant, no third) from the chapter's end to the next numeral; a pickup E F# G#
    for (ch, s0, s1), (ch2, t0, t1) in zip(secs, secs[1:]):
        add(C, cello(40, t0 - s1 + 1.4, 9), s1 - 0.3, 0.46, -0.05)
        add(C, cello(47, t0 - s1 + 1.4, 10), s1 - 0.2, 0.22, 0.10)
        for j, m in enumerate((64, 66, 68)):
            at = t0 - (3 - j) * E8
            if not in_speech(at, 0.2):
                add(P, mpiano(m, 40 + j), at, 0.15 + 0.03 * j, -0.15 + 0.15 * j)
    # the finale: the pulse stops at the lift-off; a slow rising phrase; F under line 98, G under 99, C major on "built"
    for j, m in enumerate((57, 60, 64, 67, 69, 72)):
        at = T_LIFT + 0.15 + j * 0.33
        if not near_line(at, 0.3):
            add(FIN, mpiano(m, 50 + j, dur=2.0), at, 0.20, -0.25 + 0.1 * j)
    t_f = L_(98) - 0.35
    t_g = L_(99) - 0.35
    add(FIN, cello(45, t_f - T_LIFT + 1.2, 3), T_LIFT, 0.48, -0.05)                 # A under the lift-off
    add(FIN, cello(41, t_g - t_f + 1.2, 4), t_f, 0.50, -0.05)                       # F under line 98
    add(FIN, cello(48, t_g - t_f + 1.2, 5), t_f + 0.1, 0.22, 0.1)
    add(FIN, cello(43, T_BUILT - t_g + 1.2, 6), t_g, 0.50, -0.05)                   # G under the start of line 99
    add(FIN, cello(50, T_BUILT - t_g + 1.2, 7), t_g + 0.1, 0.22, 0.1)
    tg = T_BUILT
    add(FIN, cello(36, DUR - tg, 8), tg, 0.48, -0.08)                                # C major: low C, G, the cello's C
    add(FIN, cello(43, DUR - tg, 9), tg + 0.05, 0.28, 0.08)
    add(FIN, cello(48, DUR - tg, 10), tg + 0.1, 0.26, 0.0)
    for j, m in enumerate((60, 64, 67, 72)):
        add(FIN, mpiano(m, 60 + j, dur=2.6), tg + 0.06 * j, 0.26 - 0.02 * j, -0.3 + 0.2 * j)
    add(FIN, pizz(36, 0), tg, 0.40, 0.0)
    for j, m in enumerate((76, 72, 67)):                                             # a last quiet echo, two beats on
        add(FIN, mpiano(m, 70 + j, dur=2.0), tg + 2 * BEAT + 0.3 * j, 0.10, 0.25)
    out = (P * 0.85 + C * 0.42 + Z * 0.50 + FIN * 0.80).astype(np.float64)
    del P, C, Z, FIN
    # after the voice ends the bed steps 4 dB down; it fades with the picture over the last 2.5 s
    g = np.ones(n)
    t_v = E_(99)
    j0, j1 = int(t_v * SR), int((t_v + 1.5) * SR)
    g[j0:j1] = np.linspace(1.0, 0.63, j1 - j0); g[j1:] = 0.63
    k0 = int((DUR - 2.5) * SR)
    g[k0:] *= np.cos(np.linspace(0, math.pi / 2, n - k0)) ** 2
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
          f"level {CALM[0][0]:.2f}-{CALM[0][1]:.2f} and {CALM[1][0]:.2f}-{CALM[1][1]:.2f} s, C major on 'built' at {T_BUILT:.2f} s")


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
