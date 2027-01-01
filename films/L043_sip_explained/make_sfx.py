"""The film's sound-effects track: the skill's build_sfx.py primitives (read-only, imported) plus THE GODOWN AT DUSK's own
sounds, all synthesised (nothing to license), kept small and soft, nothing harsh, little above 4 kHz. The world: a wholesale
grain godown's floor at dusk, seen from above:
    godown    the godown at dusk under the whole film: a low room tone (40-300 Hz: the big stone hall), a faint slow draught
              through the doors (150-800 Hz); now and then, only in the pauses between words, a hurricane lantern's faint
              creak; low-passed at 3 kHz; `dur` (12 s segments every 10 s, so the word guard can turn one down)
    sack      a jute sack set down on timber dunnage: a soft low thud, the sackcloth's rustle, the timber's small knock
    pour      a short, low-passed pour of grain into a bin (a patter of grains thickening, then thinning), `dur`
    scoop     a scoop in grain (a heap grows): a short granular swish and the scoop's wooden knock
    chalk     chalk on slate (a slate's line lit, a tick, a bracket, a payoff chalked): two or three short soft strokes
    snap      a mason's chalk line snapped on the floor (the red chalk line): a soft low thwack
    knock     a timber block set down (V's staircase of caps, 3D's sacks): a small dry wooden knock
    tick      a small iron scale weight set down (a dial, a count, a bar): a soft short clink
    paper     a card or tag laid down (RECREATION cards, manila tags, the register)
    lock      a padlock's click, once (1E: the trustee's padlock)
    scale     the platform scale's iron beam settling and its poise sliding (each turn crosses the scale), `dur`
    creak     a hurricane lantern's faint creak on its hook (twice, in long pauses)
    bird      a far evening bird, once (in line 93's 3 s gap, as the camera lifts off over the whole godown)
    air       a very soft air movement (a camera glide; the lift-off), `dur`
No cash register, no coins, no siren, no voices with words, no crowd chatter (chapters/finale.py _sound builds the list).

    python3 .claude/skills/cinematic-film/scripts/render.py --project films/L043_sip_explained --cues   # chapters/finale._sound
    python3 films/L043_sip_explained/make_sfx.py                                                         # -> audio/sfx.wav

Before it writes the track, a guard turns down any cue that would sit under a spoken word with less than 8 dB of margin in
the voice's 1-4 kHz band, counting the ducked score of the last mix (audio/mix_music.wav) too (sfx_cues_final.json keeps
the gains used). The guard and the final render share ONE fixed scale (L033-L042's method). Writes 24-bit PCM like
build_sfx.py; reads the audio through ffmpeg, so 24-bit files are read right. (L042's make_sfx.py is the model: its guard, its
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


# ---------------------------------------------------------------- the godown's sounds
def creak(seed, a=1.0):
    """a hurricane lantern's faint creak on its iron hook: a slow stick-slip (a train of small friction pulses, 30-60 a
    second, pitch drifting 320 -> 420 Hz), 0.7 s, low-passed at 1.8 kHz"""
    n = B.n_of(0.75); t = _t(n)
    rng = np.random.default_rng(seed)
    rate = 38 + 20 * np.sin(np.pi * t / 0.75)
    ph = np.cumsum(rate) / B.SR
    pulses = (np.sin(2 * np.pi * ph) > 0.92).astype(float)
    x = sosfilt_bp(pulses, 300, 1500) * 0.6
    x += np.sin(2 * np.pi * np.cumsum(B.sweep(320, 420, n)) / B.SR) * 0.15 * (np.sin(2 * np.pi * ph) > 0.5)
    env = np.sin(np.pi * np.clip(t / 0.75, 0, 1)) ** 1.5
    return _lp(x * env, 1800) * 0.06 * a * rng.uniform(0.9, 1.0)


def sosfilt_bp(x, lo, hi):
    return _bp(x, lo, hi)


def godown(seed, dur=12.0, at=None):
    """the godown at dusk under the whole film: a low room tone (40-300 Hz: the stone hall), a faint slow draught through the
    doors (150-800 Hz, swelling and easing); now and then a lantern's faint creak, only in the pauses between words; low-passed
    at 3 kHz; 12 s segments with equal-power 2 s fades. at = the segment's start in the film"""
    dur = float(np.clip(dur, 2.0, 600.0))
    n = B.n_of(dur); t = _t(n)
    rng = np.random.default_rng(seed)
    room = _bn(n, 40, 300, np.ones(n), seed=seed, tilt=-1.6) * 0.22
    draught = _bn(n, 150, 800, np.ones(n), seed=seed + 1, tilt=-1.0) * 0.05 * (1 + 0.5 * np.sin(2 * np.pi * 0.05 * t + rng.uniform(0, 6)))
    ev = np.zeros(n)

    def put(x, t_):
        s = B.n_of(t_)
        nz = np.nonzero(np.abs(x) > 1e-4)[0]
        if s >= n or (at is not None and len(nz) and _spoken(at + t_ + nz[0] / B.SR, at + t_ + nz[-1] / B.SR)):
            return
        ev[s:s + len(x)] += x[: n - s]
    if dur > 6.0 and rng.uniform() < 0.18:
        put(creak(seed + 9, 0.8), rng.uniform(0.5, dur - 1.5))
    return _lp((room + draught + ev) * _fade(n, dur), 3000, order=6)


def sack(seed):
    """a jute sack set down on timber dunnage: a soft low thud (95 -> 60 Hz), the sackcloth's short rustle, the timber's small
    knock under it"""
    n = B.n_of(0.4); t = _t(n)
    x = _thump(n, 95, 60, 0.06, 0.35)
    x += _bn(n, 300, 1800, np.exp(-t / 0.05), seed=seed, tilt=-0.8) * 0.07
    x += _thump(n, 210, 170, 0.015, 0.06)
    return B._lead(_lp(x, 1900))


def _grain_click(s, a):
    m = B.n_of(0.012)
    tt = _t(m)
    rng = np.random.default_rng(s)
    return _lp(np.sin(2 * np.pi * rng.uniform(900, 2200) * tt) * np.exp(-tt / 0.0015), 2600) * a


def pour(seed, dur=0.8):
    """a short pour of grain into a bin: a patter of grains thickening then thinning (clicks at up to 240 a second over a
    soft 300-2000 Hz hiss), low-passed at 2.2 kHz"""
    dur = float(np.clip(dur, 0.3, 2.0))
    n = B.n_of(dur + 0.3); t = _t(n)
    env = np.sin(np.pi * np.clip(t / (dur + 0.2), 0, 1)) ** 0.8
    x = _bn(n, 300, 2000, env, seed=seed, tilt=-0.9) * 0.05
    x += _scatter(seed, dur, lambda u: 240 * math.sin(math.pi * min(1.0, u * 1.1)) + 1, _grain_click, jitter=0.6)[:n] * 0.07
    return _lp(x, 2200)


def scoop(seed):
    """a scoop in grain: a short granular swish (0.3 s) and the wooden scoop's soft knock"""
    n = B.n_of(0.45); t = _t(n)
    env = B.envelope([(0, 0), (0.15, 1), (0.6, 0.5), (0.75, 0), (1, 0)], n)
    x = _bn(n, 400, 2000, env, seed=seed, tilt=-0.8) * 0.06
    x += _scatter(seed, 0.3, lambda u: 160, _grain_click, jitter=0.6)[:n] * 0.05
    i = B.n_of(0.02)
    x[i:] += _thump(n - i, 260, 200, 0.012, 0.05)
    return B._lead(_lp(x, 2200))


def _stroke(seed, dur):
    m = B.n_of(dur); tt = _t(m)
    rng = np.random.default_rng(seed)
    env = np.sin(np.pi * np.clip(tt / dur, 0, 1)) ** 0.6 * (0.6 + 0.4 * rng.uniform(0, 1, m) ** 2)
    return _bn(m, 900, 2800, env, seed=seed, tilt=-0.4)


def chalk(seed):
    """chalk on slate: two or three short soft strokes (a grainy 0.9-2.8 kHz scratch), low-passed at 3 kHz"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.5); x = np.zeros(n)
    at = 0.0
    for k in range(int(rng.integers(2, 4))):
        d = rng.uniform(0.06, 0.11)
        s = _stroke(seed * 7 + k, d)
        i = B.n_of(at)
        x[i:i + len(s)] += s[: n - i] * rng.uniform(0.7, 1.0)
        at += d + rng.uniform(0.03, 0.07)
    return B._lead(_lp(x, 3000) * 0.045)


def snap(seed):
    """a mason's chalk line snapped on the floor: a soft low thwack (a taut cord slapping stone) with a puff"""
    n = B.n_of(0.3); t = _t(n)
    x = _thump(n, 190, 120, 0.02, 0.25) + _bn(n, 300, 1500, np.exp(-t / 0.012), seed=seed, tilt=-0.7) * 0.10
    x += _bn(n, 200, 900, np.exp(-t / 0.12) * 0.3, seed=seed + 1, tilt=-1.0) * 0.03
    return B._lead(_lp(x, 1600))


def knock(seed):
    """a timber block set down: a small dry wooden knock (about 240 Hz)"""
    n = B.n_of(0.2); t = _t(n)
    x = _thump(n, 250, 220, 0.025, 0.18) + 0.3 * _thump(n, 610, 590, 0.01, 0.1) + _bn(n, 400, 1800, np.exp(-t / 0.004), seed=seed) * 0.05
    return B._lead(_lp(x, 2000))


def tick(seed):
    """a small iron scale weight set down: a soft short clink"""
    return B._lead(_metal(seed, 620.0, partials=(1.0, 2.7, 4.6), decays=(0.05, 0.02, 0.01), amp=0.06, dur=0.2, lp=2300))


def paper(seed):
    """a card or manila tag laid down: a soft paper slide and a small press"""
    n = B.n_of(0.35); t = _t(n)
    env = B.envelope([(0, 0), (0.1, 1), (0.55, 0.4), (0.65, 0), (1, 0)], n)
    x = _bn(n, 400, 2300, env, seed=seed, tilt=-0.7) * 0.075
    i = B.n_of(0.22)
    x[i:] += _thump(n - i, 200, 150, 0.01, 0.07)
    return B._lead(_lp(x, 2500))


def lock(seed):
    """a padlock's click: the shackle seating (two small metal clicks) and a dull body knock"""
    n = B.n_of(0.3); x = np.zeros(n)
    for j, (dt, f) in enumerate(((0.0, 1700.0), (0.045, 1350.0))):
        c = _metal(seed + j, f, partials=(1.0, 2.2, 3.1), decays=(0.02, 0.01, 0.006), amp=0.07, dur=0.08, lp=3000)
        i = B.n_of(dt)
        x[i:i + len(c)] += c
    i = B.n_of(0.05)
    x[i:] += _thump(n - i, 300, 220, 0.015, 0.06)
    return B._lead(_lp(x, 3000))


def scale(seed, dur=1.0):
    """the platform scale's iron beam settling and its poise sliding: an iron slide (400-1800 Hz, 0.5 s), then the beam's
    low clank and two small bounces as it settles"""
    dur = float(np.clip(dur, 0.6, 2.0))
    n = B.n_of(dur + 0.6); t = _t(n)
    env = B.envelope([(0, 0), (0.05, 0.7), (0.35, 1), (0.45, 0), (1, 0)], n)
    x = _bn(n, B.sweep(400, 600, n), B.sweep(1400, 1800, n), env, seed=seed, tilt=-0.6) * 0.04
    for dt, a in ((0.45 * (dur + 0.6), 1.0), (0.45 * (dur + 0.6) + 0.18, 0.4), (0.45 * (dur + 0.6) + 0.30, 0.2)):
        c = _metal(seed + int(dt * 100), 150.0, partials=(1.0, 2.6, 4.1, 6.3), decays=(0.35, 0.15, 0.07, 0.03), amp=0.09 * a,
                   dur=0.6, lp=1800)
        i = B.n_of(dt)
        x[i:i + len(c)] += c[: n - i]
    return _lp(x, 2200)


def bird(seed):
    """a far evening bird, once: a two-note call (a soft rising whistle, then a falling one), far away (low-passed at 2.6 kHz,
    a faint echo)"""
    n = B.n_of(1.3); t = _t(n)
    y = np.zeros(n)
    for dt, f0, f1 in ((0.0, 1250, 1500), (0.42, 1480, 1180)):
        m = B.n_of(0.30); tt = _t(m)
        ph = 2 * np.pi * np.cumsum(B.sweep(f0, f1, m)) / B.SR
        s = np.sin(ph) * np.sin(np.pi * np.clip(tt / 0.30, 0, 1)) ** 1.5
        i = B.n_of(dt)
        y[i:i + m] += s
    y = _lp(y, 2600)
    echo = np.zeros(n); d = B.n_of(0.17)
    echo[d:] = y[:-d] * 0.3
    return B._lead((y + echo) * 0.025)


def air(seed, dur=1.0):
    """a very soft air movement (a camera glide; the lift-off)"""
    dur = float(np.clip(dur, 0.4, 4.0))
    n = B.n_of(dur + 0.5); t = _t(n)
    env = np.sin(np.pi * np.clip(t / (dur + 0.5), 0, 1)) ** 1.6
    x = _bn(n, B.sweep(150, 240, n), B.sweep(600, 1000, n), env, seed=seed, tilt=-0.8) * 0.28
    return _lp(x, 1400)


B.SOUNDS.update(godown=godown, sack=sack, pour=pour, scoop=scoop, chalk=chalk, snap=snap, knock=knock, tick=tick, paper=paper,
                lock=lock, scale=scale, creak=creak, bird=bird, air=air)


SFX_DB = -8.0                       # the effects bus gain in the mix (mix_final.py --sfx-db), for the guard below
GUARD_DB = 10.0                     # every word keeps at least this much more voice than effects + score in 1-4 kHz
PARAMS = ("dur", "at")
FLOOR = {"godown": 0.010}                  # the godown bed is never cut out (a hole in it would be heard)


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
        if c["type"] == "godown":
            c["at"] = c["t"]                       # the far creak waits for the pauses between words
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
