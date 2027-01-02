"""The film's score and its small sounds, synthesised here (nothing to license, no melody from any record): THE
FLY-POSTED WALL IN LATE SUN.

The score is a band's soundcheck heard through the venue's brick wall: a loose, warm groove in whole bars over the film
(so it loops), in E minor (E - C - G - D): a kick on 1 and 3, a muffled snare on 2 and 4, a round bass, a muted strum
of our own (short Karplus-Strong strings) on the beats and a soft closed hat, all low-passed as if through the bricks.
Under the late fees (line 5: "only after payment details went in") the strum drops out and the bass holds; from the
lesson (line 10: "So compare the all-in price at checkout") the stage door opens a crack: the filter opens, the harmony
turns to G major (G - D - E minor - C) and a high note answers. Sub hits on the figures come from scene.py (27%, 31%,
40%+, $127, May 2025).

On the EFFECTS bus (merged into audio/sfx.wav, so the voice never ducks it away): for every sheet pasted on, the
paste brush's wet swish (longer for a poster, quick for a snipe) and the soft slap of wet paper pressed flat; for every
paint-marker mark a felt-tip squeak; and under everything the alley in late afternoon: distant traffic, a faint breeze.

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/189_ticket_fees_27_percent/make_score.py   -> audio/score.wav (48 kHz stereo, the film's length)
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
def bass(f, amp, seed, dur):
    """A round bass note: a sine and a soft triangle through a low filter."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    ph = (f * t + rng.uniform(0, 1)) % 1.0
    x = np.sin(2 * np.pi * f * t) + 0.4 * (2 * np.abs(2 * ph - 1) - 1)
    x = lp(x, 320.0)
    env = np.minimum(1, t / 0.008) * np.exp(-t / 0.9) * np.minimum(1, (dur - t) / 0.05)
    return norm(x * env, amp)


def pluck(m, amp, seed, dur=0.45, bright=0.5):
    """A muted string of our own: Karplus-Strong with a damped loop filter."""
    rng = np.random.default_rng(seed)
    f = mf(m)
    n = int(dur * SR)
    p = max(2, int(round(SR / f)))
    buf = rng.uniform(-1, 1, p)
    buf = lp(np.concatenate([buf] * 4), 2000 + 5000 * bright)[:p]
    out = np.zeros(n)
    damp = 0.99 - 0.012 * (1 - bright)
    prev = 0.0
    for i in range(n):
        v = buf[i % p]
        out[i] = v
        nv = damp * 0.5 * (v + prev)
        prev = v
        buf[i % p] = nv
    env = np.minimum(1, np.arange(n) / (0.002 * SR)) * np.exp(-np.arange(n) / (0.2 * SR))
    return norm(lp(out * env, 3600.0), amp)


def kick(amp, seed):
    n = int(0.35 * SR)
    t = np.arange(n) / SR
    f = 52 * (1 + 1.6 * np.exp(-t / 0.028))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.13)
    rng = np.random.default_rng(seed)
    x += 0.1 * lp(rng.standard_normal(n), 1800) * np.exp(-t / 0.004)
    return norm(x * np.minimum(1, t / 0.002), amp)


def snare(amp, seed):
    """A snare heard through a wall: a body tone and a short noise, mostly low-mids."""
    rng = np.random.default_rng(seed)
    n = int(0.3 * SR)
    t = np.arange(n) / SR
    x = 0.8 * np.sin(2 * np.pi * 185 * t) * np.exp(-t / 0.05)
    x += bp(rng.standard_normal(n), 400, 4000) * np.exp(-t / 0.09)
    return norm(x * np.minimum(1, t / 0.001), amp)


def hat(amp, seed):
    rng = np.random.default_rng(seed)
    n = int(0.06 * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 6000, 12000) * np.exp(-t / 0.015)
    return norm(x * np.minimum(1, t / 0.001), amp)


def sub(amp, f0=42.0, decay=0.34):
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
def swish(amp, seed, dur):
    """The paste brush drawn across wet paper: a soft, moist swish (band-limited noise with a bristly flutter)."""
    rng = np.random.default_rng(seed)
    dur = max(0.12, dur + 0.06)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 700, 5200)
    bristle = 1 + 0.25 * np.sin(2 * np.pi * (31 + 9 * rng.uniform()) * t + rng.uniform(0, 6))
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 0.9
    return norm(x * env * bristle, amp)


def slap(amp, seed):
    """Wet paper pressed flat onto brick: a soft low slap and a short sticky tick."""
    rng = np.random.default_rng(seed)
    n = int(0.22 * SR)
    t = np.arange(n) / SR
    x = lp(rng.standard_normal(n), 900) * np.exp(-t / 0.018)
    x += 0.35 * bp(rng.standard_normal(n), 1500, 4500) * np.exp(-t / 0.006)
    x += 0.3 * np.sin(2 * np.pi * 110 * t) * np.exp(-t / 0.03)
    return norm(x * np.minimum(1, t / 0.0015), amp)


def squeak(amp, seed, dur):
    """A felt-tip paint marker on paper: a thin, slightly pitched scratch."""
    rng = np.random.default_rng(seed)
    dur = max(0.15, dur)
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 1500 + 400 * np.sin(2 * np.pi * 2.3 * t / dur)
    x = 0.35 * np.sin(2 * np.pi * np.cumsum(f) / SR) + bp(rng.standard_normal(n), 2500, 7000)
    x *= 1 + 0.4 * np.sin(2 * np.pi * 17 * t)
    env = np.minimum(1, t / 0.02) * np.minimum(1, (dur - t) / 0.04)
    return norm(x * env, amp)


def alley(n, seed=5):
    """The alley in late afternoon: distant traffic (a low moving rumble) and a faint breeze."""
    rng = np.random.default_rng(seed)
    t = np.arange(n) / SR
    a = bp(rng.standard_normal(n), 40, 260)
    x = a / (np.abs(a).max() + 1e-9) * (0.75 + 0.25 * np.sin(2 * np.pi * 3 * t / (n / SR) + 1.0))
    b = bp(rng.standard_normal(n), 300, 1400)
    x += 0.25 * b / (np.abs(b).max() + 1e-9) * (0.5 + 0.5 * np.sin(2 * np.pi * 2 * t / (n / SR)))
    return x


# E minor: bass roots a bar each (E, C, G, D); the lesson turns to G major (G, D, E minor, C)
BASS = [28, 24, 31, 26]
CHORDS = [[52, 55, 59, 64], [48, 52, 55, 60], [50, 55, 59, 62], [50, 54, 57, 62]]
BASS_UP = [31, 26, 28, 24]
CHORDS_UP = [[55, 59, 62, 67], [54, 57, 62, 66], [52, 55, 59, 64], [52, 55, 60, 64]]
BASS_LINE = [0, 0, 7, 0, 12, 0, 7, 5]                                    # in eighths, semitones over the root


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
    ms, mo, fx, be = (np.zeros(N + pad_) for _ in range(4))   # ms: behind the wall; mo: the opened door

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        if i < 0:                                       # starts before 0: what is before 0 wraps to the end
            put(buf, sig[: -i], dur + t0)
            sig, i = sig[-i:], 0
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    # ------------------------------------------------------------ the groove, in whole bars over the film
    nbars = max(1, int(round(dur / 2.45)))
    bar = dur / nbars
    e8 = bar / 8
    f0, f1 = hs["tense"]
    t_lesson = hs["lesson"]
    cache = {}

    def pl(mm, seed, bright):
        key = (mm, seed % 5, round(bright, 1))
        if key not in cache:
            cache[key] = pluck(mm, 1.0, seed, 0.4, bright)
        return cache[key]
    for b in range(nbars):
        tb = b * bar
        tense = f0 - 0.2 <= tb + bar * 0.5 < f1 + 0.3
        up = tb >= t_lesson - 0.6
        buf = mo if up else ms
        roots, chords = (BASS_UP, CHORDS_UP) if up else (BASS, CHORDS)
        r0 = roots[b % 4] + 12
        for k in range(8):
            if tense and k % 4:
                continue
            step = 0 if tense else BASS_LINE[k]
            put(buf, bass(mf(r0 + step), 1.0, 100 + 8 * b + k, e8 * (4 if tense else 0.95)) * 0.034, tb + k * e8)
        for k in (0, 4):
            put(buf, kick(1.0, 400 + 2 * b + k) * 0.03, tb + k * e8)
        if not tense:
            for k in (2, 6):
                put(buf, snare(1.0, 600 + 2 * b + k) * 0.014, tb + k * e8)
            for k in range(8):
                put(buf, hat(1.0, 700 + 8 * b + k) * (0.0035 if k % 2 else 0.002), tb + k * e8 + e8 * 0.5)
            ch = chords[b % 4]
            for k in (0, 2, 3, 4, 6, 7):                      # a loose strum pattern, each strum 12 ms a string
                for s_, note in enumerate(ch):
                    put(buf, pl(note, 900 + 10 * b + k + s_, 0.45 if not up else 0.6) * 0.006, tb + k * e8 + s_ * 0.012)
        if up:
            for k in (3, 7):
                put(buf, pl(chords[b % 4][3] + 12, 950 + 10 * b + k, 0.7) * 0.005, tb + k * e8)
    for th in hs["subs"]:
        put(ms, sub(0.055, 44.0), th)

    # ------------------------------------------------------------ the small sounds (effects bus)
    # build_sfx.py peak-normalises sfx.wav (its loudest whoosh at -1 dBFS): these gains put the small sounds some
    # 20-30 dB under it, audible in the gaps, never over the voice (checked with tools/noise_scan.py)
    G = 16.0
    for k, (t0, d, area, wipe) in enumerate(hs["pastes"]):
        big = min(1.0, 0.35 + area / 5.0)
        put(be, swish(G * 0.0020 * big, 1000 + k, d), t0 - 0.02)
        put(be, slap(G * 0.0042 * (0.6 + 0.4 * big), 1500 + k), t0 + d * 0.92)
    for k, (t0, d) in enumerate(hs["marks"]):
        put(be, squeak(G * 0.0016, 2000 + k, d), t0)
    fx[:N] += alley(N) * 0.0032
    for buf in (be, fx, ms, mo):
        buf[:len(buf) - N] += buf[N:]
    be_, fx_ = be[:N], fx[:N]
    # behind the wall: dull; the opened door (the lesson): brighter; a short crossfade at the turn
    wall_ = lp(ms[:N], 650.0)
    door = lp(mo[:N], 3200.0)
    music = wall_ + door
    st_ = reverb(music, 1.4, 0.2)
    st_ += reverb(fx_, 1.0, 0.1, 9)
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
        wet = reverb(be_, 0.6, 0.12, 11)[:, 0]          # an open alley: a short, soft slap-back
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
          f"small sounds -> sfx.wav (peak {np.abs(be_).max():.3f}, {len(hs['pastes'])} pastes, {len(hs['marks'])} marks)")


if __name__ == "__main__":
    main()
