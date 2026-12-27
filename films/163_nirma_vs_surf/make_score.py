"""The film's score and its air, synthesised here (nothing to license, no melody from any record or ad): THE WASH
LINE, a rooftop in Ahmedabad on a bright morning.

G major, about 100 bpm (a whole number of bars over the film): a light plucked figure (Karplus-Strong strings, a
mandolin-like tone) on the G major pentatonic, a round sine bass, and from the price section on a soft hand-drum
pulse (a low pitch-bent "dha" and a ringing "na", synthesised). Under everything the morning: a light breeze in the
cloths, sparrow chirps here and there. The film's own sounds: one-rupee coins clinking as they land on the ledge;
a little radio motif (an original four-note figure through a narrow radio band) when the transistor radio plays.

  then (lines 1-5)            G - Em - C - D
  the price (lines 6-8)       G - Em - C - D, the figure thins to one note a beat
  the rise (lines 9-10)       C - D - G - G, the drum comes in
  the giant's answer (11-12)  Em - C - Am - D
  the lesson (13-14)          C - D - G - G, the last bar on G so the loop falls back into the hook

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/163_nirma_vs_surf/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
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
BPM = 100.0
NOTES = {"C": -9, "C#": -8, "D": -7, "D#": -6, "E": -5, "F": -4, "F#": -3, "G": -2, "G#": -1, "A": 0, "A#": 1, "B": 2}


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
    """Karplus-Strong: a short noise burst in a delay line with a damped average (a light plucked string)."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    p = max(2, int(round(SR / f)))
    buf = lp(rng.uniform(-1, 1, p * 4), 2000 + 4000 * bright)[:p]
    out = np.zeros(n)
    k = 0.995
    for i in range(n):
        j = i % p
        v = buf[j]
        out[i] = v
        buf[j] = k * 0.5 * (v + buf[(j + 1) % p])
    t = np.arange(n) / SR
    out *= np.minimum(1, t / 0.002) * np.minimum(1, (dur - t) / 0.05)
    return norm(lp(out, 4500.0), amp)


def bass(f, amp, dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) + 0.16 * np.sin(4 * np.pi * f * t)
    env = np.exp(-t / (dur * 0.5)) * np.minimum(1, t / 0.008) * np.minimum(1, (dur - t) / 0.03)
    return norm(x * env, amp)


def dha(amp):
    """A low hand-drum stroke: a sine that bends down, with a soft thump."""
    n = int(0.45 * SR)
    t = np.arange(n) / SR
    f = 70 + 45 * np.exp(-t / 0.05)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) * np.exp(-t / 0.16) + 0.3 * np.random.default_rng(3).standard_normal(n) * np.exp(-t / 0.006)
    return norm(lp(x, 1200.0), amp)


def na(amp, seed):
    """A high hand-drum stroke: a ringing tone with a quick slap."""
    rng = np.random.default_rng(seed)
    n = int(0.3 * SR)
    t = np.arange(n) / SR
    x = (np.sin(2 * np.pi * 520 * t) + 0.5 * np.sin(2 * np.pi * 1040 * t + 1)) * np.exp(-t / 0.09)
    x += 0.5 * bp(rng.standard_normal(n), 1500, 6000) * np.exp(-t / 0.008)
    return norm(x, amp)


def clink(amp, seed):
    """A coin landing on a coin: inharmonic metal partials, quickly damped, and a small bounce."""
    rng = np.random.default_rng(seed)
    n = int(0.6 * SR)
    t = np.arange(n) / SR
    f0 = rng.uniform(2500, 3100)
    x = np.zeros(n)
    for ratio, g, d in ((1.0, 1.0, 0.08), (1.51, 0.6, 0.06), (2.27, 0.45, 0.05), (3.1, 0.3, 0.035)):
        x += g * np.sin(2 * np.pi * f0 * ratio * t + rng.uniform(0, 6)) * np.exp(-t / d)
    bounce = np.zeros(n)
    i = int(0.09 * SR)
    bounce[i:] = 0.35 * x[: n - i]
    return norm(x + bounce, amp)


def chirp(amp, seed):
    """A sparrow's chirp: two or three quick falling whistles."""
    rng = np.random.default_rng(seed)
    out = []
    for k in range(int(rng.integers(2, 4))):
        n = int(rng.uniform(0.05, 0.09) * SR)
        t = np.arange(n) / SR
        f = rng.uniform(4200, 5600) - rng.uniform(800, 1800) * t / t[-1]
        ph = 2 * np.pi * np.cumsum(f) / SR
        env = np.sin(np.pi * t / t[-1]) ** 2
        out.append(np.sin(ph) * env)
        out.append(np.zeros(int(rng.uniform(0.03, 0.07) * SR)))
    return norm(np.concatenate(out), amp)


def breeze(n, seed=5):
    """A light breeze: low-passed noise that swells slowly (whole cycles over the film, so it loops)."""
    rng = np.random.default_rng(seed)
    x = bp(rng.standard_normal(n), 150.0, 1600.0)
    t = np.arange(n) / SR
    T = n / SR
    env = 0.55 + 0.3 * np.sin(2 * np.pi * 3 * t / T + 0.4) + 0.15 * np.sin(2 * np.pi * 7 * t / T + 1.9)
    return norm(x * env, 1.0)


def radio(amp, beat):
    """An original four-note figure (G A B D, then E D) through a small radio speaker's band."""
    seq = ["G5", "A5", "B5", "D6", "E6", "D6"]
    parts = []
    for i, nm in enumerate(seq):
        d = beat * (0.5 if i < 4 else 0.75)
        n = int(d * SR)
        t = np.arange(n) / SR
        f = hz(nm)
        x = np.sign(np.sin(2 * np.pi * f * t)) * 0.4 + np.sin(2 * np.pi * f * t)
        parts.append(x * np.minimum(1, t / 0.01) * np.exp(-t / (d * 0.8)))
    x = np.concatenate(parts)
    return norm(bp(x, 700.0, 3200.0), amp)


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


CHORDS = {"G": ["G3", "B3", "D4", "G4"], "Em": ["E3", "G3", "B3", "E4"], "C": ["C4", "E4", "G4", "C5"],
          "D": ["D4", "F#4", "A4", "D5"], "Am": ["A3", "C4", "E4", "A4"]}
ROOT_OF = {"G": "G1", "Em": "E1", "C": "C2", "D": "D2", "Am": "A1"}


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
    t_price, t_rise, t_ans, t_less = L(6) - 0.3, L(9) - 0.3, L(11) - 0.3, L(13) - 0.3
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
    d1, n1 = dha(1.0), [na(1.0, s) for s in range(3)]
    for b in range(nbars):
        t0 = b * bar
        if t0 < t_price:
            ch, sec = ["G", "Em", "C", "D"][b % 4], 0
        elif t0 < t_rise:
            ch, sec = ["G", "Em", "C", "D"][(b - int(t_price // bar)) % 4], 1
        elif t0 < t_ans:
            ch, sec = ["C", "D", "G", "G"][(b - int(t_rise // bar)) % 4], 2
        elif t0 < t_less:
            ch, sec = ["Em", "C", "Am", "D"][(b - int(t_ans // bar)) % 4], 3
        else:
            ch, sec = ["C", "D", "G", "G"][(b - int(t_less // bar)) % 4], 4
        if b == last:
            ch = "G"
        notes = CHORDS[ch]
        pattern = [0, 2, 1, 3, 2, 1, 3, 2] if sec != 1 else [0, None, 2, None, 1, None, 3, None]
        for e, ni in enumerate(pattern):
            if ni is None:
                continue
            te = t0 + e * beat / 2
            key = (notes[ni], e % 2)
            if key not in cache:
                cache[key] = pluck(hz(notes[ni]) * 2, 1.0, beat * 1.4, seed=sum(map(ord, notes[ni])) * 7 + e % 2,
                                   bright=0.45 + 0.25 * (e % 2 == 0))
            g = 0.045 if e % 2 == 0 else 0.028
            if any(s0 - 0.2 <= te <= s0 + 0.05 for s0 in starts):
                g *= 0.6
            put(ms, cache[key] * g, te)
        rf = hz(ROOT_OF[ch])
        kb = (ch, "bass")
        if kb not in cache:
            cache[kb] = bass(rf, 1.0, beat * 0.9)
        for q in range(4):
            put(bs, cache[kb] * (0.10 if q == 0 else 0.06), t0 + q * beat)
        if sec >= 2:                                   # the hand drum
            for q in range(4):
                if q in (0, 2):
                    put(bs, d1 * (0.07 if q == 0 else 0.05), t0 + q * beat)
                put(bs, n1[(b + q) % 3] * 0.022, t0 + q * beat + beat / 2)
    # the morning: breeze all film, sparrows now and then (never on a line start)
    fx += breeze(N + pad_) * 0.006
    rng = np.random.default_rng(163)
    tch = 0.8
    while tch < dur - 0.5:
        if not any(s0 - 0.3 <= tch <= s0 + 0.4 for s0 in starts):
            put(fx, chirp(0.012, int(tch * 100)), tch)
        tch += rng.uniform(2.2, 4.5)
    # coins and the radio
    for j, (tc, g) in enumerate(getattr(film, "_clinks", [])):
        if 0 < tc < dur:
            put(fx, clink(0.03 * g / 0.5, 1000 + j), tc)
    notes_t = getattr(film, "_notes", [])
    if notes_t:
        put(fx, radio(0.02, beat), notes_t[0] - 0.05)
    music = lp(ms + bs, 9000.0)
    music[:len(music) - N] += music[N:]
    fx[:len(fx) - N] += fx[N:]
    music, fx = music[:N], fx[:N]
    st = reverb(music, 1.6, 0.22)
    st += reverb(fx, 0.8, 0.1, 9)
    st *= 0.5 / max(np.abs(st).max(), 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), price {t_price:.2f}, "
          f"rise {t_rise:.2f}, answer {t_ans:.2f}, lesson {t_less:.2f}")


if __name__ == "__main__":
    main()
