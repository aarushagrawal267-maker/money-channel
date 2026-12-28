"""The film's score and its room, synthesised here (nothing to license, no melody from any record): THE CONTROL ROOM
AFTER THE SESSION, a recording console at night.

A minor while the years pile up (Am, F, C, G), C major from the first profit (C, G, Am, F), 90 bpm (a whole number
of bars over the film). A soft electric piano plays a slow late-night figure, a round sine bass holds the roots, a
warm pad the harmony; from the first profit a soft kick on 1 and 3 and a brushed rim on 2 and 4 (low, never over the
voice). The last bar rests so the loop falls back into the hook.
The console itself, on the EFFECTS bus so the voice never ducks it away: every fader move gets the friction of a
long-throw fader (its length = the move), the SEND knob clicks through its detents (one per LED of the ring it
lights), the LED panels tick row by row as they fill, the LINK button clunks off; and the room breathes (the air
handling, a faint mains hum, a far tape machine's hiss), in whole cycles so it loops. Sub hits on the first profit
('profit', line 1) and on 'doubled'.

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/176_spotify_18_years_profit/make_score.py   -> audio/score.wav (48 kHz stereo, the film's length)
                                                                + the console sounds merged into audio/sfx.wav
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
BPM = 90.0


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
def epiano(f, amp, seed, dur=2.4):
    """A soft electric piano: a warm fundamental and second partial, a tine 'bell' that dies fast, a slow tremolo."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / 1.3)
    x += 0.32 * np.sin(2 * np.pi * 2 * f * t + rng.uniform(0, 6)) * np.exp(-t / 0.6)
    x += 0.18 * np.sin(2 * np.pi * 7.0 * f * t + rng.uniform(0, 6)) * np.exp(-t / 0.045)
    x *= 1 + 0.07 * np.sin(2 * np.pi * 5.0 * t)
    env = np.minimum(1, t / 0.004) * np.minimum(1, (dur - t) / 0.3)
    return norm(lp(x * env, 3800.0), amp)


def sine_bass(f, amp, dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) + 0.18 * np.sin(2 * np.pi * 2 * f * t)
    env = np.minimum(1, t / 0.02) * np.exp(-t / (dur * 0.9)) * np.minimum(1, (dur - t) / 0.15)
    return norm(lp(x * env, 600.0), amp)


def pad(freqs, dur, amp, bright=800.0, seed=0):
    """A slow soft pad: detuned saw-like partials (1/k) through a low-pass that opens a little and closes."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for f in freqs:
        for k in range(1, 8):
            for d in (0.996, 1.0, 1.004):
                x += np.sin(2 * np.pi * f * k * d * t + rng.uniform(0, 6)) / k
    env = np.minimum(1, t / 0.9) * np.minimum(1, (dur - t) / 1.0)
    lo = lp(x, bright)
    hi = lp(x, bright * 2.2)
    sw = 0.5 - 0.5 * np.cos(2 * np.pi * np.minimum(1, t / max(1e-3, dur)))
    return norm((lo * (1 - 0.4 * sw) + hi * 0.4 * sw) * env, amp)


def kick(amp):
    n = int(0.45 * SR)
    t = np.arange(n) / SR
    f = 46 + 70 * np.exp(-t / 0.03)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.16)
    return norm(lp(x, 220.0), amp)


def rim(amp, seed):
    """A soft brushed rim: a short woody tone and a little band-passed brush."""
    rng = np.random.default_rng(seed)
    n = int(0.22 * SR)
    t = np.arange(n) / SR
    x = 0.7 * np.sin(2 * np.pi * 820 * t) * np.exp(-t / 0.012)
    x += bp(rng.standard_normal(n), 1500, 6500) * np.minimum(1, t / 0.02) * np.exp(-t / 0.06)
    return norm(x, amp)


def sub(amp, f0=44.0, decay=0.30):
    n = int(1.1 * SR)
    t = np.arange(n) / SR
    f = f0 + 34 * np.exp(-t / 0.035)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / decay)
    return norm(lp(x, 300.0), amp)


# ------------------------------------------------------------------ the console's own sounds
def friction(amp, seed, dur):
    """A long-throw fader drawn along its rail: a soft band of noise with a faint felt whistle, swelling with the
    move's speed (ease in, ease out)."""
    rng = np.random.default_rng(seed)
    n = max(1, int(dur * SR))
    t = np.arange(n) / SR
    speed = np.sin(np.pi * np.clip(t / max(1e-3, dur), 0, 1)) ** 1.5
    x = bp(rng.standard_normal(n), 350, 2400)
    x += 0.25 * np.sin(2 * np.pi * rng.uniform(900, 1300) * t) * bp(rng.standard_normal(n), 20, 200)
    return norm(x * speed, amp)


def detent(amp, seed):
    """One click of a stepped knob: a tiny metal tick with a low body."""
    rng = np.random.default_rng(seed)
    n = int(0.03 * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 2000, 7000) * np.exp(-t / 0.002)
    x += 0.5 * np.sin(2 * np.pi * rng.uniform(600, 800) * t) * np.exp(-t / 0.006)
    return norm(x, amp)


def clunk(amp, seed):
    """A console push button: a plastic click and the switch's low thunk."""
    rng = np.random.default_rng(seed)
    n = int(0.08 * SR)
    t = np.arange(n) / SR
    x = 0.8 * np.sin(2 * np.pi * 180 * t) * np.exp(-t / 0.012)
    x += 0.5 * bp(rng.standard_normal(n), 1200, 5000) * np.exp(-t / 0.003)
    return norm(x, amp)


def room(n, seed=5):
    """The control room after the session: the air handling, a faint mains hum, a far tape machine's hiss (whole
    cycles over the film, so it loops)."""
    rng = np.random.default_rng(seed)
    t = np.arange(n) / SR
    T = n / SR
    k = max(1, round(T / 10.0))
    swell = 0.88 + 0.12 * np.sin(2 * np.pi * k * t / T)
    air = bp(rng.standard_normal(n), 60, 900)
    air = air / (np.abs(air).max() + 1e-9) * swell
    hum_f = round(50 * T) / T
    air += 0.03 * np.sin(2 * np.pi * hum_f * t) + 0.012 * np.sin(2 * np.pi * 3 * hum_f * t)
    hiss = bp(rng.standard_normal(n), 3000, 9000)
    air += 0.06 * hiss / (np.abs(hiss).max() + 1e-9)
    return air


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


# A minor: Am, F, C, G; from the first profit C major: C, G, Am, F (MIDI triads, root first)
THEN = [(57, 60, 64), (53, 57, 60), (48, 52, 55), (55, 59, 62)]
NOW = [(48, 52, 55), (55, 59, 62), (57, 60, 64), (53, 57, 60)]
FIG = [0, 2, 1, 2, 3, 2, 1, 2]                                           # 3 = the octave of the root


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
    nbars = max(4, int(round(dur / (4 * 60 / BPM))))
    bar = dur / nbars
    t_why, t_fix, t_now, t_lesson = hs["sections"]
    pad_ = int(6 * SR)
    ms, bs, fx, be = (np.zeros(N + pad_) for _ in range(4))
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

    cache = {}

    def ep(f, seed):
        k = round(f, 2)
        if k not in cache:
            cache[k] = epiano(f, 1.0, seed)
        return cache[k]

    last = nbars - 1
    beat = bar / 4
    for b in range(nbars):
        t0 = b * bar
        now = t0 >= t_now - 0.5
        ch = (NOW if now else THEN)[b % 4]
        if b == last:
            continue                                    # the last bar rests (the loop)
        put(ms, pad([mf(n_) for n_ in ch], bar + 0.9, 0.019 if not now else 0.025, 650.0 if not now else 950.0, b),
            t0 - 0.2)
        put(bs, sine_bass(mf(ch[0] - 24), 0.05, bar * 0.95), t0)
        busy = t0 >= t_why - 0.3
        for q in range(8):
            if not busy and q % 2:
                continue
            te = t0 + q * bar / 8
            idx = FIG[q]
            n_ = ch[idx] + 12 if idx < 3 else ch[0] + 24
            g = 0.008 if near_start(te) else 0.013
            put(ms, ep(mf(n_), b * 8 + q) * g, te)
        if now:
            for q in (0, 2):
                put(bs, kick(1.0) * 0.045, t0 + q * beat)
            for q in (1, 3):
                put(bs, rim(1.0, 700 + 4 * b + q) * (0.012 if not near_start(t0 + q * beat) else 0.007), t0 + q * beat)
    # the room, all film long (wraps)
    fx[:N] += room(N) * 0.0050
    # hits
    for th in hs["subs"]:
        put(bs, sub(0.085, 42.0), th)
    # the console, on the EFFECTS bus
    rng = np.random.default_rng(176)
    for k_, it in enumerate(film.items):
        if isinstance(it, m.Fader):
            for j, (t0_, d_, p1) in enumerate(it.moves):
                if t0_ > 0:
                    put(be, friction(0.022, 300 + 10 * k_ + j, d_ + 0.05), t0_)
        if isinstance(it, m.Knob):
            for (t0_, d_, f1) in it.moves:
                steps = int(round(f1 * (it.n - 1)))
                for s_ in range(1, steps + 1):
                    u = s_ / steps                       # ease-in-out: invert the move's curve for each detent
                    lo_, hi_ = 0.0, 1.0
                    for _ in range(30):
                        mid_ = (lo_ + hi_) / 2
                        if engine.ease_in_out(mid_) < u:
                            lo_ = mid_
                        else:
                            hi_ = mid_
                    put(be, detent(0.020 * rng.uniform(0.8, 1.1), 900 + s_), t0_ + d_ * lo_)
        if isinstance(it, m.LedPanel):
            for r_ in range(it.rows):
                u = (r_ + 1) / it.rows
                lo_, hi_ = 0.0, 1.0
                for _ in range(30):
                    mid_ = (lo_ + hi_) / 2
                    if engine.ease_in_out(mid_) < u:
                        lo_ = mid_
                    else:
                        hi_ = mid_
                put(be, detent(0.010 * rng.uniform(0.8, 1.1), 1500 + 37 * k_ + r_), it.tf + it.fd * lo_)
        if isinstance(it, m.Button):
            for (tl_, rgb) in it.lit:
                if tl_ > 0:
                    put(be, clunk(0.035, 2000 + k_), tl_)
    for buf in (be, fx):
        buf[:len(buf) - N] += buf[N:]
    be_, fx_ = be[:N], fx[:N]
    music = lp(ms + bs, 9000.0)
    music[:len(music) - N] += music[N:]
    music = music[:N]
    st = reverb(music, 2.0, 0.24)
    st += reverb(fx_, 0.9, 0.12, 9)
    st *= 0.5 / max(np.abs(st).max(), 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    # merge the console sounds into the effects track: build_sfx.py writes sfx.wav (24-bit PCM); keep its own copy as
    # sfx_base.wav so that running this script twice never adds them twice
    sfx, base = HERE / "audio" / "sfx.wav", HERE / "audio" / "sfx_base.wav"
    if sfx.exists() and (not base.exists() or sfx.stat().st_mtime > base.stat().st_mtime + 1.0):
        base.write_bytes(sfx.read_bytes())
    if base.exists():
        x, ch, sr_, sw = read_wav(base)                  # build_sfx.py writes 24-bit PCM: read it as such
        assert sr_ == SR, sr_
        ber = np.zeros((len(x), ch))
        k_ = min(len(x), len(be_))
        ber[:k_] = be_[:k_, None]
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
    print("score:", out, f"{dur:.2f} s, {nbars} bars of {bar:.3f} s; console sounds -> sfx.wav (peak "
          f"{np.abs(be_).max():.3f})")


if __name__ == "__main__":
    main()
