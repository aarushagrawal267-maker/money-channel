"""The film's score and its room, synthesised here (nothing to license, no melody from any record): THE AISLE AFTER
HOURS.

A closed supermarket at night in A minor, about 100 bpm (a whole number of bars over the film): a soft plucked
marimba-like figure (Karplus-Strong strings through a low-pass, two notes a beat), a round sine bass on the beats, and
under everything the room: the fluorescent tube's 100 Hz mains buzz (UK mains are 50 Hz) with a faint ballast whine,
and a chiller cabinet's compressor drone. The film's own machines: when an e-paper label refreshes, a tiny
electrostatic tick; when the scanner line lights, a short scanner beep; coins clink as they drop; the receipt printer
chatters as the receipt comes out.

  the hook and 2016 (lines 1-7)      Am - F - C - G
  2018 and the prices (lines 8-11)   Am - Dm - F - E (the figure thins to one note a beat)
  the lesson (lines 12-14)           F - G - Am - Am, the last bar on Am so the loop falls back into the hook

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/162_toblerone_shrinkflation/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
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
NOTES = {"C": -9, "C#": -8, "Db": -8, "D": -7, "D#": -6, "Eb": -6, "E": -5, "F": -4, "F#": -3, "G": -2, "G#": -1, "A": 0,
         "A#": 1, "Bb": 1, "B": 2}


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
    """Karplus-Strong: a short noise burst in a delay line with a damped average (a soft wooden pluck)."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    p = max(2, int(round(SR / f)))
    buf = lp(rng.uniform(-1, 1, p * 4), 1500 + 3000 * bright)[:p]
    out = np.zeros(n)
    k = 0.996
    for i in range(n):
        j = i % p
        v = buf[j]
        out[i] = v
        buf[j] = k * 0.5 * (v + buf[(j + 1) % p])
    t = np.arange(n) / SR
    out *= np.minimum(1, t / 0.002) * np.minimum(1, (dur - t) / 0.05)
    return norm(lp(out, 3200.0), amp)


def bass(f, amp, dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) + 0.18 * np.sin(4 * np.pi * f * t)
    env = np.exp(-t / (dur * 0.5)) * np.minimum(1, t / 0.008) * np.minimum(1, (dur - t) / 0.03)
    return norm(x * env, amp)


def tick(amp, seed):
    """An e-paper refresh: a tiny electrostatic tick and a soft click."""
    rng = np.random.default_rng(seed)
    n = int(0.08 * SR)
    t = np.arange(n) / SR
    a = bp(rng.standard_normal(n), 3500.0, 12000.0) * np.exp(-t / 0.004)
    b = bp(rng.standard_normal(n), 800.0, 3000.0) * np.exp(-(t - 0.035).clip(0) / 0.006) * (t > 0.035)
    return norm(a + 0.6 * b, amp)


def beep(amp, f=2650.0, dur=0.11):
    """A scanner's beep."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) + 0.12 * np.sin(2 * np.pi * 3 * f * t)
    return norm(x * np.minimum(1, t / 0.003) * np.minimum(1, (dur - t) / 0.006), amp)


def clink(amp, seed):
    """A coin landing: inharmonic metal partials, quickly damped, and a small bounce."""
    rng = np.random.default_rng(seed)
    n = int(0.6 * SR)
    t = np.arange(n) / SR
    f0 = rng.uniform(2300, 2900)
    x = np.zeros(n)
    for ratio, g, d in ((1.0, 1.0, 0.09), (1.51, 0.6, 0.07), (2.27, 0.45, 0.05), (3.1, 0.3, 0.04)):
        x += g * np.sin(2 * np.pi * f0 * ratio * t + rng.uniform(0, 6)) * np.exp(-t / d)
    bounce = np.zeros(n)
    i = int(0.11 * SR)
    bounce[i:] = 0.4 * x[: n - i]
    return norm(x + bounce, amp)


def printer(amp, dur, seed):
    """A thermal receipt printer: a stepper's fast buzz in short bursts."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    step = (np.sin(2 * np.pi * 420 * t) > 0.6).astype(float)
    gate = (np.sin(2 * np.pi * 7.0 * t) > -0.3).astype(float)
    x = bp(step * gate + 0.25 * rng.standard_normal(n) * gate, 600.0, 6000.0)
    return norm(x * np.minimum(1, t / 0.01) * np.minimum(1, (dur - t) / 0.03), amp)


def room(n, seed=5):
    """The tube's 100 Hz buzz with harmonics and a faint ballast whine; a chiller compressor drone under it."""
    t = np.arange(n) / SR
    buzz = np.tanh(2.0 * np.sin(2 * np.pi * 100 * t)) + 0.3 * np.sin(2 * np.pi * 200 * t) + 0.15 * np.sin(2 * np.pi * 300 * t)
    whine = 0.04 * np.sin(2 * np.pi * 15600 * t)
    rng = np.random.default_rng(seed)
    comp = lp(rng.standard_normal(n), 140.0) * 4.0 + 0.4 * np.sin(2 * np.pi * 49.0 * t)
    x = 0.55 * buzz * (1 + 0.05 * np.sin(2 * np.pi * 0.11 * t)) + whine + 0.6 * comp
    return x / max(1e-9, np.abs(x).max())


def reverb(x, secs=1.8, mix=0.24, seed=7):
    rng = np.random.default_rng(seed)
    n = int(secs * SR)
    t = np.arange(n) / SR
    outs = []
    for ch in range(2):
        ir = rng.standard_normal(n) * np.exp(-t * 6.9 / secs)
        k = np.exp(-np.arange(32) / 7.0)
        ir = np.convolve(ir, k / k.sum(), mode="same")
        ir[: int(0.018 * SR)] = 0
        ir /= np.sqrt((ir ** 2).sum())
        m = len(x) + n - 1
        nfft = 1 << (m - 1).bit_length()
        wet = np.fft.irfft(np.fft.rfft(x, nfft) * np.fft.rfft(ir, nfft), nfft)
        full = wet[: len(x)].copy()           # the reverb tail past the end wraps to the start (the Short loops)
        tail = wet[len(x): m]
        full[: len(tail)] += tail
        outs.append((1 - mix) * x + mix * full * 2.0)
    return np.stack(outs, 1)


CHORDS = {"Am": ["A3", "C4", "E4", "A4"], "F": ["F3", "A3", "C4", "F4"], "C": ["C4", "E4", "G4", "C5"],
          "G": ["G3", "B3", "D4", "G4"], "Dm": ["D4", "F4", "A4", "D5"], "E": ["E3", "G#3", "B3", "E4"]}
ROOT_OF = {"Am": "A1", "F": "F1", "C": "C2", "G": "G1", "Dm": "D2", "E": "E1"}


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
    t_back, t_less = L(8) - 0.3, L(12) - 0.3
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
    for b in range(nbars):
        t0 = b * bar
        if t0 < t_back:
            ch, sec = ["Am", "F", "C", "G"][b % 4], 0
        elif t0 < t_less:
            ch, sec = ["Am", "Dm", "F", "E"][(b - int(t_back // bar)) % 4], 1
        else:
            ch, sec = ["F", "G", "Am", "Am"][(b - int(t_less // bar)) % 4], 2
        if b == last:
            ch = "Am"
        notes = CHORDS[ch]
        pattern = [0, 2, 1, 3, 2, 1, 3, 2] if sec != 1 else [0, None, 2, None, 1, None, 3, None]
        for e, ni in enumerate(pattern):
            if ni is None:
                continue
            te = t0 + e * beat / 2
            key = (notes[ni], e % 2)
            if key not in cache:
                cache[key] = pluck(hz(notes[ni]), 1.0, beat * 1.6, seed=sum(map(ord, notes[ni])) * 7 + e % 2, bright=0.35 + 0.25 * (e % 2 == 0))
            g = 0.05 if e % 2 == 0 else 0.032
            if any(s0 - 0.2 <= te <= s0 + 0.05 for s0 in starts):
                g *= 0.6
            put(ms, cache[key] * g, te)
        rf = hz(ROOT_OF[ch])
        kb = (ch, "bass")
        if kb not in cache:
            cache[kb] = bass(rf, 1.0, beat * 0.9)
        for q in range(4):
            put(bs, cache[kb] * (0.11 if q == 0 else 0.07), t0 + q * beat)
    # the room, all film
    fx += room(N + pad_) * 0.0045
    # the machines: e-paper refreshes, scanner beeps, coins, the receipt printer
    for it in film.items:
        name = type(it).__name__
        if name == "ESL":
            for j, tr in enumerate(it.refreshes()):
                if 0 < tr < dur:
                    put(fx, tick(0.03, int(tr * 100) + j), tr)
        elif name == "Scan":
            put(fx, beep(0.022), it.t_in + 0.02)
        elif name == "Coin":
            put(fx, clink(0.035, int(it.t_in * 100)), it.t_in + 0.2)
        elif name == "Receipt" and it.t_in > 0:
            put(fx, printer(0.02, 0.5, 3), it.t_in)
    music = lp(ms + bs, 9000.0)
    music[:len(music) - N] += music[N:]
    fx[:len(fx) - N] += fx[N:]
    music, fx = music[:N], fx[:N]
    st = reverb(music, 1.8, 0.24)
    st += reverb(fx, 0.9, 0.12, 9)
    st *= 0.5 / max(np.abs(st).max(), 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), 2018 {t_back:.2f}, "
          f"lesson {t_less:.2f}")


if __name__ == "__main__":
    main()
