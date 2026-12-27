"""The film's score and its room, synthesised here (nothing to license, no melody from any record): THE DARK STAGE.

A soundstage at night in D minor, about 92 bpm (a whole number of bars over the film): a soft electric piano on chord
tones (two-operator FM), a warm low-passed pad, a round sine bass, and under the money a faint projector flutter
(band-passed clicks at 24 a second, very low). Soft glass chimes when figures land. On 'dark' the music CUTS (only a
low thump and the ghost light's mains hum); the phone wakes the twist with a brighter, quicker part; the lesson
resolves and the last bar rests on Dm so the loop falls back into the hook.

  the hook, the money, the pitch (lines 1-5)   Dm - Bb - F - C (the flutter under it), a chime on 'six', 'ten'
  too few paid (lines 6-8)                     Gm - Dm - Bb - A, sparser; chimes on 'half', 'million'
  the blackout (line 9)                        silence from 'dark': a low thump, the hum
  the twist (lines 10-12)                      F - C - Dm - Bb, eighth-note piano, a chime on 'free'
  the lesson (lines 13-14)                     Bb - C - Dm, the last bar Dm

Room (in the same file, so the mixer ducks it with the music): a big empty stage (soft low noise). What rings past the
end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py (audio/timing.json + words.json), so
a new voice re-times it.

  python3 films/157_quibi_1_75_billion/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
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
BPM = 92.0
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


def flutter(n, amp, seed):
    """A projector's flutter: band-passed clicks at 24 a second with a slow wobble."""
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = band(rng.standard_normal(n), 1800, 6000)
    gate = (np.sin(2 * np.pi * 24.0 * t) > 0.82).astype(float)
    gate = lp(gate, 900.0)
    return norm(x * gate * (1 + 0.3 * np.sin(2 * np.pi * 0.4 * t)), amp)


def hum(n, amp):
    """The ghost light's mains hum: 60 Hz and its harmonics, soft."""
    t = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * 60.0 * k * t) / k ** 1.3 for k in range(1, 6))
    return norm(x, amp)


CHORDS = {"Dm": ["D4", "F4", "A4"], "Bb": ["Bb3", "D4", "F4"], "F": ["F3", "A3", "C4"], "C": ["C4", "E4", "G4"],
          "Gm": ["G3", "Bb3", "D4"], "A": ["A3", "C#4", "E4"]}
ROOT_OF = {"Dm": "D2", "Bb": "Bb1", "F": "F1", "C": "C2", "Gm": "G1", "A": "A1"}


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
    t_paid = L(6) - 0.3
    t_dark = W(9, "dark") - 0.02
    t_wake = W(10, "twist") - 0.1
    t_less = L(13) - 0.35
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
        if t_dark - 0.05 <= t0 < t_wake - 0.3:
            continue                                                   # the blackout: no music
        if t0 < t_paid:
            ch = ["Dm", "Bb", "F", "C"][b % 4]
        elif t0 < t_dark:
            ch = ["Gm", "Dm", "Bb", "A"][b % 4]
        elif t0 < t_less:
            ch = ["F", "C", "Dm", "Bb"][b % 4]
        else:
            ch = ["Bb", "C", "Dm", "Dm"][b % 4]
        if b == last:
            ch = "Dm"
        notes = CHORDS[ch]
        bl = bar * 1.12
        if t0 < t_dark < t0 + bl:
            bl = max(0.2, t_dark - t0 + 0.05)                          # cut on 'dark'
        put(pd, pad([hz(nn) for nn in notes], 0.10, bl, 0.9, min(1.0, bl * 0.3) if bl < bar else 1.0,
                    fc=900.0 if t0 < t_wake else 1400.0), t0)
        if clear(t0) and not (t0 < t_dark < t0 + bar * 0.95):
            put(bs, bass(hz(ROOT_OF[ch]) * 2, 0.15, bar * 0.95, 1.1), t0)
        tones = [up(n) for n in notes]
        twist = t_wake - 0.3 <= t0 < t_less
        for k in range(8 if twist else 4):
            tq = t0 + k * (beat / 2 if twist else beat)
            if b == last and k > 0:
                continue
            if t_dark - 0.1 <= tq < t_wake:
                continue
            if twist:
                if clear(tq) and k % 2 == 0 or (clear(tq) and k in (3, 7)):
                    put(ep, epiano(hz(tones[(b + k) % 3]), 0.040 if k % 2 else 0.05, 1.2, 0.5), tq)
            else:
                if k == 0 and clear(tq):
                    put(ep, epiano(hz(tones[b % 3]), 0.055, 2.2, 1.0), tq)
                if k == 2 and t0 >= t_less and clear(tq):
                    put(ep, epiano(hz(tones[(b + 1) % 3]), 0.04, 1.6, 0.8), tq)
    # the projector flutter under the money (lines 1-8), gone in the blackout
    n_fl = int((t_dark - 0.3) * SR)
    fl = flutter(n_fl, 0.010, 41)
    env = np.minimum(1, np.arange(n_fl) / (0.4 * SR)) * np.minimum(1, (n_fl - np.arange(n_fl)) / (0.25 * SR))
    put(pu, fl * env, 0.0)
    # accents
    for tb in (W(2, "six"), W(4, "ten"), W(7, "half"), W(8, "million") - 0.05, W(11, "free")):
        put(fx, chime(0.03), tb + 0.02)
    put(fx, bass(hz("D1") * 2, 0.16, 2.4, 1.2), t_dark)                # the lights go out
    t_l10 = L(10)
    nh = int((t_l10 - 0.05 - t_dark) * SR)
    hh = hum(nh, 0.008) * np.minimum(1, np.arange(nh) / (0.15 * SR)) * np.minimum(1, (nh - np.arange(nh)) / (0.3 * SR))
    put(fx, hh, t_dark)
    put(fx, swell(hz("D3"), hz("D4"), 0.03, max(0.3, t_l10 - 0.08 - (t_wake - 0.6))), t_wake - 0.6)   # the phone wakes (ends before "The twist")
    music = lp(0.8 * pd + bs + ep + pu, 6500.0)
    # the room: a big empty stage (loops)
    rng = np.random.default_rng(57)
    room = lp(rng.standard_normal(N + pad_), 380.0)
    fx += norm(room, 0.003)
    music[:len(music) - N] += music[N:]
    fx[:len(fx) - N] += fx[N:]
    music, fx = music[:N], fx[:N]
    st = reverb(music, 2.6, 0.3)
    st += reverb(fx, 2.2, 0.26, 9)
    st *= 0.5 / max(np.abs(st).max(), 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), paid {t_paid:.2f}, "
          f"dark {t_dark:.2f}, wake {t_wake:.2f}, lesson {t_less:.2f}")


if __name__ == "__main__":
    main()
