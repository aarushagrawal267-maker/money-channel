"""The film's score and its small sounds, synthesised here (nothing to license, no melody from any record): THE OPEN
WALLET, a desk under a lamp late at night.

A quiet late-night trio in whole bars over the film (so it loops): a walking upright bass, soft electric-piano
chords (a ii-V-I-VI turnaround in C: Dm9, G13, Cmaj9, A7b9, four times) and brushes on a snare. The brushes drop
out for the 'why' (line 9) and come back for the fine print; the piano opens up a little under the lesson. Sub hits
on $29, $61 and 2.1x come from scene.py's own cues.

On the EFFECTS bus (merged into audio/sfx.wav, so the voice never ducks it away): a paper flick for every $1 note
dealt onto the leather (29, then 61), a thermal-printer burr for every receipt line, a needle pull for every
red-thread stitch, the card reader's tap and beep, a pen on the limit label, and the room's low air.

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/178_card_vs_cash_spending/make_score.py   -> audio/score.wav (48 kHz stereo, the film's length)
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
def bass(f, amp, seed, dur=0.62):
    """A plucked upright bass note: a round fundamental, a woody second partial, a finger thump."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.42)
    x += 0.35 * np.sin(2 * np.pi * 2.0 * f * t + rng.uniform(0, 6)) * np.exp(-t / 0.16)
    x += 0.12 * np.sin(2 * np.pi * 3.0 * f * t + rng.uniform(0, 6)) * np.exp(-t / 0.07)
    th = lp(rng.standard_normal(n), 900) * np.exp(-t / 0.012) * 0.5
    env = np.minimum(1, t / 0.006) * np.minimum(1, (dur - t) / 0.08)
    return norm(lp((x + th) * env, 1800.0), amp)


def epiano(freqs, amp, seed, dur=1.8):
    """A soft electric piano chord: a bell-like tine over each note, a slow tremolo."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for f in freqs:
        d = rng.uniform(-0.002, 0.002)
        x += np.sin(2 * np.pi * f * (1 + d) * t + rng.uniform(0, 6)) * np.exp(-t / 1.1)
        x += 0.22 * np.sin(2 * np.pi * 2 * f * t + rng.uniform(0, 6)) * np.exp(-t / 0.35)
        x += 0.10 * np.sin(2 * np.pi * 7.1 * f * t + rng.uniform(0, 6)) * np.exp(-t / 0.05)
    trem = 1 + 0.12 * np.sin(2 * np.pi * 4.6 * t + rng.uniform(0, 6))
    env = np.minimum(1, t / 0.004) * np.minimum(1, (dur - t) / 0.3)
    return norm(lp(x * trem * env, 4200.0), amp)


def brush(amp, seed, dur=0.45, sweep=False):
    """A brush on a snare: a tap (short, bright) or a sweep (a longer swish)."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 2200, 9000)
    if sweep:
        env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.5
    else:
        env = np.minimum(1, t / 0.002) * np.exp(-t / 0.06)
    return norm(x * env, amp)


def sub(amp, f0=42.0, decay=0.32):
    n = int(1.4 * SR)
    t = np.arange(n) / SR
    f = f0 * (1 + 0.6 * np.exp(-t / 0.05))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / decay)
    return norm(x * np.minimum(1, t / 0.004), amp)


def flick(amp, seed):
    """A crisp note set down on leather: a papery snap and a short slap."""
    rng = np.random.default_rng(seed)
    n = int(0.09 * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 1800, 9000) * np.exp(-t / 0.010)
    x += 0.6 * bp(rng.standard_normal(n), 300, 1500) * np.exp(-t / 0.018)
    return norm(x * np.minimum(1, t / 0.0008), amp)


def printer(amp, seed, dur=0.16):
    """A thermal printer feeding one line: a buzzing burr (stepper) with a paper hiss."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    step = (np.sin(2 * np.pi * 180 * t) > 0.2).astype(float)
    x = bp(rng.standard_normal(n), 900, 4500) * (0.35 + 0.65 * step)
    x += 0.4 * np.sin(2 * np.pi * 360 * t)
    env = np.minimum(1, t / 0.01) * np.minimum(1, (dur - t) / 0.02)
    return norm(x * env, amp)


def needle(amp, seed):
    """A needle through leather and the thread pulled tight: a dry tick and a short zip."""
    rng = np.random.default_rng(seed)
    n = int(0.12 * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 2500, 8000) * np.exp(-t / 0.004)
    z = bp(rng.standard_normal(n), 900, 3500) * np.exp(-((t - 0.05) / 0.025) ** 2)
    return norm(x + 0.5 * z, amp)


def beep(amp):
    """A card reader: a soft click, then a short clean two-tone beep."""
    n = int(0.36 * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    tb = t - 0.05
    on = (tb > 0) & (tb < 0.22)
    f = np.where(tb < 0.11, 1760.0, 2350.0)
    x += on * np.sin(2 * np.pi * f * t) * 0.6
    x[: int(0.01 * SR)] += np.random.default_rng(3).standard_normal(int(0.01 * SR)) * np.exp(
        -np.arange(int(0.01 * SR)) / (0.002 * SR))
    env = np.minimum(1, np.maximum(tb, 0) / 0.005) * 0.9 + 0.1
    return norm(lp(x * env, 6000.0), amp)


def scratch(amp, seed, dur):
    """A ballpoint on a paper label: scratchy, in short strokes."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 1500, 7000)
    strokes = 0.5 + 0.5 * np.sin(2 * np.pi * 7.5 * t + rng.uniform(0, 6)) ** 2
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 0.5
    return norm(x * strokes * env, amp)


def air(n, seed=5):
    """The room at night: low air and the lamp's faint hum (whole cycles over the film, so it loops)."""
    rng = np.random.default_rng(seed)
    t = np.arange(n) / SR
    T = n / SR
    k = max(1, round(T / 9.0))
    swell = 0.85 + 0.15 * np.sin(2 * np.pi * k * t / T)
    x = bp(rng.standard_normal(n), 80, 700)
    x = x / (np.abs(x).max() + 1e-9) * swell
    hum = np.sin(2 * np.pi * round(60 * T) / T * t) * 0.04
    return x + hum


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


# the turnaround: (bass root, piano voicing) per bar
CHORDS = [(38, [53, 57, 60, 64]),          # Dm9: D | F A C E
          (43, [53, 59, 64, 69]),          # G13: G | F B E A
          (36, [52, 55, 59, 62]),          # Cmaj9: C | E G B D
          (45, [55, 58, 61, 64])]          # A7b9: A | G Bb C# E
WALK = [[38, 41, 45, 44], [43, 47, 50, 37], [36, 40, 43, 46], [45, 49, 40, 37]]   # D F A G# | G B D C# | ...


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

    # ------------------------------------------------------------ the trio, in whole bars over the film
    nbars = max(8, int(round(dur / 2.4)))
    bar = dur / nbars
    beat = bar / 4
    t_l3, t_l6, t_l9, t_l12 = hs["sections"]
    t_l11 = L(11)
    for b in range(nbars):
        tb = b * bar
        root, voicing = CHORDS[b % 4]
        walk = WALK[b % 4]
        lesson = tb >= t_l12 - 0.2
        for q in range(4):
            put(ms, bass(mf(walk[q]), 1.0, 100 * b + q) * (0.060 if q == 0 else 0.048), tb + q * beat)
        open_ = 1.25 if lesson else 1.0
        put(ms, epiano([mf(v) for v in voicing], 1.0, 300 + b, dur=bar * 0.95) * 0.034 * open_, tb + 0.01)
        put(ms, epiano([mf(v) for v in voicing[1:]], 1.0, 400 + b, dur=0.5) * 0.016 * open_, tb + 1.5 * beat)
        why = t_l9 - 0.1 <= tb < t_l11 - 0.3            # the brushes rest for the 'why'
        if not why:
            put(ms, brush(1.0, 500 + b, dur=beat * 1.8, sweep=True) * 0.010, tb)
            put(ms, brush(1.0, 520 + b, dur=beat * 1.8, sweep=True) * 0.009, tb + 2 * beat)
            for q in (1, 3):
                put(ms, brush(1.0, 540 + 4 * b + q) * 0.016, tb + q * beat)
    for th in hs["subs"]:
        put(ms, sub(0.07, 41.0), th)

    # ------------------------------------------------------------ the small sounds (effects bus)
    rng = np.random.default_rng(178)
    for j, g in enumerate(hs["grids"]):                 # a paper flick for every note, as it lands
        for i in range(g.n):
            put(be, flick(0.010 * rng.uniform(0.7, 1.1), 1000 * j + i), g.land(i))
    for k, tp in enumerate(hs["prints"]):               # a printer burr per receipt line
        put(be, printer(0.009, 2000 + k), tp - 0.02)
    for k, (t0, d, tb_) in enumerate(hs["stitches"]):   # needle pulls along each red-thread mark
        n_ = max(2, int(d / 0.07))
        for s in range(n_):
            ts = t0 + d * s / n_
            if tb_ is not None and ts >= tb_:
                break
            put(be, needle(0.006 * rng.uniform(0.7, 1.1), 3000 + 50 * k + s), ts)
    put(be, beep(0.012), hs["tap"])
    tpen, dpen = hs["pen"]
    put(be, scratch(0.006, 4000, dpen), tpen)
    fx[:N] += air(N) * 0.004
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
        wet = reverb(be_, 0.5, 0.12, 11)[:, 0]          # a little of the room on the desk sounds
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
          f"(peak {np.abs(be_).max():.3f})")


if __name__ == "__main__":
    main()
