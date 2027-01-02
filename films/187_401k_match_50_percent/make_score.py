"""The film's score and its small sounds, synthesised here (nothing to license, no melody from any record): THE
LOCKER ROOM AFTER THE SHIFT.

A steady, warm after-hours groove in whole bars over the film (so it loops), in B-flat major: an electric-piano-like
chord stab of our own (a sine with a soft bell partial) on the off-beats, a round bass (Bb - G - Eb - F), a soft kick
and a brushed hat. Under vesting (lines 8-10: "only yours once it vests ... up to six years") the bass becomes a held
G-minor drone and the keys thin out; from the lesson (line 11) the keys open up an octave. Sub hits on the figures
come from scene.py (50%, $3,600, +$1,800, 4.7%, 20%).

On the EFFECTS bus (merged into audio/sfx.wav, so the voice never ducks it away): a soft brush on steel for each row
of sign paint, a muted metal tonk for each locker door repainted (36 in a roll for $3,600, 18 for the match), a sharp
double click for each padlock, a papery slap and a magnet's clack for each notice, a brush flick for each tick, the
small bank's latch clicks, and a low ventilation hum under everything (the room after the shift).

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/187_401k_match_50_percent/make_score.py   -> audio/score.wav (48 kHz stereo, the film's length)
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
    x = np.sin(2 * np.pi * f * t) + 0.5 * (2 * np.abs(2 * ph - 1) - 1)
    x = lp(x, 320.0)
    g = (t % e8) / e8
    pump = 0.4 + 0.6 * np.clip(g / 0.15, 0, 1) * np.exp(-g * 1.4)
    env = np.minimum(1, t / 0.01) * np.minimum(1, (dur - t) / 0.08)
    return norm(x * pump * env, amp)


def drone(f, amp, dur, seed):
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * f * r * (1 + d / 100) * t + rng.uniform(0, 6)) * g
            for r, g, d in ((1, 1.0, -0.2), (1, 1.0, 0.2), (2, 0.3, 0.0), (1.5, 0.18, 0.0)))
    env = np.minimum(1, t / 0.15) * np.minimum(1, (dur - t) / 0.3)
    return norm(lp(x * env, 600.0), amp)


def keys(notes, amp, seed, dur=0.9):
    """An electric-piano-like chord: each note a sine with a bell partial (x 3.5, quick decay) and a soft tine."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for m in notes:
        f = mf(m)
        x += np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) * np.exp(-t / 0.55)
        x += 0.22 * np.sin(2 * np.pi * f * 3.5 * t + rng.uniform(0, 6)) * np.exp(-t / 0.09)
        x += 0.05 * np.sin(2 * np.pi * f * 7.1 * t) * np.exp(-t / 0.02)
    env = np.minimum(1, t / 0.003) * np.minimum(1, (dur - t) / 0.15)
    return norm(lp(x * env, 4200.0), amp)


def kick(amp, seed):
    n = int(0.35 * SR)
    t = np.arange(n) / SR
    f = 52 * (1 + 1.8 * np.exp(-t / 0.03))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.12)
    rng = np.random.default_rng(seed)
    x += 0.15 * lp(rng.standard_normal(n), 2000) * np.exp(-t / 0.004)
    return norm(x * np.minimum(1, t / 0.002), amp)


def brush_hat(amp, seed, accent=1.0):
    rng = np.random.default_rng(seed)
    n = int(0.09 * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 4000, 11000) * np.exp(-t / 0.025) * np.minimum(1, t / 0.004)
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
def brush(amp, seed, dur):
    """A sign-painter's brush stroke on enamelled steel: soft, papery mid noise with a bristle flutter."""
    rng = np.random.default_rng(seed)
    dur = max(0.12, dur + 0.06)
    n = int(dur * SR)
    t = np.arange(n) / SR
    bristle = (rng.random(n) < 0.05) * rng.standard_normal(n)
    x = bp(rng.standard_normal(n), 600, 3200) + 0.5 * bp(bristle, 1500, 5000)
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.3
    return norm(lp(x * env, 4500.0), amp)


def tonk(amp, seed):
    """A locker door tapped: a muted steel panel (a few inharmonic modes, quick decay) and a small latch tick."""
    rng = np.random.default_rng(seed)
    n = int(0.22 * SR)
    t = np.arange(n) / SR
    f = rng.uniform(180, 260)
    x = np.zeros(n)
    for r, g, d in ((1.0, 1.0, 0.05), (2.32, 0.5, 0.03), (3.9, 0.3, 0.018), (6.1, 0.15, 0.01)):
        x += g * np.sin(2 * np.pi * f * r * t + rng.uniform(0, 6)) * np.exp(-t / d)
    x += 0.35 * bp(rng.standard_normal(n), 2000, 7000) * np.exp(-t / 0.003)
    return norm(x * np.minimum(1, t / 0.0008), amp)


def click(amp, seed):
    """A padlock snapping shut: two hard metal clicks 25 ms apart and a tiny ring."""
    rng = np.random.default_rng(seed)
    n = int(0.18 * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for dt, g in ((0.0, 1.0), (0.025, 0.7)):
        tt = np.clip(t - dt, 0, None)
        on = (t >= dt).astype(float)
        x += g * on * bp(rng.standard_normal(n), 2500, 9000) * np.exp(-tt / 0.0025)
        x += 0.25 * g * on * np.sin(2 * np.pi * 3100 * tt) * np.exp(-tt / 0.03)
    return norm(x, amp)


def paper_slap(amp, seed):
    rng = np.random.default_rng(seed)
    n = int(0.25 * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 500, 4000) * np.exp(-t / 0.03)
    x += 0.5 * bp(rng.standard_normal(n), 150, 900) * np.exp(-t / 0.012)
    return norm(x * np.minimum(1, t / 0.002), amp)


def clack(amp, seed):
    """A round magnet clacking onto steel."""
    rng = np.random.default_rng(seed)
    n = int(0.08 * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 1200, 6000) * np.exp(-t / 0.004) + 0.4 * np.sin(2 * np.pi * 900 * t) * np.exp(
        -t / 0.012)
    return norm(x, amp)


def hum(n, seed=5):
    """The room after the shift: a low ventilation hum (steady, band-limited), with a slow breath."""
    rng = np.random.default_rng(seed)
    t = np.arange(n) / SR
    air = bp(rng.standard_normal(n), 70, 700)
    x = air / (np.abs(air).max() + 1e-9) * (0.85 + 0.15 * np.sin(2 * np.pi * t / (n / SR)))
    x += 0.25 * np.sin(2 * np.pi * 60 * t) + 0.1 * np.sin(2 * np.pi * 120 * t)
    return x


# B-flat major: bass roots a bar each (Bb1, G1, Eb2, F1); chords on the off-beats (MIDI, our own voicings)
BASS = [34, 31, 39, 29]
CHORDS = [[62, 65, 69], [62, 65, 70], [63, 67, 70], [60, 65, 69]]       # Bbmaj7-ish, Gm7, Ebmaj, F
STABS = [4, 10, 14]                                                       # sixteenth offsets
THIN = [[62, 67], [62, 65], [63, 67], [62, 67]]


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
    nbars = max(1, int(round(dur / 2.2)))
    bar = dur / nbars
    e16 = bar / 16
    f0, f1 = hs["tense"]
    t_lesson = hs["lesson"]
    for b in range(nbars):
        tb = b * bar
        tense = f0 - 0.1 <= tb + bar * 0.5 < f1
        up = tb >= t_lesson - 0.3
        if tense:
            put(ms, drone(mf(43 - 12), 1.0, bar * 1.05, 700 + b) * 0.028, tb)
        else:
            put(ms, bass(mf(BASS[b % 4] + 12), 1.0, 100 + b, bar * 1.02, bar / 4) * 0.034, tb)
            for k in (0, 8):
                put(ms, kick(1.0, 400 + 2 * b + k) * 0.030, tb + k * e16)
            for k in range(2, 16, 4):
                put(ms, brush_hat(1.0, 5000 + 16 * b + k, 1.0 if k % 8 == 6 else 0.6) * 0.006, tb + k * e16)
        for off in (STABS if not tense else [4, 12]):
            ch = (THIN if tense else CHORDS)[b % 4]
            put(ms, keys(ch, 1.0, 900 + 10 * b + off) * (0.016 if not up else 0.018), tb + off * e16)
            if up:
                put(ms, keys([n_ + 12 for n_ in ch[1:]], 1.0, 950 + 10 * b + off, 0.6) * 0.006, tb + off * e16)
    for th in hs["subs"]:
        put(ms, sub(0.066, 46.2), th)

    # ------------------------------------------------------------ the small sounds (effects bus)
    rng = np.random.default_rng(187)
    for k, (t0, d, size, wipe) in enumerate(hs["paints"]):
        put(be, brush(0.0045 * min(1.5, 0.45 + size / 900), 1000 + k, d), t0 - 0.02)
    for k, t0 in enumerate(sorted(hs["doors"])):
        put(be, tonk(0.0030 * rng.uniform(0.7, 1.0), 2000 + k), t0 + 0.02)
    for k, t0 in enumerate(hs["locks"]):
        put(be, click(0.0075, 2200 + k), t0)
    for k, t0 in enumerate(hs["notices"]):
        put(be, paper_slap(0.0050, 2300 + k), t0)
        put(be, clack(0.0040, 2350 + k), t0 + 0.05)
        put(be, clack(0.0034, 2380 + k), t0 + 0.11)
    for k, t0 in enumerate(hs["ticks"]):
        put(be, brush(0.0045, 2500 + k, 0.16), t0)
    opens, locks, tags = hs["bank"]
    for k, t0 in enumerate(opens):
        put(be, click(0.0018 * rng.uniform(0.6, 1.0), 2600 + k), t0)
    for k, t0 in enumerate(locks):
        put(be, click(0.0022 * rng.uniform(0.6, 1.0), 2700 + k), t0)
    for k, t0 in enumerate(tags):
        put(be, paper_slap(0.0014, 2800 + k), t0)
    put(be, paper_slap(0.0050, 2900), hs["tag"])
    fx[:N] += hum(N) * 0.0026
    for buf in (be, fx, ms):
        buf[:len(buf) - N] += buf[N:]
    be_, fx_ = be[:N], fx[:N]
    music = lp(ms[:N], 9000.0)
    st_ = reverb(music, 1.4, 0.20)
    st_ += reverb(fx_, 1.0, 0.10, 9)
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
        wet = reverb(be_, 0.7, 0.14, 11)[:, 0]          # a tiled room: a little more reverb than open air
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
