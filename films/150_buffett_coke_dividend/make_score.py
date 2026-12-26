"""The film's score and its room, synthesised here (nothing to license): THE PROPAGATION HOUSE AT NIGHT.

Music in G major / E minor at about 88 bpm (a whole number of bars over the film): a soft wooden mallet (marimba-like:
a fundamental, a quiet fourth partial, a short knock), a warm low pad, a soft bass pulse and a brushed low thud.

  the hook (lines 1-2)          pad; a three-note mallet figure on 'Seven'
  the purchase (lines 3-5)      a reversed swell as time runs back; the mallet enters, one note a beat (G | D | Em | C)
  the growth (lines 6-8)        a pulse (bass and thud), the mallet two notes a beat while the seedlings come up;
                                a bright chord on 'seven' (line 7)
  the value (line 9)            the lights come on: an air swell
  the bond (lines 10-11)        darker (Em | C | Am | B), the pulse drops, one low note a bar: it does not grow
  the lesson (lines 12-13)      lifts (C | G | D | G), lighter; the last bar rests on D so the loop falls back into G

Room (in the same file, so the mixer ducks it with the music): a glasshouse at night, the extractor fan's low hum and
air, two soft bursts of the misting line, a few slow drips. What rings past the end wraps to the start, so the Short
loops seamlessly. Timing comes from scene.py (audio/timing.json + words.json), so a new voice re-times it.

  python3 films/150_buffett_coke_dividend/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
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
BPM = 88.0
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


def pad_chord(freqs, dur, amp, seed, fc=560.0):
    """Detuned saw stacks, slow attack and release, dark low-pass: a warm pad."""
    n = int((dur + 1.6) * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    for f in freqs:
        for det in (-0.09, 0.0, 0.09):
            ph = rng.uniform(0, 2 * np.pi)
            vib = 1 + 0.0006 * np.sin(2 * np.pi * 2.9 * t + ph)
            for k in range(1, 7):
                x += np.sin(2 * np.pi * f * (1 + det / 100) * k * t * vib + ph * k) / k ** 1.35
    env = np.minimum(1, t / 0.9) * np.where(t < dur, 1.0, np.exp(-(t - dur) / 0.6))
    return norm(onepole_lp(x * env, fc), amp)


def piano(f, amp, dur=1.6, seed=0, fc=3200.0):
    """A soft wooden mallet (marimba-like): the fundamental, a quiet 4th partial (bar tuning), a 10th, each with its
    own fast decay, and a short knock."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.sin(2 * np.pi * f * t + rng.uniform(0, 6.28)) * np.exp(-t / (dur * 0.42))
    x += 0.22 * np.sin(2 * np.pi * f * 3.99 * t) * np.exp(-t / 0.09)
    x += 0.05 * np.sin(2 * np.pi * f * 9.9 * t) * np.exp(-t / 0.025)
    knock = band(rng.standard_normal(n), 200, 2500) * np.exp(-t / 0.006)
    x = x * np.minimum(1, t / 0.003) + 0.18 * norm(knock, 1.0)
    return norm(onepole_lp(x, fc), amp)


def bass(f, dur, amp):
    """A soft upright bass: sine plus a little of the 2nd, a gentle pluck, short decay."""
    n = int((dur + 0.05) * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t) * np.exp(-t / 0.08)
    env = np.minimum(1, t / 0.008) * np.exp(-t / (dur * 0.5))
    return norm(onepole_lp(x * env, 320.0), amp)


def thud(amp):
    """A brushed low thud: a sine falling 90 -> 46 Hz with a soft brush of noise."""
    n = int(0.4 * SR)
    t = np.arange(n) / SR
    f = 46 + 44 * np.exp(-t / 0.04)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.12) * np.minimum(1, t / 0.003)
    rng = np.random.default_rng(3)
    x += 0.12 * band(rng.standard_normal(n), 2500, 9000) * np.exp(-t / 0.05)
    return norm(x, amp)


def drip(amp, seed):
    """A drop falling into a tray: a short sine chirp up, a tiny splash."""
    m = int(0.12 * SR)
    tt = np.arange(m) / SR
    rng = np.random.default_rng(seed)
    f = 900 + 1400 * (1 - np.exp(-tt / 0.02))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / 0.03)
    x += 0.2 * band(rng.standard_normal(m), 3000, 9000) * np.exp(-tt / 0.01)
    return norm(x * np.minimum(1, tt / 0.001), amp)


def mist(amp, seed, dur=1.6):
    """The misting line: a soft hiss that opens and closes."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = band(rng.standard_normal(n), 2500, 11000) * np.sin(np.pi * t / dur) ** 1.2
    return norm(x, amp)


def rswell(amp, seed, dur=0.7):
    """A reversed swell (time running back): noise and a low tone rising to a cut."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    env = (t / dur) ** 2.5
    x = band(rng.standard_normal(n), 400, 6000) * env + 0.6 * np.sin(2 * np.pi * (110 + 160 * t / dur) * t) * env
    return norm(x, amp)


def swell(amp, seed, dur=2.2):
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = band(rng.standard_normal(n), 3000, 12000) * np.minimum(1, t / 0.05) * np.exp(-t / 0.7)
    return norm(x, amp)


def reverb(x, secs=2.4, mix=0.28, seed=7):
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
    t_buy = L(3) - 0.2                                     # the purchase: the mallet enters
    t_grow = L(6) - 0.2                                    # the growth: a pulse
    t_bond = L(10) - 0.25                                  # the bond: darker
    t_les = L(12) - 0.2                                    # the lesson lifts
    t_thin = L(13) - 0.1                                   # the loop line thins out
    pad = int(5 * SR)
    pd, bs, pl, dr, fx = (np.zeros(N + pad) for _ in range(5))
    starts = [L(i) for i in sorted(doc.seg)]

    def clear(tb):
        """No note, thud or drip right on a line's first word (its consonant must cut through)."""
        return not any(s0 - 0.3 <= tb <= s0 + 0.12 for s0 in starts)

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    seed = 1
    prog = {"G": ["G2", "D3", "G3", "B3"], "D": ["D3", "A3", "D4", "F#4"], "Em": ["E3", "B3", "E4", "G4"],
            "C": ["C3", "G3", "C4", "E4"], "Am": ["A2", "E3", "A3", "C4"], "B": ["B2", "F#3", "B3", "D#4"]}
    arps = {"G": ["G4", "B4", "D5", "B4"], "D": ["F#4", "A4", "D5", "A4"], "Em": ["E4", "G4", "B4", "G4"],
            "C": ["E4", "G4", "C5", "G4"], "Am": ["E4", "A4", "C5", "A4"], "B": ["D#4", "F#4", "B4", "F#4"]}
    roots = {"G": "G1", "D": "D2", "Em": "E2", "C": "C2", "Am": "A1", "B": "B1"}
    main_p = ["G", "D", "Em", "C"]
    dark_p = ["Em", "C", "Am", "B"]
    lift_p = ["C", "G", "D", "G"]
    last = nbars - 1
    for b in range(nbars):
        t0 = b * bar
        mid = t0 + bar * 0.5
        if b == last:
            name = "D"
        elif t_les - 0.3 <= mid < t_thin:
            name = lift_p[b % 4]
        elif t_bond <= mid < t_les - 0.3:
            name = dark_p[b % 4]
        else:
            name = main_p[b % 4]
        dark = t_bond <= mid < t_les - 0.3
        put(pd, pad_chord([hz(n) for n in prog[name]], bar, 0.10 if not dark else 0.115, seed, 430.0 if dark else 600.0),
            t0)
        seed += 1
        for k in range(4):
            tb = t0 + k * beat
            thin = tb >= t_thin
            buy = t_buy <= tb < t_grow
            grow = t_grow <= tb < t_bond
            les = t_les <= tb < t_thin
            if grow and k in (0, 2):
                put(bs, bass(hz(roots[name]), beat * 1.4, 0.2 if k == 0 else 0.14), tb)
            if grow and k in (0, 2) and clear(tb):
                put(dr, thud(0.11 if k == 0 else 0.07), tb)
            if les and k == 0:
                put(bs, bass(hz(roots[name]), beat * 2.2, 0.12), tb)
            if (buy or grow or les) and not thin and clear(tb):
                a = (0.075 if k == 0 else 0.055)
                put(pl, piano(hz(arps[name][k]), a, 1.5, seed * 10 + k), tb)
                if grow and clear(tb + beat / 2):              # the seedlings: two notes a beat
                    put(pl, piano(hz(arps[name][(k + 2) % 4]) * 2, 0.03, 1.0, seed * 10 + k + 5), tb + beat / 2)
            elif dark and k == 0 and clear(tb):
                put(pl, piano(hz(arps[name][0]) / 2, 0.055, 2.2, seed * 10 + k, 1600.0), tb)
    # accents
    for i, nm in enumerate(["D5", "G5", "B5"]):
        put(pl, piano(hz(nm), 0.07 - 0.01 * i, 1.6, 900 + i), W(1, "Seven") + 0.03 + 0.09 * i)
    put(fx, rswell(0.05, 11), L(3) + 0.05 - 0.7 + 0.55)
    for i, nm in enumerate(["G4", "B4", "D5", "G5"]):
        put(pl, piano(hz(nm), 0.06 - 0.006 * i, 1.6, 920 + i), W(7, "seven") - 0.02 + 0.05 * i)
    put(fx, swell(0.04, seed, 2.6), W(9, "worth") - 0.2)
    put(pl, piano(hz("E2"), 0.08, 2.8, 930, 1200.0), W(11, "eighty") - 0.02)
    for i, nm in enumerate(["B4", "D5", "G5"]):
        put(pl, piano(hz(nm), 0.05 - 0.008 * i, 1.6, 940 + i), W(12, "see") + 0.15 + 0.09 * i)
    seed += 1
    # the room: a glasshouse at night (loops)
    rng = np.random.default_rng(78)
    tt = np.arange(N + pad) / SR
    hum = sum(np.sin(2 * np.pi * 50 * kk * tt + kk) / kk ** 1.2 for kk in (1, 2, 3, 4))
    air = band(rng.standard_normal(N + pad), 80, 1600) * (0.93 + 0.07 * np.sin(2 * np.pi * tt / dur * 3))
    fx += norm(hum, 0.0035) + norm(air, 0.016)
    for tp in (dur * 0.27, dur * 0.74):
        put(fx, mist(0.012, int(tp * 10)), tp)
    for k, tk in enumerate((2.6, 9.9, 15.2, 23.8, 31.1, 38.4)):
        if tk < dur - 0.2 and clear(tk):
            put(fx, drip(0.007, 800 + k), tk)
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
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), purchase {t_buy:.2f}, "
          f"growth {t_grow:.2f}, bond {t_bond:.2f}, lesson from {t_les:.2f}")


if __name__ == "__main__":
    main()
