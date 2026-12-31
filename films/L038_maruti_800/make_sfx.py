"""The film's sound-effects track: the skill's build_sfx.py primitives (read-only, imported) plus THE LINE's own sounds, all
synthesised (nothing to license), kept small and soft, nothing harsh, little above 4 kHz. The world: an Indian car plant's
assembly hall on a winter morning, seen from above; one slat conveyor winds through it:
    hall      a quiet factory hall under the whole film: a far low hum (the 100 Hz of 50 Hz mains, very faint) and a far
              machinery wash (35-900 Hz, slow swells), all under 1 kHz; `dur` (12 s segments every 10 s, so the word guard can
              turn one down)
    belt      the conveyor's soft slat clicks (4.7 a second: a slat over the two end rollers, as the board's slats run at 150
              world px a second with a 64 px pitch) over a soft roller rumble; `dur`
    winddown  the line slowing to a stop (6B, "Firebrick"): the clicks slow evenly to nothing over 1.8 s while the drive's
              hum falls, then a soft final clunk
    hiss      a pneumatic air release far away (in the turns)
    door      a car door shut softly, heard across the hall (the last 800 leaves, after line 77)
    clip      a clipboard clip snapping on a job card / a typed card (cards lit)
    tag       a manila tag swinging on its string (tags lit; a dust cover's tag)
    stamp     a rubber stamp on card or steel;  clunk  a boom barrier's arm landing (3E)
    crate     a pine crate set down / its lid lifted (kits, the export crate, the container)
    cloth     a dust cover pulled off a car
    slider    a steel slider running along the share rack;  slide  a plate or a bundle sliding on steel / concrete
    roll      a car rolling up off the belt on soft tyres;  roller  parts boxes rolling down a roller lane
    tray      car shapes lighting in their trays (soft plastic ticks);  tick  small soft ticks (pegs, pins, slats, bores)
    coin      small brass chinks (4D's coins turning brass)
    pencil    a pencil on paper (highlights, brackets);  spray  a stencil sprayed on the floor (the payoffs, the numerals)
    flap      the split-flap board's soft clatter (6E)
    air       a very soft air movement (a camera glide; the lift-off), `dur`
No sting, no cash register, no siren, nothing that gloats or alarms (chapters/finale.py _sound builds the list).

    python3 .claude/skills/cinematic-film/scripts/render.py --project films/L038_maruti_800 --cues   # chapters/finale._sound
    python3 films/L038_maruti_800/make_sfx.py                                                       # -> audio/sfx.wav

Before it writes the track, a guard turns down any cue that would sit under a spoken word with less than 8 dB of margin in
the voice's 1-4 kHz band, counting the ducked score of the last mix (audio/mix_music.wav) too (sfx_cues_final.json keeps
the gains used). The guard and the final render share ONE fixed scale (L033-L037's method: a hall bed lies under every
word, so the stock peak normalisation would undo every turn-down). Writes 24-bit PCM like build_sfx.py; reads the audio
through ffmpeg, so 24-bit files are read right. (L037's make_sfx.py is the model: its guard, its scale and its helpers are
copied unchanged; the sounds are this film's.)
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


# ---------------------------------------------------------------- the hall's sounds
def _fade(n, dur, f=2.0):
    t = _t(n)
    return np.sin(np.pi / 2 * np.clip(t / f, 0, 1)) * np.sin(np.pi / 2 * np.clip((dur - t) / f, 0, 1))


def hall(seed, dur=12.0):
    """a quiet factory hall: a far machinery wash (35-420 Hz with slow swells, a fainter 300-900 Hz air) and a very faint
    100 Hz mains hum with its 200 Hz partner; all under 1 kHz; 12 s segments with equal-power 2 s fades"""
    dur = float(np.clip(dur, 2.0, 600.0))
    n = B.n_of(dur); t = _t(n)
    rng = np.random.default_rng(seed)
    swell = 0.80 + 0.20 * np.sin(2 * np.pi * rng.uniform(0.03, 0.06) * t + seed) * np.sin(2 * np.pi * 0.017 * t + 0.7 * seed)
    low = B.band_noise(n, 35, 420, np.ones(n), seed=seed, tilt=-1.4) * 0.42 * swell
    air_ = B.band_noise(n, 300, 900, np.ones(n), seed=seed + 1, tilt=-0.9) * 0.08
    hum = (np.sin(2 * np.pi * 100.0 * t + seed) * 0.020 + np.sin(2 * np.pi * 200.0 * t + 2 * seed) * 0.007) * (0.9 + 0.1 * swell)
    return _lp((low + air_ + hum) * _fade(n, dur), 1000, order=6)


def _slat(seed, a):
    """one slat passing over the end roller: a dull soft knock (a 140 Hz thump and a short 300-1100 Hz knock)"""
    n = B.n_of(0.12); t = _t(n)
    x = _thump(n, 150, 110, 0.018, 0.5) + B.band_noise(n, 300, 1100, np.exp(-t / 0.006), seed=seed) * 0.25
    return _lp(x, 1800) * a


def belt(seed, dur=10.0):
    """the conveyor running: soft slat knocks 4.68 a second (slight irregularity) over a soft roller rumble (80-380 Hz)"""
    dur = float(np.clip(dur, 1.0, 30.0))
    n = B.n_of(dur + 0.2)
    out = _scatter(seed, dur, lambda u: 4.68, lambda s, a: _slat(s, a * 0.24), jitter=0.04)[:n]
    out = np.pad(out, (0, max(0, n - len(out))))[:n]
    rum = B.band_noise(n, 80, 380, np.ones(n), seed=seed + 3, tilt=-1.0) * 0.06
    return _lp((out + rum) * _fade(n, dur + 0.2, 0.6), 2000)


def winddown(seed, dur=2.6, r0=4.68, d=1.8):
    """the line slows to a stop: the slat knocks (r0 a second, as in `belt`) slow evenly to nothing over d = 1.8 s (the
    board's own wind-down: the slat phase is r0 (t - t^2 / 2d)), the drive's hum falls from 110 to 40 Hz and fades, then one
    soft clunk as it stands still"""
    n = B.n_of(dur); t = _t(n); out = np.zeros(n)
    k = 1
    while k < r0 * d / 2:
        at = d * (1 - np.sqrt(1 - 2 * k / (r0 * d)))           # the k-th knock: r0 (at - at^2 / 2d) = k
        c = _slat(seed + k, 0.28 * (1 - at / d) ** 0.3)
        i = B.n_of(at); out[i:i + len(c)] += c[: n - i]
        k += 1
    f = 110.0 - 70.0 * np.clip(t / d, 0, 1)
    hum = np.sin(2 * np.pi * np.cumsum(f) / B.SR) * 0.05 * np.clip(1 - t / (d + 0.2), 0, 1) ** 1.5
    rum = B.band_noise(n, 80, 380, np.clip(1 - t / d, 0, 1), seed=seed + 5, tilt=-1.0) * 0.06
    end = np.zeros(n); i = B.n_of(d + 0.05); m = n - i
    end[i:] = _thump(m, 120, 80, 0.04, 0.35) + B.band_noise(m, 200, 900, np.exp(-_t(m) / 0.01), seed=seed + 7) * 0.12
    return _lp(out + hum + rum + end, 1800)


def hiss(seed):
    """a pneumatic air release far away across the hall: a valve tick and a soft hiss (600-2400 Hz) that falls away"""
    n = B.n_of(0.9); t = _t(n)
    env = np.minimum(1.0, t / 0.02) * np.exp(-t / 0.22)
    x = B.band_noise(n, 600, 2400, env, seed=seed, tilt=-0.6) * 0.20
    x[: B.n_of(0.05)] += _tk(seed, 0.10, f=(900, 1100))[: B.n_of(0.05)]
    return _lp(x, 2800)


def door(seed):
    """a car door shut softly, heard across the hall: a low body thump (90 -> 60 Hz), a damped latch click and a little
    panel resonance, low-passed at 1.8 kHz"""
    n = B.n_of(0.7); t = _t(n)
    body = _thump(n, 95, 60, 0.07, 0.55) + B.band_noise(n, 180, 420, np.exp(-t / 0.05), seed=seed) * 0.20
    latch = _metal(seed + 2, 880.0, partials=(1.0, 2.3), decays=(0.025, 0.01), amp=0.10, dur=0.12, lp=1800)
    out = body.copy(); i = B.n_of(0.012); out[i:i + len(latch)] += latch[: n - i]
    return B._lead(_lp(out, 1800) * 0.8)


def clip(seed):
    """a clipboard clip snapping onto a card: a short steel click (two partials near 1.3 / 2.6 kHz) and a soft paper tap"""
    n = B.n_of(0.18); t = _t(n)
    m = _metal(seed, 1300.0, partials=(1.0, 2.05), decays=(0.025, 0.010), amp=0.16, dur=0.18, lp=3000)
    tap = _thump(n, 220, 160, 0.010, 0.10)
    return B._lead(_lp(m[:n] + tap, 3000))


def tag(seed):
    """a manila tag swinging on its string: a soft paper flutter (500-2400 Hz, a 14 Hz flutter) and a tiny string tick"""
    n = B.n_of(0.34); t = _t(n)
    env = B.envelope([(0, 0), (0.15, 1), (0.6, 0.5), (1, 0)], n) * (0.55 + 0.45 * np.sin(2 * np.pi * 14 * t) ** 2)
    x = B.band_noise(n, 500, 2400, env, seed=seed, tilt=-0.6) * 0.13
    x[: B.n_of(0.05)] += _tk(seed, 0.06, f=(700, 900))[: B.n_of(0.05)]
    return B._lead(_lp(x, 2800))


def stamp(seed):
    """a rubber stamp brought down on card: a dull thump (170 -> 90 Hz) and a short rubbery slap (300-1500 Hz)"""
    n = B.n_of(0.4); t = _t(n)
    x = _thump(n, 170, 90, 0.045, 0.6) + B.band_noise(n, 300, 1500, np.exp(-t / 0.012), seed=seed) * 0.28
    return B._lead(_lp(x, 2400) * 0.8)


def clunk(seed):
    """a boom barrier's striped arm landing in its rest: a low steel clunk"""
    n = B.n_of(0.5)
    m = _metal(seed, 180.0, partials=(1.0, 2.5, 4.1), decays=(0.12, 0.05, 0.02), amp=0.32, dur=0.5, lp=1800)
    return B._lead(_lp(m + _thump(n, 120, 70, 0.04, 0.4), 1800) * 0.7)


def crate(seed):
    """a pine crate set down / its lid lifted and laid: a wooden knock (150-900 Hz) and a low thump"""
    n = B.n_of(0.45); t = _t(n)
    x = _thump(n, 140, 90, 0.035, 0.5) + B.band_noise(n, 150, 900, np.exp(-t / 0.02), seed=seed, tilt=-0.4) * 0.30
    return B._lead(_lp(x, 2000) * 0.8)


def cloth(seed):
    """a dust cover pulled off a car: a cloth swish that rises and falls (300-2000 Hz)"""
    n = B.n_of(0.8)
    env = B.envelope([(0, 0), (0.35, 1), (0.7, 0.5), (1, 0)], n)
    return _lp(B.band_noise(n, B.sweep(300, 500, n), B.sweep(1400, 2000, n), env, seed=seed, tilt=-0.5) * 0.18, 2400)


def slider(seed):
    """a steel slider running along the share rack: a short soft metal scrape and a small stop click"""
    n = B.n_of(0.55); t = _t(n)
    env = B.envelope([(0, 0), (0.15, 0.8), (0.75, 0.6), (0.8, 0), (1, 0)], n)
    x = B.band_noise(n, 400, 1800, env, seed=seed, tilt=-0.5) * 0.12
    i = B.n_of(0.44); x[i:] += _metal(seed + 1, 980.0, partials=(1.0, 2.4), decays=(0.03, 0.01), amp=0.10, dur=0.11, lp=2400)[: n - i]
    return _lp(x, 2600)


def slide(seed):
    """a plate or a bundle sliding on steel / concrete: a low soft scrape (200-900 Hz)"""
    n = B.n_of(0.5)
    env = B.envelope([(0, 0), (0.2, 1), (0.8, 0.6), (1, 0)], n)
    return _lp(B.band_noise(n, 200, 900, env, seed=seed, tilt=-0.7) * 0.18, 1600)


def roll(seed):
    """a car rolling up off the belt on soft tyres: a low rolling rumble (70-400 Hz) that swells and settles"""
    n = B.n_of(0.9)
    env = B.envelope([(0, 0), (0.3, 1), (0.8, 0.5), (1, 0)], n)
    return _lp(B.band_noise(n, 70, 400, env, seed=seed, tilt=-1.0) * 0.30, 900)


def roller(seed, dur=1.2):
    """parts boxes rolling down a roller lane: soft rumbling rolls with a bump at each roller"""
    dur = float(np.clip(dur, 0.4, 3.0))
    n = B.n_of(dur + 0.2)
    rum = B.band_noise(n, 90, 500, B.envelope([(0, 0), (0.2, 1), (0.8, 0.8), (1, 0)], n), seed=seed, tilt=-0.9) * 0.10
    bumps = _scatter(seed, dur, lambda u: 7.0, lambda s, a: _thump(B.n_of(0.06), 200, 150, 0.012, a * 0.10), jitter=0.2)[:n]
    bumps = np.pad(bumps, (0, max(0, n - len(bumps))))[:n]
    return _lp(rum + bumps, 1400)


def tray(seed, dur=0.8):
    """car shapes lighting in their trays: soft plastic ticks, quick at first, thinning out"""
    dur = float(np.clip(dur, 0.2, 3.0))
    out = _scatter(seed, dur, lambda u: 16.0 * (1 - 0.7 * u), lambda s, a: _tk(s, a * 0.10, f=(900, 1500), dec=0.002), jitter=0.5)
    return _lp(out, 2600)


def tick(seed, dur=0.8):
    """small soft ticks (pegs hung, pins popping up, slats, an engine's bores)"""
    dur = float(np.clip(dur, 0.2, 5.0))
    out = _scatter(seed, dur, lambda u: 9.0, lambda s, a: _tk(s, a * 0.14, f=(800, 1000), dec=0.003), jitter=0.25)
    return _lp(out, 2400)


def coin(seed, dur=0.8):
    """small brass chinks in a wave (4D's coins turning brass)"""
    dur = float(np.clip(dur, 0.2, 3.0))
    out = _scatter(seed, dur, lambda u: 11.0, lambda s, a: _metal(s, 1700.0, partials=(1.0, 2.2), decays=(0.04, 0.012),
                                                                 amp=a * 0.06, dur=0.12, lp=3000), jitter=0.5)
    return _lp(out, 3000)


def pencil(seed):
    """a pencil on paper: a short grainy stroke, kept under 3.2 kHz"""
    n = B.n_of(0.42); t = _t(n)
    env = B.envelope([(0, 0), (0.1, 1), (0.8, 0.7), (1, 0)], n) * (0.65 + 0.35 * np.sin(2 * np.pi * 11 * t) ** 2)
    return B._lead(_lp(B.band_noise(n, 900, 3000, env, seed=seed, tilt=-0.4) * 0.12, 3200))


def spray(seed):
    """a stencil sprayed onto the floor: a soft short airbrush hiss (700-2600 Hz), kept under 3 kHz"""
    n = B.n_of(0.55)
    env = B.envelope([(0, 0), (0.12, 1), (0.75, 0.8), (1, 0)], n)
    return _lp(B.band_noise(n, 700, 2600, env, seed=seed, tilt=-0.8) * 0.12, 2800)


def flap(seed, dur=0.8):
    """the split-flap board flipping: a soft quick clatter of small plastic flaps"""
    dur = float(np.clip(dur, 0.3, 2.0))
    out = _scatter(seed, dur, lambda u: 24.0, lambda s, a: _tk(s, a * 0.12, f=(1100, 1700), dec=0.0025, lp=3000), jitter=0.35)
    return _lp(out, 3000)


def air(seed, dur=1.0):
    """a very soft air movement"""
    dur = float(np.clip(dur, 0.4, 4.0))
    n = B.n_of(dur + 0.5); t = _t(n)
    env = np.sin(np.pi * np.clip(t / (dur + 0.5), 0, 1)) ** 1.6
    x = B.band_noise(n, B.sweep(150, 240, n), B.sweep(600, 1000, n), env, seed=seed, tilt=-0.8) * 0.28
    return _lp(x, 1400)


B.SOUNDS.update(hall=hall, belt=belt, winddown=winddown, hiss=hiss, door=door, clip=clip, tag=tag, stamp=stamp, clunk=clunk,
                crate=crate, cloth=cloth, slider=slider, slide=slide, roll=roll, roller=roller, tray=tray, tick=tick, coin=coin,
                pencil=pencil, spray=spray, flap=flap, air=air)


SFX_DB = -8.0                       # the effects bus gain in the mix (mix_final.py --sfx-db), for the guard below
GUARD_DB = 8.0                      # every word keeps at least this much more voice than effects + score in 1-4 kHz
PARAMS = ("dur",)
FLOOR = {"hall": 0.010, "belt": 0.006}    # the hall bed is never cut out (a hole in the hall would be heard)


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
