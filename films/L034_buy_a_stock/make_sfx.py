"""The film's sound-effects track: the skill's build_sfx.py primitives (read-only, imported) plus THE RELAY's own sounds, all
synthesised (nothing to license), kept small and soft, nothing harsh, little above 4 kHz. The relay's world, a Mumbai
morning on a Kota-stone floor:
    room      a quiet morning room tone under the whole film: a ceiling fan's slow swish and a low room hum (under 600 Hz),
              `dur` (12 s segments every 10 s, so the word guard can turn down one segment)
    bird      one far bird (two or three soft chirps, low-passed), only in long pauses
    jute      the tiffin carrier sliding along the jute runner: a soft fibrous shuffle, `dur`
    clink     the carrier set down on a steel tray: a soft steel clink (a few inharmonic partials, low-passed)
    clinklo   the same set down while a word is spoken: softer and duller (under 1.6 kHz)
    tier      a steel tiffin tier laid on the tray (1A's / 3D's / 3E's tiers): a smaller, duller clink
    rail      a steel guard rail lit (6C): a soft tap on a tube, a short low ring
    brush     a payoff hand-painted on a U board: a brush stroke on plywood, `dur`
    dab       a J board's numeral re-painted: a short brush dab
    stamp     a rubber stamp on paper on steel: a soft low thump (2A's stamper, the ink stamps)
    card      a paper card laid / lit: a soft paper tap
    paper     a paper slide (slips, a card flipped, a calendar leaf, a page)
    tear      paper torn (4B's certificate corner)
    pencil    a pencil / marker stroke (a page's first highlight, the string, a drawn line)
    brass     a small brass weight set down (the paperweight, the magnifier)
    heavy     a heavy steel block set down (3A's NSE CLEARING block)
    padlock   a padlock's click and its shackle (3B)
    latch     a steel locker latch (4C)
    hinge     a small steel door / lid swinging on its hinge (4C's locker, 3B's strongbox lid)
    patter    many soft ticks in a run (2D's 1,800 dots), `dur`
    clock     a steel clock's soft tick under 3C's night, `dur`
    printer   a small receipt printer's chatter (5A's contract note unrolling, 4F's till), `dur`
    drops     quiet paper drops (5E's 48 receipts flying into the planner), `dur`
    tap       a fingertip tap on a phone's glass (1B's tap, 4C's window)
    tick      a soft dry tick (bars, grids, tick boxes, a printed row)
    net       a cord net taking a weight (6D): a soft rope creak and a low give
    air       a very soft air movement (a camera glide with no carrier slide under it; the lift-off), `dur`
No cash-register "ding", nothing that gloats over the fees; chapter VI's Karvy lines (6A-6B) are sparse and neutral.

    python3 .claude/skills/cinematic-film/scripts/render.py --project films/L034_buy_a_stock --cues   # chapters/finale._sound
    python3 films/L034_buy_a_stock/make_sfx.py                                                       # -> audio/sfx.wav

Before it writes the track, a guard turns down any cue that would sit under a spoken word with less than 8 dB of margin in
the voice's 1-4 kHz band, counting the ducked score of the last mix (audio/mix_music.wav) too (sfx_cues_final.json keeps
the gains used). The guard and the final render share ONE fixed scale (L033's method: a room bed lies under every word, so
the stock peak normalisation would undo every turn-down). Writes 24-bit PCM like build_sfx.py. (tools/film_build.sh ...
final would drop these sounds, the score and the end-screen caption placement: STATE.md "Done (stage 4)" has the commands.)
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


# ---------------------------------------------------------------- the relay's sounds
def room(seed, dur=12.0):
    """a quiet morning room: a ceiling fan's slow blade swish (about 3.6 per second, gently) over a low room hum, all under
    600 Hz; 12 s segments with equal-power 2 s fades (they overlap by 2 s)"""
    dur = float(np.clip(dur, 2.0, 600.0))
    n = B.n_of(dur); t = _t(n)
    hum = B.band_noise(n, 60, 420, np.ones(n), seed=seed, tilt=-1.2) * 0.45
    swish = B.band_noise(n, 150, 600, np.ones(n), seed=seed + 1, tilt=-0.6) * 0.30
    swish *= 0.55 + 0.45 * np.sin(2 * np.pi * 3.6 * t + seed) ** 2
    motor = np.sin(2 * np.pi * 100 * t) * 0.010 + np.sin(2 * np.pi * 200 * t) * 0.004
    env = np.sin(np.pi / 2 * np.clip(t / 2.0, 0, 1)) * np.sin(np.pi / 2 * np.clip((dur - t) / 2.0, 0, 1))
    return _lp((hum + swish + motor) * env, 600, order=6)


def bird(seed):
    """one far bird: two or three soft chirps (a small sweep each), low-passed under 3.6 kHz, quiet"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.9); out = np.zeros(n)
    at = 0.0
    for k in range(int(rng.integers(2, 4))):
        m = B.n_of(rng.uniform(0.07, 0.11)); tt = _t(m)
        f0 = rng.uniform(2300, 2900)
        s = np.sin(2 * np.pi * np.cumsum(B.sweep(f0, f0 * rng.uniform(1.12, 1.25), m)) / B.SR) * np.sin(np.pi * tt / tt[-1]) ** 2
        i = B.n_of(at); out[i:i + m] += s[: n - i] * (0.8 - 0.15 * k)
        at += rng.uniform(0.14, 0.22)
    return B._lead(_lp(out, 3600) * 0.35)


def jute(seed, dur=1.0):
    """the carrier sliding along the jute runner: a soft fibrous shuffle (filtered noise with a grain of tiny scrapes)"""
    dur = float(np.clip(dur, 0.3, 2.0))
    n = B.n_of(dur); t = _t(n)
    env = B.envelope([(0, 0), (0.25, 1), (0.75, 0.8), (1, 0)], n) ** 1.2
    x = B.band_noise(n, 250, 1800, env, seed=seed, tilt=-0.7) * 0.32
    grain = _scatter(seed, dur, lambda u: 38.0, lambda s, a: _tk(s, a * 0.10, f=(500, 800), dec=0.002), jitter=0.5)[:n]
    return _lp(x + grain * env, 2200)


def clink(seed):
    """the carrier set down on a steel tray: a soft steel clink and a low settle"""
    settle = np.pad(_thump(B.n_of(0.12), 180, 120, 0.02, 0.12), (0, B.n_of(0.45) - B.n_of(0.12)))
    return B._lead(_metal(seed, 980.0, amp=0.42, dur=0.45) + settle)


def clinklo(seed):
    """the carrier set down while a word is spoken: a softer, duller clink (under 1.6 kHz) and its settle"""
    settle = np.pad(_thump(B.n_of(0.12), 170, 110, 0.02, 0.14), (0, B.n_of(0.35) - B.n_of(0.12)))
    return B._lead(_metal(seed, 620.0, partials=(1.0, 2.5), decays=(0.10, 0.03), amp=0.30, dur=0.35, lp=1600) + settle)


def tier(seed):
    """a steel tiffin tier laid down: a smaller, duller clink"""
    return B._lead(_metal(seed, 760.0, partials=(1.0, 2.6), decays=(0.07, 0.025), amp=0.30, dur=0.25, lp=2000))


def rail(seed):
    """a steel guard rail: a soft tap on a tube and a short low ring"""
    return B._lead(_metal(seed, 520.0, partials=(1.0, 2.9, 5.1), decays=(0.35, 0.12, 0.04), amp=0.32, dur=0.8, lp=2200))


def brush(seed, dur=0.7):
    """a brush stroke on plywood (a payoff hand-painted)"""
    dur = float(np.clip(dur, 0.3, 1.2))
    n = B.n_of(dur)
    env = B.envelope([(0, 0), (0.1, 1), (0.7, 0.7), (1, 0)], n)
    return _lp(B.band_noise(n, 300, 2400, env, seed=seed, tilt=-0.5) * 0.18, 2600)


def dab(seed):
    return brush(seed, 0.3) * 0.8


def stamp(seed):
    """a rubber stamp on paper on steel: a soft low thump with a little paper"""
    n = B.n_of(0.3)
    out = _thump(n, 150, 90, 0.035, 0.7) + B.hit(n, 250, 1500, 0.008, seed) * 0.2
    return B._lead(_lp(out, 2200) * 0.6)


def card(seed):
    """a paper card laid on steel: a soft paper tap"""
    n = B.n_of(0.12); t = _t(n)
    x = B.band_noise(n, 300, 2000, np.exp(-t / 0.012), seed=seed) * 0.35 + _thump(n, 240, 170, 0.012, 0.2)
    return B._lead(_lp(x, 2400) * 0.7)


def paper(seed):
    """a paper slide on steel: a soft scrape and a small stop"""
    n = B.n_of(0.42)
    out = B.band_noise(n, 350, 2200, B.envelope([(0, 0), (0.3, 0.7), (0.75, 0.5), (0.8, 0), (1, 0)], n), seed=seed,
                       tilt=-0.5) * 0.2
    i = B.n_of(0.33); out[i:] += _thump(n - i, 220, 160, 0.015, 0.18)
    return _lp(out, 2600)


def tear(seed):
    """paper torn: a short crackling rip, low-passed"""
    n = B.n_of(0.35)
    crack = _scatter(seed, 0.28, lambda u: 70.0 * (1 - 0.5 * u), lambda s, a: _tk(s, a * 0.35, f=(600, 1100), dec=0.0015), jitter=0.6)[:n]
    body = B.band_noise(n, 400, 2600, B.envelope([(0, 0), (0.1, 1), (0.8, 0.6), (1, 0)], n), seed=seed) * 0.12
    return B._lead(_lp(crack + body, 2800))


def pencil(seed):
    """a short pencil / marker stroke on paper (kept under 3.2 kHz)"""
    n = B.n_of(0.3)
    env = B.envelope([(0, 0), (0.12, 1), (0.8, 0.7), (1, 0)], n)
    return B._lead(_lp(B.band_noise(n, 900, 3000, env, seed=seed, tilt=-0.4) * 0.14, 3200))


def brass(seed):
    """a small brass weight set down on paper on steel"""
    return B._lead(_metal(seed, 640.0, partials=(1.0, 2.4, 4.1), decays=(0.12, 0.05, 0.02), amp=0.30, dur=0.4, lp=2200)
                   + np.pad(_thump(B.n_of(0.15), 130, 80, 0.03, 0.35), (0, B.n_of(0.4) - B.n_of(0.15))))


def heavy(seed):
    """a heavy steel block set down: a low thud and a dull steel ring"""
    n = B.n_of(0.7)
    return B._lead(_thump(n, 95, 52, 0.09, 0.8) + _metal(seed, 330.0, partials=(1.0, 2.2), decays=(0.20, 0.06), amp=0.18,
                                                         dur=0.7, lp=1500))


def padlock(seed):
    """a padlock: the shackle's click and its small rattle"""
    n = B.n_of(0.35); out = np.zeros(n)
    a = _metal(seed, 1500.0, partials=(1.0, 2.3), decays=(0.02, 0.01), amp=0.35, dur=0.08, lp=3000)
    out[:len(a)] += a
    b = _metal(seed + 1, 1200.0, partials=(1.0, 2.5), decays=(0.03, 0.01), amp=0.22, dur=0.1, lp=2800)
    i = B.n_of(0.12); out[i:i + len(b)] += b
    return B._lead(out)


def latch(seed):
    """a steel locker latch: a firm click and a short metal settle"""
    n = B.n_of(0.3); out = np.zeros(n)
    a = _metal(seed, 1100.0, partials=(1.0, 2.7), decays=(0.025, 0.01), amp=0.4, dur=0.1, lp=2800)
    out[:len(a)] += a
    out += np.pad(_thump(B.n_of(0.1), 200, 130, 0.015, 0.25), (0, n - B.n_of(0.1)))
    return B._lead(out)


def hinge(seed):
    """a small steel door swinging on its hinge: a soft, short creak (a slow friction buzz)"""
    n = B.n_of(0.6); t = _t(n)
    f = B.sweep(230, 300, n)
    buzz = np.sign(np.sin(2 * np.pi * np.cumsum(f) / B.SR)) * 0.5
    env = B.envelope([(0, 0), (0.2, 1), (0.8, 0.6), (1, 0)], n)
    return _lp(_bp(buzz * env, 300, 1600) * 0.10 + B.band_noise(n, 200, 1200, env, seed=seed) * 0.04, 1800)


def patter(seed, dur=1.0):
    """many soft ticks in a run (dots filling)"""
    dur = float(np.clip(dur, 0.3, 4.0))
    out = _scatter(seed, dur, lambda u: 22.0, lambda s, a: _tk(s, a * 0.16, f=(800, 1000), dec=0.0018), jitter=0.45)
    return _lp(out, 2400)


def clock(seed, dur=6.0):
    """a steel clock's soft tick, twice a second (tick ... tock), low-passed"""
    dur = float(np.clip(dur, 1.0, 20.0))
    n = B.n_of(dur); out = np.zeros(n)
    for k, at in enumerate(np.arange(0.02, dur - 0.05, 0.5)):
        c = _tk(seed + k, 0.30, f=(1150, 1250) if k % 2 == 0 else (900, 980), dec=0.004, lp=2400)
        s = B.n_of(at); out[s:s + len(c)] += c[: n - s]
    t = _t(n)
    return out * np.minimum(1.0, t / 0.6) * np.clip((dur - t) / 0.6, 0, 1)


def printer(seed, dur=1.4):
    """a small receipt printer: a soft buzzing chatter (line by line), the paper feed under it"""
    dur = float(np.clip(dur, 0.4, 4.0))
    n = B.n_of(dur); t = _t(n)
    lines = (np.sin(2 * np.pi * 9.0 * t) > -0.2).astype(float)
    buzz = _bp(np.sign(np.sin(2 * np.pi * 410 * t)) * 0.5, 350, 1800) * lines * 0.10
    feed = B.band_noise(n, 300, 1400, np.ones(n), seed=seed, tilt=-0.6) * 0.06
    env = np.minimum(1.0, t / 0.05) * np.clip((dur - t) / 0.12, 0, 1)
    return _lp((buzz + feed) * env, 2200)


def drops(seed, dur=2.5):
    """quiet paper drops: small receipts landing one after another"""
    dur = float(np.clip(dur, 0.5, 5.0))
    out = _scatter(seed, dur, lambda u: 19.0, lambda s, a: card(s)[B._LEAD:] * a * 0.45, jitter=0.35)
    return _lp(out, 2400)


def tap(seed):
    """a fingertip tap on a phone's glass"""
    n = B.n_of(0.08); t = _t(n)
    x = _thump(n, 420, 300, 0.008, 0.35) + B.band_noise(n, 800, 2600, np.exp(-t / 0.003), seed=seed) * 0.15
    return B._lead(_lp(x, 2600))


def tick(seed):
    return B._lead(_tk(seed, 0.22, f=(850, 950), dec=0.0025))


def net(seed):
    """a cord net taking a weight: a soft rope creak and a low give"""
    n = B.n_of(0.7); t = _t(n)
    give = _thump(n, 120, 70, 0.10, 0.45)
    creak = _bp(np.sign(np.sin(2 * np.pi * np.cumsum(B.sweep(180, 140, n)) / B.SR)), 250, 1400) * \
        B.envelope([(0, 0), (0.15, 1), (0.6, 0.3), (1, 0)], n) * 0.06
    return B._lead(_lp(give + creak, 1800))


def air(seed, dur=1.0):
    """a very soft air movement"""
    dur = float(np.clip(dur, 0.4, 4.0))
    n = B.n_of(dur + 0.5); t = _t(n)
    env = np.sin(np.pi * np.clip(t / (dur + 0.5), 0, 1)) ** 1.6
    x = B.band_noise(n, B.sweep(150, 240, n), B.sweep(600, 1000, n), env, seed=seed, tilt=-0.8) * 0.28
    return _lp(x, 1400)


B.SOUNDS.update(room=room, bird=bird, jute=jute, clink=clink, clinklo=clinklo, tier=tier, rail=rail, brush=brush, dab=dab, stamp=stamp,
                card=card, paper=paper, tear=tear, pencil=pencil, brass=brass, heavy=heavy, padlock=padlock, latch=latch,
                hinge=hinge, patter=patter, clock=clock, printer=printer, drops=drops, tap=tap, tick=tick, net=net, air=air)


SFX_DB = -8.0                       # the effects bus gain in the mix (mix_final.py --sfx-db), for the guard below
GUARD_DB = 8.0                      # every word keeps at least this much more voice than effects + score in 1-4 kHz
PARAMS = ("dur",)
FLOOR = {"room": 0.010}             # the room bed is never cut out (a hole in the room would be heard)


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
