"""The film's score and its air, synthesised here (nothing to license, no melody from any record): THE WHARF AT
NIGHT, a lobster wharf after the boats are in.

D minor, about 84 bpm (a whole number of bars over the film). Under everything the harbour: slow water lapping
against the pilings (low band-limited noise in whole wave cycles, so it loops), small slaps under the planks and a
far-off bell buoy every few bars. A low drone and a dark pad hold the harmony; a muted plucked string (Karplus-Strong)
plays a sparse ostinato on the off-beats. The coins are the star: every coin that slides into a trap lands with a
small metal clink; the mesh fills with a soft run of ticks that climbs as the squares paint; three cloth snaps for
the red flags. Sub hits on $8.6, $20.9B and 41%; a riser into the withdrawal (line 9) and a dark low hit on "gone";
the pad turns to F major and B-flat for the lesson; the last bar rests so the loop falls back into the hook.

  hook (lines 1-3)         harbour, drone, plucks; a sub hit on $8.6; clinks for the six coins; a marker swipe
  report (4-6)             tick runs for the three fills; hits on $20.9B and 41%; a shimmer for $7.2B
  pattern (7-10)           pops for the bubbles, clinks for the five coins, a riser into the fee, a dark hit on gone
  flags, lesson (11-14)    three cloth snaps; warm chords; the plucks thin out; the last bar rests

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/171_investment_scams_8_6_billion/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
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
D1 = 36.708                       # D1 (Hz)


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


def ks_pluck(f, dur=1.2, amp=1.0, seed=0, damp=0.42):
    """A muted plucked string (Karplus-Strong): a noise burst in a delay line, averaged, slightly damped."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    p = max(2, int(round(SR / f)))
    buf = lp(rng.uniform(-1, 1, p * 4), 2500.0)[:p]
    out = np.zeros(n)
    k = 0.5 * (1 - damp * 0.02)
    for i in range(n):
        out[i] = buf[i % p]
        buf[i % p] = k * (buf[i % p] + buf[(i + 1) % p])
    env = np.minimum(1, np.arange(n) / (0.003 * SR)) * np.exp(-np.arange(n) / SR / 0.55)
    return norm(lp(out * env, 2200.0), amp)


def clink(amp, seed):
    """A coin landing on coins: two bright inharmonic partials, a fast decay, a tick of noise."""
    rng = np.random.default_rng(seed)
    n = int(0.35 * SR)
    t = np.arange(n) / SR
    f = rng.uniform(2900, 3600)
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.06) + 0.6 * np.sin(2 * np.pi * f * 1.47 * t + 1) * np.exp(-t / 0.035)
    x += 0.4 * np.sin(2 * np.pi * f * 2.31 * t) * np.exp(-t / 0.02)
    x += 0.5 * bp(rng.standard_normal(n), 3000, 9000) * np.exp(-t / 0.003)
    return norm(x * np.minimum(1, t / 0.0008), amp)


def tick(f, amp, seed):
    rng = np.random.default_rng(seed)
    n = int(0.08 * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.012) + 0.3 * bp(rng.standard_normal(n), 2000, 7000) * np.exp(-t / 0.002)
    return norm(x, amp)


def flap(amp, seed):
    """A flag snapping open: a cloth flutter (noise, amplitude-modulated) with a quick crack."""
    rng = np.random.default_rng(seed)
    n = int(0.5 * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 300, 3500) * (0.6 + 0.4 * np.sin(2 * np.pi * 26 * t)) * np.exp(-t / 0.12)
    x += 1.2 * bp(rng.standard_normal(n), 800, 6000) * np.exp(-t / 0.006)
    return norm(x * np.minimum(1, t / 0.002), amp)


def sub(amp, f0=44.0, decay=0.28):
    n = int(1.1 * SR)
    t = np.arange(n) / SR
    f = f0 + 34 * np.exp(-t / 0.035)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / decay)
    return norm(lp(x, 300.0), amp)


def dark_hit(amp, seed=3):
    """'Gone': a low thud with a long, dark tail and a little air."""
    rng = np.random.default_rng(seed)
    n = int(2.6 * SR)
    t = np.arange(n) / SR
    f = 36 + 30 * np.exp(-t / 0.05)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.9)
    x += 0.25 * lp(rng.standard_normal(n), 400.0) * np.exp(-t / 0.5)
    return norm(lp(x, 500.0), amp)


def shimmer(f, amp, seed):
    rng = np.random.default_rng(seed)
    n = int(2.2 * SR)
    t = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * f * r * t + rng.uniform(0, 6)) * np.exp(-t / d)
            for r, a, d in ((1.0, 1.0, 1.2), (2.0, 0.4, 0.8), (3.01, 0.25, 0.5), (4.2, 0.12, 0.3)))
    return norm(x * np.minimum(1, t / 0.08), amp)


def bell(f, amp, seed):
    """A far-off bell buoy: inharmonic partials, a soft strike, a long decay (heard across the water: dark)."""
    rng = np.random.default_rng(seed)
    n = int(4.0 * SR)
    t = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * f * r * t + rng.uniform(0, 6)) * np.exp(-t / d)
            for r, a, d in ((0.5, 0.6, 2.5), (1.0, 1.0, 2.0), (1.19, 0.5, 1.4), (1.56, 0.35, 1.0), (2.0, 0.3, 0.8),
                            (2.74, 0.15, 0.5)))
    return norm(lp(x * np.minimum(1, t / 0.004), 2500.0), amp)


def riser(dur, amp, f0=73.4, f1=293.7):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = f0 * (f1 / f0) ** (t / dur)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.4 * np.sin(2 * np.pi * np.cumsum(f * 1.5) / SR)
    rng = np.random.default_rng(11)
    x += 0.35 * bp(rng.standard_normal(n), 800, 6000) * (t / dur)
    env = (t / dur) ** 1.8 * np.minimum(1, (dur - t) / 0.05)
    return norm(lp(x * env, 3000.0), amp)


def pad(freqs, dur, amp, bright=800.0, seed=0):
    """A slow dark pad: detuned saw-like partials (1/k) through a low-pass that opens a little and closes."""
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


def harbour(n, seed=7):
    """Water lapping at the pilings: low noise swelling in whole wave cycles (so it loops), small slaps under the
    planks."""
    rng = np.random.default_rng(seed)
    t = np.arange(n) / SR
    T = n / SR
    waves = max(1, round(T / 3.3))
    swell = 0.55 + 0.45 * np.sin(2 * np.pi * waves * t / T) ** 2
    water = lp(rng.standard_normal(n), 520.0)
    water = water / (np.abs(water).max() + 1e-9) * swell
    slaps = np.zeros(n)
    for k in range(waves):
        t0 = (k + 0.62) * T / waves
        m = int(0.25 * SR)
        tt = np.arange(m) / SR
        s = bp(rng.standard_normal(m), 250, 1800) * np.exp(-tt / 0.05) * np.minimum(1, tt / 0.01)
        i = int(t0 * SR)
        j = min(n, i + m)
        slaps[i:j] += s[: j - i] * 0.5
    return water * 0.9 + slaps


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


MINOR = [1.0, 9 / 8, 6 / 5, 4 / 3, 3 / 2, 8 / 5, 9 / 5]            # D E F G A Bb C


def note(deg, octv):
    return D1 * MINOR[deg % 7] * 2 ** (octv - 1 + deg // 7)


SEQ = [0, 4, 2, 4, 7, 4, 2, 4]                                        # D A F A D' A F A (degrees), off-beat plucks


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
    t_rep, t_pat, t_less = L(4) - 0.3, L(7) - 0.3, L(11) - 0.3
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
            cache[k] = ks_pluck(f, 1.2, 1.0, seed)
        return cache[k]

    last = nbars - 1
    su = sub(1.0, 40.0, 0.35)
    for b in range(nbars):
        t0 = b * bar
        sec = 0 if t0 < t_rep else 1 if t0 < t_pat else 2 if t0 < t_less else 3
        if sec in (1, 2):                               # a heartbeat-slow sub pulse under the figures and the pattern
            put(bs, su * 0.05, t0)
        if b == last:
            continue                                    # the last bar rests (the loop)
        steps = 8 if sec in (1, 2) else 4
        for q in range(steps):
            if sec == 3 and q % 2:
                continue
            te = t0 + (q + 0.5) * bar / steps
            deg = SEQ[(b * steps + q) % len(SEQ)] + (5 if sec == 3 else 0)    # lesson: over B-flat
            g = 0.011 if near_start(te) else 0.016
            put(ms, pk(note(deg, 3), b * 8 + q) * g, te)
    # the pad: D minor under the hook and the figures, G minor / A under the pattern, F and B-flat for the lesson
    put(ms, pad([D1 * 2, D1 * 2 * 1.5, D1 * 4 * 6 / 5], t_pat + 0.6, 0.040, 650.0, 1), -0.3)
    put(ms, pad([D1 * 2 * 4 / 3, D1 * 4 * 6 / 5 * 4 / 3 / 2 * 2, D1 * 2 * 4 / 3 * 1.5], t_less - t_pat + 0.7, 0.040, 700.0,
                2), t_pat)
    put(ms, pad([D1 * 2 * 6 / 5, D1 * 2 * 9 / 5, D1 * 4 * 3 / 2], max(1.5, hs["wide"] - t_less), 0.044, 950.0, 3),
        t_less)
    put(ms, pad([D1 * 2 * 8 / 5, D1 * 4, D1 * 4 * 6 / 5], max(1.0, hs["t_A"] - hs["lesson"][0]), 0.024, 1000.0, 4),
        hs["lesson"][0])
    # the low drone on D all film long (whole film, wraps)
    tt = np.arange(N) / SR
    drone = np.sin(2 * np.pi * D1 * 2 * tt) + 0.35 * np.sin(2 * np.pi * D1 * 3 * tt + 0.7)
    bs[:N] += lp(drone, 200.0) * 0.012 * (0.8 + 0.2 * np.sin(2 * np.pi * 2 * tt / dur))
    # hits
    put(bs, sub(0.10, 40.0), hs["hook"] - 0.02)
    put(bs, sub(0.07, 44.0), hs["fill"][0] + 0.12)
    put(bs, sub(0.08, 42.0), hs["inv"][1] - 0.02)
    put(ms, shimmer(note(4, 5), 0.016, 81), hs["crypto"][1] - 0.05)
    put(bs, dark_hit(0.11), hs["gone"] - 0.08)
    # the coins: a clink as each lands in a trap
    for i, tc in enumerate(hs["coins_a"]):
        put(fx, clink(0.020, 100 + i), tc)
    for i, tc in enumerate(hs["coins_c"]):
        put(fx, clink(0.018, 200 + i), tc)
    # the fills: a soft run of ticks that climbs as the squares paint
    for k, (t0, t1) in enumerate((hs["fill"], hs["inv"], hs["crypto"])):
        n_t = max(4, int((t1 - t0) / 0.045))
        for i in range(n_t):
            te = t0 + (t1 - t0) * i / n_t
            put(fx, tick(note(i % 5 + 2 * k, 6), 0.006, 300 + 20 * k + i), te)
    # the flags snapping open
    for k, tf in enumerate(hs["flags"]):
        put(fx, flap(0.030, 500 + k), tf + 0.02)
    # far-off bell buoy every few bars (not in the last bar), quieter where the voice starts
    for b in range(1, nbars - 1, 3):
        tb = b * bar + beat * 0.5
        put(ms, bell(note(0, 5), 0.010 if near_start(tb) else 0.014, 600 + b), tb)
    # the twist: a riser into the withdrawal (line 9)
    put(ms, riser(max(0.8, L(9) - (L(8) + 0.25)), 0.022), L(8) + 0.25)
    fx[:N] += harbour(N) * 0.010
    music = lp(ms + bs, 9000.0)
    music[:len(music) - N] += music[N:]
    fx[:len(fx) - N] += fx[N:]
    music, fx = music[:N], fx[:N]
    st = reverb(music, 2.8, 0.30)
    st += reverb(fx, 1.2, 0.16, 9)
    st *= 0.5 / max(np.abs(st).max(), 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), report {t_rep:.2f}, "
          f"pattern {t_pat:.2f}, lesson {t_less:.2f}")


if __name__ == "__main__":
    main()
