"""The film's score and its room, synthesised here (nothing to license, no melody from any record): THE JEWELLER'S
SHOWCASE AT NIGHT.

A slow, warm bed in B minor, about 84 bpm (a whole number of bars over the film): a soft string pad (detuned additive
saw partials through a low-pass, slow swells), a music-box celesta (two-operator FM bells, chord tones only), a round
sine bass, and a watch's tick-tock under the two watch scenes. Accents: a cascade of high bells when a gold figure
lands, a low bloom under 90.4%.

  the hook (lines 1-2)          Bm - G, the watch ticks, the bells pick out the chord; a cascade on 'ninety'
  the history (lines 3-4)       D - A - Bm - G, the pad opens; a single bell on 1984 and on the 1990s
  the books (lines 5-8)         Em - Bm - G - A, the bass walks a little; a cascade on 'seventy-nine'
  the dial (lines 9-10)         Bm - G, the tick returns while the gold sweeps round; a cascade on 'fifty'
  the lesson (lines 11-13)      G - A - Bm, thinner; the last bar rests on Bm so the loop falls back into the hook

Room (in the same file, so the mixer ducks it with the music): a quiet showroom hush. What rings past the end wraps
to the start, so the Short loops seamlessly. Timing comes from scene.py (audio/timing.json + words.json), so a new
voice re-times it.

  python3 films/154_titan_jewellery_90_percent/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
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


def bell(f, amp, dur=1.6, ratio=3.5, index=2.2, decay=0.55):
    """A music-box / celesta bell: two-operator FM, the brightness falling faster than the level."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    idx = index * np.exp(-t / 0.18)
    x = np.sin(2 * np.pi * f * t + idx * np.sin(2 * np.pi * f * ratio * t))
    x += 0.25 * np.sin(2 * np.pi * f * 2.0 * t) * np.exp(-t / 0.25)
    env = np.minimum(1, t / 0.002) * np.exp(-t / decay) * np.minimum(1, (dur - t) / 0.05)
    return norm(x * env, amp)


def pad(freqs, amp, dur, attack=0.8, release=0.9, fc=1400.0):
    """A soft string pad: per note two detuned additive saws (12 partials), slow swell, low-passed."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for f in freqs:
        for det in (-0.004, 0.004):
            ff = f * (1 + det)
            for k in range(1, 13):
                if k * ff > 6000:
                    break
                x += np.sin(2 * np.pi * k * ff * t + k * 1.3 + det * 900) / k
    x = lp(x, fc)
    env = np.minimum(1, t / attack) * np.minimum(1, np.maximum(0, (dur - t) / release))
    env *= 1 + 0.06 * np.sin(2 * np.pi * 0.35 * t)
    return norm(x * env, amp)


def bass(f, amp, dur, decay=0.9):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) + 0.18 * np.sin(2 * np.pi * 2 * f * t)
    env = np.minimum(1, t / 0.02) * np.exp(-t / decay) * np.minimum(1, (dur - t) / 0.08)
    return norm(x * env, amp)


def tick(amp, seed, hi=True):
    """A watch's tick (or the softer, lower tock)."""
    n = int(0.03 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    lo_, hi_ = (3500, 9000) if hi else (2200, 6000)
    x = band(rng.standard_normal(n), lo_, hi_) * np.exp(-t / 0.0025)
    x += 0.4 * np.sin(2 * np.pi * (4200 if hi else 3100) * t) * np.exp(-t / 0.004)
    return norm(x, amp)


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


CHORDS = {"Bm": ["B3", "D4", "F#4"], "G": ["G3", "B3", "D4"], "D": ["D4", "F#4", "A4"], "A": ["A3", "C#4", "E4"],
          "Em": ["E4", "G4", "B4"]}
ROOT_OF = {"Bm": "B1", "G": "G1", "D": "D2", "A": "A1", "Em": "E2"}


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
    t_hist = L(3) - 0.3
    t_books = L(5) - 0.3
    t_dial = L(9) - 0.3
    t_les = L(11) - 0.3
    pad_ = int(5 * SR)
    pd, bl, bs, tk, fx = (np.zeros(N + pad_) for _ in range(5))
    starts = [L(i) for i in sorted(doc.seg)]

    def clear(tb_):
        """No bell or bass starting just before or on a line's first word (it must cut through: the mix check heard
        "A company's" as "The company's" under a ringing bell)."""
        return not any(s0 - 0.65 <= tb_ <= s0 + 0.12 for s0 in starts)

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    last = nbars - 1
    for b in range(nbars):
        t0 = b * bar
        if t0 < t_hist:
            ch = ["Bm", "G"][b % 2]
        elif t0 < t_books:
            ch = ["D", "A", "Bm", "G"][b % 4]
        elif t0 < t_dial:
            ch = ["Em", "Bm", "G", "A"][b % 4]
        elif t0 < t_les:
            ch = ["Bm", "G"][b % 2]
        else:
            ch = ["G", "A", "Bm", "Bm"][b % 4]
        if b == last:
            ch = "Bm"
        notes = CHORDS[ch]
        put(pd, pad([hz(nn) for nn in notes], 0.11 if t0 < t_les else 0.085, bar * 1.12, 0.9, 1.0), t0)
        if clear(t0):
            put(bs, bass(hz(ROOT_OF[ch]) * 2, 0.16, bar * 0.95, 1.1), t0)
        if t_books <= t0 < t_dial and clear(t0 + 2 * beat):                 # the books: the bass steps up a fifth
            put(bs, bass(hz(ROOT_OF[ch]) * 3, 0.10, bar * 0.45, 0.6), t0 + 2 * beat)
        bell_notes = [up(n) for n in notes] + [up(notes[0], 2)]
        for k in range(4):
            tq = t0 + k * beat
            if b == last and k > 0:
                continue
            if t0 < t_hist or t_dial <= t0 < t_les:
                if k in (0, 2) and clear(tq):
                    put(bl, bell(hz(bell_notes[(b + k) % 4]), 0.05), tq)
            elif t0 < t_les:
                if clear(tq) and k != 3:
                    put(bl, bell(hz(bell_notes[(2 * b + k) % 4]), 0.042), tq)
                if k == 3 and clear(tq + beat / 2):
                    put(bl, bell(hz(bell_notes[(b + 1) % 4]), 0.03), tq + beat / 2)
            else:
                if k == 0 and clear(tq):
                    put(bl, bell(hz(bell_notes[b % 4]), 0.045, dur=2.2, decay=0.9), tq)
    # the watch: tick-tock every half beat in the hook and while the dial sweeps (lines 9-10)
    step = beat / 2
    i = 0
    tt = 0.0
    while tt < dur:
        on = tt < L(3) - 0.4 or (L(9) - 0.1 <= tt < E(10) + 0.6)
        if on:
            put(tk, tick(0.035 if i % 2 == 0 else 0.022, 300 + i, hi=(i % 2 == 0)), tt)
        i += 1
        tt = i * step
    # accents: a cascade of high bells on each landed gold figure, a low bloom under the hook
    def cascade(t0, base="B5", n=6, amp=0.03):
        sc = ["B5", "D6", "F#6", "A6", "B6", "D7", "F#7"]
        k0 = sc.index(base)
        for j in range(n):
            put(fx, bell(hz(sc[min(len(sc) - 1, k0 + j)]), amp * (1 - 0.08 * j), dur=1.2, decay=0.45), t0 + 0.045 * j)
    cascade(W(1, "ninety") + 0.02)
    put(fx, bass(hz("B1") * 2, 0.10, 2.4, 1.6), W(1, "ninety") - 0.02)
    put(fx, bell(hz("F#5"), 0.04, dur=2.0, decay=0.8), W(3, "nineteen") - 0.02)
    put(fx, bell(hz("A5"), 0.04, dur=2.0, decay=0.8), W(4, "nineties") - 0.02)
    cascade(W(4, "Tanishq") + 0.05, "D6", 5, 0.026)
    put(fx, bell(hz("D6"), 0.035, dur=1.6), W(6, "eighty") - 0.02)
    cascade(W(7, "seventy") + 0.02, "B5", 6, 0.03)
    put(fx, bell(hz("F#5"), 0.03, dur=1.4), W(8, "Five") - 0.02)
    cascade(W(9, "fifty") + 0.02, "B5", 7, 0.032)
    put(fx, bell(hz("D5"), 0.03, dur=1.4), W(10, "four") - 0.02)
    cascade(W(11, "gold") + 0.3, "D6", 5, 0.024)
    music = lp(0.8 * pd + bs + 0.9 * bl, 6500.0)
    # the room: a showroom hush (loops)
    tt = np.arange(N + pad_) / SR
    rng = np.random.default_rng(54)
    hush = lp(rng.standard_normal(N + pad_), 900.0)
    hum = np.sin(2 * np.pi * 50 * tt) + 0.4 * np.sin(2 * np.pi * 100 * tt + 1)
    fx += tk + norm(hush, 0.004) + norm(hum, 0.0012)
    music[:len(music) - N] += music[N:]
    fx[:len(fx) - N] += fx[N:]
    music, fx = music[:N], fx[:N]
    st = reverb(music)
    st += reverb(fx, 1.8, 0.24, 9)
    st *= 0.5 / max(np.abs(st).max(), 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), history {t_hist:.2f}, "
          f"books {t_books:.2f}, dial {t_dial:.2f}, lesson from {t_les:.2f}")


if __name__ == "__main__":
    main()
