"""The film's score and its room sound, synthesised here (nothing to license): an auction saleroom after hours.

Music, in D minor at about 84 bpm (a whole number of bars over the film): a low string-like pad (detuned saw stacks
through a dark low-pass, Dm | Bb | Gm | A), a plucked low pulse on the beat (Karplus-Strong string, like a cello
pizzicato), and a sparse harpsichord-like figure (bright plucked strings) on a slow descending phrase. While Verizon's
price is set and cut (lines 7-8) the figure gives way to a dry wooden tick on every beat ("going once, going twice");
on 'sold' (line 9) the pulse stops for a bar and the pad holds, then the figure comes back an octave lower for the
2008-offer panel (line 10). The lesson (lines 11-12) turns to F major (F | Bb | F | C) and the last bar turns back to
D minor, so the loop closes. What rings past the end wraps to the start, so the Short loops seamlessly.

Room sound (part of the same file, so the mixer ducks it with the music): a quiet saleroom at night (a low ventilation
rumble, a faint air hiss) all film long.

Timing comes from scene.py (audio/timing.json + words.json), so a new voice re-times it.

  python3 films/137_yahoo_44_billion_no/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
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
BPM = 84.0
NOTES = {"C": -9, "C#": -8, "Db": -8, "D": -7, "D#": -6, "Eb": -6, "E": -5, "F": -4, "F#": -3, "G": -2, "G#": -1, "A": 0,
         "A#": 1, "Bb": 1, "B": 2}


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


def pad_chord(freqs, dur, amp, seed, fc=700.0):
    """Detuned saw stacks, slow attack and release, dark low-pass: a low string section."""
    n = int((dur + 1.6) * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    for f in freqs:
        for det in (-0.11, 0.0, 0.11):
            ph = rng.uniform(0, 2 * np.pi)
            vib = 1 + 0.0015 * np.sin(2 * np.pi * 5.2 * t + ph)
            for k in range(1, 8):
                x += np.sin(2 * np.pi * f * (1 + det / 100) * k * t * vib + ph * k) / k ** 1.2
    env = np.minimum(1, t / 0.8) * np.where(t < dur, 1.0, np.exp(-(t - dur) / 0.6))
    x = onepole_lp(x * env, fc)
    return x / max(1e-9, np.abs(x).max()) * amp


def pluck(f, amp, seed, dur=2.0, decay=0.996, bright=1.0):
    """Karplus-Strong plucked string, computed a period at a time."""
    rng = np.random.default_rng(seed)
    p = max(2, int(round(SR / f)))
    n = int(dur * SR)
    nb = n // p + 2
    out = np.zeros(nb * p)
    prev = rng.uniform(-1, 1, p)
    if bright < 1.0:
        prev = np.convolve(prev, np.ones(3) / 3, mode="same") * bright + prev * (1 - bright)
    out[:p] = prev
    last = 0.0
    for k in range(1, nb):
        sh = np.concatenate([[last], prev[:-1]])
        cur = decay * 0.5 * (prev + sh)
        last = prev[-1]
        out[k * p:(k + 1) * p] = cur
        prev = cur
    x = out[:n]
    x *= np.minimum(1, np.arange(n) / (0.002 * SR))
    return x / max(1e-9, np.abs(x).max()) * amp


def tick(amp, seed):
    """A dry wooden tick (a clock escapement / a pencil on a rostrum)."""
    n = int(0.12 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = band(rng.standard_normal(n), 1800, 5200) * np.exp(-t / 0.006)
    x += 0.5 * np.sin(2 * np.pi * 1250 * t) * np.exp(-t / 0.012)
    return x / max(1e-9, np.abs(x).max()) * amp


def reverb(x, secs=2.6, mix=0.3, seed=7):
    rng = np.random.default_rng(seed)
    n = int(secs * SR)
    t = np.arange(n) / SR
    outs = []
    for ch in range(2):
        ir = rng.standard_normal(n) * np.exp(-t * 6.9 / secs)
        k = np.exp(-np.arange(32) / 7.0)
        ir = np.convolve(ir, k / k.sum(), mode="same")
        ir[: int(0.025 * SR)] = 0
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
    m.build_film(doc)
    T = m.Timing(doc)
    L, W, E = T.L, T.W, T.E
    dur = doc.duration
    N = int(round(dur * SR))
    nbars = max(4, int(round(dur / (4 * 60 / BPM))))
    bar = dur / nbars
    beat = bar / 4
    t_tick0, t_sold = L(7) - 0.1, W(9, "sold")
    t_hush1 = t_sold + bar                                # the pulse is silent for a bar after 'sold'
    t_low0, t_low1 = L(10) - 0.2, E(10) + 0.2             # the figure an octave lower (the 446 panel)
    t_les = L(11) - 0.2                                   # the lesson: F major
    pad = int(4 * SR)
    pd, bs, pn, fx = (np.zeros(N + pad) for _ in range(4))

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    seed = 1
    minor = [[hz("D2"), hz("A2"), hz("D3"), hz("F3")], [hz("Bb1"), hz("F2"), hz("Bb2"), hz("D3")],
             [hz("G1"), hz("D2"), hz("G2"), hz("Bb2")], [hz("A1"), hz("E2"), hz("A2"), hz("C#3")]]
    major = [[hz("F2"), hz("C3"), hz("F3"), hz("A3")], [hz("Bb1"), hz("F2"), hz("Bb2"), hz("D3")],
             [hz("F2"), hz("C3"), hz("F3"), hz("A3")], [hz("C2"), hz("G2"), hz("C3"), hz("E3")]]
    roots_minor = ["D2", "Bb1", "G1", "A1"]
    roots_major = ["F2", "Bb1", "F2", "C2"]
    last = nbars - 1
    for b in range(nbars):
        t0 = b * bar
        lesson = t0 >= t_les - 0.3 and b != last
        ch = (major if lesson else minor)[b % 4]
        if b == last:
            ch = minor[3]                                 # the last bar: A (the dominant) back into D minor at the loop
        put(pd, pad_chord(ch, bar, 0.16, seed), t0)
        seed += 1
    for b in range(nbars):
        for k in range(4):
            t0 = b * bar + k * beat
            if t_sold - 0.05 <= t0 < t_hush1:
                continue
            lesson = t0 >= t_les - 0.3 and b != last
            rn = (roots_major if lesson else roots_minor)[b % 4]
            if b == last:
                rn = "A1"
            acc = 1.0 if k == 0 else 0.6
            put(bs, onepole_lp(pluck(hz(rn), 0.30 * acc, seed, dur=0.9, decay=0.990, bright=0.6), 900.0), t0)
            seed += 1
    # the harpsichord-like figure: a descending phrase, sparse
    ph_minor = ["A4", "F4", "D4", "E4", "F4", "E4", "C#4", "D4"]
    ph_major = ["C5", "A4", "F4", "G4", "A4", "G4", "E4", "F4"]
    for b in range(nbars):
        tb0 = b * bar
        lesson = tb0 >= t_les - 0.3 and b != last
        ph = ph_major if lesson else ph_minor
        half = (b % 2) * 4
        for k, nm in enumerate(ph[half:half + 4]):
            tk = tb0 + k * beat
            if t_tick0 - 0.1 <= tk < t_hush1:
                continue                                  # the ticks take over while the price is set, cut and sold
            if b % 2 == 1 and k == 3:
                continue
            f = hz(nm)
            if t_low0 <= tk < t_low1:
                f /= 2
            put(pn, pluck(f, 0.10, seed, dur=1.6, decay=0.9975), tk)
            seed += 1
    # "going once, going twice": a dry tick on every beat from Verizon's price to the gavel
    nb0 = int(np.ceil(t_tick0 / beat))
    k = nb0
    while k * beat < t_sold - 0.12:
        put(fx, tick(0.05 if k % 4 else 0.07, seed), k * beat)
        seed += 1
        k += 1
    # room sound: a quiet saleroom at night, all film long (loops)
    rng = np.random.default_rng(77)
    tt = np.arange(N + pad) / SR
    rumble = band(rng.standard_normal(N + pad), 35, 180) * (0.85 + 0.15 * np.sin(2 * np.pi * tt / dur * 2))
    hiss = band(rng.standard_normal(N + pad), 2500, 9000)
    bed = rumble / max(1e-9, np.abs(rumble).max()) * 0.05 + hiss / max(1e-9, np.abs(hiss).max()) * 0.006
    fx += bed
    for buf in (pd, bs, pn, fx):                          # loop: what rings past the end wraps to the start
        buf[:len(buf) - N] += buf[N:]
    pd, bs, pn, fx = pd[:N], bs[:N], pn[:N], fx[:N]
    music = pd + bs + onepole_lp(pn, 6500.0)
    st = reverb(music)
    st += np.stack([fx, fx], 1)
    peak = np.abs(st).max()
    st *= 0.5 / max(peak, 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), ticks {t_tick0:.2f}-{t_sold:.2f}, "
          f"hush to {t_hush1:.2f}, lesson from {t_les:.2f}")


if __name__ == "__main__":
    main()
