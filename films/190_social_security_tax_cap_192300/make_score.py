"""The film's score and its small sounds, synthesised here (nothing to license, no melody from any record): THE NEON
BENCH AT NIGHT.

The score is a slow night-drive groove in whole bars over the film (so it loops), in A minor (A minor - F - C - G):
a warm detuned pad, a plucked pulse bass in eighths, a soft kick on 1 and 3, a muted rim click on 4 and a sparse
electric-piano note at the top of each bar. Under line 6 ("For the other forty-two weeks, no Social Security tax comes
out") the pulse bass and the piano drop out, the way the red glass goes dark; from the lesson (line 9) the filter opens
and the harmony lifts to C major (C - G - A minor - F) with a high arpeggio. Sub hits on the figures come from scene.py
($192,300, 6.2%, $11,922.60, $1,000,000, week 10, +0.9%).

On the EFFECTS bus (merged into audio/sfx.wav, so the voice never ducks it away): for every tube that strikes on, a
relay click and the short crackle of the high voltage settling into a hum; for every run of light along a row, a
rising buzz; for every strip of masking tape, a short tear; a clack when the red run stops at week 10; and under
everything the bench after hours: the transformer's 120 Hz hum and the ribbon burner's soft gas hiss.

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/190_social_security_tax_cap_192300/make_score.py   -> audio/score.wav (48 kHz stereo, the film's length)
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


def saw(f, t, ph=0.0):
    return 2 * ((f * t + ph) % 1.0) - 1


# ------------------------------------------------------------------ instruments
def pad(notes, dur, amp, seed, bright=900.0):
    """A warm pad: three detuned saws per note, slow attack and release, low-passed."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for m in notes:
        for d in (-0.08, 0.0, 0.07):
            x += saw(mf(m) * 2 ** (d / 12), t, rng.uniform())
    x = lp(x, bright)
    env = np.minimum(1, t / 0.6) * np.minimum(1, (dur - t) / 0.5).clip(0, 1)
    return norm(x * env, amp)


def pluck_bass(f, amp, seed, dur):
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = saw(f, t, rng.uniform()) + 0.6 * np.sin(2 * np.pi * f * t)
    # a filter that closes after the pluck
    x = 0.55 * lp(x, 260.0) + 0.45 * lp(x, 900.0) * np.exp(-t / 0.08)
    env = np.minimum(1, t / 0.004) * np.exp(-t / 0.35) * np.minimum(1, (dur - t) / 0.03).clip(0, 1)
    return norm(x * env, amp)


def epiano(m, amp, seed, dur=1.6):
    """A soft FM electric piano note."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = mf(m)
    mod = 1.6 * np.exp(-t / 0.5) * np.sin(2 * np.pi * f * 1.0 * t)
    x = np.sin(2 * np.pi * f * t + mod) + 0.2 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t / 0.3)
    env = np.minimum(1, t / 0.003) * np.exp(-t / 0.9)
    return norm(x * env, amp)


def kick(amp, seed):
    n = int(0.35 * SR)
    t = np.arange(n) / SR
    f = 50 * (1 + 1.5 * np.exp(-t / 0.03))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.14)
    return norm(x * np.minimum(1, t / 0.002), amp)


def rim(amp, seed):
    rng = np.random.default_rng(seed)
    n = int(0.08 * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * 820 * t) * np.exp(-t / 0.012) + 0.3 * bp(rng.standard_normal(n), 1500, 5000) * np.exp(-t / 0.006)
    return norm(x * np.minimum(1, t / 0.0008), amp)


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
def strike_snd(amp, seed, size):
    """A neon tube striking: a relay click, a crackle of high voltage (band-limited, under 6 kHz), then a short hum."""
    rng = np.random.default_rng(seed)
    dur = 0.45
    n = int(dur * SR)
    t = np.arange(n) / SR
    click = np.sin(2 * np.pi * 1900 * t) * np.exp(-t / 0.004) + lp(rng.standard_normal(n), 3000) * np.exp(-t / 0.003)
    gate = (rng.uniform(size=n // 240 + 1) > 0.55).repeat(240)[:n]
    crackle = bp(rng.standard_normal(n), 900, 5200) * gate * np.exp(-t / 0.06) * 0.5
    f0 = 120.0
    hum = (np.sin(2 * np.pi * f0 * t) + 0.5 * np.sin(2 * np.pi * 2 * f0 * t) + 0.25 * np.sin(2 * np.pi * 3 * f0 * t))
    hum *= np.minimum(1, t / 0.03) * np.exp(-t / 0.22) * 0.35
    k = min(1.0, 0.45 + size / 1400)
    return norm((click * 0.5 + crackle + hum) * np.minimum(1, t / 0.0006), amp * k)


def run_snd(amp, seed, dur):
    """Light running along a tube: a buzz that rises in pitch and brightness over the run, then settles."""
    dur = max(0.2, dur) + 0.25
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 120 * (1 + 0.5 * np.clip(t / (dur - 0.25), 0, 1))
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.3 * np.sin(3 * ph) + 0.15 * np.sign(np.sin(ph))
    x = lp(x, 1600)
    env = np.minimum(1, t / 0.05) * np.minimum(1, (dur - t) / 0.2).clip(0, 1)
    return norm(x * env, amp)


def tear(amp, seed):
    """A strip of masking tape pulled off the roll: a short, gritty tear (kept under 6 kHz)."""
    rng = np.random.default_rng(seed)
    n = int(0.22 * SR)
    t = np.arange(n) / SR
    grit = (rng.uniform(size=n // 120 + 1) > 0.35).repeat(120)[:n]
    x = bp(rng.standard_normal(n), 500, 5500) * (0.4 + 0.6 * grit)
    env = np.minimum(1, t / 0.01) * np.exp(-t / 0.08)
    return norm(x * env, amp)


def clack(amp, seed):
    """A relay dropping out: a dull mechanical clack."""
    rng = np.random.default_rng(seed)
    n = int(0.2 * SR)
    t = np.arange(n) / SR
    x = lp(rng.standard_normal(n), 1800) * np.exp(-t / 0.01) + 0.6 * np.sin(2 * np.pi * 260 * t) * np.exp(-t / 0.025)
    return norm(x * np.minimum(1, t / 0.0008), amp)


def bench(n, seed=5):
    """The bench after hours: the transformer's 120 Hz hum (and harmonics) and the ribbon burner's soft gas hiss."""
    rng = np.random.default_rng(seed)
    t = np.arange(n) / SR
    hum = np.sin(2 * np.pi * 120 * t) + 0.45 * np.sin(2 * np.pi * 240 * t) + 0.2 * np.sin(2 * np.pi * 360 * t)
    hum *= 1 + 0.08 * np.sin(2 * np.pi * 0.31 * t)
    hiss = bp(rng.standard_normal(n), 500, 3500)
    hiss = hiss / (np.abs(hiss).max() + 1e-9) * (0.8 + 0.2 * np.sin(2 * np.pi * 0.17 * t))
    return hum / np.abs(hum).max(), hiss


# A minor (A minor - F - C - G); the lesson lifts to C major (C - G - A minor - F)
CHORDS = [[57, 60, 64], [53, 57, 60], [55, 60, 64], [55, 59, 62]]
ROOTS = [33, 29, 36, 31]
CHORDS_UP = [[55, 60, 64], [55, 59, 62], [57, 60, 64], [57, 60, 65]]
ROOTS_UP = [36, 31, 33, 29]
TOP = [76, 72, 76, 74]
TOP_UP = [79, 74, 76, 77]
BASS_LINE = [0, 0, 12, 0, 0, 7, 12, 0]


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
    ms, mo, fx, be = (np.zeros(N + pad_) for _ in range(4))   # ms: the groove; mo: the lifted lesson

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        if i < 0:                                       # starts before 0: what is before 0 wraps to the end
            put(buf, sig[: -i], dur + t0)
            sig, i = sig[-i:], 0
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    # ------------------------------------------------------------ the groove, in whole bars over the film
    nbars = max(1, int(round(dur / 2.47)))
    bar = dur / nbars
    e8 = bar / 8
    d0, d1 = hs["dark"]
    t_lesson = hs["lesson"]
    for b in range(nbars):
        tb = b * bar
        dark = d0 - 0.2 <= tb + bar * 0.5 < d1 + 0.2
        up = tb >= t_lesson - 0.8
        buf = mo if up else ms
        chords, roots, top = (CHORDS_UP, ROOTS_UP, TOP_UP) if up else (CHORDS, ROOTS, TOP)
        put(buf, pad(chords[b % 4], bar + 0.5, 1.0, 100 + b, 1400.0 if up else 800.0) * 0.016, tb)
        if not dark:
            r0 = roots[b % 4] + 12
            for k in range(8):
                put(buf, pluck_bass(mf(r0 + BASS_LINE[k]), 1.0, 200 + 8 * b + k, e8 * 0.95) * 0.03, tb + k * e8)
            put(buf, epiano(top[b % 4], 1.0, 300 + b) * 0.008, tb)
            if up:
                for k in (2, 3, 5, 6, 7):
                    put(buf, epiano(chords[b % 4][k % 3] + 24, 1.0, 350 + b * 8 + k, 0.6) * 0.004, tb + k * e8)
        for k in (0, 4):
            put(buf, kick(1.0, 400 + 2 * b + k) * (0.024 if not dark else 0.016), tb + k * e8)
        if not dark:
            put(buf, rim(1.0, 500 + b) * 0.006, tb + 6 * e8)
    for th in hs["subs"]:
        put(ms, sub(0.05, 44.0), th)

    # ------------------------------------------------------------ the small sounds (effects bus)
    # build_sfx.py peak-normalises sfx.wav (its loudest whoosh at -1 dBFS): these gains put the small sounds some
    # 20-30 dB under it, audible in the gaps, never over the voice (checked with tools/noise_scan.py)
    G = 16.0
    for k, (t0, size) in enumerate(hs["strikes"]):
        put(be, strike_snd(G * 0.0055, 1000 + k, size), t0 - 0.005)
    for k, (t0, d) in enumerate(hs["runs"]):
        put(be, run_snd(G * 0.0024, 1500 + k, d), t0)
    for k, t0 in enumerate(hs["tapes"]):
        put(be, tear(G * 0.0018, 2000 + k), t0 - 0.02)
    put(be, clack(G * 0.004, 2500), hs["dark"][0] + 0.02)
    hum, hiss = bench(N)
    fx[:N] += hum * 0.003 + hiss * 0.0009
    for buf in (be, fx, ms, mo):
        buf[:len(buf) - N] += buf[N:]
    be_, fx_ = be[:N], fx[:N]
    music = lp(ms[:N], 2400.0) + lp(mo[:N], 5200.0)
    st_ = reverb(music, 1.6, 0.22)
    st_ += reverb(fx_, 0.8, 0.08, 9)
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
        wet = reverb(be_, 0.5, 0.1, 11)[:, 0]           # a small workshop: a short, soft room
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
          f"(peak {np.abs(be_).max():.3f}, {len(hs['strikes'])} strikes, {len(hs['runs'])} runs, {len(hs['tapes'])} tapes)")


if __name__ == "__main__":
    main()
