"""The film's score, synthesised here (nothing to license): night shift at the container terminal. A steady news
pulse in A minor, 4/4 at about 98 bpm: a soft low bass on the eighths, a muted mallet picking out the chord, a
warm pad, a light clock tick on the off-beats (time is the story), and once, under the hook, a distant ship's horn.
All of it is sines, simple harmonic stacks and filtered noise.

  python3 films/131_news_us_china_truce/make_score.py      -> audio/score.wav (48 kHz stereo, exactly the film's length)

The film's length is split into a whole number of 4/4 bars, so the music ends where it began and the Short loops
seamlessly: the last bar is E7, leading back to the first Am. While the yard loads (line 3) the mallet doubles to
sixteenths; under the 2025 peak (line 4) the pulse drops out for one bar (pad and bass only); under the risk (lines
10-11) the chords darken (Dm, E7) and the tick stops; the pulse comes back for the loop line. Timing comes from
scene.py (audio/timing.json + words.json), so a new voice re-times it. mix_soundtrack.py ducks it under the voice."""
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


MAIN = ["Am", "F", "C", "G"]
DARK = ["Dm", "E7"]
CHORD = {"Am": ["A3", "C4", "E4"], "F": ["F3", "A3", "C4"], "C": ["E3", "G3", "C4"], "G": ["D3", "G3", "B3"],
         "Dm": ["D3", "F3", "A3"], "E7": ["D3", "G#3", "B3"]}
BASS = {"Am": "A1", "F": "F1", "C": "C2", "G": "G1", "Dm": "D2", "E7": "E1"}
ARP = {"Am": ["A4", "C5", "E5", "C5"], "F": ["F4", "A4", "C5", "A4"], "C": ["E4", "G4", "C5", "G4"],
       "G": ["D4", "G4", "B4", "G4"], "Dm": ["D4", "F4", "A4", "F4"], "E7": ["E4", "G#4", "B4", "D5"]}


def mallet(freq, amp, seed=0, decay=0.35):
    """A muted mallet: fundamental, a 4x partial that dies fast, a soft knock."""
    n = int(decay * 3 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.sin(2 * np.pi * freq * t) * np.exp(-t / decay)
    x += 0.25 * np.sin(2 * np.pi * freq * 3.98 * t + rng.uniform(0, 6.28)) * np.exp(-t / (decay * 0.15))
    x += 0.04 * rng.standard_normal(n) * np.exp(-t / 0.003)
    return x * np.minimum(1.0, t / 0.002) * amp


def bass(freq, dur, amp):
    """A soft low bass note: sine + a little second and third harmonic, short decay."""
    n = int((dur + 0.2) * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * freq * t) + 0.3 * np.sin(4 * np.pi * freq * t) + 0.1 * np.sin(6 * np.pi * freq * t)
    env = np.minimum(1.0, t / 0.008) * np.exp(-t / (dur * 0.9))
    return x * env * amp


def pad(freqs, dur, amp, seed=0):
    """A warm pad: two slightly detuned stacks per note, slow attack and release."""
    n = int((dur + 0.6) * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    for f in freqs:
        for det in (-0.003, 0.003):
            ph = rng.uniform(0, 6.28)
            for k in range(1, 5):
                x += np.sin(2 * np.pi * f * (1 + det) * k * t + ph * k) / k ** 1.6
    env = np.minimum(1.0, t / 0.35)
    nd = int(dur * SR)
    env[nd:] *= np.exp(-(t[nd:] - dur) / 0.3)
    return x / (3.0 * len(freqs)) * env * amp


def tick(amp, seed=0):
    """A light clock tick: a very short band of high noise."""
    n = int(0.03 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = rng.standard_normal(n)
    x = np.diff(np.concatenate([[0], x]))
    return x * np.exp(-t / 0.004) * amp


def horn(dur, amp):
    """A distant ship's horn: two low notes a fifth apart, slow swell, breathy, heavily filtered later."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for f in (hz("A1"), hz("E2")):
        for k in range(1, 7):
            x += np.sin(2 * np.pi * f * k * t) / k
    env = np.minimum(1.0, t / 0.4) * np.minimum(1.0, (dur - t) / 0.8)
    return x * env * amp


def onepole_lp(x, fc):
    n = len(x)
    nfft = 1 << (n - 1).bit_length()
    f = np.fft.rfftfreq(nfft, 1 / SR)
    h = 1 / np.sqrt(1 + (f / fc) ** 2)
    return np.fft.irfft(np.fft.rfft(x, nfft) * h, nfft)[:n]


def reverb(x, secs=2.4, mix=0.3, seed=7):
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
    L, W, E = T.L, T.W, T.E
    dur = doc.duration
    N = int(round(dur * SR))
    nbars = max(4, int(round(dur / (4 * 60 / 98.0))))
    bar = dur / nbars
    beat = bar / 4
    t_fill0, t_fill1 = W(3, "July"), W(3, "days")                 # the yard loads: sixteenths
    t_peak = W(4, "one")                                          # 145 %: one bar of pad and bass only
    t_dark0, t_dark1 = L(10) - 0.1, L(12) - 0.1                    # the risk: darker chords, no tick
    chords = []
    for b in range(nbars):
        tb = b * bar
        if b == nbars - 1:
            chords.append("E7")
        elif t_dark0 <= tb + bar * 0.5 < t_dark1:
            chords.append(DARK[(b - int(t_dark0 / bar)) % 2])
        else:
            chords.append(MAIN[b % 4])
    assert chords[0] == "Am" and chords[-1] == "E7"
    x = np.zeros(N + int(5 * SR))
    mal, low, pd, tk, air = (np.zeros_like(x) for _ in range(5))

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    seed = 1
    for b, ch in enumerate(chords):
        tb = b * bar
        put(pd, pad([hz(nm) for nm in CHORD[ch]], bar * 0.98, 0.06, seed), tb)
        quiet = t_peak - 0.1 <= tb + bar * 0.5 < t_peak + bar - 0.1           # the bar under 145 %
        for k in range(8):                                                   # bass on the eighths
            t0 = tb + k * beat / 2
            put(low, bass(hz(BASS[ch]), beat * 0.45, 0.16 if k % 2 == 0 else 0.1), t0)
        if quiet:
            continue
        for k in range(8):                                                   # mallet on the eighths
            t0 = tb + k * beat / 2
            nm = ARP[ch][k % 4]
            put(mal, mallet(hz(nm), 0.05 if k % 2 == 0 else 0.035, seed), t0)
            seed += 1
            if t_fill0 - 0.05 <= t0 < t_fill1:                               # sixteenths while the yard loads
                put(mal, mallet(hz(ARP[ch][(k + 2) % 4]) * 2, 0.028, seed), t0 + beat / 4)
                seed += 1
        if not (t_dark0 <= tb + bar * 0.5 < t_dark1):
            for k in range(4):                                               # the clock tick on the off-beats
                put(tk, tick(0.05, seed), tb + k * beat + beat / 2)
                seed += 1
    put(air, horn(2.6, 0.035), 0.0)                                         # a distant horn under the hook
    for buf in (mal, low, pd, tk, air):                                     # loop: what rings past the end wraps
        buf[:len(buf) - N] += buf[N:]
    mal, low, pd, tk, air = mal[:N], low[:N], pd[:N], tk[:N], air[:N]
    mixd = onepole_lp(mal, 5200.0) + onepole_lp(pd, 2200.0) + onepole_lp(low, 700.0) + onepole_lp(tk, 9000.0) * 0.8 \
        + onepole_lp(air, 500.0)
    st = reverb(mixd)
    peak = np.abs(st).max()
    st *= 0.5 / max(peak, 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), fill {t_fill0:.2f}-{t_fill1:.2f}, "
          f"peak bar at {t_peak:.2f}, dark {t_dark0:.2f}-{t_dark1:.2f}")


if __name__ == "__main__":
    main()
