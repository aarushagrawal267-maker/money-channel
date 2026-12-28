"""The film's score and its air, synthesised here (nothing to license, no melody from any record): THE DEPARTURES
HALL AT 3 A.M., an airport hall after the last flight.

C minor, about 90 bpm (a whole number of bars over the film). Under everything the hall: the air handling (a low,
steady band of noise with a faint hum), and once, under the pull-back, a far-off jet rolling out. A soft pad holds
the harmony (C minor, A-flat, E-flat, B-flat); a quiet bell-like electric piano plays a sparse figure on the
off-beats. The split flaps are the star: every module that flips makes a small double click (release and landing),
so a row clatters left to right; the 10,000-flap wall clatters as a dense wave that sweeps with the picture. Sub hits
on 64.66%, 4.2%, 9 of 10 and 40%; a soft two-tone hall chime between the giants and 1989 (the board changes era);
the last bar rests so the loop falls back into the hook.

  hook, wall (lines 1-3)     air, pad, a sub hit on 64.66%; the refresh wave and the people wave clatter
  list (4-6)                 the rows flip in (clicks), the wall flips back
  giants (7-10)              the piano figure doubles; clicks for the top-10 names and countries; the flap blocks
  1989, lesson (11-14)       the chime, the 1989 wave, warm chords for the lesson, the wall flips back; a far jet

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/172_us_64_percent_world_stocks/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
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
C2 = 65.406                       # C2 (Hz)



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


def flap_click(amp, seed):
    """One split-flap module turning over: a bright tick as the flap is released, a softer one as it lands on the
    stop ~25 ms later, a little body thump."""
    rng = np.random.default_rng(seed)
    n = int(0.09 * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for t0, a, f in ((0.0, 1.0, rng.uniform(2600, 3400)), (rng.uniform(0.020, 0.030), 0.7, rng.uniform(1700, 2300))):
        i = int(t0 * SR)
        tt = t[: n - i]
        burst = bp(rng.standard_normal(n - i), 1200, 7000) * np.exp(-tt / 0.0025)
        ring = np.sin(2 * np.pi * f * tt) * np.exp(-tt / 0.006)
        x[i:] += a * (burst + 0.5 * ring)
    x += 0.35 * np.sin(2 * np.pi * 180 * t) * np.exp(-t / 0.012)
    return norm(x, amp)


def sub(amp, f0=44.0, decay=0.28):
    n = int(1.1 * SR)
    t = np.arange(n) / SR
    f = f0 + 34 * np.exp(-t / 0.035)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / decay)
    return norm(lp(x, 300.0), amp)


def bell(f, amp, seed, dur=2.4):
    """A soft electric-piano / bell tone: a sine with a decaying octave and an inharmonic glint."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = (np.sin(2 * np.pi * f * t) * np.exp(-t / 1.1) + 0.35 * np.sin(2 * np.pi * 2 * f * t + rng.uniform(0, 6))
         * np.exp(-t / 0.35) + 0.12 * np.sin(2 * np.pi * 3.98 * f * t) * np.exp(-t / 0.12))
    return norm(x * np.minimum(1, t / 0.004), amp)


def chime(amp):
    """The hall's two-tone announcement chime (a rising then falling pair of soft bells)."""
    a = bell(659.25, 1.0, 71, 2.2)                     # E5
    b = bell(523.25, 1.0, 72, 2.6)                     # C5
    n = int(3.2 * SR)
    out = np.zeros(n)
    out[: len(a)] += a
    i = int(0.42 * SR)
    out[i: i + len(b)] += b[: n - i]
    return norm(lp(out, 5000.0), amp)


def pad(freqs, dur, amp, bright=900.0, seed=0):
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


def air(n, seed=5):
    """The hall's air handling: a steady low band of noise, a faint hum, slow breathing (whole cycles: it loops)."""
    rng = np.random.default_rng(seed)
    t = np.arange(n) / SR
    T = n / SR
    k = max(1, round(T / 9.0))
    swell = 0.85 + 0.15 * np.sin(2 * np.pi * k * t / T)
    x = bp(rng.standard_normal(n), 60, 420)
    x = x / (np.abs(x).max() + 1e-9) * swell
    x += 0.10 * np.sin(2 * np.pi * 120 * t) + 0.05 * np.sin(2 * np.pi * 240 * t)
    return x


def jet(dur, amp, seed=9):
    """A far-off jet rolling out on a runway: a low roar that swells and fades, with a faint whine."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 2
    x = lp(rng.standard_normal(n), 260.0) + 0.2 * bp(rng.standard_normal(n), 900, 2600)
    whine = 0.05 * np.sin(2 * np.pi * np.cumsum(1900 + 300 * t / dur) / SR)
    return norm((x + whine) * env, amp)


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


MINOR = [1.0, 9 / 8, 6 / 5, 4 / 3, 3 / 2, 8 / 5, 9 / 5]            # C D Eb F G Ab Bb


def note(deg, octv):
    return C2 * MINOR[deg % 7] * 2 ** (octv - 2 + deg // 7)


CHORDS = [(0, 2, 4), (5, 7, 9), (2, 4, 6), (6, 8, 10)]                 # Cm, Ab, Eb, Bb (degrees)
FIG = [4, 2, 0, 2]                                                    # chord tones, by index into the triad + octave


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
    beat = bar / 4
    t_list, t_giants, t_89, t_less = hs["sections"]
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

    cache = {}

    def bl(f, seed):
        k = round(f, 2)
        if k not in cache:
            cache[k] = bell(f, 1.0, seed)
        return cache[k]

    last = nbars - 1
    for b in range(nbars):
        t0 = b * bar
        ch = CHORDS[b % 4]
        sec = 0 if t0 < t_giants - 0.3 else 1 if t0 < t_less - 0.3 else 2
        if b == last:
            continue                                    # the last bar rests (the loop)
        # the pad, one chord a bar
        put(ms, pad([note(d, 3) for d in ch], bar + 0.9, 0.030 if sec < 2 else 0.036, 800.0 if sec < 2 else 1000.0,
                    b), t0 - 0.2)
        put(bs, np.sin(2 * np.pi * note(ch[0], 2) * np.arange(int(bar * SR)) / SR) *
            np.minimum(1, np.arange(int(bar * SR)) / (0.3 * SR)) * np.minimum(1, (int(bar * SR) -
                                                                                 np.arange(int(bar * SR))) / (0.3 * SR))
            * 0.010, t0)
        steps = 4 if sec != 1 else 8
        for q in range(steps):
            if sec == 2 and q % 2:
                continue
            te = t0 + (q + 0.5) * bar / steps
            idx = FIG[q % 4]
            deg = ch[idx % 3] + (7 if idx >= 3 else 0)
            g = 0.008 if near_start(te) else 0.012
            put(ms, bl(note(deg, 5), b * 8 + q) * g, te)
    # the air of the hall, all film long (wraps)
    fx[:N] += air(N) * 0.006
    # a far jet under the pull-back
    put(fx, jet(4.0, 0.016), hs["wide"] - 1.6)
    # hits
    put(bs, sub(0.10, 40.0), hs["hook"] - 0.02)
    put(bs, sub(0.07, 44.0), hs["four"] - 0.02)
    put(bs, sub(0.06, 46.0), hs["nine"] - 0.02)
    put(bs, sub(0.08, 40.0), hs["forty"] - 0.02)
    # the chime: between the giants and 1989
    put(ms, chime(0.020), max(E(10) + 0.02, t_89 - 0.9))
    # the split flaps go to the EFFECTS bus (not ducked under the voice): every module flip in the rows is a double
    # click, quieter where the voice starts; the wall clatters as a dense wave (and the two flap blocks)
    fl = np.zeros(N + pad_)
    rng = np.random.default_rng(172)
    clicks = [flap_click(1.0, 900 + k) for k in range(24)]
    for i, tc in enumerate(hs["flaps"]):
        g = 0.11 if near_start(tc) else 0.16
        put(fl, clicks[i % len(clicks)] * g * rng.uniform(0.8, 1.1), tc + 0.02)
    for (w0, w1) in list(hs["wall"]) + list(hs["blocks"]):
        dens = 240.0
        n_c = int((w1 - w0 + 0.12) * dens)
        for k in range(n_c):
            tc = w0 + rng.uniform(0, w1 - w0 + 0.12)
            env = 0.6 + 0.4 * np.sin(np.pi * np.clip((tc - w0) / max(0.05, w1 - w0 + 0.12), 0, 1))
            put(fl, clicks[k % len(clicks)] * 0.12 * env * rng.uniform(0.6, 1.2), tc)
    fl[:len(fl) - N] += fl[N:]
    fl = fl[:N]
    music = lp(ms + bs, 9000.0)
    music[:len(music) - N] += music[N:]
    fx[:len(fx) - N] += fx[N:]
    music, fx = music[:N], fx[:N]
    st = reverb(music, 2.6, 0.30)
    st += reverb(fx, 0.9, 0.12, 9)
    st *= 0.5 / max(np.abs(st).max(), 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    # merge the flaps into the effects track: build_sfx.py writes sfx.wav; keep its own copy as sfx_base.wav so that
    # running this script twice never adds them twice
    sfx, base = HERE / "audio" / "sfx.wav", HERE / "audio" / "sfx_base.wav"
    if sfx.exists() and (not base.exists() or sfx.stat().st_mtime > base.stat().st_mtime + 1.0):
        base.write_bytes(sfx.read_bytes())
    if base.exists():
        x, ch, sr_, sw = read_wav(base)                  # build_sfx.py writes 24-bit PCM: read it as such
        assert sr_ == SR, sr_
        flr = np.zeros((len(x), ch))
        k_ = min(len(x), len(fl))
        flr[:k_] = fl[:k_, None]
        y = np.clip(x + flr, -1, 1)
        v = np.round(y * (2 ** 23 - 1)).astype("<i4").reshape(-1)
        b3 = v.view(np.uint8).reshape(-1, 4)[:, :3]               # little-endian: the low three bytes
        with wave.open(str(sfx), "wb") as w:
            w.setnchannels(ch)
            w.setsampwidth(3)
            w.setframerate(SR)
            w.writeframes(np.ascontiguousarray(b3).tobytes())
        x2, _, _, _ = read_wav(sfx)
        assert x2.shape == x.shape and np.abs(x2 - y).max() < 1e-5, "sfx.wav round trip"
    print("score:", out, f"{dur:.2f} s, {nbars} bars of {bar:.3f} s, {len(hs['flaps'])} flap clicks -> sfx.wav")


if __name__ == "__main__":
    main()
