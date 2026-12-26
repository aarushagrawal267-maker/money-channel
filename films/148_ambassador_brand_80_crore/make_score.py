"""The film's score and its room, synthesised here (nothing to license): THE LAST AMBASSADORS UNDER A GARAGE BULB.

Music in D minor at about 92 bpm (a whole number of bars over the film): a tanpura-like drone (plucked open strings,
Pa-Sa-Sa-Sa, ringing with a buzzing bridge), a plucked string voice (Karplus-Strong), a warm low pad, a muted bass, a
soft low drum thud, and, in the fall, a car's hazard-light relay ticking.

  the hook (lines 1-2)        pad and drone; a plucked figure on 'Eighty'; one low string on 'cars'
  the icon (lines 3-4)        strings enter, one note a beat (Dm | Bb | F | C); a bright run after line 4
  protected (line 5)          the figure sticks on one chord (it barely changed)
  the rivals (lines 6-7)      a pulse arrives with them: bass and drum
  the fall (lines 8-9)        everything drops to the drone and a dark pad; the hazard relay ticks; a low string on 'two'
  the name sold (line 10)     a soft lift and a shimmer on 'Peugeot'
  the lesson (lines 11-12)    lifts to Bb | F | C | Dm, lighter
  the loop (line 13)          thins to pad; the last bar rests on A so the loop falls back into D minor

Room (in the same file, so the mixer ducks it with the music): the garage after hours, a tube light's hum and air, two
slow drips, all film long. What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from
scene.py (audio/timing.json + words.json), so a new voice re-times it.

  python3 films/148_ambassador_brand_80_crore/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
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


def pad_chord(freqs, dur, amp, seed, fc=620.0):
    """Detuned saw stacks, slow attack and release, dark low-pass: a warm pad."""
    n = int((dur + 1.6) * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    for f in freqs:
        for det in (-0.1, 0.0, 0.1):
            ph = rng.uniform(0, 2 * np.pi)
            vib = 1 + 0.0007 * np.sin(2 * np.pi * 3.2 * t + ph)
            for k in range(1, 7):
                x += np.sin(2 * np.pi * f * (1 + det / 100) * k * t * vib + ph * k) / k ** 1.3
    env = np.minimum(1, t / 0.8) * np.where(t < dur, 1.0, np.exp(-(t - dur) / 0.6))
    return norm(onepole_lp(x * env, fc), amp)


def string(f, amp, dur=1.6, seed=0, bright=0.6):
    """A plucked string: Karplus-Strong (a noise burst in a delay line, averaged each pass), computed a
    period at a time; a soft low-pass and a short pick transient."""
    n = int(dur * SR)
    period = max(2, int(round(SR / f)))
    rng = np.random.default_rng(seed)
    burst = rng.uniform(-1, 1, period)
    burst = bright * burst + (1 - bright) * np.convolve(burst, np.ones(4) / 4, mode="same")
    out = np.zeros(n + period)
    out[:period] = burst
    decay = 0.996
    i = period
    while i < n:
        j = min(n, i + period)
        prev = out[i - period: j - period]
        prev2 = out[i - period - 1: j - period - 1] if i - period - 1 >= 0 else np.concatenate([[0.0], prev[:-1]])
        out[i:j] = decay * 0.5 * (prev + prev2[:len(prev)])
        i = j
    x = out[:n]
    t = np.arange(n) / SR
    x *= np.minimum(1, t / 0.002) * np.exp(-t / (dur * 0.5))
    return norm(onepole_lp(x, 4200.0), amp)


def bass(f, dur, amp):
    """A muted bass: sine plus a little of the 2nd, quick attack, short decay."""
    n = int((dur + 0.05) * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(4 * np.pi * f * t) * np.exp(-t / 0.06)
    env = np.minimum(1, t / 0.005) * np.exp(-t / (dur * 0.45))
    return norm(onepole_lp(x * env, 360.0), amp)


def thud(amp):
    """A soft low drum thud: a sine falling 100 -> 44 Hz with a little body."""
    n = int(0.4 * SR)
    t = np.arange(n) / SR
    f = 44 + 56 * np.exp(-t / 0.035)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.13) * np.minimum(1, t / 0.002)
    x += 0.2 * np.sin(2 * np.pi * 180 * t) * np.exp(-t / 0.03)
    return norm(x, amp)


def tick(amp, seed):
    """A light metal tick."""
    m = int(0.08 * SR)
    tt = np.arange(m) / SR
    rng = np.random.default_rng(seed)
    x = band(rng.standard_normal(m), 4000, 11000) * np.exp(-tt / 0.015)
    x += 0.4 * np.sin(2 * np.pi * 3150 * tt) * np.exp(-tt / 0.02)
    return norm(x * np.minimum(1, tt / 0.001), amp)


def swell(amp, seed, dur=2.2):
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = band(rng.standard_normal(n), 3000, 12000) * np.minimum(1, t / 0.05) * np.exp(-t / 0.7)
    return norm(x, amp)


def reverb(x, secs=2.2, mix=0.26, seed=7):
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


def tanpura(f, amp, dur=3.0, seed=0):
    """An open tanpura-like string: a long Karplus-Strong pluck with a buzzing bridge (a soft clip that adds upper
    partials, then a gentle band boost around 1-3 kHz)."""
    x = string(f, 1.0, dur, seed, bright=0.35)
    n = len(x)
    t = np.arange(n) / SR
    buzz = np.tanh(3.0 * x) - np.tanh(3.0 * x) * 0.6
    y = x + 0.5 * band(buzz, 900, 3200) * (0.6 + 0.4 * np.exp(-t / 1.2))
    return norm(onepole_lp(y, 5200.0), amp)


def relay(amp, seed, hi=True):
    """A car's hazard relay: a dry plastic click (tick on, a lower tock off)."""
    m = int(0.05 * SR)
    tt = np.arange(m) / SR
    rng = np.random.default_rng(seed)
    x = band(rng.standard_normal(m), 1800 if hi else 1100, 6000 if hi else 3800) * np.exp(-tt / 0.006)
    x += 0.5 * np.sin(2 * np.pi * (2300 if hi else 1500) * tt) * np.exp(-tt / 0.008)
    return norm(x * np.minimum(1, tt / 0.0006), amp)


def drip(amp):
    n = int(0.25 * SR)
    t = np.arange(n) / SR
    f = 900 + 1400 * np.exp(-t / 0.02)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.05) * np.minimum(1, t / 0.001)
    return norm(x, amp)


def main():
    doc = engine.Doc(HERE)
    spec = importlib.util.spec_from_file_location("scene", HERE / "scene.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    m.build_film(doc)
    T = m.Timing(doc)
    L, W = T.L, T.W
    dur = doc.duration
    N = int(round(dur * SR))
    nbars = max(4, int(round(dur / (4 * 60 / BPM))))
    bar = dur / nbars
    beat = bar / 4
    t_icon = L(3) - 0.3                                    # the icon: strings enter
    t_stuck = L(5) - 0.2                                   # protected: the figure sticks
    t_riv = L(6) - 0.2                                     # rivals: a pulse
    t_fall = W(8, "last") - 0.15                           # the fall: everything out, the relay ticks
    t_sold = L(10) - 0.15                                  # the name sold: a soft lift
    t_les = L(11) - 0.2                                    # the lesson lifts
    t_thin = L(13) - 0.1                                   # the loop line thins out
    pad = int(5 * SR)
    pd, bs, pl, dr, fx = (np.zeros(N + pad) for _ in range(5))
    starts = [L(i) for i in sorted(doc.seg)]

    def clear(tb):
        """No string, kick or tick right on a line's first word (its consonant must cut through)."""
        return not any(s0 - 0.3 <= tb <= s0 + 0.12 for s0 in starts)

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    seed = 1
    prog = {"Dm": ["D3", "A3", "D4", "F4"], "Bb": ["Bb2", "F3", "Bb3", "D4"], "F": ["F2", "C3", "F3", "A3"],
            "C": ["C3", "G3", "C4", "E4"], "Gm": ["G2", "D3", "G3", "Bb3"], "A": ["A2", "E3", "A3", "C#4"]}
    arps = {"Dm": ["D5", "F5", "A5", "F5"], "Bb": ["D5", "F5", "Bb5", "F5"], "F": ["C5", "F5", "A5", "F5"],
            "C": ["C5", "E5", "G5", "E5"], "Gm": ["Bb4", "D5", "G5", "D5"], "A": ["C#5", "E5", "A5", "E5"]}
    roots = {"Dm": "D2", "Bb": "Bb1", "F": "F2", "C": "C2", "Gm": "G1", "A": "A1"}
    main_p = ["Dm", "Bb", "F", "C"]
    dark_p = ["Dm", "Gm", "Dm", "A"]
    lift_p = ["Bb", "F", "C", "Dm"]
    last = nbars - 1
    for b in range(nbars):
        t0 = b * bar
        mid = t0 + bar * 0.5
        if b == last:
            name = "A"
        elif t_les - 0.3 <= mid < t_thin:
            name = lift_p[b % 4]
        elif t_fall <= mid < t_les - 0.3:
            name = dark_p[b % 4]
        elif t_stuck <= mid < t_riv:
            name = "Dm"                                    # it barely changed: one chord
        else:
            name = main_p[b % 4]
        dark = t_fall <= mid < t_sold
        put(pd, pad_chord([hz(n) for n in prog[name]], bar, 0.10 if not dark else 0.12, seed, 460.0 if dark else 600.0), t0)
        seed += 1
        for k in range(4):
            tb = t0 + k * beat
            thin = tb >= t_thin
            icon = t_icon <= tb < t_riv
            riv = t_riv <= tb < t_fall
            soft = t_sold <= tb < t_les
            les = t_les <= tb < t_thin
            if riv and k in (0, 2):
                put(bs, bass(hz(roots[name]), beat * 1.4, 0.2 if k == 0 else 0.14), tb)
            if riv and k in (0, 2) and clear(tb):
                put(dr, thud(0.14 if k == 0 else 0.09), tb)
            if les and k == 0:
                put(bs, bass(hz(roots[name]), beat * 2.2, 0.12), tb)
            if (icon or riv or les or soft) and not thin and clear(tb):
                f = hz(arps[name][k])
                a = (0.07 if k == 0 else 0.05) * (0.75 if soft else 1.0)
                if soft and k % 2:
                    continue
                put(pl, string(f, a, 1.4, seed * 10 + k), tb)
            elif dark and k == 0:
                put(pl, string(hz(arps[name][0]) / 2, 0.05, 2.0, seed * 10), tb)
    # the tanpura cycle under it all: Pa (A2) then Sa Sa (D3 D3) then low Sa (D2), one pluck a beat
    cyc = ["A2", "D3", "D3", "D2"]
    nb = int(dur / beat) + 1
    for i in range(nb):
        tb = i * beat
        thin = tb >= t_thin
        put(pd, tanpura(hz(cyc[i % 4]), 0.035 if not thin else 0.025, 3.2, 600 + i % 8), tb + 0.02)
    # the hazard relay in the fall
    t = t_fall
    k = 0
    while t < t_sold - 0.2:
        put(fx, relay(0.05, 700 + k, hi=(k % 2 == 0)), t)
        t += 0.38 if k % 2 == 0 else 0.42
        k += 1
    # accents
    for i, nm in enumerate(["D5", "A5", "D6"]):
        put(pl, string(hz(nm), 0.07 - 0.01 * i, 1.6, 900 + i), W(1, "Eighty") + 0.02 + 0.08 * i)
    put(pl, string(hz("D3"), 0.08, 2.0, 910), W(2, "cars") + 0.05)
    t_run = T.E(4) + 0.05                                  # the bright run after line 4 (not under 'thousand a year')
    for i, nm in enumerate(["A4", "D5", "F5", "A5", "D6"]):
        put(pl, string(hz(nm), 0.06 - 0.007 * i, 1.4, 920 + i), t_run + 0.06 * i)
    put(pl, string(hz("D2"), 0.09, 2.6, 930), W(8, "two") - 0.02)
    put(fx, swell(0.04, seed), W(10, "Peugeot") + 0.15)
    for i, nm in enumerate(["F5", "A5", "D6"]):
        put(pl, string(hz(nm), 0.05 - 0.008 * i, 1.6, 940 + i), W(10, "Peugeot") + 0.2 + 0.08 * i)
    seed += 1
    # the room: the garage after hours, a tube light's hum and air, two slow drips (loops)
    rng = np.random.default_rng(78)
    tt = np.arange(N + pad) / SR
    hum = sum(np.sin(2 * np.pi * 100 * kk * tt + kk) / kk ** 1.2 for kk in (1, 2, 3, 5))
    air = band(rng.standard_normal(N + pad), 70, 1400) * (0.93 + 0.07 * np.sin(2 * np.pi * tt / dur * 2))
    drone = sum(np.sin(2 * np.pi * hz("D2") * kk * tt * (1 + 0.0004 * kk)) / kk ** 1.6 for kk in (1, 2, 3))
    fx += norm(hum, 0.004) + norm(air, 0.016)
    for td in (dur * 0.31, dur * 0.77):
        put(fx, drip(0.012), td)
    pd += norm(onepole_lp(drone, 300.0), 0.028)
    for buf in (pd, bs, pl, dr, fx):                      # loop: what rings past the end wraps to the start
        buf[:len(buf) - N] += buf[N:]
    pd, bs, pl, dr, fx = pd[:N], bs[:N], pl[:N], dr[:N], fx[:N]
    music = pd + bs + pl + dr
    st = reverb(music)
    st += np.stack([fx, fx], 1)
    st *= 0.5 / max(np.abs(st).max(), 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), rivals {t_riv:.2f}, "
          f"fall {t_fall:.2f}, sold {t_sold:.2f}, lesson from {t_les:.2f}")


if __name__ == "__main__":
    main()
