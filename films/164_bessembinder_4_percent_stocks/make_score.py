"""The film's score and its air, synthesised here (nothing to license, no melody from any record): THE SLUICE AT
FIRST LIGHT, a prospector's riverbed at dawn.

D minor, about 84 bpm (a whole number of bars over the film): a slow fingerpicked figure (Karplus-Strong strings, a
steel-string tone) over a low sine drone on D, and from the sluice on a soft muted pulse. Under everything the river:
a thin film of water trickling over the gravel (filtered noise with slow, bubbling swells; whole cycles over the film
so it loops). The film's own sounds: pebbles pouring into the sluice (a rattle of small stone clicks), a low swell as
the 58% sink dark, a small gold shimmer (two high bell partials) when the 1,092 turn to gold and when the 90 flare,
and stone clacks as five pebbles drop into the pan.

  hook and study (lines 1-4)   Dm - Bb - F - C, the figure alone
  the sluice (lines 5-8)       Dm - Dm - Bb - C, the pulse comes in
  why (lines 9-11)             Bb - C - Dm - Dm
  the lesson (lines 12-13)     Bb - F - C - Dm, the last bar on Dm so the loop falls back into the hook

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/164_bessembinder_4_percent_stocks/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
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
A4 = 440.0
BPM = 84.0
NOTES = {"C": -9, "C#": -8, "D": -7, "D#": -6, "E": -5, "F": -4, "F#": -3, "G": -2, "G#": -1, "A": 0, "A#": 1, "B": 2,
         "Bb": 1}


def hz(name):
    n, octv = name[:-1], int(name[-1])
    return A4 * 2 ** ((NOTES[n] + 12 * (octv - 4)) / 12)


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


def pluck(f, amp, dur, seed, bright=0.5):
    """Karplus-Strong: a short noise burst in a delay line with a damped average (a plucked steel string)."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    p = max(2, int(round(SR / f)))
    buf = lp(rng.uniform(-1, 1, p * 4), 2500 + 4500 * bright)[:p]
    out = np.zeros(n)
    k = 0.996
    for i in range(n):
        j = i % p
        v = buf[j]
        out[i] = v
        buf[j] = k * 0.5 * (v + buf[(j + 1) % p])
    t = np.arange(n) / SR
    out *= np.minimum(1, t / 0.002) * np.minimum(1, (dur - t) / 0.08)
    return norm(lp(out, 5200.0), amp)


def drone(n, f, seed=3):
    """A low sine drone with its fifth, breathing slowly (whole cycles over the film)."""
    t = np.arange(n) / SR
    T = n / SR
    x = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 1.5 * f * t + 0.7) + 0.12 * np.sin(4 * np.pi * f * t)
    env = 0.7 + 0.3 * np.sin(2 * np.pi * 2 * t / T + 1.1)
    return norm(x * env, 1.0)


def pulse(amp, seed):
    """A muted low thump (a palm on a wooden box)."""
    rng = np.random.default_rng(seed)
    n = int(0.35 * SR)
    t = np.arange(n) / SR
    f = 62 + 30 * np.exp(-t / 0.04)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.11) + 0.15 * rng.standard_normal(n) * np.exp(-t / 0.005)
    return norm(lp(x, 900.0), amp)


def clack(amp, seed):
    """A pebble landing on a pebble: a short, dry, inharmonic knock."""
    rng = np.random.default_rng(seed)
    n = int(0.18 * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    f0 = rng.uniform(1700, 2600)
    for ratio, g, d in ((1.0, 1.0, 0.012), (1.73, 0.6, 0.009), (2.61, 0.4, 0.007)):
        x += g * np.sin(2 * np.pi * f0 * ratio * t + rng.uniform(0, 6)) * np.exp(-t / d)
    x += 0.6 * bp(rng.standard_normal(n), 800, 5000) * np.exp(-t / 0.004)
    return norm(x, amp)


def pour(amp, dur, seed=11):
    """Pebbles pouring into the sluice: many small clacks, dense in the middle."""
    rng = np.random.default_rng(seed)
    n = int((dur + 0.3) * SR)
    out = np.zeros(n)
    k = 0
    tt = 0.0
    while tt < dur:
        u = tt / dur
        dens = 0.012 + 0.05 * (1 - np.sin(np.pi * u))
        c = clack(rng.uniform(0.2, 1.0) * np.sin(np.pi * min(1.0, u + 0.05)), 5000 + k)
        i = int(tt * SR)
        out[i:i + len(c)] += c[: n - i]
        tt += rng.exponential(dens)
        k += 1
    return norm(out, amp)


def shimmer(amp, seed=5):
    """A small gold shimmer: two high bell partials with a slow beat, a few sparkles."""
    rng = np.random.default_rng(seed)
    n = int(1.6 * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for f, g in ((hz("A6"), 1.0), (hz("D7"), 0.7), (hz("A6") * 1.003, 0.6), (hz("F6"), 0.4)):
        x += g * np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) * np.exp(-t / 0.6)
    for j in range(7):
        i = int(rng.uniform(0.0, 0.8) * SR)
        m = int(0.25 * SR)
        tt = np.arange(m) / SR
        x[i:i + m] += 0.3 * np.sin(2 * np.pi * rng.uniform(3000, 5200) * tt) * np.exp(-tt / 0.05)
    return norm(x * np.minimum(1, t / 0.01), amp)


def sink(amp, dur=1.2):
    """A low swell that falls: the 58% sinking dark."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 110 * np.exp(-t / dur * 0.7)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.4 * np.sin(2 * np.pi * np.cumsum(f * 1.5) / SR)
    env = np.sin(np.pi * np.minimum(1, t / dur)) ** 1.5
    return norm(x * env, amp)


def trickle(n, seed=7):
    """Water trickling over gravel: band-passed noise with quick bubbly modulation and slow swells (loops)."""
    rng = np.random.default_rng(seed)
    x = bp(rng.standard_normal(n), 400.0, 5000.0)
    bub = bp(rng.standard_normal(n), 3.0, 18.0)
    bub = 0.6 + 0.4 * np.tanh(4 * bub / (np.abs(bub).max() + 1e-9))
    t = np.arange(n) / SR
    T = n / SR
    env = 0.7 + 0.2 * np.sin(2 * np.pi * 3 * t / T + 0.4) + 0.1 * np.sin(2 * np.pi * 5 * t / T + 2.0)
    return norm(x * bub * env, 1.0)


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


CHORDS = {"Dm": ["D3", "A3", "D4", "F4"], "Bb": ["Bb2", "F3", "Bb3", "D4"], "F": ["F3", "C4", "F4", "A4"],
          "C": ["C3", "G3", "C4", "E4"]}
ROOT_OF = {"Dm": "D2", "Bb": "Bb1", "F": "F2", "C": "C2"}


def main():
    doc = engine.Doc(HERE)
    spec = importlib.util.spec_from_file_location("scene", HERE / "scene.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    film = m.build_film(doc)
    T = m.Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    N = int(round(dur * SR))
    nbars = max(4, int(round(dur / (4 * 60 / BPM))))
    bar = dur / nbars
    beat = bar / 4
    t_sl, t_why, t_less = L(5) - 0.3, L(9) - 0.3, L(12) - 0.3
    pad_ = int(5 * SR)
    ms, bs, fx = (np.zeros(N + pad_) for _ in range(3))
    starts = [L(i) for i in sorted(doc.seg)]

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    last = nbars - 1
    cache = {}
    pl = [pulse(1.0, s) for s in range(2)]
    for b in range(nbars):
        t0 = b * bar
        if t0 < t_sl:
            ch, sec = ["Dm", "Bb", "F", "C"][b % 4], 0
        elif t0 < t_why:
            ch, sec = ["Dm", "Dm", "Bb", "C"][(b - int(t_sl // bar)) % 4], 1
        elif t0 < t_less:
            ch, sec = ["Bb", "C", "Dm", "Dm"][(b - int(t_why // bar)) % 4], 2
        else:
            ch, sec = ["Bb", "F", "C", "Dm"][(b - int(t_less // bar)) % 4], 3
        if b == last:
            ch = "Dm"
        notes = CHORDS[ch]
        pattern = [0, 2, 3, 1, None, 2, 3, None] if sec == 0 else [0, 2, 3, 2, 1, 2, 3, 2]
        for e, ni in enumerate(pattern):
            if ni is None:
                continue
            te = t0 + e * beat / 2
            key = (notes[ni], e % 2)
            if key not in cache:
                cache[key] = pluck(hz(notes[ni]), 1.0, beat * 1.8, seed=sum(map(ord, notes[ni])) * 7 + e % 2,
                                   bright=0.4 + 0.25 * (e % 2 == 0))
            g = 0.05 if e % 2 == 0 else 0.03
            if any(s0 - 0.2 <= te <= s0 + 0.05 for s0 in starts):
                g *= 0.6
            put(ms, cache[key] * g, te)
        if sec >= 1:
            for q in range(4):
                if q in (0, 2) or sec == 2:
                    put(bs, pl[q % 2] * (0.06 if q == 0 else 0.04), t0 + q * beat)
    bs[:N] += drone(N, hz("D2")) * 0.035
    # the river: a trickle all film
    fx[:N] += trickle(N) * 0.010
    # the film's own sounds
    f0, f1 = film._pour
    put(fx, pour(0.05, f1 - f0), f0)
    put(fx, sink(0.045, 1.2), film._sink)
    for tg in film._gold:
        put(fx, shimmer(0.035, int(tg * 10)), tg)
    for j, tc in enumerate(film._clinks):
        if 0 < tc < dur:
            put(fx, clack(0.05, 900 + j), tc + 0.18)
    music = lp(ms + bs, 9000.0)
    music[:len(music) - N] += music[N:]
    fx[:len(fx) - N] += fx[N:]
    music, fx = music[:N], fx[:N]
    st = reverb(music, 1.8, 0.24)
    st += reverb(fx, 0.7, 0.1, 9)
    st *= 0.5 / max(np.abs(st).max(), 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), sluice {t_sl:.2f}, "
          f"why {t_why:.2f}, lesson {t_less:.2f}")


if __name__ == "__main__":
    main()
