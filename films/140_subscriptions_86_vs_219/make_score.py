"""The film's score and its room, synthesised here (nothing to license): a data-centre print room after midnight.

Music, in E minor at about 96 bpm (a whole number of bars over the film): a warm low pad (detuned saw stacks through a
dark low-pass, Em | C | G | D), a round synth bass on beats 1 and 3, a muted electric piano (two-operator FM, the tine
bark decaying fast) playing soft offbeat chords, and a "printer" groove: quiet sixteenth-note clicks of filtered noise,
accented like a dot-matrix head. The groove doubles while the dollar marks print (line 5) and stops under the turn
(line 9: 'No bill to open. Nothing to approve.'), where only the pad holds. The lesson (lines 10-12) lifts to
C | G | D | Em with the groove back, and the last bar sits on B (the dominant) so the loop closes into E minor. What rings
past the end wraps to the start, so the Short loops seamlessly.

Room (in the same file, so the mixer ducks it with the music): the mains hum of the machines (60 Hz and harmonics, very
low) and cooling-fan air, all film long.

Timing comes from scene.py (audio/timing.json + words.json), so a new voice re-times it.

  python3 films/140_subscriptions_86_vs_219/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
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


def pad_chord(freqs, dur, amp, seed, fc=800.0):
    """Detuned saw stacks, slow attack and release, dark low-pass: a warm analogue pad."""
    n = int((dur + 1.6) * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    for f in freqs:
        for det in (-0.12, 0.0, 0.12):
            ph = rng.uniform(0, 2 * np.pi)
            vib = 1 + 0.001 * np.sin(2 * np.pi * 4.2 * t + ph)
            for k in range(1, 8):
                x += np.sin(2 * np.pi * f * (1 + det / 100) * k * t * vib + ph * k) / k ** 1.15
    env = np.minimum(1, t / 0.7) * np.where(t < dur, 1.0, np.exp(-(t - dur) / 0.55))
    x = onepole_lp(x * env, fc)
    return x / max(1e-9, np.abs(x).max()) * amp


def bass_note(f, dur, amp):
    """A round synth bass: a sine with a little saw, a soft attack, a medium decay."""
    n = int((dur + 0.05) * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) + 0.22 * sum(np.sin(2 * np.pi * f * k * t) / k for k in range(2, 6))
    env = np.minimum(1, t / 0.01) * np.exp(-t / (dur * 0.6))
    x = onepole_lp(x * env, 380.0)
    return x / max(1e-9, np.abs(x).max()) * amp


def epiano(freqs, amp, dur=1.2, seed=0):
    """A muted electric-piano chord: two-operator FM per note (modulation index decays fast: the tine bark), slightly
    strummed."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for i, f in enumerate(freqs):
        d = int(i * 0.012 * SR)
        tt = t[: n - d]
        idx = 1.8 * np.exp(-tt / 0.18) + 0.25
        v = np.sin(2 * np.pi * f * tt + idx * np.sin(2 * np.pi * f * tt)) * np.exp(-tt / 0.65)
        v += 0.12 * np.sin(2 * np.pi * f * 7.0 * tt) * np.exp(-tt / 0.04)
        x[d:] += v * np.minimum(1, tt / 0.003)
    x = onepole_lp(x, 3200.0)
    return x / max(1e-9, np.abs(x).max()) * amp


def click(amp, seed, bright=1.0):
    """One printer-head click: a few ms of band-passed noise with a tiny resonant knock."""
    m = int(0.035 * SR)
    tt = np.arange(m) / SR
    rng = np.random.default_rng(seed)
    x = band(rng.standard_normal(m), 1800, 7000 * bright) * np.exp(-tt / 0.006)
    x += 0.4 * np.sin(2 * np.pi * 1150 * tt) * np.exp(-tt / 0.01)
    return x / max(1e-9, np.abs(x).max()) * amp


def swell(amp, seed, dur=2.2):
    """A soft cymbal swell after a reveal: bright noise, a quick bloom, a long tail."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = band(rng.standard_normal(n), 4000, 14000) * np.minimum(1, t / 0.03) * np.exp(-t / 0.7)
    return x / max(1e-9, np.abs(x).max()) * amp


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
    L, W, E = T.L, T.W, T.E
    dur = doc.duration
    N = int(round(dur * SR))
    nbars = max(4, int(round(dur / (4 * 60 / BPM))))
    bar = dur / nbars
    beat = bar / 4
    t_blk0, t_blk1 = L(5) - 0.4, W(5, "thirty") + 0.3      # the dollar marks print: the groove doubles
    t_hush0, t_hush1 = L(9) - 0.1, L(10) - 0.15            # the turn: the groove and the bass stop, the pad holds
    t_les = L(10) - 0.15                                   # the lesson: lifts to C
    t_gap = W(5, "hundred")
    pad = int(4 * SR)
    pd, bs, ep, gr, fx = (np.zeros(N + pad) for _ in range(5))

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    seed = 1
    minor = [["E2", "B2", "E3", "G3"], ["C2", "G2", "C3", "E3"], ["G2", "D3", "G3", "B3"], ["D2", "A2", "D3", "F#3"]]
    lift = [["C2", "G2", "C3", "E3"], ["G2", "D3", "G3", "B3"], ["D2", "A2", "D3", "F#3"], ["E2", "B2", "E3", "G3"]]
    dom = ["B1", "F#2", "B2", "D#3"]
    keys_minor = [["G4", "B4", "E5"], ["G4", "C5", "E5"], ["G4", "B4", "D5"], ["F#4", "A4", "D5"]]
    keys_lift = [["G4", "C5", "E5"], ["G4", "B4", "D5"], ["F#4", "A4", "D5"], ["G4", "B4", "E5"]]
    keys_dom = ["F#4", "A4", "D#5"]
    roots_minor = ["E2", "C2", "G1", "D2"]
    roots_lift = ["C2", "G1", "D2", "E2"]
    last = nbars - 1
    for b in range(nbars):
        t0 = b * bar
        lesson = t0 >= t_les - 0.3 and b != last
        ch = (lift if lesson else minor)[b % 4]
        if b == last:
            ch = dom
        put(pd, pad_chord([hz(n) for n in ch], bar, 0.13, seed), t0)
        seed += 1
        rn = (roots_lift if lesson else roots_minor)[b % 4]
        if b == last:
            rn = "B1"
        ks = (keys_lift if lesson else keys_minor)[b % 4]
        if b == last:
            ks = keys_dom
        for k in (0, 2):                                   # bass on beats 1 and 3
            tb = t0 + k * beat
            if t_hush0 <= tb < t_hush1:
                continue
            put(bs, bass_note(hz(rn), beat * 1.6, 0.24 if k == 0 else 0.17), tb)
        for k, g in ((1.5, 0.05), (3.5, 0.04)):            # soft offbeat e-piano chords
            te = t0 + k * beat
            if t_hush0 <= te < t_hush1 and k == 3.5:
                continue
            put(ep, epiano([hz(n) for n in ks], g, seed=seed), te)
            seed += 1
        for k in range(16):                                # the printer groove
            tk = t0 + k * beat / 4
            if t_hush0 <= tk < t_hush1:
                continue
            acc = 1.0 if k % 4 == 0 else 0.55 if k % 2 == 0 else 0.32
            g = 0.022 * acc * (2.0 if t_blk0 <= tk < t_blk1 else 1.0)
            put(gr, click(g, seed + k, 1.0 if k % 4 else 0.8), tk)
            if t_blk0 <= tk < t_blk1:                      # 32nds while the marks print
                put(gr, click(0.6 * g, seed + 40 + k), tk + beat / 8)
    put(fx, swell(0.05, seed), t_gap)
    seed += 1
    put(fx, swell(0.035, seed, 1.6), W(2, "Two"))
    seed += 1
    # the room: mains hum and fan air (loops)
    rng = np.random.default_rng(77)
    tt = np.arange(N + pad) / SR
    hum = sum(np.sin(2 * np.pi * 60 * k * tt + k) / k ** 1.4 for k in (1, 2, 3, 5))
    fan = band(rng.standard_normal(N + pad), 120, 2400) * (0.92 + 0.08 * np.sin(2 * np.pi * tt / dur * 5))
    bed = hum / max(1e-9, np.abs(hum).max()) * 0.006 + fan / max(1e-9, np.abs(fan).max()) * 0.02
    fx += bed
    # a soft duck on every beat (the pad breathes with the groove), off during the hush
    duck = np.ones(N + pad)
    nb_ = int((N + pad) / SR / beat) + 1
    for k in range(nb_):
        t0 = k * beat
        if t_hush0 <= t0 < t_hush1:
            continue
        i = int(t0 * SR)
        mlen = int(0.22 * SR)
        j = min(len(duck), i + mlen)
        duck[i:j] *= 1 - 0.22 * np.exp(-np.arange(j - i) / (0.07 * SR))
    pd *= duck
    for buf in (pd, bs, ep, gr, fx):                      # loop: what rings past the end wraps to the start
        buf[:len(buf) - N] += buf[N:]
    pd, bs, ep, gr, fx = pd[:N], bs[:N], ep[:N], gr[:N], fx[:N]
    music = pd + bs + ep + onepole_lp(gr, 9000.0)
    st = reverb(music)
    st += np.stack([fx, fx], 1)
    peak = np.abs(st).max()
    st *= 0.5 / max(peak, 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), marks {t_blk0:.2f}-{t_blk1:.2f}, "
          f"hush {t_hush0:.2f}-{t_hush1:.2f}, lesson from {t_les:.2f}")


if __name__ == "__main__":
    main()
