"""The film's score and its room, synthesised here (nothing to license, no melody from any record): BLACKLIGHT.

A late-night desk in A minor, about 92 bpm (a whole number of bars over the film): a warm sub-bass that pulses in
eighths and breathes like a sidechain, a soft electric-piano (tine) chord on each bar, sparse filtered-square plucks
on chord tones, a closed tick on the off-beats like a desk clock; under it the UV lamp's ballast hum. The lamp
flickers on (two ticks of the starter, a rising buzz) when the beam reveals the hidden benefits (line 5) and when the
freelancer's notes light up (line 11), and clicks off when the freelancer gets none of it (line 7). A small glass
'ping' when figures land.

  the hook, the hour (lines 1-6)       Am - F - C - G; pings on $47.39, $33.17, $14.22, 30%
  the freelancer (lines 7-10)          Dm - Bb - F - E (darker); the lamp off on line 7, a ping on 15.3%
  the price (lines 11-13)              F - G - Am - Am, the last bar on Am so the loop falls back into the hook

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/160_freelance_rate_30_percent/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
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
BPM = 92.0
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


def norm(x, amp):
    return x / max(1e-9, np.abs(x).max()) * amp


def tine(freqs, amp, dur, decay=1.6):
    """A soft electric-piano chord: per note a sine with a bell-ish 2nd/3rd partial (FM-flavoured), a slow tremolo."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for f in freqs:
        mod = 0.9 * np.exp(-t / 0.25) * np.sin(2 * np.pi * f * 1.0 * t)
        x += np.sin(2 * np.pi * f * t + mod) * np.exp(-t / decay)
        x += 0.18 * np.sin(2 * np.pi * f * 3.0 * t) * np.exp(-t / (decay * 0.3))
    x *= (1 + 0.12 * np.sin(2 * np.pi * 4.2 * t)) * np.minimum(1, t / 0.004) * np.minimum(1, (dur - t) / 0.3)
    return norm(lp(x, 3200.0), amp)


def sub(f, amp, dur):
    """One eighth of the sub-bass: a sine + a little saw, low-passed, ducked at the start like a sidechain."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    saw = 2 * ((f * t) % 1.0) - 1
    x = np.sin(2 * np.pi * f * t) + 0.25 * lp(saw, 300.0)
    env = (1 - 0.85 * np.exp(-t / 0.05)) * np.minimum(1, (dur - t) / 0.02) * np.minimum(1, t / 0.01)
    return norm(x * env, amp)


def pluck(f, amp, dur=0.6):
    """A filtered square pluck (the arp): a closing low-pass sweep."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    sq = np.sign(np.sin(2 * np.pi * f * t)) * 0.7 + 0.3 * np.sin(2 * np.pi * 2 * f * t)
    # a cheap closing filter: blend a bright and a dark copy
    bright, dark = lp(sq, 2600.0), lp(sq, 700.0)
    k = np.exp(-t / 0.09)
    x = (bright * k + dark * (1 - k)) * np.exp(-t / 0.22) * np.minimum(1, t / 0.003)
    return norm(x, amp)


def tick(amp, seed=0):
    rng = np.random.default_rng(seed)
    n = int(0.06 * SR)
    t = np.arange(n) / SR
    x = hp(rng.standard_normal(n), 6000.0) * np.exp(-t / 0.012)
    return norm(x, amp)


def ping(amp, f=1760.0, seed=0):
    """A small glass ping: a near-pure tone with a soft inharmonic shimmer."""
    n = int(1.4 * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.5) + 0.3 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t / 0.15)
    x *= np.minimum(1, t / 0.001)
    return norm(x, amp)


def hum(n, amp, seed=3):
    """The UV lamp's ballast: 120 Hz and harmonics, a little buzz, slow wobble."""
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * 120 * t) + 0.5 * np.sin(2 * np.pi * 240 * t) + 0.25 * np.sin(2 * np.pi * 360 * t)
    x = np.tanh(1.6 * x) + 0.15 * lp(np.random.default_rng(seed).standard_normal(n), 900.0)
    return norm(x * (1 + 0.08 * np.sin(2 * np.pi * 0.21 * t)), amp)


def starter(amp, seed=1):
    """A lamp flickering on: two ticks of the starter and a short rising buzz."""
    n = int(0.6 * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for t0 in (0.0, 0.11):
        i = int(t0 * SR)
        c = tick(1.0, seed + i)
        x[i:i + len(c)] += c
    b = hum(n, 1.0, seed) * np.clip((t - 0.15) / 0.3, 0, 1) * np.exp(-np.maximum(t - 0.45, 0) / 0.1)
    return norm(x + 0.6 * b, amp)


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


CHORDS = {"Am": ["A3", "C4", "E4"], "F": ["F3", "A3", "C4"], "C": ["C4", "E4", "G4"], "G": ["G3", "B3", "D4"],
          "Dm": ["D4", "F4", "A4"], "Bb": ["Bb3", "D4", "F4"], "E": ["E3", "G#3", "B3"]}
ROOT_OF = {"Am": "A1", "F": "F1", "C": "C2", "G": "G1", "Dm": "D2", "Bb": "Bb1", "E": "E1"}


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
    t_free = L(7) - 0.3
    t_price = L(11) - 0.3
    pad_ = int(5 * SR)
    bs, ep, ar, ck, fx = (np.zeros(N + pad_) for _ in range(5))
    starts = [L(i) for i in sorted(doc.seg)]

    def clear(tb_):
        """No pluck starting just before or on a line's first word (it must cut through)."""
        return not any(s0 - 0.5 <= tb_ <= s0 + 0.12 for s0 in starts)

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    last = nbars - 1
    cache = {}
    for b in range(nbars):
        t0 = b * bar
        if t0 < t_free:
            ch = ["Am", "F", "C", "G"][b % 4]
        elif t0 < t_price:
            ch = ["Dm", "Bb", "F", "E"][(b - int(t_free // bar)) % 4]
        else:
            ch = ["F", "G", "Am", "Am"][(b - int(t_price // bar)) % 4]
        if b == last:
            ch = "Am"
        notes = CHORDS[ch]
        put(ep, tine([hz(nn) for nn in notes], 0.06, bar * 1.15, 1.8), t0)
        rf = hz(ROOT_OF[ch])
        for e in range(8):
            key = (ch, "sub")
            if key not in cache:
                cache[key] = sub(rf, 1.0, beat / 2)
            put(bs, cache[key] * (0.11 if e % 2 == 0 else 0.08), t0 + e * beat / 2)
        for kk in range(4):
            tb_ = t0 + kk * beat
            put(ck, tick(0.03 if kk % 2 else 0.018, seed=b * 4 + kk), tb_ + beat * 0.5)
            if b == last and kk > 0:
                continue
            if kk in (1, 3) and clear(tb_):
                nn = notes[(b + kk) % 3]
                put(ar, pluck(hz(nn) * 2, 0.035 if kk == 1 else 0.028, 0.6), tb_)
    # the lamp: a hum bed all film (the hook's torch is on), flickering on for the reveals, off on line 7
    t_on5 = W(5, "other") - 0.05
    t_off7 = W(7, "freelancer") + 0.05
    t_on11 = L(11) - 0.05
    h = hum(N + pad_, 1.0)
    tt = np.arange(N + pad_) / SR
    lvl = 0.006 + 0.010 * (np.clip((tt - t_on5) / 0.3, 0, 1) * (1 - np.clip((tt - t_off7) / 0.4, 0, 1))
                           + np.clip((tt - t_on11) / 0.3, 0, 1) * (1 - np.clip((tt - (E(12) + 0.3)) / 0.8, 0, 1)))
    fx += h * lvl
    put(fx, starter(0.05, 1), t_on5 - 0.15)
    put(fx, starter(0.045, 2), t_on11 - 0.15)
    put(fx, tick(0.05, 77), t_off7)
    # accents: a glass ping when the figures land
    hits = [W(3, "forty"), W(4, "thirty"), W(5, "fourteen"), W(5, "thirty"), W(8, "fifteen"), W(11, "forty")]
    for j, tb in enumerate(hits):
        put(fx, ping(0.03, 1760.0 if j % 2 == 0 else 2093.0, seed=j), tb + 0.02)
    put(fx, ping(0.045, 1318.5, seed=9), W(12, "sixty") + 0.02)
    music = lp(bs + 0.9 * ep + ar + ck, 9000.0)
    music[:len(music) - N] += music[N:]
    fx[:len(fx) - N] += fx[N:]
    music, fx = music[:N], fx[:N]
    st = reverb(music, 2.4, 0.28)
    st += reverb(fx, 1.6, 0.2, 9)
    st *= 0.5 / max(np.abs(st).max(), 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), freelancer {t_free:.2f}, "
          f"price {t_price:.2f}")


if __name__ == "__main__":
    main()
