"""The film's score and its room, synthesised here (nothing to license): THE CARD CATALOGUE AFTER HOURS.

Music in F major / D minor at about 84 bpm (a whole number of bars over the film): a felt piano (a soft hammer, a few
slightly stretched partials, a dark low-pass), a warm low pad, a soft upright-bass pulse and a brushed low thud.

  the hook (lines 1-2)          pad; a three-note piano figure on 'Seven'
  the drawers (lines 3-5)       the piano enters, one note a beat (F | C | Dm | Bb); a rising run on 'gap'
  the year (line 6)             a pulse with the stamps: bass and thud
  the catch (lines 7-10)        darker (Dm | Bb | Gm | A), the pulse drops; a low note on 'bottom'
  the lesson (lines 11-12)      lifts (Bb | F | C | F), lighter
  the loop (line 13)            thins to pad; the last bar rests on C so the loop falls back into F

Room (in the same file, so the mixer ducks it with the music): a reading room after hours, the lamp's faint hum, air,
a wall clock's slow tick far away (one every two seconds), a page turned twice. What rings past the end wraps to the
start, so the Short loops seamlessly. Timing comes from scene.py (audio/timing.json + words.json), so a new voice
re-times it.

  python3 films/149_degree_earnings_774/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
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


def piano(f, amp, dur=2.2, seed=0, fc=2400.0):
    """A felt piano note: stretched partials with their own decays, a soft hammer thump, a dark low-pass."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    for k, a in ((1, 1.0), (2, 0.45), (3, 0.22), (4, 0.12), (5, 0.06), (6, 0.03)):
        fk = f * k * (1 + 0.0004 * k * k)
        x += a * np.sin(2 * np.pi * fk * t + rng.uniform(0, 6.28)) * np.exp(-t / (dur * (0.55 / k ** 0.6)))
    thump = band(rng.standard_normal(n), 80, 900) * np.exp(-t / 0.012)
    x = x * np.minimum(1, t / 0.006) + 0.25 * norm(thump, 1.0)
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


def clock(amp, seed):
    """A far wall clock's tick: a small wooden click."""
    m = int(0.06 * SR)
    tt = np.arange(m) / SR
    rng = np.random.default_rng(seed)
    x = band(rng.standard_normal(m), 1500, 5000) * np.exp(-tt / 0.006)
    x += 0.4 * np.sin(2 * np.pi * 1900 * tt) * np.exp(-tt / 0.01)
    return norm(x * np.minimum(1, tt / 0.0008), amp)


def page(amp, seed, dur=0.55):
    """A page turned: a soft rustle of band noise with a flutter."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    flut = 0.6 + 0.4 * np.abs(np.sin(2 * np.pi * 9 * t + rng.uniform(0, 3)))
    x = band(rng.standard_normal(n), 1200, 7000) * flut * np.sin(np.pi * t / dur) ** 1.5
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
    t_draw = L(3) - 0.3                                    # the drawers: the piano enters
    t_year = L(6) - 0.2                                    # the year: a pulse
    t_catch = L(7) - 0.15                                  # the catch: darker
    t_les = L(11) - 0.2                                    # the lesson lifts
    t_thin = L(13) - 0.1                                   # the loop line thins out
    pad = int(5 * SR)
    pd, bs, pl, dr, fx = (np.zeros(N + pad) for _ in range(5))
    starts = [L(i) for i in sorted(doc.seg)]

    def clear(tb):
        """No note, thud or tick right on a line's first word (its consonant must cut through)."""
        return not any(s0 - 0.3 <= tb <= s0 + 0.12 for s0 in starts)

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    seed = 1
    prog = {"F": ["F2", "C3", "F3", "A3"], "C": ["C3", "G3", "C4", "E4"], "Dm": ["D3", "A3", "D4", "F4"],
            "Bb": ["Bb2", "F3", "Bb3", "D4"], "Gm": ["G2", "D3", "G3", "Bb3"], "A": ["A2", "E3", "A3", "C#4"]}
    arps = {"F": ["F4", "A4", "C5", "A4"], "C": ["E4", "G4", "C5", "G4"], "Dm": ["D4", "F4", "A4", "F4"],
            "Bb": ["D4", "F4", "Bb4", "F4"], "Gm": ["D4", "G4", "Bb4", "G4"], "A": ["C#4", "E4", "A4", "E4"]}
    roots = {"F": "F1", "C": "C2", "Dm": "D2", "Bb": "Bb1", "Gm": "G1", "A": "A1"}
    main_p = ["F", "C", "Dm", "Bb"]
    dark_p = ["Dm", "Bb", "Gm", "A"]
    lift_p = ["Bb", "F", "C", "F"]
    last = nbars - 1
    for b in range(nbars):
        t0 = b * bar
        mid = t0 + bar * 0.5
        if b == last:
            name = "C"
        elif t_les - 0.3 <= mid < t_thin:
            name = lift_p[b % 4]
        elif t_catch <= mid < t_les - 0.3:
            name = dark_p[b % 4]
        else:
            name = main_p[b % 4]
        dark = t_catch <= mid < t_les - 0.3
        put(pd, pad_chord([hz(n) for n in prog[name]], bar, 0.10 if not dark else 0.115, seed, 430.0 if dark else 560.0),
            t0)
        seed += 1
        for k in range(4):
            tb = t0 + k * beat
            thin = tb >= t_thin
            draw = t_draw <= tb < t_year
            year = t_year <= tb < t_catch
            les = t_les <= tb < t_thin
            if year and k in (0, 2):
                put(bs, bass(hz(roots[name]), beat * 1.4, 0.2 if k == 0 else 0.14), tb)
            if year and k in (0, 2) and clear(tb):
                put(dr, thud(0.12 if k == 0 else 0.08), tb)
            if les and k == 0:
                put(bs, bass(hz(roots[name]), beat * 2.2, 0.12), tb)
            if (draw or year or les) and not thin and clear(tb):
                a = (0.075 if k == 0 else 0.055)
                put(pl, piano(hz(arps[name][k]), a, 1.8, seed * 10 + k), tb)
            elif dark and k in (0, 2) and clear(tb):
                put(pl, piano(hz(arps[name][k]) / 2, 0.05, 2.4, seed * 10 + k, 1600.0), tb)
    # accents
    for i, nm in enumerate(["C5", "F5", "A5"]):
        put(pl, piano(hz(nm), 0.07 - 0.01 * i, 2.0, 900 + i), W(1, "Seven") + 0.03 + 0.09 * i)
    t_run = W(5, "gap") - 0.05
    for i, nm in enumerate(["F4", "A4", "C5", "F5", "A5"]):
        put(pl, piano(hz(nm), 0.06 - 0.006 * i, 1.6, 920 + i), t_run + 0.07 * i)
    put(fx, swell(0.035, seed), W(5, "gap"))
    put(pl, piano(hz("D2"), 0.08, 2.8, 930, 1200.0), W(8, "bottom") - 0.02)
    for i, nm in enumerate(["A4", "C5", "F5"]):
        put(pl, piano(hz(nm), 0.05 - 0.008 * i, 1.8, 940 + i), W(12, "College") + 0.25 + 0.09 * i)
    seed += 1
    # the room: a reading room after hours (loops)
    rng = np.random.default_rng(78)
    tt = np.arange(N + pad) / SR
    hum = sum(np.sin(2 * np.pi * 60 * kk * tt + kk) / kk ** 1.3 for kk in (1, 2, 3))
    air = band(rng.standard_normal(N + pad), 60, 1200) * (0.94 + 0.06 * np.sin(2 * np.pi * tt / dur * 2))
    fx += norm(hum, 0.003) + norm(air, 0.014)
    tk = 1.0
    k = 0
    while tk < dur - 0.05:
        if clear(tk):
            put(fx, clock(0.006, 800 + k % 4), tk)
        tk += 2.0
        k += 1
    for tp in (dur * 0.38, dur * 0.81):
        put(fx, page(0.01, int(tp * 10)), tp)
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
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), drawers {t_draw:.2f}, "
          f"year {t_year:.2f}, catch {t_catch:.2f}, lesson from {t_les:.2f}")


if __name__ == "__main__":
    main()
