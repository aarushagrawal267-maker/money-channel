"""The film's score and its air, synthesised here (nothing to license, no melody from any record): THE COUCH IN TV
LIGHT, a living room late at night with the set on.

A minor, about 80 bpm (a whole number of bars over the film): soft electric-piano chords (two-operator FM, a slow
tremolo), a round sine bass, and from the deal on a muted kick and a brushed hat. Under everything the room: the set's
low mains hum and a faint hiss of static (whole cycles over the film, so it loops). The film's own sounds: the slips
riffling off the pad onto the cushions (soft paper flicks), and a low swell under the 254%.

  hook (lines 1-2)        Am - F - C - G, the piano alone
  the deal (lines 3-6)    Am - F - C - G, kick and hat come in
  the cost (lines 7-9)    Dm - Am - E - E, bass and kick only, darker
  the lesson (10-13)      F - G - C - Am, everything back; the last bar on Am so the loop falls back into the hook

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/165_rent_to_own_tv/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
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
BPM = 80.0
NOTES = {"C": -9, "C#": -8, "D": -7, "D#": -6, "E": -5, "F": -4, "F#": -3, "G": -2, "G#": -1, "A": 0, "A#": 1, "B": 2,
         "Bb": 1}


def hz(name):
    n, octv = name[:-1], int(name[-1])
    return A4 * 2 ** ((NOTES[n] + 12 * (octv - 4)) / 12)


def lp(x, fc):
    nfft = 1 << (len(x) - 1).bit_length()
    f = np.fft.rfftfreq(nfft, 1 / SR)
    h = 1 / np.sqrt(1 + (f / fc) ** 4)
    return np.fft.irfft(np.fft.rfft(x, nfft) * h, nfft)[: len(x)]


def hp(x, fc):
    nfft = 1 << (len(x) - 1).bit_length()
    f = np.fft.rfftfreq(nfft, 1 / SR)
    h = 1 / np.sqrt(1 + (fc / np.maximum(f, 1e-3)) ** 4)
    return np.fft.irfft(np.fft.rfft(x, nfft) * h, nfft)[: len(x)]


def bp(x, lo, hi):
    return hp(lp(x, hi), lo)


def norm(x, amp):
    return x / max(1e-9, np.abs(x).max()) * amp


def epiano(f, dur, amp=1.0, vel=0.7):
    """Two-operator FM (ratio 1:1, a decaying index): a soft electric-piano tine."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    idx = (0.6 + 1.6 * vel) * np.exp(-t / 0.25) + 0.25
    mod = np.sin(2 * np.pi * f * t) * idx
    x = np.sin(2 * np.pi * f * t + mod) * np.exp(-t / 1.6)
    x += 0.18 * np.sin(2 * np.pi * 4.0 * f * t) * np.exp(-t / 0.08)          # the tine's tick
    env = np.minimum(1, t / 0.004) * np.minimum(1, (dur - t) / 0.25)
    return norm(x * env, amp)


def bass(f, dur, amp=1.0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(4 * np.pi * f * t) * np.exp(-t / 0.2)
    env = np.minimum(1, t / 0.01) * np.exp(-t / 1.4) * np.minimum(1, (dur - t) / 0.12)
    return norm(lp(x * env, 600.0), amp)


def kick(amp, seed=1):
    rng = np.random.default_rng(seed)
    n = int(0.4 * SR)
    t = np.arange(n) / SR
    f = 52 + 70 * np.exp(-t / 0.03)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.16) + 0.08 * rng.standard_normal(n) * np.exp(-t / 0.004)
    return norm(lp(x, 700.0), amp)


def hat(amp, seed):
    """A brushed hat: a soft swish of high noise."""
    rng = np.random.default_rng(seed)
    n = int(0.22 * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 5000, 11000) * (np.minimum(1, t / 0.02) * np.exp(-t / 0.06))
    return norm(x, amp)


def flick(amp, seed):
    """A slip of paper flicked off a pad and landing: a short dry paper swish and a tap."""
    rng = np.random.default_rng(seed)
    n = int(0.16 * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 1500, 7000) * np.exp(-t / 0.03) * np.minimum(1, t / 0.008)
    x += 0.5 * bp(rng.standard_normal(n), 300, 2000) * np.exp(-((t - 0.11) / 0.008) ** 2)
    return norm(x, amp)


def swell(amp, dur=1.6):
    """A low swell that leans in (the 254%)."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = hz("A1") * (1 + 0.02 * t)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.5 * np.sin(2 * np.pi * np.cumsum(f * 1.5) / SR)
    env = np.sin(np.pi * np.minimum(1, t / dur)) ** 1.6
    return norm(x * env, amp)


def room(n, seed=7):
    """The set's low mains hum (60 Hz and its harmonics) and a faint hiss of static; whole cycles over the film."""
    rng = np.random.default_rng(seed)
    t = np.arange(n) / SR
    T = n / SR
    f0 = round(60.0 * T) / T                          # a whole number of hum cycles over the film
    hum = sum(g * np.sin(2 * np.pi * k * f0 * t + k) for k, g in ((1, 1.0), (2, 0.5), (3, 0.3), (5, 0.12)))
    hiss = bp(rng.standard_normal(n), 2500.0, 9000.0)
    hiss = hiss / (np.abs(hiss).max() + 1e-9)
    env = 0.8 + 0.2 * np.sin(2 * np.pi * 3 * t / T + 0.6)
    return norm(hum, 1.0) * 0.6 + hiss * 0.5 * env


def reverb(x, secs=1.6, mix=0.22, seed=7):
    rng = np.random.default_rng(seed)
    n = int(secs * SR)
    t = np.arange(n) / SR
    outs = []
    for ch in range(2):
        ir = rng.standard_normal(n) * np.exp(-t * 6.9 / secs)
        k = np.exp(-np.arange(32) / 7.0)
        ir = np.convolve(ir, k / k.sum(), mode="same")
        ir[: int(0.015 * SR)] = 0
        ir /= np.sqrt((ir ** 2).sum())
        m = len(x) + n - 1
        nfft = 1 << (m - 1).bit_length()
        wet = np.fft.irfft(np.fft.rfft(x, nfft) * np.fft.rfft(ir, nfft), nfft)
        full = wet[: len(x)].copy()           # the reverb tail past the end wraps to the start (the Short loops)
        tail = wet[len(x): m]
        full[: len(tail)] += tail
        outs.append((1 - mix) * x + mix * full * 2.0)
    return np.stack(outs, 1)


CHORDS = {"Am": ["A3", "C4", "E4", "G4"], "F": ["F3", "A3", "C4", "E4"], "C": ["C4", "E4", "G4", "B4"],
          "G": ["G3", "B3", "D4", "F4"], "Dm": ["D4", "F4", "A4", "C5"], "E": ["E3", "G#3", "B3", "D4"]}
ROOT_OF = {"Am": "A1", "F": "F1", "C": "C2", "G": "G1", "Dm": "D2", "E": "E1"}


def main():
    doc = engine.Doc(HERE)
    spec = importlib.util.spec_from_file_location("scene", HERE / "scene.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    film = m.build_film(doc)
    T = m.Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    N = int(round(dur * SR))
    nbars = max(4, int(round(dur / (4 * 60 / BPM))))
    bar = dur / nbars
    beat = bar / 4
    t_deal, t_cost, t_less = L(3) - 0.3, L(7) - 0.3, L(10) - 0.3
    pad_ = int(5 * SR)
    ms, bs, fx = (np.zeros(N + pad_) for _ in range(3))
    starts = [L(i) for i in sorted(doc.seg)]

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    last = nbars - 1
    cache = {}
    kk = [kick(1.0, s) for s in range(2)]
    hh = [hat(1.0, s) for s in range(4)]
    for b in range(nbars):
        t0 = b * bar
        if t0 < t_deal:
            ch, sec = ["Am", "F", "C", "G"][b % 4], 0
        elif t0 < t_cost:
            ch, sec = ["Am", "F", "C", "G"][(b - int(t_deal // bar)) % 4], 1
        elif t0 < t_less:
            ch, sec = ["Dm", "Am", "E", "E"][(b - int(t_cost // bar)) % 4], 2
        else:
            ch, sec = ["F", "G", "C", "Am"][(b - int(t_less // bar)) % 4], 3
        if b == last:
            ch = "Am"
        notes = CHORDS[ch]
        # the piano: a soft chord on 1, a broken answer on the "and" of 3 (sparser in the cost section)
        hits = [(0.0, notes, 0.6)] + ([(2.5, notes[1:], 0.45)] if sec != 2 else [(3.0, notes[2:], 0.35)])
        for (bt, nn, vel) in hits:
            te = t0 + bt * beat
            for q, nm in enumerate(nn):
                key = (nm, round(vel, 2))
                if key not in cache:
                    cache[key] = epiano(hz(nm), beat * 3.2, 1.0, vel)
                g = 0.026 * (0.8 if q else 1.0)
                if any(s0 - 0.15 <= te <= s0 + 0.05 for s0 in starts):
                    g *= 0.7
                put(ms, cache[key] * g, te + 0.012 * q)
        put(bs, bass(hz(ROOT_OF[ch]), bar * 0.95, 1.0) * (0.05 if sec else 0.035), t0)
        if sec >= 1:
            for q in range(4):
                if q in (0, 2) or (sec == 3 and q == 3):
                    put(bs, kk[q % 2] * (0.07 if q == 0 else 0.05), t0 + q * beat)
                if sec != 2:
                    for h in (1, 3):
                        put(ms, hh[(b + q + h) % 4] * 0.012, t0 + q * beat + h * beat / 2)
    # the room: the set's hum and static all film
    fx[:N] += room(N) * 0.006
    # the film's own sounds
    d0, d1 = film._deal
    for j, td in enumerate(film._deal_t):
        put(fx, flick(0.03 + 0.01 * (j % 3 == 0), 300 + j), td - 0.05)
    put(fx, swell(0.04, 1.7), film._swell)
    music = lp(ms + bs, 9000.0)
    music[:len(music) - N] += music[N:]
    fx[:len(fx) - N] += fx[N:]
    music, fx = music[:N], fx[:N]
    st = reverb(music, 1.6, 0.22)
    st += reverb(fx, 0.5, 0.08, 9)
    st *= 0.5 / max(np.abs(st).max(), 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), deal {t_deal:.2f}, "
          f"cost {t_cost:.2f}, lesson {t_less:.2f}")


if __name__ == "__main__":
    main()
