"""The film's score and its small sounds, synthesised here (nothing to license, no melody from any record): THE
DRYING COTS, a Mumbai floor in late sun.

A light groove in whole bars over the film (so it loops): a tanpura drone plucked Pa - Sa' - Sa' - Sa on D, a soft
tabla-like hand drum (a low bayan 'ge' that bends down, a ringing dayan 'na' and 'tin', a dry 'ka'), and a
santoor-like hammered dulcimer playing a sparse pentatonic figure (D E F# A B). The drum rests under the quality
line (7) and comes back for the payoff; the dulcimer opens up under the lesson. Sub hits on Rs 80, Rs 6,000,
Rs 1,600 crore, 45,000 and the Padma Shri come from scene.py's cues; a small brass bell rings as the field of
45,000 is revealed.

On the EFFECTS bus (merged into audio/sfx.wav, so the voice never ducks it away): a soft sandy pour for every word
poured in flour and every flour mark, a paper tap for each papad packet set down, seven little crisp ticks as the
seven papads lift on 'seven', the rolling pin's wooden rumble on line 6, the crunch of a lot of papads breaking on
'destroyed', a growing patter of tiny ticks as the field of papads spreads out, and the room's warm air under
everything.

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/180_lijjat_papad_80_rupees/make_score.py   -> audio/score.wav (48 kHz stereo, the film's length)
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
def tanpura(f, amp, seed, dur=3.2):
    """A tanpura pluck: many harmonics, the upper ones swelling a little after the attack (the jawari buzz)."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for h in range(1, 18):
        g = 1.0 / h ** 0.9
        swell = (1 - np.exp(-t / (0.05 + 0.02 * h))) * np.exp(-t / (2.2 / (1 + 0.08 * h)))
        x += g * np.sin(2 * np.pi * f * h * t * (1 + 0.0004 * rng.standard_normal()) + rng.uniform(0, 6)) * swell
    env = np.minimum(1, t / 0.004) * np.minimum(1, (dur - t) / 0.3)
    return norm(lp(x * env, 4200.0), amp)


def bayan(amp, seed, f0=92.0):
    """The low drum: a pitch that bends down, a soft thud."""
    rng = np.random.default_rng(seed)
    n = int(0.6 * SR)
    t = np.arange(n) / SR
    f = f0 * (1 + 0.35 * np.exp(-t / 0.06))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.28)
    x += 0.3 * lp(rng.standard_normal(n), 300) * np.exp(-t / 0.02)
    return norm(x * np.minimum(1, t / 0.002), amp)


def dayan(amp, seed, f0=294.0, ring=0.16):
    """The treble drum's 'na' / 'tin': a ringing membrane (inharmonic partials) with a slap."""
    rng = np.random.default_rng(seed)
    n = int(0.5 * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for r, g, d in ((1.0, 1.0, ring), (2.0, 0.5, ring * 0.7), (3.0, 0.3, ring * 0.5), (4.1, 0.16, ring * 0.3)):
        x += g * np.sin(2 * np.pi * f0 * r * t + rng.uniform(0, 6)) * np.exp(-t / d)
    x += 0.4 * bp(rng.standard_normal(n), 1500, 6000) * np.exp(-t / 0.006)
    return norm(x * np.minimum(1, t / 0.0008), amp)


def ka(amp, seed):
    rng = np.random.default_rng(seed)
    n = int(0.06 * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 600, 2600) * np.exp(-t / 0.01)
    return norm(x, amp)


def santoor(f, amp, seed, dur=1.6):
    """A hammered dulcimer: two slightly detuned strings, a bright attack, a long shimmer."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for det in (1.0, 1.0025):
        for h, g, d in ((1, 1.0, 0.9), (2, 0.42, 0.45), (3, 0.2, 0.25), (4, 0.1, 0.15)):
            x += g * np.sin(2 * np.pi * f * det * h * t + rng.uniform(0, 6)) * np.exp(-t / d)
    x += 0.25 * bp(rng.standard_normal(n), 2500, 8000) * np.exp(-t / 0.004)
    env = np.minimum(1, t / 0.0015) * np.minimum(1, (dur - t) / 0.2)
    return norm(lp(x * env, 7000.0), amp)


def sub(amp, f0=42.0, decay=0.32):
    n = int(1.4 * SR)
    t = np.arange(n) / SR
    f = f0 * (1 + 0.6 * np.exp(-t / 0.05))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / decay)
    return norm(x * np.minimum(1, t / 0.004), amp)


def bell(amp, f0=1046.5):
    """A small brass bell: inharmonic partials ringing down."""
    n = int(2.6 * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for k, (r, g, d) in enumerate([(1.0, 1.0, 1.4), (2.42, 0.5, 0.7), (4.1, 0.28, 0.35), (6.3, 0.12, 0.2)]):
        x += g * np.sin(2 * np.pi * f0 * r * t + k) * np.exp(-t / d)
    x *= 1 + 0.05 * np.sin(2 * np.pi * 5.0 * t)
    return norm(lp(x * np.minimum(1, t / 0.0015), 9000.0), amp)


def pour(amp, seed, dur):
    """Rice flour poured from the fingers: a soft sandy hiss with grains."""
    rng = np.random.default_rng(seed)
    dur = max(0.18, dur + 0.12)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 2500, 9000)
    grains = (rng.random(n) < 0.004) * rng.standard_normal(n)
    x = 0.6 * x + bp(grains, 2000, 8000) * 3
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 0.7
    return norm(x * env, amp)


def tap(amp, seed):
    """A papad packet set down: thin paper, a soft knock."""
    rng = np.random.default_rng(seed)
    n = int(0.22 * SR)
    t = np.arange(n) / SR
    x = lp(rng.standard_normal(n), 500) * np.exp(-t / 0.025)
    x += 0.5 * bp(rng.standard_normal(n), 1800, 7000) * np.exp(-t / 0.03)
    return norm(x * np.minimum(1, t / 0.001), amp)


def tick(amp, seed):
    """A dry papad lifted or laid: a tiny crisp tick."""
    rng = np.random.default_rng(seed)
    n = int(0.03 * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 2500, 9000) * np.exp(-t / 0.004)
    return norm(x, amp)


def rumble(amp, seed, dur, rate=1.6):
    """A wooden rolling pin going to and fro on a wooden board."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 120, 900)
    mod = 0.55 + 0.45 * np.abs(np.sin(2 * np.pi * rate * t))
    env = np.minimum(1, t / 0.08) * np.minimum(1, (dur - t) / 0.12)
    return norm(x * mod * env, amp)


def crunch(amp, seed, dur=0.5):
    """A lot of dry papads breaking: dense crisp crackles."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for _ in range(260):
        i = int(rng.uniform(0, dur * 0.85) ** 1.4 / (dur * 0.85) ** 0.4 * SR)
        m = int(rng.uniform(0.002, 0.008) * SR)
        if i + m < n:
            x[i:i + m] += rng.standard_normal(m) * np.exp(-np.arange(m) / (0.0012 * SR)) * rng.uniform(0.2, 1.0)
    x = bp(x, 1200, 9000) + 0.3 * lp(rng.standard_normal(n), 400) * np.exp(-t / 0.05)
    return norm(x * np.exp(-t / 0.35), amp)


def air(n, seed=5):
    """The room's warm late-afternoon air: low murmur with a slow swell (whole cycles, so it loops)."""
    rng = np.random.default_rng(seed)
    t = np.arange(n) / SR
    T = n / SR
    k = max(1, round(T / 10.0))
    swell = 0.85 + 0.15 * np.sin(2 * np.pi * k * t / T)
    x = bp(rng.standard_normal(n), 80, 700)
    x = x / (np.abs(x).max() + 1e-9) * swell
    h = bp(rng.standard_normal(n), 1800, 4000)
    return x + 0.06 * h / (np.abs(h).max() + 1e-9)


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


# D pentatonic for the dulcimer: one figure per bar, four bars round (MIDI notes, beat offsets in eighths)
TONIC = 50                                  # D3
FIGS = [[(74, 0), (69, 3), (71, 5)],        # D5 A4 B4
        [(76, 0), (74, 2), (69, 5)],        # E5 D5 A4
        [(78, 0), (76, 3), (74, 6)],        # F#5 E5 D5
        [(69, 0), (71, 2), (74, 4), (76, 6)]]


def main():
    doc = engine.Doc(HERE)
    spec = importlib.util.spec_from_file_location("scene", HERE / "scene.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    film = m.build_film(doc)
    T = m.Timing(doc)
    L = T.L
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
    t_l2, t_l5, t_l8, t_l11 = hs["sections"]
    t_l7, t_l8b = L(7), L(8)
    for b in range(nbars):
        tb = b * bar
        lesson = tb >= t_l11 - 0.2
        rest = t_l7 - 0.1 <= tb < t_l8b - 0.3              # the drum rests for the quality line
        for q, note in enumerate((TONIC + 7 - 12, TONIC + 12, TONIC + 12, TONIC)):   # Pa Sa' Sa' Sa
            put(ms, tanpura(mf(note), 1.0, 100 * b + q, dur=bar * 0.9) * 0.020, tb + q * bar / 4)
        if not rest:
            pat = [("ge", 0.050), ("na", 0.020), ("ka", 0.012), ("na", 0.016),
                   ("ge", 0.034), ("tin", 0.016), ("na", 0.018), ("ka", 0.010)]
            for e, (kind, g) in enumerate(pat):
                te = tb + e * e8
                if kind == "ge":
                    put(ms, bayan(1.0, 500 + 8 * b + e) * g, te)
                elif kind == "na":
                    put(ms, dayan(1.0, 600 + 8 * b + e, mf(TONIC + 12) * 2, 0.14) * g, te)
                elif kind == "tin":
                    put(ms, dayan(1.0, 700 + 8 * b + e, mf(TONIC + 19) * 2, 0.09) * g, te)
                else:
                    put(ms, ka(1.0, 800 + 8 * b + e) * g, te)
        open_ = 1.35 if lesson else 1.0
        for note, off in FIGS[b % 4]:
            put(ms, santoor(mf(note), 1.0, 900 + 10 * b + off, dur=1.4) * 0.016 * open_, tb + off * e8)
    for th in hs["subs"]:
        put(ms, sub(0.07, 41.0), th)
    for tb_ in hs["bells"]:
        put(ms, bell(0.026), tb_)

    # ------------------------------------------------------------ the small sounds (effects bus)
    rng = np.random.default_rng(180)
    for k, (t0, d, size) in enumerate(hs["pours"]):     # flour poured: louder for bigger words
        put(be, pour(0.0045 * min(1.6, 0.6 + size / 700), 1000 + k, d), t0)
    for k, (t0, d, tb_, kind) in enumerate(hs["marks"]):
        if tb_ is not None and t0 >= tb_:
            continue
        put(be, pour(0.005, 2000 + k, d), t0)
    for k, tp in enumerate(hs["packets"]):
        put(be, tap(0.018, 3000 + k), tp + 0.1)
    for k, ts in enumerate(hs["seven"]):
        put(be, tick(0.006, 3500 + k), ts + 0.12)
    r0, r1 = hs["roll"]
    put(be, rumble(0.010, 4000, r1 - r0, 1.6), r0)
    put(be, crunch(0.024, 4500), hs["crumble"])
    f0, f1 = hs["field"]                                 # papads laid out as the field spreads: a growing patter
    nt = 140
    for k in range(nt):
        u = (k / nt) ** 0.7
        put(be, tick(0.0028 * rng.uniform(0.5, 1.0), 5000 + k), f0 + (f1 - f0) * u + rng.uniform(-0.02, 0.02))
    fx[:N] += air(N) * 0.0035
    for buf in (be, fx, ms):
        buf[:len(buf) - N] += buf[N:]
    be_, fx_ = be[:N], fx[:N]
    music = lp(ms[:N], 9000.0)
    st_ = reverb(music, 1.6, 0.24)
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
