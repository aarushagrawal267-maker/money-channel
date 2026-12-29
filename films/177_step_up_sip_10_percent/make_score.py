"""The film's score and its air, synthesised here (nothing to license, no melody from any record): THE STEPWELL AT
SUNRISE.

A tanpura drone on D (Pa, Sa, Sa, low Sa, in whole cycles over the film so it loops), a low bowed pad on D and A that
opens up under the payoff (lines 9-10) and settles for the lesson. Struck-string plucks (santoor-like) sonify the true
scale: on line 4 the 20 treads of the flat SIP light up on ONE repeated note; from line 6 each step that rises plays
a note 10% higher in pitch than the one before (D4 x 1.1^k: the last, year 20, is 6.12 x the first), exactly like the
SIP. On the EFFECTS bus (the voice never ducks it away): a stone clack for every block laid on the two pillars (a soft
metallic tick on the gilded ones), a grind for steps 2 and 3, the morning air in the well and a few water drips
echoing off the stone. Sub hits on Rs 98.9 lakh and Rs 1.97 crore come from scene.py's own cues.

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/177_step_up_sip_10_percent/make_score.py   -> audio/score.wav (48 kHz stereo, the film's length)
                                                               + the stone sounds merged into audio/sfx.wav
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
def tanpura(f, amp, seed, dur=3.6):
    """A plucked drone string with jawari: rich harmonics whose upper partials bloom just after the pluck."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for h in range(1, 22):
        bloom = (1 - np.exp(-t / (0.05 + 0.012 * h))) if h > 3 else 1.0
        a = h ** -0.9 * bloom * np.exp(-t / (2.6 / (1 + 0.06 * h)))
        x += a * np.sin(2 * np.pi * f * h * (1 + 0.0004 * rng.standard_normal()) * t + rng.uniform(0, 6.3))
    env = np.minimum(1, t / 0.012) * np.minimum(1, (dur - t) / 0.4)
    return norm(lp(x * env, 3600.0), amp)


def pluck(f, amp, seed, dur=1.6):
    """A struck string (santoor-like): a bright hammer tick, a pure tone and two slightly sharp partials."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.55)
    x += 0.45 * np.sin(2 * np.pi * 2.003 * f * t + rng.uniform(0, 6)) * np.exp(-t / 0.28)
    x += 0.20 * np.sin(2 * np.pi * 3.008 * f * t + rng.uniform(0, 6)) * np.exp(-t / 0.12)
    tick = bp(rng.standard_normal(n), 2500, 7000) * np.exp(-t / 0.004) * 0.25
    env = np.minimum(1, t / 0.002) * np.minimum(1, (dur - t) / 0.2)
    return norm(lp((x + tick) * env, 7000.0), amp)


def pad(freqs, dur, amp, bright=900.0, seed=0):
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for f in freqs:
        for d in (-0.13, 0.0, 0.11):
            x += np.sin(2 * np.pi * f * (1 + d / 100) * t + rng.uniform(0, 6.3))
            x += 0.3 * np.sin(2 * np.pi * 2 * f * (1 + d / 100) * t + rng.uniform(0, 6.3))
    env = np.minimum(1, t / 1.2) * np.minimum(1, (dur - t) / 1.4)
    return norm(lp(x * env, bright), amp)


def sub(amp, f0=42.0, decay=0.32):
    n = int(1.4 * SR)
    t = np.arange(n) / SR
    f = f0 * (1 + 0.6 * np.exp(-t / 0.05))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / decay)
    return norm(x * np.minimum(1, t / 0.004), amp)


def clack(amp, seed, gold=False):
    """Stone set down on stone: a short knock (a damped low thump and a gritty burst), a metallic tick if gilded."""
    rng = np.random.default_rng(seed)
    n = int(0.18 * SR)
    t = np.arange(n) / SR
    f0 = rng.uniform(380, 620)
    x = np.sin(2 * np.pi * f0 * t) * np.exp(-t / 0.018)
    x += 0.8 * bp(rng.standard_normal(n), 900, 5200) * np.exp(-t / 0.010)
    if gold:
        fg = rng.uniform(3200, 4200)
        x += 0.35 * np.sin(2 * np.pi * fg * t) * np.exp(-t / 0.05)
    return norm(x, amp)


def grind(amp, seed, dur):
    """A stone block sliding up against its neighbour."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 140, 1800)
    x *= 0.6 + 0.4 * np.abs(np.sin(2 * np.pi * 9 * t + rng.uniform(0, 6)))
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 0.7
    return norm(x * env, amp)


def drip(amp, seed):
    rng = np.random.default_rng(seed)
    n = int(0.25 * SR)
    t = np.arange(n) / SR
    f = rng.uniform(900, 1300) * (1 + 1.2 * np.exp(-t / 0.012))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.035)
    return norm(x * np.minimum(1, t / 0.001), amp)


def air(n, seed=5):
    """Morning air moving over the well (whole cycles over the film, so it loops)."""
    rng = np.random.default_rng(seed)
    t = np.arange(n) / SR
    T = n / SR
    k = max(1, round(T / 9.0))
    swell = 0.80 + 0.20 * np.sin(2 * np.pi * k * t / T) + 0.06 * np.sin(2 * np.pi * 3 * k * t / T + 1.0)
    x = bp(rng.standard_normal(n), 120, 1500)
    x = x / (np.abs(x).max() + 1e-9) * swell
    hiss = bp(rng.standard_normal(n), 2500, 7000)
    return x + 0.05 * hiss / (np.abs(hiss).max() + 1e-9)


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


def main():
    doc = engine.Doc(HERE)
    spec = importlib.util.spec_from_file_location("scene", HERE / "scene.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    film = m.build_film(doc)
    T = m.Timing(doc)
    L, E = T.L, T.E
    hs = film._sound
    dur = doc.duration
    N = int(round(dur * SR))
    pad_ = int(6 * SR)
    ms, fx, be = (np.zeros(N + pad_) for _ in range(3))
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

    # the tanpura: Pa, Sa, Sa, low Sa; whole cycles over the film
    ncyc = max(4, int(round(dur / 2.0)))
    cyc = dur / ncyc
    notes = [mf(57), mf(62), mf(62), mf(50)]               # A3, D4, D4, D3
    tp = [tanpura(f, 1.0, 10 + i) for i, f in enumerate(notes)]
    for c_ in range(ncyc):
        for q in range(4):
            te = c_ * cyc + q * cyc / 4
            put(ms, tp[q] * (0.010 if near_start(te) else 0.014), te)
    # the pad: D + A low, opening under the payoff, settled for the lesson; light at the loop
    t_l3, t_l6, t_l10, t_l11 = hs["sections"]
    put(ms, pad([mf(38), mf(45), mf(50)], t_l6 + 1.0, 0.020, 600.0, 1), -0.6)
    put(ms, pad([mf(38), mf(45), mf(50), mf(54)], t_l10 - t_l6 + 1.6, 0.026, 900.0, 2), t_l6 - 0.4)
    put(ms, pad([mf(43), mf(50), mf(55), mf(59)], t_l11 - t_l10 + 1.4, 0.030, 1300.0, 3), t_l10 - 0.4)
    put(ms, pad([mf(38), mf(45), mf(50), mf(57)], dur - t_l11 + 0.2, 0.022, 800.0, 4), t_l11 - 0.3)
    # the stair, sonified: the flat SIP's treads on one note; the step-up's steps 10% higher each
    st = hs["stair"]
    f0 = mf(62)
    if st.glow:
        n_ = st.n()
        for k in range(n_):
            tg = st.glow[0] + (st.glow[1] - st.glow[0]) * k / max(1, n_ - 1)
            put(ms, pluck(f0, 1.0, 100 + k) * (0.010 if near_start(tg) else 0.016), tg + 0.02)
    for k, (t0_, d_) in enumerate(st.rises):
        if t0_ <= 0:
            continue
        g = 0.020 if k < 3 else 0.014 * (1 - 0.35 * k / st.n())
        put(ms, pluck(f0 * st.f[k], 1.0, 200 + k) * g, t0_ + d_ * 0.6)
        if k < 3:
            put(be, grind(0.016, 300 + k, d_ + 0.05), t0_)
    # the pillars: a clack per block, at the moment it lands
    rng = np.random.default_rng(177)
    for j, pl in enumerate(hs["pillars"]):
        ts = np.arange(0, dur, 1 / 400.0)
        us = np.array([pl.units(t) for t in ts])
        for (u0, u1, x0, x1, y0, y1) in pl.blocks:
            land = min(u1, pl.n_tot) - 1e-6
            idx = np.searchsorted(us, land)
            if idx >= len(ts):
                continue
            gold = u0 >= pl.n_in - 1e-9
            g = (0.0055 if gold else 0.008) * rng.uniform(0.6, 1.1)
            put(be, clack(g, 1000 * j + int(u0 * 7), gold), ts[idx])
    # hits
    for th in hs["subs"]:
        put(ms, sub(0.07, 41.0), th)
    # water drips in the well (on the floor scenes), the air all film long (wraps)
    for k_, td in enumerate((L(4) + 1.3, L(5) + 1.6, L(7) + 0.9, L(8) + 1.9, L(10) + 1.2)):
        put(fx, drip(0.010, 50 + k_), td)
    fx[:N] += air(N) * 0.0045
    for buf in (be, fx, ms):
        buf[:len(buf) - N] += buf[N:]
    be_, fx_ = be[:N], fx[:N]
    music = lp(ms[:N], 9000.0)
    st_ = reverb(music, 2.4, 0.28)
    st_ += reverb(fx_, 2.2, 0.45, 9)
    st_ *= 0.5 / max(np.abs(st_).max(), 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st_, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    # merge the stone sounds into the effects track: build_sfx.py writes sfx.wav (24-bit PCM); keep its own copy as
    # sfx_base.wav so that running this script twice never adds them twice
    sfx, base = HERE / "audio" / "sfx.wav", HERE / "audio" / "sfx_base.wav"
    if sfx.exists() and (not base.exists() or sfx.stat().st_mtime > base.stat().st_mtime + 1.0):
        base.write_bytes(sfx.read_bytes())
    if base.exists():
        x, ch, sr_, sw = read_wav(base)                  # build_sfx.py writes 24-bit PCM: read it as such
        assert sr_ == SR, sr_
        wet = reverb(be_, 0.9, 0.18, 11)[:, 0]          # a little of the well's echo on the stone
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
    print("score:", out, f"{dur:.2f} s, {ncyc} tanpura cycles of {cyc:.3f} s; stone sounds -> sfx.wav (peak "
          f"{np.abs(be_).max():.3f})")


if __name__ == "__main__":
    main()
