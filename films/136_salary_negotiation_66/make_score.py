"""The film's score and its location sound, synthesised here (nothing to license): a brickyard at night.

Music, in A minor at about 96 bpm (a whole number of bars over the film): a warm low pad (A2 E3 A3 C4, detuned saw
stacks through a soft low-pass, swelling once a bar; F major colour every 4th bar), a soft pulsing eighth-note bass,
and a few marimba-like struck notes (a sine with a fast-decaying 4th partial and a mallet click: the knock of brick on
brick) on a slow phrase. The pulse drops out while Pew's question is asked (line 3), comes back for the answers, and
the payoff (lines 9-11) turns to C major with a rising arpeggio as the 30 piers rise, landing on the total. The
lesson stays in C / F. What rings past the end wraps to the start, so the Short loops seamlessly.

Location sound (part of the same file, so the mixer ducks it with the music): a quiet night-yard bed (distant
traffic rumble, a faint 100 Hz halogen ballast hum) all film long.

Timing comes from scene.py (audio/timing.json + words.json), so a new voice re-times it.

  python3 films/136_salary_negotiation_66/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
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
BPM = 96.0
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


def marimba(f, amp, seed):
    n = int(1.6 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.55) + 0.35 * np.sin(2 * np.pi * f * 4.0 * t) * np.exp(-t / 0.07)
    x += 0.12 * np.sin(2 * np.pi * f * 10.0 * t) * np.exp(-t / 0.02)
    click = band(rng.standard_normal(n), 800, 4000) * np.exp(-t / 0.004) * 0.25
    return (x + click) * np.minimum(1, t / 0.002) * amp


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
    t_q0, t_q1 = L(3) - 0.1, L(4) - 0.05                 # the question: the pulse drops out
    t_pay = L(9) - 0.1                                   # the payoff: C major
    t_rise0, t_land = W(10, "three") - 0.1, W(11, "one")
    pad = int(4 * SR)
    pd, bs, pn, fx = (np.zeros(N + pad) for _ in range(4))

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    seed = 1
    minor = [hz("A2"), hz("E3"), hz("A3"), hz("C4")]
    fmaj = [hz("F2"), hz("C3"), hz("A3"), hz("C4")]
    cmaj = [hz("C3"), hz("G3"), hz("C4"), hz("E4")]
    for b in range(nbars):
        t0 = b * bar
        if t0 >= t_pay - 0.3:
            ch = fmaj if b % 2 == 1 else cmaj
        else:
            ch = fmaj if b % 4 == 3 else minor
        put(pd, pad_chord(ch, bar, 0.15, seed), t0)
        seed += 1
    for b in range(nbars):
        for k in range(8):
            t0 = b * bar + k * beat / 2
            if t_q0 <= t0 < t_q1:
                continue
            if t0 >= t_pay - 0.3:
                root = hz("F1") if b % 2 == 1 else hz("C2")
            else:
                root = hz("F1") if b % 4 == 3 else hz("A1")
            acc = 1.0 if k % 2 == 0 else 0.55
            put(bs, bass_note(root, 0.26 * acc, seed), t0)
            seed += 1
    ph_minor = ["A4", "E4", "C5", "E4", "B4", "E4", "C5", "A4"]
    ph_major = ["C5", "G4", "E5", "G4", "D5", "G4", "E5", "C5"]
    for b in range(nbars):
        tb0 = b * bar
        ph = ph_major if tb0 >= t_pay - 0.3 else ph_minor
        half = (b % 2) * 4
        for k, nm in enumerate(ph[half:half + 4]):
            tk = tb0 + k * beat
            if t_rise0 - 0.2 <= tk < t_land + 0.4:
                continue                                  # the arpeggio takes over while the piers rise
            if b % 2 == 1 and k == 3:
                continue
            put(pn, marimba(hz(nm), 0.08, seed), tk)
            seed += 1
    # the rising arpeggio under the 30 piers (line 10) and the landing chord on the total (line 11)
    arp = ["C4", "E4", "G4", "C5", "E5", "G5", "C6"]
    n_arp = 14
    for k in range(n_arp):
        tk = t_rise0 + (t_land - 0.15 - t_rise0) * k / (n_arp - 1)
        nm = arp[min(len(arp) - 1, k // 2)]
        put(pn, marimba(hz(nm), 0.05 + 0.03 * k / n_arp, seed), tk)
        seed += 1
    for nm in ("C4", "E4", "G4", "C5"):
        put(pn, marimba(hz(nm), 0.07, seed), t_land)
        seed += 1
    # location sound: a quiet night-yard bed, all film long (loops)
    rng = np.random.default_rng(77)
    tt = np.arange(N + pad) / SR
    rumble = band(rng.standard_normal(N + pad), 40, 220) * (0.8 + 0.2 * np.sin(2 * np.pi * tt / dur * 2))
    hum = 0.12 * np.sin(2 * np.pi * 100 * tt) + 0.04 * np.sin(2 * np.pi * 200 * tt)
    bed = rumble / max(1e-9, np.abs(rumble).max()) * 0.05 + hum * 0.06
    fx += bed
    for buf in (pd, bs, pn):                              # loop: what rings past the end wraps to the start
        buf[:len(buf) - N] += buf[N:]
    pd, bs, pn, fx = pd[:N], bs[:N], pn[:N], fx[:N]
    music = pd + bs + onepole_lp(pn, 7000.0)
    st = reverb(music)
    st += np.stack([fx, fx], 1)
    peak = np.abs(st).max()
    st *= 0.5 / max(peak, 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), question {t_q0:.2f}-{t_q1:.2f}, "
          f"payoff from {t_pay:.2f}, rise {t_rise0:.2f}-{t_land:.2f}")


if __name__ == "__main__":
    main()
