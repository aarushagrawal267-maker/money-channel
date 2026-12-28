"""The film's score and its room, synthesised here (nothing to license, no melody from any record): THE BOX OFFICE
AFTER THE LAST SHOW, a cinema box-office counter at night.

D minor for the hook and 2006 (Dm, Bb, F, C), F major from the twist (F, C, Dm, Bb), about 84 bpm (a whole number
of bars over the film). A soft electric piano (a tine bell over a warm fundamental) plays a slow late-night figure, a
round plucked bass walks the roots, a warm pad holds the harmony, and a vibraphone-like bell answers now and then;
from the twist a brushed snare swishes softly on 2 and 4. The last bar rests so the loop falls back into the hook.
The booth itself, on the EFFECTS bus so the voice never ducks it away: the ticket rolls rattle as the six strips are
pulled out (one paper tick per perforation), the changeable letters click into the letterboards one by one, the china
marker squeaks across the 36 lots, and the room hums (the lightbox, a far projector, the air), in whole cycles so it
loops. Sub hits on 'sixty' and 'thirty-six'.

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/175_youtube_1_65_billion/make_score.py   -> audio/score.wav (48 kHz stereo, the film's length)
                                                             + the booth sounds merged into audio/sfx.wav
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
BPM = 84.0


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
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / 1.4)
    x += 0.35 * np.sin(2 * np.pi * 2 * f * t + rng.uniform(0, 6)) * np.exp(-t / 0.7)
    x += 0.22 * np.sin(2 * np.pi * 7.1 * f * t + rng.uniform(0, 6)) * np.exp(-t / 0.05)
    x *= 1 + 0.06 * np.sin(2 * np.pi * 4.6 * t)
    env = np.minimum(1, t / 0.004) * np.minimum(1, (dur - t) / 0.3)
    return norm(lp(x * env, 4200.0), amp)


def pluck_bass(f, amp, seed, dur=1.3):
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.55) + 0.30 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t / 0.25)
    x += 0.08 * lp(rng.standard_normal(n), 700.0) * np.exp(-t / 0.015)
    env = np.minimum(1, t / 0.006) * np.minimum(1, (dur - t) / 0.2)
    return norm(lp(x * env, 900.0), amp)


def vibes(f, amp, seed, dur=2.0):
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.9) + 0.18 * np.sin(2 * np.pi * f * 3.9 * t + rng.uniform(0, 6)) \
        * np.exp(-t / 0.15)
    x *= 1 + 0.10 * np.sin(2 * np.pi * 5.2 * t)
    return norm(x * np.minimum(1, t / 0.002), amp)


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


def brush(amp, seed):
    """A brushed snare swish: soft band-passed noise, a slow attack and a slower release."""
    rng = np.random.default_rng(seed)
    n = int(0.32 * SR)
    t = np.arange(n) / SR
    env = np.minimum(1, t / 0.03) * np.exp(-t / 0.09)
    return norm(bp(rng.standard_normal(n), 1800, 9000) * env, amp)


def sub(amp, f0=44.0, decay=0.28):
    n = int(1.1 * SR)
    t = np.arange(n) / SR
    f = f0 + 34 * np.exp(-t / 0.035)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / decay)
    return norm(lp(x, 300.0), amp)


# ------------------------------------------------------------------ the booth's own sounds
def paper_tick(amp, seed):
    """One perforation passing the roll's edge: a dry paper click."""
    rng = np.random.default_rng(seed)
    n = int(0.03 * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 1500, 7000) * np.exp(-t / 0.004)
    return norm(x, amp)


def paper_slide(amp, seed, dur):
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    env = np.minimum(1, t / 0.03) * np.exp(-t / (dur * 0.45))
    return norm(bp(rng.standard_normal(n), 900, 5000) * env, amp)


def letter_click(amp, seed):
    """A plastic changeable letter pressed into the groove: a small hollow click with a plastic body tone."""
    rng = np.random.default_rng(seed)
    n = int(0.05 * SR)
    t = np.arange(n) / SR
    f = rng.uniform(1700, 2400)
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.006) + 0.6 * bp(rng.standard_normal(n), 2500, 9000) \
        * np.exp(-t / 0.0015)
    x += 0.4 * np.sin(2 * np.pi * rng.uniform(380, 520) * t) * np.exp(-t / 0.012)
    return norm(x, amp)


def squeak(amp, seed):
    """A china marker dragged across a ticket: a short waxy squeak."""
    rng = np.random.default_rng(seed)
    n = int(0.07 * SR)
    t = np.arange(n) / SR
    f = rng.uniform(1300, 1900) * (1 + 0.15 * t / 0.07)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / 0.07) ** 2
    x += 0.3 * bp(rng.standard_normal(n), 2000, 6000) * np.sin(np.pi * t / 0.07)
    return norm(x, amp)


def room(n, seed=5):
    """The box office after closing: soft air, the lightbox hum and a far projector's flutter (whole cycles)."""
    rng = np.random.default_rng(seed)
    t = np.arange(n) / SR
    T = n / SR
    k = max(1, round(T / 9.0))
    swell = 0.85 + 0.15 * np.sin(2 * np.pi * k * t / T)
    x = bp(rng.standard_normal(n), 120, 2400)
    x = x / (np.abs(x).max() + 1e-9) * swell
    hum_f = round(120 * T) / T
    x += 0.020 * np.sin(2 * np.pi * hum_f * t) + 0.008 * np.sin(2 * np.pi * 2 * hum_f * t)
    flut_f = round(24 * T) / T
    whirr = bp(rng.standard_normal(n), 300, 1600) * (0.6 + 0.4 * np.sin(2 * np.pi * flut_f * t))
    x += 0.25 * whirr / (np.abs(whirr).max() + 1e-9)
    return x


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


# D minor: Dm, Bb, F, C; from the twist F major: F, C, Dm, Bb (MIDI notes of the triads, root first)
THEN = [(50, 53, 57), (46, 50, 53), (53, 57, 60), (48, 52, 55)]
NOW = [(53, 57, 60), (48, 52, 55), (50, 53, 57), (46, 50, 53)]
FIG = [0, 1, 2, 1, 3, 2, 1, 2]                                           # 3 = the octave of the root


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
    t_bet, t_stock, t_now, t_lesson = hs["sections"]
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
        now = t0 >= t_now - 0.4
        ch = (NOW if now else THEN)[b % 4]
        if b == last:
            continue                                    # the last bar rests (the loop)
        put(ms, pad([mf(n_) for n_ in ch], bar + 0.9, 0.020 if not now else 0.026, 700.0 if not now else 950.0, b),
            t0 - 0.2)
        put(bs, pluck_bass(mf(ch[0] - 12), 1.0, 40 + b) * 0.05, t0)
        put(bs, pluck_bass(mf(ch[0] - 12 + (7 if b % 2 else 12)), 1.0, 60 + b) * 0.032, t0 + 2 * beat)
        busy = t_bet - 0.3 <= t0
        for q in range(8):
            if not busy and q % 2:
                continue
            te = t0 + q * bar / 8
            idx = FIG[q]
            n_ = ch[idx] + 12 if idx < 3 else ch[0] + 24
            g = 0.009 if near_start(te) else 0.014
            put(ms, ep(mf(n_), b * 8 + q) * g, te)
        if b % 2 == 1 or now:
            put(ms, vibes(mf(ch[2] + 24), 1.0, 900 + b) * (0.008 if not now else 0.011), t0 + bar * 0.62)
        if now and t0 < t_lesson + 6:
            for q in (1, 3):
                put(bs, brush(1.0, 700 + 4 * b + q) * (0.018 if not near_start(t0 + q * beat) else 0.010),
                    t0 + q * beat)
    # the room, all film long (wraps)
    fx[:N] += room(N) * 0.0045
    # hits
    put(bs, sub(0.09, 42.0), hs["sixty"] - 0.02)
    put(bs, sub(0.06, 44.0), hs["lots"] + 0.33)
    # the booth, on the EFFECTS bus: the six strips pulled from their rolls (a paper tick per perforation)
    for k, (tp, tb) in enumerate(zip(hs["pull"], hs["back"])):
        put(be, paper_slide(0.03, 200 + k, 0.45), tp)
        for j in range(10):
            u = 1 - (1 - (j + 1) / 10.5) ** 0.5                # the strip decelerates (ease out): ticks spread out
            put(be, paper_tick(0.035, 300 + 10 * k + j), tp + 0.42 * u)
        put(be, paper_slide(0.010, 260 + k, 0.6), tb)        # wound back (off screen): faint
    # the changeable letters, one click each
    rng = np.random.default_rng(175)
    for it in film.items:
        if isinstance(it, m.LetterBoard):
            for i, row in enumerate(it.rows):
                for t0_, text, g in ((row.get("t"), row["text"], 0.030), (row.get("ph_from"), row.get("ph") or "", 0.026),
                                     (row.get("t_back"), row.get("ph") or "", 0.012)):
                    if t0_ is None or t0_ <= 0:
                        continue
                    for k_, ch_ in enumerate(text):
                        if ch_ != " ":
                            put(be, letter_click(g * rng.uniform(0.75, 1.1), 1000 + 37 * i + k_), t0_ + 0.018 * k_)
        if isinstance(it, m.LotBands):
            step = it.dur / (it.k_full + 1)
            for k_ in range(1, it.k_full + 1):
                put(be, squeak(0.016 * rng.uniform(0.7, 1.1), 2000 + k_), it.t_in + k_ * step)
    for buf in (be, fx):
        buf[:len(buf) - N] += buf[N:]
    be_, fx_ = be[:N], fx[:N]
    music = lp(ms + bs, 9000.0)
    music[:len(music) - N] += music[N:]
    music = music[:N]
    st = reverb(music, 2.0, 0.26)
    st += reverb(fx_, 0.9, 0.12, 9)
    st *= 0.5 / max(np.abs(st).max(), 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    # merge the booth sounds into the effects track: build_sfx.py writes sfx.wav (24-bit PCM); keep its own copy as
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
    print("score:", out, f"{dur:.2f} s, {nbars} bars of {bar:.3f} s; booth sounds -> sfx.wav (peak "
          f"{np.abs(be_).max():.3f})")


if __name__ == "__main__":
    main()
