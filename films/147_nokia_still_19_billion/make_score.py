"""The film's score and its room, synthesised here (nothing to license): THE CABLE WORKS FLOOR AT NIGHT.

Music in E minor at about 96 bpm (a whole number of bars over the film): a plucked-string voice in the manner of a
Finnish kantele (Karplus-Strong strings with a bright, quickly damped attack), a warm low pad, a low cable-hum drone,
a muted bass, a soft drum-thud kick (a cable drum set down on concrete) and a light metal tick on the offbeats.

  the hook (lines 1-2)       pad and drone; a kantele figure on 'nineteen'; one low string on 'doesn't'
  the history (lines 3-5)    strings enter, one note a beat (Em | C | G | D), climbing a little with each era; a bright
                             run on 'famous'
  the sale (lines 6-7)       everything drops to the drone and a dark pad on 'sold'; one low string on 'five'
  kept (line 8)              a quiet pulse returns (bass and tick)
  the payoff (line 9)        the full groove, an arpeggio climbing with the cable, a swell on 'three'
  the list (line 10)         a string on each word, just after it, rising
  the lesson (lines 11-12)   lifts to C | G | D | Em, lighter
  the loop (line 13)         thins to pad; the last bar rests on B so the loop falls back into E minor

Room (in the same file, so the mixer ducks it with the music): the cable works after hours, a low mains hum and air, all
film long. What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/147_nokia_still_19_billion/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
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
    """A kantele-like plucked string: Karplus-Strong (a noise burst in a delay line, averaged each pass), computed a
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
    """A soft kick, like an empty cable drum set down on concrete: a sine falling 100 -> 44 Hz with a little body."""
    n = int(0.4 * SR)
    t = np.arange(n) / SR
    f = 44 + 56 * np.exp(-t / 0.035)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.13) * np.minimum(1, t / 0.002)
    x += 0.2 * np.sin(2 * np.pi * 180 * t) * np.exp(-t / 0.03)
    return norm(x, amp)


def tick(amp, seed):
    """A light metal tick (a bolt tapped on a hub)."""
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
    t_hist = L(3) - 0.3                                    # the history: strings enter
    t_sold = W(6, "sold") - 0.03                           # sold: everything out
    t_pulse = L(8) - 0.2                                   # kept: a quiet pulse
    t_pay = W(9, "Now") - 0.1                              # the payoff: full groove
    t_list = L(10) - 0.1                                   # the list: strings on the words
    t_les = L(11) - 0.2                                    # the lesson lifts
    t_thin = L(13) - 0.1                                   # the loop line thins out
    pad = int(4 * SR)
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
    prog = {"Em": ["E3", "B3", "E4", "G4"], "C": ["C3", "G3", "C4", "E4"], "G": ["G2", "D3", "G3", "B3"],
            "D": ["D3", "A3", "D4", "F#4"], "Am": ["A2", "E3", "A3", "C4"], "B": ["B2", "F#3", "B3", "D#4"]}
    arps = {"Em": ["E5", "G5", "B5", "G5"], "C": ["E5", "G5", "C6", "G5"], "G": ["D5", "G5", "B5", "G5"],
            "D": ["D5", "F#5", "A5", "F#5"], "Am": ["C5", "E5", "A5", "E5"], "B": ["D#5", "F#5", "B5", "F#5"]}
    roots = {"Em": "E2", "C": "C2", "G": "G1", "D": "D2", "Am": "A1", "B": "B1"}
    main_p = ["Em", "C", "G", "D"]
    dark_p = ["Em", "Am", "Em", "B"]
    lift_p = ["C", "G", "D", "Em"]
    last = nbars - 1
    for b in range(nbars):
        t0 = b * bar
        mid = t0 + bar * 0.5
        if b == last:
            name = "B"
        elif t_les - 0.3 <= mid < t_thin:
            name = lift_p[b % 4]
        elif t_sold <= mid < t_pay:
            name = dark_p[b % 4]
        else:
            name = main_p[b % 4]
        dark = t_sold <= mid < t_pulse
        put(pd, pad_chord([hz(n) for n in prog[name]], bar, 0.10 if not dark else 0.12, seed, 480.0 if dark else 620.0), t0)
        seed += 1
        for k in range(4):
            tb = t0 + k * beat
            thin = tb >= t_thin
            hist = t_hist <= tb < t_sold
            groove = t_pay <= tb < t_thin and not (t_list <= tb < t_les)
            pulse = t_pulse <= tb < t_pay
            if (groove or pulse) and k in (0, 2):
                put(bs, bass(hz(roots[name]), beat * 1.4, (0.2 if k == 0 else 0.14) * (0.7 if pulse else 1.0)), tb)
            if groove and k in (0, 2) and clear(tb):
                put(dr, thud(0.15 if k == 0 else 0.1), tb)
            if (groove or pulse) and not thin and clear(tb + beat / 2):
                put(dr, tick(0.028 if groove else 0.02, seed + k), tb + beat / 2)
            if (hist or groove) and not thin and clear(tb):
                f = hz(arps[name][k])
                if groove and t_pay <= tb < t_list:              # the payoff: the arpeggio climbs with the cable
                    u = (tb - t_pay) / max(0.1, t_list - t_pay)
                    f *= 2.0 if u > 0.5 else 1.0
                put(pl, string(f, (0.075 if k == 0 else 0.055) * (0.8 if hist else 1.0), 1.4, seed * 10 + k), tb)
            elif dark and k == 0:
                put(pl, string(hz(arps[name][0]) / 2, 0.05, 2.0, seed * 10), tb)
    # accents
    for i, nm in enumerate(["E5", "B5", "E6"]):
        put(pl, string(hz(nm), 0.07 - 0.01 * i, 1.6, 900 + i), W(1, "nineteen") + 0.02 + 0.08 * i)
    put(pl, string(hz("E3"), 0.08, 2.0, 910), W(2, "doesn't") + 0.02)
    for i, nm in enumerate(["B4", "E5", "G5", "B5", "E6"]):
        put(pl, string(hz(nm), 0.06 - 0.007 * i, 1.4, 920 + i), W(5, "famous") + 0.05 + 0.06 * i)
    put(pl, string(hz("E2"), 0.09, 2.4, 930), W(7, "five") - 0.02)
    t3 = W(9, "three")
    put(fx, swell(0.05, seed), t3)
    for i, nm in enumerate(["E5", "G5", "B5", "E6"]):
        put(pl, string(hz(nm), 0.06 - 0.008 * i, 1.6, 940 + i), t3 + 0.07 * i)
    for i, (w_, nm) in enumerate(zip(("Pulp", "boots", "cables", "phones", "networks"), ("E4", "G4", "B4", "D5", "E5"))):
        put(pl, string(hz(nm), 0.06, 1.3, 950 + i), W(10, w_) + 0.14)
    seed += 1
    # the room: the cable works after hours, a low mains hum and air (loops)
    rng = np.random.default_rng(77)
    tt = np.arange(N + pad) / SR
    hum = sum(np.sin(2 * np.pi * 50 * kk * tt + kk) / kk ** 1.4 for kk in (1, 2, 3, 4))
    air = band(rng.standard_normal(N + pad), 80, 1500) * (0.93 + 0.07 * np.sin(2 * np.pi * tt / dur * 2))
    drone = sum(np.sin(2 * np.pi * hz("E2") * kk * tt * (1 + 0.0004 * kk)) / kk ** 1.6 for kk in (1, 2, 3))
    fx += norm(hum, 0.005) + norm(air, 0.016)
    pd += norm(onepole_lp(drone, 300.0), 0.03)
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
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), sold {t_sold:.2f}, "
          f"pulse from {t_pulse:.2f}, payoff {t_pay:.2f}, lesson from {t_les:.2f}")


if __name__ == "__main__":
    main()
