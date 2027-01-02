"""The film's score and its small sounds, synthesised here (nothing to license, no melody from any record): THE
HOISTWAY AT NIGHT.

A low, steady night-shift groove in whole bars over the film (so it loops), in A minor: a round bass (A - F - C - G), a
muted pluck of our own (a short Karplus-Strong string) picking the chord in eighths, a soft kick on 1 and 3 and a small
metal tink on 2 and 4 (a spanner on a rail), a quiet shaker. Under the catch (line 8: "physically demanding ... on call
around the clock") the bass becomes a held A drone and the plucks thin out; from the lesson (line 11) the harmony
turns to C major and a high pluck answers. Sub hits on the figures come from scene.py ($109,910, the median, 24,700,
821,000, $63,190).

On the EFFECTS bus (merged into audio/sfx.wav, so the voice never ducks it away): the hiss of a marking-paint can for
each sprayed row, a steel clunk and two screwdriver zips for each plate, a heavy clank for each rail section of the
apprenticeship, a roller for each painted bar, a paper slap and a tape rip for the diploma, a plastic knock for the
hard hat, two pager beeps, the left car's motor and rope whir as it rides up, a lift chime when it arrives and when
the camera lands home (the loop), and under everything the shaft's low air and a distant machine-room hum.

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/188_jobs_no_degree_109910/make_score.py   -> audio/score.wav (48 kHz stereo, the film's length)
                                                          + the small sounds merged into audio/sfx.wav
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


def mf(m):
    return 440.0 * 2 ** ((m - 69) / 12)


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


# ------------------------------------------------------------------ instruments
def bass(f, amp, seed, dur, e8):
    """A round bass: a sine and a soft triangle through a low filter, gated in eighths with a gentle pump."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    ph = (f * t + rng.uniform(0, 1)) % 1.0
    x = np.sin(2 * np.pi * f * t) + 0.45 * (2 * np.abs(2 * ph - 1) - 1)
    x = lp(x, 300.0)
    g = (t % e8) / e8
    pump = 0.45 + 0.55 * np.clip(g / 0.15, 0, 1) * np.exp(-g * 1.3)
    env = np.minimum(1, t / 0.01) * np.minimum(1, (dur - t) / 0.08)
    return norm(x * pump * env, amp)


def drone(f, amp, dur, seed):
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * f * r * (1 + d / 100) * t + rng.uniform(0, 6)) * g
            for r, g, d in ((1, 1.0, -0.2), (1, 1.0, 0.2), (2, 0.3, 0.0), (1.5, 0.15, 0.0)))
    env = np.minimum(1, t / 0.15) * np.minimum(1, (dur - t) / 0.3)
    return norm(lp(x * env, 520.0), amp)


def pluck(m, amp, seed, dur=0.6, bright=0.5):
    """A muted string of our own: Karplus-Strong with a damped loop filter."""
    rng = np.random.default_rng(seed)
    f = mf(m)
    n = int(dur * SR)
    p = max(2, int(round(SR / f)))
    buf = rng.uniform(-1, 1, p)
    buf = lp(np.concatenate([buf] * 4), 2000 + 5000 * bright)[:p]
    out = np.zeros(n)
    damp = 0.992 - 0.01 * (1 - bright)
    prev = 0.0
    for i in range(n):
        v = buf[i % p]
        out[i] = v
        nv = damp * 0.5 * (v + prev)
        prev = v
        buf[i % p] = nv
    env = np.minimum(1, np.arange(n) / (0.002 * SR)) * np.exp(-np.arange(n) / (0.32 * SR))
    return norm(lp(out * env, 3800.0), amp)


def kick(amp, seed):
    n = int(0.35 * SR)
    t = np.arange(n) / SR
    f = 50 * (1 + 1.8 * np.exp(-t / 0.03))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.12)
    rng = np.random.default_rng(seed)
    x += 0.12 * lp(rng.standard_normal(n), 2000) * np.exp(-t / 0.004)
    return norm(x * np.minimum(1, t / 0.002), amp)


def tink(amp, seed):
    """A small metal tink: a spanner tapped on a rail (inharmonic, bright, short)."""
    rng = np.random.default_rng(seed)
    n = int(0.3 * SR)
    t = np.arange(n) / SR
    f = rng.uniform(1850, 1950)
    x = np.zeros(n)
    for r, g, d in ((1.0, 1.0, 0.09), (2.76, 0.5, 0.05), (5.4, 0.25, 0.025)):
        x += g * np.sin(2 * np.pi * f * r * t + rng.uniform(0, 6)) * np.exp(-t / d)
    x += 0.3 * bp(rng.standard_normal(n), 3000, 9000) * np.exp(-t / 0.002)
    return norm(x * np.minimum(1, t / 0.0006), amp)


def shaker(amp, seed, accent=1.0):
    rng = np.random.default_rng(seed)
    n = int(0.08 * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 5000, 12000) * np.exp(-t / 0.02) * np.minimum(1, t / 0.006)
    return norm(x, amp * accent)


def sub(amp, f0=40.0, decay=0.34):
    n = int(1.4 * SR)
    t = np.arange(n) / SR
    f = f0 * (1 + 0.6 * np.exp(-t / 0.05))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / decay)
    return norm(x * np.minimum(1, t / 0.004), amp)


def read_wav(path):
    """PCM wav of 16, 24 or 32 bits -> (float array [n, ch] in -1..1, channels, rate, sample width)."""
    with wave.open(str(path), "rb") as w:
        ch, sr_, sw, nfr = w.getnchannels(), w.getframerate(), w.getsampwidth(), w.getnframes()
        raw = w.readframes(nfr)
    if sw == 2:
        x = np.frombuffer(raw, "<i2").astype(np.float64) / 32768
    elif sw == 3:
        a = np.frombuffer(raw, np.uint8).reshape(-1, 3).astype(np.int32)
        v = a[:, 0] | (a[:, 1] << 8) | (a[:, 2] << 16)
        v = np.where(v >= 2 ** 23, v - 2 ** 24, v)
        x = v.astype(np.float64) / 2 ** 23
    elif sw == 4:
        x = np.frombuffer(raw, "<i4").astype(np.float64) / 2 ** 31
    else:
        raise ValueError(f"{path}: {sw}-byte samples")
    return x.reshape(-1, ch), ch, sr_, sw


def reverb(x, secs=1.8, mix=0.25, seed=7):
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


# ------------------------------------------------------------------ this film's own sounds
def spray(amp, seed, dur):
    """A marking-paint can: an airy hiss with a soft attack (kept under 7 kHz, so it never reads as a noise burst)."""
    rng = np.random.default_rng(seed)
    dur = max(0.12, dur + 0.08)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 1800, 6500)
    env = np.minimum(1, t / 0.025) * np.minimum(1, (dur - t) / 0.05)
    flutter = 1 + 0.15 * np.sin(2 * np.pi * 23 * t + rng.uniform(0, 6))
    return norm(x * env * flutter, amp)


def clunk(amp, seed):
    """A steel plate set against concrete: a dull thud and a short metal ring."""
    rng = np.random.default_rng(seed)
    n = int(0.4 * SR)
    t = np.arange(n) / SR
    x = lp(rng.standard_normal(n), 900) * np.exp(-t / 0.02)
    f = rng.uniform(420, 520)
    for r, g, d in ((1.0, 0.6, 0.08), (2.4, 0.3, 0.05), (4.1, 0.15, 0.03)):
        x += g * np.sin(2 * np.pi * f * r * t + rng.uniform(0, 6)) * np.exp(-t / d)
    return norm(x * np.minimum(1, t / 0.001), amp)


def zip_(amp, seed, dur=0.14):
    """A cordless screwdriver driving a screw home: a short rising buzz."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 180 + 160 * t / dur
    ph = np.cumsum(f) / SR
    x = np.sign(np.sin(2 * np.pi * ph)) * 0.5 + 0.3 * rng.standard_normal(n)
    x = bp(x, 300, 4000)
    env = np.minimum(1, t / 0.01) * np.minimum(1, (dur - t) / 0.02)
    return norm(x * env, amp)


def clank(amp, seed):
    """A length of guide rail set down on its fishplate: a heavy, long inharmonic clank."""
    rng = np.random.default_rng(seed)
    n = int(0.9 * SR)
    t = np.arange(n) / SR
    f = rng.uniform(210, 260)
    x = 0.8 * lp(rng.standard_normal(n), 1400) * np.exp(-t / 0.015)
    for r, g, d in ((1.0, 1.0, 0.25), (2.31, 0.6, 0.18), (3.87, 0.35, 0.12), (5.9, 0.2, 0.07), (8.2, 0.1, 0.04)):
        x += g * np.sin(2 * np.pi * f * r * t + rng.uniform(0, 6)) * np.exp(-t / d)
    return norm(x * np.minimum(1, t / 0.0008), amp)


def roller(amp, seed, dur):
    """A paint roller: a soft, sticky low-mid rumble."""
    rng = np.random.default_rng(seed)
    dur = max(0.2, dur + 0.1)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 250, 1800) * (1 + 0.3 * np.sin(2 * np.pi * 14 * t))
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.2
    return norm(x * env, amp)


def paper_slap(amp, seed):
    rng = np.random.default_rng(seed)
    n = int(0.25 * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 500, 4000) * np.exp(-t / 0.03)
    x += 0.5 * bp(rng.standard_normal(n), 150, 900) * np.exp(-t / 0.012)
    return norm(x * np.minimum(1, t / 0.002), amp)


def tape(amp, seed):
    """A strip of duct tape torn off and pressed down."""
    rng = np.random.default_rng(seed)
    n = int(0.3 * SR)
    t = np.arange(n) / SR
    crackle = (rng.random(n) < 0.12) * rng.standard_normal(n)
    x = bp(crackle, 1500, 9000) * np.minimum(1, t / 0.02) * np.minimum(1, (0.3 - t) / 0.05)
    return norm(x, amp)


def knock(amp, seed):
    """A hollow plastic hard hat knocking on a bolt."""
    rng = np.random.default_rng(seed)
    n = int(0.25 * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * 330 * t) * np.exp(-t / 0.03) + 0.6 * np.sin(2 * np.pi * 760 * t) * np.exp(-t / 0.018)
    x += 0.3 * bp(rng.standard_normal(n), 1000, 5000) * np.exp(-t / 0.004)
    return norm(x, amp)


def beep(amp, f=2750.0, dur=0.09):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.sign(np.sin(2 * np.pi * f * t)) * 0.6 + np.sin(2 * np.pi * f * t) * 0.4
    env = np.minimum(1, t / 0.003) * np.minimum(1, (dur - t) / 0.006)
    return norm(lp(x * env, 7000), amp)


def motor(amp, dur, seed):
    """The car's motor and rope whir: a hum that rises with the speed and settles, with a rope hiss."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    u = t / dur
    speed = np.sin(np.pi * np.clip(u, 0, 1)) ** 0.8
    f = 70 + 90 * speed
    ph = np.cumsum(f) / SR
    x = np.sin(2 * np.pi * ph) + 0.4 * np.sin(4 * np.pi * ph) + 0.15 * np.sin(6 * np.pi * ph)
    x = x * (0.3 + 0.7 * speed)
    x += 0.5 * bp(rng.standard_normal(n), 800, 4000) * speed
    env = np.minimum(1, t / 0.08) * np.minimum(1, (dur - t) / 0.1)
    return norm(x * env, amp)


def chime(amp, seed, notes=(88, 84)):
    """A lift's arrival chime of our own: two soft bell tones (high then lower)."""
    rng = np.random.default_rng(seed)
    n = int(2.0 * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for k, m in enumerate(notes):
        t0 = int(k * 0.16 * SR)
        tt = t[: n - t0]
        f = mf(m)
        s = (np.sin(2 * np.pi * f * tt + rng.uniform(0, 6)) + 0.3 * np.sin(2 * np.pi * f * 2.76 * tt) * np.exp(-tt / 0.2)
             + 0.12 * np.sin(2 * np.pi * f * 5.4 * tt) * np.exp(-tt / 0.08))
        x[t0:] += s * np.exp(-tt / 0.7) * np.minimum(1, tt / 0.003)
    return norm(x, amp)


def air(n, seed=5):
    """The shaft at night: low moving air (band-limited, a slow breath) and a distant machine-room hum."""
    rng = np.random.default_rng(seed)
    t = np.arange(n) / SR
    a = bp(rng.standard_normal(n), 35, 320)
    x = a / (np.abs(a).max() + 1e-9) * (0.8 + 0.2 * np.sin(2 * np.pi * 2 * t / (n / SR)))
    x += 0.18 * np.sin(2 * np.pi * 50 * t) + 0.08 * np.sin(2 * np.pi * 100 * t) + 0.04 * np.sin(2 * np.pi * 150 * t)
    return x


# A minor: bass roots a bar each (A1, F1, C2, G1); pluck chords; the lesson turns to C major (C, G, A-minor, F)
BASS = [33, 29, 36, 31]
CHORDS = [[57, 60, 64], [57, 60, 65], [55, 60, 64], [55, 59, 62]]
BASS_UP = [36, 31, 33, 29]
CHORDS_UP = [[60, 64, 67], [59, 62, 67], [60, 64, 69], [60, 65, 69]]
ARP = [0, 1, 2, 1, 0, 2, 1, 2]                                           # chord tone per eighth


def main():
    doc = engine.Doc(HERE)
    spec = importlib.util.spec_from_file_location("scene", HERE / "scene.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    film = m.build_film(doc)
    hs = film._sound
    dur = doc.duration
    N = int(round(dur * SR))
    pad_ = int(6 * SR)
    ms, fx, be = (np.zeros(N + pad_) for _ in range(3))

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        if i < 0:                                       # starts before 0: what is before 0 wraps to the end
            put(buf, sig[: -i], dur + t0)
            sig, i = sig[-i:], 0
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    # ------------------------------------------------------------ the groove, in whole bars over the film
    nbars = max(1, int(round(dur / 2.5)))
    bar = dur / nbars
    e8 = bar / 8
    f0, f1 = hs["tense"]
    t_lesson = hs["lesson"]
    cache = {}

    def pl(mm, seed, bright):
        key = (mm, seed % 7, round(bright, 1))
        if key not in cache:
            cache[key] = pluck(mm, 1.0, seed, 0.55, bright)
        return cache[key]
    for b in range(nbars):
        tb = b * bar
        tense = f0 - 0.2 <= tb + bar * 0.5 < f1 + 0.2
        up = tb >= t_lesson - 0.4
        roots, chords = (BASS_UP, CHORDS_UP) if up else (BASS, CHORDS)
        if tense:
            put(ms, drone(mf(45 - 12), 1.0, bar * 1.05, 700 + b) * 0.026, tb)
        else:
            put(ms, bass(mf(roots[b % 4] + 12), 1.0, 100 + b, bar * 1.02, e8 * 2) * 0.032, tb)
            for k in (0, 4):
                put(ms, kick(1.0, 400 + 2 * b + k) * 0.028, tb + k * e8)
            for k in (2, 6):
                put(ms, tink(1.0, 600 + 2 * b + k) * 0.0045, tb + k * e8)
            for k in range(8):
                put(ms, shaker(1.0, 5000 + 8 * b + k, 1.0 if k % 2 else 0.55) * 0.0035, tb + k * e8 + e8 * 0.5)
        ch = chords[b % 4]
        for k in range(8):
            if tense and k % 2:
                continue
            note = ch[ARP[k]]
            put(ms, pl(note, 900 + 10 * b + k, 0.45 if not up else 0.6) * (0.012 if not tense else 0.009), tb + k * e8)
        if up:
            for k in (3, 7):
                put(ms, pl(ch[2] + 12, 950 + 10 * b + k, 0.7) * 0.006, tb + k * e8)
    for th in hs["subs"]:
        put(ms, sub(0.062, 44.0), th)

    # ------------------------------------------------------------ the small sounds (effects bus)
    rng = np.random.default_rng(188)
    # build_sfx.py peak-normalises sfx.wav (its loudest whoosh at -1 dBFS): these gains put the small sounds some
    # 20-30 dB under it, audible in the gaps, never over the voice (checked with tools/noise_scan.py)
    G, GS = 16.0, 7.0
    for k, (t0, d, size) in enumerate(hs["sprays"]):
        put(be, spray(GS * 0.0026 * min(1.6, 0.5 + size / 900), 1000 + k, d), t0 - 0.03)
    for k, t0 in enumerate(hs["plates"]):
        put(be, clunk(G * 0.0060, 2000 + k), t0)
        put(be, zip_(G * 0.0018, 2050 + k), t0 + 0.12)
        put(be, zip_(G * 0.0016, 2080 + k), t0 + 0.3)
    for k, t0 in enumerate(hs["rails"]):
        put(be, clank(G * 0.0075 * rng.uniform(0.85, 1.0), 2200 + k), t0)
    for k, (t0, d) in enumerate(hs["bars"]):
        put(be, roller(G * 0.0032, 2300 + k, d), t0)
    put(be, paper_slap(G * 0.0060, 2400), hs["diploma"])
    put(be, tape(G * 0.0030, 2410), hs["diploma"] + 0.12)
    put(be, tape(G * 0.0026, 2420), hs["diploma"] + 0.3)
    put(be, knock(G * 0.0050, 2500), hs["hat"])
    put(be, beep(G * 0.0030), hs["pager"])
    put(be, beep(G * 0.0030), hs["pager"] + 0.17)
    tr0, tr1 = hs["ride"]
    put(be, motor(G * 0.0060, tr1 - tr0 + 0.25, 2600), tr0 - 0.05)
    put(be, clunk(G * 0.0040, 2610), tr1 + 0.05)
    tv0, tv1 = hs["travel"]
    put(be, roller(G * 0.0030, 2620, tv1 - tv0), tv0)
    rg0, rgd = hs["range"]
    put(be, spray(GS * 0.0034, 2630, rgd), rg0)
    for k, td in enumerate(hs["dings"]):
        put(be, chime(G * (0.0050 if k == 0 else 0.0042), 2700 + k), td)
    fx[:N] += air(N) * 0.0030
    for buf in (be, fx, ms):
        buf[:len(buf) - N] += buf[N:]
    be_, fx_ = be[:N], fx[:N]
    music = lp(ms[:N], 9000.0)
    st_ = reverb(music, 1.6, 0.22)
    st_ += reverb(fx_, 1.2, 0.12, 9)
    st_ *= 0.5 / max(np.abs(st_).max(), 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st_, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    # merge the small sounds into the effects track: build_sfx.py writes sfx.wav (24-bit PCM); keep its own copy as
    # sfx_base.wav so that running this script twice never adds them twice
    sfx, base = HERE / "audio" / "sfx.wav", HERE / "audio" / "sfx_base.wav"
    if sfx.exists() and (not base.exists() or sfx.stat().st_mtime > base.stat().st_mtime + 1.0):
        base.write_bytes(sfx.read_bytes())
    if base.exists():
        x, ch, sr_, sw = read_wav(base)                  # build_sfx.py writes 24-bit PCM: read it as such
        assert sr_ == SR, sr_
        wet = reverb(be_, 0.9, 0.18, 11)[:, 0]          # a concrete shaft: a longer, harder reverb
        ber = np.zeros((len(x), ch))
        k_ = min(len(x), len(wet))
        ber[:k_] = wet[:k_, None]
        y = np.clip(x + ber, -1, 1)
        v = np.round(y * (2 ** 23 - 1)).astype("<i4").reshape(-1)
        b3 = v.view(np.uint8).reshape(-1, 4)[:, :3]               # little-endian: the low three bytes
        with wave.open(str(sfx), "wb") as w:
            w.setnchannels(ch)
            w.setsampwidth(3)
            w.setframerate(SR)
            w.writeframes(np.ascontiguousarray(b3).tobytes())
        x2, _, _, _ = read_wav(sfx)
        assert x2.shape == x.shape and np.abs(x2 - y).max() < 1e-5, "sfx.wav round trip"
    print("score:", out, f"{dur:.2f} s, {nbars} bars of {bar:.3f} s ({60 / (bar / 4):.1f} bpm); "
          f"small sounds -> sfx.wav (peak {np.abs(be_).max():.3f})")


if __name__ == "__main__":
    main()
