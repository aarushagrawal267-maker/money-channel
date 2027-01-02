"""The film's score and its small sounds, synthesised here (nothing to license, no melody from any record): THE
ASSAY BENCH AT DAWN, a refinery assay lab's soapstone bench in the first light, the muffle furnace breathing.

A calm news pulse in whole bars (so it loops), in D minor: a soft round bass (D - Bb - F - C), a cool pad, a low soft
kick on beats one and three, a lab timer's faint tick on the eighths, and a figure of our own on a struck-steel tone
(a bar of steel rung softly) that changes every bar. On "often called a safe haven, it still fell" (line 3) the
bass becomes a held drone and the figure thins out; from "for buyers" (line 9) it opens an octave. A sub hit lands
on the saw cut (from scene.py's cue).

On the EFFECTS bus (merged into audio/sfx.wav, so the voice never ducks it away): a chisel's soft gritty stroke for
each line cut into the stone, a small steel tap for each figure as it lands, the saw's rasp through the bar and its
clink, the iron weight's thud, a warm shimmer as the crucible fills, and the furnace breathing under everything.

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/192_news_gold_worst_year/make_score.py   -> audio/score.wav (48 kHz stereo, the film's length)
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
def steel(f, amp, seed, dur=1.6):
    """A bar of steel rung softly: a warm fundamental, inharmonic upper partials that die fast, a long tail."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for r, g, d in ((1.0, 1.0, 0.7), (2.76, 0.22, 0.18), (5.40, 0.08, 0.06), (0.5, 0.12, 0.5)):
        x += g * np.sin(2 * np.pi * f * r * t + rng.uniform(0, 6)) * np.exp(-t / d)
    env = np.minimum(1, t / 0.003) * np.minimum(1, (dur - t) / 0.2)
    return norm(lp(x * env, 5000.0), amp)


def kick(amp, seed):
    n = int(0.35 * SR)
    t = np.arange(n) / SR
    f = 52 * (1 + 1.2 * np.exp(-t / 0.03))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.12)
    return norm(x * np.minimum(1, t / 0.002), amp)


def timer_tick(amp, seed):
    rng = np.random.default_rng(seed)
    n = int(0.05 * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * 3200 * t) * np.exp(-t / 0.004) + 0.3 * bp(rng.standard_normal(n), 2000, 6000) * np.exp(-t / 0.002)
    return norm(x, amp)


def chisel(amp, seed, dur):
    """A letter cut into soapstone: a soft gritty stroke, low and short."""
    rng = np.random.default_rng(seed)
    dur = max(0.10, min(0.35, dur + 0.04))
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 500, 2600) * (0.6 + 0.4 * (rng.random(n) > 0.7))
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.5
    return norm(lp(x * env, 3500.0), amp)


def tap(amp, seed, f0):
    """A figure landing: a small steel tap with a short ring."""
    rng = np.random.default_rng(seed)
    n = int(0.5 * SR)
    t = np.arange(n) / SR
    x = sum(g * np.sin(2 * np.pi * f0 * r * t + rng.uniform(0, 6)) * np.exp(-t / d)
            for r, g, d in ((1.0, 1.0, 0.09), (2.76, 0.35, 0.04), (5.4, 0.1, 0.02)))
    x += 0.25 * bp(rng.standard_normal(n), 800, 4000) * np.exp(-t / 0.003)
    return norm(lp(x * np.minimum(1, t / 0.0006), 7000.0), amp)


def rasp(amp, seed, dur):
    """A hacksaw through soft gold: strokes of band noise, about five a second."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 1400, 6000) * (0.35 + 0.65 * np.abs(np.sin(2 * np.pi * 2.6 * t)) ** 2)
    env = np.minimum(1, t / 0.03) * np.clip((dur - t) / 0.04, 0, 1)
    return norm(lp(x * env, 7000.0), amp)


def clink(amp, seed):
    rng = np.random.default_rng(seed)
    n = int(0.8 * SR)
    t = np.arange(n) / SR
    x = sum(g * np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) * np.exp(-t / d)
            for f, g, d in ((2100, 1.0, 0.18), (3420, 0.5, 0.12), (5230, 0.25, 0.06), (880, 0.3, 0.1)))
    return norm(lp(x * np.minimum(1, t / 0.0005), 8000.0), amp)


def warm_shimmer(amp, seed, dur):
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for k in range(5):
        f = 700 * 2 ** (k / 4) * (1 + 0.15 * t / dur)
        x += np.sin(2 * np.pi * np.cumsum(f) / SR + rng.uniform(0, 6)) * (0.6 + 0.4 * np.sin(2 * np.pi * (2 + k) * t))
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.5
    return norm(lp(x * env, 5000.0), amp)


def furnace_air(n, seed=5):
    """The muffle furnace breathing: a low roar with slow swells (whole cycles, so it loops) and a faint crackle."""
    rng = np.random.default_rng(seed)
    t = np.arange(n) / SR
    T = n / SR
    k = max(1, round(T / 7.0))
    swell = 0.7 + 0.3 * np.sin(2 * np.pi * k * t / T) * np.sin(2 * np.pi * 3 * k * t / T + 0.7)
    x = bp(rng.standard_normal(n), 40, 300)
    x = x / (np.abs(x).max() + 1e-9) * swell
    cr = (rng.random(n) > 0.9996) * rng.uniform(0.2, 1.0, n)
    cr = bp(cr, 1500, 6000)
    return x + 0.5 * cr / (np.abs(cr).max() + 1e-9) * 0.2


# D minor: bass roots a bar each (D2, Bb1, F2, C2); steel figures of our own (MIDI, eighth offsets)
BASS = [50, 46, 53, 48]
FIGS = [[(62, 0), (65, 2), (69, 4), (67, 6)],           # D4 F4 A4 G4
        [(62, 0), (65, 3), (70, 4), (69, 6)],           # D4 F4 Bb4 A4
        [(60, 0), (65, 2), (69, 4), (72, 6)],           # C4 F4 A4 C5
        [(60, 0), (64, 3), (67, 4), (64, 6)]]           # C4 E4 G4 E4
THIN = [[(62, 0), (65, 4)], [(62, 0), (61, 4)], [(60, 0), (65, 4)], [(60, 0), (64, 4)]]
PADS = [62, 58, 65, 60]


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
        if i < 0:
            put(buf, sig[: -i], dur + t0)
            sig, i = sig[-i:], 0
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    nbars = max(1, int(round(dur / 2.4)))
    bar = dur / nbars
    e8 = bar / 8
    f0, f1 = hs["tense"]
    t_up = hs["lesson"]
    for b in range(nbars):
        tb = b * bar
        tense = f0 - 0.1 <= tb + bar * 0.5 < f1 + 0.3
        up = tb >= t_up - 0.3
        if tense:
            put(ms, drone(mf(BASS[b % 4] - 12), 1.0, bar * 1.05, 700 + b) * 0.026, tb)
        else:
            put(ms, bass(mf(BASS[b % 4] - 12), 1.0, 100 + b, bar * 1.02, e8) * 0.034, tb)
            for q in (0, 4):
                put(ms, kick(1.0, 400 + b) * 0.030, tb + q * e8)
        put(ms, pad(mf(PADS[b % 4]), 1.0, bar * 1.1, 300 + b) * (0.013 if up else 0.010), tb)
        for k in range(8):
            put(ms, timer_tick(1.0, 600 + 8 * b + k) * (0.0030 if k % 2 == 0 else 0.0018), tb + k * e8)
        for note, off in (THIN if tense else FIGS)[b % 4]:
            tn = tb + off * e8
            put(ms, steel(mf(note), 1.0, 900 + 10 * b + off) * 0.016 * (1.15 if up else 1.0), tn)
            if up:
                put(ms, steel(mf(note + 12), 1.0, 950 + 10 * b + off) * 0.006, tn + e8)
    tm, tc = hs["cut"]
    put(ms, sub(0.060, 41.2), tc)

    rng = np.random.default_rng(192)
    for k, (t0, d, size, wipe) in enumerate(hs["scrapes"]):
        put(be, chisel(0.0040 * min(1.5, 0.45 + size / 800), 1000 + k, d), t0 - 0.02)
    for k, t0 in enumerate(hs["lands"]):
        put(be, tap(0.0060 * rng.uniform(0.8, 1.0), 2000 + k, 1400 + 200 * (k % 3)), t0)
    put(be, rasp(0.0065, 2800, max(0.2, tc - tm)), tm)
    put(be, clink(0.0070, 2810), tc + 0.01)
    put(be, sub(0.0300, 46.0, 0.2), hs["weight"])
    put(be, warm_shimmer(0.0040, 2900, 1.2), hs["fill"])
    fx[:N] += furnace_air(N) * 0.0036
    for buf in (be, fx, ms):
        buf[:len(buf) - N] += buf[N:]
    be_, fx_ = be[:N], fx[:N]
    music = lp(ms[:N], 9000.0)
    st_ = reverb(music, 1.7, 0.24)
    st_ += reverb(fx_, 1.2, 0.2, 9)
    st_ *= 0.5 / max(np.abs(st_).max(), 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st_, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    sfx, base = HERE / "audio" / "sfx.wav", HERE / "audio" / "sfx_base.wav"
    if sfx.exists() and (not base.exists() or sfx.stat().st_mtime > base.stat().st_mtime + 1.0):
        base.write_bytes(sfx.read_bytes())
    if base.exists():
        x, ch, sr_, sw = read_wav(base)
        assert sr_ == SR, sr_
        wet = reverb(be_, 0.8, 0.16, 11)[:, 0]
        ber = np.zeros((len(x), ch))
        k_ = min(len(x), len(wet))
        ber[:k_] = wet[:k_, None]
        y = np.clip(x + ber, -1, 1)
        v = np.round(y * (2 ** 23 - 1)).astype("<i4").reshape(-1)
        b3 = v.view(np.uint8).reshape(-1, 4)[:, :3]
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
