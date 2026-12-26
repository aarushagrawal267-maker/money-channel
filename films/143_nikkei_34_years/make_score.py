"""The film's score and its room, synthesised here (nothing to license): an alcove at night, a hanging scroll.

Music in D on the in-scale (D Eb G A Bb), about 84 bpm (a whole number of bars over the film): a plucked koto-like
string (additive, a bright attack that bends down a hair), a soft low drum (a taiko-like thump), a held sho-like
cluster, a breathy bamboo-flute tone, a struck bowl (rin) and a quiet low drone.

  the hook (line 1)          a koto motif over the drone and a slow drum on 1 and 3
  the bubble (lines 2-3)     the sho cluster shimmers in, the koto arpeggio climbs; the bowl rings on the record
  'bursts' (line 4)          a drum hit, then everything stops but the drone; a koto run falls with the line to the low
  the climb back (line 5)    one koto note a beat (a slow heartbeat), the flute holds, the bowl rings on 'twenty-four'
  34 years (line 6)          drone and a low bowl, nearly silent
  the price (lines 7-9)      the pulse returns: drum, woodblock on 2 and 4, a tense koto ostinato leaning on Eb
  the lesson (lines 10-12)   the motif again, answered; the last bar rests on A so the loop falls back into D

Room (in the same file, so the mixer ducks it with the music): night air and the paper lantern's faint flicker. What
rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py (audio/timing.json +
words.json), so a new voice re-times it.

  python3 films/143_nikkei_34_years/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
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


def onepole_lp(x, fc):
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


def koto(f, amp, dur=1.8, seed=0):
    """A plucked silk-and-wood string: harmonics shaped by the pluck point, the high ones dying first; the pitch starts
    a hair sharp and settles (the bridge), a short noise click."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    bend = 1 + 0.006 * np.exp(-t / 0.04)
    ph = np.cumsum(f * bend) / SR
    x = np.zeros(n)
    for k in range(1, 11):
        a = abs(np.sin(np.pi * k * 0.22)) / k ** 1.05
        x += a * np.sin(2 * np.pi * k * ph) * np.exp(-t / (1.3 / k ** 0.85))
    rng = np.random.default_rng(seed)
    x += 0.25 * band(rng.standard_normal(n), 1500, 6000) * np.exp(-t / 0.006)
    return norm(x * np.minimum(1, t / 0.002), amp)


def drum(amp, seed, low=1.0):
    """A soft taiko-like thump: a falling low sine and a dark burst of skin noise."""
    n = int(0.9 * SR)
    t = np.arange(n) / SR
    f = (52 + 70 * np.exp(-t / 0.05)) * low
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.32)
    rng = np.random.default_rng(seed)
    x += 0.35 * onepole_lp(rng.standard_normal(n), 400.0) * np.exp(-t / 0.05)
    return norm(x * np.minimum(1, t / 0.002), amp)


def block(amp, seed):
    """A woodblock (hyoshigi-like) click: a short hollow knock."""
    n = int(0.12 * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * 1180 * t) * np.exp(-t / 0.018) + 0.5 * np.sin(2 * np.pi * 2650 * t) * np.exp(-t / 0.008)
    rng = np.random.default_rng(seed)
    x += 0.3 * band(rng.standard_normal(n), 2000, 8000) * np.exp(-t / 0.003)
    return norm(x, amp)


def rin(f, amp, dur=4.0):
    """A struck bowl: inharmonic partials with long decays and a slow beat between two close copies."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for k, a, d in ((1.0, 1.0, 2.6), (2.71, 0.5, 1.6), (5.15, 0.25, 0.8), (8.43, 0.12, 0.4)):
        x += a * (np.sin(2 * np.pi * f * k * t) + 0.7 * np.sin(2 * np.pi * f * k * 1.0025 * t)) * np.exp(-t / d)
    return norm(x * np.minimum(1, t / 0.001), amp)


def sho(freqs, dur, amp, seed):
    """A held reed cluster: each tone a few soft harmonics with its own slow swell; long attack and release."""
    n = int((dur + 1.5) * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    for f in freqs:
        sw = 0.75 + 0.25 * np.sin(2 * np.pi * rng.uniform(0.2, 0.5) * t + rng.uniform(0, 6.3))
        for k, a in ((1, 1.0), (2, 0.35), (3, 0.15), (5, 0.05)):
            x += a * sw * np.sin(2 * np.pi * f * k * t + rng.uniform(0, 6.3))
    env = np.minimum(1, t / 0.9) * np.where(t < dur, 1.0, np.exp(-(t - dur) / 0.6))
    return norm(onepole_lp(x * env, 3500.0), amp)


def flute(f, dur, amp, seed):
    """A breathy bamboo flute: a sine with a slow vibrato that comes in late, and band-passed breath."""
    n = int((dur + 0.6) * SR)
    t = np.arange(n) / SR
    vib = 1 + 0.004 * np.clip((t - 0.4) / 0.6, 0, 1) * np.sin(2 * np.pi * 5.2 * t)
    ph = np.cumsum(f * vib) / SR
    rng = np.random.default_rng(seed)
    breath = band(rng.standard_normal(n), f * 0.8, f * 4.0)
    x = np.sin(2 * np.pi * ph) + 0.18 * np.sin(4 * np.pi * ph) + 0.22 * breath / max(1e-9, np.abs(breath).max())
    env = np.minimum(1, t / 0.25) * np.where(t < dur, 1.0, np.exp(-(t - dur) / 0.25))
    return norm(x * env, amp)


def drone(f, dur, amp):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) + 0.4 * np.sin(4 * np.pi * f * t + 0.5) + 0.12 * np.sin(6 * np.pi * f * t + 1.0)
    env = np.minimum(1, t / 0.5) * np.minimum(1, (dur - t) / 0.5)
    return norm(x * np.clip(env, 0, 1), amp)


def reverb(x, secs=2.4, mix=0.24, seed=7):
    rng = np.random.default_rng(seed)
    n = int(secs * SR)
    t = np.arange(n) / SR
    outs = []
    for ch in range(2):
        ir = rng.standard_normal(n) * np.exp(-t * 6.9 / secs)
        k = np.exp(-np.arange(32) / 7.0)
        ir = np.convolve(ir, k / k.sum(), mode="same")
        ir[: int(0.025 * SR)] = 0
        ir /= np.sqrt((ir ** 2).sum())
        m = len(x) + n - 1
        nfft = 1 << (m - 1).bit_length()
        wet = np.fft.irfft(np.fft.rfft(x, nfft) * np.fft.rfft(ir, nfft), nfft)
        full = wet[: len(x)].copy()           # the reverb tail past the end wraps to the start (the Short loops)
        tail = wet[len(x): m]
        full[: len(tail)] += tail
        outs.append((1 - mix) * x + mix * full * 2.0)
    return np.stack(outs, 1)


def main():
    doc = engine.Doc(HERE)
    spec = importlib.util.spec_from_file_location("scene", HERE / "scene.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    m.build_film(doc)
    T = m.Timing(doc)
    L, W, E = T.L, T.W, T.E
    dur = doc.duration
    N = int(round(dur * SR))
    nbars = max(4, int(round(dur / (4 * 60 / BPM))))
    bar = dur / nbars
    beat = bar / 4
    t_34 = W(1, "Thirty")
    t_bub, t_rec, t_39 = W(2, "bubble"), W(3, "record"), W(3, "thirty-nine")
    t_burst, t_80 = W(4, "bursts"), W(4, "eighty")
    t_2024 = W(5, "twenty-four")
    t_y34 = W(6, "Thirty")
    t_price0, t_price1 = L(7) - 0.3, L(10) - 0.2
    t_quiet0, t_quiet1 = t_burst + 0.05, L(7) - 0.3              # the fall, the climb back, 34 years: no pulse
    t_60, t_16, t_peak = W(8, "sixty"), W(9, "sixteen"), W(12, "peak")
    pad = int(5 * SR)
    kt, dr, sh, fl, bw, dn, fx = (np.zeros(N + pad) for _ in range(7))

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    motif = ["D4", "A4", "Bb4", "A4", "G4", "Eb4", "D4", "A3"]          # the hook's motif (eighths over two beats x2)
    tense = ["D4", "Eb4", "G4", "Eb4"]                                   # the price
    last = nbars - 1
    seed = 1
    # the drone, all film long (D2 + A2), quieter in the fall
    put(dn, drone(hz("D2"), dur + 2, 0.05), 0.0)
    put(dn, drone(hz("A2"), dur + 2, 0.025), 0.0)
    for b in range(nbars):
        t0 = b * bar
        mid = t0 + bar * 0.5
        quiet = t_quiet0 <= mid < t_quiet1
        price = t_price0 <= mid < t_price1
        for k in range(4):
            tb = t0 + k * beat
            if quiet:
                continue
            if k in (0, 2):
                put(dr, drum(0.16 if k == 0 else 0.11, seed + k), tb)
            if price and k in (1, 3):
                put(dr, block(0.05, seed + 10 + k), tb)
        if quiet:
            continue
        if price:
            for r in range(2):
                for j, nt in enumerate(tense):
                    put(kt, koto(hz(nt), 0.075, seed=seed + j), t0 + (r * 4 + j) * beat / 2)
        elif b == last:
            for j, nt in enumerate(["A3", "D4", "Eb4", "A4"]):                  # rest on A: falls back into D
                put(kt, koto(hz(nt), 0.08, seed=seed + j), t0 + j * beat)
        else:
            for j, nt in enumerate(motif):
                if t0 + j * beat / 2 >= t_burst - 0.1 and t0 < t_burst:
                    break
                put(kt, koto(hz(nt), 0.085 if j % 4 == 0 else 0.065, seed=seed + j), t0 + j * beat / 2)
            put(kt, koto(hz("D5"), 0.04, seed=seed + 20), t0 + 3 * beat)      # the answer
        seed += 1
    # the bubble: a sho cluster and a climbing arpeggio, from 'bubble' to 'bursts'
    put(sh, sho([hz(n) for n in ("A4", "Bb4", "D5", "Eb5", "G5")], t_burst - t_bub, 0.06, 3), t_bub - 0.4)
    arp = ["D5", "Eb5", "G5", "A5", "Bb5", "D6"]
    k = 0
    tt = t_bub
    while tt < t_burst - 0.2:
        put(kt, koto(hz(arp[k % len(arp)]), 0.035, dur=1.0, seed=50 + k), tt)
        tt += beat / 2
        k += 1
    put(bw, rin(hz("A5"), 0.07), t_rec - 0.02)
    put(bw, rin(hz("D6"), 0.05), t_39 - 0.02)
    # 'bursts': a big drum, then a falling koto run to the low
    put(dr, drum(0.3, 99, low=0.8), t_burst - 0.02)
    fall = ["Bb5", "A5", "G5", "Eb5", "D5", "Bb4", "A4", "G4", "Eb4", "D4", "Bb3", "A3", "G3", "Eb3", "D3"]
    span = (t_80 - 0.1) - (t_burst + 0.15)
    for i, nt in enumerate(fall):
        put(kt, koto(hz(nt), 0.05, dur=1.2, seed=70 + i), t_burst + 0.15 + span * (i / (len(fall) - 1)) ** 0.85)
    put(dr, drum(0.22, 98, low=0.7), t_80 - 0.02)
    # the climb back: one note a beat, a held flute, the bowl on 'twenty-four'
    climb = ["D3", "D3", "Eb3", "D3", "G3", "A3", "Bb3", "A3", "D4", "Eb4", "G4", "A4"]
    t = L(5) - 0.1
    i = 0
    while t < t_2024 - 0.15 and i < len(climb):
        put(kt, koto(hz(climb[i]), 0.045 + 0.003 * i, dur=1.4, seed=90 + i), t)
        t += (t_2024 - 0.1 - (L(5) - 0.1)) / len(climb)
        i += 1
    put(fl, flute(hz("A4"), max(0.5, t_2024 - L(5) - 0.4), 0.05, 5), L(5) + 0.2)
    put(fl, flute(hz("D5"), 1.4, 0.055, 6), t_2024 - 0.05)
    put(bw, rin(hz("D5"), 0.09), t_2024 - 0.02)
    put(bw, rin(hz("D4"), 0.07, dur=5.0), t_y34 - 0.02)
    put(bw, rin(hz("A4"), 0.045), t_60 - 0.02)
    put(bw, rin(hz("Eb5"), 0.04), t_16 - 0.02)
    put(dr, drum(0.2, 97, low=0.75), t_peak - 0.03)
    put(bw, rin(hz("A5"), 0.05), t_34 - 0.02)
    # the room: night air, the lantern's faint flicker (loops)
    rng = np.random.default_rng(77)
    tt = np.arange(N + pad) / SR
    air = band(rng.standard_normal(N + pad), 150, 2400) * (0.9 + 0.1 * np.sin(2 * np.pi * tt / dur * 3))
    flick = band(rng.standard_normal(N + pad), 300, 900) * (0.5 + 0.5 * np.sin(2 * np.pi * tt / dur * 7) ** 2)
    fx += norm(air, 0.012) + norm(flick, 0.003)
    bufs = [kt, dr, sh, fl, bw, dn, fx]
    for buf in bufs:                                  # loop: what rings past the end wraps to the start
        buf[:len(buf) - N] += buf[N:]
    kt, dr, sh, fl, bw, dn, fx = (b_[:N] for b_ in bufs)
    music = kt + dr + sh + fl + bw + dn
    st = reverb(music)
    st += np.stack([fx, fx], 1)
    st *= 0.5 / max(np.abs(st).max(), 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), quiet {t_quiet0:.2f}-"
          f"{t_quiet1:.2f}, price {t_price0:.2f}-{t_price1:.2f}")


if __name__ == "__main__":
    main()
