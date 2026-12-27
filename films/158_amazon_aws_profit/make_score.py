"""The film's score and its room, synthesised here (nothing to license, no melody from any record): THE COLD AISLE.

A data hall at night in A minor, about 96 bpm (a whole number of bars over the film): a soft electric piano on chord
tones (two-operator FM), a cool low-passed pad, a round sine bass; under it the hall itself: the hiss of the cooling
air (low-passed noise, slowly breathing) and, under the floor squares, faint data blips (short high sine pips on a
sixteenth grid). Soft glass chimes when figures land. 'Now follow the profit' rises into a brighter part for the
profit; the lesson resolves and the last bar rests on Am so the loop falls back into the hook.

  the hook, the sales field (lines 1-7)   Am - F - C - G, a chime on 'seven', 'five', 'eighteen'
  the profit (lines 8-10)                 a swell into F - G - Am - C, quicker piano; chimes on 'eighty', 'fifty-seven'
  why (lines 11-12)                       F - C - G - Am; chimes on 'thirty-five', 'six'
  the lesson (lines 13-14)                F - G - Am, the last bar Am

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/158_amazon_aws_profit/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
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


def epiano(f, amp, dur=1.8, decay=0.9):
    """A soft electric piano: FM ratio 1 with a fast-falling index (the tine's bark), a touch of the 14th partial."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    idx = 1.6 * np.exp(-t / 0.12) + 0.25
    x = np.sin(2 * np.pi * f * t + idx * np.sin(2 * np.pi * f * t))
    x += 0.08 * np.sin(2 * np.pi * f * 14.0 * t) * np.exp(-t / 0.03)
    env = np.minimum(1, t / 0.004) * np.exp(-t / decay) * np.minimum(1, (dur - t) / 0.06)
    return norm(x * env, amp)


def pad(freqs, amp, dur, attack=0.9, release=1.0, fc=1100.0):
    """A warm pad: per note two detuned additive saws (10 partials), slow swell, low-passed."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for f in freqs:
        for det in (-0.0035, 0.0035):
            ff = f * (1 + det)
            for k in range(1, 11):
                if k * ff > 5000:
                    break
                x += np.sin(2 * np.pi * k * ff * t + k * 1.1 + det * 700) / k
    x = lp(x, fc)
    env = np.minimum(1, t / attack) * np.minimum(1, np.maximum(0, (dur - t) / release))
    env *= 1 + 0.05 * np.sin(2 * np.pi * 0.3 * t)
    return norm(x * env, amp)


def bass(f, amp, dur, decay=0.9):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) + 0.15 * np.sin(2 * np.pi * 2 * f * t)
    env = np.minimum(1, t / 0.02) * np.exp(-t / decay) * np.minimum(1, (dur - t) / 0.08)
    return norm(x * env, amp)


def swell(f0, f1, amp, dur):
    """A slow rising pad tone (the climb): a gliding saw stack, low-passed, fading in."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = f0 * (f1 / f0) ** (t / dur)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = sum(np.sin(k * ph) / k for k in range(1, 8))
    x = lp(x, 1800.0)
    env = (t / dur) ** 1.5 * np.minimum(1, (dur - t) / 0.05)
    return norm(x * env, amp)


def reverb(x, secs=2.2, mix=0.26, seed=7):
    rng = np.random.default_rng(seed)
    n = int(secs * SR)
    t = np.arange(n) / SR
    outs = []
    for ch in range(2):
        ir = rng.standard_normal(n) * np.exp(-t * 6.9 / secs)
        k = np.exp(-np.arange(32) / 7.0)
        ir = np.convolve(ir, k / k.sum(), mode="same")
        ir[: int(0.022 * SR)] = 0
        ir /= np.sqrt((ir ** 2).sum())
        m = len(x) + n - 1
        nfft = 1 << (m - 1).bit_length()
        wet = np.fft.irfft(np.fft.rfft(x, nfft) * np.fft.rfft(ir, nfft), nfft)
        full = wet[: len(x)].copy()           # the reverb tail past the end wraps to the start (the Short loops)
        tail = wet[len(x): m]
        full[: len(tail)] += tail
        outs.append((1 - mix) * x + mix * full * 2.0)
    return np.stack(outs, 1)


def chime(amp, f=1567.98):
    """A soft glass chime: two sine tones a major sixth apart, bell-like decay (generic, no device's alert)."""
    out = np.zeros(int(0.9 * SR))
    for k, (ff, dt, g) in enumerate(((f, 0.0, 1.0), (f * 1.335, 0.11, 0.8))):
        n = int(0.75 * SR)
        t = np.arange(n) / SR
        x = (np.sin(2 * np.pi * ff * t) + 0.18 * np.sin(2 * np.pi * ff * 2.76 * t) * np.exp(-t / 0.05))
        x *= np.minimum(1, t / 0.003) * np.exp(-t / 0.28) * g
        i = int(dt * SR)
        out[i:i + n] += x[: len(out) - i]
    return norm(out, amp)


def tick(amp, seed):
    """A quiet clock-like tick: a very short band-passed click."""
    n = int(0.05 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = band(rng.standard_normal(n), 2800, 7000) * np.exp(-t / 0.008) * np.minimum(1, t / 0.0015)
    return norm(x, amp)


def up(n, k=1):
    return n[:-1] + str(int(n[-1]) + k)



def air(n, amp, seed):
    """The cooling air of a data hall: low-passed noise that breathes slowly."""
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = lp(rng.standard_normal(n), 900.0) + 0.3 * band(rng.standard_normal(n), 2000, 5000)
    return norm(x * (1 + 0.18 * np.sin(2 * np.pi * 0.11 * t) + 0.08 * np.sin(2 * np.pi * 0.37 * t)), amp)


def blip(f, amp):
    n = int(0.09 * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.018) * np.minimum(1, t / 0.002)
    return norm(x, amp)


CHORDS = {"Am": ["A3", "C4", "E4"], "F": ["F3", "A3", "C4"], "C": ["C4", "E4", "G4"], "G": ["G3", "B3", "D4"],
          "E": ["E3", "G#3", "B3"], "Dm": ["D4", "F4", "A4"]}
ROOT_OF = {"Am": "A1", "F": "F1", "C": "C2", "G": "G1", "E": "E1", "Dm": "D2"}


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
    t_profit = L(8) - 0.1
    t_why = L(11) - 0.3
    t_less = L(13) - 0.3
    pad_ = int(5 * SR)
    pd, ep, bs, pu, fx = (np.zeros(N + pad_) for _ in range(5))
    starts = [L(i) for i in sorted(doc.seg)]

    def clear(tb_):
        """No piano note or bass starting just before or on a line's first word (it must cut through)."""
        return not any(s0 - 0.65 <= tb_ <= s0 + 0.12 for s0 in starts)

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    last = nbars - 1
    for b in range(nbars):
        t0 = b * bar
        if t0 < t_profit:
            ch = ["Am", "F", "C", "G"][b % 4]
        elif t0 < t_why:
            ch = ["F", "G", "Am", "C"][b % 4]
        elif t0 < t_less:
            ch = ["F", "C", "G", "Am"][b % 4]
        else:
            ch = ["F", "G", "Am", "Am"][b % 4]
        if b == last:
            ch = "Am"
        notes = CHORDS[ch]
        bright = t_profit <= t0 < t_less
        put(pd, pad([hz(nn) for nn in notes], 0.10, bar * 1.12, 0.9, 1.0, fc=1300.0 if bright else 900.0), t0)
        if clear(t0):
            put(bs, bass(hz(ROOT_OF[ch]) * 2, 0.15, bar * 0.95, 1.1), t0)
        tones = [up(n) for n in notes]
        for k in range(8 if bright else 4):
            tq = t0 + k * (beat / 2 if bright else beat)
            if b == last and k > 0:
                continue
            if bright:
                if clear(tq) and (k % 2 == 0 or k in (3, 7)):
                    put(ep, epiano(hz(tones[(b + k) % 3]), 0.040 if k % 2 else 0.05, 1.2, 0.5), tq)
            else:
                if k == 0 and clear(tq):
                    put(ep, epiano(hz(tones[b % 3]), 0.055, 2.2, 1.0), tq)
                if k == 2 and t0 >= t_less and clear(tq):
                    put(ep, epiano(hz(tones[(b + 1) % 3]), 0.04, 1.6, 0.8), tq)
    # the data blips under the floor squares (lines 4-12), very low, on a sixteenth grid
    rng = np.random.default_rng(23)
    t_b0, t_b1 = L(4), E(12)
    k = 0
    tq = t_b0
    while tq < t_b1:
        if rng.random() < 0.28:
            put(pu, blip(rng.choice([2093.0, 2637.0, 3136.0, 3520.0]), 0.010), tq)
        tq += beat / 4
        k += 1
    # accents
    for tb in (W(4, "seven"), W(5, "five"), W(7, "eighteen"), W(9, "eighty"), W(10, "Fifty-seven"),
               W(11, "thirty-five"), W(12, "six")):
        put(fx, chime(0.03, 1760.0), tb + 0.02)
    put(fx, swell(hz("A2"), hz("A3"), 0.03, max(0.3, L(8) - 0.08 - (E(7) - 0.4))), E(7) - 0.4)   # into the profit
    music = lp(0.8 * pd + bs + ep + pu, 6500.0)
    # the room: the hall's cooling air (loops)
    fx += air(N + pad_, 0.004, 57)
    music[:len(music) - N] += music[N:]
    fx[:len(fx) - N] += fx[N:]
    music, fx = music[:N], fx[:N]
    st = reverb(music, 2.4, 0.28)
    st += reverb(fx, 1.8, 0.22, 9)
    st *= 0.5 / max(np.abs(st).max(), 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), profit {t_profit:.2f}, "
          f"why {t_why:.2f}, lesson {t_less:.2f}")


if __name__ == "__main__":
    main()
