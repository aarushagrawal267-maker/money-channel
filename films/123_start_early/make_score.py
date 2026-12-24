"""The film's score, synthesised here (nothing to license): a quiet pipe-organ bed in a stone room.

  python3 films/123_start_early/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)

A principal stop (a fundamental and a few soft harmonics, a breathy chiff at each attack, two slightly detuned ranks)
plays held chords that change at the narration's line starts, timed from audio/timing.json through scene.py, so a new
voice re-times it by itself. On the build (lines 5-7) each pipe that slides up sounds its own note: taller pipes sound
lower, as on a real organ, so Maya's rank falls down a D-major arpeggio from A4 to D2 while the bed swells; Jake's
pipes play the same notes as her first six (his balances equal hers ten years earlier) and never reach her two deepest.
It ends on the opening chord at the opening level, so the Short loops. mix_soundtrack.py ducks it under the voice."""
import importlib.util
import pathlib
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / ".claude" / "skills" / "cinematic-film" / "scripts"))
import engine  # noqa: E402

SR = 48000
NOTE = {"D2": 73.42, "E2": 82.41, "F#2": 92.50, "G2": 98.00, "A2": 110.00, "B2": 123.47, "C#3": 138.59, "D3": 146.83,
        "E3": 164.81, "F#3": 185.00, "G3": 196.00, "A3": 220.00, "B3": 246.94, "C#4": 277.18, "D4": 293.66,
        "E4": 329.63, "F#4": 369.99, "G4": 392.00, "A4": 440.00}
HARM = [1.0, 0.42, 0.30, 0.16, 0.11, 0.06, 0.04, 0.025]


def organ(freq, dur, amp, attack=0.09, release=0.45, seed=0):
    """One held organ note: two detuned ranks of a principal stop, a chiff of filtered noise at the attack."""
    n = int((dur + release) * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    out = np.zeros(n)
    for det in (-0.0012, 0.0011):
        f = freq * (1 + det)
        ph = rng.uniform(0, 2 * np.pi, len(HARM))
        for k, a in enumerate(HARM):
            fk = f * (k + 1)
            if fk > 9000:
                break
            out += a * np.sin(2 * np.pi * fk * t + ph[k])
    out *= 0.5 / sum(HARM)
    env = np.ones(n)
    na = int(attack * SR)
    env[:na] = np.linspace(0, 1, na) ** 1.5
    nr = int(release * SR)
    env[-nr:] *= np.linspace(1, 0, nr) ** 2
    nd = int(dur * SR)
    env[nd:] = env[nd:] * 1.0
    chiff = rng.standard_normal(n) * np.exp(-t / 0.035) * 0.08
    k = np.exp(-np.arange(64) / 6.0)
    chiff = np.convolve(chiff, k / k.sum(), mode="same")
    return (out * env + chiff * (freq / 400.0) ** 0.3) * amp


def reverb(x, secs=2.6, mix=0.32, seed=3):
    """A stone room: convolution with decaying, slightly low-passed noise (separate left and right)."""
    rng = np.random.default_rng(seed)
    n = int(secs * SR)
    t = np.arange(n) / SR
    outs = []
    for ch in range(2):
        ir = rng.standard_normal(n) * np.exp(-t * 6.9 / secs)
        k = np.exp(-np.arange(24) / 5.0)
        ir = np.convolve(ir, k / k.sum(), mode="same")
        ir[: int(0.012 * SR)] = 0
        ir /= np.sqrt((ir ** 2).sum())
        m = len(x) + n - 1
        nfft = 1 << (m - 1).bit_length()
        wet = np.fft.irfft(np.fft.rfft(x, nfft) * np.fft.rfft(ir, nfft), nfft)[: len(x)]
        outs.append((1 - mix) * x + mix * wet * 2.2)
    return np.stack(outs, 1)


def main():
    doc = engine.Doc(HERE)
    spec = importlib.util.spec_from_file_location("scene", HERE / "scene.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    film = m.build_film(doc)
    clock = film._clock
    L, E = doc.L, doc.E
    dur = doc.duration
    x = np.zeros(int((dur + 3.0) * SR))

    def put(sig, t0):
        i = int(t0 * SR)
        if i < 0:
            sig = sig[-i:]
            i = 0
        j = min(len(x), i + len(sig))
        x[i:j] += sig[: j - i]

    def chord(names, t0, t1, amp, attack=0.35, release=0.9):
        for k, nm in enumerate(names):
            put(organ(NOTE[nm], max(0.1, t1 - t0), amp * (1.0 if k == 0 else 0.7), attack, release, seed=sum(map(ord, nm)) + k), t0)

    # the bed: chords on the line starts (soft)
    A = 0.050
    t_end = dur + 0.2
    chord(["D3", "A3", "D4", "F#4"], -0.5, clock.t_rw0 + 0.1, A, attack=0.01)            # the hook
    chord(["B2", "F#3", "B3", "D4"], L(3) - 0.1, clock.t_go - 0.3, A * 0.85)               # the console
    chord(["D3", "A3"], clock.t_go - 0.4, clock.t_end + 0.2, A * 0.7, attack=1.2)          # under the build
    # the build: every pipe sounds its note as it slides up (taller = lower)
    notes = {30: "A4", 35: "F#4", 40: "D4", 45: "A3", 50: "F#3", 55: "D3", 60: "A2", 65: "D2"}
    for who, start in (("maya", 25), ("jake", 35)):
        for a in m.AGES:
            if m.final_val(who, a) <= 0:
                continue
            begin = max(a - 5, start)
            tb = clock.t_at(begin + 0.01) if begin > 25 else clock.t_go
            nm = notes[a] if who == "maya" else notes[a - 10]
            amp = 0.055 * (1.0 if who == "maya" else 0.75) * (1 + 0.6 * (65 - a < 15))
            put(organ(NOTE[nm], max(0.3, clock.t_end + 0.5 - tb), amp, attack=0.06, release=1.0, seed=a + (0 if who == "maya" else 50)), tb)
    chord(["D2", "D3", "A3", "D4", "F#4"], clock.t_end, L(8) + 0.6, A * 1.25, attack=0.04, release=1.4)   # 65: full
    chord(["G2", "D3", "G3", "B3"], L(8) + 0.3, L(10), A * 0.8)
    chord(["E3", "G3", "B3"], L(10) - 0.1, L(11), A * 0.75)
    chord(["A2", "E3", "A3", "C#4"], L(11) - 0.1, L(12), A * 0.8)
    chord(["F#2", "D3", "A3", "D4"], L(12) - 0.1, L(13), A * 0.85)
    chord(["G2", "D3", "G3", "B3"], L(13) - 0.1, E(13) + 0.1, A * 0.9)
    chord(["A2", "E3", "A3", "C#4"], E(13), L(14) + 0.2, A * 0.8)
    chord(["D3", "A3", "D4", "F#4"], L(14) + 0.1, t_end, A, release=0.05)                 # home: the hook chord
    st = reverb(x)
    st = st[: int(dur * SR)]
    # the last 0.5 s fades into the first 0.5 s level (the loop): both are the hook chord, held
    peak = np.abs(st).max()
    st *= 0.5 / max(peak, 1e-9)
    out = HERE / "audio" / "score.wav"
    import wave
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s")


if __name__ == "__main__":
    main()
