"""The film's score and its small sounds, synthesised here (nothing to license, no melody from any record): THE
CLIMBING WALL AFTER CLOSING, an empty climbing gym at night.

A steady, hopeful-tense groove in whole bars over the film (so it loops), in E minor: a round synth bass pulsing in
eighths (E - C - G - D, one root a bar), a soft carabiner tick on the off-beat sixteenths, and a muted pluck figure of
our own (E minor pentatonic) that changes every bar. On the fall (line 5: "down about fifty-seven percent") the tick
and the pluck stop and the figure steps DOWN; from line 6 (getting even) it climbs again, and on the long climb
(line 7) and the lesson it opens up an octave. Sub hits on -56.8% and +131% come from scene.py's cues; a small bell
rings on the new record of 2013.

On the EFFECTS bus (merged into audio/sfx.wav, so the voice never ducks it away): a soft squeegee "fff" for every word
of vinyl laid on (band-limited, so it never reads as a noise burst), a short rip of cloth tape for every tag, bar and
tape line, a tiny knock for each hold as the rope reaches it with a rope's rustle along the fall and the climb, the
panel peeling off and landing on the mats, a pulley's whir as a green copy is hoisted, a carabiner clink on the two
records, and the gym's night air (ventilation and a faint 60 Hz hum of the floods) under everything.

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/183_loss_recovery_math/make_score.py   -> audio/score.wav (48 kHz stereo, the film's length)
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


def tick(amp, seed):
    """A carabiner tick: a short bright metallic click (two partials), band-limited."""
    rng = np.random.default_rng(seed)
    n = int(0.05 * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * 3400 * t) * np.exp(-t / 0.005) + 0.5 * np.sin(2 * np.pi * 5100 * t) * np.exp(-t / 0.003)
    x += 0.3 * bp(rng.standard_normal(n), 2000, 6000) * np.exp(-t / 0.002)
    return norm(x, amp)


def pluck(f, amp, seed, dur=0.9):
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for h, g, d in ((1, 1.0, 0.34), (2, 0.45, 0.17), (3, 0.2, 0.09), (4, 0.08, 0.05)):
        x += g * np.sin(2 * np.pi * f * h * t + rng.uniform(0, 6)) * np.exp(-t / d)
    env = np.minimum(1, t / 0.004) * np.minimum(1, (dur - t) / 0.1)
    return norm(lp(x * env, 3000.0), amp)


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


def bell(amp, f0=1318.5):
    """A small bell (E6)."""
    n = int(2.2 * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for k, (r, g, d) in enumerate([(1.0, 1.0, 1.0), (2.76, 0.35, 0.45), (5.4, 0.12, 0.18), (0.5, 0.2, 0.9)]):
        x += g * np.sin(2 * np.pi * f0 * r * t + k) * np.exp(-t / d)
    return norm(lp(x * np.minimum(1, t / 0.001), 7500.0), amp)


def squeegee(amp, seed, dur):
    """Vinyl laid on with a squeegee: a soft, low band of friction with a slight squeak, no energy above 5 kHz."""
    rng = np.random.default_rng(seed)
    dur = max(0.1, dur + 0.05)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 500, 2600)
    x += 0.15 * np.sin(2 * np.pi * (1500 + 300 * t / dur) * t) * np.exp(-t / 0.05)
    env = np.minimum(1, t / 0.015) * np.clip((dur - t) / 0.06, 0, 1)
    return norm(lp(x * env, 4500.0), amp)


def rip(amp, seed, dur=0.22):
    """Cloth tape torn off the roll: a crackle of small clicks over a soft tear, band-limited."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    clicks = (rng.random(n) < 0.03) * rng.uniform(-1, 1, n)
    x = bp(clicks, 900, 5000) * 2.0 + 0.5 * bp(rng.standard_normal(n), 600, 3000)
    env = np.minimum(1, t / 0.01) * np.clip((dur - t) / 0.05, 0, 1)
    return norm(lp(x * env, 5500.0), amp)


def knock(amp, seed, f0=None):
    """A resin hold knocked into place: a short woody knock."""
    rng = np.random.default_rng(seed)
    n = int(0.09 * SR)
    t = np.arange(n) / SR
    f = f0 or rng.uniform(520, 900)
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.018) + 0.5 * np.sin(2 * np.pi * f * 2.3 * t) * np.exp(-t / 0.008)
    x += 0.2 * bp(rng.standard_normal(n), 600, 3000) * np.exp(-t / 0.004)
    return norm(x * np.minimum(1, t / 0.0006), amp)


def rustle(amp, seed, dur):
    """A rope running out: a soft low rustle."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 250, 1800)
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 0.8
    return norm(x * env, amp)


def thud(amp, seed):
    """A panel landing on the crash mats: a soft low thump."""
    rng = np.random.default_rng(seed)
    n = int(0.5 * SR)
    t = np.arange(n) / SR
    f = 70 * (1 + 0.8 * np.exp(-t / 0.03))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.09)
    x += 0.3 * bp(rng.standard_normal(n), 150, 900) * np.exp(-t / 0.04)
    return norm(x * np.minimum(1, t / 0.003), amp)


def whir(amp, seed, dur):
    """A pulley hoisting a panel: a rising whir of a small wheel, filtered."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 180 + 260 * np.clip(t / dur, 0, 1)
    ph = np.cumsum(f) / SR
    x = np.sign(np.sin(2 * np.pi * ph * 6)) * 0.3 + np.sin(2 * np.pi * ph * 3)
    x = lp(x, 1600.0) + 0.3 * bp(rng.standard_normal(n), 300, 1500)
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 0.7
    return norm(x * env, amp)


def clink(amp, seed):
    """A carabiner clipped: two bright metal partials, a short ring."""
    rng = np.random.default_rng(seed)
    n = int(0.6 * SR)
    t = np.arange(n) / SR
    x = sum(g * np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) * np.exp(-t / d)
            for f, g, d in ((2860, 1.0, 0.12), (4180, 0.6, 0.08), (1430, 0.3, 0.2)))
    x[int(0.035 * SR):] += 0.6 * x[: n - int(0.035 * SR)]
    return norm(lp(x * np.minimum(1, t / 0.0008), 7000.0), amp)


def air(n, seed=5):
    """An empty gym at night: a low ventilation hush with a slow swell and the floods' faint 60 Hz hum (whole cycles,
    so it loops)."""
    rng = np.random.default_rng(seed)
    t = np.arange(n) / SR
    T = n / SR
    k = max(1, round(T / 8.0))
    swell = 0.82 + 0.18 * np.sin(2 * np.pi * k * t / T)
    x = bp(rng.standard_normal(n), 80, 600)
    x = x / (np.abs(x).max() + 1e-9) * swell
    hum = sum(g * np.sin(2 * np.pi * 60 * h * t) for h, g in ((1, 1.0), (2, 0.5), (3, 0.25)))
    return x + 0.09 * hum / 1.75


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


# E minor: bass roots a bar each (E2, C2, G2, D2); pluck figures of our own (MIDI, eighth offsets)
BASS = [40, 36, 43, 38]
FIGS = [[(64, 0), (67, 3), (71, 4), (69, 6)],           # E4 G4 B4 A4
        [(64, 0), (67, 2), (72, 4), (71, 6)],           # E4 G4 C5 B4
        [(67, 0), (71, 3), (74, 4), (71, 6)],           # G4 B4 D5 B4
        [(66, 0), (69, 2), (74, 4), (76, 6)]]           # F#4 A4 D5 E5
DOWN = [(76, 0), (74, 2), (71, 4), (69, 6), (67, 8), (64, 10), (62, 12), (59, 14)]   # the fall: steps down
PADS = [52, 48, 55, 50]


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
    f0, f1 = hs["tense"]                                # line 5: the fall
    t_climb = hs["climb"][0] - 0.2
    t_lesson = hs["lesson"]
    for b in range(nbars):
        tb = b * bar
        in_fall = f0 - 0.1 <= tb + bar * 0.5 < f1
        up = tb >= t_climb
        if in_fall:
            put(ms, drone(mf(BASS[b % 4]), 1.0, bar * 1.05, 700 + b) * 0.030, tb)
        else:
            put(ms, bass(mf(BASS[b % 4]), 1.0, 100 + b, bar * 1.02, e8) * 0.048, tb)
        put(ms, pad(mf(PADS[b % 4]), 1.0, bar * 1.1, 300 + b) * (0.015 if up else 0.010), tb)
        for s16 in range(16):
            ts = tb + s16 * bar / 16
            if s16 % 2 == 1 and not (f0 - 0.05 <= ts < f1):
                put(ms, tick(1.0, 500 + 16 * b + s16) * (0.006 if s16 % 4 == 3 else 0.0035), ts)
        for note, off in FIGS[b % 4]:
            tn = tb + off * e8
            if f0 - 0.05 <= tn < f1:
                continue
            put(ms, pluck(mf(note), 1.0, 900 + 10 * b + off) * 0.015 * (1.2 if up else 1.0), tn)
            if up or tn >= t_lesson:
                put(ms, pluck(mf(note + 12), 1.0, 950 + 10 * b + off) * 0.006, tn + e8)
    for k, (note, off) in enumerate(DOWN):              # the fall: the figure steps down under line 5
        tn = f0 + 0.15 + off * (f1 - f0 - 0.4) / 16
        put(ms, pluck(mf(note), 1.0, 1200 + k, 1.2) * 0.014, tn)
    for th in hs["subs"]:
        put(ms, sub(0.075, 41.2), th)
    for tc in hs["chime"]:
        put(ms, bell(0.018), tc)

    # ------------------------------------------------------------ the small sounds (effects bus)
    rng = np.random.default_rng(183)
    for k, (t0, d, size, wipe) in enumerate(hs["vinyl"]):
        put(be, squeegee(0.0040 * min(1.5, 0.45 + size / 800), 1000 + k, d), t0 - 0.02)
    for k, (t0, d) in enumerate(hs["tapes"]):
        put(be, rip(0.0060, 2000 + k, min(0.4, max(0.16, d + 0.05))), t0 - 0.01)
    for k, t0 in enumerate(hs["holds"]):
        put(be, knock(0.0045 * rng.uniform(0.6, 1.0), 3000 + k), t0)
    for k, (a, b_) in enumerate((hs["fall"], hs["climb"])):
        put(be, rustle(0.0040, 3500 + k, b_ - a + 0.2), a - 0.05)
    for k, (t0, d) in enumerate(hs["peels"]):
        put(be, rip(0.0110, 3700 + k, 0.35), t0 - 0.02)
        put(be, thud(0.030, 3750 + k), t0 + d * 0.85)
    for k, (t0, d) in enumerate(hs["rises"]):
        put(be, whir(0.0080, 3800 + k, d + 0.05), t0)
        put(be, knock(0.010, 3850 + k, 300.0), t0 + d)
    for k, tc in enumerate(hs["clink"]):
        put(be, clink(0.0080, 3900 + k), tc)
    fx[:N] += air(N) * 0.0030
    for buf in (be, fx, ms):
        buf[:len(buf) - N] += buf[N:]
    be_, fx_ = be[:N], fx[:N]
    music = lp(ms[:N], 9000.0)
    st_ = reverb(music, 1.5, 0.22)
    st_ += reverb(fx_, 1.0, 0.2, 9)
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
        wet = reverb(be_, 0.7, 0.16, 11)[:, 0]          # a little of the gym's hall on the small sounds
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
