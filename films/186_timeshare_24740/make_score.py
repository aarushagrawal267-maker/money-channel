"""The film's score and its small sounds, synthesised here (nothing to license, no melody from any record): THE
BEACH AT GOLDEN HOUR.

The sea keeps the time: the surf's swash (exactly the Sea item's period in scene.py) breathes under everything, and the
groove runs in whole bars over the film (so it loops), in F major, easy and warm: a round bass (F - D - Bb - C), a
soft pad, a marimba figure of our own that changes every bar and a quiet shaker in sixteenths. On the twist (line 8:
"a bill that comes every year, even if you don't go") and into "getting out?" the bass becomes a held D-minor drone
and the figure thins out; from the lesson (line 12) it opens up an octave. Sub hits on $1,550 and on +$15,500 come
from scene.py's cues. Each stripe of the fee towel rings one marimba note (rising), each series towel one lower note.

On the EFFECTS bus (merged into audio/sfx.wav, so the voice never ducks it away): a finger drawn through sand for each
line of writing, a short gritty rake for the 52 squares and the ticks, a cloth flap for each stripe and towel, paper
envelopes slapping onto the pile, the soft steps of the footprints, and the surf under everything.

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/186_timeshare_24740/make_score.py   -> audio/score.wav (48 kHz stereo, the film's length)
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
def marimba(f, amp, seed, dur=1.1):
    """A marimba-like struck wooden bar: the fundamental, the bar's 4th partial, a soft mallet thump, a short tail."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for r, g, d in ((1.0, 1.0, 0.32), (3.93, 0.28, 0.05), (9.2, 0.05, 0.012)):
        x += g * np.sin(2 * np.pi * f * r * t + rng.uniform(0, 6)) * np.exp(-t / d)
    x += 0.25 * lp(rng.standard_normal(n), 900.0) * np.exp(-t / 0.006)
    env = np.minimum(1, t / 0.0015) * np.minimum(1, (dur - t) / 0.12)
    return norm(lp(x * env, 5500.0), amp)


def shaker(amp, seed, accent=1.0):
    """A soft shaker grain: band-passed noise, short."""
    rng = np.random.default_rng(seed)
    n = int(0.07 * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 3500, 9000) * np.exp(-t / 0.018) * np.minimum(1, t / 0.006)
    return norm(x, amp * accent)


def sand_swish(amp, seed, dur):
    """A finger drawn through dry sand: gritty, low-mid noise with a granular flutter (nothing harsh up top)."""
    rng = np.random.default_rng(seed)
    dur = max(0.14, dur + 0.08)
    n = int(dur * SR)
    t = np.arange(n) / SR
    grain = (rng.random(n) < 0.08) * rng.standard_normal(n)
    x = bp(rng.standard_normal(n), 250, 1800) + 0.6 * bp(grain, 800, 3600)
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.1
    return norm(lp(x * env, 3800.0), amp)


def cloth(amp, seed, dur=0.22):
    """A towel flapped down on the sand: a soft low whump of air and cloth."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = lp(rng.standard_normal(n), 700.0) * (0.6 + 0.4 * np.sin(2 * np.pi * 14 * t))
    x += 0.6 * np.sin(2 * np.pi * 90 * t) * np.exp(-t / 0.05)
    env = np.minimum(1, t / 0.03) * np.exp(-np.clip(t - 0.05, 0, None) / 0.06)
    return norm(x * env, amp)


def paper_slap(amp, seed):
    """An envelope landing on a pile: a papery flap and a soft slap."""
    rng = np.random.default_rng(seed)
    n = int(0.25 * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 500, 4000) * np.exp(-t / 0.03)
    x += 0.5 * bp(rng.standard_normal(n), 150, 900) * np.exp(-t / 0.012)
    return norm(x * np.minimum(1, t / 0.002), amp)


def step(amp, seed):
    """A bare foot in dry sand: a soft low crunch."""
    rng = np.random.default_rng(seed)
    n = int(0.16 * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 180, 1400) * np.exp(-t / 0.04) * np.minimum(1, t / 0.01)
    return norm(x, amp)


def surf(n, period, seed=5):
    """The sea: a wash that swells as each wave runs up (the Sea item's period, so it loops), a steady far roar."""
    rng = np.random.default_rng(seed)
    t = np.arange(n) / SR
    wash = lp(bp(rng.standard_normal(n), 120, 5000), 2600.0)
    roar = bp(rng.standard_normal(n), 60, 500)
    ph = 2 * np.pi * t / period
    swell = 0.25 + 0.75 * np.clip(np.sin(ph + 0.6), 0, 1) ** 1.5              # the run-up, then the hiss back
    back = 0.2 * np.clip(-np.sin(ph + 0.6), 0, 1)
    x = wash / (np.abs(wash).max() + 1e-9) * (swell + back) + 0.6 * roar / (np.abs(roar).max() + 1e-9)
    return x


# F major: bass roots a bar each (F2, D2, Bb1, C2); marimba figures of our own (MIDI, sixteenth offsets)
BASS = [41, 38, 34, 36]
FIGS = [[(72, 0), (69, 3), (77, 6), (76, 10), (72, 12)],         # C5 A4 F5 E5 C5
        [(74, 0), (69, 3), (77, 6), (74, 10), (72, 13)],         # D5 A4 F5 D5 C5
        [(70, 0), (74, 3), (77, 6), (79, 10), (77, 12)],         # Bb4 D5 F5 G5 F5
        [(72, 0), (67, 3), (76, 6), (79, 10), (76, 13)]]         # C5 G4 E5 G5 E5
THIN = [[(74, 0), (69, 8)], [(74, 0), (73, 8)], [(74, 0), (70, 8)], [(74, 0), (69, 8)]]
PADS = [53, 50, 58, 48]
STRIPES = [65, 67, 69, 70, 72, 74, 76, 77, 79, 81]              # F4 up the F-major scale: one note per year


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
    nbars = max(1, int(round(dur / 2.25)))
    bar = dur / nbars
    e16 = bar / 16
    f0, f1 = hs["tense"]
    t_lesson = hs["lesson"]
    for b in range(nbars):
        tb = b * bar
        tense = f0 - 0.1 <= tb + bar * 0.5 < f1
        up = tb >= t_lesson - 0.3
        if tense:
            put(ms, drone(mf(38 - 12 + 12), 1.0, bar * 1.05, 700 + b) * 0.026, tb)
        else:
            put(ms, bass(mf(BASS[b % 4]), 1.0, 100 + b, bar * 1.02, bar / 4) * 0.034, tb)
        put(ms, pad(mf(PADS[b % 4] + 12), 1.0, bar * 1.1, 300 + b) * (0.012 if up else 0.009), tb)
        for note, off in (THIN if tense else FIGS)[b % 4]:
            tn = tb + off * e16
            put(ms, marimba(mf(note), 1.0, 900 + 10 * b + off) * 0.016 * (1.12 if up else 1.0), tn)
            if up:
                put(ms, marimba(mf(note + 12), 1.0, 950 + 10 * b + off) * 0.006, tn + 2 * e16)
        if not tense:
            for k in range(16):
                put(ms, shaker(1.0, 5000 + 16 * b + k, 1.0 if k % 4 == 2 else 0.55) * 0.0045, tb + k * e16)
    for th in hs["subs"]:
        put(ms, sub(0.066, 41.2), th)
    for k, ts in enumerate(hs["stripes"]):              # each year's stripe: one marimba note, rising
        put(ms, marimba(mf(STRIPES[k]), 1.0, 1300 + k, 1.2) * 0.018, ts + 0.02)
    for k, ts in enumerate(hs["bars"]):                 # the five series towels, lower
        put(ms, marimba(mf([53, 55, 57, 58, 60][k]), 1.0, 1400 + k, 1.2) * 0.016, ts + 0.05)

    # ------------------------------------------------------------ the small sounds (effects bus)
    rng = np.random.default_rng(186)
    for k, (t0, d, size, wipe) in enumerate(hs["writes"]):
        put(be, sand_swish(0.0050 * min(1.5, 0.45 + size / 800), 1000 + k, d), t0 - 0.02)
    for k, t0 in enumerate(hs["stripes"]):
        put(be, cloth(0.0060 * (1.3 if k == 0 else 0.8), 2000 + k), t0)
    for k, t0 in enumerate(hs["bars"]):
        put(be, cloth(0.0050, 2100 + k, 0.3), t0)
    for k, t0 in enumerate(hs["envelopes"]):
        put(be, paper_slap(0.0080 * rng.uniform(0.75, 1.0), 2200 + k), t0)
    g0, g1 = hs["grid"]
    for k in range(14):                                  # raking the 52 squares: quick gritty scratches
        put(be, sand_swish(0.0024, 2300 + k, 0.05), g0 + (g1 - g0) * k / 13)
    put(be, sand_swish(0.0045, 2400, 0.25), hs["cross"])
    put(be, sand_swish(0.0045, 2401, 0.18), hs["cross"] + 0.15)
    for k, tt in enumerate(hs["ticks"]):
        put(be, sand_swish(0.0050, 2500 + k, 0.22), tt)
    for k, ts in enumerate(hs["steps"]):
        put(be, step(0.0030 * rng.uniform(0.6, 1.0), 2600 + k), ts)
    for k, tc in enumerate(hs["cards"]):
        put(be, paper_slap(0.0040, 2800 + k), tc)
    fx[:N] += surf(N, hs["period"]) * 0.0048
    for buf in (be, fx, ms):
        buf[:len(buf) - N] += buf[N:]
    be_, fx_ = be[:N], fx[:N]
    music = lp(ms[:N], 9000.0)
    st_ = reverb(music, 1.6, 0.22)
    st_ += reverb(fx_, 1.2, 0.15, 9)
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
        wet = reverb(be_, 0.6, 0.10, 11)[:, 0]          # open air: only a touch of room on the small sounds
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
