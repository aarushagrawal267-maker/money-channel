"""The film's score and its small sounds, synthesised here (nothing to license, no melody from any record): THE
FIELD UNDER THE LIGHTS, an empty stadium at night.

A tense, quiet night groove in whole bars over the film (so it loops), in D minor: a round synth bass pulsing in
eighths (D - Bb - F - C, one root a bar), a soft game-clock tick on the off-beat sixteenths, and a muted pluck
figure of our own (D minor pentatonic) that changes every bar and opens up an octave under the lesson. The tick
stops for the twist (line 9: "you can win half your bets and still lose") and comes back for the grid. Sub hits on
$166.94 billion, $16.96 billion, -110 and -$500 come from scene.py's cues; a small bell rings on A RECORD and on
THE HOUSE: $10.

On the EFFECTS bus (merged into audio/sfx.wav, so the voice never ducks it away): a short aerosol "psst" for every
word painted (band-limited, so it never reads as a noise burst), soft broadcast blips for the yellow tags and lines,
a paper flap for each bet slip, clay-chip clicks as the chips drop, slide to the pile and stack up, a coin spinning
and settling, a swish as the house's chip flies up the field, a patter of tiny spray ticks as the grid of 100 results
fills, and the stadium's night air with the floodlights' faint hum under everything.

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/182_sports_betting_10_percent/make_score.py   -> audio/score.wav (48 kHz stereo, the film's length)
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
    """A round synth bass: two detuned saws through a low filter, gated in eighths with a soft pump."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for det in (-0.06, 0.06):
        ph = (f * (1 + det / 100) * t + rng.uniform(0, 1)) % 1.0
        x += 2 * ph - 1
    x += 0.8 * np.sin(2 * np.pi * f / 2 * t)                  # a sub an octave down
    x = lp(x, 420.0)
    g = (t % e8) / e8
    pump = 0.35 + 0.65 * np.clip(g / 0.18, 0, 1) * np.exp(-g * 1.2)
    env = np.minimum(1, t / 0.01) * np.minimum(1, (dur - t) / 0.08)
    return norm(x * pump * env, amp)


def tick(amp, seed):
    """A soft game-clock tick: a damped high click, band-limited."""
    rng = np.random.default_rng(seed)
    n = int(0.05 * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * 3200 * t) * np.exp(-t / 0.004) + 0.4 * bp(rng.standard_normal(n), 2000, 6000) * np.exp(-t / 0.003)
    return norm(x, amp)


def pluck(f, amp, seed, dur=0.9):
    """A muted pluck: a few harmonics, a quick fall, a soft attack."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for h, g, d in ((1, 1.0, 0.32), (2, 0.5, 0.16), (3, 0.22, 0.09), (5, 0.08, 0.05)):
        x += g * np.sin(2 * np.pi * f * h * t + rng.uniform(0, 6)) * np.exp(-t / d)
    env = np.minimum(1, t / 0.004) * np.minimum(1, (dur - t) / 0.1)
    return norm(lp(x * env, 3200.0), amp)


def pad(f, amp, dur, seed):
    """A soft, slow pad chord (root, fifth, octave), very quiet."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for r, g in ((1.0, 1.0), (1.5, 0.6), (2.0, 0.45)):
        for det in (-0.12, 0.12):
            x += g * np.sin(2 * np.pi * f * r * (1 + det / 100) * t + rng.uniform(0, 6))
    env = np.minimum(1, t / 0.5) * np.minimum(1, (dur - t) / 0.6)
    return norm(lp(x * env, 1400.0), amp)


def sub(amp, f0=40.0, decay=0.34):
    n = int(1.4 * SR)
    t = np.arange(n) / SR
    f = f0 * (1 + 0.6 * np.exp(-t / 0.05))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / decay)
    return norm(x * np.minimum(1, t / 0.004), amp)


def bell(amp, f0=1174.7):
    """A small bell (D6): a bright tone with soft inharmonic partials."""
    n = int(2.2 * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for k, (r, g, d) in enumerate([(1.0, 1.0, 1.0), (2.76, 0.35, 0.45), (5.4, 0.12, 0.18), (0.5, 0.2, 0.9)]):
        x += g * np.sin(2 * np.pi * f0 * r * t + k) * np.exp(-t / d)
    return norm(lp(x * np.minimum(1, t / 0.001), 8000.0), amp)


def psst(amp, seed, dur):
    """An aerosol spray: band-limited hiss (no energy above 7 kHz), a quick attack, a short tail."""
    rng = np.random.default_rng(seed)
    dur = max(0.12, dur + 0.06)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 1400, 5200)
    flutter = 0.85 + 0.15 * np.sin(2 * np.pi * rng.uniform(18, 26) * t)
    env = np.minimum(1, t / 0.012) * np.clip((dur - t) / 0.07, 0, 1)
    return norm(x * flutter * env, amp)


def blip(amp, seed, up=True):
    """A soft broadcast-graphics blip: a sine gliding a fifth, with a tiny air swish."""
    rng = np.random.default_rng(seed)
    n = int(0.22 * SR)
    t = np.arange(n) / SR
    f0, f1 = (880.0, 1320.0) if up else (1320.0, 880.0)
    f = f0 + (f1 - f0) * np.minimum(1, t / 0.06)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.06)
    x += 0.25 * bp(rng.standard_normal(n), 600, 3000) * np.exp(-t / 0.03)
    return norm(x * np.minimum(1, t / 0.003), amp)


def paper(amp, seed):
    """A paper slip landing on grass: a soft low flap and a dry crinkle."""
    rng = np.random.default_rng(seed)
    n = int(0.3 * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 200, 1800) * np.exp(-t / 0.05)
    x += 0.5 * bp(rng.standard_normal(n), 1500, 4500) * (rng.random(n) < 0.02) * np.exp(-t / 0.08)
    return norm(x * np.minimum(1, t / 0.004), amp)


def clack(amp, seed, bright=1.0):
    """Clay chips knocking: a short bright click with a little body."""
    rng = np.random.default_rng(seed)
    n = int(0.08 * SR)
    t = np.arange(n) / SR
    f1 = rng.uniform(2300, 3100) * bright
    x = np.sin(2 * np.pi * f1 * t) * np.exp(-t / 0.006) + 0.6 * np.sin(2 * np.pi * f1 * 0.47 * t) * np.exp(-t / 0.01)
    x += 0.3 * bp(rng.standard_normal(n), 1500, 5500) * np.exp(-t / 0.002)
    return norm(x * np.minimum(1, t / 0.0004), amp)


def shuffle(amp, seed, dur=0.45):
    """Chips sliding over grass and each other: a soft low rustle."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 300, 2200)
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.2
    return norm(x * env, amp)


def coin(amp, seed, dur):
    """A coin spinning down: a metallic ring whose wobble speeds up, then a settle and a ting."""
    rng = np.random.default_rng(seed)
    n = int((dur + 0.6) * SR)
    t = np.arange(n) / SR
    rate = 9 + 40 * np.clip(t / max(0.1, dur), 0, 1) ** 2
    wob = 0.5 + 0.5 * np.abs(np.sin(np.cumsum(2 * np.pi * rate) / SR))
    ring = sum(g * np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) for f, g in ((2730, 1.0), (4110, 0.5), (6050, 0.2)))
    env = np.where(t < dur, 0.6, np.exp(-(t - dur) / 0.25))
    x = ring * wob * env
    k = int(dur * SR)
    x[k:] += 1.4 * np.sin(2 * np.pi * 3300 * (t[k:] - dur)) * np.exp(-(t[k:] - dur) / 0.12)
    return norm(lp(x * np.minimum(1, t / 0.003), 6500.0), amp)


def swish(amp, seed, dur=0.45):
    """The house's chip flying up the field: a band-limited rising swish."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    w = bp(rng.standard_normal(n), 500, 4000)
    lo = bp(w, 500, 1500)
    hi_ = bp(w, 1500, 4000)
    u = np.clip(t / dur, 0, 1)
    x = lo * (1 - u) + hi_ * u
    env = np.sin(np.pi * u) ** 1.5
    return norm(x * env, amp)


def air(n, seed=5):
    """An empty stadium at night: a low wind hush with a slow swell and the floodlights' faint 60 Hz hum
    (whole cycles, so it loops)."""
    rng = np.random.default_rng(seed)
    t = np.arange(n) / SR
    T = n / SR
    k = max(1, round(T / 9.0))
    swell = 0.8 + 0.2 * np.sin(2 * np.pi * k * t / T)
    x = bp(rng.standard_normal(n), 60, 420)
    x = x / (np.abs(x).max() + 1e-9) * swell
    hum = sum(g * np.sin(2 * np.pi * 60 * h * t) for h, g in ((1, 1.0), (2, 0.5), (3, 0.25), (4, 0.12)))
    return x + 0.10 * hum / 1.9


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


# D minor: bass roots a bar each (D2, Bb1, F2, C2), pluck figures of our own (MIDI, eighth offsets)
BASS = [38, 34, 41, 36]
FIGS = [[(62, 0), (65, 3), (69, 4), (67, 6)],           # D4 F4 A4 G4
        [(62, 0), (65, 2), (70, 4), (69, 6)],           # D4 F4 Bb4 A4
        [(65, 0), (69, 3), (72, 4), (69, 6)],           # F4 A4 C5 A4
        [(64, 0), (67, 2), (72, 4), (74, 6)]]           # E4 G4 C5 D5
PADS = [50, 46, 53, 48]


def main():
    doc = engine.Doc(HERE)
    spec = importlib.util.spec_from_file_location("scene", HERE / "scene.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    film = m.build_film(doc)
    T = m.Timing(doc)
    L, W = T.L, T.W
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
    nbars = max(8, int(round(dur / 2.4)))
    bar = dur / nbars
    e8 = bar / 8
    t_lesson = hs["sections"][3]
    rest0, rest1 = L(9) - 0.1, L(10) - 0.05
    for b in range(nbars):
        tb = b * bar
        lesson = tb >= t_lesson - 0.3
        put(ms, bass(mf(BASS[b % 4]), 1.0, 100 + b, bar * 1.02, e8) * 0.050, tb)
        put(ms, pad(mf(PADS[b % 4]), 1.0, bar * 1.1, 300 + b) * (0.016 if lesson else 0.010), tb)
        for s16 in range(16):                           # the game-clock tick on the off-beat sixteenths
            ts = tb + s16 * bar / 16
            if s16 % 2 == 1 and not (rest0 <= ts < rest1):
                put(ms, tick(1.0, 500 + 16 * b + s16) * (0.0065 if s16 % 4 == 3 else 0.004), ts)
        open_ = 1.25 if lesson else 1.0
        for note, off in FIGS[b % 4]:
            if rest0 <= tb + off * e8 < rest1:
                continue
            put(ms, pluck(mf(note), 1.0, 900 + 10 * b + off) * 0.016 * open_, tb + off * e8)
            if lesson:
                put(ms, pluck(mf(note + 12), 1.0, 950 + 10 * b + off) * 0.007, tb + off * e8 + e8)
    for th in hs["subs"]:
        put(ms, sub(0.075, 40.0), th)
    for tc in hs["chime"]:
        put(ms, bell(0.020), tc)

    # ------------------------------------------------------------ the small sounds (effects bus)
    rng = np.random.default_rng(182)
    for k, (t0, d, size, wipe) in enumerate(hs["sprays"]):     # painting: louder for bigger words
        put(be, psst(0.0032 * min(1.6, 0.5 + size / 700), 1000 + k, d), t0 - 0.02)
    for k, t0 in enumerate(hs["tags"]):
        put(be, blip(0.0045, 2000 + k), t0)
    for k, t0 in enumerate(hs["drops"]):
        put(be, paper(0.020, 3000 + k), t0 + 0.22)
    for k, t0 in enumerate(hs["chip_drops"]):
        put(be, clack(0.010 * rng.uniform(0.6, 1.0), 3100 + k), t0 + 0.12)
    moves = sorted(hs["chip_moves"])
    groups = []
    for t0 in moves:
        if groups and t0 - groups[-1][-1] < 0.25:
            groups[-1].append(t0)
        else:
            groups.append([t0])
    for g, grp in enumerate(groups):
        if len(grp) > 2:
            put(be, shuffle(0.007, 3500 + g, 0.5 + grp[-1] - grp[0]), grp[0])
        for k, t0 in enumerate(grp):
            put(be, clack(0.007 * rng.uniform(0.5, 1.0), 3600 + 40 * g + k, rng.uniform(0.85, 1.15)), t0 + 0.42)
    c0, c1 = hs["coin"]
    put(be, coin(0.012, 3900, c1 - c0), c0)
    h0, h1 = hs["house_chip"]
    put(be, swish(0.010, 3950, h1 - h0 + 0.1), h0 - 0.05)
    g0, g1 = hs["grid"]
    for k in range(100):
        put(be, psst(0.0011 * rng.uniform(0.6, 1.0), 4000 + k, 0.03), g0 + (g1 - g0) * k / 100)
    ch0, ch1 = hs["chart"]
    put(be, psst(0.0018, 4200, ch1 - ch0), ch0)
    for k, tf_ in enumerate(hs["flashes"]):
        put(be, blip(0.003, 4300 + k), tf_ - 0.05)
    fx[:N] += air(N) * 0.0032
    for buf in (be, fx, ms):
        buf[:len(buf) - N] += buf[N:]
    be_, fx_ = be[:N], fx[:N]
    music = lp(ms[:N], 9000.0)
    st_ = reverb(music, 1.6, 0.22)
    st_ += reverb(fx_, 1.2, 0.2, 9)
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
        wet = reverb(be_, 0.6, 0.14, 11)[:, 0]          # a little of the open stadium on the small sounds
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
          f"(peak {np.abs(be_).max():.3f})")


if __name__ == "__main__":
    main()
