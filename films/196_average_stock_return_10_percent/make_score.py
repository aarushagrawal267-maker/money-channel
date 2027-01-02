"""The film's score and its small sounds, synthesised here (nothing to license, no melody from any record): THE CHALK
CELLAR BY CANDLELIGHT.

The score is a slow candlelit waltz-time bed in whole bars over the film (so it loops), in D minor (D minor - B flat -
F - C): a warm bowed pad, a pizzicato bass on the downbeat, and a soft felt-piano figure on the beats. Under lines 7-8
(the losses and the big years) the piano thins to the downbeat; from the lesson (line 11) the harmony lifts to F major
(F - C - D minor - B flat) and the pad opens. Low sub hits land on the figures (10.0%, 4 OF 98, 26, 36, the wild years,
the range) from scene.py.

On the EFFECTS bus (merged into audio/sfx.wav, so the voice never ducks it away): for every word branded into oak, the
iron's dull press into the wood and a short band-limited sizzle; a soft glass tick for every bottle laid into the rack
(the fill), a faint glassy shimmer when groups of capsules catch the light; paper flicks for the cellar tags; a wooden
knock and a short chain rattle when a sign is hung; and under everything the cellar's low room hum.

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/196_average_stock_return_10_percent/make_score.py   -> audio/score.wav (48 kHz stereo, the film's length)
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
def pad(notes, dur, amp, seed, bright=900.0):
    """A warm bowed pad: detuned saws with a slow vibrato, slow attack and release, low-passed."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for m in notes:
        for d in (-0.07, 0.0, 0.06):
            vib = 1 + 0.0025 * np.sin(2 * np.pi * (4.8 + rng.uniform(-0.4, 0.4)) * t + rng.uniform(0, 6))
            ph = np.cumsum(mf(m) * 2 ** (d / 12) * vib) / SR + rng.uniform()
            x += 2 * (ph % 1.0) - 1
    x = lp(x, bright)
    env = np.minimum(1, t / 0.8) * np.minimum(1, (dur - t) / 0.6).clip(0, 1)
    return norm(x * env, amp)


def pizz(f, amp, seed, dur=0.9):
    """A pizzicato double-bass note: a plucked string (filtered, fast decay) with a thump."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * 2 * f * t + rng.uniform()) * np.exp(-t / 0.12)
    x += 0.25 * np.sin(2 * np.pi * 3 * f * t) * np.exp(-t / 0.06)
    env = np.minimum(1, t / 0.003) * np.exp(-t / 0.28)
    return norm(x * env, amp)


def felt(m, amp, seed, dur=1.8):
    """A soft felt-piano note: a few sine partials, a gentle hammer, a long soft decay."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = mf(m) * (1 + rng.uniform(-0.0008, 0.0008))
    x = (np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 2.001 * f * t) * np.exp(-t / 0.5)
         + 0.12 * np.sin(2 * np.pi * 3.003 * f * t) * np.exp(-t / 0.25))
    hammer = lp(rng.standard_normal(n), 1200) * np.exp(-t / 0.006) * 0.15
    env = np.minimum(1, t / 0.006) * np.exp(-t / 0.9)
    return norm((x + hammer) * env, amp)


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
def brand_snd(amp, seed, size):
    """A branding iron pressed into oak: a dull wooden press and a short sizzle (band-limited, under 5 kHz)."""
    rng = np.random.default_rng(seed)
    dur = 0.7
    n = int(dur * SR)
    t = np.arange(n) / SR
    press = np.sin(2 * np.pi * 150 * t) * np.exp(-t / 0.035) + lp(rng.standard_normal(n), 700) * np.exp(-t / 0.02) * 0.6
    gate = (rng.uniform(size=n // 180 + 1) > 0.5).repeat(180)[:n]
    sizzle = bp(rng.standard_normal(n), 1100, 4600) * (0.55 + 0.45 * gate)
    sizzle *= np.minimum(1, t / 0.02) * np.exp(-t / 0.22) * 0.55
    k = min(1.0, 0.5 + size / 1200)
    return norm((press * 0.9 + sizzle) * np.minimum(1, t / 0.0008), amp * k)


def clink(amp, seed):
    """A bottle laid into the rack: a soft glass tick (a few inharmonic partials, very short)."""
    rng = np.random.default_rng(seed)
    n = int(0.16 * SR)
    t = np.arange(n) / SR
    f0 = rng.uniform(1500, 2100)
    x = sum(a * np.sin(2 * np.pi * f0 * r * t + rng.uniform(0, 6)) * np.exp(-t / d)
            for a, r, d in ((1.0, 1.0, 0.05), (0.5, 1.53, 0.03), (0.3, 2.31, 0.02)))
    x += 0.3 * lp(rng.standard_normal(n), 900) * np.exp(-t / 0.006)
    return norm(x * np.minimum(1, t / 0.0006), amp * rng.uniform(0.55, 1.0))


def ting(amp, seed, f0):
    """Light catching a capsule: a soft, high glassy ting."""
    n = int(0.6 * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f0 * t) * np.exp(-t / 0.25) + 0.3 * np.sin(2 * np.pi * f0 * 2.76 * t) * np.exp(-t / 0.08)
    return norm(x * np.minimum(1, t / 0.002), amp)


def flick(amp, seed):
    """A card tag flicked onto its string: two quick paper swishes (kept under 5 kHz)."""
    rng = np.random.default_rng(seed)
    n = int(0.3 * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 700, 4200)
    env = np.exp(-((t - 0.03) / 0.018) ** 2) + 0.6 * np.exp(-((t - 0.11) / 0.03) ** 2)
    return norm(x * env, amp)


def hang(amp, seed):
    """A sign hung on the wall: a wooden knock and a short chain rattle."""
    rng = np.random.default_rng(seed)
    n = int(0.5 * SR)
    t = np.arange(n) / SR
    knock = np.sin(2 * np.pi * 190 * t) * np.exp(-t / 0.03) + 0.5 * np.sin(2 * np.pi * 330 * t) * np.exp(-t / 0.02)
    chain = np.zeros(n)
    for k in range(5):
        i = int((0.02 + k * 0.045 + rng.uniform(0, 0.02)) * SR)
        m_ = n - i
        tt = np.arange(m_) / SR
        f = rng.uniform(2200, 3600)
        chain[i:] += (np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(2 * np.pi * f * 1.41 * tt)) * np.exp(-tt / 0.02) * 0.35
    return norm(knock + chain, amp)


def cellar(n, seed=5):
    """The cellar's room: a low, slow rumble and the faintest air."""
    rng = np.random.default_rng(seed)
    t = np.arange(n) / SR
    rumble = lp(rng.standard_normal(n), 90.0)
    rumble = rumble / (np.abs(rumble).max() + 1e-9) * (0.85 + 0.15 * np.sin(2 * np.pi * 0.07 * t))
    air = bp(rng.standard_normal(n), 300, 1800)
    air = air / (np.abs(air).max() + 1e-9)
    return rumble, air


# D minor (D minor - B flat - F - C); the lesson lifts to F major (F - C - D minor - B flat)
CHORDS = [[50, 57, 62, 65], [46, 53, 58, 62], [53, 57, 60, 65], [48, 55, 60, 64]]
ROOTS = [38, 34, 41, 36]
CHORDS_UP = [[53, 57, 60, 65], [48, 55, 60, 64], [50, 57, 62, 65], [46, 53, 58, 62]]
ROOTS_UP = [41, 36, 38, 34]
FIG = [[74, 69, 65], [74, 70, 65], [72, 69, 65], [72, 67, 64]]          # the felt piano on beats 1, 2, 3
FIG_UP = [[77, 72, 69], [76, 72, 67], [77, 74, 69], [74, 70, 65]]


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
    ms, mo, fx, be = (np.zeros(N + pad_) for _ in range(4))   # ms: the waltz; mo: the lifted lesson

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        if i < 0:                                       # starts before 0: what is before 0 wraps to the end
            put(buf, sig[: -i], dur + t0)
            sig, i = sig[-i:], 0
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    # ------------------------------------------------------------ the waltz, in whole bars of three over the film
    nbars = max(1, int(round(dur / 2.1)))
    bar = dur / nbars
    beat = bar / 3
    s7, s9 = hs["sections"][2], hs["sections"][3]
    t_lesson = hs["lesson"]
    for b in range(nbars):
        tb = b * bar
        thin = s7 - 0.2 <= tb + bar * 0.5 < s9
        up = tb >= t_lesson - 0.8
        buf = mo if up else ms
        chords, roots, fig = (CHORDS_UP, ROOTS_UP, FIG_UP) if up else (CHORDS, ROOTS, FIG)
        put(buf, pad(chords[b % 4], bar + 0.7, 1.0, 100 + b, 1500.0 if up else 900.0) * 0.016, tb)
        put(buf, pizz(mf(roots[b % 4]), 1.0, 200 + b) * 0.034, tb)
        put(buf, pizz(mf(roots[b % 4] + 7), 1.0, 250 + b, 0.6) * 0.014, tb + 2 * beat)
        for k in ((0,) if thin else (0, 1, 2)):
            put(buf, felt(fig[b % 4][k], 1.0, 300 + 3 * b + k) * (0.011 if k == 0 else 0.007), tb + k * beat)
    for th in hs["subs"]:
        put(ms, sub(0.05, 44.0), th)

    # ------------------------------------------------------------ the small sounds (effects bus)
    # build_sfx.py peak-normalises sfx.wav (its loudest whoosh at -1 dBFS): these gains put the small sounds some
    # 20-30 dB under it, audible in the gaps, never over the voice (checked with tools/noise_scan.py)
    G = 16.0
    for k, (t0, size, nch) in enumerate(hs["brands"]):
        put(be, brand_snd(G * 0.0052, 1000 + k, size), t0 - 0.01)
    for k, t0 in enumerate(hs["clinks"]):
        put(be, clink(G * 0.0020, 1500 + k), t0)
    for k, (t0, n_, gap) in enumerate(hs["glints"]):
        for j in range(0, n_, 3 if n_ > 6 else 1):
            put(be, ting(G * 0.0011, 1700 + 50 * k + j, 2400 + 90 * (j % 7)), t0 + j * gap)
    for k, t0 in enumerate(hs["tags"]):
        put(be, flick(G * 0.0020, 2000 + k), t0)
    for k, t0 in enumerate(hs["hangs"]):
        put(be, hang(G * 0.0028, 2300 + k), t0 + 0.25)
    rumble, air = cellar(N)
    fx[:N] += rumble * 0.004 + air * 0.0005
    for buf in (be, fx, ms, mo):
        buf[:len(buf) - N] += buf[N:]
    be_, fx_ = be[:N], fx[:N]
    music = lp(ms[:N], 2600.0) + lp(mo[:N], 5000.0)
    st_ = reverb(music, 2.2, 0.26)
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
        wet = reverb(be_, 1.1, 0.16, 11)[:, 0]          # a stone cellar: a longer, darker room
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
    print("score:", out, f"{dur:.2f} s, {nbars} bars of {bar:.3f} s ({60 / beat:.1f} bpm); small sounds -> sfx.wav "
          f"(peak {np.abs(be_).max():.3f}, {len(hs['brands'])} brands, {len(hs['clinks'])} clinks, {len(hs['tags'])} tags)")


if __name__ == "__main__":
    main()
