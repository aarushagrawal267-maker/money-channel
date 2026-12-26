"""The film's score and its room, synthesised here (nothing to license): THE LECTURE THEATRE AFTER CLASS.

Music in A minor at about 100 bpm (a whole number of bars over the film): a soft felt-mallet line (a two-operator FM
"marimba", wooden and short), a warm low pad (Am | F | C | G), a round plucked bass, a brushed shaker on the offbeats,
and the room's wall clock ticking in time with the second hand drawn in scene.py (one tick per step of the hand).

  the hook (line 1)          pad and the clock only; a low mallet note on 'twelve' (12.4% lands)
  the rule (lines 2-3)       the mallet arpeggio enters, one note a beat
  the math (lines 4-7)       bass and shaker join; the arpeggio climbs an octave as each band fills
  the total (line 8)         a soft swell on 'six thousand'
  levelling (line 9)         everything holds on one chord while the bands level out, a bright mallet run on 'twelve'
  the raise (lines 10-11)    the groove again, light
  the lesson (line 12)       lifts to F | C | G | Am
  the loop (line 13)         thins to pad and clock; the last bar rests on E so the loop falls back into A minor

Room (in the same file, so the mixer ducks it with the music): ventilation air and a faint mains hum of the hall,
all film long. What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/145_tax_bracket_myth/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
"""
import importlib.util
import math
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


def pad_chord(freqs, dur, amp, seed, fc=700.0):
    """Detuned saw stacks, slow attack and release, dark low-pass: a warm pad."""
    n = int((dur + 1.6) * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    for f in freqs:
        for det in (-0.1, 0.0, 0.1):
            ph = rng.uniform(0, 2 * np.pi)
            vib = 1 + 0.0009 * np.sin(2 * np.pi * 4.0 * t + ph)
            for k in range(1, 7):
                x += np.sin(2 * np.pi * f * (1 + det / 100) * k * t * vib + ph * k) / k ** 1.2
    env = np.minimum(1, t / 0.8) * np.where(t < dur, 1.0, np.exp(-(t - dur) / 0.6))
    return norm(onepole_lp(x * env, fc), amp)


def mallet(f, amp, dur=1.1):
    """A felt-mallet bar: two-operator FM (ratio 4, index falling fast), a wooden knock, a short ring."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    idx = 2.2 * np.exp(-t / 0.03) + 0.15
    x = np.sin(2 * np.pi * f * t + idx * np.sin(2 * np.pi * 4.0 * f * t)) * np.exp(-t / 0.42)
    x += 0.3 * np.sin(2 * np.pi * 2.0 * f * t) * np.exp(-t / 0.12)
    x += 0.15 * np.sin(2 * np.pi * 9.2 * f * t) * np.exp(-t / 0.01)
    x *= np.minimum(1, t / 0.002)
    return norm(onepole_lp(x, 4200.0), amp)


def bass(f, dur, amp):
    """A round plucked bass: sine plus a little of the 2nd and 3rd, quick attack, medium decay."""
    n = int((dur + 0.05) * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t) * np.exp(-t / 0.08) + 0.1 * np.sin(6 * np.pi * f * t)
    env = np.minimum(1, t / 0.006) * np.exp(-t / (dur * 0.55))
    return norm(onepole_lp(x * env, 420.0), amp)


def shaker(amp, seed):
    m = int(0.09 * SR)
    tt = np.arange(m) / SR
    rng = np.random.default_rng(seed)
    x = band(rng.standard_normal(m), 5000, 12000) * np.minimum(1, tt / 0.012) * np.exp(-tt / 0.03)
    return norm(x, amp)


def tick(amp, seed, f0=2600.0):
    """The wall clock: a small wooden-metal tick."""
    m = int(0.05 * SR)
    tt = np.arange(m) / SR
    rng = np.random.default_rng(seed)
    x = band(rng.standard_normal(m), 1500, 7000) * np.exp(-tt / 0.004)
    x += 0.5 * np.sin(2 * np.pi * f0 * tt) * np.exp(-tt / 0.008)
    return norm(x, amp)


def swell(amp, seed, dur=2.2):
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = band(rng.standard_normal(n), 3500, 13000) * np.minimum(1, t / 0.04) * np.exp(-t / 0.7)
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
    t_arp = L(2) - 0.2                                     # the arpeggio enters
    t_grv0 = L(4) - 0.3                                    # bass and shaker
    t_hold0, t_hold1 = L(9) - 0.1, L(10) - 0.2             # levelling: one held chord
    t_les = L(12) - 0.2                                    # the lesson lifts
    t_thin = L(13) - 0.1                                   # the loop line thins out
    pad = int(4 * SR)
    pd, bs, ml, sh, fx = (np.zeros(N + pad) for _ in range(5))

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    seed = 1
    prog = [["A2", "E3", "A3", "C4"], ["F2", "C3", "F3", "A3"], ["C3", "G3", "C4", "E4"], ["G2", "D3", "G3", "B3"]]
    lift = [["F2", "C3", "F3", "A3"], ["C3", "G3", "C4", "E4"], ["G2", "D3", "G3", "B3"], ["A2", "E3", "A3", "C4"]]
    dom = ["E2", "B2", "E3", "G#3"]
    arps = {"A": ["A4", "C5", "E5", "C5"], "F": ["F4", "A4", "C5", "A4"], "C": ["E4", "G4", "C5", "G4"],
            "G": ["D4", "G4", "B4", "G4"], "E": ["E4", "G#4", "B4", "G#4"]}
    roots = {"A": "A1", "F": "F1", "C": "C2", "G": "G1", "E": "E1"}
    last = nbars - 1
    hold_chord = None
    for b in range(nbars):
        t0 = b * bar
        lesson = t0 >= t_les - 0.3 and b != last
        ch = (lift if lesson else prog)[b % 4]
        name = ("FCGA" if lesson else "AFCG")[b % 4]
        if b == last:
            ch, name = dom, "E"
        in_hold = t_hold0 <= t0 + bar * 0.5 < t_hold1
        if in_hold:
            hold_chord = hold_chord or (ch, name)
            ch, name = hold_chord
        put(pd, pad_chord([hz(n) for n in ch], bar, 0.12, seed), t0)
        seed += 1
        for k in range(4):
            tb = t0 + k * beat
            thin = tb >= t_thin
            if tb >= t_grv0 and not (t_hold0 <= tb < t_hold1) and not thin and k in (0, 2):
                put(bs, bass(hz(roots[name]), beat * 1.5, 0.22 if k == 0 else 0.15), tb)
            if tb >= t_arp and not thin and not (t_hold0 <= tb < t_hold1):
                octv = 1.0
                if L(4) <= tb < L(8):                     # the math: climbs an octave as the bands fill
                    octv = 1.0 + (tb - L(4)) / (L(8) - L(4))
                f = hz(arps[name][k]) * (2.0 if octv >= 1.5 else 1.0)
                put(ml, mallet(f, 0.075 if k == 0 else 0.055), tb)
                if L(4) <= tb < L(8) or lesson:          # an off-beat answer while the math builds
                    put(ml, mallet(hz(arps[name][(k + 2) % 4]) * 2, 0.03), tb + beat / 2)
            if tb >= t_grv0 and not thin and not (t_hold0 <= tb < t_hold1):
                put(sh, shaker(0.035, seed + k), tb + beat / 2)
                put(sh, shaker(0.018, seed + 9 + k), tb + beat * 0.75)
    # accents
    put(ml, mallet(hz("A3"), 0.11, 1.6), W(1, "Twelve") - 0.02)
    put(fx, swell(0.05, seed), W(8, "six"))
    seed += 1
    t12 = W(9, "twelve")
    for i, nm in enumerate(["E5", "A5", "C6", "E6"]):
        put(ml, mallet(hz(nm), 0.06 - 0.008 * i), t12 + 0.07 * i)
    put(fx, swell(0.03, seed, 1.6), t12)
    # the wall clock: one tick per step of the second hand (scene.py's Wall.clock), very soft, alternating pitch
    loop = (round(dur * 30) - 3) / 30
    n_turns = max(1, round(loop / 60))
    step = loop / (60 * n_turns)
    k = 0
    while k * step < dur:
        put(fx, tick(0.016 if k % 2 == 0 else 0.012, 100 + k, 2600.0 if k % 2 == 0 else 2100.0), k * step)
        k += 1
    # the room: ventilation air and a faint mains hum (loops)
    rng = np.random.default_rng(77)
    tt = np.arange(N + pad) / SR
    hum = sum(np.sin(2 * np.pi * 60 * kk * tt + kk) / kk ** 1.5 for kk in (1, 2, 3))
    air = band(rng.standard_normal(N + pad), 90, 1800) * (0.94 + 0.06 * np.sin(2 * np.pi * tt / dur * 3))
    fx += norm(hum, 0.004) + norm(air, 0.018)
    for buf in (pd, bs, ml, sh, fx):                      # loop: what rings past the end wraps to the start
        buf[:len(buf) - N] += buf[N:]
    pd, bs, ml, sh, fx = pd[:N], bs[:N], ml[:N], sh[:N], fx[:N]
    music = pd + bs + ml + sh
    st = reverb(music)
    st += np.stack([fx, fx], 1)
    st *= 0.5 / max(np.abs(st).max(), 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), hold {t_hold0:.2f}-{t_hold1:.2f}, "
          f"lesson from {t_les:.2f}, clock step {step:.3f} s")


if __name__ == "__main__":
    main()
