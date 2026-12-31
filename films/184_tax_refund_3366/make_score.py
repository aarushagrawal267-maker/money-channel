"""The film's score and its small sounds, synthesised here (nothing to license, no melody from any record): THE
CLOCK ROOM AT NIGHT, inside a brick clock tower.

The clock keeps the time: the pendulum's tick and tock (the escapement, one beat at each end of its swing, exactly the
pendulum in scene.py) is the pulse, two beats a bar. Over it a quiet groove in whole bars (so it loops), in A minor:
a soft round bass (A - F - C - G), a warm pad, and a celesta-like figure of our own that changes every bar. On the
reframe (lines 4-5: "a refund isn't a bonus ... withheld too high") the bass becomes a held drone and the figure
thins out; from the lesson (line 10) it opens up an octave. Sub hits on +10.3% and on "no interest" come from
scene.py's cues. When the twelve panes fill (line 6) each month rings one glass note, rising up the scale; a low
tower bell answers $280.50.

On the EFFECTS bus (merged into audio/sfx.wav, so the voice never ducks it away): a soft brush stroke for each line
of sign paint, a brass knock for each cast figure, plate and rod, a tiny glass "tink" for each enamel row on the
dial, the gift tag's paper flutter, a grease-pencil scrape (the strike and the ring), a pushpin, the red sign's
screws, twelve brass tokens dropping into the oak trays, a shimmer as the light runs round the panes, and the tower
at night (a low wind round the louvres, the bulbs' faint hum) under everything.

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/184_tax_refund_3366/make_score.py   -> audio/score.wav (48 kHz stereo, the film's length)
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
    for det in (-0.07, 0.07):
        ph = (f * (1 + det / 100) * t + rng.uniform(0, 1)) % 1.0
        x += 2 * ph - 1
    x += 0.8 * np.sin(2 * np.pi * f / 2 * t)
    x = lp(x, 380.0)
    g = (t % e8) / e8
    pump = 0.35 + 0.65 * np.clip(g / 0.18, 0, 1) * np.exp(-g * 1.2)
    env = np.minimum(1, t / 0.01) * np.minimum(1, (dur - t) / 0.08)
    return norm(x * pump * env, amp)


def drone(f, amp, dur, seed):
    """The fall: a low held tone with a slow beat, no pulse."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * f * r * (1 + d / 100) * t + rng.uniform(0, 6)) * g
            for r, g, d in ((1, 1.0, -0.2), (1, 1.0, 0.2), (2, 0.35, 0.0)))
    env = np.minimum(1, t / 0.15) * np.minimum(1, (dur - t) / 0.3)
    return norm(lp(x * env, 600.0), amp)


def pad(f, amp, dur, seed):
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


def knock(amp, seed, f0=None):
    """A resin hold knocked into place: a short woody knock."""
    rng = np.random.default_rng(seed)
    n = int(0.09 * SR)
    t = np.arange(n) / SR
    f = f0 or rng.uniform(520, 900)
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.018) + 0.5 * np.sin(2 * np.pi * f * 2.3 * t) * np.exp(-t / 0.008)
    x += 0.2 * bp(rng.standard_normal(n), 600, 3000) * np.exp(-t / 0.004)
    return norm(x * np.minimum(1, t / 0.0006), amp)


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
def celesta(f, amp, seed, dur=1.4):
    """A celesta-like struck bar: a bright fundamental, an inharmonic 4th partial, a quick shimmer, a long soft tail."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for r, g, d in ((1.0, 1.0, 0.55), (2.0, 0.25, 0.25), (3.98, 0.22, 0.09), (6.2, 0.06, 0.04)):
        x += g * np.sin(2 * np.pi * f * r * t + rng.uniform(0, 6)) * np.exp(-t / d)
    env = np.minimum(1, t / 0.002) * np.minimum(1, (dur - t) / 0.15)
    return norm(lp(x * env, 6000.0), amp)


def clock_tick(amp, seed, f0):
    """The escapement: a dry wooden-metal click with a small ring (f0 sets tick vs tock)."""
    rng = np.random.default_rng(seed)
    n = int(0.12 * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f0 * t) * np.exp(-t / 0.010) + 0.6 * np.sin(2 * np.pi * f0 * 2.7 * t) * np.exp(-t / 0.005)
    x += 0.35 * bp(rng.standard_normal(n), 1200, 4500) * np.exp(-t / 0.003)
    x += 0.25 * np.sin(2 * np.pi * f0 * 0.5 * t) * np.exp(-t / 0.04)
    return norm(x * np.minimum(1, t / 0.0005), amp)


def brush(amp, seed, dur):
    """A signwriter's brush stroke: a soft, low, papery swish (no energy above 4 kHz)."""
    rng = np.random.default_rng(seed)
    dur = max(0.12, dur + 0.06)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 350, 2200)
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.2
    return norm(lp(x * env, 4000.0), amp)


def brass_knock(amp, seed):
    """A cast-brass figure or plate set on the wall: a dull metal knock with a short ring."""
    rng = np.random.default_rng(seed)
    n = int(0.4 * SR)
    t = np.arange(n) / SR
    f = rng.uniform(380, 520)
    x = sum(g * np.sin(2 * np.pi * f * r * t + rng.uniform(0, 6)) * np.exp(-t / d)
            for r, g, d in ((1.0, 1.0, 0.05), (2.41, 0.5, 0.06), (3.9, 0.3, 0.04), (6.1, 0.15, 0.02)))
    x += 0.3 * bp(rng.standard_normal(n), 300, 2500) * np.exp(-t / 0.006)
    return norm(lp(x * np.minimum(1, t / 0.0006), 6500.0), amp)


def tink(amp, seed, f0=2400.0):
    """Enamel on glass: a tiny glassy tink."""
    rng = np.random.default_rng(seed)
    n = int(0.5 * SR)
    t = np.arange(n) / SR
    x = sum(g * np.sin(2 * np.pi * f0 * r * t + rng.uniform(0, 6)) * np.exp(-t / d)
            for r, g, d in ((1.0, 1.0, 0.12), (2.32, 0.4, 0.06), (4.1, 0.15, 0.03)))
    return norm(lp(x * np.minimum(1, t / 0.0006), 7000.0), amp)


def scrape(amp, seed, dur):
    """A grease pencil on paper / card: a waxy scrape, band-limited."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 700, 3200) * (0.7 + 0.3 * np.sin(2 * np.pi * 23 * t))
    env = np.minimum(1, t / 0.02) * np.clip((dur - t) / 0.05, 0, 1)
    return norm(lp(x * env, 4200.0), amp)


def flutter(amp, seed, dur=0.35):
    """A card tag swinging on its string: a soft papery flutter."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 400, 2600) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 9 * t)))
    env = np.sin(np.pi * np.clip(t / dur, 0, 1))
    return norm(x * env, amp)


def coin(amp, seed):
    """A brass token dropping into an oak tray: a wooden thock and a short metal ring."""
    rng = np.random.default_rng(seed)
    n = int(0.45 * SR)
    t = np.arange(n) / SR
    f = rng.uniform(2300, 3100)
    x = sum(g * np.sin(2 * np.pi * f * r * t + rng.uniform(0, 6)) * np.exp(-t / d)
            for r, g, d in ((1.0, 1.0, 0.07), (1.47, 0.5, 0.05), (2.6, 0.25, 0.03)))
    x += 1.2 * np.sin(2 * np.pi * 240 * t) * np.exp(-t / 0.02)
    x += 0.3 * bp(rng.standard_normal(n), 500, 3000) * np.exp(-t / 0.004)
    return norm(lp(x * np.minimum(1, t / 0.0006), 7500.0), amp)


def shimmer(amp, seed, dur):
    """The light running round the panes: a soft rising glassy shimmer."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for k in range(6):
        f = 1600 * 2 ** (k / 5) * (1 + 0.3 * t / dur)
        x += np.sin(2 * np.pi * np.cumsum(f) / SR + rng.uniform(0, 6)) * (0.6 + 0.4 * np.sin(2 * np.pi * (3 + k) * t))
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.5
    return norm(lp(x * env, 6500.0), amp)


def tower_bell(amp, f0=110.0):
    """A low tower bell (A2), struck softly: hum, prime, tierce, quint, nominal."""
    n = int(4.0 * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for k, (r, g, d) in enumerate([(0.5, 0.5, 2.5), (1.0, 1.0, 1.6), (1.2, 0.45, 1.0), (1.5, 0.3, 0.8), (2.0, 0.5, 0.9),
                                   (2.5, 0.15, 0.4), (3.0, 0.12, 0.3)]):
        x += g * np.sin(2 * np.pi * f0 * r * t + k) * np.exp(-t / d)
    return norm(lp(x * np.minimum(1, t / 0.003), 5000.0), amp)


def tower_air(n, seed=5):
    """The tower at night: a low wind round the louvres with slow gusts and the bulbs' faint 60 Hz hum (whole cycles,
    so it loops)."""
    rng = np.random.default_rng(seed)
    t = np.arange(n) / SR
    T = n / SR
    k = max(1, round(T / 9.0))
    gust = 0.75 + 0.25 * np.sin(2 * np.pi * k * t / T) * np.sin(2 * np.pi * 2 * k * t / T + 1.0)
    x = bp(rng.standard_normal(n), 60, 420)
    x = x / (np.abs(x).max() + 1e-9) * gust
    hum = sum(g * np.sin(2 * np.pi * 60 * h * t) for h, g in ((1, 1.0), (2, 0.4), (3, 0.15)))
    return x + 0.06 * hum / 1.55


# A minor: bass roots a bar each (A2, F2, C3, G2); celesta figures of our own (MIDI, eighth offsets)
BASS = [45, 41, 48, 43]
FIGS = [[(69, 0), (72, 2), (76, 4), (74, 6)],           # A4 C5 E5 D5
        [(69, 0), (72, 3), (77, 4), (76, 6)],           # A4 C5 F5 E5
        [(67, 0), (72, 2), (76, 4), (79, 6)],           # G4 C5 E5 G5
        [(67, 0), (71, 3), (74, 4), (71, 6)]]           # G4 B4 D5 B4
THIN = [[(69, 0), (72, 4)], [(69, 0), (68, 4)], [(67, 0), (72, 4)], [(67, 0), (71, 4)]]
PADS = [57, 53, 60, 55]
PANES = [69, 71, 72, 74, 76, 77, 79, 81, 83, 84, 86, 88]   # A4 up two octaves of A minor: one note per month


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

    # ------------------------------------------------------------ the clock: tick and tock at each end of the swing
    P = hs["period"]
    nb = int(round(2 * dur / P))
    for k in range(nb):
        tk = P / 4 + k * P / 2
        put(ms, clock_tick(1.0, 50 + k, 1900.0 if k % 2 == 0 else 1500.0) * (0.020 if k % 2 == 0 else 0.016), tk)
    # ------------------------------------------------------------ the groove, in whole bars over the film (bar = P)
    nbars = int(round(dur / P))
    bar = dur / nbars
    e8 = bar / 8
    f0, f1 = hs["tense"]
    t_lesson = hs["lesson"]
    for b in range(nbars):
        tb = b * bar
        tense = f0 - 0.1 <= tb + bar * 0.5 < f1
        up = tb >= t_lesson - 0.3
        if tense:
            put(ms, drone(mf(BASS[b % 4] - 12), 1.0, bar * 1.05, 700 + b) * 0.026, tb)
        else:
            put(ms, bass(mf(BASS[b % 4] - 12), 1.0, 100 + b, bar * 1.02, e8) * 0.036, tb)
        put(ms, pad(mf(PADS[b % 4]), 1.0, bar * 1.1, 300 + b) * (0.014 if up else 0.010), tb)
        for note, off in (THIN if tense else FIGS)[b % 4]:
            tn = tb + off * e8
            put(ms, celesta(mf(note), 1.0, 900 + 10 * b + off) * 0.014 * (1.15 if up else 1.0), tn)
            if up:
                put(ms, celesta(mf(note + 12), 1.0, 950 + 10 * b + off) * 0.006, tn + e8)
    for th in hs["subs"]:
        put(ms, sub(0.070, 41.2), th)
    for k, tp in enumerate(hs["panes"]):                # the twelve months: one glass note each, rising
        put(ms, celesta(mf(PANES[k]), 1.0, 1300 + k, 1.6) * 0.016, tp)
    for tc in hs["chime"]:
        put(ms, tower_bell(0.030), tc)

    # ------------------------------------------------------------ the small sounds (effects bus)
    rng = np.random.default_rng(184)
    for k, (t0, d, size, wipe) in enumerate(hs["brush"]):
        put(be, brush(0.0042 * min(1.5, 0.45 + size / 800), 1000 + k, d), t0 - 0.02)
    for k, t0 in enumerate(hs["brass"]):
        put(be, brass_knock(0.0075 * rng.uniform(0.7, 1.0), 2000 + k), t0)
    for k, t0 in enumerate(hs["enamel"]):
        put(be, tink(0.0035, 2500 + k, 2200 + 300 * (k % 3)), t0)
    put(be, flutter(0.0060, 2800), hs["tag"] + 0.05)
    put(be, scrape(0.0070, 2810, 0.30), hs["strike"])
    put(be, scrape(0.0060, 2820, 0.45), hs["ring"])
    put(be, knock(0.0060, 2830, 900.0), hs["stub"] + 0.2)
    for k, t0 in enumerate(hs["tokens"]):
        put(be, coin(0.0065 * rng.uniform(0.75, 1.0), 3000 + k), t0)
    a, b_ = hs["chase"]
    put(be, shimmer(0.0045, 3500, b_ - a + 0.3), a)
    fx[:N] += tower_air(N) * 0.0032
    for buf in (be, fx, ms):
        buf[:len(buf) - N] += buf[N:]
    be_, fx_ = be[:N], fx[:N]
    music = lp(ms[:N], 9000.0)
    st_ = reverb(music, 1.9, 0.26)
    st_ += reverb(fx_, 1.4, 0.2, 9)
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
        wet = reverb(be_, 0.9, 0.18, 11)[:, 0]          # a little of the tower's brick room on the small sounds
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
    print("score:", out, f"{dur:.2f} s, {nbars} bars of {bar:.3f} s ({60 / (bar / 4):.1f} bpm), {nb} clock beats; "
          f"small sounds -> sfx.wav (peak {np.abs(be_).max():.3f})")


if __name__ == "__main__":
    main()
