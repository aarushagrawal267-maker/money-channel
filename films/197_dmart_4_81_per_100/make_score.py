"""The film's score and its small sounds, synthesised here (nothing to license, no melody from any record): THE CRATE
FLOOR AT NIGHT.

The score is a steady night-shift pulse in whole 4/4 bars over the film (so it loops), in A minor (A minor - F - C - G):
a soft low pad, a round sub-bass on beats 1 and 3, muted electric-piano chord stabs on the off-beats and a faint
brushed hat on every eighth. Under the split (lines 4-7) the stabs thin to beats 2 and 4; from the lesson (line 12)
the harmony lifts to C major (C - G - A minor - F) and the pad opens. Low sub hits land on the figures (Rs 66,968 crore,
500, Rs 85.70, Rs 4.81, 36 days, 8 days) from scene.py.

On the EFFECTS bus (merged into audio/sfx.wav, so the voice never ducks it away): a paint roller's soft sticky swish
for every word rolled onto the floor; a quick peel-and-press for every label; hollow plastic clacks as crates change
colour (a fast run for the 85.70 goods crates); soft taps for the store dots and the calendar squares; a clipboard's
clack and a marker's squeak; and under everything the hall's low ventilation hum.

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/197_dmart_4_81_per_100/make_score.py   -> audio/score.wav (48 kHz stereo, the film's length)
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
def pad(notes, dur, amp, seed, bright=800.0):
    """A soft synth pad: detuned saws, slow vibrato, slow attack and release, low-passed."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for m in notes:
        for d in (-0.06, 0.0, 0.05):
            vib = 1 + 0.002 * np.sin(2 * np.pi * (4.2 + rng.uniform(-0.3, 0.3)) * t + rng.uniform(0, 6))
            ph = np.cumsum(mf(m) * 2 ** (d / 12) * vib) / SR + rng.uniform()
            x += 2 * (ph % 1.0) - 1
    x = lp(x, bright)
    env = np.minimum(1, t / 0.9) * np.minimum(1, (dur - t) / 0.7).clip(0, 1)
    return norm(x * env, amp)


def bass(f, amp, dur=0.55):
    """A round sub-bass note: sine + a little second harmonic, short attack, medium decay."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t / 0.08)
    env = np.minimum(1, t / 0.006) * np.exp(-t / 0.22)
    return norm(x * env, amp)


def epiano(notes, amp, seed, dur=0.7):
    """A muted electric-piano stab: sine partials with a bell-ish second, a quick decay."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for m in notes:
        f = mf(m) * (1 + rng.uniform(-0.0006, 0.0006))
        x += np.sin(2 * np.pi * f * t) + 0.22 * np.sin(2 * np.pi * 3.0 * f * t) * np.exp(-t / 0.06)
    env = np.minimum(1, t / 0.004) * np.exp(-t / 0.18)
    return norm(lp(x * env, 2400), amp)


def hat(amp, seed):
    rng = np.random.default_rng(seed)
    n = int(0.08 * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 3000, 7000) * np.exp(-t / 0.018)
    return norm(x, amp)


def sub(amp, f0=46.0, decay=0.32):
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
def roller(amp, seed, w):
    """A paint roller on concrete: a soft, sticky swish (band-limited noise with a crackle), longer for long words."""
    rng = np.random.default_rng(seed)
    dur = min(0.6, 0.22 + w / 14000)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 250, 2600)
    crackle = (rng.uniform(size=n) > 0.9965) * rng.uniform(0.3, 1.0, n)
    x += lp(crackle, 3800) * 3.0
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 0.8
    return norm(x * env, amp)


def label_snd(amp, seed):
    """A label peeled and pressed down: a quick high peel, then a soft thumb press."""
    rng = np.random.default_rng(seed)
    n = int(0.28 * SR)
    t = np.arange(n) / SR
    peel = bp(rng.standard_normal(n), 1800, 4800) * np.exp(-((t - 0.04) / 0.025) ** 2)
    press = lp(rng.standard_normal(n), 500) * np.exp(-((t - 0.15) / 0.02) ** 2) * 1.4
    return norm(peel * 0.6 + press, amp)


def clack(amp, seed):
    """A plastic crate knocked: a short hollow clack (a few mid partials)."""
    rng = np.random.default_rng(seed)
    n = int(0.12 * SR)
    t = np.arange(n) / SR
    f0 = rng.uniform(420, 620)
    x = sum(a * np.sin(2 * np.pi * f0 * r * t + rng.uniform(0, 6)) * np.exp(-t / d)
            for a, r, d in ((1.0, 1.0, 0.03), (0.6, 2.37, 0.018), (0.35, 3.9, 0.01)))
    x += 0.4 * bp(rng.standard_normal(n), 600, 3000) * np.exp(-t / 0.005)
    return norm(x * np.minimum(1, t / 0.0006), amp * rng.uniform(0.6, 1.0))


def tap(amp, seed, f0=1400.0):
    rng = np.random.default_rng(seed)
    n = int(0.06 * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f0 * rng.uniform(0.9, 1.1) * t) * np.exp(-t / 0.012)
    x += 0.3 * bp(rng.standard_normal(n), 800, 3500) * np.exp(-t / 0.004)
    return norm(x, amp)


def board_snd(amp, seed):
    """A clipboard set down on concrete: a woody clack with a metal clip rattle."""
    rng = np.random.default_rng(seed)
    n = int(0.4 * SR)
    t = np.arange(n) / SR
    knock = np.sin(2 * np.pi * 210 * t) * np.exp(-t / 0.025) + 0.5 * np.sin(2 * np.pi * 380 * t) * np.exp(-t / 0.015)
    clip = np.zeros(n)
    for k in range(3):
        i = int((0.012 + 0.03 * k) * SR)
        tt = np.arange(n - i) / SR
        f = rng.uniform(2600, 3400)
        clip[i:] += np.sin(2 * np.pi * f * tt) * np.exp(-tt / 0.015) * 0.3
    return norm(knock + clip, amp)


def marker(amp, seed, dur=0.55):
    """A felt marker drawn across paper: a soft squeaky swish."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 900, 3800) * (0.7 + 0.3 * np.sin(2 * np.pi * 9 * t))
    env = np.minimum(1, t / 0.03) * np.minimum(1, (dur - t) / 0.08).clip(0, 1)
    return norm(x * env, amp)


def hall(n, seed=5):
    """The hall at night: a low ventilation hum and the faintest air."""
    rng = np.random.default_rng(seed)
    t = np.arange(n) / SR
    hum = lp(rng.standard_normal(n), 110.0)
    hum = hum / (np.abs(hum).max() + 1e-9) * (0.85 + 0.15 * np.sin(2 * np.pi * 0.05 * t))
    hum += 0.25 * np.sin(2 * np.pi * 50 * t) + 0.08 * np.sin(2 * np.pi * 100 * t)
    air = bp(rng.standard_normal(n), 300, 1600)
    air = air / (np.abs(air).max() + 1e-9)
    return hum / np.abs(hum).max(), air


# A minor (A minor - F - C - G); the lesson lifts to C major (C - G - A minor - F)
CHORDS = [[57, 60, 64], [53, 57, 60], [55, 60, 64], [55, 59, 62]]
ROOTS = [33, 29, 36, 31]
CHORDS_UP = [[60, 64, 67], [59, 62, 67], [57, 60, 64], [57, 60, 65]]
ROOTS_UP = [36, 31, 33, 29]
PADS = [[45, 52, 57, 60], [41, 48, 53, 57], [48, 55, 60, 64], [43, 50, 55, 59]]
PADS_UP = [[48, 55, 60, 64], [43, 50, 55, 59], [45, 52, 57, 60], [41, 48, 53, 57]]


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
    ms, mo, fx, be = (np.zeros(N + pad_) for _ in range(4))   # ms: the pulse; mo: the lifted lesson

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        if i < 0:                                       # starts before 0: what is before 0 wraps to the end
            put(buf, sig[: -i], dur + t0)
            sig, i = sig[-i:], 0
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    # ------------------------------------------------------------ the pulse, in whole bars of four over the film
    nbars = max(1, int(round(dur / 2.4)))
    bar = dur / nbars
    beat = bar / 4
    s_split, s_plan = hs["sections"][1], hs["sections"][2]
    t_lesson = hs["lesson"]
    for b in range(nbars):
        tb = b * bar
        thin = s_split - 0.2 <= tb + bar * 0.5 < s_plan
        up = tb >= t_lesson - 0.8
        buf = mo if up else ms
        chords, roots, pads = (CHORDS_UP, ROOTS_UP, PADS_UP) if up else (CHORDS, ROOTS, PADS)
        put(buf, pad(pads[b % 4], bar + 0.8, 1.0, 100 + b, 1400.0 if up else 800.0) * 0.013, tb)
        put(buf, bass(mf(roots[b % 4] + 12), 1.0) * 0.030, tb)
        put(buf, bass(mf(roots[b % 4] + 12), 1.0) * 0.020, tb + 2 * beat)
        stabs = (1, 3) if thin else (0.5, 1.5, 2.5, 3.5)
        for k, s in enumerate(stabs):
            put(buf, epiano(chords[b % 4], 1.0, 300 + 8 * b + k) * 0.0085, tb + s * beat)
        for e in range(8):
            put(buf, hat(1.0, 500 + 8 * b + e) * (0.0030 if e % 2 else 0.0018), tb + e * beat / 2)
    for th in hs["subs"]:
        put(ms, sub(0.05, 46.0), th)

    # ------------------------------------------------------------ the small sounds (effects bus)
    # build_sfx.py peak-normalises sfx.wav (its loudest whoosh at -1 dBFS): these gains put the small sounds some
    # 20-30 dB under it, audible in the gaps, never over the voice (checked with tools/noise_scan.py)
    G = 16.0
    for k, x in enumerate(hs["paint"]):
        put(be, roller(G * 0.0030, 1000 + k, x.get("w", 2000)), x["t"] - 0.01)
    for k, x in enumerate(hs["label"]):
        put(be, label_snd(G * 0.0022, 1500 + k), x["t"])
    t_first = min([y["t"] for y in hs["crates"]] or [0.0])
    for k, x in enumerate(hs["crates"]):
        big = x["t"] == t_first                          # the 85.70 goods crates: a fast run of clacks
        runs = 14 if big else 3
        for j in range(runs):
            put(be, clack(G * 0.0018, 1700 + 40 * k + j), x["t"] + j * (0.85 / runs if big else 0.05))
    for k, x in enumerate(hs["dots"]):
        for j in range(18):
            put(be, tap(G * 0.0009, 2000 + 30 * k + j, 1800.0), x["t"] + j * x.get("dur", 1.0) / 18)
    for k, x in enumerate(hs["tick"]):
        n_ = int(x.get("n", 8))
        d_ = float(x.get("dur", 1.0))
        for j in range(min(n_, 36)):
            put(be, tap(G * 0.0010, 2200 + 40 * k + j, 1200.0), x["t"] + j * d_ / max(1, n_))
    for k, x in enumerate(hs["board"]):
        put(be, board_snd(G * 0.0030, 2500 + k), x["t"] + 0.3)
    for k, x in enumerate(hs["marker"]):
        put(be, marker(G * 0.0018, 2600 + k), x["t"])
    hum, air = hall(N)
    fx[:N] += hum * 0.004 + air * 0.0005
    for buf in (be, fx, ms, mo):
        buf[:len(buf) - N] += buf[N:]
    be_, fx_ = be[:N], fx[:N]
    music = lp(ms[:N], 3000.0) + lp(mo[:N], 5200.0)
    st_ = reverb(music, 1.8, 0.24)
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
        wet = reverb(be_, 0.9, 0.14, 11)[:, 0]          # a big hard hall: a short, bright room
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
          f"(peak {np.abs(be_).max():.3f}, {len(hs['paint'])} paint, {len(hs['label'])} labels, "
          f"{len(hs['crates'])} crate runs, {len(hs['dots'])} dots, {len(hs['tick'])} calendars, {len(hs['board'])} board, "
          f"{len(hs['marker'])} marker)")


if __name__ == "__main__":
    main()
