"""The film's score and its air, synthesised here (nothing to license, no melody from any record): THE CHESS HALL
AFTER THE LAST ROUND, a tournament hall at night after the players have gone.

D minor, about 84 bpm (a whole number of bars over the film). Under everything the hall: a low air-handling rush and
the pendant lamps' faint hum (whole cycles, so it loops), a long room reverb. A soft wooden tick-tock on the beats,
like a mechanical chess clock left running; a felt piano (soft hammers, three partials, a little detune) plays a
sparse falling motif. The pieces are the star: a dry boxwood click as each pawn is set down (the 1,000 are heard as a
rattle), a soft wooden knock as each of the 656 topples (thinned, still a clatter), a small bright glass chime for each
of the five queens. Captured pawns drop into the walnut box; a low pulse under the losses; a riser into the twist;
a warm low chord for the lesson (D minor, B-flat, G minor); the last bar rests so the loop falls back into the hook.

  hook, rounds (lines 1-2)   air, tick-tock, the piano motif; a soft note per round card
  mat (3-5)                  the set-down rattle, the topple clatter, the five chimes
  losses (6-7)               the low pulse; pawns dropping into the box
  twist (8-9)                tick-tock doubles, a riser, the pawns walking on
  lesson (10-12)             the warm chords; last bar rests

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/169_sebi_fno_0_5_percent/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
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
BPM = 84.0
D2 = 73.416                                  # D2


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


def piano(f, dur=2.2, amp=1.0, seed=0):
    """A felt piano note: three slightly detuned partials with their own decays, a soft hammer thump."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for k, (a, d) in enumerate(((1.0, 1.2), (0.42, 0.55), (0.16, 0.3), (0.06, 0.18)), start=1):
        for det in (0.9985, 1.0015):
            x += a * np.sin(2 * np.pi * f * k * det * t + rng.uniform(0, 6)) * np.exp(-t / d)
    x += 0.08 * lp(rng.standard_normal(n), 900.0) * np.exp(-t / 0.01)
    env = np.minimum(1, t / 0.008) * np.minimum(1, (dur - t) / 0.3)
    return norm(lp(x * env, 3200.0), amp)


def tock(amp, high, seed):
    """A mechanical clock's tick or tock: a short dry wooden click with a tiny metal ring."""
    rng = np.random.default_rng(seed)
    n = int(0.06 * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 1500 if high else 900, 6000 if high else 3500) * np.exp(-t / 0.003)
    x += 0.25 * np.sin(2 * np.pi * (3100 if high else 2300) * t) * np.exp(-t / 0.008)
    return norm(x, amp)


def click(amp, seed):
    """A boxwood pawn set down on vinyl: a soft, dry, slightly hollow click."""
    rng = np.random.default_rng(seed)
    n = int(0.04 * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 900, 5000) * np.exp(-t / 0.004)
    x += 0.4 * np.sin(2 * np.pi * rng.uniform(900, 1400) * t) * np.exp(-t / 0.006)
    return norm(x, amp)


def knock(amp, seed):
    """A pawn toppling onto the board: a rolling wooden knock, lower and longer than the click."""
    rng = np.random.default_rng(seed)
    n = int(0.09 * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 400, 3000) * np.exp(-t / 0.008)
    x += 0.5 * np.sin(2 * np.pi * rng.uniform(380, 620) * t) * np.exp(-t / 0.015)
    x[int(0.035 * SR):] += 0.3 * bp(rng.standard_normal(n - int(0.035 * SR)), 600, 3000) * \
        np.exp(-t[: n - int(0.035 * SR)] / 0.005)
    return norm(x, amp)


def chime(f, amp, seed):
    """A small bright glass chime: inharmonic bell partials, a long shimmer."""
    rng = np.random.default_rng(seed)
    n = int(2.4 * SR)
    t = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * f * r * t + rng.uniform(0, 6)) * np.exp(-t / d)
            for r, a, d in ((1.0, 1.0, 1.1), (2.76, 0.45, 0.5), (5.40, 0.25, 0.25), (8.93, 0.12, 0.12)))
    return norm(x * np.minimum(1, t / 0.002), amp)


def pulse(amp, seed=3):
    """A low soft pulse (a muffled kick): a falling sine and a little body."""
    n = int(0.6 * SR)
    t = np.arange(n) / SR
    f = 46 + 30 * np.exp(-t / 0.04)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.18)
    return norm(lp(x, 400.0), amp)


def riser(dur, amp, f0=36.7, f1=73.4):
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
    return norm(lp(x * env, 1400.0), amp)


def hall(n, seed=7):
    """The empty hall: air handling (low rush), the lamps' faint hum (whole cycles over the film)."""
    rng = np.random.default_rng(seed)
    t = np.arange(n) / SR
    T = n / SR
    f0 = round(100.0 * T) / T
    hum = sum(a * np.sin(2 * np.pi * f0 * k * t + k) for k, a in ((1, 1.0), (2, 0.3), (3, 0.12)))
    air = lp(rng.standard_normal(n), 280.0)
    air = air / (np.abs(air).max() + 1e-9)
    hiss = bp(rng.standard_normal(n), 2000, 6000)
    hiss = hiss / (np.abs(hiss).max() + 1e-9)
    env = 0.85 + 0.15 * np.sin(2 * np.pi * 2 * t / T + 0.4)
    return hum / 1.4 * 0.10 + air * 0.8 * env + hiss * 0.04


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


MINOR = [1.0, 9 / 8, 6 / 5, 4 / 3, 3 / 2, 8 / 5, 9 / 5]            # D E F G A Bb C
MOTIF = [(0.0, 4, 3), (1.0, 2, 3), (2.0, 1, 3), (3.0, 0, 3)]        # A F E D, falling (beat, degree, octave of D2)


def note(deg, octv):
    return D2 * MINOR[deg % 7] * 2 ** (octv - 1 + deg // 7)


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
    t_mat, t_loss, t_twist, t_less = L(3) - 0.3, L(6) - 0.3, L(8) - 0.3, L(10) - 0.3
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

    tk = [tock(1.0, True, 1), tock(1.0, False, 2)]
    pu = pulse(1.0)
    cache = {}

    def pn(f, seed):
        k = (round(f, 2), seed % 3)
        if k not in cache:
            cache[k] = piano(f, 2.2, 1.0, seed=int(f) + seed % 3)
        return cache[k]

    last = nbars - 1
    for b in range(nbars):
        t0 = b * bar
        sec = 0 if t0 < t_mat else 1 if t0 < t_loss else 2 if t0 < t_twist else 3 if t0 < t_less else 4
        # the clock: tick-tock on every beat (the twist: every half beat; the lesson: beats 1 and 3 only)
        sub = 2 if sec == 3 else 1
        for q in range(4 * sub):
            if sec == 4 and q % 2:
                continue
            g = (0.030 if q % (2 * sub) == 0 else 0.022) * (0.8 if sec == 1 else 1.0)
            put(bs, tk[q % 2] * g, t0 + q * beat / sub)
        # the low pulse under the losses and the twist: beats 1 and 3
        if sec in (2, 3):
            for q in (0, 2):
                put(bs, pu * (0.10 if q == 0 else 0.07), t0 + q * beat)
        if b == last:
            continue                                                  # the last bar rests (the loop)
        # the piano motif: sparse, quieter under the voice's line starts
        if sec in (0, 2) and b % 2 == 0:
            for (bt, deg, octv) in MOTIF:
                te = t0 + bt * beat
                put(ms, pn(note(deg, octv), b) * (0.015 if near_start(te) else 0.021), te)
    # the round cards: a rising note each (D E F G A)
    for k, tr in enumerate(hs["rounds"]):
        put(ms, piano(note(k, 3), 1.6, 1.0, seed=40 + k) * 0.018, tr)
    # the mat: 1,000 pawns set down (thinned to ~120 clicks), 656 toppling (thinned to ~150 knocks), five chimes
    ups = hs["up"]
    for i, tu in enumerate(ups[:: max(1, len(ups) // 120)]):
        put(fx, click(0.010, 500 + i), tu)
    fl = hs["falls"]
    for i, tf_ in enumerate(fl[:: max(1, len(fl) // 150)]):
        put(fx, knock(0.020, 1000 + i), tf_ + 0.17)
    for k, tq in enumerate(hs["queens"]):
        put(ms, chime(note([7, 9, 11, 14, 16][k], 3), 0.020, 70 + k), tq + 0.02)
    # the losses: captured pawns dropping into the box
    for i, tc in enumerate(hs["cap"]):
        put(fx, knock(0.012, 2000 + i), tc)
    # the twist: a riser into line 9, the pawns walking on (a soft click as each lands)
    put(ms, riser(max(0.8, L(9) - (L(8) + 0.4)), 0.026), L(8) + 0.4)
    for i in range(22):
        put(fx, click(0.008, 3000 + i), hs["go"] + 0.5 + 0.025 * i)
    # the lesson: D minor, B-flat, G minor, held under lines 10-12
    put(ms, chord([D2, D2 * 6 / 5, D2 * 3 / 2], max(1.0, L(11) - L(10) + 0.5), 0.030), L(10) - 0.2)
    put(ms, chord([D2 * 8 / 5 / 2, D2, D2 * 6 / 5], max(1.0, hs["below"] - L(11) + 0.6), 0.032), L(11) - 0.05)
    put(ms, chord([D2 * 4 / 3, D2 * 8 / 5, D2 * 2], max(1.0, hs["t_A"] - hs["below"] + 0.8), 0.032), hs["below"])
    fx[:N] += hall(N) * 0.004
    music = lp(ms + bs, 9000.0)
    music[:len(music) - N] += music[N:]
    fx[:len(fx) - N] += fx[N:]
    music, fx = music[:N], fx[:N]
    st = reverb(music, 2.4, 0.28)
    st += reverb(fx, 1.2, 0.16, 9)
    st *= 0.5 / max(np.abs(st).max(), 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), mat {t_mat:.2f}, "
          f"losses {t_loss:.2f}, twist {t_twist:.2f}, lesson {t_less:.2f}")


if __name__ == "__main__":
    main()
