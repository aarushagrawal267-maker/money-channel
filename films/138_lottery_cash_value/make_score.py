"""The film's score and its room sound, synthesised here (nothing to license): a lottery-draw TV studio after the show.

Music, in E minor at about 96 bpm (a whole number of bars over the film): a soft analogue-style pad (detuned saw stacks
through a dark low-pass, Em | C | Am | B), a pulsing low synth bass on the eighths (a sine with a little saw, ducked on
every beat like a sidechain), and a sparse glitter of bell tones (two inharmonic partials, the studio's "chime") on the
off-beats. A snare-like drum roll (filtered noise, sixteenth-note triplets, rising) runs into the two reveals: the cash
value (line 2, on 'Nine') and the odds (line 11, on 'One'), each ending in a soft cymbal swell. After 'half' (line 8) the
pulse stops for a bar and the pad holds; the tax lines (9-10) drop the bells. The lesson (line 12) turns to G major
(G | D | Em | C) and the last bar returns to B (the dominant) so the loop closes into E minor. What rings past the end
wraps to the start, so the Short loops seamlessly.

Room sound (part of the same file, so the mixer ducks it with the music): an empty studio at night (a low air-handling
rumble, a faint hiss) all film long.

Timing comes from scene.py (audio/timing.json + words.json), so a new voice re-times it.

  python3 films/138_lottery_cash_value/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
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


def pad_chord(freqs, dur, amp, seed, fc=900.0):
    """Detuned saw stacks, slow attack and release, dark low-pass: a warm analogue pad."""
    n = int((dur + 1.6) * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    for f in freqs:
        for det in (-0.14, 0.0, 0.14):
            ph = rng.uniform(0, 2 * np.pi)
            vib = 1 + 0.0012 * np.sin(2 * np.pi * 4.6 * t + ph)
            for k in range(1, 9):
                x += np.sin(2 * np.pi * f * (1 + det / 100) * k * t * vib + ph * k) / k ** 1.1
    env = np.minimum(1, t / 0.6) * np.where(t < dur, 1.0, np.exp(-(t - dur) / 0.5))
    x = onepole_lp(x * env, fc)
    return x / max(1e-9, np.abs(x).max()) * amp


def bass_note(f, dur, amp):
    """A low synth bass note: a sine with a little saw, a quick attack and a short decay."""
    n = int((dur + 0.05) * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) + 0.25 * sum(np.sin(2 * np.pi * f * k * t) / k for k in range(2, 6))
    env = np.minimum(1, t / 0.006) * np.exp(-t / (dur * 0.7))
    x = onepole_lp(x * env, 420.0)
    return x / max(1e-9, np.abs(x).max()) * amp


def bell(f, amp, dur=1.6):
    """A soft bell: a fundamental and two inharmonic partials, each decaying at its own rate."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = (np.sin(2 * np.pi * f * t) * np.exp(-t / 0.9) + 0.45 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t / 0.35)
         + 0.2 * np.sin(2 * np.pi * f * 5.40 * t) * np.exp(-t / 0.15))
    x *= np.minimum(1, t / 0.002)
    return x / max(1e-9, np.abs(x).max()) * amp


def roll(dur, amp, seed, beat):
    """A snare-like drum roll: filtered noise strokes on sixteenth-note triplets, rising to amp."""
    n = int((dur + 0.3) * SR)
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    step = beat / 6
    k = 0
    while k * step < dur:
        i = int(k * step * SR)
        m = int(0.09 * SR)
        tt = np.arange(m) / SR
        s = band(rng.standard_normal(m), 900, 7000) * np.exp(-tt / 0.03)
        g = (0.2 + 0.8 * (k * step / dur) ** 1.6) * (1.0 if k % 3 == 0 else 0.7)
        j = min(n, i + m)
        x[i:j] += s[: j - i] * g
        k += 1
    return x / max(1e-9, np.abs(x).max()) * amp


def swell(amp, seed, dur=2.2):
    """A soft cymbal swell after a reveal: bright noise, a quick bloom, a long tail."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = band(rng.standard_normal(n), 4000, 14000) * np.minimum(1, t / 0.03) * np.exp(-t / 0.7)
    return x / max(1e-9, np.abs(x).max()) * amp


def reverb(x, secs=2.4, mix=0.28, seed=7):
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
    t_nine, t_one = W(2, "Nine"), W(11, "One")
    t_half = W(8, "half")
    t_hush1 = t_half + bar                                # the pulse is silent for a bar after 'half'
    t_tax0, t_tax1 = L(9) - 0.2, E(10) + 0.2              # no bells under the tax
    t_les = L(12) - 0.2                                   # the lesson: G major
    pad = int(4 * SR)
    pd, bs, bl, fx = (np.zeros(N + pad) for _ in range(4))

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    seed = 1
    minor = [[hz("E2"), hz("B2"), hz("E3"), hz("G3")], [hz("C2"), hz("G2"), hz("C3"), hz("E3")],
             [hz("A1"), hz("E2"), hz("A2"), hz("C3")], [hz("B1"), hz("F#2"), hz("B2"), hz("D#3")]]
    major = [[hz("G2"), hz("D3"), hz("G3"), hz("B3")], [hz("D2"), hz("A2"), hz("D3"), hz("F#3")],
             [hz("E2"), hz("B2"), hz("E3"), hz("G3")], [hz("C2"), hz("G2"), hz("C3"), hz("E3")]]
    roots_minor = ["E1", "C2", "A1", "B1"]
    roots_major = ["G1", "D2", "E1", "C2"]
    bells_minor = ["B4", "G4", "E5", "F#4"]
    bells_major = ["D5", "A4", "B4", "G4"]
    last = nbars - 1
    for b in range(nbars):
        t0 = b * bar
        lesson = t0 >= t_les - 0.3 and b != last
        ch = (major if lesson else minor)[b % 4]
        if b == last:
            ch = minor[3]                                 # the last bar: B (the dominant) back into E minor at the loop
        put(pd, pad_chord(ch, bar, 0.15, seed), t0)
        seed += 1
    for b in range(nbars):
        lesson = b * bar >= t_les - 0.3 and b != last
        rn = (roots_major if lesson else roots_minor)[b % 4]
        if b == last:
            rn = "B1"
        for k in range(8):
            t0 = b * bar + k * beat / 2
            if t_half - 0.05 <= t0 < t_hush1:
                continue
            acc = 1.0 if k % 2 == 0 else 0.55
            put(bs, bass_note(hz(rn), beat / 2, 0.26 * acc), t0)
        # the bells: off-beat glitter, two per bar (none under the tax)
        bn = (bells_major if lesson else bells_minor)[b % 4]
        for k in (1, 3):
            tk = b * bar + k * beat + beat / 2
            if t_tax0 <= tk < t_tax1 or t_half - 0.05 <= tk < t_hush1:
                continue
            put(bl, bell(hz(bn) * (1 if k == 1 else 2 ** (7 / 12)), 0.07), tk)
    # the drum rolls into the two reveals, each with a swell
    for t_hit, ln in ((t_nine, 2), (t_one, 11)):
        r0 = max(0.0, t_hit - 1.6)
        put(fx, roll(t_hit - r0, 0.05, seed, beat), r0)
        seed += 1
        put(fx, swell(0.045, seed), t_hit)
        seed += 1
    # room sound: an empty studio at night, all film long (loops)
    rng = np.random.default_rng(77)
    tt = np.arange(N + pad) / SR
    rumble = band(rng.standard_normal(N + pad), 30, 160) * (0.85 + 0.15 * np.sin(2 * np.pi * tt / dur * 2))
    hiss = band(rng.standard_normal(N + pad), 2500, 9000)
    bed = rumble / max(1e-9, np.abs(rumble).max()) * 0.05 + hiss / max(1e-9, np.abs(hiss).max()) * 0.005
    fx += bed
    # a soft duck on every beat (the pad breathes with the pulse), off during the hush
    duck = np.ones(N + pad)
    nb_ = int((N + pad) / SR / beat) + 1
    for k in range(nb_):
        t0 = k * beat
        if t_half - 0.05 <= t0 < t_hush1:
            continue
        i = int(t0 * SR)
        mlen = int(0.22 * SR)
        j = min(len(duck), i + mlen)
        duck[i:j] *= 1 - 0.28 * np.exp(-np.arange(j - i) / (0.07 * SR))
    pd *= duck
    for buf in (pd, bs, bl, fx):                          # loop: what rings past the end wraps to the start
        buf[:len(buf) - N] += buf[N:]
    pd, bs, bl, fx = pd[:N], bs[:N], bl[:N], fx[:N]
    music = pd + bs + onepole_lp(bl, 7000.0)
    st = reverb(music)
    st += np.stack([fx, fx], 1)
    peak = np.abs(st).max()
    st *= 0.5 / max(peak, 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), rolls to {t_nine:.2f} and "
          f"{t_one:.2f}, hush {t_half:.2f}-{t_hush1:.2f}, lesson from {t_les:.2f}")


if __name__ == "__main__":
    main()
