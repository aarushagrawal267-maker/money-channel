"""The film's score, synthesised here (nothing to license): a billboard at night. A bright, glossy jingle for the ad
(fast major bell arpeggios over C and G), which drains into a slow minor pulse for the FTC numbers (Am F Dm E, a
dry tick on the off-beats like a clock), stops dead on "Survivorship bias", then a wide, cold pad for the valley of
figures (Am F C G), warming on "Real online work" and steady under the test; the jingle comes back as the ad is
pasted up again. Under all of it, very low, the hum of the floodlights. All of it is sines and filtered noise.

  python3 films/129_online_income_ads/make_score.py      -> audio/score.wav (48 kHz stereo, exactly the film's length)

The film's length is split into 64 even beats (16 bars), so the tune ends where it began and the Short loops
seamlessly: the last bar (G) leads back to the first (C). Timing comes from scene.py (audio/timing.json + words.json),
so a new voice re-times it. mix_soundtrack.py ducks it under the voice."""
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


def hz(name):
    """'A4', 'C#5', 'Bb3' -> Hz (equal temperament)."""
    names = {"C": -9, "D": -7, "E": -5, "F": -4, "G": -2, "A": 0, "B": 2}
    n = names[name[0]]
    rest = name[1:]
    if rest[0] in "#b":
        n += 1 if rest[0] == "#" else -1
        rest = rest[1:]
    return A4 * 2 ** ((n + 12 * (int(rest) - 4)) / 12)


PAD = {"C": ["G3", "C4", "E4"], "G": ["G3", "B3", "D4"], "Am": ["A3", "C4", "E4"], "F": ["F3", "A3", "C4"],
       "Dm": ["F3", "A3", "D4"], "E": ["G#3", "B3", "E4"]}
ROOT_ = {"C": "C2", "G": "G1", "Am": "A1", "F": "F1", "Dm": "D2", "E": "E1"}
ARP = {"C": ["C5", "E5", "G5", "C6", "G5", "E5", "C5", "G4"], "G": ["B4", "D5", "G5", "B5", "G5", "D5", "B4", "G4"],
       "Am": ["A4", "C5", "E5", "C5"], "F": ["F4", "A4", "C5", "A4"], "Dm": ["D4", "F4", "A4", "F4"], "E": ["E4", "G#4", "B4", "G#4"]}


def bell(freq, amp, seed=0, decay=1.2):
    """A glossy bell: fundamental + inharmonic partials, a tiny click."""
    n = int((decay * 2.2) * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.sin(2 * np.pi * freq * t) * np.exp(-t / decay)
    x += 0.3 * np.sin(2 * np.pi * freq * 2.0 * t + rng.uniform(0, 6.28)) * np.exp(-t / (decay * 0.4))
    x += 0.12 * np.sin(2 * np.pi * freq * 3.01 * t + rng.uniform(0, 6.28)) * np.exp(-t / (decay * 0.15))
    x += 0.04 * np.sin(2 * np.pi * freq * 6.8 * t) * np.exp(-t / 0.02)
    env = np.minimum(1.0, t / 0.002)
    return x * env * amp


def pad(freqs, dur, amp, seed=0, bright=0.18):
    """A pad: each note two detuned sines with a slow swell, a soft attack and release."""
    n = int((dur + 1.2) * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    for f in freqs:
        for det in (-0.004, 0.004):
            x += np.sin(2 * np.pi * f * (1 + det) * t + rng.uniform(0, 6.28))
            x += bright * np.sin(2 * np.pi * 2 * f * (1 + det) * t + rng.uniform(0, 6.28))
    env = np.minimum(1.0, t / 0.7)
    nd = int(dur * SR)
    env[nd:] *= np.exp(-(t[nd:] - dur) / 0.45)
    return x / (2 * len(freqs)) * env * amp


def pulse(freq, dur, amp):
    """A soft low pulse: a sine with a little pitch drop, a short body."""
    n = int((dur + 0.3) * SR)
    t = np.arange(n) / SR
    f = freq * (1 + 0.05 * np.exp(-t / 0.015))
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) + 0.3 * np.sin(2 * ph) * np.exp(-t / 0.1)
    env = np.minimum(1.0, t / 0.008) * np.exp(-t / 0.32)
    return x * env * amp


def tick(amp, seed=0, length=0.05):
    """A dry tick: band-passed noise, very short."""
    n = int(length * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = rng.standard_normal(n)
    nfft = 1 << (n - 1).bit_length()
    f = np.fft.rfftfreq(nfft, 1 / SR)
    h = np.exp(-((np.log(np.maximum(f, 1) / 2600.0)) ** 2) / 0.4)
    x = np.fft.irfft(np.fft.rfft(x, nfft) * h, nfft)[:n]
    env = np.minimum(1.0, t / 0.002) * np.exp(-t / 0.012)
    return x / (np.abs(x).max() + 1e-9) * env * amp


def onepole_lp(x, fc):
    n = len(x)
    nfft = 1 << (n - 1).bit_length()
    f = np.fft.rfftfreq(nfft, 1 / SR)
    h = 1 / np.sqrt(1 + (f / fc) ** 2)
    return np.fft.irfft(np.fft.rfft(x, nfft) * h, nfft)[:n]


def reverb(x, secs=2.6, mix=0.34, seed=7):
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
    T = m.Timing(doc)
    W, L = T.W, T.L
    dur = doc.duration
    N = int(round(dur * SR))
    beat = dur / 64.0
    bar_of = lambda t: int(t // (4 * beat))
    b_data = bar_of(L(2) - 0.1)                  # the jingle drains away at line 2
    t_stop = W(7, "Survivorship") - 0.08         # dead stop ...
    t_resume = W(7, "winners") - 0.05            # ... the valley pad from here
    b_warm = bar_of(W(10, "Real") - 0.1)         # warmer from "Real online work"
    b_ad = bar_of(m.Timing(doc).W(12, "ten") - 0.3)   # the jingle comes back with the ad
    chords = []
    for bar in range(16):
        if bar < max(1, b_data):
            chords.append(["C", "G"][bar % 2])
        elif bar >= b_ad:
            chords.append(["C", "G"][(bar - b_ad) % 2] if bar < 15 else "G")
        elif bar < bar_of(t_resume):
            chords.append(["Am", "F", "Dm", "E"][(bar - b_data) % 4])
        else:
            chords.append(["Am", "F", "C", "G"][(bar - bar_of(t_resume)) % 4])
    chords[15] = "G"
    chords[0] = "C"
    print("chords", " ".join(chords), "beat %.3f" % beat)
    buf = {k: np.zeros(N + int(6 * SR)) for k in ("bells", "pads", "low", "drum", "hum")}

    def put(name, sig, t0):
        b = buf[name]
        i = int(round(t0 * SR))
        j = min(len(b), i + len(sig))
        if j > i >= 0:
            b[i:j] += sig[: j - i]

    def stopped(t0):
        return t_stop - 0.01 <= t0 < t_resume - 0.01

    seed = 1
    for bar, ch in enumerate(chords):
        tb = bar * 4 * beat
        jingle = ch in ("C", "G") and (bar < max(1, b_data) or bar >= b_ad)
        valley = not jingle and tb >= t_resume - 4 * beat
        warm = valley and bar >= b_warm
        if not (stopped(tb) and stopped(tb + 3.5 * beat)):
            put("pads", pad([hz(n) * (2 if warm else 1) for n in PAD[ch]], 4 * beat, 0.08 if jingle else 0.10, seed,
                            0.3 if jingle else 0.14), tb)
            seed += 1
        for k in range(4):
            t0 = tb + k * beat
            if stopped(t0):
                continue
            if jingle:
                put("low", pulse(hz(ROOT_[ch]) * 2, 0.6 * beat, 0.10), t0)
            elif k in (0, 2) or valley:
                put("low", pulse(hz(ROOT_[ch]), 0.8 * beat, 0.15 if k == 0 else 0.09), t0)
            if not jingle and not valley:
                put("drum", tick(0.05, seed + 300), t0 + beat / 2)
            seed += 1
        if jingle:                                    # the glossy ad: eighth-note arpeggios, bright
            for i in range(8):
                t0 = tb + i * 0.5 * beat
                if stopped(t0):
                    continue
                put("bells", bell(hz(ARP[ch][i % 8]), 0.05 if i % 2 else 0.07, seed, decay=0.7), t0)
                seed += 1
        else:                                         # the numbers / the valley: sparse bells on 1 and 3
            for i in (0, 2) if not valley else (0, 1, 2, 3):
                t0 = tb + i * beat
                if stopped(t0):
                    continue
                nm = ARP[ch][i % 4]
                put("bells", bell(hz(nm) * (2 if warm else 1), 0.05, seed, decay=1.3), t0)
                seed += 1
    # the floodlights' hum: whole cycles over the film, so it loops
    cyc = round(60.0 * dur)
    f0 = cyc / dur
    tt = np.arange(N) / SR
    hum = 0.010 * np.sin(2 * np.pi * f0 * tt) + 0.006 * np.sin(2 * np.pi * 2 * f0 * tt) + 0.003 * np.sin(2 * np.pi * 3 * f0 * tt)
    buf["hum"][:N] += hum
    for b in buf.values():                           # loop: what rings past the end wraps to the start
        b[:len(b) - N] += b[N:]
    bells, pads, low, drum, hum = (buf[k][:N] for k in ("bells", "pads", "low", "drum", "hum"))
    mixd = onepole_lp(bells + pads + drum, 6500.0) + onepole_lp(low, 900.0)
    st = reverb(mixd)
    st += np.stack([hum, hum], 1)
    peak = np.abs(st).max()
    st *= 0.5 / max(peak, 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{N / SR:.2f} s")


if __name__ == "__main__":
    main()
