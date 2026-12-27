"""The film's score and its room, synthesised here (nothing to license, no melody from any record): STEEL ON GRANITE.

An Indian kitchen at night in D, about 84 bpm (a whole number of bars over the film): a tanpura drone (Pa-Sa-Sa-Sa,
plucked strings with the buzz of the bridge, Karplus-Strong), a soft harmonium-like reed pad on the chord, sparse
hammered-dulcimer notes on chord tones, a very quiet low thump on the first beat; under it the kitchen's room (a faint
mains hum and air). A small steel-bowl 'ting' when figures land. 'A year on' turns the chords minor and a slow low
swell runs into the -1.5%; the lesson comes home to D and the last bar rests on D so the loop falls back into the hook.

  the hook, the rate, today (lines 1-6)     D - Bm - G - A; a ting on 'six' (6.50%), 'one' (lakh), 'six' (6,500),
                                            'one' (1,950), 'four' (4.55%)
  a year on (lines 7-9)                     Dm - Bb - Gm - A; tings on the CPI figure and 'zero'; a swell into 'minus'
  the lesson (lines 10-12)                  G - A - D, the last bar D

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/159_fd_real_return_india/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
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


def band(x, lo, hi):
    nfft = 1 << (len(x) - 1).bit_length()
    f = np.fft.rfftfreq(nfft, 1 / SR)
    h = ((f >= lo) & (f <= hi)).astype(float)
    return np.fft.irfft(np.fft.rfft(x, nfft) * h, nfft)[: len(x)]


def norm(x, amp):
    return x / max(1e-9, np.abs(x).max()) * amp


def pluck(f, amp, dur=3.2, bright=0.5, seed=0, buzz=0.0):
    """Karplus-Strong string; buzz adds the tanpura bridge's shimmer (a slowly sweeping band of upper partials)."""
    n = int(dur * SR)
    p = max(2, int(round(SR / f)))
    rng = np.random.default_rng(seed)
    buf = rng.uniform(-1, 1, p)
    buf = np.convolve(buf, [bright, 1 - bright], mode="same") if bright < 1 else buf
    out = np.zeros(n)
    k = 0.4985 + 0.0013 * (1 - min(1.0, f / 600))
    for i in range(n):
        j = i % p
        out[i] = buf[j]
        buf[j] = k * (buf[j] + buf[(j + 1) % p])
    t = np.arange(n) / SR
    if buzz > 0:
        sweep = 1500 + 1400 * np.sin(2 * np.pi * 0.35 * t + seed)
        hi = band(out, 900, 4800)
        out = out + buzz * hi * (0.6 + 0.4 * np.sin(2 * np.pi * t * sweep / 3000))
    out *= np.minimum(1, (dur - t) / 0.2)
    return norm(out, amp)


def reed(freqs, amp, dur, attack=0.5, release=0.8, fc=1500.0):
    """A soft harmonium-like reed: per note two detuned pulse-ish waves (odd-heavy partials), slow swell, low-passed."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for f in freqs:
        for det in (-0.002, 0.0025):
            ff = f * (1 + det)
            for k in range(1, 14):
                if k * ff > 5000:
                    break
                g = (1.0 if k % 2 else 0.45) / k
                x += g * np.sin(2 * np.pi * k * ff * t + k * 0.7 + det * 900)
    x = lp(x, fc)
    env = np.minimum(1, t / attack) * np.minimum(1, np.maximum(0, (dur - t) / release))
    env *= 1 + 0.04 * np.sin(2 * np.pi * 4.6 * t)                     # the bellows' gentle tremble
    return norm(x * env, amp)


def dulcimer(f, amp, dur=1.6, decay=0.55):
    """A hammered string pair (santoor-like): two slightly detuned strings, bright attack, quick decay."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for det in (-0.0018, 0.0018):
        ff = f * (1 + det)
        for k, g in ((1, 1.0), (2, 0.45), (3, 0.22), (4, 0.12), (5.02, 0.06)):
            x += g * np.sin(2 * np.pi * k * ff * t) * np.exp(-t * (1 + 0.8 * k) / (decay * 2.2))
    x *= np.minimum(1, t / 0.002) * np.minimum(1, (dur - t) / 0.05)
    return norm(x, amp)


def thump(amp, f0=95.0):
    """A soft low drum (a muted, bending bass head): a sine falling in pitch, a breath of noise."""
    n = int(0.5 * SR)
    t = np.arange(n) / SR
    f = f0 * (1 + 0.5 * np.exp(-t / 0.05))
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) * np.exp(-t / 0.16) * np.minimum(1, t / 0.004)
    return norm(x, amp)


def ting(amp, f=1318.5, seed=0):
    """A small steel bowl struck: inharmonic partials (1, 2.71, 5.12, 8.0), long shimmer (a generic bowl)."""
    n = int(1.6 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    for k, g, dcy in ((1.0, 1.0, 0.7), (2.71, 0.5, 0.35), (5.12, 0.25, 0.18), (8.0, 0.1, 0.08)):
        beat = 1 + 0.003 * rng.uniform(-1, 1)
        x += g * (np.sin(2 * np.pi * f * k * t) + 0.6 * np.sin(2 * np.pi * f * k * beat * t)) * np.exp(-t / dcy)
    x *= np.minimum(1, t / 0.001)
    return norm(x, amp)


def swell(f0, f1, amp, dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = f0 * (f1 / f0) ** (t / dur)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = sum(np.sin(k * ph) / k for k in range(1, 8))
    x = lp(x, 1400.0)
    env = (t / dur) ** 1.6 * np.minimum(1, (dur - t) / 0.05)
    return norm(x * env, amp)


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


def room(n, amp, seed):
    """The kitchen at night: a faint 50 Hz mains hum (and its harmonics) and soft air."""
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    hum = np.sin(2 * np.pi * 50 * t) + 0.5 * np.sin(2 * np.pi * 100 * t) + 0.2 * np.sin(2 * np.pi * 150 * t)
    x = 0.35 * hum + lp(rng.standard_normal(n), 700.0) * 2.0
    return norm(x * (1 + 0.1 * np.sin(2 * np.pi * 0.09 * t)), amp)


def up(n, k=1):
    return n[:-1] + str(int(n[-1]) + k)


CHORDS = {"D": ["D3", "F#3", "A3"], "Bm": ["B2", "D3", "F#3"], "G": ["G2", "B2", "D3"], "A": ["A2", "C#3", "E3"],
          "Dm": ["D3", "F3", "A3"], "Bb": ["Bb2", "D3", "F3"], "Gm": ["G2", "Bb2", "D3"]}
ROOT_OF = {"D": "D2", "Bm": "B1", "G": "G1", "A": "A1", "Dm": "D2", "Bb": "Bb1", "Gm": "G1"}


def main():
    doc = engine.Doc(HERE)
    spec = importlib.util.spec_from_file_location("scene", HERE / "scene.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    m.build_film(doc)
    F = m.F
    T = m.Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    N = int(round(dur * SR))
    nbars = max(4, int(round(dur / (4 * 60 / BPM))))
    bar = dur / nbars
    beat = bar / 4
    t_year = L(7) - 0.4
    t_less = L(10) - 0.3
    pad_ = int(5 * SR)
    dr, pd, du, bs, fx = (np.zeros(N + pad_) for _ in range(5))
    starts = [L(i) for i in sorted(doc.seg)]

    def clear(tb_):
        """No dulcimer note or thump starting just before or on a line's first word (it must cut through)."""
        return not any(s0 - 0.6 <= tb_ <= s0 + 0.12 for s0 in starts)

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    # the tanpura: Pa, Sa', Sa', Sa (A2, D3, D3, D2), one string every half beat, the cycle all film long
    strings = [("A2", 0.9), ("D3", 0.8), ("D3", 0.8), ("D2", 1.0)]
    tq, k = 0.0, 0
    cache = {}
    while tq < dur:
        nm, g = strings[k % 4]
        key = (nm, k % 3)
        if key not in cache:
            cache[key] = pluck(hz(nm), 1.0, 3.4, 0.5, seed=k % 3 + 3, buzz=0.9)
        put(dr, cache[key] * 0.05 * g, tq)
        tq += beat * 0.75
        k += 1
    last = nbars - 1
    for b in range(nbars):
        t0 = b * bar
        if t0 < t_year:
            ch = ["D", "Bm", "G", "A"][b % 4]
        elif t0 < t_less:
            ch = ["Dm", "Bb", "Gm", "A"][(b - int(t_year // bar)) % 4]
        else:
            ch = ["G", "A", "D", "D"][(b - int(t_less // bar)) % 4]
        if b == last:
            ch = "D"
        notes = CHORDS[ch]
        put(pd, reed([hz(nn) for nn in notes], 0.06, bar * 1.12, 0.6, 0.9, fc=1300.0), t0)
        if clear(t0):
            put(bs, thump(0.10, hz(ROOT_OF[ch]) * 2), t0)
        tones = [up(nn, 2) for nn in notes]
        for kk in range(4):
            tb_ = t0 + kk * beat
            if b == last and kk > 0:
                continue
            if kk in (0, 2) and clear(tb_):
                put(du, dulcimer(hz(tones[(b + kk // 2) % 3]), 0.045 if kk == 0 else 0.032, 1.6, 0.5), tb_)
            if kk == 3 and t0 >= t_less and clear(tb_):
                put(du, dulcimer(hz(tones[(b + 2) % 3]), 0.028, 1.2, 0.4), tb_ + beat * 0.5)
    # the inflation: a slow, low descending pair of dulcimer notes while the bowls empty
    for j, nm in enumerate(["A4", "F4", "D4", "C4"]):
        tq = W(7, "November") + 0.15 + j * 0.34
        put(du, dulcimer(hz(nm), 0.03, 1.4, 0.6), tq)
    # accents: a steel bowl's ting when the figures land
    hits = [W(3, "six"), W(4, "one"), W(4, "six"), W(5, "one"), W(6, "four", 1), W(7, F.SAY_CPI.split()[0]),
            W(9, F.SAY_TAXFREE.split()[0])]
    for j, tb in enumerate(hits):
        put(fx, ting(0.035, 1318.5 if j % 2 == 0 else 1567.98, seed=j), tb + 0.02)
    put(fx, ting(0.05, 987.77, seed=11), W(8, "minus") + 0.02)
    t_sw0 = W(8, "real") - 0.6
    put(fx, swell(hz("D2"), hz("A2"), 0.03, max(0.4, W(8, "minus") - 0.05 - t_sw0)), t_sw0)
    music = lp(dr + 0.9 * pd + du + bs, 7000.0)
    fx += room(N + pad_, 0.0035, 57)
    music[:len(music) - N] += music[N:]
    fx[:len(fx) - N] += fx[N:]
    music, fx = music[:N], fx[:N]
    st = reverb(music, 2.6, 0.30)
    st += reverb(fx, 1.8, 0.22, 9)
    st *= 0.5 / max(np.abs(st).max(), 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), a year on {t_year:.2f}, "
          f"lesson {t_less:.2f}")


if __name__ == "__main__":
    main()
