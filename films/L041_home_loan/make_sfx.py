"""The film's sound-effects track: the skill's build_sfx.py primitives (read-only, imported) plus THE STAIRWELL AT NIGHT's own
sounds, all synthesised (nothing to license), kept small and soft, nothing harsh, little above 4 kHz. The world: a housing
society's stairwell at night, seen from above:
    night     the stairwell at night under the whole film: a low room bed (60-400 Hz), a ceiling fan turning slowly far away
              (a soft swish at the blades' rate), the faint hum of a tube light; now and then, only in the pauses between
              words, a door latch far off or a train passing far away; low-passed at 3.4 kHz; `dur` (12 s segments every
              10 s, so the word guard can turn one down)
    steps     soft chappal steps on terrazzo, going down the flight (the turns between chapters), `dur`
    treads    terrazzo treads set one after another, each with a soft brass tap on its nosing (a stair laid), `dur`
    chips     marble chips poured softly into an inlay (a tread filling, a bar growing), `dur`
    brass     one soft brass tap (a strip, a step of a rate line, a ring segment)
    tile      terrazzo tiles set down (a square of cells, a grid), `dur`
    paper     a cream slip laid and pressed flat / a form slid across the floor
    pen       a pen click and a short stroke
    chalk     the payoff chalked on the society's notice board
    key       a key turning in a lock (a chapter's numeral lit on its granite plate)
    untie     a file's cotton tape pulled loose;  cover  the file's card cover lifted
    latch     a flat's door latch (a doorway's nameplate lit);  tin  a steel dabba's lid tapped
    air       a very soft air movement (a camera glide; the lift-off), `dur`
No cash-register ding, no siren or alarm on the rate rises, no lift bell, no sting, nothing that gloats or alarms
(chapters/finale.py _sound builds the list).

    python3 .claude/skills/cinematic-film/scripts/render.py --project films/L041_home_loan --cues   # chapters/finale._sound
    python3 films/L041_home_loan/make_sfx.py                                                       # -> audio/sfx.wav

Before it writes the track, a guard turns down any cue that would sit under a spoken word with less than 8 dB of margin in
the voice's 1-4 kHz band, counting the ducked score of the last mix (audio/mix_music.wav) too (sfx_cues_final.json keeps
the gains used). The guard and the final render share ONE fixed scale (L033-L040's method: a bed lies under every word, so
the stock peak normalisation would undo every turn-down). Writes 24-bit PCM like build_sfx.py; reads the audio through
ffmpeg, so 24-bit files are read right. (L040's make_sfx.py is the model: its guard, its scale and its helpers are copied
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


# ---------------------------------------------------------------- the stairwell's sounds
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


def _latch_far(seed, a):
    """a flat's door latch far off down the stairwell: a dull metal clack and its soft echo, low-passed"""
    n = B.n_of(1.0)
    out = np.zeros(n)
    for j, (dt, g) in enumerate(((0.0, 1.0), (0.11, 0.5), (0.26, 0.18))):
        c = _metal(seed + j, 430.0, partials=(1.0, 1.9, 3.1), decays=(0.05, 0.025, 0.01), amp=a * g, dur=0.3, lp=1500)
        s = B.n_of(dt)
        out[s:s + len(c)] += c[: n - s]
    return _lp(out, 1500)


def _train(seed, a, dur=7.0):
    """a train passing far away: a low rumble (35-220 Hz) that swells and fades, with the wheels' faint rhythm"""
    n = B.n_of(dur); t = _t(n)
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 2
    x = _bn(n, 35, 220, env, seed=seed, tilt=-1.2) * 0.9
    x *= 1 + 0.25 * np.sin(2 * np.pi * 2.3 * t) ** 8
    return _lp(x, 300) * a


_SPANS = []


def _spoken(a, b):
    """True if [a, b] (film seconds) touches a spoken word (audio/words.json, 0.2 s margin): the far sounds wait"""
    if not _SPANS:
        _SPANS.extend(sorted((x - 0.2, max(y, x + 0.08) + 0.2) for ws in json.loads((HERE / "audio" / "words.json").read_text())
                             ["lines"].values() for x, y in ws))
    return any(x < b and a < y for x, y in _SPANS if x < b + 1 and y > a - 1)


def night(seed, dur=12.0, at=None):
    """the stairwell at night under the whole film: a low room bed (60-400 Hz), a ceiling fan turning slowly far away (a soft
    150-700 Hz swish at about 3.3 Hz, the blades' rate), the faint hum of a tube light (100 / 200 Hz, barely there); now and
    then a door latch far off or a train far away; low-passed at 3.4 kHz; 12 s segments with equal-power 2 s fades. at = the
    segment's start in the film: the latch and the train sound only in the pauses between words"""
    dur = float(np.clip(dur, 2.0, 600.0))
    n = B.n_of(dur); t = _t(n)
    rng = np.random.default_rng(seed)
    room = _bn(n, 60, 400, np.ones(n), seed=seed, tilt=-1.4) * 0.26
    fan_rate = 3.3 + 0.1 * rng.uniform(-1, 1)
    fan = _bn(n, 150, 700, np.ones(n), seed=seed + 1, tilt=-1.1) * 0.05 * (0.55 + 0.45 * np.sin(2 * np.pi * fan_rate * t) ** 2)
    hum = (np.sin(2 * np.pi * 100.0 * t) + 0.35 * np.sin(2 * np.pi * 200.0 * t + 0.7)) * 0.006 * (1 + 0.15 * np.sin(2 * np.pi * 0.2 * t))
    ev = np.zeros(n)

    def put(x, t_):
        s = B.n_of(t_)
        nz = np.nonzero(np.abs(x) > 1e-4)[0]
        if s >= n or (at is not None and len(nz) and _spoken(at + t_ + nz[0] / B.SR, at + t_ + nz[-1] / B.SR)):
            return
        ev[s:s + len(x)] += x[: n - s]
    r = rng.uniform() if dur > 5.0 else 1.0
    if r < 0.30:
        put(_latch_far(seed + 5, 0.07), rng.uniform(1.0, dur - 2.0))
    elif r < 0.42:
        put(_train(seed + 9, 0.35, min(7.0, dur - 1.0)), 0.5)
    return _lp((room + fan + hum + ev) * _fade(n, dur), 3400, order=6)


def _slap(seed, a):
    """one soft chappal step on terrazzo: a rubber sole's slap and, 70 ms later, its strap flapping"""
    n = B.n_of(0.2); t = _t(n)
    x = _bn(n, 250, 1400, np.exp(-t / 0.012), seed=seed, tilt=-0.6) * 0.22 + _thump(n, 110, 80, 0.02, 0.25)
    i = B.n_of(0.07)
    x[i:] += _bn(n - i, 300, 1600, np.exp(-_t(n - i) / 0.008), seed=seed + 1, tilt=-0.6) * 0.08
    return _lp(x, 1800) * a


def steps(seed, dur=1.0):
    """soft chappal steps on terrazzo going down the flight (one every 0.3 s, a little softer as they go down)"""
    dur = float(np.clip(dur, 0.3, 3.0))
    return _lp(_scatter(seed, dur, lambda u: 3.3, _slap, amp_fn=lambda u: 1.0 - 0.45 * u, jitter=0.08), 1900)


def _tread1(seed, a):
    """one terrazzo tread set: a soft stone knock and the faint ring of its brass nosing"""
    n = B.n_of(0.2); t = _t(n)
    k = _thump(n, 190, 130, 0.02, 0.28) + _bn(n, 300, 1400, np.exp(-t / 0.006), seed=seed) * 0.10
    ring = _metal(seed, 980.0, partials=(1.0, 2.7), decays=(0.05, 0.02), amp=0.05, dur=0.2, lp=2400)
    return (k + ring) * a


def treads(seed, dur=0.6):
    """terrazzo treads set one after another (a wave: quick, then thinning), each with a soft brass tap"""
    dur = float(np.clip(dur, 0.2, 2.0))
    return _lp(_scatter(seed, dur, lambda u: 10.0 * (1 - 0.5 * u), _tread1, jitter=0.3), 2400)


def chips(seed, dur=0.5):
    """marble chips poured softly into an inlay: a dense patter of tiny stone clicks (400-2000 Hz), thinning"""
    dur = float(np.clip(dur, 0.2, 1.5))

    def grain(s, a):
        return _tk(s, 0.12 * a, f=(700, 1900), dec=0.0015, lp=2200)
    return _lp(_scatter(seed, dur, lambda u: 60.0 * (1 - 0.7 * u), grain, jitter=0.6), 2200)


def brass(seed):
    """one soft brass tap (a strip tapped, a rate line's step, a ring segment)"""
    return B._lead(_metal(seed, 880.0, partials=(1.0, 2.62, 4.1), decays=(0.07, 0.025, 0.01), amp=0.10, dur=0.3, lp=2400))


def tile(seed, dur=0.5):
    """terrazzo tiles set down one after another: soft stone taps in a wave"""
    dur = float(np.clip(dur, 0.2, 2.0))
    one = lambda s, a: _lp(_thump(B.n_of(0.08), 230, 170, 0.012, 0.22) + _bn(B.n_of(0.08), 400, 1500,  # noqa
                                                                                       np.exp(-_t(B.n_of(0.08)) / 0.004), seed=s) * 0.08, 1800) * a
    return _lp(_scatter(seed, dur, lambda u: 9.0 * (1 - 0.5 * u), one, jitter=0.3), 2000)


def paper(seed):
    """a cream slip laid on the terrazzo and pressed flat with its tape: a soft paper slide and a small press"""
    n = B.n_of(0.35); t = _t(n)
    env = B.envelope([(0, 0), (0.1, 1), (0.55, 0.4), (0.65, 0), (1, 0)], n)
    x = _bn(n, 400, 2300, env, seed=seed, tilt=-0.7) * 0.09
    i = B.n_of(0.22)
    x[i:] += _thump(n - i, 200, 150, 0.01, 0.10)
    return B._lead(_lp(x, 2500))


def pen(seed):
    """a pen's click and a short stroke"""
    n = B.n_of(0.35); t = _t(n)
    x = _tk(seed, 0.05, f=(900, 1200), dec=0.002)
    x = np.pad(x, (0, n - len(x)))
    env = B.envelope([(0, 0), (0.2, 0), (0.3, 1), (0.8, 0.6), (1, 0)], n)
    x += _bn(n, 800, 2600, env, seed=seed, tilt=-0.5) * 0.05
    return B._lead(_lp(x, 2800))


def chalk(seed):
    """the payoff chalked on the notice board: a dry chalk stroke (uneven, grainy, 1-3 kHz) and a small tap at its end"""
    n = B.n_of(0.6); t = _t(n)
    env = B.envelope([(0, 0), (0.06, 0.9), (0.75, 0.6), (0.8, 0), (1, 0)], n) * (0.55 + 0.45 * np.sin(2 * np.pi * 9 * t) ** 2)
    x = _bn(n, 1000, 3000, env, seed=seed, tilt=-0.3) * 0.08
    i = B.n_of(0.5)
    x[i:i + B.n_of(0.05)] += _tk(seed, 0.04, f=(600, 800))[: n - i]
    return _lp(x, 3100)


def key(seed):
    """a key turning in a lock: a small click, the short turn, and the bolt's dull clack"""
    n = B.n_of(0.45); t = _t(n)
    x = np.zeros(n)
    c1 = _metal(seed, 1500.0, partials=(1.0, 2.3), decays=(0.01, 0.005), amp=0.07, dur=0.06, lp=2800)
    x[:len(c1)] += c1
    i = B.n_of(0.08); m = B.n_of(0.18)
    x[i:i + m] += _bn(m, 700, 2200, B.envelope([(0, 0), (0.3, 1), (1, 0)], m), seed=seed) * 0.03
    j = B.n_of(0.27)
    c2 = _metal(seed + 1, 620.0, partials=(1.0, 1.8, 2.9), decays=(0.04, 0.02, 0.01), amp=0.09, dur=0.18, lp=2000)
    x[j:j + len(c2)] += c2[: n - j]
    return B._lead(_lp(x, 2600))


def untie(seed):
    """a file's cotton tape pulled loose: a soft cloth zip (300-1800 Hz, rising) and the tape's flop"""
    n = B.n_of(0.45); t = _t(n)
    env = B.envelope([(0, 0), (0.15, 1), (0.6, 0.6), (0.7, 0), (1, 0)], n)
    x = _bn(n, B.sweep(300, 500, n), B.sweep(1200, 1800, n), env, seed=seed, tilt=-0.6) * 0.10
    i = B.n_of(0.33)
    x[i:] += _thump(n - i, 160, 110, 0.015, 0.08)
    return B._lead(_lp(x, 2200))


def cover(seed):
    """the file's card cover lifted away: a soft cardboard swish and a light flap"""
    n = B.n_of(0.55); t = _t(n)
    env = B.envelope([(0, 0), (0.35, 1), (0.7, 0.4), (1, 0)], n)
    x = _bn(n, B.sweep(200, 350, n), B.sweep(900, 1600, n), env, seed=seed, tilt=-0.7) * 0.12
    return _lp(x, 2000)


def latch(seed):
    """a flat's door latch (a nameplate lit): a dull metal clack"""
    return B._lead(_metal(seed, 470.0, partials=(1.0, 1.9, 3.1), decays=(0.05, 0.025, 0.01), amp=0.10, dur=0.3, lp=1900))


def tin(seed):
    """a steel dabba's lid tapped: a short hollow steel tap"""
    return B._lead(_metal(seed, 1040.0, partials=(1.0, 2.2, 3.5), decays=(0.06, 0.02, 0.008), amp=0.08, dur=0.25, lp=2400))


def air(seed, dur=1.0):
    """a very soft air movement (a camera glide; the lift-off)"""
    dur = float(np.clip(dur, 0.4, 4.0))
    n = B.n_of(dur + 0.5); t = _t(n)
    env = np.sin(np.pi * np.clip(t / (dur + 0.5), 0, 1)) ** 1.6
    x = _bn(n, B.sweep(150, 240, n), B.sweep(600, 1000, n), env, seed=seed, tilt=-0.8) * 0.28
    return _lp(x, 1400)


B.SOUNDS.update(night=night, steps=steps, treads=treads, chips=chips, brass=brass, tile=tile, paper=paper, pen=pen, chalk=chalk,
                key=key, untie=untie, cover=cover, latch=latch, tin=tin, air=air)


SFX_DB = -8.0                       # the effects bus gain in the mix (mix_final.py --sfx-db), for the guard below
GUARD_DB = 8.0                      # every word keeps at least this much more voice than effects + score in 1-4 kHz
PARAMS = ("dur", "at")
FLOOR = {"night": 0.010}                   # the room bed is never cut out (a hole in the night would be heard)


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
        if c["type"] == "night":
            c["at"] = c["t"]                       # the far latch and the train wait for the pauses between words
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
