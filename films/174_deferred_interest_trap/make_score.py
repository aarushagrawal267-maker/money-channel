"""The film's score and its room, synthesised here (nothing to license, no melody from any record): THE BEAD RUG, a
work rug in morning light.

A minor turning to C major for the lesson, about 88 bpm (a whole number of bars over the film). A soft felt piano
plays a patient broken-chord ostinato (hammer felt, quick decay, a little room), a warm pad holds the harmony
(Am, F, C, G; the lesson C, G, Am, F), and a celesta-like glass bell answers now and then, brighter in the lesson.
A low muted pulse runs under the payments and the reveal (the clock of the twelve months). The rug itself is the
percussion, on the EFFECTS bus so the voice never ducks it away: the 400 gold beads clatter into their tray row by
row, every month's 25 beads lift off with a small glassy rattle, the red beads gathering under the frosted lid are
heard as muffled ticks, and the lesson's 11 handfuls rattle off quicker. Sub hits on the hook, the +$65 and 30.14%;
the last bar rests so the loop falls back into the hook.

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/174_deferred_interest_trap/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
                                                                  + the bead sounds merged into audio/sfx.wav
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
BPM = 88.0
A2 = 110.0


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


def tink(amp, seed, muffled=False):
    """A glass bead touching glass or wood: two close bright resonances, a click, very short."""
    rng = np.random.default_rng(seed)
    n = int(0.09 * SR)
    t = np.arange(n) / SR
    f1 = rng.uniform(2600, 4200) if not muffled else rng.uniform(900, 1500)
    f2 = f1 * rng.uniform(1.45, 1.62)
    x = np.sin(2 * np.pi * f1 * t) * np.exp(-t / 0.010) + 0.5 * np.sin(2 * np.pi * f2 * t + rng.uniform(0, 6)) \
        * np.exp(-t / 0.006)
    click = rng.standard_normal(n) * np.exp(-t / 0.0012)
    x = x + 0.35 * (bp(click, 2000, 9000) if not muffled else bp(click, 400, 2500))
    if muffled:
        x = lp(x, 1800.0)
    return norm(x * np.minimum(1, t / 0.0005), amp)


def rattle(amp, seed, n_tinks=7, spread=0.14, muffled=False):
    rng = np.random.default_rng(seed)
    out = np.zeros(int((spread + 0.12) * SR))
    for k in range(n_tinks):
        i = int(rng.uniform(0, spread) * SR)
        s = tink(rng.uniform(0.5, 1.0), seed * 31 + k, muffled)
        out[i:i + len(s)] += s
    return norm(out, amp)


def sub(amp, f0=44.0, decay=0.28):
    n = int(1.1 * SR)
    t = np.arange(n) / SR
    f = f0 + 34 * np.exp(-t / 0.035)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / decay)
    return norm(lp(x, 300.0), amp)


def pulse(amp, seed):
    """A low muted thump (a felt mallet on a big drum, far off): the months ticking by."""
    rng = np.random.default_rng(seed)
    n = int(0.35 * SR)
    t = np.arange(n) / SR
    f = 62 + 30 * np.exp(-t / 0.02)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.09)
    x += 0.15 * bp(rng.standard_normal(n), 80, 600) * np.exp(-t / 0.02)
    return norm(lp(x, 500.0), amp)


def felt_piano(f, amp, seed, dur=2.2):
    """A felt-damped piano note: warm partials, the higher ones dying fast, a soft hammer thump, a slow release."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for k in range(1, 9):
        a = k ** -1.6
        dec = 1.6 / (1 + 0.55 * (k - 1))
        x += a * np.sin(2 * np.pi * f * k * (1 + 0.0003 * k * k) * t + rng.uniform(0, 6)) * np.exp(-t / dec)
    thump = lp(rng.standard_normal(n), 900.0) * np.exp(-t / 0.012) * 0.15
    env = np.minimum(1, t / 0.006)
    return norm(lp((x + thump) * env, 3200.0), amp)


def celesta(f, amp, seed, dur=1.6):
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.55) + 0.25 * np.sin(2 * np.pi * f * 4.0 * t + rng.uniform(0, 6)) \
        * np.exp(-t / 0.12) + 0.08 * np.sin(2 * np.pi * f * 6.8 * t) * np.exp(-t / 0.05)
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


def room(n, seed=5):
    """A quiet room in the morning: soft air, a far hum (whole cycles: it loops)."""
    rng = np.random.default_rng(seed)
    t = np.arange(n) / SR
    T = n / SR
    k = max(1, round(T / 9.0))
    swell = 0.85 + 0.15 * np.sin(2 * np.pi * k * t / T)
    x = bp(rng.standard_normal(n), 120, 2400)
    x = x / (np.abs(x).max() + 1e-9) * swell
    x += 0.03 * np.sin(2 * np.pi * 60 * t)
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


AEOL = [1.0, 9 / 8, 6 / 5, 4 / 3, 3 / 2, 8 / 5, 9 / 5]                # A B C D E F G


def note(deg, octv):
    return A2 * AEOL[deg % 7] * 2 ** (octv - 2 + deg // 7)


TRAP = [(0, 2, 4), (-2, 0, 2), (2, 4, 6), (-1, 1, 3)]                   # Am, F, C, G (degrees from A)
LESSON = [(2, 4, 6), (-1, 1, 3), (0, 2, 4), (-2, 0, 2)]                  # C, G, Am, F
FIG = [0, 2, 1, 2, 0, 2, 1, 3]                                           # broken-chord order (3 = octave of root)


def main():
    doc = engine.Doc(HERE)
    spec = importlib.util.spec_from_file_location("scene", HERE / "scene.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    film = m.build_film(doc)
    T = m.Timing(doc)
    L, E = T.L, T.E
    hs = film._hits_sound
    dur = doc.duration
    N = int(round(dur * SR))
    nbars = max(4, int(round(dur / (4 * 60 / BPM))))
    bar = dur / nbars
    t_ex, t_reveal, t_br, t_lesson = hs["sections"]
    pad_ = int(6 * SR)
    ms, bs, fx = (np.zeros(N + pad_) for _ in range(3))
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

    def bnote(deg, octv):
        if deg < 0:
            return note(deg + 7, octv - 1)
        return note(deg, octv)

    cache = {}

    def fp(f, seed):
        k = round(f, 2)
        if k not in cache:
            cache[k] = felt_piano(f, 1.0, seed)
        return cache[k]

    last = nbars - 1
    for b in range(nbars):
        t0 = b * bar
        lesson = t0 >= t_lesson - 0.3
        ch = (LESSON if lesson else TRAP)[b % 4]
        if b == last:
            continue                                    # the last bar rests (the loop)
        put(ms, pad([bnote(d, 3) for d in ch], bar + 0.9, 0.022 if not lesson else 0.028,
                    720.0 if not lesson else 980.0, b), t0 - 0.2)
        busy = t_ex - 0.3 <= t0 < t_br - 0.3
        steps = 8
        for q in range(steps):
            if not busy and q % 2:
                continue
            te = t0 + q * bar / steps
            idx = FIG[q % 8]
            deg = ch[idx] if idx < 3 else ch[0] + 7
            g = 0.010 if near_start(te) else 0.016
            put(ms, fp(bnote(deg, 4), b * 8 + q) * g, te)
        if lesson or b % 2 == 1:                        # the glass bell answers
            deg = ch[2] + 7
            put(ms, celesta(bnote(deg, 5), 1.0, 900 + b) * (0.009 if not lesson else 0.012), t0 + bar * 0.62)
    # the low pulse of the twelve months: from the payments to the reveal
    t_p0, t_p1 = hs["paid"] - 2.0, hs["i65"]
    beat = 60.0 / BPM
    k = 0
    tt = (int(t_p0 / beat) + 1) * beat
    pul = pulse(1.0, 77)
    while tt < t_p1:
        put(bs, pul * (0.035 if not near_start(tt) else 0.025), tt)
        tt += beat
        k += 1
    # the room, all film long (wraps)
    fx[:N] += room(N) * 0.004
    # hits
    put(bs, sub(0.10, 40.0), hs["hook"] - 0.02)
    put(bs, sub(0.08, 44.0), hs["i65"] - 0.02)
    put(bs, sub(0.06, 42.0), hs["r30"] - 0.02)
    # the beads, on the EFFECTS bus
    be = np.zeros(N + pad_)
    rng = np.random.default_rng(174)
    rows = [rattle(1.0, 100 + i, n_tinks=6, spread=0.05) for i in range(10)]
    for i, tb in enumerate(film._beads_in):
        put(be, rows[i % len(rows)] * 0.05 * rng.uniform(0.8, 1.1), tb + 0.05)
    outs = [rattle(1.0, 300 + i, n_tinks=8, spread=0.10) for i in range(8)]
    for i, tb in enumerate(film._beads_out):
        g = 0.045 if near_start(tb + 0.05) else 0.07
        put(be, outs[i % len(outs)] * g * rng.uniform(0.85, 1.1), tb)
    muff = [rattle(1.0, 500 + i, n_tinks=4, spread=0.06, muffled=True) for i in range(6)]
    for i, tb in enumerate(film._red_in):
        put(be, muff[i % len(muff)] * 0.05 * rng.uniform(0.8, 1.1), tb + 0.03)
    be[:len(be) - N] += be[N:]
    be = be[:N]
    music = lp(ms + bs, 9000.0)
    music[:len(music) - N] += music[N:]
    fx[:len(fx) - N] += fx[N:]
    music, fx = music[:N], fx[:N]
    st = reverb(music, 2.2, 0.28)
    st += reverb(fx, 0.9, 0.12, 9)
    st *= 0.5 / max(np.abs(st).max(), 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    # merge the bead sounds into the effects track: build_sfx.py writes sfx.wav (24-bit PCM); keep its own copy as
    # sfx_base.wav so that running this script twice never adds them twice
    sfx, base = HERE / "audio" / "sfx.wav", HERE / "audio" / "sfx_base.wav"
    if sfx.exists() and (not base.exists() or sfx.stat().st_mtime > base.stat().st_mtime + 1.0):
        base.write_bytes(sfx.read_bytes())
    if base.exists():
        x, ch, sr_, sw = read_wav(base)                  # build_sfx.py writes 24-bit PCM: read it as such
        assert sr_ == SR, sr_
        ber = np.zeros((len(x), ch))
        k_ = min(len(x), len(be))
        ber[:k_] = be[:k_, None]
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
    print("score:", out, f"{dur:.2f} s, {nbars} bars of {bar:.3f} s, {len(film._beads_in)} bead rows in, "
          f"{len(film._beads_out)} handfuls out, {len(film._red_in)} red ticks -> sfx.wav")


if __name__ == "__main__":
    main()
