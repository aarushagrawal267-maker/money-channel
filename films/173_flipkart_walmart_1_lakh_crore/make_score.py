"""The film's score and its room, synthesised here (nothing to license, no melody from any record): THE BINDERY, a
bookbinder's bench at night.

D minor (Dorian colour), about 84 bpm (a whole number of bars over the film). Under everything a tanpura-like drone
(D and A strings plucked in a slow cycle, each pluck blooming with the bright buzz of the bridge) and the quiet room
(a low lamp hum, faint air). A soft pad holds the harmony (Dm, Bb, F, C); a hammered-dulcimer figure (a bright,
quickly decaying double strike) plays a sparse line on the off-beats, a little busier through the deal and the
stacks. The bench itself is the percussion, on the EFFECTS bus so the voice never ducks it away: every book that
drops onto a stack is a soft cloth-and-board thock (the 20.8 and the 35 books are heard one by one), every spine
that turns gold a tiny glint, every swatch that turns saffron a soft cloth tick. Sub hits on the hook, $20.8B and
45%; the last bar rests so the loop falls back into the hook.

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/173_flipkart_walmart_1_lakh_crore/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
                                                                       + the bench sounds merged into audio/sfx.wav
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
BPM = 84.0
D2 = 73.416                       # D2 (Hz)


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


def thock(amp, seed):
    """A cloth-bound book dropped flat onto a stack: a short low board thump, a papery slap, a tiny settle."""
    rng = np.random.default_rng(seed)
    n = int(0.16 * SR)
    t = np.arange(n) / SR
    f0 = rng.uniform(95, 130)
    body = np.sin(2 * np.pi * np.cumsum(f0 + 60 * np.exp(-t / 0.012)) / SR) * np.exp(-t / 0.035)
    slap = bp(rng.standard_normal(n), 500, 3800) * np.exp(-t / 0.008)
    settle = np.zeros(n)
    i = int(rng.uniform(0.035, 0.05) * SR)
    settle[i:] = bp(rng.standard_normal(n - i), 900, 5000) * np.exp(-t[: n - i] / 0.006) * 0.25
    return norm(body + 0.55 * slap + settle, amp)


def glint(amp, f, seed):
    """Gold leaf catching the lamp: a tiny high bell."""
    rng = np.random.default_rng(seed)
    n = int(0.5 * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.12) + 0.4 * np.sin(2 * np.pi * f * 2.76 * t + rng.uniform(0, 6)) \
        * np.exp(-t / 0.05)
    return norm(x * np.minimum(1, t / 0.002), amp)


def cloth_tick(amp, seed):
    """A swatch of book cloth pressed down: a soft dry tick."""
    rng = np.random.default_rng(seed)
    n = int(0.05 * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 1500, 6000) * np.exp(-t / 0.004) + 0.3 * np.sin(2 * np.pi * 420 * t) \
        * np.exp(-t / 0.01)
    return norm(x, amp)


def sub(amp, f0=44.0, decay=0.28):
    n = int(1.1 * SR)
    t = np.arange(n) / SR
    f = f0 + 34 * np.exp(-t / 0.035)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / decay)
    return norm(lp(x, 300.0), amp)


def dulcimer(f, amp, seed, dur=1.6):
    """A hammered-dulcimer note: two detuned strings struck together, bright and quickly decaying, a softer second
    strike 70 ms later."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR

    def strike(t_):
        x = np.zeros_like(t_)
        for d in (0.997, 1.003):
            for k, a in ((1, 1.0), (2, 0.45), (3, 0.22), (4, 0.12)):
                x += a * np.sin(2 * np.pi * f * k * d * t_ + rng.uniform(0, 6)) * np.exp(-t_ * (2.2 + 1.6 * k))
        return x * np.minimum(1, t_ / 0.002)
    x = strike(t)
    i = int(0.07 * SR)
    x[i:] += 0.45 * strike(t[: n - i])
    return norm(x, amp)


def tanpura_pluck(f, amp, seed, dur=4.6):
    """One tanpura string: rich harmonics; the bridge's buzz makes a band of overtones bloom and drift upward."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    centre = 4.0 + 9.0 * np.minimum(1, t / 2.5)                 # the bright band rises through the overtones
    for k in range(1, 24):
        a = k ** -0.9 * (0.35 + np.exp(-((k - centre) / 2.6) ** 2))
        x += a * np.sin(2 * np.pi * f * k * (1 + 0.0004 * k) * t + rng.uniform(0, 6))
    env = np.minimum(1, t / 0.01) * np.exp(-t / 2.4)
    return norm(lp(x * env, 4200.0), amp)


def pad(freqs, dur, amp, bright=800.0, seed=0):
    """A slow soft pad: detuned saw-like partials (1/k) through a low-pass that opens a little and closes."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for f in freqs:
        for k in range(1, 8):
            for d in (0.996, 1.0, 1.004):
                x += np.sin(2 * np.pi * f * k * d * t + rng.uniform(0, 6)) / k
    env = np.minimum(1, t / 0.9) * np.minimum(1, (dur - t) / 1.0)
    lo = lp(x, bright)
    hi = lp(x, bright * 2.2)
    sw = 0.5 - 0.5 * np.cos(2 * np.pi * np.minimum(1, t / max(1e-3, dur)))
    return norm((lo * (1 - 0.4 * sw) + hi * 0.4 * sw) * env, amp)


def room(n, seed=5):
    """The bindery at night: a faint lamp hum and slow air (whole cycles: it loops)."""
    rng = np.random.default_rng(seed)
    t = np.arange(n) / SR
    T = n / SR
    k = max(1, round(T / 10.0))
    swell = 0.85 + 0.15 * np.sin(2 * np.pi * k * t / T)
    x = bp(rng.standard_normal(n), 80, 600)
    x = x / (np.abs(x).max() + 1e-9) * swell
    x += 0.06 * np.sin(2 * np.pi * 100 * t) + 0.03 * np.sin(2 * np.pi * 200 * t)
    return x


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


DORIAN = [1.0, 9 / 8, 6 / 5, 4 / 3, 3 / 2, 5 / 3, 16 / 9]           # D E F G A B C


def note(deg, octv):
    return D2 * DORIAN[deg % 7] * 2 ** (octv - 2 + deg // 7)


CHORDS = [(0, 2, 4), (-2, 0, 2), (2, 4, 6), (6, 8, 10)]               # Dm, Bb, F, C (degrees; -2 = Bb below)
FIG = [4, 2, 3, 1]


def main():
    doc = engine.Doc(HERE)
    spec = importlib.util.spec_from_file_location("scene", HERE / "scene.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    film = m.build_film(doc)
    T = m.Timing(doc)
    L, E = T.L, T.E
    hs = film._hits_sound
    dur = doc.duration
    N = int(round(dur * SR))
    nbars = max(4, int(round(dur / (4 * 60 / BPM))))
    bar = dur / nbars
    t_start, t_deal, t_twist, t_less = hs["sections"]
    pad_ = int(6 * SR)
    ms, bs, fx = (np.zeros(N + pad_) for _ in range(3))
    starts = [L(i) for i in sorted(doc.seg)]

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        if i < 0:                                       # starts before 0: what is before 0 wraps to the end
            put(buf, sig[: -i], dur + t0)
            sig, i = sig[-i:], 0
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    def near_start(te):
        return any(s0 - 0.15 <= te <= s0 + 0.05 for s0 in starts)

    def bnote(deg, octv):
        if deg < 0:
            return note(deg + 7, octv - 1)
        return note(deg, octv)

    cache = {}

    def dn(f, seed):
        k = round(f, 2)
        if k not in cache:
            cache[k] = dulcimer(f, 1.0, seed)
        return cache[k]

    last = nbars - 1
    for b in range(nbars):
        t0 = b * bar
        ch = CHORDS[b % 4]
        sec = 0 if t0 < t_deal - 0.3 else 1 if t0 < t_less - 0.3 else 2
        if b == last:
            continue                                    # the last bar rests (the loop)
        put(ms, pad([bnote(d, 3) for d in ch], bar + 0.9, 0.026 if sec < 2 else 0.032, 760.0 if sec < 2 else 950.0,
                    b), t0 - 0.2)
        steps = 4 if sec != 1 else 8
        for q in range(steps):
            if sec == 2 and q % 2:
                continue
            te = t0 + (q + 0.5) * bar / steps
            idx = FIG[q % 4]
            deg = ch[idx % 3] + (7 if idx >= 3 else 0)
            g = 0.007 if near_start(te) else 0.011
            put(ms, dn(bnote(deg, 5), b * 8 + q) * g, te)
    # the tanpura: Pa, Sa', Sa', Sa, a pluck every ~1.25 s, all film long except the last bar
    cyc = [note(4, 2), note(0, 3), note(0, 3), note(0, 2)]
    step = bar / 3.0
    k = 0
    tt = 0.0
    plucks = {}
    while tt < last * bar - 0.2:
        f = cyc[k % 4]
        key = round(f, 2)
        if key not in plucks:
            plucks[key] = tanpura_pluck(f, 1.0, 300 + k)
        put(bs, plucks[key] * 0.020, tt)
        k += 1
        tt += step
    # the room, all film long (wraps)
    fx[:N] += room(N) * 0.005
    # hits
    put(bs, sub(0.10, 40.0), hs["hook"] - 0.02)
    put(bs, sub(0.07, 44.0), hs["v208"] - 0.02)
    put(bs, sub(0.07, 42.0), hs["p45"] - 0.02)
    # the bench, on the EFFECTS bus: books, gold glints, swatch ticks
    be = np.zeros(N + pad_)
    rng = np.random.default_rng(173)
    th = [thock(1.0, 500 + i) for i in range(16)]
    for i, tb in enumerate(film._books):
        g = 0.10 if near_start(tb + 0.12) else 0.16
        put(be, th[i % len(th)] * g * rng.uniform(0.8, 1.1), tb + 0.13)
    gl = [glint(1.0, f, 600 + i) for i, f in enumerate((2637.0, 2960.0, 3136.0, 3520.0))]
    for i, tg in enumerate(film._gold):
        put(be, gl[i % len(gl)] * 0.035 * rng.uniform(0.8, 1.1), tg + 0.04)
    ck = [cloth_tick(1.0, 700 + i) for i in range(8)]
    for i, ts in enumerate(film._swatches):
        put(be, ck[i % len(ck)] * 0.07 * rng.uniform(0.8, 1.1), ts + 0.03)
    be[:len(be) - N] += be[N:]
    be = be[:N]
    music = lp(ms + bs, 9000.0)
    music[:len(music) - N] += music[N:]
    fx[:len(fx) - N] += fx[N:]
    music, fx = music[:N], fx[:N]
    st = reverb(music, 2.4, 0.30)
    st += reverb(fx, 0.9, 0.12, 9)
    st *= 0.5 / max(np.abs(st).max(), 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    # merge the bench sounds into the effects track: build_sfx.py writes sfx.wav; keep its own copy as sfx_base.wav
    # so that running this script twice never adds them twice
    sfx, base = HERE / "audio" / "sfx.wav", HERE / "audio" / "sfx_base.wav"
    if sfx.exists() and (not base.exists() or sfx.stat().st_mtime > base.stat().st_mtime + 1.0):
        base.write_bytes(sfx.read_bytes())
    if base.exists():
        x, ch, sr_, sw = read_wav(base)                  # build_sfx.py writes 24-bit PCM: read it as such
        assert sr_ == SR, sr_
        ber = np.zeros((len(x), ch))
        k_ = min(len(x), len(be))
        ber[:k_] = be[:k_, None]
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
    print("score:", out, f"{dur:.2f} s, {nbars} bars of {bar:.3f} s, {len(film._books)} books, "
          f"{len(film._gold)} glints, {len(film._swatches)} swatch ticks -> sfx.wav")


if __name__ == "__main__":
    main()
