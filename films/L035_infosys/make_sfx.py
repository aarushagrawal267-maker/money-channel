"""The film's sound-effects track: the skill's build_sfx.py primitives (read-only, imported) plus THE FOLD-OUT's own sounds,
all synthesised (nothing to license), kept small and soft, nothing harsh, little above 4 kHz. The world: a cream card
concertina on a wool felt in a quiet office:
    room      a quiet office room tone under the whole film: a far ceiling fan's slow swish, a low hum and, now and then, a
              little far-off typing (all under 1.5 kHz), `dur` (12 s segments every 10 s, so the word guard can turn one down)
    shuffle   THE CHAIN of paper figures walking along the card: a soft paper rustle with light steps, `dur`
    paper     a paper slide (strips, tabs, a card turning, a disc's wedge, a card pulled out)
    fold      a card folded or a flap lifted: a soft crease and a small settle
    card      a card laid / lit: a soft paper tap
    dab       a J panel's numeral re-inked: a soft ink dab
    press     a payoff printed onto a U panel: a soft printing-press thunk
    tear      paper torn along a perforation (1F, 2B, 5A's tabs)
    scissors  4A's cut: two soft snips
    punch     a hole-punch clack (2A's staff tag, 5C's ticket, the punched cards)
    stamp     a rubber stamp on card (NOT SOLD, LISTED, US GAAP, NOT A RECOMMENDATION): a soft low thump
    block     a wooden block set down (3B's blocks, the bars, 6C's staircase)
    thud      a light card object dropped onto the card (3A's / 6E's lifebuoy)
    string    a string pulled tight (3D's bundle, 3E's surveyor's string)
    seal      2E's wax seal cracking
    leaf      a tear-off calendar's page flipping over
    slider    6B's paper slider drawn along its slot, a small stop
    roll      2A's paper scooter rolling a short way
    pencil    a pencil stroke (a page's first highlight, a bracket, a drawn line)
    patter    a print run of dots or squares (many soft ticks), `dur`
    flips     6E's cards turning face down (a run of soft card flips), `dur`
    clocktick a soft wooden clock tick under 1A's stopwatch
    dial      1C's rotary telephone dial: one whir and its return
    air       a very soft air movement (a camera glide with no walk under it; the lift-off), `dur`
No cash-register "ding", no coins: nothing gloats over the shares or the millionaires; chapter VI's figures, the 100-share
answer and the caveats are sparse and soft (chapters/finale.py _sound builds the list).

    python3 .claude/skills/cinematic-film/scripts/render.py --project films/L035_infosys --cues   # chapters/finale._sound
    python3 films/L035_infosys/make_sfx.py                                                       # -> audio/sfx.wav

Before it writes the track, a guard turns down any cue that would sit under a spoken word with less than 8 dB of margin in
the voice's 1-4 kHz band, counting the ducked score of the last mix (audio/mix_music.wav) too (sfx_cues_final.json keeps
the gains used). The guard and the final render share ONE fixed scale (L033 / L034's method: a room bed lies under every
word, so the stock peak normalisation would undo every turn-down). Writes 24-bit PCM like build_sfx.py. (L034's make_sfx.py
is the model: its guard, its scale and its helpers are copied unchanged; the sounds are this film's.)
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


# ---------------------------------------------------------------- the fold-out's sounds
def room(seed, dur=12.0):
    """a quiet office: a far ceiling fan's slow swish (about 2.4 a second), a low hum and a little far-off typing now and
    then (short bursts of soft key clicks, low-passed), all under 1.5 kHz; 12 s segments with equal-power 2 s fades"""
    dur = float(np.clip(dur, 2.0, 600.0))
    n = B.n_of(dur); t = _t(n)
    hum = B.band_noise(n, 55, 380, np.ones(n), seed=seed, tilt=-1.3) * 0.42
    swish = B.band_noise(n, 140, 560, np.ones(n), seed=seed + 1, tilt=-0.6) * 0.26
    swish *= 0.6 + 0.4 * np.sin(2 * np.pi * 2.4 * t + seed) ** 2
    rng = np.random.default_rng(seed + 7)
    typing = np.zeros(n)
    at = rng.uniform(1.5, 4.0)
    while at < dur - 1.0:                                              # a burst of 4-9 key clicks, far away
        for k in range(int(rng.integers(4, 10))):
            c = _tk(seed * 13 + k + int(at * 10), rng.uniform(0.25, 0.4), f=(500, 750), dec=0.003, lp=1500)
            i = B.n_of(at); typing[i:i + len(c)] += c[: n - i]
            at += rng.uniform(0.09, 0.2)
        at += rng.uniform(2.5, 6.0)
    env = np.sin(np.pi / 2 * np.clip(t / 2.0, 0, 1)) * np.sin(np.pi / 2 * np.clip((dur - t) / 2.0, 0, 1))
    return _lp((hum + swish + typing * 0.10) * env, 1500, order=6)


def shuffle(seed, dur=1.0):
    """THE CHAIN walking: a soft paper rustle with light steps (about 6 a second), low-passed"""
    dur = float(np.clip(dur, 0.3, 2.0))
    n = B.n_of(dur); t = _t(n)
    env = B.envelope([(0, 0), (0.2, 1), (0.8, 0.8), (1, 0)], n) ** 1.2
    rustle = B.band_noise(n, 400, 2200, env, seed=seed, tilt=-0.6) * 0.18
    steps = _scatter(seed, dur, lambda u: 6.0, lambda s, a: _tk(s, a * 0.22, f=(380, 600), dec=0.006, lp=1800), jitter=0.2)[:n]
    return _lp(rustle + steps * env, 2200)


def paper(seed):
    """a paper slide on card: a soft scrape and a small stop"""
    n = B.n_of(0.42)
    out = B.band_noise(n, 350, 2200, B.envelope([(0, 0), (0.3, 0.7), (0.75, 0.5), (0.8, 0), (1, 0)], n), seed=seed,
                       tilt=-0.5) * 0.2
    i = B.n_of(0.33); out[i:] += _thump(n - i, 220, 160, 0.015, 0.18)
    return _lp(out, 2600)


def fold(seed):
    """a card folded / a flap lifted: a soft crease (a few tiny crackles) and a small settle"""
    n = B.n_of(0.45)
    crk = _scatter(seed, 0.16, lambda u: 60.0, lambda s, a: _tk(s, a * 0.22, f=(700, 1100), dec=0.0015, lp=2600), jitter=0.6)[:n]
    body = B.band_noise(n, 300, 1800, B.envelope([(0, 0), (0.1, 0.8), (0.5, 0.3), (1, 0)], n), seed=seed, tilt=-0.6) * 0.12
    i = B.n_of(0.3); body[i:] += _thump(n - i, 200, 140, 0.02, 0.15)
    return B._lead(_lp(crk + body, 2600))


def card(seed):
    """a card laid on card: a soft paper tap"""
    n = B.n_of(0.12); t = _t(n)
    x = B.band_noise(n, 300, 2000, np.exp(-t / 0.012), seed=seed) * 0.35 + _thump(n, 240, 170, 0.012, 0.2)
    return B._lead(_lp(x, 2400) * 0.7)


def dab(seed):
    """an ink dab: a short soft pad on card"""
    n = B.n_of(0.18); t = _t(n)
    x = _thump(n, 180, 120, 0.02, 0.4) + B.band_noise(n, 300, 1400, np.exp(-t / 0.02), seed=seed) * 0.12
    return B._lead(_lp(x, 1800) * 0.6)


def press(seed):
    """a payoff printed: a soft printing-press thunk (a low press and the card's slap)"""
    n = B.n_of(0.5)
    out = _thump(n, 120, 70, 0.06, 0.6) + B.hit(n, 250, 1600, 0.01, seed) * 0.18
    i = B.n_of(0.09)
    out[i:] += B.band_noise(n - i, 400, 2000, B.envelope([(0, 0), (0.05, 1), (0.3, 0.2), (1, 0)], n - i), seed=seed + 1) * 0.08
    return B._lead(_lp(out, 2200) * 0.6)


def tear(seed):
    """paper torn along a perforation: a short crackling rip, low-passed"""
    n = B.n_of(0.35)
    crack = _scatter(seed, 0.28, lambda u: 70.0 * (1 - 0.5 * u), lambda s, a: _tk(s, a * 0.35, f=(600, 1100), dec=0.0015), jitter=0.6)[:n]
    body = B.band_noise(n, 400, 2600, B.envelope([(0, 0), (0.1, 1), (0.8, 0.6), (1, 0)], n), seed=seed) * 0.12
    return B._lead(_lp(crack + body, 2800))


def scissors(seed):
    """two soft snips of scissors through card (a small metallic shear and a click each)"""
    n = B.n_of(0.45); out = np.zeros(n)
    for k, at in enumerate((0.0, 0.2)):
        m = B.n_of(0.12); tt = _t(m)
        sh = B.band_noise(m, 1200, 3000, np.exp(-tt / 0.03), seed=seed + k) * 0.18
        cl = _metal(seed + k, 1900.0, partials=(1.0, 2.3), decays=(0.015, 0.006), amp=0.18, dur=0.12, lp=3000)
        i = B.n_of(at); out[i:i + m] += (sh + cl[:m])[: n - i]
    return B._lead(_lp(out, 3000))


def punch(seed):
    """a hole-punch clack: a dull click and a tiny settle"""
    n = B.n_of(0.12); t = _t(n)
    x = _metal(seed, 1300.0, partials=(1.0, 2.1), decays=(0.012, 0.005), amp=0.25, dur=0.12, lp=2400) + _thump(n, 260, 180, 0.01, 0.25)
    return B._lead(_lp(x, 2400) * 0.8)


def stamp(seed):
    """a rubber stamp on card on felt: a soft low thump with a little paper"""
    n = B.n_of(0.3)
    out = _thump(n, 150, 90, 0.035, 0.7) + B.hit(n, 250, 1500, 0.008, seed) * 0.2
    return B._lead(_lp(out, 2200) * 0.6)


def block(seed):
    """a wooden block set down: a hollow knock (a few short wooden modes) and a soft settle"""
    n = B.n_of(0.25)
    k = _metal(seed, 520.0, partials=(1.0, 1.58, 2.37), decays=(0.05, 0.03, 0.015), amp=0.30, dur=0.25, lp=1800)
    return B._lead(k + _thump(n, 160, 100, 0.02, 0.3))


def thud(seed):
    """a light card object dropped onto the card: a soft low thud"""
    n = B.n_of(0.35)
    return B._lead(_lp(_thump(n, 110, 60, 0.05, 0.7) + B.hit(n, 200, 900, 0.01, seed) * 0.15, 1400) * 0.7)


def string(seed):
    """a string pulled tight: a soft rising friction and a small low twang"""
    n = B.n_of(0.55); t = _t(n)
    fr = B.band_noise(n, B.sweep(500, 900, n), B.sweep(1200, 2000, n), B.envelope([(0, 0), (0.5, 0.8), (0.75, 0.4), (1, 0)], n),
                      seed=seed) * 0.12
    tw = np.sin(2 * np.pi * 196 * t + 0.3) * np.exp(-np.maximum(0, t - 0.38) / 0.12) * (t > 0.38) * 0.18
    return _lp(fr + tw, 2200)


def seal(seed):
    """2E's wax seal cracking: a short dry crackle and a small snap"""
    n = B.n_of(0.3)
    crk = _scatter(seed, 0.12, lambda u: 90.0, lambda s, a: _tk(s, a * 0.3, f=(800, 1300), dec=0.0012, lp=2800), jitter=0.5)[:n]
    snap = np.pad(_tk(seed + 3, 0.5, f=(600, 800), dec=0.004, lp=2400), (B.n_of(0.1), 0))[:n]
    snap = np.pad(snap, (0, n - len(snap)))
    return B._lead(crk + snap)


def leaf(seed):
    """a tear-off calendar's page flipping over: a soft paper flap"""
    n = B.n_of(0.4); t = _t(n)
    flap = B.band_noise(n, 300, 1800, np.sin(np.pi * np.clip(t / 0.3, 0, 1)) ** 2, seed=seed, tilt=-0.5) * 0.16
    return _lp(flap + np.pad(_thump(B.n_of(0.1), 230, 170, 0.012, 0.12), (B.n_of(0.28), n - B.n_of(0.1) - B.n_of(0.28))), 2400)


def slider(seed):
    """a paper slider drawn along its slot: a smooth slide and a small stop"""
    n = B.n_of(0.85); t = _t(n)
    sl = B.band_noise(n, 300, 1500, B.envelope([(0, 0), (0.15, 0.6), (0.8, 0.6), (0.9, 0), (1, 0)], n), seed=seed, tilt=-0.7) * 0.16
    i = B.n_of(0.72); c_ = _tk(seed, 0.35, f=(500, 700), dec=0.004, lp=2000)[: n - i]; sl[i:i + len(c_)] += c_
    return _lp(sl, 2000)


def roll(seed):
    """a paper scooter rolling a short way: a soft rumble"""
    n = B.n_of(0.9); t = _t(n)
    return _lp(B.band_noise(n, 80, 500, B.envelope([(0, 0), (0.2, 1), (0.8, 0.8), (1, 0)], n), seed=seed, tilt=-1.0) * 0.4, 700)


def pencil(seed):
    """a short pencil stroke on paper (kept under 3.2 kHz)"""
    n = B.n_of(0.3)
    env = B.envelope([(0, 0), (0.12, 1), (0.8, 0.7), (1, 0)], n)
    return B._lead(_lp(B.band_noise(n, 900, 3000, env, seed=seed, tilt=-0.4) * 0.14, 3200))


def patter(seed, dur=1.0):
    """a print run: many soft ticks"""
    dur = float(np.clip(dur, 0.3, 4.0))
    out = _scatter(seed, dur, lambda u: 22.0, lambda s, a: _tk(s, a * 0.16, f=(800, 1000), dec=0.0018), jitter=0.45)
    return _lp(out, 2400)


def flips(seed, dur=1.2):
    """small cards turning face down one after another: soft card flips"""
    dur = float(np.clip(dur, 0.4, 3.0))
    out = _scatter(seed, dur, lambda u: 16.0, lambda s, a: card(s)[B._LEAD:] * a * 0.4, jitter=0.4)
    return _lp(out, 2200)


def clocktick(seed):
    """a soft wooden clock tick"""
    return B._lead(_tk(seed, 0.20, f=(900, 1050), dec=0.004, lp=2000))


def dial(seed):
    """a rotary telephone's dial: the finger pulls it round (a soft ratchet) and it whirs back (faster clicks, falling)"""
    n = B.n_of(0.75); out = np.zeros(n)
    rng = np.random.default_rng(seed)
    at, k = 0.0, 0
    while at < 0.28:
        c = _tk(seed * 7 + k, 0.18, f=(700, 900), dec=0.003, lp=2200); i = B.n_of(at); out[i:i + len(c)] += c[: n - i]
        at += 0.07 * rng.uniform(0.9, 1.1); k += 1
    at = 0.34
    while at < 0.7:
        c = _tk(seed * 7 + k, 0.14 * (1 - (at - 0.34) / 0.5), f=(600, 800), dec=0.002, lp=2000); i = B.n_of(at)
        out[i:i + len(c)] += c[: n - i]
        at += 0.036; k += 1
    t = _t(n)
    whir = B.band_noise(n, 250, 1000, ((t > 0.34) & (t < 0.7)) * 1.0, seed=seed, tilt=-0.8) * 0.05
    return B._lead(_lp(out + whir, 2200))


def air(seed, dur=1.0):
    """a very soft air movement"""
    dur = float(np.clip(dur, 0.4, 4.0))
    n = B.n_of(dur + 0.5); t = _t(n)
    env = np.sin(np.pi * np.clip(t / (dur + 0.5), 0, 1)) ** 1.6
    x = B.band_noise(n, B.sweep(150, 240, n), B.sweep(600, 1000, n), env, seed=seed, tilt=-0.8) * 0.28
    return _lp(x, 1400)


B.SOUNDS.update(room=room, shuffle=shuffle, paper=paper, fold=fold, card=card, dab=dab, press=press, tear=tear,
                scissors=scissors, punch=punch, stamp=stamp, block=block, thud=thud, string=string, seal=seal, leaf=leaf,
                slider=slider, roll=roll, pencil=pencil, patter=patter, flips=flips, clocktick=clocktick, dial=dial, air=air)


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
