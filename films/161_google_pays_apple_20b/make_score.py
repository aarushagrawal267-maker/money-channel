"""The film's score and its room, synthesised here (nothing to license, no melody from any record): THE EXCHANGE.

A telephone exchange at night in D minor, about 96 bpm (a whole number of bars over the film): a warm bass that
pulses in quarters, a soft bell chord (FM, like a muted celesta) on each bar, a light relay clatter on the off-beats
(electromechanical clicks: two short band-passed snaps), and under everything the switchboard's transformer hum.
When a figure lands in the nixie tubes, a small ignition crackle and a low thump; when a cord seats, a relay
pick-up clatter; the lever key gets a heavier clack.

  the hook and the deal (lines 1-5)     Dm - Bb - F - C
  why so much (lines 6-8)               Dm - Gm - Bb - A
  the court (lines 9-11)                Gm - Dm - A - A (the bell drops out; bass and relays carry it)
  the lesson (lines 12-14)              Bb - C - Dm - Dm, the last bar on Dm so the loop falls back into the hook

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/161_google_pays_apple_20b/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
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
BPM = 96.0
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


def bell(freqs, amp, dur, decay=1.4):
    """A soft FM bell chord (muted celesta): carrier f, modulator 3.5 f with a fast-decaying index."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for f in freqs:
        idx = 1.6 * np.exp(-t / 0.18)
        x += np.sin(2 * np.pi * f * t + idx * np.sin(2 * np.pi * 3.5 * f * t)) * np.exp(-t / decay)
    x *= np.minimum(1, t / 0.003) * np.minimum(1, (dur - t) / 0.25)
    return norm(lp(x, 4200.0), amp)


def bass(f, amp, dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    saw = 2 * ((f * t) % 1.0) - 1
    x = np.sin(2 * np.pi * f * t) + 0.3 * lp(saw, 420.0)
    env = np.exp(-t / (dur * 0.55)) * np.minimum(1, t / 0.006) * np.minimum(1, (dur - t) / 0.03)
    return norm(x * env, amp)


def snap(amp, seed, lo=1800.0, hi=7000.0, decay=0.006):
    rng = np.random.default_rng(seed)
    n = int(0.05 * SR)
    t = np.arange(n) / SR
    return norm(bp(rng.standard_normal(n), lo, hi) * np.exp(-t / decay), amp)


def relay(amp, seed):
    """An electromechanical relay: the armature snap and its contact bounce, 9 ms later."""
    a = snap(1.0, seed, 1500.0, 6500.0, 0.005)
    b = snap(0.55, seed + 1, 2500.0, 8000.0, 0.004)
    x = np.zeros(int(0.06 * SR))
    x[: len(a)] += a
    i = int(0.009 * SR)
    x[i:i + len(b)] += b[: len(x) - i]
    return norm(x, amp)


def clatter(amp, seed, n=5, span=0.12):
    """A relay bank picking up (a cord seats): several relays in a quick ragged run."""
    rng = np.random.default_rng(seed)
    x = np.zeros(int((span + 0.08) * SR))
    for k in range(n):
        t0 = span * k / n + rng.uniform(-0.006, 0.006)
        r = relay(rng.uniform(0.5, 1.0), seed + 10 * k)
        i = max(0, int(t0 * SR))
        x[i:i + len(r)] += r[: len(x) - i]
    return norm(x, amp)


def ignite(amp, seed):
    """A nixie tube striking: a tiny bright crackle over a low thump."""
    rng = np.random.default_rng(seed)
    n = int(0.5 * SR)
    t = np.arange(n) / SR
    crk = bp(rng.standard_normal(n), 3000.0, 11000.0) * np.exp(-t / 0.03) * (rng.random(n) > 0.6)
    thump = np.sin(2 * np.pi * (70 + 40 * np.exp(-t / 0.04)) * t) * np.exp(-t / 0.12)
    return norm(0.5 * crk + thump, amp)


def hum(n, amp, seed=3):
    """The exchange's transformer: 60 Hz and harmonics, a faint buzz, a slow wobble."""
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * 60 * t) + 0.45 * np.sin(2 * np.pi * 120 * t) + 0.2 * np.sin(2 * np.pi * 180 * t)
    x = np.tanh(1.4 * x) + 0.12 * lp(np.random.default_rng(seed).standard_normal(n), 700.0)
    return norm(x * (1 + 0.07 * np.sin(2 * np.pi * 0.17 * t)), amp)


def reverb(x, secs=2.2, mix=0.26, seed=7):
    rng = np.random.default_rng(seed)
    n = int(secs * SR)
    t = np.arange(n) / SR
    outs = []
    for ch in range(2):
        ir = rng.standard_normal(n) * np.exp(-t * 6.9 / secs)
        k = np.exp(-np.arange(32) / 7.0)
        ir = np.convolve(ir, k / k.sum(), mode="same")
        ir[: int(0.022 * SR)] = 0
        ir /= np.sqrt((ir ** 2).sum())
        m = len(x) + n - 1
        nfft = 1 << (m - 1).bit_length()
        wet = np.fft.irfft(np.fft.rfft(x, nfft) * np.fft.rfft(ir, nfft), nfft)
        full = wet[: len(x)].copy()           # the reverb tail past the end wraps to the start (the Short loops)
        tail = wet[len(x): m]
        full[: len(tail)] += tail
        outs.append((1 - mix) * x + mix * full * 2.0)
    return np.stack(outs, 1)


CHORDS = {"Dm": ["D4", "F4", "A4"], "Bb": ["Bb3", "D4", "F4"], "F": ["F3", "A3", "C4"], "C": ["C4", "E4", "G4"],
          "Gm": ["G3", "Bb3", "D4"], "A": ["A3", "C#4", "E4"]}
ROOT_OF = {"Dm": "D2", "Bb": "Bb1", "F": "F2", "C": "C2", "Gm": "G1", "A": "A1"}


def main():
    doc = engine.Doc(HERE)
    spec = importlib.util.spec_from_file_location("scene", HERE / "scene.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    m.build_film(doc)
    T = m.Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    N = int(round(dur * SR))
    nbars = max(4, int(round(dur / (4 * 60 / BPM))))
    bar = dur / nbars
    beat = bar / 4
    t_why, t_court, t_less = L(6) - 0.3, L(9) - 0.3, L(12) - 0.3
    pad_ = int(5 * SR)
    bs, bl, rl, fx = (np.zeros(N + pad_) for _ in range(4))
    starts = [L(i) for i in sorted(doc.seg)]

    def clear(tb_):
        return not any(s0 - 0.4 <= tb_ <= s0 + 0.1 for s0 in starts)

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    last = nbars - 1
    cache = {}
    for b in range(nbars):
        t0 = b * bar
        if t0 < t_why:
            ch, sec = ["Dm", "Bb", "F", "C"][b % 4], 0
        elif t0 < t_court:
            ch, sec = ["Dm", "Gm", "Bb", "A"][(b - int(t_why // bar)) % 4], 1
        elif t0 < t_less:
            ch, sec = ["Gm", "Dm", "A", "A"][(b - int(t_court // bar)) % 4], 2
        else:
            ch, sec = ["Bb", "C", "Dm", "Dm"][(b - int(t_less // bar)) % 4], 3
        if b == last:
            ch = "Dm"
        if sec != 2:
            put(bl, bell([hz(nn) for nn in CHORDS[ch]], 0.05, bar * 1.1, 1.5), t0)
        rf = hz(ROOT_OF[ch])
        key = (ch, "bass")
        if key not in cache:
            cache[key] = bass(rf, 1.0, beat * 0.95)
        for q in range(4):
            put(bs, cache[key] * (0.12 if q == 0 else 0.085), t0 + q * beat)
        for e in range(8):
            if e % 2 == 1 or sec == 2:
                tb_ = t0 + e * beat / 2 + (0.03 if e % 2 else 0.0)
                if clear(tb_):
                    put(rl, relay(0.022 if e % 2 else 0.014, seed=b * 8 + e), tb_)
    # the transformer hum, all film
    tt = np.arange(N + pad_) / SR
    fx += hum(N + pad_, 1.0) * 0.006
    # figures striking in the tubes, cords seating, the lever key
    for j, tb in enumerate([W(1, "Twenty"), W(5, "six"), W(7, "five")]):
        put(fx, ignite(0.05, 11 + j), tb - 0.01)
    for j, tb in enumerate([W(2, "default") + 0.05]):
        put(fx, clatter(0.05, 31 + j), tb)
    put(fx, clatter(0.045, 41, n=7, span=0.18), W(11, "exclusive") + 0.05)
    put(fx, relay(0.05, 51), W(9, "Washington") - 0.05)
    del tt
    music = lp(bs + 0.9 * bl + rl, 9000.0)
    music[:len(music) - N] += music[N:]
    fx[:len(fx) - N] += fx[N:]
    music, fx = music[:N], fx[:N]
    st = reverb(music, 2.2, 0.26)
    st += reverb(fx, 1.4, 0.18, 9)
    st *= 0.5 / max(np.abs(st).max(), 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), why {t_why:.2f}, "
          f"court {t_court:.2f}, lesson {t_less:.2f}")


if __name__ == "__main__":
    main()
