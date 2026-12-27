"""The film's score and its room, synthesised here (nothing to license): THE POOL AFTER CLOSING.

Music in A minor turning to C major for the lesson, at about 90 bpm (a whole number of bars over the film): a warm
electric-piano pad (two-operator FM, slow tremolo), a muted kalimba pluck for the figures, a soft sub-bass pulse with
a felt click, a glass bell for the lit tiles and the lane rope, and a low "bloop" for things that go under.
Everything the water covers is heard through a low-pass that closes on 'underwater' (the sink in line 6).

  the hook (lines 1-2)          pad (Am - F); a kalimba figure; a glass chime as the red tiles light on 'Twenty'
  the trap (lines 3-6)          the pulse enters, darker chords (Dm - Am - E); a bloop and a closing filter on the sink
  the cost (lines 7-9)          the pulse goes on, the figure climbs; 72 quick glass notes as the floats light
  the lesson (lines 10-12)      C - G - F - C, the pulse thins; the last bar rests so the loop falls into the hook

Room (in the same file, so the mixer ducks it with the music): an indoor pool after closing: the filtration pump's
hum, water lapping in the gutter, a few drips that ring in the hall. What rings past the end wraps to the start, so
the Short loops seamlessly. Timing comes from scene.py (audio/timing.json + words.json), so a new voice re-times it.

  python3 films/152_negative_equity_car_loan/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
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
BPM = 90.0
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


def epiano(freqs, amp, dur, seed=0):
    """A soft electric-piano chord: per note a two-operator FM tone (the bell of the tine fading fast), tremolo."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    for f in freqs:
        ph = rng.uniform(0, 6.28)
        idx = 1.6 * np.exp(-t / 0.35) + 0.25
        x += np.sin(2 * np.pi * f * t + idx * np.sin(2 * np.pi * f * 1.0 * t + ph))
        x += 0.25 * np.sin(2 * np.pi * f * 4.0 * t) * np.exp(-t / 0.06)
    env = np.minimum(1, t / 0.02) * np.exp(-t / (dur * 0.55)) * (1 + 0.12 * np.sin(2 * np.pi * 4.2 * t))
    rel = np.minimum(1, (dur - t) / 0.25)
    return norm(lp(x * env * rel, 3200.0), amp)


def kalimba(f, amp, dur=1.2, seed=0, fc=6000.0):
    """A muted kalimba pluck: fundamental, an inharmonic tine partial, a short wooden knock."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / (dur * 0.3))
    x += 0.3 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t / 0.05)
    x += 0.15 * band(rng.standard_normal(n), 300, 2500) * np.exp(-t / 0.006)
    return norm(lp(x * np.minimum(1, t / 0.0015), fc), amp)


def sub(f, amp, seed=0):
    """The pulse: a short sub-bass note and a felt click."""
    n = int(0.45 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.16) * np.minimum(1, t / 0.006)
    x += 0.12 * band(rng.standard_normal(n), 1500, 6000) * np.exp(-t / 0.004)
    return norm(x, amp)


def glass(f, amp, dur=1.6, seed=0):
    """A glass chime: a sine with a 2.76x partial, a slow shimmer."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / (dur * 0.35))
    x += 0.35 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t / (dur * 0.15))
    return norm(x * np.minimum(1, t / 0.001) * (1 + 0.08 * np.sin(2 * np.pi * 5 * t)), amp)


def bloop(amp, f0=300.0, f1=70.0, dur=0.6):
    """Something going under: a falling sine with a bubble wobble."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = f1 + (f0 - f1) * np.exp(-t / 0.12)
    x = np.sin(2 * np.pi * np.cumsum(f * (1 + 0.04 * np.sin(2 * np.pi * 18 * t))) / SR)
    return norm(x * np.exp(-t / 0.25) * np.minimum(1, t / 0.004), amp)


def drip(amp, seed):
    """A drip in a tiled hall: a fast rising blip."""
    n = int(0.25 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    f0 = rng.uniform(900, 1500)
    f = f0 * (1 + 1.2 * (1 - np.exp(-t / 0.01)))
    return norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.03), amp)


def reverb(x, secs=3.0, mix=0.32, seed=7):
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


CHORDS = {"Am": ["A3", "C4", "E4"], "F": ["F3", "A3", "C4"], "Dm": ["D3", "F3", "A3"], "E": ["E3", "G#3", "B3"],
          "C": ["C4", "E4", "G4"], "G": ["G3", "B3", "D4"]}
ROOT_OF = {"Am": "A1", "F": "F1", "Dm": "D2", "E": "E1", "C": "C2", "G": "G1"}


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
    t_trap = L(3) - 0.2
    t_cost = L(7) - 0.2
    t_les = L(10) - 0.2
    t_thin = L(12) - 0.1
    t_sink = W(6, "underwater") - 0.08
    pad = int(5 * SR)
    ep, ka, pu, fx = (np.zeros(N + pad) for _ in range(4))
    starts = [L(i) for i in sorted(doc.seg)]

    def clear(tb_):
        """No note or stroke right on a line's first word (its consonant must cut through)."""
        return not any(s0 - 0.3 <= tb_ <= s0 + 0.12 for s0 in starts)

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    seed = 1
    last = nbars - 1
    for b in range(nbars):
        t0 = b * bar
        if t0 < t_trap:
            ch = ["Am", "F"][b % 2]
        elif t0 < t_cost:
            ch = ["Dm", "Am", "E", "Am"][b % 4]
        elif t0 < t_les:
            ch = ["F", "G", "Am", "E"][b % 4]
        else:
            ch = ["C", "G", "F", "C"][b % 4]
        if b == last:
            ch = "Am"
        put(ep, epiano([hz(n) for n in CHORDS[ch]], 0.07 if b != last else 0.05, bar * 1.05, 400 + b), t0)
        for k in range(4):
            tq = t0 + k * beat
            seed += 1
            if b == last:
                continue
            notes = CHORDS[ch] + [n[:-1] + str(int(n[-1]) + 1) for n in CHORDS[ch]]
            if tq < t_trap:                                       # the hook: a sparse kalimba figure
                if k in (0, 2) and clear(tq):
                    put(ka, kalimba(hz(notes[(b + k) % 6]) * 2, 0.035, 1.2, seed), tq)
            elif tq < t_cost:                                     # the trap: the pulse
                if clear(tq):
                    put(pu, sub(hz(ROOT_OF[ch]), 0.11 if k in (0, 2) else 0.06, seed), tq)
                if k in (1, 3) and clear(tq + beat / 2):
                    put(ka, kalimba(hz(notes[(b * 2 + k) % 6]) * 2, 0.028, 1.0, seed, 3500.0), tq + beat / 2)
            elif tq < t_les:                                      # the cost: the figure climbs
                if clear(tq):
                    put(pu, sub(hz(ROOT_OF[ch]), 0.10 if k in (0, 2) else 0.055, seed), tq)
                if clear(tq):
                    put(ka, kalimba(hz(notes[(b * 4 + k) % 6]) * 2, 0.032, 1.0, seed), tq)
                if clear(tq + beat / 2):
                    put(ka, kalimba(hz(notes[(b * 4 + k + 2) % 6]) * 2, 0.022, 0.9, seed + 5), tq + beat / 2)
            elif tq < t_thin:                                     # the lesson: lifts, thins
                if k == 0 and clear(tq):
                    put(pu, sub(hz(ROOT_OF[ch]), 0.07, seed), tq)
                if k in (0, 2) and clear(tq):
                    put(ka, kalimba(hz(notes[(b + k) % 6]) * 2, 0.035, 1.4, seed), tq)
            else:
                if k == 0 and clear(tq):
                    put(ka, kalimba(hz("E5"), 0.03, 1.6, seed), tq)
    # accents
    for i, nm in enumerate(["A5", "C6", "E6"]):
        put(fx, glass(hz(nm), 0.03 - 0.005 * i, 1.6, 900 + i), W(1, "Twenty-nine") + 0.05 + 0.09 * i)
    put(fx, bloop(0.05, 260, 80, 0.5), W(1, "underwater") + 0.05)
    put(fx, glass(hz("E5"), 0.03, 1.8, 905), W(2, "seven") - 0.02)
    put(fx, bloop(0.09, 340, 60, 0.8), t_sink + 0.05)
    t_f = W(9, "six-year") - 0.02
    scale = ["A5", "C6", "D6", "E6", "G6", "A6"]
    for i in range(72):                                           # one glass tick per float lit (a month each)
        put(fx, glass(hz(scale[i % 6]) * (1 if i < 36 else 1), 0.008, 0.5, 1000 + i), t_f + 0.95 * i / 71)
    for i, nm in enumerate(["C5", "E5", "G5", "C6"]):
        put(ka, kalimba(hz(nm), 0.035 - 0.004 * i, 1.6, 960 + i), W(10, "compare") + 0.1 + 0.08 * i)
    # the water closes over the music for the sink, then opens again
    tt = np.arange(N + pad) / SR
    music = 0.8 * ep + ka + pu
    under = lp(music, 420.0)
    k_under = np.clip((tt - t_sink) / 0.35, 0, 1) * (1 - np.clip((tt - (t_sink + 1.3)) / 0.6, 0, 1))
    music = music * (1 - k_under) + under * k_under * 1.2
    # the room: an indoor pool after closing (loops)
    rng = np.random.default_rng(78)
    hum = sum(np.sin(2 * np.pi * 60 * kk * tt + kk) / kk ** 1.4 for kk in (1, 2, 3, 4))
    lap = band(rng.standard_normal(N + pad), 150, 1400)
    lap *= 0.5 + 0.5 * np.abs(np.sin(2 * np.pi * tt * 0.37) * np.sin(2 * np.pi * tt * 0.23 + 1.0))
    air = band(rng.standard_normal(N + pad), 60, 600)
    fx += norm(hum, 0.003) + norm(lap, 0.010) + norm(air, 0.008)
    for k, tk in enumerate((2.1, 6.3, 9.8, 15.9, 21.0, 24.6, 31.2, 34.0)):
        if tk < dur - 0.4 and clear(tk):
            put(fx, drip(0.006, 800 + k), tk)
    music[:len(music) - N] += music[N:]
    fx[:len(fx) - N] += fx[N:]
    music, fx = music[:N], fx[:N]
    st = reverb(music)
    st += reverb(fx, 2.2, 0.25, 9)
    st *= 0.5 / max(np.abs(st).max(), 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), trap {t_trap:.2f}, "
          f"cost {t_cost:.2f}, lesson from {t_les:.2f}, sink {t_sink:.2f}")


if __name__ == "__main__":
    main()
