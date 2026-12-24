"""The film's score, synthesised here (nothing to license): a music box left playing in a toy store's stockroom
after closing, over a soft warm pad.

  python3 films/124_toys_r_us/make_score.py      -> audio/score.wav (48 kHz stereo, exactly the film's length)

The film's length is split into 64 even beats (16 bars), so the tune ends where it began and the Short loops
seamlessly (A minor: Am F C G | Am F C E | Am F Dm E | Am F G E, the last E leading back to the first Am). A music
box (comb tines: a sine fundamental with a quick octave partial and a faint high mode, each with its own decay, a
small mechanical tick) plays an eighth-note arpeggio and a slow melody; a pad holds the chords. When the debt
lands (line 4) a low bass note joins and grows heavier with every bar the debt is carried; on "Chapter Eleven" the
box runs down (notes slow, sag in pitch and drop out for two beats) and comes back thinner; on the last line the
bass lifts away, so the final bar matches the first. Timing comes from scene.py (audio/timing.json + words.json),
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


CHORDS = ["Am", "F", "C", "G", "Am", "F", "C", "E", "Am", "F", "Dm", "E", "Am", "F", "G", "E"]
TONES = {"Am": ["A3", "C4", "E4", "A4"], "F": ["F3", "A3", "C4", "F4"], "C": ["C4", "E4", "G4", "C5"],
         "G": ["G3", "B3", "D4", "G4"], "E": ["E3", "G#3", "B3", "E4"], "Dm": ["D3", "F3", "A3", "D4"]}
BASS = {"Am": "A1", "F": "F1", "C": "C2", "G": "G1", "E": "E1", "Dm": "D2"}
# the melody, one bar per chord: (beat in bar, note, beats long)
MEL = [
    [(0, "E5", 1.5), (1.5, "D5", 0.5), (2, "C5", 1), (3, "B4", 1)],
    [(0, "A4", 2), (2, "C5", 1), (3, "F5", 1)],
    [(0, "E5", 1.5), (1.5, "D5", 0.5), (2, "C5", 1), (3, "G4", 1)],
    [(0, "B4", 2), (2, "D5", 1), (3, "G5", 1)],
    [(0, "E5", 1.5), (1.5, "D5", 0.5), (2, "C5", 1), (3, "B4", 1)],
    [(0, "A4", 2), (2, "C5", 1), (3, "A5", 1)],
    [(0, "G5", 1.5), (1.5, "E5", 0.5), (2, "C5", 1), (3, "E5", 1)],
    [(0, "D5", 2), (2, "B4", 1), (3, "G#4", 1)],
    [(0, "A4", 1.5), (1.5, "B4", 0.5), (2, "C5", 1), (3, "E5", 1)],
    [(0, "F5", 2), (2, "E5", 1), (3, "C5", 1)],
    [(0, "D5", 1.5), (1.5, "C5", 0.5), (2, "A4", 1), (3, "F4", 1)],
    [(0, "E4", 2), (2, "G#4", 1), (3, "B4", 1)],
    [(0, "C5", 1.5), (1.5, "B4", 0.5), (2, "A4", 1), (3, "E5", 1)],
    [(0, "F5", 1.5), (1.5, "E5", 0.5), (2, "D5", 1), (3, "C5", 1)],
    [(0, "B4", 1.5), (1.5, "C5", 0.5), (2, "D5", 1), (3, "B4", 1)],
    [(0, "G#4", 2), (2, "B4", 1), (3, "E5", 1)],
]


def tine(freq, amp, seed):
    """One music-box note: comb tine fundamental, a quick octave partial, a faint high mode, a mechanical tick."""
    n = int(2.6 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    tau = float(np.clip(1.9 * (520.0 / freq) ** 0.5, 0.7, 2.2))
    x = np.sin(2 * np.pi * freq * t) * np.exp(-t / tau)
    x += 0.22 * np.sin(2 * np.pi * 2.0 * freq * t + 0.4) * np.exp(-t / (tau * 0.22))
    x += 0.05 * np.sin(2 * np.pi * 5.4 * freq * t + 1.1) * np.exp(-t / 0.05)
    x += 0.35 * np.sin(2 * np.pi * freq * 1.0016 * t) * np.exp(-t / tau)      # a second tine, a hair sharp
    att = np.clip(t / 0.003, 0, 1)
    x *= att
    tick = rng.standard_normal(n) * np.exp(-t / 0.002) * 0.05
    k = np.exp(-np.arange(16) / 3.0)
    tick = np.convolve(tick, k / k.sum(), mode="same")
    return (x / 1.4 + tick) * amp


def pad_note(freq, dur, amp, attack=0.6, release=1.0):
    n = int((dur + release) * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for det, a in ((-0.003, 0.5), (0.0, 1.0), (0.0031, 0.5)):
        x += a * np.sin(2 * np.pi * freq * (1 + det) * t)
    x += 0.18 * np.sin(2 * np.pi * freq * 2 * t)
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


def reverb(x, secs=1.6, mix=0.28, seed=7):
    rng = np.random.default_rng(seed)
    n = int(secs * SR)
    t = np.arange(n) / SR
    outs = []
    for ch in range(2):
        ir = rng.standard_normal(n) * np.exp(-t * 6.9 / secs)
        k = np.exp(-np.arange(32) / 7.0)
        ir = np.convolve(ir, k / k.sum(), mode="same")
        ir[: int(0.015 * SR)] = 0
        ir /= np.sqrt((ir ** 2).sum())
        m = len(x) + n - 1
        nfft = 1 << (m - 1).bit_length()
        wet = np.fft.irfft(np.fft.rfft(x, nfft) * np.fft.rfft(ir, nfft), nfft)
        # the reverb tail past the end wraps to the start (the Short loops)
        full = wet[: len(x)].copy()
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
    t_debt = W(4, "borrowed") - 0.25          # the crates land
    t_run = W(8, "Chapter") - 0.02            # the box runs down
    t_back = t_run + 2 * beat + 0.4
    t_lift = L(12)                            # the bass lifts away
    x = np.zeros(N + int(3 * SR))
    bus_bass = np.zeros_like(x)
    pad = np.zeros_like(x)

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    def runout(t0):
        """Running down: (delay, pitch factor, amp factor, dropped?) of a note due at t0."""
        if t0 < t_run:
            return 0.0, 1.0, 1.0, False
        u = t0 - t_run
        if u < 2.0 * beat:
            drop = u > 1.1 * beat
            return 0.35 * u ** 1.6, 2 ** (-1.2 * u / (2 * beat) / 12 * 2), 1 - 0.5 * u / (2 * beat), drop
        if t0 < t_back + 3 * beat:
            return 0.0, 1.0, 0.7, False
        return 0.0, 1.0, 1.0, False

    seed = 1
    for bar, ch in enumerate(CHORDS):
        tb = bar * 4 * beat
        tones = TONES[ch]
        # eighth-note arpeggio (up and back), soft
        order = [0, 1, 2, 3, 2, 1, 2, 3]
        for k, idx in enumerate(order):
            t0 = tb + k * beat / 2
            d, pf, af, drop = runout(t0)
            if drop:
                continue
            f = hz(tones[idx]) * 2 * pf
            put(x, tine(f, 0.055 * af * (1.0 if k % 2 == 0 else 0.8), seed), t0 + d)
            seed += 1
        # melody
        for (b, note, ln) in MEL[bar]:
            t0 = tb + b * beat
            d, pf, af, drop = runout(t0)
            if drop:
                continue
            put(x, tine(hz(note) * pf, 0.11 * af, seed), t0 + d)
            seed += 1
        # pad: the chord, held for the bar (from the bar's start; the first bar's pad also sounds at the end, below)
        for nm in tones[:3]:
            put(pad, pad_note(hz(nm), 4 * beat, 0.022), tb)
        # the debt: a low bass under every bar it is carried, growing heavier
        if t_debt - 4 * beat < tb < t_lift:
            weight = min(1.0, max(0.25, (tb - t_debt) / (8 * 4 * beat) + 0.35))
            put(bus_bass, pad_note(hz(BASS[ch]), 4 * beat, 0.055 * weight, attack=0.15, release=0.6), max(tb, t_debt - 0.05))
    # the box's own winding thud when it runs down
    tt = np.arange(int(0.6 * SR)) / SR
    put(bus_bass, np.sin(2 * np.pi * 55 * tt) * np.exp(-tt / 0.18) * 0.12, t_run)
    # loop: what rings past the end wraps onto the start
    for buf in (x, pad, bus_bass):
        buf[:len(buf) - N] += buf[N:]
    mix = x[:N] + pad[:N] + bus_bass[:N]
    mix = onepole_lp(mix, 6500.0)
    st = reverb(mix)
    peak = np.abs(st).max()
    st *= 0.5 / max(peak, 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, beat {beat:.3f} s ({60 / beat:.1f} bpm), debt {t_debt:.2f}, run-down {t_run:.2f}")


if __name__ == "__main__":
    main()
