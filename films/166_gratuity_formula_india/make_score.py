"""The film's score and its air, synthesised here (nothing to license, no melody from any record): THE REGISTER IN
GRILLE LIGHT, an office in the last of the afternoon sun.

D, about 84 bpm (a whole number of bars over the film). A soft drone in the manner of a tanpura (four plucked strings,
Pa - Sa - Sa - low Sa, each a bloom of buzzing harmonics; whole cycles), a plucked hammered-string motif (Karplus-Strong,
a quick double strike) on a five-note scale (D E F# A B), and from the formula on a muted hand-drum pulse (a low
gliding 'dhum' and a soft 'ta'). Under everything the room: a ceiling fan's slow whir (three blades; whole turns over
the film, so it loops) and a far-off street. The film's own sounds: a ballpoint scratching the entries, the grid's
squares inked in a run of soft pen ticks, and a low swell under the total.

  hook (lines 1-2)        drone and plucks alone
  formula (lines 3-6)     the hand drum comes in; plucks climb with the columns
  rules (lines 7-10)      the motif turns to G (Ma), drum lighter
  lesson (11-12)          back to D; the last bar rests on Sa so the loop falls back into the hook

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/166_gratuity_formula_india/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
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
SA = 146.83                                  # D3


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


def tanpura(f, dur, seed):
    """One drone string: a bloom of harmonics (the jawari's buzz: upper partials swell after the pluck, then fade),
    with a slight shimmer between two close copies."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for k in range(1, 22):
        a = 1.0 / k ** 0.9
        bloom = (1 - np.exp(-t / (0.08 + 0.03 * k))) * np.exp(-t / (2.6 - 0.06 * k)) if k > 2 else np.exp(-t / 3.2)
        ph = rng.uniform(0, 6.28)
        x += a * bloom * (np.sin(2 * np.pi * f * k * t + ph) + 0.6 * np.sin(2 * np.pi * f * k * 1.0012 * t + ph * 1.3))
    env = np.minimum(1, t / 0.01) * np.minimum(1, (dur - t) / 0.4)
    return norm(lp(x * env, 5000.0), 1.0)


def pluck(f, dur, amp=1.0, seed=0, bright=0.5):
    """A hammered string (Karplus-Strong): a short bright strike that rings and fades."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    P = max(2, int(round(SR / f)))
    buf = rng.uniform(-1, 1, P) * np.hanning(P) ** 0.3
    out = np.zeros(n)
    dec = 0.996 - 0.004 * (1 - bright)
    i = 0
    while i < n:
        m = min(P, n - i)
        out[i:i + m] = buf[:m]
        buf = dec * 0.5 * (buf + np.roll(buf, -1))
        i += m
    t = np.arange(n) / SR
    out += 0.25 * np.sin(2 * np.pi * f * 2 * t) * np.exp(-t / 0.06)
    env = np.minimum(1, t / 0.002) * np.exp(-t / 1.3) * np.minimum(1, (dur - t) / 0.2)
    return norm(out * env, amp)


def dhum(amp, seed=1):
    """The hand drum's low stroke: a sine that glides up as the palm presses, a soft thud."""
    rng = np.random.default_rng(seed)
    n = int(0.6 * SR)
    t = np.arange(n) / SR
    f = 72 + 22 * (1 - np.exp(-t / 0.12))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.28) + 0.05 * rng.standard_normal(n) * np.exp(-t / 0.01)
    return norm(lp(x, 600.0), amp)


def ta(amp, seed):
    """The hand drum's soft high stroke: a ringing tap."""
    rng = np.random.default_rng(seed)
    n = int(0.25 * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * 620 * t) * np.exp(-t / 0.09) + 0.4 * np.sin(2 * np.pi * 1240 * t) * np.exp(-t / 0.04)
    x += 0.3 * bp(rng.standard_normal(n), 1500, 6000) * np.exp(-t / 0.006)
    return norm(x, amp)


def scratch(dur, amp, seed):
    """A ballpoint writing: short dry strokes of mid-high noise."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 2500, 8000)
    strokes = 0.5 + 0.5 * np.sin(2 * np.pi * rng.uniform(7, 10) * t + rng.uniform(0, 6)) ** 2
    env = np.minimum(1, t / 0.02) * np.minimum(1, (dur - t) / 0.05) * strokes
    return norm(x * env, amp)


def tick(amp, seed):
    """One square inked: a tiny pen tap."""
    rng = np.random.default_rng(seed)
    n = int(0.05 * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 2000, 7000) * np.exp(-t / 0.008)
    return norm(x, amp)


def swell(amp, dur=1.6):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = SA / 2 * (1 + 0.015 * t)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.5 * np.sin(2 * np.pi * np.cumsum(f * 1.5) / SR)
    env = np.sin(np.pi * np.minimum(1, t / dur)) ** 1.6
    return norm(x * env, amp)


def room(n, seed=7):
    """A ceiling fan's whir (soft air with a three-blade swish; whole turns over the film) and a far-off street."""
    rng = np.random.default_rng(seed)
    t = np.arange(n) / SR
    T = n / SR
    rot = round(2.2 * T) / T                          # turns per second, a whole number over the film
    air = bp(rng.standard_normal(n), 200.0, 2500.0)
    air = air / (np.abs(air).max() + 1e-9)
    swish = 0.75 + 0.25 * np.sin(2 * np.pi * 3 * rot * t) ** 2
    street = lp(rng.standard_normal(n), 300.0)
    street = street / (np.abs(street).max() + 1e-9)
    env = 0.85 + 0.15 * np.sin(2 * np.pi * 2 * t / T + 0.4)
    return air * swish * 0.7 + street * 0.5 * env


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


SCALE = {"D": [1.0, 9 / 8, 5 / 4, 3 / 2, 5 / 3], "G": [4 / 3, 3 / 2, 5 / 3, 2.0, 9 / 4]}   # D E F# A B / G A B D E
MOTIF = [(0.0, 4, 2), (1.5, 3, 2), (2.0, 2, 2), (3.0, 0, 2)]          # (beat, degree, octave from Sa)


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
    t_form, t_rule, t_less = L(3) - 0.3, L(7) - 0.3, L(11) - 0.3
    pad_ = int(6 * SR)
    ms, bs, fx = (np.zeros(N + pad_) for _ in range(3))
    starts = [L(i) for i in sorted(doc.seg)]

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    # the drone: Pa Sa Sa low-Sa, one string per beat, all film (whole cycles: one cycle per bar)
    strings = [SA * 3 / 4, SA, SA, SA / 2]
    drone = [tanpura(f, beat * 4.5, 10 + k) for k, f in enumerate(strings)]
    for b in range(nbars):
        for q in range(4):
            put(ms, drone[q] * (0.020 if q != 3 else 0.024), b * bar + q * beat)
    # the motif and the drum
    cache = {}
    last = nbars - 1
    dh = [dhum(1.0, s) for s in range(2)]
    tt = [ta(1.0, s) for s in range(3)]
    for b in range(nbars):
        t0 = b * bar
        sec = 0 if t0 < t_form else 1 if t0 < t_rule else 2 if t0 < t_less else 3
        key = "G" if sec == 2 and b % 2 == 1 else "D"
        if b == last:
            key = "D"
        motif = MOTIF if b % 2 == 0 else [(0.0, 2, 2), (1.0, 3, 2), (2.5, 4, 2), (3.0, 1, 2)]
        if sec == 0 and b % 2 == 1:
            motif = motif[:2]
        if b == last:
            motif = [(0.0, 0, 2), (2.0, 0, 1)]
        for (bt, deg, octv) in motif:
            f = SA * SCALE[key][deg] * (2 ** (octv - 1))
            k = (round(f, 2), b % 3)
            if k not in cache:
                cache[k] = pluck(f, beat * 3.0, 1.0, seed=int(f) + b % 3, bright=0.6)
            te = t0 + bt * beat
            g = 0.030
            if any(s0 - 0.15 <= te <= s0 + 0.05 for s0 in starts):
                g *= 0.7
            put(ms, cache[k] * g, te)
            put(ms, cache[k] * g * 0.35, te + 0.055)            # the quick double strike
        if sec >= 1:
            for q in range(4):
                if q in (0, 2) and not (sec == 2 and q == 2):
                    put(bs, dh[q // 2 % 2] * (0.07 if q == 0 else 0.05), t0 + q * beat)
                if sec != 2 or q == 3:
                    put(ms, tt[(b + q) % 3] * 0.012, t0 + q * beat + beat / 2)
    # the room
    fx[:N] += room(N) * 0.004
    # the film's own sounds: the ballpoint on each written entry, ticks as the squares are inked, a swell
    for (t_w, d_w) in film._writes:
        put(fx, scratch(d_w, 0.022, int(t_w * 100)), t_w)
    for j, tk in enumerate(film._ink):
        if j % 2 == 0:
            put(fx, tick(0.018 + 0.006 * (j % 3 == 0), 900 + j), tk)
    put(fx, swell(0.035, 1.6), film._swell)
    music = lp(ms + bs, 9000.0)
    music[:len(music) - N] += music[N:]
    fx[:len(fx) - N] += fx[N:]
    music, fx = music[:N], fx[:N]
    st = reverb(music, 1.8, 0.24)
    st += reverb(fx, 0.5, 0.08, 9)
    st *= 0.5 / max(np.abs(st).max(), 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), formula {t_form:.2f}, "
          f"rules {t_rule:.2f}, lesson {t_less:.2f}")


if __name__ == "__main__":
    main()
