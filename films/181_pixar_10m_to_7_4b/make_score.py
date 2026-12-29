"""The film's score and its small sounds, synthesised here (nothing to license, no melody from any record): THE
BLOCK CORNER AT BEDTIME, a playroom floor at night.

A quiet bedtime groove in whole bars over the film (so it loops), in F major: a soft felt-piano bass (F - D - Bb - C,
one long note a bar), a music-box figure of our own (pentatonic eighths that change every bar, opening up an octave
under the lesson), and two little wooden blocks knocked on the off-beats. The blocks rest under "the hardware
struggled" (line 6) and come back for Tin Toy. Sub hits on $7.4 billion, about $10M, 1995, 138 million and 740x come
from scene.py's cues; a small chime rings on the Oscar and as the field of 740 blocks is complete.

On the EFFECTS bus (merged into audio/sfx.wav, so the voice never ducks it away): a waxy crayon scratch for every
word written and every crayon mark, a wooden clack for each block set down, the split of the block (a dry crack and
two halves sliding on the boards), a growing patter of small wooden clicks as the 740 blocks spread out, and the
room's quiet night air under everything.

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/181_pixar_10m_to_7_4b/make_score.py   -> audio/score.wav (48 kHz stereo, the film's length)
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
def musicbox(f, amp, seed, dur=1.6):
    """A music-box tine: a pure tone with a faint inharmonic overtone and a tiny metallic tick."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.75)
    x += 0.22 * np.sin(2 * np.pi * f * 3.01 * t + rng.uniform(0, 6)) * np.exp(-t / 0.22)
    x += 0.08 * np.sin(2 * np.pi * f * 5.43 * t + rng.uniform(0, 6)) * np.exp(-t / 0.08)
    x += 0.15 * bp(rng.standard_normal(n), 3000, 9000) * np.exp(-t / 0.002)
    env = np.minimum(1, t / 0.001) * np.minimum(1, (dur - t) / 0.15)
    return norm(x * env, amp)


def felt(f, amp, seed, dur=2.4):
    """A felt-piano bass note: soft hammer, a few harmonics, a slow fall."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for h, g, d in ((1, 1.0, 1.6), (2, 0.45, 0.9), (3, 0.18, 0.5), (4, 0.08, 0.3)):
        x += g * np.sin(2 * np.pi * f * h * t * (1 + 0.0003 * rng.standard_normal()) + rng.uniform(0, 6)) * np.exp(-t / d)
    env = np.minimum(1, t / 0.012) * np.minimum(1, (dur - t) / 0.3)
    return norm(lp(x * env, 1800.0), amp)


def woodblock(amp, seed, f0=880.0):
    """A small wooden block knocked: two damped body modes and a click."""
    rng = np.random.default_rng(seed)
    n = int(0.18 * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f0 * t) * np.exp(-t / 0.035) + 0.5 * np.sin(2 * np.pi * f0 * 1.57 * t) * np.exp(-t / 0.02)
    x += 0.3 * bp(rng.standard_normal(n), 1500, 6000) * np.exp(-t / 0.003)
    return norm(x * np.minimum(1, t / 0.0005), amp)


def sub(amp, f0=42.0, decay=0.32):
    n = int(1.4 * SR)
    t = np.arange(n) / SR
    f = f0 * (1 + 0.6 * np.exp(-t / 0.05))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / decay)
    return norm(x * np.minimum(1, t / 0.004), amp)


def chime(amp, f0=1396.9):
    """A small chime: a bright bell tone with soft inharmonic partials (F6)."""
    n = int(2.4 * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for k, (r, g, d) in enumerate([(1.0, 1.0, 1.2), (2.76, 0.4, 0.5), (5.4, 0.16, 0.2), (0.5, 0.25, 1.0)]):
        x += g * np.sin(2 * np.pi * f0 * r * t + k) * np.exp(-t / d)
    return norm(lp(x * np.minimum(1, t / 0.001), 10000.0), amp)


def crayon(amp, seed, dur):
    """Wax crayon on wood: a soft papery scratch, pulsing with the strokes, with a little grain."""
    rng = np.random.default_rng(seed)
    dur = max(0.16, dur + 0.1)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 1800, 7500)
    rate = rng.uniform(6.0, 9.0)
    strokes = 0.35 + 0.65 * np.abs(np.sin(2 * np.pi * rate * t + rng.uniform(0, 3))) ** 1.5
    grain = (rng.random(n) < 0.003) * rng.standard_normal(n)
    x = x * strokes + bp(grain, 1500, 6000) * 2.0
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 0.6
    return norm(x * env, amp)


def clack(amp, seed, size=1.0):
    """A maple block set down on pine boards: a low knock (bigger block, lower) and the block's own ring."""
    rng = np.random.default_rng(seed)
    n = int(0.35 * SR)
    t = np.arange(n) / SR
    f1 = 520.0 / size ** 0.25
    x = np.sin(2 * np.pi * f1 * t) * np.exp(-t / 0.03) + 0.6 * np.sin(2 * np.pi * f1 * 2.31 * t) * np.exp(-t / 0.018)
    x += 0.8 * np.sin(2 * np.pi * 110 * t) * np.exp(-t / 0.05) * min(1.0, size)
    x += 0.4 * bp(rng.standard_normal(n), 800, 5000) * np.exp(-t / 0.004)
    return norm(x * np.minimum(1, t / 0.0005), amp)


def crack(amp, seed):
    rng = np.random.default_rng(seed)
    n = int(0.12 * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 900, 7000) * np.exp(-t / 0.012)
    x += 0.6 * np.sin(2 * np.pi * 300 * t) * np.exp(-t / 0.02)
    return norm(x, amp)


def slide(amp, seed, dur=0.45):
    """Wood sliding on wood: a dry rumble that fades."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 250, 1800)
    env = np.minimum(1, t / 0.03) * np.exp(-t / (dur * 0.45))
    return norm(x * env, amp)


def air(n, seed=5):
    """The playroom at night: a very low hush with a slow swell (whole cycles, so it loops)."""
    rng = np.random.default_rng(seed)
    t = np.arange(n) / SR
    T = n / SR
    k = max(1, round(T / 10.0))
    swell = 0.85 + 0.15 * np.sin(2 * np.pi * k * t / T)
    x = bp(rng.standard_normal(n), 70, 500)
    x = x / (np.abs(x).max() + 1e-9) * swell
    h = bp(rng.standard_normal(n), 2000, 5000)
    return x + 0.04 * h / (np.abs(h).max() + 1e-9)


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


# F major: bass roots a bar each (F2, D2, Bb1, C2), music-box figures of our own (MIDI, eighth offsets)
BASS = [41, 38, 34, 36]
FIGS = [[(72, 0), (77, 2), (79, 3), (81, 5)],          # C5 F5 G5 A5
        [(74, 0), (77, 3), (81, 4), (79, 6)],          # D5 F5 A5 G5
        [(70, 0), (74, 2), (77, 4), (74, 6)],          # Bb4 D5 F5 D5
        [(72, 0), (76, 2), (79, 4), (84, 6)]]          # C5 E5 G5 C6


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
    t_l11 = hs["sections"][3]
    rest0, rest1 = W(6, "hardware") - 0.2, W(6, "short") - 0.1
    for b in range(nbars):
        tb = b * bar
        lesson = tb >= t_l11 - 0.2
        put(ms, felt(mf(BASS[b % 4]), 1.0, 100 + b, dur=bar * 1.1) * 0.040, tb)
        for e in (2, 6):                                # wooden blocks on the off-beats
            te = tb + e * e8
            if not (rest0 <= te < rest1):
                put(ms, woodblock(1.0, 500 + 8 * b + e, 880.0 if e == 2 else 1180.0) * 0.010, te)
        open_ = 1.3 if lesson else 1.0
        for note, off in FIGS[b % 4]:
            put(ms, musicbox(mf(note), 1.0, 900 + 10 * b + off) * 0.017 * open_, tb + off * e8)
            if lesson:
                put(ms, musicbox(mf(note + 12), 1.0, 950 + 10 * b + off) * 0.008, tb + off * e8 + e8)
    for th in hs["subs"]:
        put(ms, sub(0.07, 41.0), th)
    for tc in hs["chime"]:
        put(ms, chime(0.022), tc)

    # ------------------------------------------------------------ the small sounds (effects bus)
    rng = np.random.default_rng(181)
    for k, (t0, d, size) in enumerate(hs["writes"]):    # crayon writing: louder for bigger words
        put(be, crayon(0.0040 * min(1.6, 0.6 + size / 700), 1000 + k, d), t0)
    for k, (t0, d, tb_, kind) in enumerate(hs["marks"]):
        if tb_ is not None and t0 >= tb_:
            continue
        put(be, crayon(0.0045, 2000 + k, d), t0)
    for k, (td, s) in enumerate(hs["drops"]):
        put(be, clack(0.020 * min(1.2, 0.5 + s / 1500), 3000 + k, s / 1000), td + 0.12)
    ts = hs["split"]
    put(be, crack(0.012, 3500), ts)
    put(be, slide(0.008, 3501), ts + 0.02)
    put(be, slide(0.007, 3502), ts + 0.06)
    for tp in hs["pulse"]:
        put(be, clack(0.006, 3600, 0.6), tp + 0.05)
    f0, f1 = hs["field"]                                 # 740 blocks set down as the field spreads: a growing patter
    nt = 160
    for k in range(nt):
        u = (k / nt) ** 0.6
        put(be, woodblock(0.0026 * rng.uniform(0.5, 1.0), 5000 + k, rng.uniform(1300, 2200)),
            f0 + (f1 - f0) * u + rng.uniform(-0.02, 0.02))
    fx[:N] += air(N) * 0.0030
    for buf in (be, fx, ms):
        buf[:len(buf) - N] += buf[N:]
    be_, fx_ = be[:N], fx[:N]
    music = lp(ms[:N], 9000.0)
    st_ = reverb(music, 1.8, 0.26)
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
        wet = reverb(be_, 0.5, 0.12, 11)[:, 0]          # a little of the room on the small sounds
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
