"""The film's score, synthesised here (nothing to license): a garden at night. A plucked string (a koto-like harp,
built from decaying harmonics and a soft noise pluck) plays a D-major pentatonic arpeggio over a warm pad; a low
string pulse joins when the term light starts to run; soft glass chimes ring when each lantern's light runs down its
path.

  python3 films/126_term_vs_whole/make_score.py      -> audio/score.wav (48 kHz stereo, exactly the film's length)

The film's length is split into 64 even beats (16 bars), so the tune ends where it began and the Short loops
seamlessly (D Bm G A | D Bm G A | Em G D A | Bm G Asus A, the last A leading back to the first D). On "Outlive it"
the pluck stops for two beats and the pad darkens until the gold light starts; on "So which is better?" the pluck
rests for two beats (a breath before the question); on the last line the pulse lifts away, so the final bar matches
the first. Timing comes from scene.py (audio/timing.json + words.json), so a new voice re-times it.
mix_soundtrack.py ducks it under the voice."""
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


CHORDS = ["D", "Bm", "G", "A", "D", "Bm", "G", "A", "Em", "G", "D", "A", "Bm", "G", "Asus", "A"]
TONES = {"D": ["D3", "F#3", "A3", "D4"], "Bm": ["B2", "D3", "F#3", "B3"], "G": ["G2", "B2", "D3", "G3"],
         "A": ["A2", "C#3", "E3", "A3"], "Em": ["E3", "G3", "B3", "E4"], "Asus": ["A2", "D3", "E3", "A3"]}
BASS = {"D": "D2", "Bm": "B1", "G": "G1", "A": "A1", "Em": "E2", "Asus": "A1"}
ARP = {"D": ["D4", "F#4", "A4", "B4"], "Bm": ["B3", "D4", "F#4", "A4"], "G": ["G3", "B3", "D4", "E4"],
       "A": ["A3", "C#4", "E4", "F#4"], "Em": ["E4", "G4", "B4", "D5"], "Asus": ["A3", "D4", "E4", "A4"]}
MEL = [   # one bar per chord: (beat in bar, note)
    [(0, "F#5"), (2, "A5"), (3, "F#5")],
    [(0, "D5"), (2, "F#5")],
    [(0, "B4"), (1.5, "D5"), (2, "E5")],
    [(0, "C#5"), (2, "E5")],
    [(0, "F#5"), (2, "A5"), (3, "B5")],
    [(0, "A5"), (2, "F#5")],
    [(0, "E5"), (1.5, "D5"), (2, "B4")],
    [(0, "C#5"), (2, "A4")],
    [(0, "B4"), (2, "E5")],
    [(0, "D5"), (2, "B4")],
    [(0, "A4"), (1.5, "D5"), (2, "F#5")],
    [(0, "E5"), (2, "C#5")],
    [(0, "D5"), (2, "F#5")],
    [(0, "E5"), (2, "D5")],
    [(0, "D5"), (2, "E5")],
    [(0, "C#5"), (2, "E5")],
]


def pluck(freq, amp, seed=0):
    """A plucked string: harmonics with their own decays (high ones die first), slight inharmonicity, a soft noise
    pluck at the attack and a little body resonance."""
    n = int(3.0 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    tau0 = float(np.clip(1.6 * (220.0 / freq) ** 0.5, 0.45, 2.4))
    for k in range(1, 12):
        fk = freq * k * (1 + 0.0004 * k * k)
        if fk > 7000:
            break
        ak = (1.0 / k ** 1.15) * (1.0 if k % 2 else 0.8)
        x += ak * np.sin(2 * np.pi * fk * t + rng.uniform(0, 6.28)) * np.exp(-t * k ** 0.8 / tau0)
    noise = rng.standard_normal(n) * np.exp(-t / 0.006) * 0.25
    kern = np.exp(-np.arange(32) / 6.0)
    x += np.convolve(noise, kern / kern.sum(), mode="same")
    env = np.minimum(1.0, t / 0.003)
    return x * env * amp


def chime(freq, amp, seed=0):
    """A soft glass chime: inharmonic partials, long ring."""
    n = int(3.5 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    for ratio, a, tau in ((1.0, 1.0, 1.6), (2.76, 0.35, 0.8), (5.40, 0.12, 0.35)):
        x += a * np.sin(2 * np.pi * freq * ratio * t + rng.uniform(0, 6.28)) * np.exp(-t / tau)
    return x * np.minimum(1.0, t / 0.002) * amp


def pad_note(freq, dur, amp, attack=0.9, release=1.4):
    n = int((dur + release) * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for det, a in ((-0.0035, 0.5), (0.0, 1.0), (0.0032, 0.5)):
        x += a * np.sin(2 * np.pi * freq * (1 + det) * t)
    x += 0.12 * np.sin(2 * np.pi * freq * 2 * t)
    env = np.minimum(1.0, t / attack)
    nd = int(dur * SR)
    env[nd:] *= np.exp(-(t[nd:] - dur) / (release / 3))
    return x * env * amp / 2.2


def onepole_lp(x, fc):
    """A gentle low-pass (one-pole magnitude response, zero phase) done in the frequency domain."""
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
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    N = int(round(dur * SR))
    beat = dur / 64.0
    t_pulse = W(4, "covers") - 0.05           # the term light starts to run: the pulse joins
    t_dark = L(5) - 0.05                      # "Outlive it": the pluck stops, the pad darkens
    t_open = W(6, "lasts") - 0.15             # the gold light runs: it opens again
    t_breath = L(10)                          # "So which is better?": a breath
    t_lift = L(14)                            # the pulse lifts away
    chimes = [(W(4, "covers"), ["D6", "A5", "F#5", "D5"]), (W(6, "lasts") - 0.1, ["A5", "B5", "D6", "F#6", "A6"]),
              (W(13, "fits") - 0.05, ["D6", "F#6", "A6"])]
    x = np.zeros(N + int(4 * SR))
    pad = np.zeros_like(x)
    low = np.zeros_like(x)
    bell = np.zeros_like(x)

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    def silent(t0):
        return t_dark <= t0 < t_dark + 2 * beat or t_breath <= t0 < t_breath + 2 * beat

    seed = 1
    for bar, ch in enumerate(CHORDS):
        tb = bar * 4 * beat
        for k, idx in enumerate([0, 1, 2, 3, 2, 1, 2, 3]):          # eighth-note arpeggio
            t0 = tb + k * beat / 2
            if silent(t0):
                continue
            put(x, pluck(hz(ARP[ch][idx]), 0.05 * (1.0 if k % 2 == 0 else 0.7), seed), t0)
            seed += 1
        for (b, note) in MEL[bar]:
            t0 = tb + b * beat
            if silent(t0):
                continue
            put(x, pluck(hz(note), 0.075, seed), t0)
            seed += 1
        for nm in TONES[ch][:3]:
            put(pad, pad_note(hz(nm), 4 * beat, 0.022), tb)
        for bb in (0, 2):                                            # the low pulse on beats 1 and 3
            t0 = tb + bb * beat
            if t_pulse <= t0 < t_lift:
                put(low, pad_note(hz(BASS[ch]), 1.3 * beat, 0.075, attack=0.03, release=0.5), t0)
    for (t0, notes) in chimes:
        for i, nm in enumerate(notes):
            put(bell, chime(hz(nm), 0.05, 900 + i), t0 + 0.09 * i)
    # loop: what rings past the end wraps onto the start
    for buf in (x, pad, low, bell):
        buf[:len(buf) - N] += buf[N:]
    x, pad, low, bell = x[:N], pad[:N], low[:N], bell[:N]
    ts = np.arange(N) / SR
    dark = np.clip((ts - t_dark) / 0.3, 0, 1) * np.clip((t_open + 0.4 - ts) / 0.4, 0, 1)
    mel = x + pad
    mel = mel * (1 - dark) + onepole_lp(mel, 650.0) * dark * 1.3
    mix = onepole_lp(mel + low + bell * 0.8, 5500.0)
    st = reverb(mix)
    peak = np.abs(st).max()
    st *= 0.5 / max(peak, 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, beat {beat:.3f} s ({60 / beat:.1f} bpm), pulse {t_pulse:.2f}, dark {t_dark:.2f}, open {t_open:.2f}, breath {t_breath:.2f}")


if __name__ == "__main__":
    main()
