"""The film's score, synthesised here (nothing to license): the fortune teller's booth at a night fair. A slow
waltz in D minor: a low plucked bass on the first beat, a soft reed-organ (harmonium) chord on beats two and three,
and a music box picking out the tune over a quiet organ drone. All of it is sines, simple harmonic stacks and
filtered noise.

  python3 films/130_extended_warranty/make_score.py      -> audio/score.wav (48 kHz stereo, exactly the film's length)

The film's length is split into an even number of 3/4 bars (about 98 bpm), so the tune ends where it began and the
Short loops seamlessly: the last bar is A7, leading back to the first Dm. On "That's the catch" (line 6) the waltz
stops but for the drone and one low bell, until line 7; when the ball rolls (line 5) a soft shimmer rises; from the
lesson (line 10) to the loop line the waltz turns to D major (the warm part), and the last two bars fall back to the
minor (Gm, A7). Timing comes from scene.py (audio/timing.json + words.json), so a new voice re-times it.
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


MINOR = ["Dm", "Dm", "Gm", "A7", "Dm", "Bb", "Gm", "A7", "Dm", "F", "Gm", "A7", "Bb", "Gm", "Em7b5", "A7"]
MAJOR = ["D", "G", "D", "A7", "D", "G", "Bm", "A7"]
CHORD = {"Dm": ["D3", "F3", "A3"], "Gm": ["G3", "Bb3", "D4"], "A7": ["G3", "C#4", "E4"], "Bb": ["F3", "Bb3", "D4"],
         "F": ["F3", "A3", "C4"], "Em7b5": ["G3", "Bb3", "D4"], "D": ["F#3", "A3", "D4"], "G": ["G3", "B3", "D4"],
         "Bm": ["F#3", "B3", "D4"]}
BASS = {"Dm": "D2", "Gm": "G1", "A7": "A1", "Bb": "Bb1", "F": "F2", "Em7b5": "E2", "D": "D2", "G": "G1", "Bm": "B1"}
TUNE = {"Dm": ["A4", "F4", "D5"], "Gm": ["Bb4", "G4", "D5"], "A7": ["C#5", "E5", "G4"], "Bb": ["D5", "Bb4", "F4"],
        "F": ["C5", "A4", "F4"], "Em7b5": ["Bb4", "G4", "E4"], "D": ["F#4", "A4", "D5"], "G": ["B4", "D5", "G4"],
        "Bm": ["D5", "B4", "F#4"]}


def musicbox(freq, amp, seed=0, decay=0.9):
    """A music-box tine: bright fundamental, a few inharmonic partials, a tiny click."""
    n = int(decay * 2.5 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.sin(2 * np.pi * freq * t) * np.exp(-t / decay)
    x += 0.4 * np.sin(2 * np.pi * freq * 3.0 * t + rng.uniform(0, 6.28)) * np.exp(-t / (decay * 0.3))
    x += 0.18 * np.sin(2 * np.pi * freq * 5.93 * t + rng.uniform(0, 6.28)) * np.exp(-t / (decay * 0.12))
    x += 0.06 * rng.standard_normal(n) * np.exp(-t / 0.004)
    return x * np.minimum(1.0, t / 0.0015) * amp


def reed(freqs, dur, amp, seed=0, attack=0.06, trem=5.2):
    """A soft reed organ chord: a few harmonics per note (1/n), gentle tremolo, quick attack, soft release."""
    n = int((dur + 0.5) * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    for f in freqs:
        ph = rng.uniform(0, 6.28)
        for k in range(1, 7):
            x += np.sin(2 * np.pi * f * k * t + ph * k) / k ** 1.3
    x *= 1 + 0.12 * np.sin(2 * np.pi * trem * t)
    env = np.minimum(1.0, t / attack)
    nd = int(dur * SR)
    env[nd:] *= np.exp(-(t[nd:] - dur) / 0.12)
    return x / (2.5 * len(freqs)) * env * amp


def pluck(freq, amp):
    """A low plucked bass: sine + a little second harmonic, fast decay."""
    n = int(1.2 * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * freq * t) + 0.35 * np.sin(4 * np.pi * freq * t) * np.exp(-t / 0.12)
    return x * np.minimum(1.0, t / 0.005) * np.exp(-t / 0.45) * amp


def drone(freqs, n, amp, seed=0):
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    for f in freqs:
        for det in (-0.002, 0.002):
            x += np.sin(2 * np.pi * f * (1 + det) * t + rng.uniform(0, 6.28))
            x += 0.25 * np.sin(4 * np.pi * f * (1 + det) * t + rng.uniform(0, 6.28))
    return x / (2 * len(freqs)) * amp


def bell(freq, amp, seed=0, decay=2.0):
    n = int(decay * 2.2 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.sin(2 * np.pi * freq * t) * np.exp(-t / decay)
    x += 0.4 * np.sin(2 * np.pi * freq * 2.76 * t + rng.uniform(0, 6.28)) * np.exp(-t / (decay * 0.35))
    x += 0.15 * np.sin(2 * np.pi * freq * 5.4 * t + rng.uniform(0, 6.28)) * np.exp(-t / (decay * 0.12))
    return x * np.minimum(1.0, t / 0.002) * amp


def shimmer(dur, amp, seed=0):
    """Rising airy shimmer: band-passed noise sweeping up, swelling in."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = rng.standard_normal(n)
    nfft = 1 << (n - 1).bit_length()
    f = np.fft.rfftfreq(nfft, 1 / SR)
    h = np.exp(-((np.log(np.maximum(f, 1) / 5000.0)) ** 2) / 0.3)
    x = np.fft.irfft(np.fft.rfft(x, nfft) * h, nfft)[:n]
    x /= np.abs(x).max() + 1e-9
    return x * (t / dur) ** 2 * amp


def onepole_lp(x, fc):
    n = len(x)
    nfft = 1 << (n - 1).bit_length()
    f = np.fft.rfftfreq(nfft, 1 / SR)
    h = 1 / np.sqrt(1 + (f / fc) ** 2)
    return np.fft.irfft(np.fft.rfft(x, nfft) * h, nfft)[:n]


def reverb(x, secs=2.2, mix=0.3, seed=7):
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
    L, W = T.L, T.W
    dur = doc.duration
    N = int(round(dur * SR))
    nbars = max(2, int(round(dur / (3 * 60 / 98.0))))
    bar = dur / nbars
    beat = bar / 3
    t_stop0, t_stop1 = W(6, "catch") - 0.05, L(7) - 0.1       # the catch: drone and one low bell only
    t_roll = W(5, "Buyers") - 0.55                              # the ball rolls (scene.py t_go)
    warm0 = int(round(L(10) / bar))
    warm1 = nbars - 2
    chords = []
    for b in range(nbars):
        if b >= nbars - 2:
            chords.append(["Gm", "A7"][b - (nbars - 2)])
        elif warm0 <= b < warm1:
            chords.append(MAJOR[(b - warm0) % len(MAJOR)])
        else:
            chords.append(MINOR[b % len(MINOR)])
    assert chords[-1] == "A7" and chords[0] == "Dm"
    x = np.zeros(N + int(5 * SR))
    box, organ, low, air = (np.zeros_like(x) for _ in range(4))

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    def stopped(t0):
        return t_stop0 - 0.01 <= t0 < t_stop1 - 0.01

    seed = 1
    for b, ch in enumerate(chords):
        tb = b * bar
        warm = warm0 <= b < warm1
        if not stopped(tb):
            put(low, pluck(hz(BASS[ch]), 0.2), tb)
        for k in (1, 2):
            t0 = tb + k * beat
            if not stopped(t0):
                put(organ, reed([hz(nm) for nm in CHORD[ch]], beat * 0.55, 0.07 if k == 1 else 0.055, seed), t0)
            seed += 1
        # the music box: the tune's three notes a bar (an octave up in the warm part), resting every 4th bar
        if b % 4 == 3 and not warm:
            notes = [TUNE[ch][0]]
        else:
            notes = TUNE[ch]
        for i, nm in enumerate(notes):
            t0 = tb + i * beat
            if stopped(t0):
                continue
            f = hz(nm) * (2 if warm else 1)
            put(box, musicbox(f, 0.07 if i == 0 else 0.05, seed, decay=1.0 if i == 0 else 0.7), t0)
            seed += 1
    put(box, bell(hz("D3"), 0.12, 900, decay=2.4), t_stop0)                 # the one low bell under the catch
    put(air, shimmer(0.9, 0.05, 901), t_roll - 0.3)
    dr = drone([hz("D2"), hz("A2")], len(x), 0.05, 902)
    for buf in (box, organ, low, air):                                     # loop: what rings past the end wraps
        buf[:len(buf) - N] += buf[N:]
    box, organ, low, air, dr = box[:N], organ[:N], low[:N], air[:N], dr[:N]
    mixd = onepole_lp(box + air, 7000.0) + onepole_lp(organ, 2600.0) + onepole_lp(low + dr, 800.0)
    st = reverb(mixd)
    peak = np.abs(st).max()
    st *= 0.5 / max(peak, 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 3/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), stop {t_stop0:.2f}-{t_stop1:.2f}, "
          f"warm bars {warm0}-{warm1 - 1}")


if __name__ == "__main__":
    main()
