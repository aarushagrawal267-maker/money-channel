"""The film's score and its air, synthesised here (nothing to license, no melody from any record): THE INSPECTION
TABLE, a banknote works at night.

A minor, about 92 bpm (a whole number of bars over the film). Under everything the hall: the tube lights' 50 Hz hum
and a faint ballast buzz (whole cycles, so it loops), far-off air handling. A low pulse like a press's slow stroke;
a struck-bell motif (inharmonic partials, a cold metallic ring) that is sparse in the hook; a printing-press rhythm
(a dry clack and a chunk on the half beats) while the sheets come off in 2008; under the doubling a slow riser; when
the price tickets land each bell is an OCTAVE above the last (a doubling of price is a doubling of pitch); a warm low
chord (A minor to C) for the lesson, and the last bar rests on A so the loop falls back into the hook.

  hook (lines 1-2)          hum, low pulse, two bell notes
  2008 (lines 3-5)          the press rhythm; a riser under the doubling; octave bells on the tickets
  note, retired (6-8)       pulse and bells, a punch for each run of holes
  rate (9-10)               the pulse quickens to half beats; a swell under the 350-note sheet
  lesson (11-13)            the warm chord, pulse light; last bar rests

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/167_zimbabwe_35_quadrillion/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
"""
import importlib.util
import pathlib
import sys
import wave

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / ".claude" / "skills" / "cinematic-film" / "scripts"))
import engine  # noqa: E402

SR = 48000
BPM = 92.0
A2 = 110.0


def lp(x, fc):
    nfft = 1 << (len(x) - 1).bit_length()
    f = np.fft.rfftfreq(nfft, 1 / SR)
    h = 1 / np.sqrt(1 + (f / fc) ** 4)
    return np.fft.irfft(np.fft.rfft(x, nfft) * h, nfft)[: len(x)]


def hp(x, fc):
    nfft = 1 << (len(x) - 1).bit_length()
    f = np.fft.rfftfreq(nfft, 1 / SR)
    h = 1 / np.sqrt(1 + (fc / np.maximum(f, 1e-3)) ** 4)
    return np.fft.irfft(np.fft.rfft(x, nfft) * h, nfft)[: len(x)]


def bp(x, lo, hi):
    return hp(lp(x, hi), lo)


def norm(x, amp):
    return x / max(1e-9, np.abs(x).max()) * amp


def bell(f, dur=2.4, amp=1.0, seed=0):
    """A struck metal bell: inharmonic partials, the upper ones dying first, a short bright strike."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for ratio, a, dec in ((1.0, 1.0, 1.6), (2.76, 0.45, 0.7), (5.40, 0.22, 0.35), (8.93, 0.10, 0.18), (0.5, 0.25, 2.0)):
        x += a * np.sin(2 * np.pi * f * ratio * t + rng.uniform(0, 6.28)) * np.exp(-t / dec)
    x += 0.15 * bp(rng.standard_normal(n), 2000, 9000) * np.exp(-t / 0.004)
    env = np.minimum(1, t / 0.002) * np.minimum(1, (dur - t) / 0.3)
    return norm(x * env, amp)


def pulse(amp, seed=1):
    """The press's slow stroke: a low sine thump that falls in pitch, a muffled body."""
    rng = np.random.default_rng(seed)
    n = int(0.7 * SR)
    t = np.arange(n) / SR
    f = 46 + 30 * np.exp(-t / 0.05)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.22) + 0.04 * rng.standard_normal(n) * np.exp(-t / 0.01)
    return norm(lp(x, 400.0), amp)


def clack(amp, seed):
    """The press's dry clack: a short knock of wood and steel."""
    rng = np.random.default_rng(seed)
    n = int(0.12 * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 900, 5000) * np.exp(-t / 0.012) + 0.6 * np.sin(2 * np.pi * 680 * t) * np.exp(-t / 0.02)
    return norm(x, amp)


def chunk(amp, seed):
    """The press's chunk: a heavier, lower thud with a metallic tail."""
    rng = np.random.default_rng(seed)
    n = int(0.3 * SR)
    t = np.arange(n) / SR
    x = lp(rng.standard_normal(n), 700) * np.exp(-t / 0.03) + 0.5 * np.sin(2 * np.pi * 180 * t) * np.exp(-t / 0.06)
    x += 0.12 * np.sin(2 * np.pi * 1730 * t) * np.exp(-t / 0.08)
    return norm(x, amp)


def slap(amp, seed):
    """A sheet of paper landing flat on steel."""
    rng = np.random.default_rng(seed)
    n = int(0.18 * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 300, 6000) * np.exp(-t / 0.025) + 0.3 * lp(rng.standard_normal(n), 250) * np.exp(-t / 0.04)
    return norm(x, amp)


def punch(amp, seed):
    """A perforating punch through paper: a crisp snap."""
    rng = np.random.default_rng(seed)
    n = int(0.06 * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 2500, 10000) * np.exp(-t / 0.005) + 0.4 * np.sin(2 * np.pi * 1200 * t) * np.exp(-t / 0.01)
    return norm(x, amp)


def riser(dur, amp, f0=55.0, f1=110.0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = f0 * (f1 / f0) ** (t / dur)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.5 * np.sin(2 * np.pi * np.cumsum(f * 2.0) / SR) \
        + 0.25 * np.sin(2 * np.pi * np.cumsum(f * 3.0) / SR)
    env = (t / dur) ** 1.6 * np.minimum(1, (dur - t) / 0.08)
    return norm(lp(x * env, 2000.0), amp)


def chord(freqs, dur, amp):
    """A warm low chord: detuned soft saw-ish partials, slow attack and release."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for f in freqs:
        for k in range(1, 7):
            for d in (0.997, 1.003):
                x += np.sin(2 * np.pi * f * k * d * t) / k ** 1.3
    env = np.minimum(1, t / 0.6) * np.minimum(1, (dur - t) / 0.8)
    return norm(lp(x * env, 1600.0), amp)


def swell(amp, dur=1.6):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = A2 / 2 * (1 + 0.015 * t)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.5 * np.sin(2 * np.pi * np.cumsum(f * 1.5) / SR)
    env = np.sin(np.pi * np.minimum(1, t / dur)) ** 1.6
    return norm(x * env, amp)


def hall(n, seed=7):
    """The tube lights' hum (50 Hz and harmonics, a ballast buzz; whole cycles over the film) and far-off air."""
    rng = np.random.default_rng(seed)
    t = np.arange(n) / SR
    T = n / SR
    f0 = round(50.0 * T) / T                          # a whole number of cycles over the film
    hum = sum(a * np.sin(2 * np.pi * f0 * k * t + k) for k, a in ((1, 1.0), (2, 0.5), (3, 0.25), (6, 0.12)))
    buzz = bp(rng.standard_normal(n), 3000, 7000) * (0.5 + 0.5 * np.sin(2 * np.pi * 2 * f0 * t) ** 2)
    air = lp(rng.standard_normal(n), 400.0)
    air = air / (np.abs(air).max() + 1e-9)
    env = 0.85 + 0.15 * np.sin(2 * np.pi * 2 * t / T + 0.4)
    return hum / 1.9 * 0.5 + buzz / (np.abs(buzz).max() + 1e-9) * 0.08 + air * 0.6 * env


def reverb(x, secs=1.6, mix=0.22, seed=7):
    rng = np.random.default_rng(seed)
    n = int(secs * SR)
    t = np.arange(n) / SR
    outs = []
    for ch in range(2):
        ir = rng.standard_normal(n) * np.exp(-t * 6.9 / secs)
        k = np.exp(-np.arange(32) / 7.0)
        ir = np.convolve(ir, k / k.sum(), mode="same")
        ir[: int(0.015 * SR)] = 0
        ir /= np.sqrt((ir ** 2).sum())
        m = len(x) + n - 1
        nfft = 1 << (m - 1).bit_length()
        wet = np.fft.irfft(np.fft.rfft(x, nfft) * np.fft.rfft(ir, nfft), nfft)
        full = wet[: len(x)].copy()           # the reverb tail past the end wraps to the start (the Short loops)
        tail = wet[len(x): m]
        full[: len(tail)] += tail
        outs.append((1 - mix) * x + mix * full * 2.0)
    return np.stack(outs, 1)


MINOR = [1.0, 9 / 8, 6 / 5, 4 / 3, 3 / 2, 8 / 5, 9 / 5]            # A B C D E F G
MOTIF = [(0.0, 4, 3), (1.5, 2, 3), (3.0, 0, 3)]                     # (beat, degree, octave of A2)


def main():
    doc = engine.Doc(HERE)
    spec = importlib.util.spec_from_file_location("scene", HERE / "scene.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    film = m.build_film(doc)
    T = m.Timing(doc)
    L, E, W = T.L, T.E, T.W
    hs = film._hits_sound
    dur = doc.duration
    N = int(round(dur * SR))
    nbars = max(4, int(round(dur / (4 * 60 / BPM))))
    bar = dur / nbars
    beat = bar / 4
    t_2008, t_note, t_rate, t_less = L(3) - 0.3, L(6) - 0.3, L(9) - 0.3, L(11) - 0.3
    pad_ = int(6 * SR)
    ms, bs, fx = (np.zeros(N + pad_) for _ in range(3))
    starts = [L(i) for i in sorted(doc.seg)]

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    def near_start(te):
        return any(s0 - 0.15 <= te <= s0 + 0.05 for s0 in starts)

    pu = [pulse(1.0, s) for s in range(2)]
    cl = [clack(1.0, s) for s in range(3)]
    ch = [chunk(1.0, s) for s in range(2)]
    cache = {}

    def bl(f, seed):
        k = (round(f, 2), seed % 3)
        if k not in cache:
            cache[k] = bell(f, 2.4, 1.0, seed=int(f) + seed % 3)
        return cache[k]

    last = nbars - 1
    for b in range(nbars):
        t0 = b * bar
        sec = 0 if t0 < t_2008 else 1 if t0 < t_note else 2 if t0 < t_rate else 3 if t0 < t_less else 4
        # the pulse: every beat in the hook and the note, half beats under the rate, light in the lesson
        for q in range(4):
            tq = t0 + q * beat
            if sec == 4 and q % 2:
                continue
            g = 0.09 if q == 0 else 0.06
            put(bs, pu[q % 2] * g * (0.7 if sec == 4 else 1.0), tq)
            if sec == 3:
                put(bs, pu[(q + 1) % 2] * 0.035, tq + beat / 2)
        # the press: clack on the off-beats, chunk on 1 and 3 (2008 only)
        if sec == 1:
            for q in range(4):
                put(fx, cl[(b + q) % 3] * 0.020, t0 + q * beat + beat / 2)
                if q in (0, 2):
                    put(fx, ch[q // 2] * 0.030, t0 + q * beat)
        # the bell motif: sparse, quieter under the voice's line starts
        if b == last:
            continue                                                  # the last bar rests (the loop)
        if sec in (0, 2, 3) and b % 2 == 0:
            for (bt, deg, octv) in (MOTIF if sec != 3 else MOTIF[:2]):
                f = A2 * MINOR[deg] * 2 ** (octv - 1)
                te = t0 + bt * beat
                put(ms, bl(f, b) * (0.020 if near_start(te) else 0.028), te)
    # the lesson: A minor, then C major, held under lines 11-12
    t_ch2 = L(12)
    put(ms, chord([A2, A2 * 6 / 5, A2 * 3 / 2], max(1.0, t_ch2 - t_less + 0.4), 0.040), t_less)
    put(ms, chord([A2 * 6 / 5, A2 * 3 / 2, A2 * 9 / 5 * 1.0], max(1.0, E(12) - t_ch2 + 0.6), 0.040), t_ch2)
    # the doubling: a riser under line 4, an octave bell per ticket on line 5 (100, 200, 400, 800, 1,600)
    t_r0, t_r1 = hs["dial"]
    put(ms, riser(max(0.6, t_r1 - t_r0), 0.030, 55.0, 110.0), t_r0)
    for k, tk in enumerate(hs["tags"]):
        put(ms, bell(A2 * 2 ** k, 1.8, 1.0, seed=50 + k) * (0.024 + 0.002 * k), tk)
    # the film's own sounds
    for k, tk in enumerate(hs["press"]):
        put(fx, slap(0.05, 300 + k), tk)
    for k, tk in enumerate(hs["holes"]):
        put(fx, punch(0.022, 400 + k), tk)
    for k, tk in enumerate(hs["rows"]):
        if k % 2 == 0:
            put(fx, clack(0.014, 500 + k), tk)
    for k, tk in enumerate(hs["ticks"]):
        put(fx, punch(0.010, 600 + k), tk)
    put(ms, swell(0.035, 1.6), film._swell)
    fx[:N] += hall(N) * 0.004
    music = lp(ms + bs, 9000.0)
    music[:len(music) - N] += music[N:]
    fx[:len(fx) - N] += fx[N:]
    music, fx = music[:N], fx[:N]
    st = reverb(music, 2.0, 0.26)
    st += reverb(fx, 0.6, 0.10, 9)
    st *= 0.5 / max(np.abs(st).max(), 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), 2008 {t_2008:.2f}, "
          f"note {t_note:.2f}, rate {t_rate:.2f}, lesson {t_less:.2f}")


if __name__ == "__main__":
    main()
