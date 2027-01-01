"""The film's sound-effects track: the skill's build_sfx.py primitives (read-only, imported) plus THE PLATFORMS AT 7:40's own
sounds, all synthesised (nothing to license), kept small and soft, nothing harsh, little above 4 kHz. The world: a suburban
railway station at 7:40 in the morning, seen from above:
    platform  the platform at 7:40 under the whole film: a low open-air bed (60-400 Hz wind and distant town rumble), the
              faint hum of the overhead wires; now and then, only in the pauses between words, a train passing far off (the
              rails ticking: soft, low-passed wheel clicks in pairs); low-passed at 3.4 kHz; `dur` (12 s segments every 10 s,
              so the word guard can turn one down)
    horn      a far train horn, once (the lift-off to the whole station): two soft low reed tones, far and low-passed
    steps     footsteps on the footbridge's steel chequer plate (the turns between chapters): a hollow metal tread, `dur`
    tin       a tin plate sliding into the black indicator board (the U payoffs): a short metal scrape and a soft clack
    bell      a small station bell, one soft stroke (a chapter's J numeral lights), low-passed
    clip      a ticket clipper's clack (an open-question ticket punched: answers A, B, C)
    card      a card ticket slid into its teak slot (chapter VI's rack)
    paper     a paper slip laid down / a page turned (labels, day sheets, letters)
    roller    a paint roller passing over cement (a yellow block or a painted bar rolled on), `dur`
    dabs      a stencil brush dabbing figures onto the platform (figures, lanes, cells painted in), `dur`
    tick      a small scale's click (a dial's needle, a clock, a day strip)
    tap       a soft tap on steel or enamel (a date plate, the mirror, the habit board, the loupe)
    thump     a rubber stamp pressed onto a card (RELEASED, NOT SALARY, FILERS ONLY ...)
    brush     a short brush stroke of paint (brackets, strikes, marks on a card)
    air       a very soft air movement (a camera glide; the lift-off), `dur`
No cash register, no siren, no announcement voice with words, no crowd chatter with words, no sting (chapters/finale.py
_sound builds the list).

    python3 .claude/skills/cinematic-film/scripts/render.py --project films/L042_india_salary --cues   # chapters/finale._sound
    python3 films/L042_india_salary/make_sfx.py                                                         # -> audio/sfx.wav

Before it writes the track, a guard turns down any cue that would sit under a spoken word with less than 8 dB of margin in
the voice's 1-4 kHz band, counting the ducked score of the last mix (audio/mix_music.wav) too (sfx_cues_final.json keeps
the gains used). The guard and the final render share ONE fixed scale (L033-L041's method: a bed lies under every word, so
the stock peak normalisation would undo every turn-down). Writes 24-bit PCM like build_sfx.py; reads the audio through
ffmpeg, so 24-bit files are read right. (L041's make_sfx.py is the model: its guard, its scale and its helpers are copied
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


# ---------------------------------------------------------------- the platform's sounds
def _rails(seed, a, dur=6.0):
    """a train passing far off: the wheels' clicks in pairs over the rail joints (clack-clack ... clack-clack), swelling and
    fading, with a low rumble under them; all low-passed (far)"""
    n = B.n_of(dur); t = _t(n)
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 2
    x = _bn(n, 40, 240, env, seed=seed, tilt=-1.2) * 0.55
    rng = np.random.default_rng(seed)
    at = 0.3
    while at < dur - 0.4:
        for dt in (0.0, 0.13):
            s = B.n_of(at + dt)
            c = _tk(seed + s, 0.5, f=(300, 520), dec=0.006, lp=1400)
            g = float(np.sin(np.pi * np.clip((at + dt) / dur, 0, 1)) ** 2)
            x[s:s + len(c)] += c[: n - s] * g
        at += 0.62 * rng.uniform(0.94, 1.06)
    return _lp(x, 1300) * a


def platform(seed, dur=12.0, at=None):
    """the platform at 7:40 under the whole film: an open-air bed (60-400 Hz: wind and the town far away), the faint hum of
    the overhead wires (50 / 100 Hz, barely there); now and then a train passing far off (the rails ticking), only in the
    pauses between words; low-passed at 3.4 kHz; 12 s segments with equal-power 2 s fades. at = the segment's start in the
    film"""
    dur = float(np.clip(dur, 2.0, 600.0))
    n = B.n_of(dur); t = _t(n)
    rng = np.random.default_rng(seed)
    air_ = _bn(n, 60, 400, np.ones(n), seed=seed, tilt=-1.5) * 0.24 * (1 + 0.18 * np.sin(2 * np.pi * 0.07 * t + rng.uniform(0, 6)))
    town = _bn(n, 90, 700, np.ones(n), seed=seed + 1, tilt=-1.0) * 0.035
    hum = (np.sin(2 * np.pi * 50.0 * t) + 0.4 * np.sin(2 * np.pi * 100.0 * t + 0.5)) * 0.005
    ev = np.zeros(n)

    def put(x, t_):
        s = B.n_of(t_)
        nz = np.nonzero(np.abs(x) > 1e-4)[0]
        if s >= n or (at is not None and len(nz) and _spoken(at + t_ + nz[0] / B.SR, at + t_ + nz[-1] / B.SR)):
            return
        ev[s:s + len(x)] += x[: n - s]
    r = rng.uniform() if dur > 6.0 else 1.0
    if r < 0.22:
        put(_rails(seed + 9, 0.30, min(6.0, dur - 1.0)), rng.uniform(0.3, max(0.4, dur - 6.5)))
    return _lp((air_ + town + hum + ev) * _fade(n, dur), 3400, order=6)


def horn(seed, dur=1.6):
    """a far train horn, once: two soft reed-like tones a minor third apart (about 220 and 262 Hz), a slow swell and fade,
    heavily low-passed and a little smeared (far away across the town)"""
    dur = float(np.clip(dur, 0.8, 3.0))
    n = B.n_of(dur); t = _t(n)
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.3
    y = np.zeros(n)
    for f0, g in ((220.0, 1.0), (261.6, 0.8)):
        ph = 2 * np.pi * f0 * t * (1 + 0.002 * np.sin(2 * np.pi * 0.8 * t))
        for k in range(1, 8):
            y += np.sin(k * ph) * g / k ** 1.2
    y = _lp(y * env, 900, order=4)
    echo = np.zeros(n)
    d = B.n_of(0.21)
    echo[d:] = y[:-d] * 0.35
    return (y + echo) * 0.05


def _plate_step(seed, a):
    """one footstep on a steel chequer plate: a hollow metal thud and a short ring"""
    n = B.n_of(0.25); t = _t(n)
    x = _thump(n, 140, 95, 0.03, 0.30) + _bn(n, 200, 1200, np.exp(-t / 0.010), seed=seed, tilt=-0.6) * 0.14
    x += _metal(seed, 310.0, partials=(1.0, 2.3, 3.9), decays=(0.09, 0.04, 0.02), amp=0.05, dur=0.25, lp=1800)
    return _lp(x, 1900) * a


def steps(seed, dur=1.0):
    """footsteps on the footbridge's steel plate (one every 0.34 s, a little softer as they cross)"""
    dur = float(np.clip(dur, 0.3, 3.0))
    return _lp(_scatter(seed, dur, lambda u: 2.9, _plate_step, amp_fn=lambda u: 1.0 - 0.4 * u, jitter=0.07), 2000)


def tin(seed):
    """a tin plate sliding into the indicator board: a short soft metal scrape, then a clack as it seats"""
    n = B.n_of(0.55); t = _t(n)
    env = B.envelope([(0, 0), (0.08, 1), (0.55, 0.5), (0.62, 0), (1, 0)], n)
    x = _bn(n, B.sweep(700, 900, n), B.sweep(1800, 2400, n), env, seed=seed, tilt=-0.5) * 0.05
    i = B.n_of(0.36)
    c = _metal(seed, 760.0, partials=(1.0, 2.4, 3.8), decays=(0.05, 0.02, 0.01), amp=0.10, dur=0.19, lp=2400)
    x[i:i + len(c)] += c[: n - i]
    return B._lead(_lp(x, 2600))


def bell(seed):
    """a small station bell, one soft stroke: a few bell partials (fundamental about 880 Hz) with long soft decays,
    low-passed under 3 kHz"""
    return B._lead(_metal(seed, 880.0, partials=(1.0, 2.0, 2.76, 3.2), decays=(0.9, 0.5, 0.25, 0.15), amp=0.06, dur=1.4,
                          lp=2800))


def clip(seed):
    """a ticket clipper's clack: two small steel jaws closing on card (a dry double click and a dull thud)"""
    n = B.n_of(0.25)
    x = np.zeros(n)
    c1 = _metal(seed, 1250.0, partials=(1.0, 2.1), decays=(0.012, 0.006), amp=0.09, dur=0.05, lp=2800)
    x[:len(c1)] += c1
    j = B.n_of(0.03)
    x[j:] += _thump(n - j, 240, 180, 0.012, 0.12)
    return B._lead(_lp(x, 2700))


def card(seed):
    """a card ticket slid into a teak slot: a short dry card swish and a small wooden knock"""
    n = B.n_of(0.35); t = _t(n)
    env = B.envelope([(0, 0), (0.1, 1), (0.6, 0.5), (0.7, 0), (1, 0)], n)
    x = _bn(n, 500, 2400, env, seed=seed, tilt=-0.6) * 0.07
    i = B.n_of(0.24)
    x[i:] += _thump(n - i, 320, 240, 0.01, 0.09)
    return B._lead(_lp(x, 2600))


def paper(seed):
    """a paper slip laid down / a page turned: a soft paper slide and a small press"""
    n = B.n_of(0.35); t = _t(n)
    env = B.envelope([(0, 0), (0.1, 1), (0.55, 0.4), (0.65, 0), (1, 0)], n)
    x = _bn(n, 400, 2300, env, seed=seed, tilt=-0.7) * 0.085
    i = B.n_of(0.22)
    x[i:] += _thump(n - i, 200, 150, 0.01, 0.08)
    return B._lead(_lp(x, 2500))


def roller(seed, dur=0.5):
    """a paint roller passing over cement: a soft, slightly wet swish (250-1600 Hz) with the roller's faint tick"""
    dur = float(np.clip(dur, 0.25, 1.2))
    n = B.n_of(dur); t = _t(n)
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 0.8
    x = _bn(n, 250, 1600, env, seed=seed, tilt=-0.8) * 0.10 * (1 + 0.25 * np.sin(2 * np.pi * 11 * t))
    return _lp(x, 1800)


def dabs(seed, dur=0.5):
    """a stencil brush dabbing painted figures onto the platform: a soft patter of bristle dabs, thinning"""
    dur = float(np.clip(dur, 0.2, 1.5))

    def one(s, a):
        m = B.n_of(0.06)
        return _lp(_bn(m, 300, 1500, np.exp(-_t(m) / 0.008), seed=s, tilt=-0.7) * 0.12 + _thump(m, 170, 130, 0.01, 0.06), 1700) * a
    return _lp(_scatter(seed, dur, lambda u: 14.0 * (1 - 0.5 * u), one, jitter=0.35), 1800)


def tick(seed):
    """a small scale's click (a dial's needle, a clock's hand, a day strip)"""
    return B._lead(_tk(seed, 0.07, f=(650, 850), dec=0.004, lp=2400))


def tap(seed):
    """a soft tap on steel or enamel (a date plate, the mirror's rim, the habit board)"""
    return B._lead(_metal(seed, 990.0, partials=(1.0, 2.6, 4.0), decays=(0.07, 0.025, 0.01), amp=0.08, dur=0.3, lp=2400))


def thump(seed):
    """a rubber stamp pressed onto a card: a soft low thud and a tiny paper rustle"""
    n = B.n_of(0.25); t = _t(n)
    x = _thump(n, 160, 110, 0.03, 0.22) + _bn(n, 400, 1600, np.exp(-t / 0.02), seed=seed, tilt=-0.6) * 0.05
    return B._lead(_lp(x, 1800))


def brush(seed):
    """a short brush stroke of paint (a bracket, a strike, a mark on a card)"""
    n = B.n_of(0.4); t = _t(n)
    env = B.envelope([(0, 0), (0.15, 1), (0.75, 0.6), (1, 0)], n)
    x = _bn(n, 500, 2200, env, seed=seed, tilt=-0.6) * 0.06
    return B._lead(_lp(x, 2400))


def air(seed, dur=1.0):
    """a very soft air movement (a camera glide; the lift-off)"""
    dur = float(np.clip(dur, 0.4, 4.0))
    n = B.n_of(dur + 0.5); t = _t(n)
    env = np.sin(np.pi * np.clip(t / (dur + 0.5), 0, 1)) ** 1.6
    x = _bn(n, B.sweep(150, 240, n), B.sweep(600, 1000, n), env, seed=seed, tilt=-0.8) * 0.28
    return _lp(x, 1400)


B.SOUNDS.update(platform=platform, horn=horn, steps=steps, tin=tin, bell=bell, clip=clip, card=card, paper=paper,
                roller=roller, dabs=dabs, tick=tick, tap=tap, thump=thump, brush=brush, air=air)


SFX_DB = -8.0                       # the effects bus gain in the mix (mix_final.py --sfx-db), for the guard below
GUARD_DB = 8.0                      # every word keeps at least this much more voice than effects + score in 1-4 kHz
PARAMS = ("dur", "at")
FLOOR = {"platform": 0.010}                # the platform bed is never cut out (a hole in it would be heard)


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
        if c["type"] == "platform":
            c["at"] = c["t"]                       # the far train waits for the pauses between words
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
