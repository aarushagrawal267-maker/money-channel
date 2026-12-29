"""The film's quiet score, synthesised (no samples, nothing to license): python3 films/L033_nokia/make_score.py
-> audio/score.wav (48 kHz stereo). Deterministic: re-running writes the same file.

THE RIVER's score: a Nordic river at evening. A KANTELE-like plucked zither (short, bright Karplus-Strong plucks of
metal strings, low-passed so nothing competes with the voice) in D DORIAN (D E F G A B C: the minor mode with the raised
sixth, B, that keeps it from sounding sad), 66 beats a minute in 4/4, over a soft REED-ORGAN / harmonium pad (additive
reed tones, odd partials stronger, with a slow bellows swell on every chord) on a four-bar round Dm - C - G - Dm (the
Dorian G major is the hopeful colour), and a low BOWED drone on D (a filtered sawtooth with a slow bow pressure and a
little vibrato) under everything.
The arc: light and hopeful in I (the pad, the drone and a short kantele motif each bar), fuller in II-III (a second kantele
voice answering between the words, a soft low-string pulse on beats 1 and 3: the rise); in IV it thins to the pad and a
few plucks a phrase, no pulse; from 0.35 s before line 51 to the end of line 58 (the memo and the study) the pad, the drone
and one soft pluck every two bars, LEVEL (the pre-duck holds steady over those lines and the mix's sidechain key holds the
ducking steady there too: mix_final.py); V level and quiet, the same steady bed under lines 71-75 (Chennai, the cuts); in
VI it returns with a gentle pulse as the company survives (the motif again), lighter under the lessons; in the finale the
pulse stops at the lift-off, a slow rising kantele phrase carries the pull-back, and it RESOLVES on D on the last word
("here"): an open D chord (D A D E A: no third, neither sad nor triumphant) plucked and held by the pad, lower once the
voice ends, fading with the picture.
Not L032's tanpura drone and santoor at 80 bpm on a pentatonic scale with a hand drum, not L031's D-major fingerpicked
guitar at 70 bpm with a bowed pad and a cello drone, not L030's 63-bpm 6/8 electric piano, not L029's 76-bpm F-major
mallets, not L028's 96-bpm plucked arpeggio and felt piano, not L027's 84-bpm wooden mallet ostinato, not L026's 3/4, not
L025's circuit pulse. No swell anywhere; nothing harsh; energy above 4 kHz negligible.
Vocal care (L031 / L032's method): an 8 dB pre-duck from 0.35 s before every line; under every word the band above 650 Hz
steps down a further 20 dB; under a soft word (its 1-4 kHz energy 7 dB under the median word's) the whole bed 12 dB lower
still; no new pluck in the 0.45 s before a line starts or near a soft word; low-passed at 3 kHz.
    python3 films/L033_nokia/mix_final.py --project films/L033_nokia --music audio/score.wav --music-db -5 \\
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
BPM = 66.0
BEAT = 60.0 / BPM
BAR = 4 * BEAT
LP = 3000.0

timing = json.loads((HERE / "audio" / "timing.json").read_text())
words = json.loads((HERE / "audio" / "words.json").read_text())["lines"]
DUR = timing["total_duration"]
seg = {s_["id"]: s_ for s_ in timing["segments"]}
L_ = lambda i: seg[i]["start"]                                       # noqa: E731
E_ = lambda i: seg[i]["end"]                                         # noqa: E731
T_LAST = words["100"][-1][0]                                         # the last word, "here"
T_LIFT = E_(98) + 1.10                                               # the lift-off begins (finale.py t_go)
CALM = [(L_(51) - 0.35, E_(58) + 0.05), (L_(71) - 0.35, E_(75) + 0.05)]   # level: the memo and the study; Chennai, the cuts
STARTS = [s_["start"] for s_ in timing["segments"]]

# D Dorian, MIDI numbers
D3, E3, F3, G3, A3, B3, C4 = 50, 52, 53, 55, 57, 59, 60
SCALE = [0, 2, 3, 5, 7, 9, 10]                                       # D E F G A B C (semitones over D)


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12.0)


def deg(k, base=62):
    """Dorian degree k over D4 (62); k may be negative or above 6"""
    o, d = divmod(k, 7)
    return hz(base + 12 * o + SCALE[d])


CHORDS = [("Dm", [50, 57, 62, 65]), ("C", [48, 55, 60, 64]), ("G", [43, 55, 59, 62]), ("Dm", [50, 57, 62, 65])]
CHORD_TONES = {"Dm": [0, 2, 4], "C": [6, 1, 3], "G": [3, 5, 0]}      # Dorian degrees of each chord (D=0 ... C=6)


# ---------------------------------------------------------------- instruments
_CACHE = {}


def _ks(f, seed, dur=1.4, bright=0.6, decay=0.9955):
    """one Karplus-Strong pluck (a kantele's metal string): a short noise burst through a tuned loop (fractional
    all-pass, averaging low-pass); the loop gain keeps the ring short; plucked near the end (bright)"""
    rng = np.random.default_rng(seed)
    P = SR / f
    rho = 0.5
    N = int(math.floor(P - rho - 1e-6))
    d = P - rho - N
    c = (1 - d) / (1 + d)
    g = decay - 0.001 * max(0.0, math.log2(f / 300.0))
    n = int(dur * SR)
    ex = np.zeros(n)
    Lb = N + 1
    burst = rng.uniform(-1, 1, Lb)
    burst = sosfilt(butter(2, min(0.95, (1200 + 2600 * bright) / (SR / 2)), output="sos"), burst)
    k = max(1, int(Lb * 0.18))                                       # the pluck point
    burst[k:] -= 0.6 * burst[:-k]
    ex[:Lb] = burst
    a = np.zeros(N + 3); a[0] = 1.0; a[1] = c
    a[N] -= g * c * (1 - rho); a[N + 1] -= g * (c * rho + 1 - rho); a[N + 2] -= g * rho
    y = lfilter(np.array([1.0, c]), a, ex)
    t = np.arange(n) / SR
    y *= np.clip((dur - t) / 0.25, 0, 1)
    return y / (np.max(np.abs(y)) + 1e-9)


def kantele(f, seed, dur=1.4):
    key = ("k", round(f, 2), seed % 3, round(dur, 1))
    if key not in _CACHE:
        _CACHE[key] = _ks(f, 31 + seed % 3, dur=dur)
    return _CACHE[key]


def reed(freqs, dur, seed=0):
    """a reed-organ chord: additive reed tones (odd partials stronger, a little detune between two reeds per note) with a
    slow bellows swell (rise 0.9 s, a gentle breath at mid-chord, release 0.8 s); under 2.4 kHz"""
    key = ("reed", tuple(round(f, 1) for f in freqs), round(dur, 2))
    if key in _CACHE:
        return _CACHE[key]
    n = int(dur * SR); t = np.arange(n) / SR
    rng = np.random.default_rng(seed + 5)
    out = np.zeros(n)
    for f in freqs:
        for det in (-0.9, 0.9):
            fr = f * (1 + det / 1200.0)
            for k in range(1, 9):
                fk = fr * k
                if fk > 2400:
                    break
                amp = (1.0 / k) * (1.0 if k % 2 else 0.55)
                out += np.sin(2 * np.pi * fk * t + rng.uniform(0, 6)) * amp
    bel = np.minimum(1.0, t / 0.9) * np.clip((dur - t) / 0.8, 0, 1)
    bel *= 0.88 + 0.12 * np.sin(np.pi * np.clip(t / dur, 0, 1))      # one slow breath of the bellows per chord
    out *= bel
    _CACHE[key] = out / (np.max(np.abs(out)) + 1e-9)
    return _CACHE[key]


def bowed_drone(f, n):
    """a low bowed string on D: a band-limited sawtooth, slow bow pressure, slight vibrato, low-passed at 600 Hz"""
    t = np.arange(n) / SR
    vib = 1 + 0.0025 * np.sin(2 * np.pi * 4.6 * t) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.05 * t))
    ph = 2 * np.pi * np.cumsum(f * vib) / SR
    x = np.zeros(n)
    for k in range(1, 12):
        if f * k > 1200:
            break
        x += np.sin(k * ph) / k
    press = 0.8 + 0.2 * np.sin(2 * np.pi * 0.07 * t + 1.0)
    rng = np.random.default_rng(9)
    bow = sosfilt(butter(2, [200 / (SR / 2), 900 / (SR / 2)], btype="band", output="sos"), rng.standard_normal(n)) * 0.02
    return sosfiltfilt(butter(4, 600 / (SR / 2), output="sos"), x * press + bow)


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
    if not _SOFT:
        _SOFT.extend(soft_words(8.0))
    return any(a_ - 0.3 < at < b_ + 0.05 for a_, b_ in _SOFT)


def near_line(at, before=0.45):
    return any(0 <= s_ - at < before for s_ in STARTS)


def in_calm(t):
    return any(a_ <= t < b_ for a_, b_ in CALM)


# ---------------------------------------------------------------- the plan
def density(t):
    """(kantele notes a bar, pulse level, answer voice) at time t: the arc of the film"""
    if in_calm(t):
        return 0.5, 0.0, False                                       # one pluck every two bars, level
    if t < L_(22) - 0.3:                                             # I: light and hopeful
        return 3.0, 0.0, False
    if t < L_(45) - 0.3:                                             # II-III: the rise
        return 4.0, 0.8, t > L_(32) - 0.3
    if t < E_(65) + 1.5:                                             # IV: thinning
        return 1.5, 0.0, False
    if t < L_(77) - 0.3:                                             # V: level and quiet
        return 1.0, 0.0, False
    if t < L_(88) - 0.3:                                             # VI: the company survives
        return 3.5, 0.7, False
    if t < T_LIFT:                                                   # VI's lessons: lighter
        return 2.0, 0.45, False
    return 0.0, 0.0, False


def motif(rng, n, chord):
    """a short Dorian phrase on the chord's tones and steps between them, ending on a chord tone"""
    tones = CHORD_TONES[chord]
    cur = int(rng.choice(tones)) + 7 * int(rng.choice([0, 0, 1]))
    out = [cur]
    for _ in range(n - 1):
        step = int(rng.choice([-1, 1, 1, -2, 2, 0], p=[0.28, 0.30, 0.12, 0.1, 0.12, 0.08]))
        out.append(int(np.clip(out[-1] + step, -1, 9)))
    end = min([d + 7 * o for d in tones for o in (0, 1)], key=lambda d: abs(d - out[-1]))
    out[-1] = end
    return out


def main():
    n = int(DUR * SR) + 1
    pad, drn, kan, pul, fin = (np.zeros((n, 2)) for _ in range(5))
    rng = np.random.default_rng(2033)
    # the bowed drone on D2 / D3, all through (it fades in over 3 s at the start)
    tt = np.arange(n) / SR
    dr = bowed_drone(hz(38), n) * 0.6 + bowed_drone(hz(50), n) * 0.3
    dr *= np.minimum(1.0, tt / 3.0)
    drn[:, 0] += dr * 0.9; drn[:, 1] += dr * 0.8
    # the reed-organ pad: one chord a bar, Dm - C - G - Dm, from frame 0 to the lift-off (then the finale's chords)
    b0, bar_i = 0.0, 0
    while b0 < T_LIFT:
        name, notes = CHORDS[bar_i % 4]
        lev = 0.55 if in_calm(b0 + BAR / 2) else 0.62
        add(pad, reed([hz(m) for m in notes], BAR + 0.9, seed=bar_i % 4), b0, lev, -0.05 + 0.1 * (bar_i % 2))
        # kantele, on the eighth-note grid
        notes_bar, plev, answer = density(b0 + BAR / 2)
        if notes_bar > 0:
            if notes_bar < 1:
                slots = [2] if bar_i % 2 == 0 else []                # calm: one pluck every two bars, always the same place
            else:
                k = max(1, int(round(notes_bar + rng.uniform(-0.4, 0.4))))
                slots = sorted(rng.choice(8, size=min(8, k), replace=False))
            ph = motif(rng, max(1, len(slots)), name)
            for j, (sl, dg) in enumerate(zip(slots, ph)):
                at = b0 + sl * BEAT / 2
                if near_line(at) or near_soft(at) or at >= T_LIFT:
                    continue
                vel = 0.26 if notes_bar >= 1 else 0.17
                add(kan, kantele(deg(dg), j + bar_i), at, vel, -0.2 + 0.4 * rng.random())
                if answer and rng.random() < 0.5 and not in_speech(at + BEAT):   # III: an answer an octave up, between words
                    add(kan, kantele(deg(dg + 7), j + bar_i + 1, dur=1.0), at + BEAT, vel * 0.35, 0.3)
        # the pulse: the kantele's lowest string on beats 1 and 3 (soft, damped)
        if plev > 0:
            root = notes[0] - 12 if notes[0] >= 48 else notes[0]
            for b in (0, 2):
                at = b0 + b * BEAT
                if not near_soft(at):
                    add(pul, kantele(hz(root), 7 + b, dur=0.9), at, 0.30 * plev, -0.05)
        b0 += BAR; bar_i += 1
    # the pulse fades in at II, out over the 3->4 turn, in again at VI, out at the lift-off
    pg = np.zeros(n)
    for a_, b_, fi, fo in ((L_(22) - 0.3, L_(45) - 0.3, 2 * BAR, 2.0), (L_(77) - 0.3, T_LIFT, BAR, 1.5)):
        i0, i1 = int(a_ * SR), int(b_ * SR)
        pg[i0:i1] = 1.0
        kf = int(fi * SR); pg[i0:i0 + kf] *= np.linspace(0, 1, kf) ** 2
        ko = int(fo * SR); pg[i1 - ko:i1] *= np.linspace(1, 0, ko)
    pul *= pg[:, None]
    # the finale: a slow rising kantele phrase under the lift-off, the pad on Dm then G, then D on the last word ("here")
    rise = [0, 2, 4, 5, 7, 9]
    for j, dg in enumerate(rise):
        at = T_LIFT + 0.1 + j * 0.4
        if near_line(at, 0.3):
            continue
        add(fin, kantele(deg(dg), 50 + j), at, 0.22, -0.2 + 0.08 * j)
    t_mid = L_(99) - 0.4
    add(fin, reed([hz(m) for m in (50, 57, 62, 65)], T_LAST - t_mid + 0.6, seed=1), t_mid, 0.50, 0.0)
    tg = T_LAST
    chord = [hz(50), hz(57), hz(62), hz(64), hz(69)]                  # D A D E A: open, no third
    for j, f in enumerate(chord):
        add(fin, _ks(f, 90 + j, dur=min(DUR - tg, 5.0), bright=0.45, decay=0.9975), tg + 0.05 * j, 0.26 - 0.025 * j,
            -0.3 + 0.15 * j)
    add(fin, reed([hz(m) for m in (50, 57, 62, 64)], DUR - tg, seed=2), tg, 0.50, 0.0)
    for j, f in enumerate([hz(69), hz(64), hz(62)]):                 # a last quiet echo, two beats on
        add(fin, kantele(f, 70 + j, dur=1.6), tg + 2 * BEAT + 0.22 * j, 0.10, 0.25)
    # the mix of the instruments
    out = pad * 0.42 + drn * 0.30 + kan * 0.80 + pul * 0.70 + fin * 0.80
    # after the voice ends the bed steps 5 dB down; it fades with the picture over the last 2.2 s
    g = np.ones(n)
    t_v = E_(100)
    j0, j1 = int(t_v * SR), int((t_v + 1.5) * SR)
    g[j0:j1] = np.linspace(1.0, 0.56, j1 - j0); g[j1:] = 0.56
    k0 = int((DUR - 2.2) * SR)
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
          f"pulse from {L_(22):.2f} s, level {CALM[0][0]:.2f}-{CALM[0][1]:.2f} and {CALM[1][0]:.2f}-{CALM[1][1]:.2f} s, "
          f"D chord at {T_LAST:.2f} s ('here')")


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
