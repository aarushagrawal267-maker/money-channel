"""The film's score, synthesised here (nothing to license): a post office lobby after hours. A slow lounge groove in
F major, 4/4 at about 86 bpm: an electric piano (sine tines with a soft bell and a gentle tremolo) comping on beat 1
and the 'and' of 2, a walking upright bass on the quarters, brushes on the snare (filtered noise swishes, a light
accent on 2 and 4), a warm pad, and the lobby clock ticking on every beat. All of it is sines, simple harmonic
stacks and filtered noise.

  python3 films/133_social_security_62_vs_70/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)

The film's length is split into a whole number of 4/4 bars, so the music ends where it began and the Short loops
seamlessly: the chords run Fmaj7 Dm7 Gm7 C7 and the last bar is C7, leading back to the first Fmaj7. Under line 8
("for those eight years, you collect nothing") the band drops out: only the clock, the pad and one long bass note
(the empty years); it comes back on "Add up every check" (line 9). Timing comes from scene.py (audio/timing.json +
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
BPM = 86.0


def hz(name):
    """'A4', 'C#5', 'Bb3' -> Hz (equal temperament)."""
    names = {"C": -9, "D": -7, "E": -5, "F": -4, "G": -2, "A": 0, "B": 2}
    n = names[name[0]]
    rest = name[1:]
    if rest[0] in "#b":
        n += 1 if rest[0] == "#" else -1
        rest = rest[1:]
    return A4 * 2 ** ((n + 12 * (int(rest) - 4)) / 12)


MAIN = ["Fmaj7", "Dm7", "Gm7", "C7"]
CHORD = {"Fmaj7": ["A3", "C4", "E4", "F4"], "Dm7": ["F3", "A3", "C4", "D4"], "Gm7": ["F3", "Bb3", "D4", "G4"],
         "C7": ["E3", "Bb3", "C4", "G4"]}
WALK = {"Fmaj7": ["F2", "A2", "C3", "E3"], "Dm7": ["D2", "F2", "A2", "C3"], "Gm7": ["G2", "Bb2", "D3", "F3"],
        "C7": ["C2", "E2", "G2", "Bb2"]}
ROOT_ = {"Fmaj7": "F1", "Dm7": "D2", "Gm7": "G1", "C7": "C2"}


def epiano(freq, dur, amp, seed=0):
    """Electric piano: a sine tine with soft 2nd/3rd partials, a short metallic bell at the attack, gentle tremolo."""
    n = int((dur + 1.2) * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    ph = rng.uniform(0, 6.28)
    x = np.sin(2 * np.pi * freq * t + ph) * np.exp(-t / 1.3)
    x += 0.28 * np.sin(4 * np.pi * freq * t) * np.exp(-t / 0.5)
    x += 0.08 * np.sin(6 * np.pi * freq * t) * np.exp(-t / 0.25)
    x += 0.16 * np.sin(2 * np.pi * freq * 7.1 * t) * np.exp(-t / 0.03)
    x *= 1 + 0.12 * np.sin(2 * np.pi * 4.6 * t + ph)
    env = np.minimum(1.0, t / 0.004)
    nd = int(dur * SR)
    env[nd:] *= np.exp(-(t[nd:] - dur) / 0.15)
    return x * env * amp


def upright(freq, dur, amp):
    """A plucked upright bass note: sine + 2nd and 3rd harmonics, a thump at the attack, medium decay."""
    n = int((dur + 0.3) * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * freq * t) + 0.45 * np.sin(4 * np.pi * freq * t) * np.exp(-t / 0.25) \
        + 0.15 * np.sin(6 * np.pi * freq * t) * np.exp(-t / 0.12)
    env = np.minimum(1.0, t / 0.006) * np.exp(-t / (dur * 1.2))
    nd = int(dur * SR)
    env[nd:] *= np.exp(-(t[nd:] - dur) / 0.06)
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
    env = np.minimum(1.0, t / 0.4)
    nd = int(dur * SR)
    env[nd:] *= np.exp(-(t[nd:] - dur) / 0.3)
    return x / (3.0 * len(freqs)) * env * amp


def band(x, lo, hi):
    n = len(x)
    nfft = 1 << (n - 1).bit_length()
    f = np.fft.rfftfreq(nfft, 1 / SR)
    m = ((f >= lo) & (f <= hi)).astype(float)
    return np.fft.irfft(np.fft.rfft(x, nfft) * m, nfft)[:n]


def brush(dur, amp, seed=0, accent=False):
    """A brush on the snare: a swish of band-passed noise (accent: a sharper tap at the start)."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = band(rng.standard_normal(n), 2500, 9000)
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 2 * 0.5
    if accent:
        env += np.exp(-t / 0.03)
    return x * env * amp


def tick(amp, seed=0):
    """The lobby clock: a very short band of high noise plus a tiny wooden knock."""
    n = int(0.04 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.diff(np.concatenate([[0], rng.standard_normal(n)])) * np.exp(-t / 0.004)
    x += 0.6 * np.sin(2 * np.pi * 1900 * t) * np.exp(-t / 0.006)
    return x * amp


def onepole_lp(x, fc):
    n = len(x)
    nfft = 1 << (n - 1).bit_length()
    f = np.fft.rfftfreq(nfft, 1 / SR)
    h = 1 / np.sqrt(1 + (f / fc) ** 2)
    return np.fft.irfft(np.fft.rfft(x, nfft) * h, nfft)[:n]


def reverb(x, secs=2.0, mix=0.26, seed=7):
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
    nbars = max(4, int(round(dur / (4 * 60 / BPM))))
    bar = dur / nbars
    beat = bar / 4
    t_q0, t_q1 = W(8, "those") - 0.1, W(9, "Add") - 0.05            # the empty years: the band drops out
    chords = [MAIN[b % 4] for b in range(nbars)]
    chords[-1] = "C7"
    assert chords[0] == "Fmaj7" and chords[-1] == "C7"
    x = np.zeros(N + int(5 * SR))
    ep, bs, pd, br, tk = (np.zeros_like(x) for _ in range(5))

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    seed = 1
    swing = beat * 0.16                                                   # a lazy swing on the off-beats
    for b, ch in enumerate(chords):
        tb = b * bar
        put(pd, pad([hz(nm) for nm in CHORD[ch]], bar * 0.98, 0.045, seed), tb)
        for k in range(4):                                                # the clock, every beat, always
            put(tk, tick(0.05 if k % 2 == 0 else 0.035, seed + k), tb + k * beat)
        if t_q0 <= tb < t_q1:                                            # one long note through the empty years
            put(bs, upright(hz(ROOT_[ch]), bar * 0.95, 0.12), tb)
        for k in range(4):
            t0 = tb + k * beat
            if t_q0 <= t0 < t_q1:
                continue
            if k == 3:                                                    # approach the next root from a half step
                put(bs, upright(hz(WALK[chords[(b + 1) % nbars]][0]) * 2 ** (-1 / 12), beat * 0.85, 0.13), t0)
            else:
                put(bs, upright(hz(WALK[ch][k]), beat * 0.85, 0.15 if k == 0 else 0.13), t0)
            put(br, brush(beat * 0.9, 0.05, seed, accent=(k % 2 == 1)), t0)
            seed += 1
        for (bt, ln, am) in ((0.0, beat * 1.4, 0.05), (1.5, beat * 1.2, 0.04)):
            t0 = tb + bt * beat + (swing if bt % 1 else 0.0)
            if t_q0 <= t0 < t_q1:
                continue
            for nm in CHORD[ch]:
                put(ep, epiano(hz(nm), ln, am, seed), t0 + 0.006 * CHORD[ch].index(nm))
                seed += 1
    for buf in (ep, bs, pd, br, tk):                                     # loop: what rings past the end wraps
        buf[:len(buf) - N] += buf[N:]
    ep, bs, pd, br, tk = ep[:N], bs[:N], pd[:N], br[:N], tk[:N]
    mixd = onepole_lp(ep, 4200.0) + onepole_lp(pd, 2000.0) + onepole_lp(bs, 900.0) + br * 0.9 + onepole_lp(tk, 9000.0)
    st = reverb(mixd)
    peak = np.abs(st).max()
    st *= 0.5 / max(peak, 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), quiet {t_q0:.2f}-{t_q1:.2f}; "
          f"chords {' '.join(chords)}")


if __name__ == "__main__":
    main()
