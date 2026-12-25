"""The film's score, synthesised here (nothing to license): a jukebox in an empty soda fountain after closing. A soft
vibraphone (mallet partials, a slow motor tremolo) plays a doo-wop progression in a gentle shuffle, an upright bass
walks under it and brushes keep time on a snare. All of it is synthesised from sines and filtered noise.

  python3 films/127_ray_kroc/make_score.py      -> audio/score.wav (48 kHz stereo, exactly the film's length)

The film's length is split into 64 even beats (16 bars), so the tune ends where it began and the Short loops
seamlessly (C Am F G | C Am F G | F G C Am | Dm G C G, the last G leading back to the first C). On "The twist" the
band stops for two beats (a stop-time break: one bass note, one vibraphone chord); from "closed" to the end of that
line it plays darker (low-passed); on "Today" it opens up again. Timing comes from scene.py (audio/timing.json +
words.json), so a new voice re-times it. mix_soundtrack.py ducks it under the voice."""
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


CHORDS = ["C", "Am", "F", "G", "C", "Am", "F", "G", "F", "G", "C", "Am", "Dm", "G", "C", "G7"]
VOICE = {"C": ["E4", "G4", "C5"], "Am": ["E4", "A4", "C5"], "F": ["F4", "A4", "C5"], "G": ["D4", "G4", "B4"],
         "Dm": ["D4", "F4", "A4"], "G7": ["D4", "F4", "B4"]}
WALK = {"C": ["C2", "E2", "G2", "A2"], "Am": ["A1", "C2", "E2", "G2"], "F": ["F1", "A1", "C2", "D2"],
        "G": ["G1", "B1", "D2", "F2"], "Dm": ["D2", "F2", "A2", "C2"], "G7": ["G1", "B1", "D2", "B1"]}
MEL = [   # one bar per chord: (beat in bar, note, length in beats)
    [(0, "G5", 1.5), (2, "E5", 1.5)],
    [(0, "C5", 1.0), (1.67, "E5", 1.0), (3, "A5", 1.0)],
    [(0, "A5", 1.5), (2, "F5", 1.0), (3, "C5", 1.0)],
    [(0, "D5", 2.0), (3, "B4", 1.0)],
    [(0, "G5", 1.5), (2, "E5", 1.0), (3, "G5", 1.0)],
    [(0, "A5", 1.5), (2, "E5", 1.5)],
    [(0, "F5", 1.0), (1.67, "A5", 1.0), (3, "C6", 1.0)],
    [(0, "B5", 2.0), (3, "G5", 1.0)],
    [(0, "A5", 1.5), (2, "C6", 1.5)],
    [(0, "B5", 1.0), (1.67, "G5", 1.0), (3, "D5", 1.0)],
    [(0, "E5", 1.5), (2, "G5", 1.5)],
    [(0, "C5", 2.0), (3, "E5", 1.0)],
    [(0, "F5", 1.5), (2, "A5", 1.0), (3, "F5", 1.0)],
    [(0, "D5", 1.5), (2, "B4", 1.5)],
    [(0, "C5", 1.5), (2, "E5", 1.0), (3, "G5", 1.0)],
    [(0, "F5", 1.0), (1.67, "D5", 1.0), (3, "B4", 1.0)],
]


def vibes(freq, dur, amp, seed=0):
    """A vibraphone note: fundamental + the bar's 4th partial, a mallet tick, the motor's slow tremolo."""
    n = int((dur + 2.2) * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.sin(2 * np.pi * freq * t) * np.exp(-t / 1.6)
    x += 0.22 * np.sin(2 * np.pi * freq * 3.98 * t + rng.uniform(0, 6.28)) * np.exp(-t / 0.35)
    x += 0.05 * np.sin(2 * np.pi * freq * 9.9 * t) * np.exp(-t / 0.06)
    tick = rng.standard_normal(n) * np.exp(-t / 0.004) * 0.08
    x += np.convolve(tick, np.ones(12) / 12, mode="same")
    trem = 1 - 0.22 * (0.5 + 0.5 * np.sin(2 * np.pi * 4.6 * t))
    nd = int(dur * SR)
    env = np.minimum(1.0, t / 0.002)
    env[nd:] *= np.exp(-(t[nd:] - dur) / 0.25)                       # damped by the pedal
    return x * trem * env * amp


def bass(freq, dur, amp, seed=0):
    """An upright bass pluck: a little pitch drop at the attack, the second harmonic, a woody decay."""
    n = int((dur + 0.6) * SR)
    t = np.arange(n) / SR
    f = freq * (1 + 0.02 * np.exp(-t / 0.02))
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) + 0.45 * np.sin(2 * ph) * np.exp(-t / 0.18) + 0.12 * np.sin(3 * ph) * np.exp(-t / 0.08)
    env = np.minimum(1.0, t / 0.006) * np.exp(-t / 0.55)
    nd = int(dur * SR)
    env[nd:] *= np.exp(-(t[nd:] - dur) / 0.06)
    return x * env * amp


def brush(amp, seed=0, length=0.22):
    """A brush on a snare: band-limited noise, a soft swish."""
    n = int(length * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = rng.standard_normal(n)
    nfft = 1 << (n - 1).bit_length()
    f = np.fft.rfftfreq(nfft, 1 / SR)
    h = np.exp(-((np.log(np.maximum(f, 1) / 2600.0)) ** 2) / 0.5)
    x = np.fft.irfft(np.fft.rfft(x, nfft) * h, nfft)[:n]
    env = np.minimum(1.0, t / 0.025) * np.exp(-t / 0.07)
    return x / (np.abs(x).max() + 1e-9) * env * amp


def onepole_lp(x, fc):
    """A gentle low-pass (one-pole magnitude response, zero phase) done in the frequency domain."""
    n = len(x)
    nfft = 1 << (n - 1).bit_length()
    f = np.fft.rfftfreq(nfft, 1 / SR)
    h = 1 / np.sqrt(1 + (f / fc) ** 2)
    return np.fft.irfft(np.fft.rfft(x, nfft) * h, nfft)[:n]


def reverb(x, secs=1.8, mix=0.26, seed=7):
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
    t_stop = W(7, "twist") - 0.05             # "The twist": a two-beat stop-time break
    t_dark = W(8, "closed") - 0.05            # "closed": darker until the end of that line
    t_open = E(8) + 0.2
    x = np.zeros(N + int(4 * SR))
    vib = np.zeros_like(x)
    low = np.zeros_like(x)
    drum = np.zeros_like(x)

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    # the break starts on the beat nearest "The twist"
    b_stop = round(t_stop / beat)
    stop = (b_stop * beat, (b_stop + 2) * beat)

    def stopped(t0):
        return stop[0] - 0.01 <= t0 < stop[1] - 0.01

    seed = 1
    swing = beat * 2 / 3                       # the shuffle: the off-beat eighth falls 2/3 through the beat
    for bar, ch in enumerate(CHORDS):
        tb = bar * 4 * beat
        for k in range(4):                                           # walking bass, one note a beat
            t0 = tb + k * beat
            if stopped(t0) and abs(t0 - stop[0]) > 0.02:
                continue
            put(low, bass(hz(WALK[ch][k]), 0.9 * beat if not stopped(t0) else 1.8 * beat, 0.10, seed), t0)
            seed += 1
        for k in range(4):                                           # brushes: every beat, the shuffle in between
            t0 = tb + k * beat
            if stopped(t0):
                continue
            put(drum, brush(0.05 if k % 2 == 0 else 0.075, seed), t0)
            put(drum, brush(0.03, seed + 500, 0.12), t0 + swing)
            seed += 1
        for k in (1, 3):                                             # vibes chords on 2 and 4 (a triplet pickup on 4)
            t0 = tb + k * beat
            if stopped(t0):
                continue
            for i, nm in enumerate(VOICE[ch]):
                put(vib, vibes(hz(nm), 0.55 * beat, 0.042, seed + i), t0)
            seed += 3
        for (b, note, ln) in MEL[bar]:
            t0 = tb + b * beat
            if stopped(t0):
                continue
            put(x, vibes(hz(note), ln * beat, 0.075, seed), t0)
            seed += 1
    for i, nm in enumerate(VOICE["Am"]):                             # the break's one chord
        put(vib, vibes(hz(nm), 1.8 * beat, 0.05, 700 + i), stop[0])
    # loop: what rings past the end wraps onto the start
    for buf in (x, vib, low, drum):
        buf[:len(buf) - N] += buf[N:]
    x, vib, low, drum = x[:N], vib[:N], low[:N], drum[:N]
    ts = np.arange(N) / SR
    dark = np.clip((ts - t_dark) / 0.3, 0, 1) * np.clip((t_open + 0.4 - ts) / 0.4, 0, 1)
    band = x + vib + drum
    band = band * (1 - dark) + onepole_lp(band, 700.0) * dark * 1.25
    mix = onepole_lp(band + low, 4200.0)
    st = reverb(mix)
    peak = np.abs(st).max()
    st *= 0.5 / max(peak, 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, beat {beat:.3f} s ({60 / beat:.1f} bpm), stop {stop[0]:.2f}-{stop[1]:.2f}, dark {t_dark:.2f}-{t_open:.2f}")


if __name__ == "__main__":
    main()
