"""The film's sound-effects track: the skill's build_sfx.py primitives (read-only, imported) plus THE SALT WORKS AT NOON's own
sounds, all synthesised (nothing to license), kept small and soft, nothing harsh, little above 4 kHz. The world: a Gujarat salt
works and soda-ash yard at hot noon, seen from above:
    works     the works at noon under the whole film: wind over the open pans (a soft airy 150-900 Hz band, swelling and easing
              slowly), a low hum of open air (40-200 Hz), 16 dB down under every spoken word; now and then, only in the pauses between
              words, a far faint lap of brine in a canal; low-passed at 3 kHz; `dur` (12 s segments every 10 s, so the word guard can turn one down)
    pour      white powder poured into a wooden trough (a soft granular hiss thickening then thinning, a hollow teak resonance
              near 240 Hz under it), `dur`
    sift      a heap of powder / salt growing (a short, dry sifting hiss with a few grains), `dur`
    lap       brine lapping into a small salt pan (a low, slow wash of water, 150-1,200 Hz, two or three soft laps), `dur`
    brush     a brush of paint on tin or salt (one or two soft bristle strokes, 500-2,600 Hz)
    plate     a white enamel tin plate set down on the salt (a dull enamel thunk with a short, damped ring)
    spray     a stencil spray (a short airy puff of paint mist, low-passed at 2.8 kHz)
    stamp     a rubber stamp pressed on card (a soft thump and the rubber's lift) - twice in the film
    marker    a marker band drawn under a line on a card (a soft felt stroke)
    paper     a card or file laid down / turned over (a soft paper slide)
    tick      a small tin tick (a count made visible)
    bag       a kraft bag set down (a soft papery thud)
    paddle    a steel paddle turning in powder (a slow gritty scrape with a dull metal note)
    hiss      hot air in the spray tower (a very soft low hiss)
    slide     a wooden block slid on the salt (a short dry scrape and a knock)
    rake      a wooden salt rake drawn once through crust (pans dug)
    pump      the diesel brine pump's slow thump at each turn (a low 2-stroke chug, five or six beats, far and soft), `dur`
    kite      a far kite's call, once (a high thin two-note whistle, far away: low-passed, in line 91's gap)
    air       a very soft air movement (a camera glide; the lift-off), `dur`
No cash register, no coins, no siren, no voices with words, no crowd chatter, no ticker beeps (chapters/finale.py _sound builds
the list).

    python3 .claude/skills/cinematic-film/scripts/render.py --project films/L044_nirma --cues   # chapters/finale._sound
    python3 films/L044_nirma/make_sfx.py                                                         # -> audio/sfx.wav

Before it writes the track, a guard turns down any cue that would sit under a spoken word with less than 10 dB of margin in
the voice's 1-4 kHz band, counting the ducked score of the last mix (audio/mix_music.wav) too (sfx_cues_final.json keeps
the gains used). The guard and the final render share ONE fixed scale (L033-L043's method). Writes 24-bit PCM like
build_sfx.py; reads the audio through ffmpeg, so 24-bit files are read right. (L043's make_sfx.py is the model: its guard, its
scale and its helpers are copied unchanged; the sounds are this film's.)
"""
import inspect
import json
import pathlib
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(pathlib.Path("/home/user/money-channel/.claude/skills/cinematic-film/scripts")))
import build_sfx as B                                                   # noqa: E402


import math  # noqa: E402


def _t(n):
    return np.arange(n) / B.SR


def _lp(x, fc, order=4):
    from scipy.signal import butter, sosfilt
    return sosfilt(butter(order, fc / (B.SR / 2), output="sos"), x)


def _bp(x, lo, hi, order=2):
    from scipy.signal import butter, sosfilt
    return sosfilt(butter(order, [lo / (B.SR / 2), hi / (B.SR / 2)], btype="band", output="sos"), x)


def _thump(n, f0, f1, decay, amp=1.0):
    t = _t(n)
    return np.sin(2 * np.pi * np.cumsum(B.sweep(f0, f1, n)) / B.SR) * np.exp(-t / decay) * amp


def _metal(seed, f0, partials=(1.0, 2.76, 5.40), decays=(0.18, 0.07, 0.03), amp=1.0, dur=0.5, lp=2600):
    """a small steel object struck: a few inharmonic partials with their own decays and a short contact noise"""
    rng = np.random.default_rng(seed)
    n = B.n_of(dur); t = _t(n)
    f = f0 * rng.uniform(0.97, 1.03)
    out = np.zeros(n)
    for k, (p, d) in enumerate(zip(partials, decays)):
        out += np.sin(2 * np.pi * f * p * t + rng.uniform(0, 6)) * np.exp(-t / d) * (0.8 ** k)
    out += B.band_noise(n, 600, 3000, np.exp(-t / 0.004), seed=seed) * 0.25
    return _lp(out * np.minimum(1.0, t / 0.0006), lp) * amp


def _scatter(seed, dur, rate_fn, click, amp_fn=None, jitter=0.15):
    rng = np.random.default_rng(seed)
    n = B.n_of(dur + 0.3); out = np.zeros(n)
    at, k = 0.0, 0
    while at < dur:
        u = at / max(dur, 1e-6)
        r = rate_fn(u)
        if r <= 0.05:
            break
        a = (amp_fn(u) if amp_fn else 1.0) * rng.uniform(0.75, 1.0)
        c = click(seed * 31 + k, a)
        s = B.n_of(at)
        out[s:s + len(c)] += c[: n - s]
        at += (1.0 / r) * rng.uniform(1 - jitter, 1 + jitter); k += 1
    return out


def _tk(seed, amp, f=(700, 900), dec=0.003, lp=2600):
    """a tiny dry tick"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.05); t = _t(n)
    x = np.sin(2 * np.pi * rng.uniform(*f) * t) * np.exp(-t / dec) * 0.6 + B.band_noise(n, 500, 2800, np.exp(-t / 0.002), seed=seed) * 0.3
    return _lp(x, lp) * amp


def _bn(n, lo, hi, env, seed, tilt=0.0):
    """band noise with a pre-roll (the stock band_noise fades its first 20 ms in: a short, sharp envelope lost its attack)"""
    pre = 2048
    lo_ = lo if np.isscalar(lo) else np.concatenate([np.full(pre, lo[0]), lo])
    hi_ = hi if np.isscalar(hi) else np.concatenate([np.full(pre, hi[0]), hi])
    x = B.band_noise(n + pre, lo_, hi_, 1.0, seed, tilt)[pre:]
    return x / (np.max(np.abs(x)) + 1e-12) * env


def _fade(n, dur, f=2.0):
    t = _t(n)
    return np.sin(np.pi / 2 * np.clip(t / f, 0, 1)) * np.sin(np.pi / 2 * np.clip((dur - t) / f, 0, 1))


_SPANS = []


def _spoken(a, b):
    """True if [a, b] (film seconds) touches a spoken word (audio/words.json, 0.2 s margin): the far sounds wait"""
    if not _SPANS:
        _SPANS.extend(sorted((x - 0.2, max(y, x + 0.08) + 0.2) for ws in json.loads((HERE / "audio" / "words.json").read_text())
                             ["lines"].values() for x, y in ws))
    return any(x < b and a < y for x, y in _SPANS if x < b + 1 and y > a - 1)


# ---------------------------------------------------------------- the salt works' sounds
def sosfilt_bp(x, lo, hi):
    return _bp(x, lo, hi)


def _lap1(seed, dur=0.5, amp=1.0):
    """one soft lap of water: a low wash swelling and falling (150-1,200 Hz), a faint bubble"""
    n = B.n_of(dur); t = _t(n)
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.8
    x = _bn(n, B.sweep(180, 140, n), B.sweep(900, 600, n), env, seed=seed, tilt=-1.2) * 0.08
    x += np.sin(2 * np.pi * np.cumsum(B.sweep(220, 160, n)) / B.SR) * env * 0.012
    return x * amp


def works(seed, dur=12.0, at=None):
    """the works at noon under the whole film: wind over the open pans (a soft airy 150-900 Hz band, swelling and easing), a low
    hum of open air (40-200 Hz); now and then, only in the pauses between words, a far faint lap of brine; low-passed at 3 kHz;
    12 s segments with equal-power 2 s fades. at = the segment's start in the film"""
    dur = float(np.clip(dur, 2.0, 600.0))
    n = B.n_of(dur); t = _t(n)
    rng = np.random.default_rng(seed)
    hum = _bn(n, 40, 200, np.ones(n), seed=seed, tilt=-1.6) * 0.12
    wind = _bn(n, 150, 900, np.ones(n), seed=seed + 1, tilt=-0.9) * 0.07 * (1 + 0.6 * np.sin(2 * np.pi * 0.04 * t + rng.uniform(0, 6))
                                                                            + 0.25 * np.sin(2 * np.pi * 0.11 * t + rng.uniform(0, 6)))
    ev = np.zeros(n)

    def put(x, t_):
        s = B.n_of(t_)
        nz = np.nonzero(np.abs(x) > 1e-4)[0]
        if s >= n or (at is not None and len(nz) and _spoken(at + t_ + nz[0] / B.SR, at + t_ + nz[-1] / B.SR)):
            return
        ev[s:s + len(x)] += x[: n - s]
    if dur > 6.0 and rng.uniform() < 0.30:
        t_ = rng.uniform(0.5, dur - 2.0)
        put(_lap1(seed + 9, 0.6, 0.5), t_)
        put(_lap1(seed + 10, 0.5, 0.35), t_ + 0.55)
    bed = hum + wind
    if at is not None:                           # (review) the bed breathes: 16 dB down under every spoken word (a soft wind
        g = np.ones(n)                           # noise flipped Whisper's "p" in "rupees" to a "b" in lines 2 and 79)
        _spoken(0.0, 0.0)                        # (fills _SPANS: the words, 0.2 s margin)
        for x0, x1 in _SPANS:
            i0, i1 = B.n_of(max(0.0, x0 - at)), B.n_of(max(0.0, x1 - at))
            if i1 > 0 and i0 < n:
                g[i0:min(n, i1)] = 10 ** (-16 / 20)
        k = B.n_of(0.08)
        c_ = np.cumsum(np.concatenate([[0.0], g]))
        idx = np.arange(n)
        lo_, hi_ = np.clip(idx - k, 0, n), np.clip(idx + k, 0, n)
        bed = bed * ((c_[hi_] - c_[lo_]) / np.maximum(1, hi_ - lo_))
    return _lp((bed + ev) * _fade(n, dur), 3000, order=6)


def _grain_click(s, a):
    m = B.n_of(0.012)
    tt = _t(m)
    rng = np.random.default_rng(s)
    return _lp(np.sin(2 * np.pi * rng.uniform(900, 2200) * tt) * np.exp(-tt / 0.0015), 2600) * a


def pour(seed, dur=0.8):
    """white powder poured into a wooden trough: a soft granular hiss thickening then thinning (300-2,200 Hz) with fine grains,
    and a hollow teak resonance (about 240 Hz) under it; low-passed at 2.4 kHz"""
    dur = float(np.clip(dur, 0.3, 2.0))
    n = B.n_of(dur + 0.3); t = _t(n)
    env = np.sin(np.pi * np.clip(t / (dur + 0.2), 0, 1)) ** 0.8
    x = _bn(n, 300, 2200, env, seed=seed, tilt=-1.0) * 0.06
    x += _scatter(seed, dur, lambda u: 160 * math.sin(math.pi * min(1.0, u * 1.1)) + 1, _grain_click, jitter=0.6)[:n] * 0.035
    x += _bp(_bn(n, 150, 500, env, seed=seed + 3, tilt=-0.5), 200, 300) * 0.05
    return _lp(x, 2400)


def sift(seed, dur=0.6):
    """a heap of powder / salt growing: a short, dry sifting hiss with a few grains; low-passed at 2.2 kHz"""
    dur = float(np.clip(dur, 0.3, 1.5))
    n = B.n_of(dur + 0.2); t = _t(n)
    env = B.envelope([(0, 0), (0.2, 1), (0.7, 0.6), (1, 0)], n)
    x = _bn(n, 400, 2000, env, seed=seed, tilt=-0.9) * 0.05
    x += _scatter(seed, dur, lambda u: 90, _grain_click, jitter=0.6)[:n] * 0.03
    return _lp(x, 2200)


def lap(seed, dur=0.9):
    """brine lapping into a small salt pan: two or three soft, slow laps of water (150-1,200 Hz)"""
    dur = float(np.clip(dur, 0.4, 2.0))
    n = B.n_of(dur + 0.6); x = np.zeros(n)
    rng = np.random.default_rng(seed)
    at = 0.0
    for k in range(int(rng.integers(2, 4))):
        d = rng.uniform(0.35, 0.55)
        s = _lap1(seed * 5 + k, d, rng.uniform(0.6, 1.0))
        i = B.n_of(at)
        x[i:i + len(s)] += s[: n - i]
        at += d * rng.uniform(0.55, 0.8)
        if at > dur:
            break
    return _lp(x, 1600)


def _stroke(seed, dur, lo=500, hi=2600, tilt=-0.6):
    m = B.n_of(dur); tt = _t(m)
    rng = np.random.default_rng(seed)
    env = np.sin(np.pi * np.clip(tt / dur, 0, 1)) ** 0.8 * (0.7 + 0.3 * rng.uniform(0, 1, m) ** 2)
    return _bn(m, lo, hi, env, seed=seed, tilt=tilt)


def brush(seed):
    """a brush of paint on tin or salt: one or two soft bristle strokes (500-2,600 Hz), low-passed at 2.6 kHz"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.55); x = np.zeros(n)
    at = 0.0
    for k in range(int(rng.integers(1, 3))):
        d = rng.uniform(0.14, 0.22)
        s = _stroke(seed * 7 + k, d)
        i = B.n_of(at)
        x[i:i + len(s)] += s[: n - i] * rng.uniform(0.75, 1.0)
        at += d + rng.uniform(0.04, 0.08)
    return B._lead(_lp(x, 2600) * 0.04)


def plate(seed):
    """a white enamel tin plate set down on the salt: a dull enamel thunk (about 170 Hz) with a short, damped ring"""
    n = B.n_of(0.45); t = _t(n)
    x = _thump(n, 180, 150, 0.03, 0.22)
    x += _metal(seed, 520.0, partials=(1.0, 2.31, 3.9), decays=(0.06, 0.03, 0.015), amp=0.045, dur=0.45, lp=2200)
    x += _bn(n, 300, 1500, np.exp(-t / 0.01), seed=seed, tilt=-0.7) * 0.05
    return B._lead(_lp(x, 2300))


def spray(seed):
    """a stencil spray: a short airy puff of paint mist (600-2,800 Hz), eased in and out"""
    n = B.n_of(0.55); t = _t(n)
    env = B.envelope([(0, 0), (0.15, 1), (0.6, 0.55), (1, 0)], n)
    x = _bn(n, 600, 2800, env, seed=seed, tilt=-0.5) * 0.05
    return B._lead(_lp(x, 2800))


def stamp(seed):
    """a rubber stamp pressed on card: a soft thump (a padded 130 Hz knock) and the rubber's small lift"""
    n = B.n_of(0.35); t = _t(n)
    x = _thump(n, 140, 110, 0.03, 0.30) + _bn(n, 200, 1200, np.exp(-t / 0.008), seed=seed, tilt=-0.9) * 0.08
    i = B.n_of(0.16)
    x[i:] += _bn(n - i, 500, 1800, np.exp(-_t(n - i) / 0.02), seed=seed + 1, tilt=-0.6) * 0.03
    return B._lead(_lp(x, 2000))


def marker(seed):
    """a marker band drawn under a line on a card: a soft felt stroke (700-2,400 Hz)"""
    x = _stroke(seed, 0.28, 700, 2400, -0.5)
    return B._lead(_lp(x, 2400) * 0.03)


def paper(seed):
    """a card or file laid down / turned over: a soft paper slide and a small press"""
    n = B.n_of(0.35); t = _t(n)
    env = B.envelope([(0, 0), (0.1, 1), (0.55, 0.4), (0.65, 0), (1, 0)], n)
    x = _bn(n, 400, 2300, env, seed=seed, tilt=-0.7) * 0.07
    i = B.n_of(0.22)
    x[i:] += _thump(n - i, 200, 150, 0.01, 0.06)
    return B._lead(_lp(x, 2500))


def tick(seed):
    """a small tin tick: a soft short clink"""
    return B._lead(_metal(seed, 760.0, partials=(1.0, 2.5, 4.2), decays=(0.04, 0.02, 0.01), amp=0.05, dur=0.2, lp=2400))


def bag(seed):
    """a kraft bag set down: a soft papery thud (110 -> 80 Hz) with a crinkle"""
    n = B.n_of(0.4); t = _t(n)
    x = _thump(n, 110, 80, 0.05, 0.28) + _bn(n, 500, 2200, np.exp(-t / 0.04), seed=seed, tilt=-0.8) * 0.06
    return B._lead(_lp(x, 2200))


def paddle(seed):
    """a steel paddle turning in powder: a slow gritty scrape (300-1,800 Hz) with a dull metal note"""
    n = B.n_of(0.8); t = _t(n)
    env = B.envelope([(0, 0), (0.2, 1), (0.7, 0.7), (1, 0)], n)
    x = _bn(n, 300, 1800, env * (0.8 + 0.2 * np.sin(2 * np.pi * 7 * t)), seed=seed, tilt=-0.9) * 0.05
    x += np.sin(2 * np.pi * 310 * t) * env * 0.006
    return _lp(x, 2000)


def hiss(seed):
    """hot air in the spray tower: a very soft low hiss"""
    n = B.n_of(1.0); t = _t(n)
    env = np.sin(np.pi * np.clip(t, 0, 1)) ** 1.2
    return _lp(_bn(n, 200, 1400, env, seed=seed, tilt=-1.0) * 0.04, 1600)


def slide(seed):
    """a wooden block slid on the salt: a short dry scrape and a small knock"""
    n = B.n_of(0.45); t = _t(n)
    env = B.envelope([(0, 0), (0.1, 1), (0.6, 0.6), (0.7, 0), (1, 0)], n)
    x = _bn(n, 300, 1600, env, seed=seed, tilt=-0.8) * 0.05
    i = B.n_of(0.3)
    x[i:] += _thump(n - i, 240, 210, 0.02, 0.1)
    return B._lead(_lp(x, 2000))


def rake(seed):
    """a wooden salt rake drawn once through crust: a crisp granular drag (600-2,400 Hz)"""
    n = B.n_of(0.5); t = _t(n)
    env = np.sin(np.pi * np.clip(t / 0.5, 0, 1)) ** 0.7
    x = _scatter(seed, 0.4, lambda u: 120, _grain_click, jitter=0.7)[:n] * 0.04 + _bn(n, 600, 2400, env, seed=seed, tilt=-0.7) * 0.025
    return B._lead(_lp(x, 2400))


def pump(seed, dur=1.6):
    """the diesel brine pump's slow thump as the camera crosses the footbridge: a low 2-stroke chug (about 48 Hz with a dull
    exhaust puff), five or six beats at 3.6 a second, far and soft (swelling in and out), low-passed at 900 Hz"""
    dur = float(np.clip(dur, 0.8, 3.0))
    n = B.n_of(dur + 0.5); x = np.zeros(n); t = _t(n)
    k = 0
    at = 0.05
    while at < dur:
        m = B.n_of(0.22)
        tt = _t(m)
        s = np.sin(2 * np.pi * np.cumsum(B.sweep(56, 44, m)) / B.SR) * np.exp(-tt / 0.05) * 0.25
        s += _bn(m, 150, 700, np.exp(-tt / 0.03), seed=seed + k, tilt=-1.0) * 0.06
        i = B.n_of(at)
        x[i:i + m] += s[: n - i]
        at += 1 / 3.6; k += 1
    env = np.sin(np.pi * np.clip(t / (dur + 0.3), 0, 1)) ** 1.2
    return _lp(x * env, 900)


def kite(seed):
    """a far kite's call, once: a thin high two-note whistle (a rising 1.9 kHz 'kee', a falling glide), far away (low-passed at
    2.8 kHz, a faint echo)"""
    n = B.n_of(1.5); t = _t(n)
    y = np.zeros(n)
    for dt, f0, f1, d in ((0.0, 1650, 1950, 0.30), (0.38, 2000, 1500, 0.55)):
        m = B.n_of(d); tt = _t(m)
        ph = 2 * np.pi * np.cumsum(B.sweep(f0, f1, m)) / B.SR
        s = np.sin(ph) * np.sin(np.pi * np.clip(tt / d, 0, 1)) ** 1.5
        i = B.n_of(dt)
        y[i:i + m] += s
    y = _lp(y, 2800)
    echo = np.zeros(n); d = B.n_of(0.21)
    echo[d:] = y[:-d] * 0.28
    return B._lead((y + echo) * 0.018)


def air(seed, dur=1.0):
    """a very soft air movement (a camera glide; the lift-off)"""
    dur = float(np.clip(dur, 0.4, 4.0))
    n = B.n_of(dur + 0.5); t = _t(n)
    env = np.sin(np.pi * np.clip(t / (dur + 0.5), 0, 1)) ** 1.6
    x = _bn(n, B.sweep(150, 240, n), B.sweep(600, 1000, n), env, seed=seed, tilt=-0.8) * 0.28
    return _lp(x, 1400)


B.SOUNDS.update(works=works, pour=pour, sift=sift, lap=lap, brush=brush, plate=plate, spray=spray, stamp=stamp, marker=marker,
                paper=paper, tick=tick, bag=bag, paddle=paddle, hiss=hiss, slide=slide, rake=rake, pump=pump, kite=kite, air=air)


SFX_DB = -8.0                       # the effects bus gain in the mix (mix_final.py --sfx-db), for the guard below
GUARD_DB = 10.0                     # every word keeps at least this much more voice than effects + score in 1-4 kHz
PARAMS = ("dur", "at")
FLOOR = {"works": 0.010}                   # the works bed is never cut out (a hole in it would be heard)


def _kw(fn, c):
    return {k: c[k] for k in PARAMS if k in c and k in inspect.signature(fn).parameters}


def _bed(cues, total, gains):
    bed = B.Bed(total)
    for i, c in enumerate(cues):
        fn = B.SOUNDS[c["type"]]
        sd = c.get("seed", 100 + i)
        bed.add(fn(seed=sd, **_kw(fn, c)), max(c["t"], 0), gain=gains[i], pan=((sd * 37) % 11 - 5) / 20)
    return bed


def _band(x):
    if len(x) < 64:
        return 1e-12
    F = np.fft.rfft(x * np.hanning(len(x))); f = np.fft.rfftfreq(len(x), 1 / 16000)
    return float((np.abs(F[(f >= 1000) & (f <= 4000)]) ** 2).sum()) + 1e-12


def _scale(cues, total, gains):
    """ONE fixed scale for the guard and the final render (L033): set once from the track as first laid (its peak to
    -1 dBFS), and kept, so turning cues down is not undone by a re-normalisation."""
    buf = _bed(cues, total, gains).buf
    return 10 ** (-1 / 20) / (np.max(np.abs(buf)) or 1.0)


def _render(bed, path, scale):
    """Bed.render with a given scale instead of its peak normalisation (writes 24-bit PCM, like build_sfx.py)."""
    import subprocess
    a = bed.buf
    b, a_ = B._hp_coeffs(28.0)
    for ch in range(2):
        a[ch] = B._iir(a[ch], b, a_)
    a = a * scale
    assert np.max(np.abs(a)) <= 1.0, np.max(np.abs(a))
    pcm = (a.T.reshape(-1) * 32767).astype(np.int16)
    path.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "s16le", "-ar", str(B.SR), "-ac", "2", "-i", "pipe:0",
                    "-c:a", "pcm_s24le", str(path)], input=pcm.tobytes(), check=True)


def guard(cues, total, scale):
    """The voice always wins: render the effects as the mix will hear them (the fixed scale, then the bus gain) plus the
    ducked score of the last mix, compare every spoken word (audio/words.json) with them in the voice's 1-4 kHz band over
    the same span, and turn down the cues that sound under a word that keeps less than GUARD_DB of margin; repeat."""
    import subprocess
    from scipy.signal import resample_poly
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(HERE / "audio" / "narration.m4a"), "-ac", "1", "-ar", "16000",
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    voice = np.frombuffer(pcm, np.float32)
    words = [(a, max(b, a + 0.08)) for ws in json.loads((HERE / "audio" / "words.json").read_text())["lines"].values()
             for a, b in ws]
    ev = []
    for a, b in words:
        x = voice[int(a * 16000):int(b * 16000)]
        ev.append(_band(x) if len(x) and np.sqrt((x ** 2).mean()) > 10 ** (-40 / 20) else None)
    music = np.zeros_like(voice)
    stem = HERE / "audio" / "mix_music.wav"                           # the ducked score of the last mix (--stems)
    if stem.exists():
        mp = subprocess.run(["ffmpeg", "-v", "error", "-i", str(stem), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                            capture_output=True, check=True).stdout
        mu = np.frombuffer(mp, np.float32)
        music[:min(len(mu), len(music))] = mu[:len(music)]
    else:
        print("guard: no audio/mix_music.wav yet (run the mix once with --stems first): effects only")
    lens = [len(B.SOUNDS[c["type"]](seed=c.get("seed", 100 + i), **_kw(B.SOUNDS[c["type"]], c))) / B.SR
            for i, c in enumerate(cues)]
    gains = [c.get("gain", 1.0) for c in cues]
    for it in range(12):
        buf = _bed(cues, total, gains).buf
        mono = (buf[0] + buf[1]) / np.sqrt(2) * scale * 10 ** (SFX_DB / 20)
        fx = resample_poly(mono, 1, 3)
        n_ = min(len(fx), len(music))
        fx = fx[:n_] + music[:n_]
        bad = []
        for (a, b), e in zip(words, ev):
            if e is None:
                continue
            d = 10 * np.log10(e / _band(fx[int(a * 16000):int(b * 16000)]))
            if d < GUARD_DB:
                bad.append((a, b, d))
        if not bad:
            break
        hit = set()
        for a, b, d in bad:
            for i, c in enumerate(cues):
                if c["t"] < b and c["t"] + lens[i] > a:
                    hit.add(i)
        for i in hit:
            gains[i] = max(FLOOR.get(cues[i]["type"], 0.004), gains[i] * 0.72)
        print(f"guard pass {it + 1}: {len(bad)} words under {GUARD_DB:.0f} dB; {len(hit)} cues turned down")
        if not hit:
            break
    return gains


def main():
    path = HERE / "sfx_cues.json"
    cues_doc = json.loads(path.read_text())
    cues, total = cues_doc["cues"], cues_doc["duration"]
    unknown = sorted({c["type"] for c in cues} - B.SOUNDS.keys())
    if unknown:
        sys.exit(f"unknown cue kinds: {unknown}")
    for i, c in enumerate(cues):
        c["seed"] = 100 + i
        if c["type"] == "works":
            c["at"] = c["t"]                       # the far brine lap waits for the pauses between words
    scale = _scale(cues, total, [c.get("gain", 1.0) for c in cues])
    gains = guard(cues, total, scale)
    keep = [i for i, g in enumerate(gains) if g >= 0.012 or cues[i]["type"] in FLOOR]
    dropped = len(cues) - len(keep)
    cues, gains = [cues[i] for i in keep], [gains[i] for i in keep]
    if dropped:
        print(f"left out {dropped} cues the guard turned down below 0.012")
    changed = sum(1 for c, g in zip(cues, gains) if abs(c.get("gain", 1.0) - g) > 1e-9)
    for c, g in zip(cues, gains):
        c["gain"] = round(g, 4)
    (HERE / "sfx_cues_final.json").write_text(json.dumps({"duration": total, "cues": cues, "guarded": changed,
                                                          "left_out": dropped}, indent=1))
    out = HERE / "audio" / "sfx.wav"
    _render(_bed(cues, total, gains), out, scale)
    kinds = {}
    for c in cues:
        kinds[c["type"]] = kinds.get(c["type"], 0) + 1
    print(f"sfx: {out}  ({len(cues)} cues, {changed} turned down by the guard, {total:.1f}s)  " +
          ", ".join(f"{k} {v}" for k, v in sorted(kinds.items())))


if __name__ == "__main__":
    main()
