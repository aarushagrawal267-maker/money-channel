"""The film's score and its location sound, synthesised here (nothing to license): a supercar atelier at night.

Music, in D minor at about 100 bpm (a whole number of bars over the film): a warm low pad (D2 A2 D3 F3, detuned
saw stacks through a soft low-pass, swelling once a bar), a pulsing eighth-note bass on D like an engine's heartbeat,
and a few piano-like struck notes (a sine with decaying partials and a hammer click) on a slow minor phrase; the pulse
drops out for the order book and the velvet rope (supply below demand: only the pad and the notes), then comes back
brighter (D major colour, F# instead of F) for the lesson. What rings past the end wraps to the start, so the Short
loops seamlessly.

Location sound (part of the same file, so the mixer ducks it with the music): an engine idling under the hook (frame 0
and the return at the end: a firing pulse at about 32 Hz with V12-like unevenness), and a short rev when each
rev-counter needle swings (lines 5 and 6: the firing frequency climbs and falls back).

Timing comes from scene.py (audio/timing.json + words.json), so a new voice re-times it.

  python3 films/135_ferrari_profit_per_car/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
"""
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
BPM = 100.0
NOTES = {"C": -9, "C#": -8, "D": -7, "D#": -6, "E": -5, "F": -4, "F#": -3, "G": -2, "G#": -1, "A": 0, "A#": 1, "B": 2}


def hz(name):
    n, octv = name[:-1], int(name[-1])
    return A4 * 2 ** ((NOTES[n] + 12 * (octv - 4)) / 12)


def onepole_lp(x, fc):
    nfft = 1 << (len(x) - 1).bit_length()
    f = np.fft.rfftfreq(nfft, 1 / SR)
    h = 1 / np.sqrt(1 + (f / fc) ** 4)
    return np.fft.irfft(np.fft.rfft(x, nfft) * h, nfft)[: len(x)]


def band(x, lo, hi):
    nfft = 1 << (len(x) - 1).bit_length()
    f = np.fft.rfftfreq(nfft, 1 / SR)
    h = ((f >= lo) & (f <= hi)).astype(float)
    return np.fft.irfft(np.fft.rfft(x, nfft) * h, nfft)[: len(x)]


def pad_chord(freqs, dur, amp, seed):
    """Detuned saw stacks, soft attack and release, a slow filter swell."""
    n = int((dur + 1.5) * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    for f in freqs:
        for det in (-0.08, 0.0, 0.08):
            ph = rng.uniform(0, 2 * np.pi)
            for k in range(1, 9):
                x += np.sin(2 * np.pi * f * (1 + det / 100) * k * t + ph * k) / k ** 1.3
    env = np.minimum(1, t / 0.6) * np.where(t < dur, 1.0, np.exp(-(t - dur) / 0.5))
    x = onepole_lp(x * env, 900.0)
    return x / max(1e-9, np.abs(x).max()) * amp


def bass_note(f, amp, seed):
    n = int(0.42 * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 2 * f * t) + 0.12 * np.sin(2 * np.pi * 3 * f * t)
    env = np.minimum(1, t / 0.006) * np.exp(-t / 0.16)
    return onepole_lp(x * env, 500.0) * amp


def piano(f, amp, seed):
    n = int(2.6 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    for k, (a, d) in enumerate(((1.0, 1.4), (0.42, 0.9), (0.22, 0.6), (0.12, 0.4), (0.06, 0.25)), start=1):
        x += a * np.sin(2 * np.pi * f * k * (1 + 0.0004 * k * k) * t) * np.exp(-t / d)
    click = band(rng.standard_normal(n), 1500, 6000) * np.exp(-t / 0.008) * 0.15
    x = (x + click) * np.minimum(1, t / 0.003)
    return x * amp


def engine_note(f_of_t, amp, seed, unevenness=0.18):
    """An engine: a firing pulse train at f(t) (buzzy harmonics) with V12-like unevenness and an exhaust rumble."""
    n = len(f_of_t)
    rng = np.random.default_rng(seed)
    ph = np.cumsum(f_of_t) / SR
    x = np.zeros(n)
    for k in range(1, 14):
        x += np.sin(2 * np.pi * k * ph) / k ** 0.8
    x *= 1 + unevenness * np.sin(2 * np.pi * ph / 2 + 0.7) + 0.08 * np.sin(2 * np.pi * ph / 3)
    rumble = band(rng.standard_normal(n), 60, 700) * (0.6 + 0.4 * np.sin(2 * np.pi * ph))
    x = onepole_lp(x, 1400.0) + 0.5 * rumble
    return x / max(1e-9, np.abs(x).max()) * amp


def reverb(x, secs=2.2, mix=0.26, seed=7):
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
    film = m.build_film(doc)
    T = m.Timing(doc)
    L, W, E = T.L, T.W, T.E
    dur = doc.duration
    N = int(round(dur * SR))
    nbars = max(4, int(round(dur / (4 * 60 / BPM))))
    bar = dur / nbars
    beat = bar / 4
    t_stop = L(9) - 0.1                                   # supply below demand: the pulse drops out
    t_back = L(12) - 0.05                                 # the lesson: it comes back, brighter
    pad = int(4 * SR)
    pd, bs, pn, fx = (np.zeros(N + pad) for _ in range(4))

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    seed = 1
    minor = [hz("D2"), hz("A2"), hz("D3"), hz("F3")]
    major = [hz("D2"), hz("A2"), hz("D3"), hz("F#3")]
    sub_iv = [hz("A#1"), hz("F2"), hz("A#2"), hz("D3")]   # bVI colour every 4th bar
    for b in range(nbars):
        t0 = b * bar
        ch = major if t0 >= t_back - 0.2 else (sub_iv if b % 4 == 3 else minor)
        put(pd, pad_chord(ch, bar, 0.16, seed), t0)
        seed += 1
    for b in range(nbars):
        for k in range(8):
            t0 = b * bar + k * beat / 2
            if t_stop <= t0 < t_back:
                continue
            root = hz("A#1") if (b % 4 == 3 and t0 < t_back) else hz("D2")
            acc = 1.0 if k % 2 == 0 else 0.6
            put(bs, bass_note(root, 0.30 * acc, seed), t0)
            seed += 1
    phrase_minor = ["D5", "A4", "F4", "A4", "E5", "A4", "F4", "D5"]
    phrase_major = ["D5", "A4", "F#4", "A4", "E5", "A4", "F#4", "A5"]
    for b in range(nbars):
        tb0 = b * bar
        ph = phrase_major if tb0 >= t_back - 0.2 else phrase_minor
        half = (b % 2) * 4
        for k, nm in enumerate(ph[half:half + 4]):
            if b % 2 == 1 and k == 3 and tb0 < t_back:
                continue
            put(pn, piano(hz(nm), 0.07, seed), tb0 + k * beat)
            seed += 1
    # location sound: the engine idling under the hook (start, and the return at the end), revs on the dials
    t_ret = film._hits["wide"] + 0.2
    for (t0, t1, s) in ((0.0, 3.2, 31), (t_ret, dur + 0.4, 32)):
        n = int((t1 - t0) * SR)
        f = 31.0 + 0.6 * np.sin(np.arange(n) / SR * 2.1)
        sig = engine_note(f, 0.22, s)
        tt = np.arange(n) / SR
        env = np.minimum(1, tt / 0.25) * np.minimum(1, (t1 - t0 - tt) / 0.6) if t0 > 0 else np.minimum(1, (t1 - t0 - tt) / 0.8)
        put(fx, sig * np.clip(env, 0, 1), t0)
    for (tw, s) in ((W(5, "seven") - 0.08, 41), (W(6, "five") - 0.08, 42)):
        n = int(1.3 * SR)
        tt = np.arange(n) / SR
        f = 34 + 86 * np.clip(tt / 0.42, 0, 1) ** 1.4 * np.exp(-np.clip(tt - 0.42, 0, None) / 0.35)
        env = np.minimum(1, tt / 0.05) * np.exp(-np.clip(tt - 0.5, 0, None) / 0.3)
        put(fx, engine_note(f, 0.34, s) * env, tw)
    for buf in (pd, bs, pn, fx):                          # loop: what rings past the end wraps to the start
        buf[:len(buf) - N] += buf[N:]
    pd, bs, pn, fx = pd[:N], bs[:N], pn[:N], fx[:N]
    music = pd + bs + onepole_lp(pn, 7000.0)
    st = reverb(music)
    st += np.stack([fx * 0.9, fx * 0.9], 1)
    peak = np.abs(st).max()
    st *= 0.5 / max(peak, 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), pulse off {t_stop:.2f}-{t_back:.2f}")


if __name__ == "__main__":
    main()
