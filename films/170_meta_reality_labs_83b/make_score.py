"""The film's score and its air, synthesised here (nothing to license, no melody from any record): THE VIEWPORT AFTER
HOURS, a 3D-modelling program left open at night in an empty studio.

A minor, about 96 bpm (a whole number of bars over the film). Under everything the room: a workstation's fan (a soft
low rush and a faint whine in whole cycles, so it loops) and a long, cool room reverb. A slow analog pad (detuned
saw-like partials through a low-pass that opens and closes) holds the harmony; a soft sine sequencer plucks a sparse
rising figure on the off-beats. The blocks are the star: every block that lands makes a short glassy "placement" pip
(a sine with a quick pitch drop and a click), pitched by its tower so the six years climb; the green wall's blocks are
brighter and higher, the red ones low; the revenue column gets three small high pips; a dry snap for the rename stamp.
A low sub pulse under the losses; a riser into the twist ("So who pays for it?"); the pad turns warm (C major, F,
A minor) for the lesson; the last bar rests so the loop falls back into the hook.

  hook (lines 1-2)          fan, pad, the sequencer; a sub hit on $83.6 and on $19.2B
  towers (3-7)              block pips climbing tower by tower; the sub pulse; a bright hit on the total
  twist (8-11)              riser into line 9; app pops; green-wall pips (high), red pips (low); a shimmer for 2026
  lesson (12-14)            warm chords, sequencer thins out; a soft pip for the test block; last bar rests

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/170_meta_reality_labs_83b/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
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
A1 = 55.0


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


def pluck(f, dur=0.9, amp=1.0, seed=0):
    """A soft sine sequencer pluck: fundamental and a quiet octave, fast attack, exponential decay."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 2 * f * t + 0.3) * np.exp(-t / 0.12)
    env = np.minimum(1, t / 0.004) * np.exp(-t / 0.28) * np.minimum(1, (dur - t) / 0.05)
    return norm(x * env, amp)


def pip(f, amp, seed, bright=1.0):
    """A block placed in the viewport: a glassy sine that drops a few cents as it lands, and a tiny click."""
    rng = np.random.default_rng(seed)
    n = int(0.22 * SR)
    t = np.arange(n) / SR
    ff = f * (1 + 0.04 * np.exp(-t / 0.01))
    x = np.sin(2 * np.pi * np.cumsum(ff) / SR) + 0.35 * bright * np.sin(2 * np.pi * np.cumsum(ff * 2.01) / SR) * \
        np.exp(-t / 0.03)
    x *= np.exp(-t / 0.06) * np.minimum(1, t / 0.0015)
    x += 0.25 * bp(rng.standard_normal(n), 2500, 8000) * np.exp(-t / 0.002)
    return norm(x, amp)


def snap(amp, seed=5):
    """A dry snap (the rename stamp)."""
    rng = np.random.default_rng(seed)
    n = int(0.12 * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 700, 5000) * np.exp(-t / 0.012)
    x += 0.6 * np.sin(2 * np.pi * 180 * t) * np.exp(-t / 0.03)
    return norm(x, amp)


def sub(amp, f0=44.0):
    """A low sub hit: a falling sine with a little body."""
    n = int(0.9 * SR)
    t = np.arange(n) / SR
    f = f0 + 36 * np.exp(-t / 0.035)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.28)
    return norm(lp(x, 300.0), amp)


def shimmer(f, amp, seed):
    """A soft high shimmer: inharmonic partials, slow attack, long tail."""
    rng = np.random.default_rng(seed)
    n = int(2.2 * SR)
    t = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * f * r * t + rng.uniform(0, 6)) * np.exp(-t / d)
            for r, a, d in ((1.0, 1.0, 1.2), (2.0, 0.4, 0.8), (3.01, 0.25, 0.5), (4.2, 0.12, 0.3)))
    return norm(x * np.minimum(1, t / 0.08), amp)


def riser(dur, amp, f0=55.0, f1=220.0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = f0 * (f1 / f0) ** (t / dur)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.4 * np.sin(2 * np.pi * np.cumsum(f * 1.5) / SR)
    rng = np.random.default_rng(11)
    x += 0.35 * bp(rng.standard_normal(n), 800, 6000) * (t / dur)
    env = (t / dur) ** 1.8 * np.minimum(1, (dur - t) / 0.05)
    return norm(lp(x * env, 3000.0), amp)


def pad(freqs, dur, amp, bright=900.0, seed=0):
    """A slow analog pad: detuned saw-like partials (1/k), a low-pass that opens a little and closes."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for f in freqs:
        for k in range(1, 9):
            for d in (0.996, 1.0, 1.004):
                x += np.sin(2 * np.pi * f * k * d * t + rng.uniform(0, 6)) / k
    env = np.minimum(1, t / 0.9) * np.minimum(1, (dur - t) / 1.0)
    lo = lp(x, bright)
    hi = lp(x, bright * 2.2)
    sw = 0.5 - 0.5 * np.cos(2 * np.pi * np.minimum(1, t / max(1e-3, dur)))
    return norm((lo * (1 - 0.4 * sw) + hi * 0.4 * sw) * env, amp)


def fan(n, seed=7):
    """The workstation in the empty studio: a low fan rush and a faint whine (whole cycles over the film)."""
    rng = np.random.default_rng(seed)
    t = np.arange(n) / SR
    T = n / SR
    f0 = round(240.0 * T) / T
    whine = np.sin(2 * np.pi * f0 * t) * 0.5 + 0.2 * np.sin(2 * np.pi * 2 * f0 * t + 1)
    air = lp(rng.standard_normal(n), 220.0)
    air = air / (np.abs(air).max() + 1e-9)
    env = 0.85 + 0.15 * np.sin(2 * np.pi * 3 * t / T + 0.4)
    return whine * 0.03 + air * 0.8 * env


def reverb(x, secs=1.8, mix=0.25, seed=7):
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


MINOR = [1.0, 9 / 8, 6 / 5, 4 / 3, 3 / 2, 8 / 5, 9 / 5]            # A B C D E F G


def note(deg, octv):
    return A1 * MINOR[deg % 7] * 2 ** (octv - 1 + deg // 7)


SEQ = [0, 2, 4, 7, 4, 2]                                              # A C E A' E C (degrees), off-beat plucks


def main():
    doc = engine.Doc(HERE)
    spec = importlib.util.spec_from_file_location("scene", HERE / "scene.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    film = m.build_film(doc)
    T = m.Timing(doc)
    L, E = T.L, T.E
    hs = film._hits_sound
    dur = doc.duration
    N = int(round(dur * SR))
    nbars = max(4, int(round(dur / (4 * 60 / BPM))))
    bar = dur / nbars
    beat = bar / 4
    t_tow, t_twist, t_less = L(3) - 0.3, L(8) - 0.3, L(12) - 0.3
    pad_ = int(6 * SR)
    ms, bs, fx = (np.zeros(N + pad_) for _ in range(3))
    starts = [L(i) for i in sorted(doc.seg)]

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        if i < 0:                                       # starts before 0: what is before 0 wraps to the end
            put(buf, sig[: -i], dur + t0)
            sig, i = sig[-i:], 0
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    def near_start(te):
        return any(s0 - 0.15 <= te <= s0 + 0.05 for s0 in starts)

    cache = {}

    def pk(f, seed):
        k = round(f, 2)
        if k not in cache:
            cache[k] = pluck(f, 0.9, 1.0, seed)
        return cache[k]

    last = nbars - 1
    su = sub(1.0)
    for b in range(nbars):
        t0 = b * bar
        sec = 0 if t0 < t_tow else 1 if t0 < t_twist else 2 if t0 < t_less else 3
        # the sub pulse under the towers and the twist: beat 1 (and 3 in the twist)
        if sec in (1, 2):
            for q in ((0,) if sec == 1 else (0, 2)):
                put(bs, su * (0.07 if q == 0 else 0.05), t0 + q * beat)
        if b == last:
            continue                                                  # the last bar rests (the loop)
        # the sequencer: off-beat plucks; thinner in the lesson, quieter at the voice's line starts
        steps = 8 if sec in (0, 1, 2) else 4
        for q in range(steps):
            te = t0 + (q + 0.5) * bar / steps
            deg = SEQ[(b * steps + q) % len(SEQ)] + (2 if sec == 2 and b % 2 else 0)
            g = 0.010 if near_start(te) else 0.014
            put(ms, pk(note(deg, 4), b) * g, te)
    # the pad: A minor under the hook and the towers, F under the twist, C / F / A minor for the lesson
    put(ms, pad([A1, A1 * 6 / 5 * 2, A1 * 3 / 2 * 2], t_twist + 0.6, 0.040, 700.0, 1), -0.3)
    put(ms, pad([A1 * 8 / 5, A1 * 2, A1 * 12 / 5], t_less - t_twist + 0.7, 0.040, 800.0, 2), t_twist)
    put(ms, pad([A1 * 6 / 5, A1 * 3 / 2, A1 * 2 * 1.0], max(1.5, hs["t_A"] - t_less), 0.044, 1000.0, 3), t_less)
    put(ms, pad([A1 * 8 / 5 / 2 * 2, A1 * 2, A1 * 12 / 5], max(1.0, hs["wide"] - t_less), 0.020, 1100.0, 4),
        t_less + 0.8)
    # hits
    put(bs, sub(0.10, 40.0), hs["hook"] - 0.02)
    put(bs, sub(0.07, 46.0), hs["h19"] - 0.02)
    put(bs, sub(0.09, 40.0), hs["total"] - 0.02)
    put(bs, sub(0.07, 44.0), hs["net"] - 0.02)
    put(fx, snap(0.030), hs["rename"])
    # the blocks: a pip per landing, pitched by tower (2020 low ... 2025 high), thinned when they come fast
    tb = sorted(hs["tower_blocks"])
    lastt = -1.0
    for i, (t_b, k) in enumerate(tb):
        if t_b - lastt < 0.028:
            continue
        lastt = t_b
        put(fx, pip(note(k + (i % 3 == 2), 5), 0.013, 100 + i), t_b - 0.01)
    for i, t_b in enumerate(hs["rev_blocks"]):
        put(fx, pip(note(9 + i, 5), 0.012, 300 + i, 1.4), t_b - 0.01)
    lastt = -1.0
    for i, t_b in enumerate(hs["green_blocks"]):
        if t_b - lastt < 0.03:
            continue
        lastt = t_b
        put(fx, pip(note(7 + (i % 5), 5), 0.011, 400 + i, 1.3), t_b - 0.01)
    lastt = -1.0
    for i, t_b in enumerate(hs["red_blocks"]):
        if t_b - lastt < 0.03:
            continue
        lastt = t_b
        put(fx, pip(note(i % 3, 4), 0.012, 600 + i, 0.8), t_b - 0.01)
    for k, ta in enumerate(hs["apps"]):
        put(fx, pip(note(4 + 2 * k, 5), 0.014, 700 + k, 1.2), ta + 0.02)
    put(ms, shimmer(note(4, 5), 0.016, 81), hs["ghost"] - 0.05)
    put(ms, shimmer(note(9, 5), 0.014, 82), hs["rev"] - 0.05)
    put(fx, pip(note(7, 5), 0.012, 900, 1.0), hs["test"])
    # the twist: a riser into line 9
    put(ms, riser(max(0.8, L(9) - (L(8) + 0.2)), 0.022), L(8) + 0.2)
    fx[:N] += fan(N) * 0.003
    music = lp(ms + bs, 9000.0)
    music[:len(music) - N] += music[N:]
    fx[:len(fx) - N] += fx[N:]
    music, fx = music[:N], fx[:N]
    st = reverb(music, 2.6, 0.30)
    st += reverb(fx, 1.4, 0.18, 9)
    st *= 0.5 / max(np.abs(st).max(), 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), towers {t_tow:.2f}, "
          f"twist {t_twist:.2f}, lesson {t_less:.2f}")


if __name__ == "__main__":
    main()
