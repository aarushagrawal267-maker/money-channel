"""The film's score and its room, synthesised here (nothing to license): THE MARIGOLD STALL AT NIGHT.

Music on D (Sa = D3) at about 84 bpm (a whole number of bars over the film): a tanpura drone (Pa-Sa-Sa-Sa plucks with
a buzzing jawari tone), a santoor-like hammered dulcimer (three detuned strings a note, a hammer tick), a soft tabla
pulse (a low bayan "dha" that bends down, a ringing dayan "na" tuned to Sa) and a small brass bell for the milestone.
The bright scale is Bhupali (D E F# A B); the 2008 fall and the slip since borrow the darker F and Bb.

  the hook (lines 1-2)          drone; a four-note santoor figure on 'eighty'
  time runs back (line 3)       a reversed swell; one low santoor note a bar
  2008 (line 4)                 dark notes (F, Bb), a low thud on 'lost'
  the climb (lines 5-6)         the tabla pulse enters, santoor arpeggios climb; the bell on 'eighty', a chord on 'Eight'
  since (line 7)                the pulse drops; a falling figure
  the catch (lines 8-10)        a soft dayan-only pulse; a bright triad on 'three', a rising shimmer on 'renews'
  the lesson (lines 11-12)      lifts and thins; the last bar rests on Sa so the loop falls back into the hook

Room (in the same file, so the mixer ducks it with the music): a market lane at night, a ceiling fan's slow hum, a hush
of air and far traffic, a few crickets. What rings past the end wraps to the start, so the Short loops seamlessly.
Timing comes from scene.py (audio/timing.json + words.json), so a new voice re-times it.

  python3 films/151_sensex_100_to_80000/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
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


def tanpura(f, amp, dur=3.2, seed=0):
    """One tanpura pluck: many harmonics, the upper ones swelling and beating (the jawari buzz), a long decay."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    for k in range(1, 18):
        ph = rng.uniform(0, 2 * np.pi)
        a = 1 / k ** 0.9
        sw = 1 - np.exp(-t / (0.08 + 0.05 * k))                   # the buzz blooms into the upper partials
        beat = 1 + 0.25 * np.sin(2 * np.pi * (0.6 + 0.13 * k) * t + ph)
        x += a * np.sin(2 * np.pi * f * k * t * (1 + 0.0004 * k) + ph) * (sw if k > 3 else 1.0) * beat
    env = np.minimum(1, t / 0.01) * np.exp(-t / (dur * 0.45))
    return norm(onepole_lp(x * env, 2600.0), amp)


def santoor(f, amp, dur=1.6, seed=0, fc=5200.0):
    """A hammered dulcimer note: three slightly detuned strings, bright partials with fast decays, a hammer tick."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    for det in (-0.12, 0.0, 0.13):
        ff = f * (1 + det / 100)
        ph = rng.uniform(0, 6.28)
        x += np.sin(2 * np.pi * ff * t + ph) * np.exp(-t / (dur * 0.38))
        x += 0.35 * np.sin(2 * np.pi * ff * 2.0 * t + ph) * np.exp(-t / (dur * 0.16))
        x += 0.12 * np.sin(2 * np.pi * ff * 3.01 * t) * np.exp(-t / 0.08)
    tick = band(rng.standard_normal(n), 1500, 7000) * np.exp(-t / 0.004)
    x = x * np.minimum(1, t / 0.002) + 0.25 * norm(tick, 3.0)
    return norm(onepole_lp(x, fc), amp)


def dha(amp, seed=0):
    """The bayan: a low membrane that bends down, a soft slap."""
    n = int(0.5 * SR)
    t = np.arange(n) / SR
    f = 70 + 50 * np.exp(-t / 0.06)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.18) * np.minimum(1, t / 0.004)
    rng = np.random.default_rng(seed)
    x += 0.15 * band(rng.standard_normal(n), 300, 2500) * np.exp(-t / 0.02)
    return norm(x, amp)


def na(f, amp, seed=0):
    """The dayan: a ringing tuned stroke (fundamental and its 2nd and 3rd), a sharp edge."""
    n = int(0.7 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.22) + 0.5 * np.sin(2 * np.pi * f * 2 * t) * np.exp(-t / 0.12)
    x += 0.3 * np.sin(2 * np.pi * f * 3 * t) * np.exp(-t / 0.06)
    x += 0.2 * band(rng.standard_normal(n), 2000, 8000) * np.exp(-t / 0.006)
    return norm(x * np.minimum(1, t / 0.002), amp)


def bell(f, amp, dur=3.0, seed=0):
    """A small brass bell: inharmonic partials, a slow shimmer."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for r, a, d in ((1.0, 1.0, 1.2), (2.76, 0.5, 0.7), (5.40, 0.25, 0.4), (8.93, 0.12, 0.25), (1.5, 0.2, 0.9)):
        x += a * np.sin(2 * np.pi * f * r * t) * np.exp(-t / d) * (1 + 0.1 * np.sin(2 * np.pi * 4.5 * t))
    return norm(x * np.minimum(1, t / 0.001), amp)


def thud(amp):
    n = int(0.45 * SR)
    t = np.arange(n) / SR
    f = 44 + 40 * np.exp(-t / 0.05)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.14) * np.minimum(1, t / 0.003)
    return norm(x, amp)


def rswell(amp, seed, dur=0.8):
    """A reversed swell (time running back): noise and a tone rising to a cut."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    env = (t / dur) ** 2.5
    x = band(rng.standard_normal(n), 400, 6000) * env + 0.6 * np.sin(2 * np.pi * (150 + 220 * t / dur) * t) * env
    return norm(x, amp)


def shimmer(amp, seed, dur=1.4):
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = band(rng.standard_normal(n), 4000, 12000) * np.sin(np.pi * t / dur) ** 2
    return norm(x, amp)


def cricket(amp, seed):
    """A short cricket chirp: three pulses of a ~4.6 kHz tone."""
    n = int(0.3 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    f = 4500 + rng.uniform(-200, 200)
    gate = np.zeros(n)
    for k in range(3):
        a, b = int((0.02 + k * 0.07) * SR), int((0.06 + k * 0.07) * SR)
        gate[a:b] = np.sin(np.linspace(0, np.pi, b - a))
    return norm(np.sin(2 * np.pi * f * t) * gate, amp)


def reverb(x, secs=2.6, mix=0.3, seed=7):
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
    t_back = L(3) - 0.2                                    # time runs back: sparse
    t_dark = L(4) - 0.2                                    # 2008: dark notes
    t_climb = L(5) - 0.25                                  # the climb: the pulse
    t_since = L(7) - 0.2                                   # since: the pulse drops
    t_catch = L(8) - 0.2                                   # the catch: a soft pulse
    t_les = L(11) - 0.2                                    # the lesson lifts
    t_thin = L(12) - 0.1
    pad = int(5 * SR)
    dr, sa, tb, fx = (np.zeros(N + pad) for _ in range(4))
    starts = [L(i) for i in sorted(doc.seg)]

    def clear(tb_):
        """No note or stroke right on a line's first word (its consonant must cut through)."""
        return not any(s0 - 0.3 <= tb_ <= s0 + 0.12 for s0 in starts)

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    # the drone: a tanpura cycle (Pa Sa Sa Sa-low) through the whole film, one pluck a beat
    cyc = ["A2", "D3", "D3", "D2"]
    for b in range(nbars * 4):
        tb_ = b * beat
        put(dr, tanpura(hz(cyc[b % 4]), 0.10 if b % 4 != 3 else 0.12, 3.4, 300 + b), tb_)
    bright = ["D4", "E4", "F#4", "A4", "B4", "D5", "E5", "F#5", "A5"]
    dark = ["D4", "Eb4", "F4", "A4", "Bb4", "D5"]
    seed = 1
    last = nbars - 1
    for b in range(nbars):
        t0 = b * bar
        for k in range(4):
            tq = t0 + k * beat
            seed += 1
            if b == last:
                if k == 0 and clear(tq):
                    put(sa, santoor(hz("D4"), 0.05, 2.2, seed), tq)
                continue
            if tq < t_back:                                  # the hook: a sparse figure, one note on beats 1 and 3
                if k in (0, 2) and clear(tq):
                    put(sa, santoor(hz(bright[(b * 2 + k // 2) % 5]), 0.04, 1.8, seed), tq)
            elif tq < t_dark:                                # time runs back: one low note a bar
                if k == 0 and clear(tq):
                    put(sa, santoor(hz("D3"), 0.045, 2.4, seed, 2600.0), tq)
            elif tq < t_climb:                               # 2008: dark
                if k in (0, 2) and clear(tq):
                    put(sa, santoor(hz(dark[(b + k) % 6]) / 2, 0.05, 2.0, seed, 3000.0), tq)
            elif tq < t_since:                               # the climb: the tabla pulse, arpeggios rising
                if k in (0, 2) and clear(tq):
                    put(tb, dha(0.10 if k == 0 else 0.07, seed), tq)
                if k in (1, 3) and clear(tq):
                    put(tb, na(hz("D4"), 0.05, seed), tq)
                if clear(tq + beat / 2):
                    put(tb, na(hz("D4"), 0.025, seed + 7), tq + beat / 2)
                i0 = ((b * 4 + k) * 2) % 7
                if clear(tq):
                    put(sa, santoor(hz(bright[i0]), 0.045, 1.5, seed), tq)
                if clear(tq + beat / 2):
                    put(sa, santoor(hz(bright[(i0 + 2) % 9]), 0.03, 1.2, seed + 3), tq + beat / 2)
            elif tq < t_catch:                               # since: no pulse; a falling figure
                fall = ["A4", "F4", "E4", "D4"]
                if clear(tq):
                    put(sa, santoor(hz(fall[k]), 0.045, 1.8, seed, 3800.0), tq)
            elif tq < t_les:                                 # the catch: a soft dayan-only pulse
                if k in (0, 2) and clear(tq):
                    put(tb, na(hz("D4"), 0.04 if k == 0 else 0.03, seed), tq)
                if k in (0, 2) and clear(tq):
                    put(sa, santoor(hz(bright[(b + k) % 5 + 2]), 0.04, 1.6, seed), tq)
            elif tq < t_thin:                                # the lesson: lifts
                if k == 0 and clear(tq):
                    put(tb, dha(0.06, seed), tq)
                if clear(tq):
                    put(sa, santoor(hz(bright[(b * 4 + k) % 6 + 1]), 0.04, 1.6, seed), tq)
            else:                                            # thins to the loop
                if k == 0 and clear(tq):
                    put(sa, santoor(hz("A4"), 0.035, 1.8, seed), tq)
    # accents
    for i, nm in enumerate(["D5", "E5", "F#5", "A5"]):
        put(sa, santoor(hz(nm), 0.05 - 0.006 * i, 1.6, 900 + i), W(1, "eighty") + 0.03 + 0.08 * i)
    put(fx, rswell(0.05, 11), L(3) - 0.15 - 0.8 + 0.6)
    put(fx, thud(0.09), W(4, "lost") - 0.02)
    put(sa, santoor(hz("Bb3"), 0.05, 2.4, 905, 2600.0), W(4, "half") - 0.02)
    put(fx, bell(hz("A5"), 0.06, 3.2, 910), W(5, "eighty") - 0.02)
    for i, nm in enumerate(["D4", "F#4", "A4", "D5"]):
        put(sa, santoor(hz(nm), 0.05 - 0.005 * i, 2.0, 920 + i), W(6, "Eight") + 0.0 + 0.04 * i)
    for i, nm in enumerate(["F#5", "A5", "D6"]):
        put(sa, santoor(hz(nm), 0.045 - 0.008 * i, 1.6, 940 + i), W(9, "three") + 0.02 + 0.07 * i)
    put(fx, shimmer(0.03, 950, 1.6), W(10, "renews") - 0.3)
    for i, nm in enumerate(["A4", "D5", "E5", "F#5"]):
        put(sa, santoor(hz(nm), 0.04 - 0.005 * i, 1.6, 960 + i), W(11, "beats") + 0.15 + 0.09 * i)
    # the room: a market lane at night (loops)
    rng = np.random.default_rng(78)
    tt = np.arange(N + pad) / SR
    hum = sum(np.sin(2 * np.pi * 50 * kk * tt + kk) / kk ** 1.3 for kk in (1, 2, 3))
    fan = 0.6 + 0.4 * np.sin(2 * np.pi * tt * 1.9) ** 2
    air = band(rng.standard_normal(N + pad), 60, 1200) * (0.93 + 0.07 * np.sin(2 * np.pi * tt / dur * 3))
    fx += norm(hum * fan, 0.003) + norm(air, 0.014)
    for k, tk in enumerate((1.3, 4.8, 9.1, 13.9, 18.6, 24.2, 29.7, 34.4, 38.0)):
        if tk < dur - 0.4 and clear(tk):
            put(fx, cricket(0.004, 800 + k), tk)
            put(fx, cricket(0.003, 820 + k), tk + 0.35)
    for buf in (dr, sa, tb, fx):                          # loop: what rings past the end wraps to the start
        buf[:len(buf) - N] += buf[N:]
    dr, sa, tb, fx = dr[:N], sa[:N], tb[:N], fx[:N]
    music = 0.55 * dr + sa + tb
    st = reverb(music)
    st += np.stack([fx, fx], 1)
    st *= 0.5 / max(np.abs(st).max(), 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), climb {t_climb:.2f}, "
          f"catch {t_catch:.2f}, lesson from {t_les:.2f}")


if __name__ == "__main__":
    main()
