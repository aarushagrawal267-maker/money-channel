"""The film's score and its small sounds, synthesised here (nothing to license, no melody from any record): THE
FLAT-TOP AFTER CLOSE, a burger joint's kitchen once the doors are locked.

A slow lo-fi groove in whole bars over the film (so it loops): a soft kick and a rim click, a brushed shaker, a
round sine bass and vibraphone chords (Fmaj9, Em7, Dm9, G13, four bars round). The kick rests under the 'why'
(lines 8-9) and comes back for the swap; the vibes open up a little under the lesson. Sub hits on $6.22, +45%,
-62% and 3.8 come from scene.py's own cues; a service bell rings on 3.8 ("order up").

On the EFFECTS bus (merged into audio/sfx.wav, so the voice never ducks it away): a short sizzle for every patty that
lands on the steel (6, 9, 3 and 3 of them), a wax squeak for every grease-pencil mark, a pencil scratch for each line
on the order tickets, a soft thud for each burger set down, a 'fwump' as the burger lifts apart, and the cooling
griddle's faint tick and hiss under everything.

What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/179_big_mac_index_9_04/make_score.py   -> audio/score.wav (48 kHz stereo, the film's length)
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
def kick(amp):
    n = int(0.4 * SR)
    t = np.arange(n) / SR
    f = 46 + 70 * np.exp(-t / 0.035)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.18)
    return norm(x * np.minimum(1, t / 0.002), amp)


def rim(amp, seed):
    rng = np.random.default_rng(seed)
    n = int(0.08 * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 1400, 4200) * np.exp(-t / 0.008)
    x += 0.5 * np.sin(2 * np.pi * 1750 * t) * np.exp(-t / 0.02)
    return norm(x * np.minimum(1, t / 0.0006), amp)


def shaker(amp, seed, dur=0.09):
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 3500, 7500)
    env = np.minimum(1, t / 0.012) * np.exp(-t / 0.03)
    return norm(x * env, amp)


def bass(f, amp, seed, dur=0.9):
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.55)
    x += 0.25 * np.sin(2 * np.pi * 2 * f * t + rng.uniform(0, 6)) * np.exp(-t / 0.18)
    env = np.minimum(1, t / 0.008) * np.minimum(1, (dur - t) / 0.08)
    return norm(lp(x * env, 900.0), amp)


def vibes(freqs, amp, seed, dur=2.2):
    """Vibraphone chord: soft-mallet sine tones with the bar's 4th partial, a slow motor tremolo."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for f in freqs:
        x += np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) * np.exp(-t / 1.4)
        x += 0.18 * np.sin(2 * np.pi * 3.98 * f * t + rng.uniform(0, 6)) * np.exp(-t / 0.25)
    trem = 1 + 0.18 * np.sin(2 * np.pi * 5.2 * t + rng.uniform(0, 6))
    env = np.minimum(1, t / 0.003) * np.minimum(1, (dur - t) / 0.35)
    return norm(lp(x * trem * env, 5000.0), amp)


def sub(amp, f0=42.0, decay=0.32):
    n = int(1.4 * SR)
    t = np.arange(n) / SR
    f = f0 * (1 + 0.6 * np.exp(-t / 0.05))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / decay)
    return norm(x * np.minimum(1, t / 0.004), amp)


def bell(amp):
    """A counter service bell ('order up'): inharmonic partials ringing down."""
    n = int(2.2 * SR)
    t = np.arange(n) / SR
    f0 = 1318.5
    x = np.zeros(n)
    for k, (r, g, d) in enumerate([(1.0, 1.0, 1.1), (2.76, 0.45, 0.5), (5.40, 0.25, 0.25), (8.93, 0.12, 0.12)]):
        x += g * np.sin(2 * np.pi * f0 * r * t + k) * np.exp(-t / d)
    x *= 1 + 0.04 * np.sin(2 * np.pi * 6.0 * t)
    return norm(lp(x * np.minimum(1, t / 0.0015), 9000.0), amp)


def sizzle(amp, seed, dur=0.55):
    """A patty set down on the steel: a soft slap, then fat sizzling (band-limited hiss with crackles)."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    slap = lp(rng.standard_normal(n), 700) * np.exp(-t / 0.012) * 1.2
    hiss = bp(rng.standard_normal(n), 2200, 5600) * np.minimum(1, t / 0.03) * np.exp(-t / 0.22) * 0.5
    cr = np.zeros(n)
    for _ in range(14):
        i = int(rng.uniform(0.02, dur - 0.02) * SR)
        m = int(0.004 * SR)
        cr[i:i + m] += rng.standard_normal(m) * np.exp(-np.arange(m) / (0.0008 * SR)) * rng.uniform(0.3, 1.0)
    cr = bp(cr, 1500, 6000) * np.exp(-t / 0.3)
    return norm(slap + hiss + 0.8 * cr, amp)


def squeak(amp, seed, dur):
    """Grease pencil on steel: a waxy rub with a faint squeal, in strokes."""
    rng = np.random.default_rng(seed)
    dur = max(0.12, dur)
    n = int(dur * SR)
    t = np.arange(n) / SR
    rub = bp(rng.standard_normal(n), 600, 3200) * (0.6 + 0.4 * np.sin(2 * np.pi * 24 * t + rng.uniform(0, 6)))
    f = 1900 + 160 * np.sin(2 * np.pi * 7 * t) + rng.uniform(-200, 200)
    sq = 0.25 * np.sin(2 * np.pi * np.cumsum(f) / SR)
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 0.6
    return norm((rub + sq) * env, amp)


def scratch(amp, seed, dur=0.3):
    """A pencil on the guest check: scratchy, in short strokes."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 1500, 6000)
    strokes = 0.5 + 0.5 * np.sin(2 * np.pi * 9 * t + rng.uniform(0, 6)) ** 2
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 0.5
    return norm(x * strokes * env, amp)


def thud(amp, seed):
    """A burger set down: a soft low thump and a little paper."""
    rng = np.random.default_rng(seed)
    n = int(0.25 * SR)
    t = np.arange(n) / SR
    x = lp(rng.standard_normal(n), 380) * np.exp(-t / 0.03)
    x += 0.25 * bp(rng.standard_normal(n), 1200, 4000) * np.exp(-t / 0.02)
    return norm(x * np.minimum(1, t / 0.002), amp)


def fwump(amp, seed, dur=0.6):
    """The burger lifting apart: a soft rising air sweep."""
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = rng.standard_normal(n)
    out = np.zeros(n)
    seg = n // 6
    for k in range(6):
        lo = 300 + 250 * k
        s = bp(x, lo, lo * 2.2)
        w = np.zeros(n)
        w[k * seg:(k + 1) * seg + seg // 2] = 1
        out += s * lp(w, 20)
    env = np.sin(np.pi * np.clip(t / dur, 0, 1))
    return norm(out * env, amp)


def griddle(n, seed=5):
    """The cooling griddle: low kitchen air, a faint hiss and the odd metal tick (whole cycles, so it loops)."""
    rng = np.random.default_rng(seed)
    t = np.arange(n) / SR
    T = n / SR
    k = max(1, round(T / 9.0))
    swell = 0.85 + 0.15 * np.sin(2 * np.pi * k * t / T)
    x = bp(rng.standard_normal(n), 70, 600)
    x = x / (np.abs(x).max() + 1e-9) * swell
    h = bp(rng.standard_normal(n), 2000, 4500)
    x += 0.10 * h / (np.abs(h).max() + 1e-9)
    for _ in range(int(T / 2.5)):
        i = int(rng.uniform(0, T - 0.1) * SR)
        m = int(0.05 * SR)
        tt = np.arange(m) / SR
        x[i:i + m] += 0.35 * np.sin(2 * np.pi * rng.uniform(2400, 3600) * tt) * np.exp(-tt / 0.008)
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


# four bars round: (bass root, vibes voicing)
CHORDS = [(41, [57, 60, 64, 67]),          # Fmaj9: F | A C E G
          (40, [55, 59, 62, 64]),          # Em7:   E | G B D E
          (38, [53, 57, 60, 64]),          # Dm9:   D | F A C E
          (43, [53, 59, 64, 69])]          # G13:   G | F B E A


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
    beat = bar / 4
    t_l3, t_l4, t_l8, t_l11 = hs["sections"]
    t_l10 = L(10)
    for b in range(nbars):
        tb = b * bar
        root, voicing = CHORDS[b % 4]
        lesson = tb >= t_l11 - 0.2
        why = t_l8 - 0.1 <= tb < t_l10 - 0.3           # the kick rests for the 'why'
        put(ms, bass(mf(root), 1.0, 100 * b, dur=beat * 1.9) * 0.060, tb)
        put(ms, bass(mf(root + 7), 1.0, 100 * b + 1, dur=beat * 0.9) * 0.045, tb + 2 * beat)
        put(ms, bass(mf(root + 12), 1.0, 100 * b + 2, dur=beat * 0.45) * 0.035, tb + 3.5 * beat)
        open_ = 1.25 if lesson else 1.0
        put(ms, vibes([mf(v) for v in voicing], 1.0, 300 + b, dur=bar * 0.95) * 0.030 * open_, tb + 0.01)
        put(ms, vibes([mf(v) for v in voicing[2:]], 1.0, 400 + b, dur=0.6) * 0.012 * open_, tb + 2.5 * beat)
        if not why:
            put(ms, kick(1.0) * 0.050, tb)
            put(ms, kick(1.0) * 0.036, tb + 2.5 * beat)
        for q in (1, 3):
            put(ms, rim(1.0, 540 + 4 * b + q) * 0.020, tb + q * beat)
        for e in range(8):
            put(ms, shaker(1.0, 700 + 8 * b + e) * (0.007 if e % 2 else 0.010), tb + e * beat / 2)
    for th in hs["subs"]:
        put(ms, sub(0.07, 41.0), th)
    for tb_ in hs["bells"]:
        put(ms, bell(0.030), tb_)

    # ------------------------------------------------------------ the small sounds (effects bus)
    rng = np.random.default_rng(179)
    for j, row in enumerate(hs["rows"]):               # a sizzle for every patty, as it lands
        for i in range(row.n):
            put(be, sizzle(0.012 * rng.uniform(0.75, 1.1), 1000 * j + i), row.land(i))
    for k, (t0, d, tb_, kind) in enumerate(hs["marks"]):  # wax squeaks for the grease-pencil marks
        if kind == "leader":
            continue
        if tb_ is not None and t0 >= tb_:
            continue
        put(be, squeak(0.008, 3000 + k, d), t0)
    for k, tp in enumerate(hs["pencil"]):              # pencil on the order tickets
        put(be, scratch(0.006, 4000 + k, 0.28), tp)
    for k, tb_ in enumerate(hs["burgers"]):            # burgers set down
        put(be, thud(0.016, 5000 + k), tb_ + 0.12)
    put(be, fwump(0.010, 6000), hs["explode"])
    fx[:N] += griddle(N) * 0.004
    for buf in (be, fx, ms):
        buf[:len(buf) - N] += buf[N:]
    be_, fx_ = be[:N], fx[:N]
    music = lp(ms[:N], 9000.0)
    st_ = reverb(music, 1.5, 0.22)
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
        wet = reverb(be_, 0.5, 0.12, 11)[:, 0]          # a little of the kitchen on the griddle sounds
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
          f"(peak {np.abs(be_).max():.3f})")


if __name__ == "__main__":
    main()
