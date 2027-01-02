"""The film's score and its small sounds, synthesised here (nothing to license, no melody from any record): THE
TAPE-DRAWING WALL AFTER HOURS, a car-design studio at night, the ventilation humming, tape coming off the roll.

A calm, confident pulse in whole bars (so it loops), in A minor: a round bass (A - F - C - G), a warm pad, a soft kick
on beats one and three, a dry shaker on the off-beats, and a figure of our own on a felt-hammer tone (a muted
piano-like pluck) that changes every bar. From the cyber attack (line 7) to the end of the latest quarter (line 9)
the bass becomes a held low drone, the kick stops and the figure thins to two notes; from the lesson (line 10) it
opens an octave. A soft sub lands when FY26's sliver is ringed, and another when the price tags are struck.

On the EFFECTS bus (merged into audio/sfx.wav, so the voice never ducks it away): crepe tape peeling off the roll for
every tape laid (letters and bars, as long as the lay), a soft press for each figure as it lands, a pencil's dry
stroke for each pencil mark and note, the rip of the red tape across the price tags, and the studio's ventilation
under everything. All of it is low-passed (no bright noise: tools/noise_scan.py must stay at 0-4).

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/185_tata_jlr_2_3_billion/make_score.py   -> audio/score.wav (48 kHz stereo, the film's length)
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
    x = lp(x, 360.0)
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
    for r, g in ((1.0, 1.0), (1.5, 0.55), (2.0, 0.4)):
        for det in (-0.12, 0.12):
            x += g * np.sin(2 * np.pi * f * r * (1 + det / 100) * t + rng.uniform(0, 6))
    env = np.minimum(1, t / 0.5) * np.minimum(1, (dur - t) / 0.6)
    return norm(lp(x * env, 1300.0), amp)


def felt(f, amp, seed, dur=1.5):
    """A felt-hammer tone (a muted piano-like pluck): harmonic partials, the upper ones dying fast, a soft attack."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for k in range(1, 7):
        x += (1.0 / k ** 1.4) * np.sin(2 * np.pi * f * k * (1 + 0.0004 * k * k) * t + rng.uniform(0, 6)) \
            * np.exp(-t / (0.9 / k ** 0.8))
    x += 0.15 * lp(rng.standard_normal(n), 900.0) * np.exp(-t / 0.006)
    env = np.minimum(1, t / 0.004) * np.minimum(1, (dur - t) / 0.2)
    return norm(lp(x * env, 4200.0), amp)


def sub(amp, f0=40.0, decay=0.34):
    n = int(1.4 * SR)
    t = np.arange(n) / SR
    f = f0 * (1 + 0.6 * np.exp(-t / 0.05))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / decay)
    return norm(x * np.minimum(1, t / 0.004), amp)


def kick(amp, seed):
    n = int(0.35 * SR)
    t = np.arange(n) / SR
    f = 52 * (1 + 1.2 * np.exp(-t / 0.03))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.12)
    return norm(x * np.minimum(1, t / 0.002), amp)


def shaker(amp, seed):
    rng = np.random.default_rng(seed)
    n = int(0.08 * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 2500, 6500) * np.exp(-t / 0.018) * np.minimum(1, t / 0.006)
    return norm(x, amp)


# ------------------------------------------------------------------ this film's own sounds
def tape_pull(amp, seed, dur):
    """Crepe tape peeling off the roll: a dense soft crackle, a little brighter as it speeds up."""
    rng = np.random.default_rng(seed)
    dur = max(0.12, min(1.2, dur + 0.05))
    n = int(dur * SR)
    t = np.arange(n) / SR
    clicks = (rng.random(n) > 0.965) * rng.uniform(0.3, 1.0, n)
    x = bp(clicks, 700, 5200) + 0.35 * bp(rng.standard_normal(n), 400, 3000)
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 0.8
    return norm(lp(x * env, 5500.0), amp)


def tape_press(amp, seed):
    """A figure pressed onto the film: a soft palm thump and a crinkle."""
    rng = np.random.default_rng(seed)
    n = int(0.25 * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * 110 * t) * np.exp(-t / 0.04) + 0.5 * np.sin(2 * np.pi * 190 * t) * np.exp(-t / 0.02)
    cr = bp((rng.random(n) > 0.98) * rng.uniform(0.2, 1.0, n), 900, 4500) * np.exp(-t / 0.05)
    x += 0.35 * cr / (np.abs(cr).max() + 1e-9)
    return norm(lp(x * np.minimum(1, t / 0.002), 5000.0), amp)


def pencil(amp, seed, dur):
    """A graphite stroke on drafting film: dry, soft, in strokes."""
    rng = np.random.default_rng(seed)
    dur = max(0.1, min(0.6, dur + 0.04))
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 1200, 4800) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 7.0 * t + rng.uniform(0, 3))))
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.2
    return norm(lp(x * env, 5000.0), amp)


def rip(amp, seed):
    """Tape slapped across the tags and torn off the roll."""
    rng = np.random.default_rng(seed)
    n = int(0.45 * SR)
    t = np.arange(n) / SR
    clicks = (rng.random(n) > 0.9) * rng.uniform(0.4, 1.0, n)
    x = bp(clicks, 500, 5000) * np.exp(-t / 0.12) + 0.4 * np.sin(2 * np.pi * 95 * t) * np.exp(-t / 0.05)
    return norm(lp(x * np.minimum(1, t / 0.002), 5500.0), amp)


def room(n, seed=5):
    """The studio's ventilation: a low even rush with slow swells (whole cycles, so it loops) and a faint mains hum."""
    rng = np.random.default_rng(seed)
    t = np.arange(n) / SR
    T = n / SR
    k = max(1, round(T / 9.0))
    swell = 0.8 + 0.2 * np.sin(2 * np.pi * k * t / T)
    x = bp(rng.standard_normal(n), 50, 420)
    x = x / (np.abs(x).max() + 1e-9) * swell
    hum = 0.12 * np.sin(2 * np.pi * 50 * t) + 0.05 * np.sin(2 * np.pi * 100 * t)
    return x + hum


# A minor: bass roots a bar each (A1, F1, C2, G1); felt figures of our own (MIDI, eighth offsets)
BASS = [45, 41, 48, 43]
FIGS = [[(64, 0), (69, 2), (72, 4), (71, 6)],           # E4 A4 C5 B4
        [(65, 0), (69, 3), (72, 4), (69, 6)],           # F4 A4 C5 A4
        [(64, 0), (67, 2), (72, 4), (76, 6)],           # E4 G4 C5 E5
        [(62, 0), (67, 3), (71, 4), (67, 6)]]           # D4 G4 B4 G4
THIN = [[(64, 0), (69, 4)], [(65, 0), (64, 4)], [(64, 0), (67, 4)], [(62, 0), (59, 4)]]
PADS = [57, 53, 60, 55]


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
    f0, f1 = hs["fall"], hs["lesson"]
    for b in range(nbars):
        tb = b * bar
        fall = f0 - 0.1 <= tb + bar * 0.5 < f1 - 0.2
        up = tb >= f1 - 0.3
        if fall:
            put(ms, drone(mf(BASS[b % 4] - 12), 1.0, bar * 1.05, 700 + b) * 0.026, tb)
        else:
            put(ms, bass(mf(BASS[b % 4] - 12), 1.0, 100 + b, bar * 1.02, e8) * 0.032, tb)
            for q in (0, 4):
                put(ms, kick(1.0, 400 + b) * 0.028, tb + q * e8)
            for q in (1, 3, 5, 7):
                put(ms, shaker(1.0, 500 + 8 * b + q) * 0.0022, tb + q * e8)
        put(ms, pad(mf(PADS[b % 4]), 1.0, bar * 1.1, 300 + b) * (0.012 if up else 0.009), tb)
        for note, off in (THIN if fall else FIGS)[b % 4]:
            tn = tb + off * e8
            put(ms, felt(mf(note), 1.0, 900 + 10 * b + off) * 0.017 * (1.12 if up else 1.0), tn)
            if up:
                put(ms, felt(mf(note + 12), 1.0, 950 + 10 * b + off) * 0.006, tn + e8)
    put(ms, sub(0.045, 41.2), hs["stub"][0])
    put(ms, sub(0.040, 46.0, 0.25), hs["strike"])

    rng = np.random.default_rng(185)
    for k, x in enumerate(hs["small"]):
        t0, g = x["t"], x["gain"]
        if x["type"] == "tape":
            put(be, tape_pull(0.0050 * min(1.2, g * 2), 1000 + k, x.get("dur", 0.4)), t0 - 0.02)
        elif x["type"] == "pencil":
            put(be, pencil(0.0030 * min(1.2, g * 2.5), 2000 + k, x.get("dur", 0.35)), t0)
        elif x["type"] == "rip":
            put(be, rip(0.0080, 2500 + k), t0)
    for k, (t0, size, kind) in enumerate(hs["lays"]):
        if kind in ("k", "r", "g"):
            put(be, tape_pull(0.0030 * min(1.4, 0.5 + size / 700), 3000 + k, 0.26), t0 - 0.02)
        else:
            put(be, pencil(0.0022, 3500 + k, 0.3), t0)
    for k, (t0, size, kind) in enumerate(hs["presses"]):
        put(be, tape_press(0.0070 * rng.uniform(0.85, 1.0) * min(1.3, 0.6 + size / 1200), 4000 + k), t0)
    fx[:N] += room(N) * 0.0030
    for buf in (be, fx, ms):
        buf[:len(buf) - N] += buf[N:]
    be_, fx_ = be[:N], fx[:N]
    music = lp(ms[:N], 9000.0)
    st_ = reverb(music, 1.6, 0.22)
    st_ += reverb(fx_, 1.0, 0.15, 9)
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
        wet = reverb(be_, 0.6, 0.12, 11)[:, 0]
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
