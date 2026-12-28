"""The film's score and its air, synthesised here (nothing to license, no melody from any record): THE COURT AFTER
HOURS, an empty school sports hall at night.

F major, about 96 bpm (a whole number of bars over the film). Under everything the hall: the air handling's low
rush and the high-bay lamps' faint buzz (whole cycles, so it loops), a long wooden room reverb. A soft low pulse
like a ball bouncing on the maple (beats 1 and 3); a marimba (wood bars: a fundamental, the 4th partial, a soft
mallet click) that plays a sparse rising motif; the pennies' doublings and the bars climb the marimba in steps; the
dominoes are the star: each fall is a little ivory clack, so the doubling waves are heard as doubling clatter (1, 2,
4 ... then 512 at once on day 30, over a low riser and a boom). A warm low chord for the lesson (F to D minor to B-flat),
and the last bar rests on F so the loop falls back into the hook.

  hook (lines 1-2)           air, pulse, two marimba notes
  penny (3-4)                a marimba note per penny cluster (rising), a soft roll under day 10's 512 pennies
  floor (5-10)               wood ticks as 1,024 dominoes stand; the clatter of every fall; a riser into day 30
  real money (11-13)         pulse light; five rising notes as the bars grow
  lesson (14-15)             the warm chord; last bar rests

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/168_penny_doubling_30_days/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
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
BPM = 96.0
F2 = 87.307                                  # F2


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


def marimba(f, dur=1.6, amp=1.0, seed=0):
    """A wooden bar struck with a soft mallet: the fundamental, the 4th partial (tuned bars), a faint 10th, a click."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.55)
    x += 0.32 * np.sin(2 * np.pi * f * 3.99 * t + 0.4) * np.exp(-t / 0.12)
    x += 0.06 * np.sin(2 * np.pi * f * 9.8 * t + 1.1) * np.exp(-t / 0.04)
    x += 0.10 * bp(rng.standard_normal(n), 1500, 6000) * np.exp(-t / 0.003)
    env = np.minimum(1, t / 0.003) * np.minimum(1, (dur - t) / 0.2)
    return norm(x * env, amp)


def bounce(amp, seed=1):
    """A ball's soft bounce on a sprung maple floor: a low thump that falls in pitch, a short woody body."""
    rng = np.random.default_rng(seed)
    n = int(0.5 * SR)
    t = np.arange(n) / SR
    f = 58 + 40 * np.exp(-t / 0.03)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.12)
    x += 0.18 * bp(rng.standard_normal(n), 300, 1800) * np.exp(-t / 0.015)
    return norm(lp(x, 900.0), amp)


def clack(amp, seed):
    """One domino landing on another: a bright short ivory clack with a tiny wooden knock."""
    rng = np.random.default_rng(seed)
    n = int(0.05 * SR)
    t = np.arange(n) / SR
    f0 = rng.uniform(2400, 3600)
    x = bp(rng.standard_normal(n), 1800, 9000) * np.exp(-t / 0.004)
    x += 0.6 * np.sin(2 * np.pi * f0 * t) * np.exp(-t / 0.006)
    x += 0.3 * np.sin(2 * np.pi * rng.uniform(700, 1100) * t) * np.exp(-t / 0.01)
    return norm(x, amp)


def wtick(amp, seed):
    """A domino set down upright: a soft dry wooden tick."""
    rng = np.random.default_rng(seed)
    n = int(0.03 * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 1200, 5000) * np.exp(-t / 0.004)
    return norm(x, amp)


def coin(amp, seed):
    """A cent dropped flat on wood: a short metallic tink and a dull tap."""
    rng = np.random.default_rng(seed)
    n = int(0.25 * SR)
    t = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) * np.exp(-t / d)
            for f, a, d in ((rng.uniform(5200, 6200), 0.5, 0.05), (rng.uniform(8200, 9400), 0.3, 0.03)))
    x += 0.6 * bp(rng.standard_normal(n), 400, 2500) * np.exp(-t / 0.006)
    return norm(x, amp)


def riser(dur, amp, f0=44.0, f1=88.0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = f0 * (f1 / f0) ** (t / dur)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.5 * np.sin(2 * np.pi * np.cumsum(f * 2.0) / SR) \
        + 0.25 * np.sin(2 * np.pi * np.cumsum(f * 3.0) / SR)
    env = (t / dur) ** 1.6 * np.minimum(1, (dur - t) / 0.06)
    return norm(lp(x * env, 2000.0), amp)


def chord(freqs, dur, amp):
    """A warm low chord: detuned soft partials, slow attack and release."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for f in freqs:
        for k in range(1, 7):
            for d in (0.997, 1.003):
                x += np.sin(2 * np.pi * f * k * d * t) / k ** 1.4
    env = np.minimum(1, t / 0.6) * np.minimum(1, (dur - t) / 0.8)
    return norm(lp(x * env, 1500.0), amp)


def hall(n, seed=7):
    """The empty hall: air handling (low rush), the lamps' faint buzz (whole cycles over the film)."""
    rng = np.random.default_rng(seed)
    t = np.arange(n) / SR
    T = n / SR
    f0 = round(120.0 * T) / T
    buzz = sum(a * np.sin(2 * np.pi * f0 * k * t + k) for k, a in ((1, 1.0), (2, 0.35), (3, 0.15)))
    air = lp(rng.standard_normal(n), 300.0)
    air = air / (np.abs(air).max() + 1e-9)
    hiss = bp(rng.standard_normal(n), 2000, 6000)
    hiss = hiss / (np.abs(hiss).max() + 1e-9)
    env = 0.85 + 0.15 * np.sin(2 * np.pi * 2 * t / T + 0.4)
    return buzz / 1.5 * 0.12 + air * 0.8 * env + hiss * 0.05


def reverb(x, secs=1.6, mix=0.22, seed=7):
    rng = np.random.default_rng(seed)
    n = int(secs * SR)
    t = np.arange(n) / SR
    outs = []
    for ch in range(2):
        ir = rng.standard_normal(n) * np.exp(-t * 6.9 / secs)
        k = np.exp(-np.arange(32) / 7.0)
        ir = np.convolve(ir, k / k.sum(), mode="same")
        ir[: int(0.02 * SR)] = 0
        ir /= np.sqrt((ir ** 2).sum())
        m = len(x) + n - 1
        nfft = 1 << (m - 1).bit_length()
        wet = np.fft.irfft(np.fft.rfft(x, nfft) * np.fft.rfft(ir, nfft), nfft)
        full = wet[: len(x)].copy()           # the reverb tail past the end wraps to the start (the Short loops)
        tail = wet[len(x): m]
        full[: len(tail)] += tail
        outs.append((1 - mix) * x + mix * full * 2.0)
    return np.stack(outs, 1)


MAJOR = [1.0, 9 / 8, 5 / 4, 4 / 3, 3 / 2, 5 / 3, 15 / 8]            # F G A Bb C D E
MOTIF = [(0.0, 0, 3), (1.0, 2, 3), (2.0, 4, 3), (3.5, 2, 3)]        # (beat, degree, octave of F2)


def note(deg, octv):
    return F2 * MAJOR[deg % 7] * 2 ** (octv - 1 + deg // 7)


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
    t_pen, t_floor, t_real, t_less = L(3) - 0.3, L(5) - 0.3, L(11) - 0.3, L(14) - 0.3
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

    bo = [bounce(1.0, s) for s in range(2)]
    cache = {}

    def mb(f, seed):
        k = (round(f, 2), seed % 3)
        if k not in cache:
            cache[k] = marimba(f, 1.6, 1.0, seed=int(f) + seed % 3)
        return cache[k]

    last = nbars - 1
    for b in range(nbars):
        t0 = b * bar
        sec = 0 if t0 < t_pen else 1 if t0 < t_floor else 2 if t0 < t_real else 3 if t0 < t_less else 4
        # the bounce: beats 1 and 3 (the floor: every beat, quieter; the lesson: beat 1 only)
        for q in range(4):
            if sec == 4 and q:
                continue
            if sec != 2 and q % 2:
                continue
            g = 0.10 if q == 0 else 0.07
            put(bs, bo[q % 2] * g * (0.6 if sec == 2 else 0.8 if sec == 4 else 1.0), t0 + q * beat)
        if b == last:
            continue                                                  # the last bar rests (the loop)
        # the marimba motif: sparse, quieter under the voice's line starts
        if sec in (0, 3) and b % 2 == 0:
            for (bt, deg, octv) in MOTIF:
                te = t0 + bt * beat
                put(ms, mb(note(deg, octv), b) * (0.016 if near_start(te) else 0.022), te)
    # the pennies: a note per cluster, climbing (F A C F' A'), then a soft roll under day 10's 512
    for k, tk in enumerate(hs["coins"][:1] + [hs["coins"][i] for i in (1, 3, 7, 15)] if len(hs["coins"]) > 15 else []):
        put(ms, marimba(note([0, 2, 4, 7, 9][k], 3), 1.4, 1.0, seed=40 + k) * 0.026, tk)
    for k, tk in enumerate(hs["coins"]):
        put(fx, coin(0.012, 100 + k), tk)
    for j, tb in enumerate(hs["block"]):
        for i in range(6):
            put(fx, coin(0.006, 300 + 6 * j + i), tb + 0.07 * i)
        put(ms, marimba(note(7 + (j % 3) * 2, 3), 0.9, 1.0, seed=60 + j) * 0.008, tb)
    # the floor: wood ticks as the dominoes stand up; every fall a clack (a dense wave is heard as clatter)
    s0, s1 = hs["stand"]
    for i in range(48):
        put(fx, wtick(0.010, 500 + i), s0 + (s1 - s0) * i / 47)
    for d, ts in sorted(hs["falls"].items()):
        ts = sorted(ts)
        step = max(1, len(ts) // 160)                                 # thin the 512-wave (still ~160 clacks)
        g = 0.05 if d == 20 else 0.035 if len(ts) < 40 else 0.024 if len(ts) < 300 else 0.020
        for i, tk in enumerate(ts[::step]):
            put(fx, clack(g, 1000 + 7 * d + i), tk + 0.15)           # heard as each one lands
        if d >= 26:
            put(ms, marimba(note({26: 0, 27: 2, 28: 4, 29: 7, 30: 9}[d], 3), 1.4, 1.0, seed=80 + d) * 0.02, ts[0] + 0.1)
    put(ms, riser(max(0.6, hs["t30"] - (L(9) - 0.9)), 0.030, 44.0, 88.0), L(9) - 0.9)
    # the bars: five rising notes as they grow
    for k, tk in enumerate(hs["bars"]):
        put(ms, marimba(note([0, 2, 4, 7, 9][k], 3), 1.4, 1.0, seed=90 + k) * 0.024, tk)
    # the lesson: F major, D minor, B-flat, held under lines 13-15
    put(ms, chord([F2, F2 * 5 / 4, F2 * 3 / 2], max(1.0, L(14) - L(13) + 0.4), 0.030), L(13) - 0.2)
    put(ms, chord([F2 * 5 / 3, F2 * 2, F2 * 5 / 2], max(1.0, W(14, "stopping") - L(14) + 0.4), 0.034),
        L(14) - 0.05)                                                                       # D minor
    put(ms, chord([F2 * 4 / 3, F2 * 5 / 3, F2 * 2], max(1.0, E(15) - W(14, "stopping") + 0.6), 0.034),  # B-flat
        W(14, "stopping"))
    fx[:N] += hall(N) * 0.004
    music = lp(ms + bs, 9000.0)
    music[:len(music) - N] += music[N:]
    fx[:len(fx) - N] += fx[N:]
    music, fx = music[:N], fx[:N]
    st = reverb(music, 2.2, 0.28)
    st += reverb(fx, 1.1, 0.16, 9)
    st *= 0.5 / max(np.abs(st).max(), 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), penny {t_pen:.2f}, "
          f"floor {t_floor:.2f}, real {t_real:.2f}, lesson {t_less:.2f}")


if __name__ == "__main__":
    main()
