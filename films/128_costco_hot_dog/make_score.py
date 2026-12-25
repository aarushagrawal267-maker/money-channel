"""The film's score, synthesised here (nothing to license): the cold store at night. A low pulse like a compressor
(a soft sine bass on every beat), a cold pad of detuned sines, glass-bell arpeggios (inharmonic partials, like
tapping ice) and a dry tick on the off-beats. All of it is sines and filtered noise.

  python3 films/128_costco_hot_dog/make_score.py      -> audio/score.wav (48 kHz stereo, exactly the film's length)

The film's length is split into 64 even beats (16 bars), so the tune ends where it began and the Short loops
seamlessly (Am F C G | Am F Dm E | C G Am F | C G F E, the last E leading back to the first Am). On the reported
reply (line 4: "raise it, and I'll kill you") everything stops but one low bell until "Figure it out"; from
"membership" (line 6) the bells play an octave higher and the pad opens up (the warm part, in C major); the last
bar falls back to the cold A minor. Timing comes from scene.py (audio/timing.json + words.json), so a new voice
re-times it. mix_soundtrack.py ducks it under the voice."""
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


CHORDS = ["Am", "F", "C", "G", "Am", "F", "Dm", "E", "C", "G", "Am", "F", "C", "G", "F", "E"]
PAD = {"Am": ["A3", "C4", "E4"], "F": ["F3", "A3", "C4"], "C": ["G3", "C4", "E4"], "G": ["G3", "B3", "D4"],
       "Dm": ["F3", "A3", "D4"], "E": ["G#3", "B3", "E4"]}
ROOT_ = {"Am": "A1", "F": "F1", "C": "C2", "G": "G1", "Dm": "D2", "E": "E1"}
ARP = {"Am": ["A4", "C5", "E5", "C5"], "F": ["F4", "A4", "C5", "A4"], "C": ["E4", "G4", "C5", "G4"],
       "G": ["D4", "G4", "B4", "G4"], "Dm": ["D4", "F4", "A4", "F4"], "E": ["E4", "G#4", "B4", "G#4"]}


def bell(freq, amp, seed=0, decay=1.4):
    """A glass bell / tapped ice: fundamental + inharmonic partials, a tiny click."""
    n = int((decay * 2.2) * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.sin(2 * np.pi * freq * t) * np.exp(-t / decay)
    x += 0.35 * np.sin(2 * np.pi * freq * 2.76 * t + rng.uniform(0, 6.28)) * np.exp(-t / (decay * 0.35))
    x += 0.16 * np.sin(2 * np.pi * freq * 5.40 * t + rng.uniform(0, 6.28)) * np.exp(-t / (decay * 0.12))
    x += 0.05 * np.sin(2 * np.pi * freq * 8.93 * t) * np.exp(-t / 0.03)
    env = np.minimum(1.0, t / 0.002)
    return x * env * amp


def pad(freqs, dur, amp, seed=0):
    """A cold pad: each note two detuned sines with a slow swell, a soft attack and release."""
    n = int((dur + 1.2) * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    for f in freqs:
        for det in (-0.0035, 0.0035):
            x += np.sin(2 * np.pi * f * (1 + det) * t + rng.uniform(0, 6.28))
            x += 0.18 * np.sin(2 * np.pi * 2 * f * (1 + det) * t + rng.uniform(0, 6.28))
    env = np.minimum(1.0, t / 0.6)
    nd = int(dur * SR)
    env[nd:] *= np.exp(-(t[nd:] - dur) / 0.4)
    return x / (2 * len(freqs)) * env * amp


def pulse(freq, dur, amp):
    """A soft low pulse (the compressor): sine with a little pitch drop, a short body."""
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
    h = np.exp(-((np.log(np.maximum(f, 1) / 3200.0)) ** 2) / 0.4)
    x = np.fft.irfft(np.fft.rfft(x, nfft) * h, nfft)[:n]
    env = np.minimum(1.0, t / 0.002) * np.exp(-t / 0.012)
    return x / (np.abs(x).max() + 1e-9) * env * amp


def onepole_lp(x, fc):
    n = len(x)
    nfft = 1 << (n - 1).bit_length()
    f = np.fft.rfftfreq(nfft, 1 / SR)
    h = 1 / np.sqrt(1 + (f / fc) ** 2)
    return np.fft.irfft(np.fft.rfft(x, nfft) * h, nfft)[:n]


def reverb(x, secs=2.4, mix=0.32, seed=7):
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
    W = T.W
    dur = doc.duration
    N = int(round(dur * SR))
    beat = dur / 64.0
    t_stop0 = W(4, "raise") - 0.05             # the reply: silence but one low bell ...
    t_stop1 = W(4, "Figure") - 0.05            # ... until "Figure it out"
    t_warm = W(6, "membership") - 0.05         # the warm part
    b0, b1 = round(t_stop0 / beat), round(t_stop1 / beat)
    stop = (b0 * beat, max(b0 + 1, b1) * beat)
    warm_bar = int(t_warm // (4 * beat))
    x = np.zeros(N + int(5 * SR))
    bells = np.zeros_like(x)
    pads = np.zeros_like(x)
    low = np.zeros_like(x)
    drum = np.zeros_like(x)

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    def stopped(t0):
        return stop[0] - 0.01 <= t0 < stop[1] - 0.01

    seed = 1
    for bar, ch in enumerate(CHORDS):
        tb = bar * 4 * beat
        warm = warm_bar <= bar < 15
        # the pad: one chord a bar (it stops under the reply)
        if not (stopped(tb) and stopped(tb + 3 * beat)):
            pv = [hz(nm) * (2 if warm else 1) for nm in PAD[ch]]
            put(pads, pad(pv, 4 * beat, 0.11 if warm else 0.09, seed), tb)
            seed += 1
        for k in range(4):
            t0 = tb + k * beat
            if stopped(t0):
                continue
            put(low, pulse(hz(ROOT_[ch]) * (2 if k % 2 else 1), 0.8 * beat, 0.16 if k == 0 else 0.10), t0)
            put(drum, tick(0.05 if k % 2 else 0.03, seed + 300), t0 + beat / 2)
            seed += 1
        # bells: quarter notes in the first four bars, eighths after, an octave up in the warm part
        step = 1.0 if bar < 4 else 0.5
        n = int(4 / step)
        for i in range(n):
            t0 = tb + i * step * beat
            if stopped(t0):
                continue
            nm = ARP[ch][i % 4]
            f = hz(nm) * (2 if warm else 1)
            acc = 1.0 if i % (2 if step == 0.5 else 1) == 0 else 0.6
            put(bells, bell(f, 0.06 * acc, seed, decay=1.1 if step == 1.0 else 0.8), t0)
            seed += 1
    put(bells, bell(hz("A3"), 0.10, 900, decay=2.2), stop[0])        # the one low bell under the reply
    for buf in (x, bells, pads, low, drum):                            # loop: what rings past the end wraps
        buf[:len(buf) - N] += buf[N:]
    bells, pads, low, drum = bells[:N], pads[:N], low[:N], drum[:N]
    mixd = onepole_lp(bells + pads + drum, 6000.0) + onepole_lp(low, 900.0)
    st = reverb(mixd)
    peak = np.abs(st).max()
    st *= 0.5 / max(peak, 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, beat {beat:.3f} s ({60 / beat:.1f} bpm), stop {stop[0]:.2f}-{stop[1]:.2f}, warm from bar {warm_bar}")


if __name__ == "__main__":
    main()
