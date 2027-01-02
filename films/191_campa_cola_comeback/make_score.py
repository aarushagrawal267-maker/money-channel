"""The film's score and its small sounds, synthesised here (nothing to license, no melody from any record): THE CARROM
BOARD AT NIGHT.

The score is a relaxed evening groove in whole bars over the film (so it loops): a reed-organ (harmonium-like) pad, a
plucked bass, a soft hand-drum pattern (a low pitched "dha" and a bright damped "na", synthesised) and a sparse
plucked-string note at the top of each bar, in D minor (Dm - C - Bb - A). Under line 5 ("Campa faded away") the drums
and bass drop out and the pad thins; from the twist (line 8) the harmony lifts (F - C - Dm - C) and stays there for
the lesson. Sub hits on the figures come from scene.py (Rs 22 crore, 1977, 1993, Rs 4,700+ crore, 4TH).

On the EFFECTS bus (merged into audio/sfx.wav, so the voice never ducks it away): a woody press for every word printed
on the board (by size), a wood-block clack when a placeholder lands as a figure, the hiss of a coin sliding on powdered
plywood, a hollow thunk and rattle for every pocketed coin, a clack for every coin set down, a cascade of clacks as the
47 coins land, the striker's crack, a paper flick for every slip, a pencil scratch for every mark, a marker swish for the
routes, and under everything the room at night: a ceiling fan's air and hum and faint crickets (all kept under 6 kHz).

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/191_campa_cola_comeback/make_score.py   -> audio/score.wav (48 kHz stereo, the film's length)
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


def saw(f, t, ph=0.0):
    return 2 * ((f * t + ph) % 1.0) - 1


# ------------------------------------------------------------------ instruments
def reed(notes, dur, amp, seed, bright=1300.0):
    """A reed-organ pad: two slightly detuned saws per note, a slow bellows swell, a gentle vibrato, low-passed."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    vib = 1 + 0.0025 * np.sin(2 * np.pi * 5.2 * t + rng.uniform(0, 6))
    for m in notes:
        for d in (-0.06, 0.05):
            f = mf(m) * 2 ** (d / 12)
            x += saw(f, np.cumsum(vib) / SR * 1.0, rng.uniform())
    x = lp(x, bright)
    bellows = 0.85 + 0.15 * np.sin(2 * np.pi * 0.4 * t + rng.uniform(0, 6))
    env = np.minimum(1, t / 0.25) * np.minimum(1, (dur - t) / 0.35).clip(0, 1) * bellows
    return norm(x * env, amp)


def pluck_bass(f, amp, seed, dur):
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = saw(f, t, rng.uniform()) + 0.7 * np.sin(2 * np.pi * f * t)
    x = 0.6 * lp(x, 240.0) + 0.4 * lp(x, 800.0) * np.exp(-t / 0.07)
    env = np.minimum(1, t / 0.004) * np.exp(-t / 0.4) * np.minimum(1, (dur - t) / 0.03).clip(0, 1)
    return norm(x * env, amp)


def dha(amp, seed):
    """A low hand-drum stroke: a membrane tone that bends down, with a soft slap."""
    rng = np.random.default_rng(seed)
    n = int(0.5 * SR)
    t = np.arange(n) / SR
    f = 78 * (1 + 0.35 * np.exp(-t / 0.04))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.22)
    x += 0.25 * lp(rng.standard_normal(n), 1200) * np.exp(-t / 0.01)
    return norm(x * np.minimum(1, t / 0.002), amp)


def na(amp, seed):
    """A bright damped rim stroke: a ringing partial set with a short noise tick (under 5 kHz)."""
    rng = np.random.default_rng(seed)
    n = int(0.3 * SR)
    t = np.arange(n) / SR
    x = (np.sin(2 * np.pi * 620 * t) + 0.5 * np.sin(2 * np.pi * 1240 * t) + 0.3 * np.sin(2 * np.pi * 1610 * t))
    x *= np.exp(-t / 0.07)
    x += 0.3 * bp(rng.standard_normal(n), 1500, 4500) * np.exp(-t / 0.006)
    return norm(x * np.minimum(1, t / 0.001), amp)


def pluck(m, amp, seed, dur=1.4):
    """A plucked string (Karplus-Strong style), soft."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    p = max(2, int(SR / mf(m)))
    buf = rng.uniform(-1, 1, p)
    out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % p]
        buf[i % p] = 0.5 * (buf[i % p] + buf[(i + 1) % p]) * 0.996
    out = lp(out, 3500)
    return norm(out * np.minimum(1, np.arange(n) / (0.002 * SR)), amp)


def sub(amp, f0=44.0, decay=0.34):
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
def press(amp, seed, size):
    """Type printed on the board: a woody press, heavier for big type."""
    rng = np.random.default_rng(seed)
    n = int(0.25 * SR)
    t = np.arange(n) / SR
    f0 = 240 if size < 500 else 170 if size < 1000 else 120
    x = np.sin(2 * np.pi * f0 * t) * np.exp(-t / 0.035) + 0.4 * lp(rng.standard_normal(n), 2200) * np.exp(-t / 0.008)
    k = min(1.0, 0.35 + size / 1500)
    return norm(x * np.minimum(1, t / 0.001), amp * k)


def clack(amp, seed, bright=1.0):
    """Wood on wood: a carrom coin or striker hitting, or set down."""
    rng = np.random.default_rng(seed)
    n = int(0.2 * SR)
    t = np.arange(n) / SR
    x = (np.sin(2 * np.pi * 1750 * bright * t) * np.exp(-t / 0.012) + 0.7 * np.sin(2 * np.pi * 620 * t) *
         np.exp(-t / 0.03) + 0.4 * lp(rng.standard_normal(n), 4000) * np.exp(-t / 0.004))
    return norm(x * np.minimum(1, t / 0.0006), amp)


def slide(amp, seed, dur):
    """A coin sliding on powdered plywood: a soft, grainy hiss that swells and dies with the move."""
    rng = np.random.default_rng(seed)
    dur = max(0.2, dur) + 0.1
    n = int(dur * SR)
    t = np.arange(n) / SR
    grit = 0.6 + 0.4 * (rng.uniform(size=n // 200 + 1).repeat(200)[:n])
    x = bp(rng.standard_normal(n), 700, 3800) * grit
    env = np.minimum(1, t / 0.04) * np.exp(-t / (dur * 0.55))
    return norm(x * env, amp)


def thunk(amp, seed):
    """A coin into a net pocket: a hollow thunk, then a short rattle."""
    rng = np.random.default_rng(seed)
    n = int(0.5 * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * 110 * t * (1 + 0.2 * np.exp(-t / 0.03))) * np.exp(-t / 0.09)
    x += 0.3 * lp(rng.standard_normal(n), 900) * np.exp(-t / 0.03)
    for k in range(3):
        t0 = 0.07 + 0.05 * k + rng.uniform(0, 0.02)
        i = int(t0 * SR)
        c = clack(0.25 / (k + 1), seed * 10 + k, 0.8)
        x[i:i + len(c)] += c[: n - i]
    return norm(x * np.minimum(1, t / 0.001), amp)


def flick(amp, seed):
    """A paper slip laid down."""
    rng = np.random.default_rng(seed)
    n = int(0.16 * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 900, 4200) * np.exp(-t / 0.04)
    return norm(x * np.minimum(1, t / 0.01), amp)


def scratch(amp, seed, dur):
    """Wax pencil on wood: a gated, grainy scratch over the stroke."""
    rng = np.random.default_rng(seed)
    dur = max(0.2, dur)
    n = int(dur * SR)
    t = np.arange(n) / SR
    gate = (rng.uniform(size=n // 300 + 1) > 0.3).repeat(300)[:n]
    x = bp(rng.standard_normal(n), 1400, 4500) * (0.5 + 0.5 * gate)
    env = np.minimum(1, t / 0.03) * np.minimum(1, (dur - t) / 0.05).clip(0, 1)
    return norm(x * env, amp)


def swish(amp, seed, dur):
    rng = np.random.default_rng(seed)
    dur = max(0.3, dur) + 0.2
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 500, 2600)
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.5
    return norm(x * env, amp)


def room(n, seed=5):
    """The room at night: a ceiling fan's air and hum, and faint crickets (kept under 5 kHz)."""
    rng = np.random.default_rng(seed)
    t = np.arange(n) / SR
    air = lp(rng.standard_normal(n), 700) * (1 + 0.15 * np.sin(2 * np.pi * 3.1 * t))   # three blades at ~62 rpm
    hum = np.sin(2 * np.pi * 100 * t) + 0.3 * np.sin(2 * np.pi * 200 * t)
    cr = np.zeros(n)
    tt = 0.3
    while tt < n / SR - 0.3:
        i = int(tt * SR)
        m = int(0.12 * SR)
        ts = np.arange(m) / SR
        chirp = np.sin(2 * np.pi * 4300 * ts) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 32 * ts)))
        chirp *= np.sin(np.pi * ts / 0.12)
        cr[i:i + m] += chirp[: n - i] * rng.uniform(0.5, 1.0)
        tt += rng.uniform(0.7, 1.1)
    cr = lp(cr, 4800)
    return air / np.abs(air).max(), hum / np.abs(hum).max(), cr / (np.abs(cr).max() + 1e-9)


# D minor (Dm - C - Bb - A); the twist lifts to F - C - Dm - C
CHORDS = [[50, 53, 57], [48, 52, 55], [46, 50, 53], [45, 49, 52]]
ROOTS = [38, 36, 34, 33]
CHORDS_UP = [[53, 57, 60], [52, 55, 60], [50, 53, 57], [52, 55, 60]]
ROOTS_UP = [41, 36, 38, 36]
TOP = [69, 67, 65, 64]
TOP_UP = [72, 67, 69, 67]
DRUM = ["d", None, "n", "d", "d", "n", None, "n"]             # eighths: dha - na dha | dha na - na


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
    ms, mo, fx, be = (np.zeros(N + pad_) for _ in range(4))   # ms: the groove; mo: the lifted part

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        if i < 0:                                       # starts before 0: what is before 0 wraps to the end
            put(buf, sig[: -i], dur + t0)
            sig, i = sig[-i:], 0
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    # ------------------------------------------------------------ the groove, in whole bars over the film
    nbars = max(1, int(round(dur / 2.6)))
    bar = dur / nbars
    e8 = bar / 8
    f0, f1 = hs["fade"]
    t_up = hs["sections"][3]                           # the twist (line 8)
    for b in range(nbars):
        tb = b * bar
        quiet = f0 - 0.4 <= tb + bar * 0.5 < f1 + 0.3
        up = tb >= t_up - 0.6
        buf = mo if up else ms
        chords, roots, top = (CHORDS_UP, ROOTS_UP, TOP_UP) if up else (CHORDS, ROOTS, TOP)
        put(buf, reed(chords[b % 4], bar + 0.4, 1.0, 100 + b, 1600.0 if up else 1100.0) * (0.010 if quiet else 0.016), tb)
        if not quiet:
            r0 = roots[b % 4] + 12
            for k, st in ((0, 0), (3, 7), (4, 0), (6, 12)):
                put(buf, pluck_bass(mf(r0 + st), 1.0, 200 + 8 * b + k, e8 * (1.9 if k in (0, 4) else 0.95)) * 0.03,
                    tb + k * e8)
            for k, s_ in enumerate(DRUM):
                if s_ == "d":
                    put(buf, dha(1.0, 400 + 8 * b + k) * 0.026, tb + k * e8)
                elif s_ == "n":
                    put(buf, na(1.0, 500 + 8 * b + k) * 0.010, tb + k * e8)
            put(buf, pluck(top[b % 4], 1.0, 300 + b) * 0.012, tb)
            if up:
                put(buf, pluck(chords[b % 4][1] + 12, 1.0, 350 + b, 1.0) * 0.007, tb + 4 * e8)
    for th in hs["subs"]:
        put(ms, sub(0.05, 44.0), th)

    # ------------------------------------------------------------ the small sounds (effects bus)
    # build_sfx.py peak-normalises sfx.wav (its loudest whoosh at -1 dBFS): these gains keep the small sounds some
    # 20-30 dB under it, audible in the gaps, never over the voice (checked with tools/noise_scan.py)
    G = 16.0
    for k, (t0, size) in enumerate(hs["prints"]):
        put(be, press(G * 0.0030, 1000 + k, size), t0 - 0.01)
    for k, (t0, size) in enumerate(hs["lands"]):
        put(be, clack(G * 0.0045, 1100 + k, 0.7), t0 - 0.005)
    for k, (t0, d, size) in enumerate(hs["slides"]):
        put(be, slide(G * (0.0020 if size < 300 else 0.0026), 1200 + k, d), t0)
    for k, t0 in enumerate(hs["pockets"]):
        put(be, thunk(G * 0.0050, 1300 + k), t0)
    for k, t0 in enumerate(hs["drops"]):
        put(be, clack(G * 0.0030, 1400 + k, 0.9), t0)
    rng = np.random.default_rng(77)
    for t0, n_ in hs["coins"]:
        for k in range(n_):
            put(be, clack(G * 0.0022 * rng.uniform(0.5, 1.0), 1500 + k, rng.uniform(0.8, 1.1)),
                t0 - 0.05 + rng.uniform(0, 0.45))
    put(be, clack(G * 0.0075, 1600, 1.0), hs["hit"] - 0.01)
    for k, t0 in enumerate(hs["slips"]):
        put(be, flick(G * 0.0022, 1700 + k), t0)
    for k, (t0, d) in enumerate(hs["pencils"]):
        put(be, scratch(G * 0.0016, 1800 + k, d), t0)
    for k, (t0, d) in enumerate(hs["routes"]):
        put(be, swish(G * 0.0020, 1900 + k, d + 0.3), t0)
    air, hum, crick = room(N)
    fx[:N] += air * 0.0035 + hum * 0.0012 + crick * 0.0009
    for buf in (be, fx, ms, mo):
        buf[:len(buf) - N] += buf[N:]
    be_, fx_ = be[:N], fx[:N]
    music = lp(ms[:N], 2600.0) + lp(mo[:N], 4800.0)
    st_ = reverb(music, 1.6, 0.22)
    st_ += reverb(fx_, 0.8, 0.08, 9)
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
        wet = reverb(be_, 0.5, 0.1, 11)[:, 0]           # a small room: a short, soft reverb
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
    print("score:", out, f"{dur:.2f} s, {nbars} bars of {bar:.3f} s ({60 / (bar / 4):.1f} bpm); small sounds -> sfx.wav "
          f"(peak {np.abs(be_).max():.3f}, {len(hs['prints'])} prints, {len(hs['slides'])} slides, "
          f"{len(hs['pockets'])} pockets)")


if __name__ == "__main__":
    main()
