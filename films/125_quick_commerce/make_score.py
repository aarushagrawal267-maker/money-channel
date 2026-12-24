"""The film's score, synthesised here (nothing to license): a city at night. A soft electric piano plays an
eighth-note arpeggio over a warm pad; a quiet two-tone clock ticks on every beat (the ten minutes); a low pulse
joins when the dark stores switch on.

  python3 films/125_quick_commerce/make_score.py      -> audio/score.wav (48 kHz stereo, exactly the film's length)

The film's length is split into 64 even beats (16 bars), so the tune ends where it began and the Short loops
seamlessly (D minor: Dm Bb F C | Dm Bb F A | Gm Bb Dm A | Dm Bb C A, the last A leading back to the first Dm).
On "The catch" the piano stops for two beats, a low drone comes in and the pad darkens (low-passed) until Blinkit's
line, where it opens again; on the last line the pulse lifts away, so the final bar matches the first. Timing comes
from scene.py (audio/timing.json + words.json), so a new voice re-times it. mix_soundtrack.py ducks it under the
voice."""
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


CHORDS = ["Dm", "Bb", "F", "C", "Dm", "Bb", "F", "A", "Gm", "Bb", "Dm", "A", "Dm", "Bb", "C", "A"]
TONES = {"Dm": ["D3", "F3", "A3", "D4"], "Bb": ["Bb2", "D3", "F3", "Bb3"], "F": ["F3", "A3", "C4", "F4"],
         "C": ["C3", "E3", "G3", "C4"], "A": ["A2", "C#3", "E3", "A3"], "Gm": ["G2", "Bb2", "D3", "G3"]}
BASS = {"Dm": "D2", "Bb": "Bb1", "F": "F2", "C": "C2", "A": "A1", "Gm": "G1"}
MEL = [   # one bar per chord: (beat in bar, note, beats long)
    [(0, "A4", 1.5), (1.5, "F4", 0.5), (2, "D4", 2)],
    [(0, "D4", 1), (1, "F4", 1), (2, "Bb4", 2)],
    [(0, "A4", 1.5), (1.5, "C5", 0.5), (2, "A4", 2)],
    [(0, "G4", 2), (2, "E4", 2)],
    [(0, "A4", 1.5), (1.5, "F4", 0.5), (2, "D4", 2)],
    [(0, "D4", 1), (1, "F4", 1), (2, "D5", 2)],
    [(0, "C5", 1.5), (1.5, "A4", 0.5), (2, "F4", 2)],
    [(0, "E4", 2), (2, "C#4", 2)],
    [(0, "D4", 1.5), (1.5, "G4", 0.5), (2, "Bb4", 2)],
    [(0, "D5", 2), (2, "F4", 2)],
    [(0, "F4", 1.5), (1.5, "E4", 0.5), (2, "D4", 2)],
    [(0, "C#4", 2), (2, "E4", 2)],
    [(0, "F4", 1.5), (1.5, "A4", 0.5), (2, "D5", 2)],
    [(0, "D5", 1.5), (1.5, "C5", 0.5), (2, "Bb4", 2)],
    [(0, "G4", 2), (2, "E4", 2)],
    [(0, "E4", 2), (2, "C#4", 2)],
]


def epiano(freq, amp):
    """A soft electric-piano note: two-operator FM with a decaying index, a gentle bell partial, a little tremolo."""
    n = int(2.4 * SR)
    t = np.arange(n) / SR
    tau = float(np.clip(1.4 * (300.0 / freq) ** 0.4, 0.5, 1.8))
    idx = 1.3 * np.exp(-t / 0.25) + 0.15
    x = np.sin(2 * np.pi * freq * t + idx * np.sin(2 * np.pi * freq * t))
    x += 0.12 * np.sin(2 * np.pi * 4.0 * freq * t) * np.exp(-t / 0.08)
    env = np.minimum(1.0, t / 0.004) * np.exp(-t / tau)
    trem = 1 + 0.05 * np.sin(2 * np.pi * 4.2 * t)
    return x * env * trem * amp


def pad_note(freq, dur, amp, attack=0.8, release=1.2):
    n = int((dur + release) * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for det, a in ((-0.0035, 0.5), (0.0, 1.0), (0.0032, 0.5)):
        x += a * np.sin(2 * np.pi * freq * (1 + det) * t)
    x += 0.15 * np.sin(2 * np.pi * freq * 2 * t)
    env = np.minimum(1.0, t / attack)
    nd = int(dur * SR)
    env[nd:] *= np.exp(-(t[nd:] - dur) / (release / 3))
    return x * env * amp / 2.2


def tick(high, seed):
    """A soft clock tick: a short filtered click, a tiny wooden resonance."""
    rng = np.random.default_rng(seed)
    n = int(0.08 * SR)
    t = np.arange(n) / SR
    f0 = 1900.0 if high else 1500.0
    x = rng.standard_normal(n) * np.exp(-t / 0.0025) * 0.4
    k = np.exp(-np.arange(24) / 5.0)
    x = np.convolve(x, k / k.sum(), mode="same")
    x += 0.5 * np.sin(2 * np.pi * f0 * t) * np.exp(-t / 0.012)
    return x


def onepole_lp(x, fc):
    """A gentle low-pass (one-pole magnitude response, zero phase) done in the frequency domain."""
    n = len(x)
    nfft = 1 << (n - 1).bit_length()
    f = np.fft.rfftfreq(nfft, 1 / SR)
    h = 1 / np.sqrt(1 + (f / fc) ** 2)
    return np.fft.irfft(np.fft.rfft(x, nfft) * h, nfft)[:n]


def reverb(x, secs=1.8, mix=0.3, seed=7):
    rng = np.random.default_rng(seed)
    n = int(secs * SR)
    t = np.arange(n) / SR
    outs = []
    for ch in range(2):
        ir = rng.standard_normal(n) * np.exp(-t * 6.9 / secs)
        k = np.exp(-np.arange(32) / 7.0)
        ir = np.convolve(ir, k / k.sum(), mode="same")
        ir[: int(0.018 * SR)] = 0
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
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    N = int(round(dur * SR))
    beat = dur / 64.0
    t_stores = W(3, "dark") - 0.05            # the dark stores switch on: the pulse joins
    t_catch = W(8, "catch") - 0.05            # the piano stops, a drone, the pad darkens
    t_open = L(10) - 0.1                      # Blinkit: it opens again
    t_lift = L(13)                            # the pulse lifts away
    x = np.zeros(N + int(3 * SR))
    pad = np.zeros_like(x)
    low = np.zeros_like(x)
    clk = np.zeros_like(x)

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    def silent(t0):
        return t_catch <= t0 < t_catch + 2 * beat

    seed = 1
    for bar, ch in enumerate(CHORDS):
        tb = bar * 4 * beat
        tones = TONES[ch]
        for k, idx in enumerate([0, 1, 2, 3, 2, 1, 2, 3]):          # eighth-note arpeggio, an octave up
            t0 = tb + k * beat / 2
            if silent(t0):
                continue
            put(x, epiano(hz(tones[idx]) * 2, 0.045 * (1.0 if k % 2 == 0 else 0.75)), t0)
        for (b, note, ln) in MEL[bar]:
            t0 = tb + b * beat
            if silent(t0):
                continue
            put(x, epiano(hz(note), 0.085), t0)
        for nm in tones[:3]:
            put(pad, pad_note(hz(nm), 4 * beat, 0.02), tb)
        if t_stores - 4 * beat < tb + 4 * beat and tb < t_lift:           # the low pulse on beats 1 and 3
            for bb in (0, 2):
                t0 = tb + bb * beat
                if t_stores <= t0 < t_lift:
                    put(low, pad_note(hz(BASS[ch]), 1.2 * beat, 0.07, attack=0.03, release=0.4), t0)
        for bb in range(4):                                               # the clock
            put(clk, tick(bb % 2 == 0, seed) * 0.022, tb + bb * beat)
            seed += 1
    # the catch: a low drone (D1 + A1), from the catch to Blinkit's line
    nd = int((t_open - t_catch) * SR)
    tt = np.arange(nd) / SR
    drone = (np.sin(2 * np.pi * hz("D2") * tt) + 0.5 * np.sin(2 * np.pi * hz("A2") * tt)) * 0.05
    drone *= np.minimum(1.0, tt / 0.3) * np.minimum(1.0, (tt[-1] - tt) / 0.6)
    put(low, drone, t_catch)
    # loop: what rings past the end wraps onto the start
    for buf in (x, pad, low, clk):
        buf[:len(buf) - N] += buf[N:]
    x, pad, low, clk = x[:N], pad[:N], low[:N], clk[:N]
    # darken the pad and the piano between the catch and Blinkit (cross-fade to a low-passed copy)
    ts = np.arange(N) / SR
    dark = np.clip((ts - t_catch) / 0.3, 0, 1) * np.clip((t_open + 0.5 - ts) / 0.5, 0, 1)
    mel = x + pad
    mel = mel * (1 - dark) + onepole_lp(mel, 700.0) * dark * 1.3
    mix = onepole_lp(mel + low + clk, 6000.0)
    st = reverb(mix)
    peak = np.abs(st).max()
    st *= 0.5 / max(peak, 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, beat {beat:.3f} s ({60 / beat:.1f} bpm), stores {t_stores:.2f}, catch {t_catch:.2f}, open {t_open:.2f}")


if __name__ == "__main__":
    main()
