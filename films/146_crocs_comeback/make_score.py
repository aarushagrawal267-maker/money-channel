"""The film's score and its room, synthesised here (nothing to license): THE MOULD SHOP AFTER THE SHIFT.

Music in D minor at about 104 bpm (a whole number of bars over the film): a soft "foam" pluck (a two-operator FM voice
with a low, quickly falling index: round and a little rubbery), a warm low pad, a muted bass, a soft foam-thump kick
and a closed tick on the offbeats.

  the hook (lines 1-2)       pad and a low pluck on 'million'; a bright upward pluck run when $4.1B lands
  the boom (lines 3-4)       the groove enters and climbs (Dm | Bb | F | C), plucks one a beat
  the fall (lines 5-7)       everything drops out on 'fell' to the pad alone, low and minor; one low note on 'seventy'
  the fix (lines 8-9)        a quiet pulse returns (bass and tick only), steady as the cuts land
  the record (line 10)       the full groove and an arpeggio that climbs with the lime light, a swell on 'four'
  the lesson (lines 11-12)   lifts to Bb | F | C | Dm, lighter
  the loop (line 13)         thins to pad; the last bar rests on A so the loop falls back into D minor

Room (in the same file, so the mixer ducks it with the music): the plant after the shift, a low compressor hum and
air, all film long. What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from
scene.py (audio/timing.json + words.json), so a new voice re-times it.

  python3 films/146_crocs_comeback/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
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
BPM = 104.0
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


def norm(x, amp):
    return x / max(1e-9, np.abs(x).max()) * amp


def pad_chord(freqs, dur, amp, seed, fc=650.0):
    """Detuned saw stacks, slow attack and release, dark low-pass: a warm pad."""
    n = int((dur + 1.6) * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    for f in freqs:
        for det in (-0.12, 0.0, 0.12):
            ph = rng.uniform(0, 2 * np.pi)
            vib = 1 + 0.0008 * np.sin(2 * np.pi * 3.6 * t + ph)
            for k in range(1, 7):
                x += np.sin(2 * np.pi * f * (1 + det / 100) * k * t * vib + ph * k) / k ** 1.25
    env = np.minimum(1, t / 0.7) * np.where(t < dur, 1.0, np.exp(-(t - dur) / 0.6))
    return norm(onepole_lp(x * env, fc), amp)


def pluck(f, amp, dur=0.9):
    """A soft foam pluck: two-operator FM (ratio 2, low index falling fast), round, short."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    idx = 1.4 * np.exp(-t / 0.025) + 0.08
    x = np.sin(2 * np.pi * f * t + idx * np.sin(2 * np.pi * 2.0 * f * t)) * np.exp(-t / 0.28)
    x += 0.25 * np.sin(2 * np.pi * 3.0 * f * t) * np.exp(-t / 0.06)
    x *= np.minimum(1, t / 0.003)
    return norm(onepole_lp(x, 3600.0), amp)


def bass(f, dur, amp):
    """A muted bass: sine plus a little of the 2nd, quick attack, short decay."""
    n = int((dur + 0.05) * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(4 * np.pi * f * t) * np.exp(-t / 0.06)
    env = np.minimum(1, t / 0.005) * np.exp(-t / (dur * 0.45))
    return norm(onepole_lp(x * env, 380.0), amp)


def thump(amp):
    """A soft kick, like a foam blank dropping on the bench: a sine falling 110 -> 48 Hz."""
    n = int(0.35 * SR)
    t = np.arange(n) / SR
    f = 48 + 62 * np.exp(-t / 0.03)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.11) * np.minimum(1, t / 0.002)
    return norm(x, amp)


def hat(amp, seed):
    m = int(0.06 * SR)
    tt = np.arange(m) / SR
    rng = np.random.default_rng(seed)
    x = band(rng.standard_normal(m), 6000, 13000) * np.minimum(1, tt / 0.002) * np.exp(-tt / 0.018)
    return norm(x, amp)


def swell(amp, seed, dur=2.2):
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = band(rng.standard_normal(n), 3000, 12000) * np.minimum(1, t / 0.05) * np.exp(-t / 0.7)
    return norm(x, amp)


def reverb(x, secs=2.0, mix=0.24, seed=7):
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
    m.build_film(doc)
    T = m.Timing(doc)
    L, W = T.L, T.W
    dur = doc.duration
    N = int(round(dur * SR))
    nbars = max(4, int(round(dur / (4 * 60 / BPM))))
    bar = dur / nbars
    beat = bar / 4
    t_grv0 = L(3) - 0.3                                    # the boom: groove in
    t_fall = W(5, "fell") - 0.05                           # demand fell: everything out
    t_pulse = L(8) - 0.2                                   # the fix: a quiet pulse
    t_rec = L(10) - 0.3                                    # the record: full groove
    t_les = L(11) - 0.2                                    # the lesson lifts
    t_thin = L(13) - 0.1                                   # the loop line thins out
    pad = int(4 * SR)
    pd, bs, pl, dr, fx = (np.zeros(N + pad) for _ in range(5))
    starts = [L(i) for i in sorted(doc.seg)]

    def clear(tb):
        """No pluck, kick or tick right on a line's first word (its consonant must cut through)."""
        return not any(s0 - 0.3 <= tb <= s0 + 0.12 for s0 in starts)

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    seed = 1
    prog = {"Dm": ["D3", "A3", "D4", "F4"], "Bb": ["Bb2", "F3", "Bb3", "D4"], "F": ["F2", "C3", "F3", "A3"],
            "C": ["C3", "G3", "C4", "E4"], "Gm": ["G2", "D3", "G3", "Bb3"], "A": ["A2", "E3", "A3", "C#4"]}
    arps = {"Dm": ["D5", "F5", "A5", "F5"], "Bb": ["D5", "F5", "Bb5", "F5"], "F": ["C5", "F5", "A5", "F5"],
            "C": ["C5", "E5", "G5", "E5"], "Gm": ["D5", "G5", "Bb5", "G5"], "A": ["C#5", "E5", "A5", "E5"]}
    roots = {"Dm": "D2", "Bb": "Bb1", "F": "F1", "C": "C2", "Gm": "G1", "A": "A1"}
    main_p = ["Dm", "Bb", "F", "C"]
    fall_p = ["Dm", "Gm", "Dm", "A"]
    lift_p = ["Bb", "F", "C", "Dm"]
    last = nbars - 1
    for b in range(nbars):
        t0 = b * bar
        mid = t0 + bar * 0.5
        if b == last:
            name = "A"
        elif t_les - 0.3 <= mid < t_thin:
            name = lift_p[b % 4]
        elif t_fall <= mid < t_rec:
            name = fall_p[b % 4]
        else:
            name = main_p[b % 4]
        fall = t_fall <= mid < t_rec
        put(pd, pad_chord([hz(n) for n in prog[name]], bar, 0.10 if not fall else 0.12, seed, 520.0 if fall else 650.0), t0)
        seed += 1
        for k in range(4):
            tb = t0 + k * beat
            thin = tb >= t_thin
            groove = (t_grv0 <= tb < t_fall) or (t_rec <= tb < t_thin)
            pulse = t_pulse <= tb < t_rec
            if (groove or pulse) and k in (0, 2):
                put(bs, bass(hz(roots[name]), beat * 1.4, (0.2 if k == 0 else 0.14) * (0.7 if pulse else 1.0)), tb)
            if groove and k in (0, 2) and clear(tb):
                put(dr, thump(0.16 if k == 0 else 0.11), tb)
            if (groove or pulse) and not thin and clear(tb + beat / 2):
                put(dr, hat(0.03 if groove else 0.02, seed + k), tb + beat / 2)
            if groove and not thin and clear(tb):
                f = hz(arps[name][k])
                if t_rec <= tb < t_les:                   # the record: the arpeggio climbs with the light
                    u = (tb - t_rec) / max(0.1, t_les - t_rec)
                    f *= 2.0 if u > 0.55 else 1.0
                put(pl, pluck(f, 0.07 if k == 0 else 0.05), tb)
                if t_rec <= tb < t_les and clear(tb + beat / 2):
                    put(pl, pluck(hz(arps[name][(k + 2) % 4]) * 2, 0.028), tb + beat / 2)
            elif fall and k == 0:
                put(pl, pluck(hz(arps[name][0]) / 2, 0.05, 1.4), tb)
    # accents
    put(pl, pluck(hz("D3"), 0.09, 1.6), W(1, "million") - 0.02)
    t41 = W(2, "Four")
    for i, nm in enumerate(["A4", "D5", "F5", "A5"]):
        put(pl, pluck(hz(nm), 0.06 - 0.008 * i), t41 + 0.07 * i)
    put(pl, pluck(hz("A1") * 2, 0.08, 1.8), W(6, "seventy") - 0.02)
    t4 = W(10, "four", 1)
    put(fx, swell(0.05, seed), t4)
    for i, nm in enumerate(["D5", "F5", "A5", "D6"]):
        put(pl, pluck(hz(nm), 0.06 - 0.008 * i), t4 + 0.07 * i)
    seed += 1
    # the room: the plant after the shift, a low compressor hum and air (loops)
    rng = np.random.default_rng(77)
    tt = np.arange(N + pad) / SR
    hum = sum(np.sin(2 * np.pi * 50 * kk * tt + kk) / kk ** 1.4 for kk in (1, 2, 3, 4))
    air = band(rng.standard_normal(N + pad), 80, 1500) * (0.93 + 0.07 * np.sin(2 * np.pi * tt / dur * 2))
    fx += norm(hum, 0.005) + norm(air, 0.016)
    for buf in (pd, bs, pl, dr, fx):                      # loop: what rings past the end wraps to the start
        buf[:len(buf) - N] += buf[N:]
    pd, bs, pl, dr, fx = pd[:N], bs[:N], pl[:N], dr[:N], fx[:N]
    music = pd + bs + pl + dr
    st = reverb(music)
    st += np.stack([fx, fx], 1)
    st *= 0.5 / max(np.abs(st).max(), 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), fall {t_fall:.2f}-{t_rec:.2f}, "
          f"pulse from {t_pulse:.2f}, lesson from {t_les:.2f}")


if __name__ == "__main__":
    main()
