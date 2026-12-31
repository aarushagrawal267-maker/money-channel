"""The film's sound-effects track: the skill's build_sfx.py primitives (read-only, imported) plus THE OTLA AT DAWN's own sounds,
all synthesised (nothing to license), kept small and soft, nothing harsh, little above 4 kHz. The world: a Gujarati village
milk society's collection yard at first light, seen from above:
    yard      a village at first light under the whole film: a soft open-air bed (80-500 Hz), sparse soft birds, a cow bell
              far off now and then, and in some segments a cycle bell down the lane or a hand pump's creak; low-passed at
              3.6 kHz; `dur` (12 s segments every 10 s, so the word guard can turn one down)
    cans      aluminium cans set down on the clay (a wave);  tin  a small tin plaque set down / a numeral repainted
    chit      a cream chit laid down and its pebble set on it;  tap  a brass-headed nail / a token tapped down
    coin      brass coins set on a wooden counter;  pat  a hand print pressed on the clay
    sack      a jute sack of powder set down softly;  snip  a seal's wire snipped;  lid  a can's lid slid off
    chalk     the payoff chalked on a slate;  pencil  a RECREATION card's words typed in;  stamp  a rubber stamp
    pour      milk flowing softly (a route, a spill, a glass);  pole  a bamboo pole dropped across the route (the strike)
    crate     a wooden crate's lid slid off;  brush  lime painted on with a dry brush (bars; a print washing out)
    page      a register / passbook opened;  hum  the spray-dryer starting;  drip  a milk drop that splits;  tick  small ticks
    air       a very soft air movement (a camera glide; the lift-off), `dur`
No sting, no cash register, no siren, no moo on every buffalo, nothing that gloats or alarms (chapters/finale.py _sound builds
the list).

    python3 .claude/skills/cinematic-film/scripts/render.py --project films/L040_amul --cues   # chapters/finale._sound
    python3 films/L040_amul/make_sfx.py                                                       # -> audio/sfx.wav

Before it writes the track, a guard turns down any cue that would sit under a spoken word with less than 8 dB of margin in
the voice's 1-4 kHz band, counting the ducked score of the last mix (audio/mix_music.wav) too (sfx_cues_final.json keeps
the gains used). The guard and the final render share ONE fixed scale (L033-L039's method: a bed lies under every word, so
the stock peak normalisation would undo every turn-down). Writes 24-bit PCM like build_sfx.py; reads the audio through
ffmpeg, so 24-bit files are read right. (L039's make_sfx.py is the model: its guard, its scale and its helpers are copied
unchanged; the sounds are this film's.)
"""
import inspect
import json
import pathlib
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(pathlib.Path("/home/user/money-channel/.claude/skills/cinematic-film/scripts")))
import build_sfx as B                                                   # noqa: E402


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


# ---------------------------------------------------------------- the yard's sounds
def _fade(n, dur, f=2.0):
    t = _t(n)
    return np.sin(np.pi / 2 * np.clip(t / f, 0, 1)) * np.sin(np.pi / 2 * np.clip((dur - t) / f, 0, 1))


def _chirp(seed, a):
    """one soft bird note: a short frequency-swept tone (1.7-3.4 kHz), rounded, low-passed"""
    rng = np.random.default_rng(seed)
    d = rng.uniform(0.05, 0.13)
    n = B.n_of(d); t = _t(n)
    f0, f1 = rng.uniform(1700, 2900), rng.uniform(1900, 3400)
    f = f0 + (f1 - f0) * (t / d) ** rng.uniform(0.6, 1.6)
    env = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.5
    return np.sin(2 * np.pi * np.cumsum(f) / B.SR) * env * a


def _call(seed, a):
    """a bird's call: 2-5 notes close together"""
    rng = np.random.default_rng(seed)
    k = int(rng.integers(2, 6))
    out = np.zeros(B.n_of(1.2))
    at = 0.0
    for j in range(k):
        c = _chirp(seed * 7 + j, a * rng.uniform(0.6, 1.0))
        s = B.n_of(at)
        out[s:s + len(c)] += c[: len(out) - s]
        at += rng.uniform(0.09, 0.2)
    return out


def _cowbell(seed, a):
    """a cow bell far off: a dull, hollow clank (inharmonic partials around 650 Hz), twice, softly"""
    out = np.zeros(B.n_of(1.6))
    for j, dt in enumerate((0.0, 0.42)):
        c = _metal(seed + j, 640.0, partials=(1.0, 1.52, 2.43, 3.6), decays=(0.35, 0.22, 0.12, 0.05), amp=a * (1 - 0.35 * j),
                   dur=1.0, lp=2200)
        s = B.n_of(dt)
        out[s:s + len(c)] += c[: len(out) - s]
    return out


def _cyclebell(seed, a):
    """a cycle bell far down the lane: two quick soft rings (a small dome bell), low-passed"""
    out = np.zeros(B.n_of(1.2))
    for j, dt in enumerate((0.0, 0.16)):
        c = _metal(seed + j, 1650.0, partials=(1.0, 2.45, 3.1), decays=(0.30, 0.12, 0.05), amp=a, dur=0.9, lp=3000)
        s = B.n_of(dt)
        out[s:s + len(c)] += c[: len(out) - s]
    return out


def _pump(seed, a):
    """a hand pump's creak by the well: a slow squeak up and down (450-800 Hz) and the soft gush after it"""
    n = B.n_of(1.6); t = _t(n)
    f = 450 + 330 * np.sin(np.pi * np.clip(t / 0.9, 0, 1))
    sq = np.sin(2 * np.pi * np.cumsum(f) / B.SR) * B.envelope([(0, 0), (0.08, 0.7), (0.5, 0.5), (0.56, 0), (1, 0)], n) * 0.6
    gush = B.band_noise(n, 200, 1200, B.envelope([(0, 0), (0.55, 0), (0.65, 0.8), (1, 0)], n), seed=seed, tilt=-0.8) * 0.5
    return _lp(sq + gush, 1800) * a


_SPANS = []


def _spoken(a, b):
    """True if [a, b] (film seconds) touches a spoken word (audio/words.json, 0.2 s margin): the yard's voices wait"""
    if not _SPANS:
        _SPANS.extend(sorted((x - 0.2, max(y, x + 0.08) + 0.2) for ws in json.loads((HERE / "audio" / "words.json").read_text())
                             ["lines"].values() for x, y in ws))
    return any(x < b and a < y for x, y in _SPANS if x < b + 1 and y > a - 1)


def yard(seed, dur=12.0, at=None):
    """a village at first light under the whole film: a soft open-air bed (80-500 Hz), sparse soft birds (a call every few
    seconds), a cow bell far off now and then, and in some segments a cycle bell down the lane or a hand pump's creak; all
    low-passed at 3.6 kHz; 12 s segments with equal-power 2 s fades. at = the segment's start in the film: the birds, the
    bells and the pump sound only in the pauses between words (they sit in the voice's band)"""
    dur = float(np.clip(dur, 2.0, 600.0))
    n = B.n_of(dur); t = _t(n)
    rng = np.random.default_rng(seed)
    swell = 0.8 + 0.2 * np.sin(2 * np.pi * rng.uniform(0.03, 0.06) * t + seed)
    air_ = B.band_noise(n, 80, 500, np.ones(n), seed=seed, tilt=-1.4) * 0.28 * swell
    ev = np.zeros(n)

    def put(x, t_):
        s = B.n_of(t_)
        nz = np.nonzero(np.abs(x) > 1e-4)[0]
        if s >= n or (at is not None and len(nz) and _spoken(at + t_ + nz[0] / B.SR, at + t_ + nz[-1] / B.SR)):
            return
        ev[s:s + len(x)] += x[: n - s]
    tb = rng.uniform(0.5, 2.5)
    while tb < dur - 1.0:
        put(_call(seed * 13 + int(tb * 10), 0.10 * rng.uniform(0.5, 1.0)), tb)
        tb += rng.uniform(1.4, 3.4)
    if dur > 5.0 and rng.uniform() < 0.7:
        put(_cowbell(seed + 5, 0.16), rng.uniform(1.0, dur - 2.0))
    r = rng.uniform() if dur > 5.0 else 1.0
    if r < 0.18:
        put(_cyclebell(seed + 9, 0.07), rng.uniform(2.0, dur - 2.0))
    elif r < 0.30:
        put(_pump(seed + 11, 0.10), rng.uniform(2.0, dur - 2.5))
    return _lp((air_ + ev) * _fade(n, dur), 3600, order=6)


def _can1(seed, a):
    """one generic aluminium can set down on clay: a hollow aluminium knock and a dull clay thud"""
    n = B.n_of(0.22); t = _t(n)
    k = _metal(seed, 520.0, partials=(1.0, 1.71, 2.93, 4.12), decays=(0.07, 0.045, 0.02, 0.01), amp=0.12, dur=0.22, lp=2600)
    th = _thump(n, 150, 90, 0.025, 0.25)
    return (k + th) * a


def cans(seed, dur=0.6):
    """aluminium cans set down on the clay one after another (a wave: quick, then thinning)"""
    dur = float(np.clip(dur, 0.2, 2.0))
    return _lp(_scatter(seed, dur, lambda u: 9.0 * (1 - 0.5 * u), _can1, jitter=0.35), 2800)


def tin(seed, dur=0.5):
    """a small indigo tin plaque set down (or a numeral repainted): a soft tin tap; a short wave for many plaques"""
    dur = float(np.clip(dur, 0.12, 2.0))
    one = lambda s, a: _metal(s, 760.0, partials=(1.0, 2.2, 3.6), decays=(0.06, 0.025, 0.01), amp=0.10 * a, dur=0.18, lp=2400)  # noqa
    if dur < 0.2:
        return B._lead(one(seed, 1.0))
    return _lp(_scatter(seed, dur, lambda u: 8.0 * (1 - 0.4 * u), one, jitter=0.3), 2600)


def _pebble(seed, a):
    n = B.n_of(0.05); t = _t(n)
    return _lp(_thump(n, 520, 420, 0.004, 0.25) + B.band_noise(n, 500, 2000, np.exp(-t / 0.003), seed=seed) * 0.12, 2400) * a


def chit(seed):
    """a cream chit laid down and its pebble set on it: a soft paper tap and a small stone click"""
    n = B.n_of(0.25); t = _t(n)
    env = B.envelope([(0, 0), (0.08, 1), (0.5, 0.3), (1, 0)], n)
    x = B.band_noise(n, 400, 2200, env, seed=seed, tilt=-0.7) * 0.11
    i = B.n_of(0.07)
    x[i:i + B.n_of(0.05)] += _pebble(seed, 0.5)[: n - i]
    return B._lead(_lp(x, 2600))


def tap(seed):
    """a brass-headed nail / a small token tapped down: a short, round tap"""
    return B._lead(_metal(seed, 700.0, partials=(1.0, 2.6), decays=(0.05, 0.02), amp=0.12, dur=0.25, lp=2200))


def _chink(seed, a, f0=2000.0):
    return _metal(seed, f0, partials=(1.0, 2.31, 3.9), decays=(0.06, 0.02, 0.008), amp=a * 0.10, dur=0.16, lp=3200)


def _knock(seed, a):
    n = B.n_of(0.08); t = _t(n)
    return _lp(_thump(n, 240, 180, 0.012, 0.3) + B.band_noise(n, 300, 1200, np.exp(-t / 0.006), seed=seed) * 0.15, 1800) * a


def coin(seed, dur=0.7):
    """brass coins set on a wooden counter: small chinks in a quick wave, each with a soft wooden knock"""
    dur = float(np.clip(dur, 0.2, 2.0))
    out = _scatter(seed, dur, lambda u: 12.0 * (1 - 0.6 * u),
                   lambda s, a: _chink(s, a) + np.pad(_knock(s, a * 0.5), (0, B.n_of(0.16) - B.n_of(0.08))), jitter=0.45)
    return _lp(out, 3200)


def pat(seed):
    """a lime-white hand print pressed on the clay: a soft palm pat (a low thump and a little grit)"""
    n = B.n_of(0.25); t = _t(n)
    x = _thump(n, 120, 75, 0.035, 0.35) + B.band_noise(n, 200, 1400, np.exp(-t / 0.02), seed=seed, tilt=-0.8) * 0.10
    return B._lead(_lp(x, 1600))


def sack(seed):
    """a jute sack of powder set down softly: a low cloth thump and the powder settling (a short grainy hiss)"""
    n = B.n_of(0.5); t = _t(n)
    x = _thump(n, 115, 70, 0.06, 0.45) + B.band_noise(n, 200, 1500, np.exp(-t / 0.09), seed=seed, tilt=-0.6) * 0.12
    return B._lead(_lp(x, 1800))


def snip(seed):
    """the seal's wire snipped: a small dry metal snip and the wire's tiny spring"""
    n = B.n_of(0.3); t = _t(n)
    x = _metal(seed, 1900.0, partials=(1.0, 2.2), decays=(0.012, 0.006), amp=0.10, dur=0.3, lp=3000)
    x += B.band_noise(n, 900, 3000, np.exp(-t / 0.005), seed=seed) * 0.10
    i = B.n_of(0.05); m = n - i
    x[i:] += np.sin(2 * np.pi * 1100.0 * _t(m)) * np.exp(-_t(m) / 0.04) * 0.03
    return B._lead(_lp(x, 3000))


def lid(seed):
    """a can's lid slid off: a soft aluminium scrape (600-2200 Hz, a faint ring) and a light clink as it settles"""
    n = B.n_of(0.6); t = _t(n)
    env = B.envelope([(0, 0), (0.12, 0.8), (0.6, 0.5), (0.7, 0), (1, 0)], n)
    x = B.band_noise(n, 600, 2200, env, seed=seed, tilt=-0.5) * 0.08
    x += np.sin(2 * np.pi * 1180.0 * t) * env * 0.012
    i = B.n_of(0.45)
    x[i:] += _metal(seed + 1, 980.0, partials=(1.0, 2.4), decays=(0.05, 0.02), amp=0.07, dur=0.15, lp=2600)[: n - i]
    return _lp(x, 2800)


def chalk(seed):
    """the payoff chalked on a slate: a dry chalk stroke (uneven, grainy, 1-3 kHz) and a small tap at its end"""
    n = B.n_of(0.6); t = _t(n)
    env = B.envelope([(0, 0), (0.06, 0.9), (0.75, 0.6), (0.8, 0), (1, 0)], n) * (0.55 + 0.45 * np.sin(2 * np.pi * 9 * t) ** 2)
    x = B.band_noise(n, 1000, 3000, env, seed=seed, tilt=-0.3) * 0.08
    i = B.n_of(0.5)
    x[i:i + B.n_of(0.05)] += _tk(seed, 0.04, f=(600, 800))[: n - i]
    return _lp(x, 3100)


def pencil(seed):
    """a RECREATION card's words typed in: a short soft paper stroke, kept under 3.2 kHz"""
    n = B.n_of(0.42); t = _t(n)
    env = B.envelope([(0, 0), (0.1, 1), (0.8, 0.7), (1, 0)], n) * (0.65 + 0.35 * np.sin(2 * np.pi * 11 * t) ** 2)
    return B._lead(_lp(B.band_noise(n, 900, 3000, env, seed=seed, tilt=-0.4) * 0.10, 3200))


def stamp(seed):
    """a rubber stamp brought down on paper / the clay: a dull thump (170 -> 90 Hz) and a short rubbery slap"""
    n = B.n_of(0.4); t = _t(n)
    x = _thump(n, 170, 90, 0.045, 0.6) + B.band_noise(n, 300, 1500, np.exp(-t / 0.012), seed=seed) * 0.28
    return B._lead(_lp(x, 2400) * 0.8)


def pour(seed):
    """milk poured / flowing softly: a gentle trickle (300-1500 Hz) with a few small bubbles"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.9); t = _t(n)
    env = B.envelope([(0, 0), (0.15, 1), (0.7, 0.7), (1, 0)], n)
    x = B.band_noise(n, 300, 1500, env, seed=seed, tilt=-0.7) * 0.07
    for k in range(6):
        s = B.n_of(rng.uniform(0.05, 0.75)); m = B.n_of(0.05)
        tt = _t(m)
        b = np.sin(2 * np.pi * np.cumsum(np.linspace(rng.uniform(450, 800), rng.uniform(700, 1100), m)) / B.SR) * np.exp(-tt / 0.012)
        x[s:s + m] += b[: n - s] * 0.03
    return _lp(x, 2200)


def pole(seed):
    """a bamboo pole dropped across the route: a hollow wooden knock and one small bounce"""
    n = B.n_of(0.6); t = _t(n)
    def knock(m, a):
        tt = _t(m)
        return (np.sin(2 * np.pi * 310 * tt) * np.exp(-tt / 0.06) + 0.5 * np.sin(2 * np.pi * 720 * tt) * np.exp(-tt / 0.03)) * a
    x = knock(n, 0.22) + B.band_noise(n, 200, 1500, np.exp(-t / 0.01), seed=seed) * 0.10
    i = B.n_of(0.2)
    x[i:] += knock(n - i, 0.08)
    return B._lead(_lp(x, 2000))


def crate(seed):
    """a wooden crate's lid slid off: a muffled wooden drag (120-700 Hz) and a soft settle"""
    n = B.n_of(0.7); t = _t(n)
    env = B.envelope([(0, 0), (0.2, 1), (0.75, 0.6), (1, 0)], n)
    x = B.band_noise(n, 120, 700, env, seed=seed, tilt=-0.8) * 0.20
    i = B.n_of(0.55); m = n - i
    x[i:] += _thump(m, 140, 90, 0.03, 0.25)
    return _lp(x, 1400)


def brush(seed):
    """lime painted on with a dry brush (a bar drawn, a print washing out): a soft bristle stroke (300-1800 Hz)"""
    n = B.n_of(0.45); t = _t(n)
    env = B.envelope([(0, 0), (0.15, 1), (0.8, 0.6), (1, 0)], n) * (0.7 + 0.3 * np.sin(2 * np.pi * 7 * t) ** 2)
    return _lp(B.band_noise(n, 300, 1800, env, seed=seed, tilt=-0.7) * 0.09, 2000)


def page(seed):
    """a register's cover / a passbook opened: a soft cloth swoosh and the pages' light rustle"""
    n = B.n_of(0.7)
    env = B.envelope([(0, 0), (0.3, 1), (0.7, 0.5), (1, 0)], n)
    x = B.band_noise(n, B.sweep(250, 400, n), B.sweep(1200, 2200, n), env, seed=seed, tilt=-0.6) * 0.14
    return _lp(x, 2600)


def hum(seed):
    """the spray-dryer starting: a soft low whirr rising (110 / 220 Hz and air 100-500 Hz), then easing"""
    n = B.n_of(1.4); t = _t(n)
    env = B.envelope([(0, 0), (0.45, 1), (0.8, 0.7), (1, 0)], n)
    f = 95 + 25 * np.clip(t / 0.7, 0, 1)
    x = (np.sin(2 * np.pi * np.cumsum(f) / B.SR) + 0.4 * np.sin(4 * np.pi * np.cumsum(f) / B.SR)) * 0.10 * env
    x += B.band_noise(n, 100, 500, env, seed=seed, tilt=-1.0) * 0.10
    return _lp(x, 900)


def drip(seed, dur=0.6):
    """a milk drop that splits: a few soft plips (a 900 -> 500 Hz drop), thinning"""
    dur = float(np.clip(dur, 0.2, 1.5))

    def one(s, a):
        m = B.n_of(0.05); tt = _t(m)
        rng = np.random.default_rng(s)
        f = np.linspace(rng.uniform(800, 1000), rng.uniform(450, 560), m)
        return np.sin(2 * np.pi * np.cumsum(f) / B.SR) * np.exp(-tt / 0.012) * 0.07 * a
    return _lp(_scatter(seed, dur, lambda u: 10.0 * (1 - 0.6 * u), one, jitter=0.4), 2200)


def tick(seed, dur=0.6):
    """small soft ticks (squares lighting one by one)"""
    dur = float(np.clip(dur, 0.2, 3.0))
    out = _scatter(seed, dur, lambda u: 8.0, lambda s, a: _tk(s, a * 0.11, f=(700, 900), dec=0.003), jitter=0.25)
    return _lp(out, 2400)


def air(seed, dur=1.0):
    """a very soft air movement (a camera glide; the lift-off)"""
    dur = float(np.clip(dur, 0.4, 4.0))
    n = B.n_of(dur + 0.5); t = _t(n)
    env = np.sin(np.pi * np.clip(t / (dur + 0.5), 0, 1)) ** 1.6
    x = B.band_noise(n, B.sweep(150, 240, n), B.sweep(600, 1000, n), env, seed=seed, tilt=-0.8) * 0.28
    return _lp(x, 1400)


B.SOUNDS.update(yard=yard, cans=cans, tin=tin, chit=chit, tap=tap, coin=coin, pat=pat, sack=sack, snip=snip, lid=lid,
                chalk=chalk, pencil=pencil, stamp=stamp, pour=pour, pole=pole, crate=crate, brush=brush, page=page, hum=hum,
                drip=drip, tick=tick, air=air)


SFX_DB = -8.0                       # the effects bus gain in the mix (mix_final.py --sfx-db), for the guard below
GUARD_DB = 8.0                      # every word keeps at least this much more voice than effects + score in 1-4 kHz
PARAMS = ("dur", "at")
FLOOR = {"yard": 0.010}                    # the room bed is never cut out (a hole in the yard would be heard)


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
        if c["type"] == "yard":
            c["at"] = c["t"]                       # the yard's birds and bells wait for the pauses between words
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
