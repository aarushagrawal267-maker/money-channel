"""The film's score and its room, synthesised here (nothing to license, no melody from any game): THE ARCADE SCREEN
AFTER HOURS.

A soft chip-tune bed in A minor turning to C major for the comeback, about 100 bpm (a whole number of bars over the
film): a band-limited 25 % pulse-wave arpeggio (additive, so it never aliases), a triangle-wave bass, a hushed noise
hat, all through a gentle low-pass so it sits under the voice like a cabinet heard across an empty arcade.

  the hook (lines 1-2)          Am - F, a slow arpeggio; a bright blip as 13.56M lights, a chord stab as 157.20M lands
  the flop (lines 3-5)          Dm - Am - E - Am, the bass walks; a falling four-note phrase after 'years' (GAME OVER?)
  the comeback (lines 6-9)      C - G - Am - F, the arpeggio doubles and the hats come in; a
                                quick run of rising blips as the tower of blocks builds; a little rising fanfare on
                                NEW RECORD!
  the lesson (lines 10-12)      C - G - F - C, thinner; the last bar rests so the loop falls back into the hook

Room (in the same file, so the mixer ducks it with the music): the hum of a CRT and a faint static hiss. What rings past
the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py (audio/timing.json +
words.json), so a new voice re-times it.

  python3 films/153_nintendo_wii_u_to_switch/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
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
NOTES = {"C": -9, "C#": -8, "Db": -8, "D": -7, "D#": -6, "Eb": -6, "E": -5, "F": -4, "F#": -3, "G": -2, "G#": -1, "A": 0,
         "A#": 1, "Bb": 1, "B": 2}


def hz(name):
    n, octv = name[:-1], int(name[-1])
    return A4 * 2 ** ((NOTES[n] + 12 * (octv - 4)) / 12)


def lp(x, fc):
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


def pulse(f, amp, dur, duty=0.25, decay=0.18, fmax=4200.0, vib=0.0):
    """A band-limited pulse wave note (additive harmonics up to fmax), a quick attack and a soft decay."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    ph = 2 * np.pi * f * t
    if vib:
        ph += vib * np.sin(2 * np.pi * 5.5 * t) * np.minimum(1, t / 0.15)
    x = np.zeros(n)
    k = 1
    while k * f < fmax:
        x += np.sin(np.pi * k * duty) / k * np.sin(k * ph)
        k += 1
    env = np.minimum(1, t / 0.004) * np.exp(-t / decay) * np.minimum(1, (dur - t) / 0.02)
    return norm(x * env, amp)


def tri(f, amp, dur, decay=0.5):
    """A triangle-wave bass note (odd harmonics, 1/k^2)."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    k = 1
    s = 1
    while k * f < 3000:
        x += s * np.sin(2 * np.pi * k * f * t) / k ** 2
        k += 2
        s = -s
    env = np.minimum(1, t / 0.006) * np.exp(-t / decay) * np.minimum(1, (dur - t) / 0.03)
    return norm(x * env, amp)


def hat(amp, seed):
    n = int(0.06 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    return norm(band(rng.standard_normal(n), 5000, 12000) * np.exp(-t / 0.012), amp)


def reverb(x, secs=1.8, mix=0.22, seed=7):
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


CHORDS = {"Am": ["A3", "C4", "E4"], "F": ["F3", "A3", "C4"], "Dm": ["D3", "F3", "A3"], "E": ["E3", "G#3", "B3"],
          "C": ["C4", "E4", "G4"], "G": ["G3", "B3", "D4"]}
ROOT_OF = {"Am": "A1", "F": "F1", "Dm": "D2", "E": "E1", "C": "C2", "G": "G1"}


def up(n, k=1):
    return n[:-1] + str(int(n[-1]) + k)


def main():
    doc = engine.Doc(HERE)
    spec = importlib.util.spec_from_file_location("scene", HERE / "scene.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    m.build_film(doc)
    T = m.Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    N = int(round(dur * SR))
    nbars = max(4, int(round(dur / (4 * 60 / BPM))))
    bar = dur / nbars
    beat = bar / 4
    t_flop = L(3) - 0.2
    t_back = L(6) - 0.25
    t_les = L(10) - 0.2
    t_thin = L(12) - 0.1
    pad = int(4 * SR)
    ar, bs, ht, fx = (np.zeros(N + pad) for _ in range(4))
    starts = [L(i) for i in sorted(doc.seg)]

    def clear(tb_):
        """No note or stroke right on a line's first word (its consonant must cut through)."""
        return not any(s0 - 0.25 <= tb_ <= s0 + 0.1 for s0 in starts)

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    seed = 1
    last = nbars - 1
    for b in range(nbars):
        t0 = b * bar
        if t0 < t_flop:
            ch = ["Am", "F"][b % 2]
        elif t0 < t_back:
            ch = ["Dm", "Am", "E", "Am"][b % 4]
        elif t0 < t_les:
            ch = ["C", "G", "Am", "F"][b % 4]
        else:
            ch = ["C", "G", "F", "C"][b % 4]
        if b == last:
            ch = "Am"
        notes = CHORDS[ch] + [up(n) for n in CHORDS[ch]]
        for k in range(4):
            tq = t0 + k * beat
            seed += 1
            if b == last:
                continue
            if t0 < t_flop:                                   # the hook: slow arpeggio, bass on 1
                if k == 0 and clear(tq):
                    put(bs, tri(hz(ROOT_OF[ch]) * 2, 0.10, bar * 0.9, 0.9), tq)
                if clear(tq):
                    put(ar, pulse(hz(notes[(k * 2) % 6]) * 2, 0.030, beat * 0.95, 0.25, 0.22), tq)
            elif t0 < t_back:                                 # the flop: walking bass, offbeat arpeggio, hats
                if clear(tq):
                    put(bs, tri(hz(ROOT_OF[ch]) * (2 if k % 2 == 0 else 3), 0.09, beat * 0.9, 0.35), tq)
                if clear(tq + beat / 2):
                    put(ar, pulse(hz(notes[(b + k * 2) % 6]) * 2, 0.024, beat * 0.45, 0.125, 0.12), tq + beat / 2)
                if k in (1, 3) and clear(tq):
                    put(ht, hat(0.010, seed), tq)
            elif t0 < t_les:                                  # the comeback: brighter, doubled arpeggio
                if clear(tq):
                    put(bs, tri(hz(ROOT_OF[ch]) * 2, 0.10, beat * 0.9, 0.4), tq)
                for h_ in (0, 1):
                    th_ = tq + h_ * beat / 2
                    if clear(th_):
                        put(ar, pulse(hz(notes[(k * 2 + h_ * 3) % 6]) * 2, 0.026, beat * 0.45, 0.25, 0.14), th_)
                if clear(tq + beat / 2):
                    put(ht, hat(0.012, seed + 9), tq + beat / 2)
            elif t0 < t_thin:                                 # the lesson: lifts, thins
                if k == 0 and clear(tq):
                    put(bs, tri(hz(ROOT_OF[ch]) * 2, 0.08, bar * 0.9, 0.8), tq)
                if k in (0, 2) and clear(tq):
                    put(ar, pulse(hz(notes[(b + k) % 6]) * 2, 0.028, beat * 1.6, 0.25, 0.35, vib=0.02), tq)
            else:
                if k == 0 and clear(tq):
                    put(ar, pulse(hz("E5"), 0.022, beat * 2, 0.25, 0.5), tq)
    # accents
    put(fx, pulse(hz("E6"), 0.020, 0.25, 0.5, 0.08), W(1, "Thirteen") + 0.03)
    for i, nm in enumerate(["A4", "C5", "E5"]):                       # chord stab as 157.20M lands
        put(fx, pulse(hz(nm), 0.020, 0.5, 0.25, 0.2), W(2, "one") - 0.02)
    t_go = E(5) + 0.08
    for i, nm in enumerate(["E5", "C5", "A4", "E4"]):                 # a falling phrase (GAME OVER?)
        put(fx, pulse(hz(nm), 0.032, 0.22 if i < 3 else 0.5, 0.5, 0.12 if i < 3 else 0.25), t_go + 0.11 * i)
    t_tw = L(9) - 0.12
    scale = ["C5", "D5", "E5", "G5", "A5", "C6", "D6", "E6", "G6", "A6", "C7"]
    for i in range(16):                                               # a blip per row of the tower
        put(fx, pulse(hz(scale[min(len(scale) - 1, i * len(scale) // 16)]), 0.010, 0.07, 0.5, 0.03),
            t_tw + 0.8 * 0.8 * i / 15)
    t_rec = W(8, "DS") - 0.05
    for i, nm in enumerate(["C5", "E5", "G5", "C6"]):                 # NEW RECORD!
        put(fx, pulse(hz(nm), 0.026 - 0.002 * i, 0.16 if i < 3 else 0.5, 0.25, 0.08 if i < 3 else 0.3), t_rec + 0.08 * i)
    t_eleven = W(9, "eleven") - 0.02
    put(fx, pulse(hz("G5"), 0.02, 0.4, 0.25, 0.2), t_eleven)
    put(fx, pulse(hz("C6"), 0.02, 0.6, 0.25, 0.3), t_eleven + 0.07)
    for i, nm in enumerate(["C5", "E5", "G5"]):                       # one blip per lesson item
        put(fx, pulse(hz(nm), 0.016, 0.12, 0.5, 0.05), [W(11, "Find"), W(11, "fix"), W(11, "keep")][i] - 0.02)
    music = lp(0.9 * ar + bs + ht, 5200.0)
    # the room: a CRT's hum and static (loops)
    tt = np.arange(N + pad) / SR
    rng = np.random.default_rng(78)
    hum = sum(np.sin(2 * np.pi * 60 * kk * tt + kk) / kk ** 1.5 for kk in (1, 2, 3))
    hiss = band(rng.standard_normal(N + pad), 2000, 9000)
    fx += norm(hum, 0.0025) + norm(hiss, 0.0016)
    music[:len(music) - N] += music[N:]
    fx[:len(fx) - N] += fx[N:]
    music, fx = music[:N], fx[:N]
    st = reverb(music)
    st += reverb(fx, 1.5, 0.2, 9)
    st *= 0.5 / max(np.abs(st).max(), 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), flop {t_flop:.2f}, "
          f"comeback {t_back:.2f}, lesson from {t_les:.2f}")


if __name__ == "__main__":
    main()
