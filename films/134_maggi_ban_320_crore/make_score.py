"""The film's score and its location sound, synthesised here (nothing to license): a kirana lane at night.

Music: a tanpura-like drone on D (Pa-Sa-Sa-Sa: A2 D3 D3 D2, each string a buzzing stack of harmonics with the slow
'jawari' shimmer), a tabla-like pulse at about 92 bpm in 4/4 (a low 'dha' bloom on 1 and 3, a ringing 'na' on 2 and
4, soft 'ti' fills on the offbeats) and a few santoor-like plucks (struck sines with a bright transient) on a D minor
pentatonic phrase. The pulse stops dead when the shop's tube light stutters ("In June 2015", the ban) and only the
drone carries the ban, the recall and the furnace (and leaves the voice's sibilants clear on 'F S S A I'); it comes back on the court's 'set the ban aside', now with the plucks on a
brighter D major phrase, and thins out for the lesson. The film's length is a whole number of bars and what rings
past the end wraps to the start, so the Short loops seamlessly.

Location sound (part of the same file, so the mixer ducks it with the music): the fire (a crackle of random
filtered clicks over a low roar) under the hook (frame 0 and the return at the end) and the furnace (line 8), and the
steel rolling shutter's rattle each time it rolls down or up (a train of slat clicks plus a metallic band of noise).

Timing comes from scene.py (audio/timing.json + words.json), so a new voice re-times it.

  python3 films/134_maggi_ban_320_crore/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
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


def hz(name):
    names = {"C": -9, "D": -7, "E": -5, "F": -4, "G": -2, "A": 0, "B": 2}
    n = names[name[0]]
    rest = name[1:]
    if rest[0] in "#b":
        n += 1 if rest[0] == "#" else -1
        rest = rest[1:]
    return A4 * 2 ** ((n + 12 * (int(rest) - 4)) / 12)


def band(x, lo, hi):
    n = len(x)
    nfft = 1 << (n - 1).bit_length()
    f = np.fft.rfftfreq(nfft, 1 / SR)
    m = ((f >= lo) & (f <= hi)).astype(float)
    return np.fft.irfft(np.fft.rfft(x, nfft) * m, nfft)[:n]


def onepole_lp(x, fc):
    n = len(x)
    nfft = 1 << (n - 1).bit_length()
    f = np.fft.rfftfreq(nfft, 1 / SR)
    h = 1 / np.sqrt(1 + (f / fc) ** 2)
    return np.fft.irfft(np.fft.rfft(x, nfft) * h, nfft)[:n]


def tanpura_string(freq, dur, amp, seed):
    """One plucked tanpura string: many harmonics whose levels breathe slowly (the jawari buzz), long decay."""
    n = int((dur + 2.5) * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    for k in range(1, 16):
        if freq * k > 9000:
            break
        ph = rng.uniform(0, 6.28)
        breathe = 0.55 + 0.45 * np.sin(2 * np.pi * rng.uniform(0.15, 0.6) * t + rng.uniform(0, 6.28))
        lvl = (1.0 / k ** 0.9) * (1.6 if 4 <= k <= 9 else 1.0)
        x += lvl * breathe * np.sin(2 * np.pi * freq * k * t + ph)
    env = np.minimum(1.0, t / 0.02) * np.exp(-t / (dur * 1.4 + 1.0))
    return x * env * amp / 4.0


def dha(amp, seed=0):
    """A low tabla stroke: a pitch-bending sine bloom (the bayan) plus a short skin slap."""
    n = int(0.9 * SR)
    t = np.arange(n) / SR
    f = 78 + 46 * np.exp(-t / 0.08)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.32)
    rng = np.random.default_rng(seed)
    x += 0.25 * band(rng.standard_normal(n), 300, 2500) * np.exp(-t / 0.012)
    return x * amp


def na(amp, seed=0):
    """A ringing treble tabla stroke (the dayan): a few inharmonic partials around 520 Hz, quick decay."""
    n = int(0.6 * SR)
    t = np.arange(n) / SR
    x = (np.sin(2 * np.pi * 520 * t) + 0.5 * np.sin(2 * np.pi * 1040 * t) * np.exp(-t / 0.08)
         + 0.3 * np.sin(2 * np.pi * 1590 * t) * np.exp(-t / 0.05)) * np.exp(-t / 0.18)
    rng = np.random.default_rng(seed)
    x += 0.12 * band(rng.standard_normal(n), 2000, 5000) * np.exp(-t / 0.005)
    return x * amp


def ti(amp, seed=0):
    n = int(0.12 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = band(rng.standard_normal(n), 1500, 6000) * np.exp(-t / 0.02) + 0.3 * np.sin(2 * np.pi * 760 * t) * np.exp(-t / 0.03)
    return x * amp


def santoor(freq, amp, seed=0):
    """A struck string: a sine with a slightly sharp second partial, a bright hammer click, a long shimmer."""
    n = int(2.4 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.sin(2 * np.pi * freq * t) + 0.35 * np.sin(2 * np.pi * freq * 2.003 * t) * np.exp(-t / 0.6)
    x += 0.4 * np.sin(2 * np.pi * freq * 1.002 * t + 0.3)
    x *= np.exp(-t / 0.9)
    x += 0.2 * band(rng.standard_normal(n), 3000, 9000) * np.exp(-t / 0.004)
    return x * np.minimum(1.0, t / 0.002) * amp


def crackle(dur, amp, seed=0, roar=0.5):
    """A fire: random sharp clicks (most small, a few loud pops) over a low brown-noise roar."""
    n = int(dur * SR)
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    k = int(dur * 38)
    for _ in range(k):
        i = rng.integers(0, max(1, n - 400))
        a = rng.pareto(2.2) * 0.12
        ln = rng.integers(40, 260)
        x[i:i + ln] += a * rng.standard_normal(ln) * np.exp(-np.arange(ln) / (ln / 4))
    x = band(x, 900, 9000)
    r = np.cumsum(rng.standard_normal(n)) * 0.002
    r -= np.convolve(r, np.ones(4801) / 4801, mode="same")
    x += roar * onepole_lp(r, 220.0) * 6
    edge = np.minimum(1.0, np.minimum(np.arange(n), n - np.arange(n)) / (0.25 * SR))
    return x * edge * amp


def rattle(dur, amp, seed=0, down=True):
    """A steel rolling shutter: a train of slat clicks (faster as it falls, steady as it rises) and a metallic hiss;
    a heavy clang at the bottom when it comes down."""
    n = int((dur + 0.6) * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    tc = 0.0
    while tc < dur:
        i = int(tc * SR)
        ln = int(0.03 * SR)
        f = rng.uniform(1800, 3200)
        tt = np.arange(ln) / SR
        x[i:i + ln] += (np.sin(2 * np.pi * f * tt) * 0.5 + rng.standard_normal(ln) * 0.5) * np.exp(-tt / 0.006) * rng.uniform(0.5, 1.0)
        u = tc / dur
        tc += (0.045 - 0.03 * u) if down else 0.032
    hiss = band(rng.standard_normal(n), 2500, 8000) * 0.12 * (t < dur) * np.sin(np.pi * np.clip(t / dur, 0, 1))
    x += hiss
    if down:
        i = int(dur * SR)
        tt = np.arange(n - i) / SR
        clang = (np.sin(2 * np.pi * 180 * tt) + 0.6 * np.sin(2 * np.pi * 437 * tt) + 0.4 * np.sin(2 * np.pi * 1210 * tt)) * np.exp(-tt / 0.18)
        clang += band(rng.standard_normal(n - i), 200, 4000) * np.exp(-tt / 0.05)
        x[i:] += 0.9 * clang
    return x * amp


def reverb(x, secs=2.4, mix=0.28, seed=7):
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
    film = m.build_film(doc)
    T = m.Timing(doc)
    L, W, E = T.L, T.W, T.E
    dur = doc.duration
    N = int(round(dur * SR))
    nbars = max(4, int(round(dur / (4 * 60 / BPM))))
    bar = dur / nbars
    beat = bar / 4
    t_dn, t_up = film._roll["down"], film._roll["up"]
    t_stop = film._stutter                                # the shop's tube light stutters: the pulse stops
    t_back = W(9, "aside") - 0.1                          # the court sets the ban aside: it comes back
    t_thin = L(13) - 0.1                                  # the lesson: thinner
    pad = int(4 * SR)
    dr, tb, sn, fx = (np.zeros(N + pad) for _ in range(4))

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    # the drone: Pa Sa Sa Sa, one pluck per beat, all film long (softer under the lesson)
    strings = [hz("A2"), hz("D3"), hz("D3"), hz("D2")]
    seed = 1
    for b in range(nbars):
        for k in range(4):
            t0 = b * bar + k * beat
            g = 0.10 if t0 < t_thin else 0.075
            put(dr, tanpura_string(strings[k], beat * 3.5, g, seed), t0)
            seed += 1
    # the pulse: dha . na . dha . na . with ti fills, except while the shop is shut (ban -> court)
    for b in range(nbars):
        for k in range(8):
            t0 = b * bar + k * beat / 2
            if t_stop <= t0 < t_back:
                continue
            soft = 0.6 if t0 >= t_thin else 1.0
            if k in (0, 4):
                put(tb, dha(0.22 * soft, seed), t0)
            elif k in (2, 6):
                put(tb, na(0.10 * soft, seed), t0)
            elif t0 >= t_back or t0 < 5.4:
                put(tb, ti(0.05 * soft, seed), t0)
            seed += 1
    # plucks: a dark phrase before the ban, a bright one after the court
    dark = ["D4", "F4", "G4", "A4", "C5", "A4", "G4", "F4"]
    bright = ["D4", "F#4", "A4", "B4", "D5", "B4", "A4", "F#4"]
    for b in range(nbars):
        tb0 = b * bar
        if tb0 < t_stop - bar * 0.5:
            ph = dark
        elif tb0 >= t_back - 0.2 and tb0 < t_thin + bar:
            ph = bright
        else:
            continue
        for k, nm in enumerate(ph[(b % 2) * 4:(b % 2) * 4 + 4]):
            t0 = tb0 + k * beat + (beat / 2 if k % 2 else 0)
            put(sn, santoor(hz(nm), 0.06, seed), t0)
            seed += 1
    # location sound: the fire under the hook (start and the return), the furnace, the shutter
    put(fx, crackle(5.6, 0.55, 11, roar=0.6), 0.0)
    t_ret = film._hits["wide"] + 0.4
    put(fx, crackle(dur - t_ret + 0.3, 0.55, 12, roar=0.6), t_ret)
    put(fx, crackle(3.0, 0.75, 13, roar=1.0), L(8) - 0.4)
    put(fx, rattle(0.55, 0.32, 21, down=True), t_dn)
    put(fx, rattle(0.8, 0.26, 22, down=False), t_up)
    for buf in (dr, tb, sn, fx):                          # loop: what rings past the end wraps to the start
        buf[:len(buf) - N] += buf[N:]
    dr, tb, sn, fx = dr[:N], tb[:N], sn[:N], fx[:N]
    music = onepole_lp(dr, 3200.0) * 0.9 + onepole_lp(tb, 4000.0) + onepole_lp(sn, 6000.0)
    st = reverb(music)
    st += np.stack([fx * 0.95, fx * 0.95], 1)
    peak = np.abs(st).max()
    st *= 0.5 / max(peak, 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), pulse off {t_stop:.2f}-{t_back:.2f}, "
          f"shutter {t_dn:.2f} / {t_up:.2f}")


if __name__ == "__main__":
    main()
