"""The film's sound-effects track: the skill's build_sfx.py primitives (read-only, imported) plus THE ROOFTOPS' own sounds,
all synthesised (nothing to license), kept small and soft, nothing harsh, little above 4 kHz. The world: six concrete
roofs in late-afternoon sun, money as water in gutters, pipes, buckets and valves:
    room      a quiet city roof at dusk under the whole film: very far traffic (a low wash with slow swells, under 1 kHz),
              `dur` (12 s segments every 10 s, so the word guard can turn one down)
    crow      a far crow: two or three caws, far away (low-passed, a little air after them); twice in the film
    trickle   water running into a pipe or a channel: small bubbles and a soft wash, `dur`
    pour      water poured into a steel bucket or a tank: a wash whose resonance rises as it fills, `dur`
    gurgle    the stream running down a downpipe at a turn: a hollow low rumble with bubbles, `dur`
    valve     a valve's handwheel turned: a soft creak and a few gear clicks, a small seat at the end, `dur`
    clunk     a soft metal clunk: a strongbox set down or slid, a valve fitted, buckets set down
    capoff    a pipe cap unscrewed: thread friction and a small lift
    capon     a pipe cap screwed on: thread friction and a seat click
    stamp     a rubber stamp (a payoff painted onto a U plate): a soft low thump
    paper     a paper slide (receipts, forms, pages, a calendar's page)
    tag       a manila tag flicked: a short soft paper tap
    pen       a pen on a ledger page (a page's first highlight, the hand-kept ledger, a drawn line)
    brush     a paint brush on concrete (a J numeral re-painted, a bracket, a hatched bay)
    tick      small soft ticks (cells counted, a tally, the hole hopping round), `dur`
    tap       a small metal tap (a joint or a stub lit, a pipe laid)
    relay     a small terminal switching on: a relay click and a faint hum
    drip      a paper certificate dropping into a depository tank (a plop)
    air       a very soft air movement (a camera glide; the lift-off), `dur`
No sting, nothing dramatic, no "crime" sounds; lines 84-86 carry no effect at all and lines 66-71 are sparse and soft
(chapters/finale.py _sound builds the list).

    python3 .claude/skills/cinematic-film/scripts/render.py --project films/L036_scam_1992 --cues   # chapters/finale._sound
    python3 films/L036_scam_1992/make_sfx.py                                                       # -> audio/sfx.wav

Before it writes the track, a guard turns down any cue that would sit under a spoken word with less than 8 dB of margin in
the voice's 1-4 kHz band, counting the ducked score of the last mix (audio/mix_music.wav) too (sfx_cues_final.json keeps
the gains used). The guard and the final render share ONE fixed scale (L033-L035's method: a room bed lies under every
word, so the stock peak normalisation would undo every turn-down). Writes 24-bit PCM like build_sfx.py. (L035's
make_sfx.py is the model: its guard, its scale and its helpers are copied unchanged; the sounds are this film's.)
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


# ---------------------------------------------------------------- the rooftops' sounds
def _bubble(seed, amp, f0=(500, 900), up=1.8, dec=0.012, lp=2600):
    """one small water bubble: a short sine whose pitch rises (a bubble's ring), quickly damped"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.06); t = _t(n)
    f = rng.uniform(*f0)
    ph = 2 * np.pi * np.cumsum(f * (1 + (up - 1) * np.clip(t / 0.03, 0, 1))) / B.SR
    return _lp(np.sin(ph) * np.exp(-t / dec) * np.minimum(1.0, t / 0.001), lp) * amp


def room(seed, dur=12.0):
    """a quiet city roof at dusk: very far traffic (a low wash 40-380 Hz with slow swells, and a fainter 300-900 Hz air),
    all under 1 kHz; 12 s segments with equal-power 2 s fades"""
    dur = float(np.clip(dur, 2.0, 600.0))
    n = B.n_of(dur); t = _t(n)
    rng = np.random.default_rng(seed)
    swell = 0.75 + 0.25 * np.sin(2 * np.pi * rng.uniform(0.04, 0.09) * t + seed) * np.sin(2 * np.pi * 0.023 * t + 1.3 * seed)
    low = B.band_noise(n, 40, 380, np.ones(n), seed=seed, tilt=-1.4) * 0.48 * swell
    air_ = B.band_noise(n, 300, 900, np.ones(n), seed=seed + 1, tilt=-0.8) * 0.10
    env = np.sin(np.pi / 2 * np.clip(t / 2.0, 0, 1)) * np.sin(np.pi / 2 * np.clip((dur - t) / 2.0, 0, 1))
    return _lp((low + air_) * env, 1000, order=6)


def crow(seed):
    """a far crow: two or three caws (a rough falling tone about 480 Hz through a 700-1700 Hz throat, a fast roughness),
    far away: low-passed at 1.9 kHz, a little air after each"""
    rng = np.random.default_rng(seed)
    k_ = int(rng.integers(2, 4))
    n = B.n_of(0.55 * k_ + 0.6); out = np.zeros(n)
    at = 0.0
    for j in range(k_):
        d = rng.uniform(0.22, 0.30); m = B.n_of(d); tt = _t(m)
        f = rng.uniform(440, 520) * (1 - 0.18 * tt / d)
        ph = 2 * np.pi * np.cumsum(f) / B.SR
        saw = sum(np.sin(k * ph) / k for k in range(1, 9))
        rough = 1 + 0.5 * np.sin(2 * np.pi * 63 * tt + j)
        env = np.sin(np.pi * np.clip(tt / d, 0, 1)) ** 0.7
        caw = _bp(saw * rough * env, 700, 1700) + B.band_noise(m, 800, 1800, env, seed=seed + j) * 0.25
        i = B.n_of(at); out[i:i + m] += caw[: n - i]
        tail = B.band_noise(B.n_of(0.25), 500, 1500, np.exp(-_t(B.n_of(0.25)) / 0.08), seed=seed + 9 + j) * 0.05
        i2 = i + m; out[i2:i2 + len(tail)] += tail[: max(0, n - i2)]
        at += d + rng.uniform(0.18, 0.30)
    return _lp(out, 1900) * 0.5


def trickle(seed, dur=1.1):
    """water running into a pipe: small bubbles (about 28 a second) and a soft wash, low-passed at 2.6 kHz"""
    dur = float(np.clip(dur, 0.3, 3.0))
    n = B.n_of(dur + 0.2); t = _t(n)
    env = B.envelope([(0, 0), (0.15, 1), (0.7, 0.8), (1, 0)], n)
    wash = B.band_noise(n, 250, 1800, env, seed=seed, tilt=-0.7) * 0.10
    bub = _scatter(seed, dur, lambda u: 28.0, lambda s, a: _bubble(s, a * 0.16), jitter=0.6)[:n]
    bub = np.pad(bub, (0, max(0, n - len(bub))))[:n]
    return _lp(wash + bub * env, 2600)


def pour(seed, dur=0.9):
    """water poured into a steel bucket: a wash whose resonance rises (300 -> 750 Hz) as it fills, a few bubbles"""
    dur = float(np.clip(dur, 0.3, 3.0))
    n = B.n_of(dur + 0.25); t = _t(n)
    env = B.envelope([(0, 0), (0.08, 1), (0.8, 0.85), (1, 0)], n)
    wash = B.band_noise(n, 200, 1800, env, seed=seed, tilt=-0.6) * 0.12
    res = B.band_noise(n, B.sweep(260, 640, n), B.sweep(380, 900, n), env, seed=seed + 1) * 0.16
    bub = _scatter(seed, dur, lambda u: 14.0, lambda s, a: _bubble(s, a * 0.12, f0=(350, 650)), jitter=0.6)[:n]
    bub = np.pad(bub, (0, max(0, n - len(bub))))[:n]
    return _lp(wash + res + bub * env, 2400)


def gurgle(seed, dur=1.5):
    """the stream running down a downpipe: a hollow low rumble (90-600 Hz) with slow bubbly gurgles, low-passed 1.3 kHz"""
    dur = float(np.clip(dur, 0.5, 3.0))
    n = B.n_of(dur + 0.3); t = _t(n)
    env = B.envelope([(0, 0), (0.25, 1), (0.75, 0.9), (1, 0)], n)
    rum = B.band_noise(n, 90, 600, env, seed=seed, tilt=-1.0) * 0.26
    glug = _scatter(seed, dur, lambda u: 7.0, lambda s, a: _bubble(s, a * 0.22, f0=(180, 320), up=1.5, dec=0.03, lp=900),
                    jitter=0.5)[:n]
    glug = np.pad(glug, (0, max(0, n - len(glug))))[:n]
    return _lp(rum + glug * env, 1300)


def valve(seed, dur=0.7):
    """a valve's handwheel turned: a soft creak (300-900 Hz, slowly wavering), a few gear clicks, a small seat at the end"""
    dur = float(np.clip(dur, 0.3, 2.0))
    n = B.n_of(dur + 0.25); t = _t(n)
    env = B.envelope([(0, 0), (0.1, 0.9), (0.85, 0.7), (0.9, 0), (1, 0)], n)
    creak = B.band_noise(n, 300, 900, env * (0.6 + 0.4 * np.sin(2 * np.pi * 9 * t) ** 2), seed=seed, tilt=-0.4) * 0.12
    clicks = _scatter(seed, dur, lambda u: 9.0, lambda s, a: _tk(s, a * 0.20, f=(500, 700), dec=0.004, lp=2000),
                      jitter=0.3)[:n]
    clicks = np.pad(clicks, (0, max(0, n - len(clicks))))[:n]
    i = B.n_of(dur * 0.9)
    seat = _metal(seed + 5, 230.0, partials=(1.0, 2.4), decays=(0.06, 0.02), amp=0.22, dur=0.2, lp=1600)
    out = creak + clicks
    out[i:i + len(seat)] += seat[: n - i]
    return _lp(out, 2000)


def clunk(seed):
    """a soft metal clunk (a strongbox set down, a valve fitted): a few low steel modes and a dull thump"""
    n = B.n_of(0.35)
    m = _metal(seed, 175.0, partials=(1.0, 2.4, 4.1), decays=(0.12, 0.05, 0.02), amp=0.32, dur=0.35, lp=1800)
    return B._lead(_lp(m + _thump(n, 120, 80, 0.03, 0.35), 1800) * 0.7)


def capoff(seed):
    """a pipe cap unscrewed: thread friction (a fine rasp 500-1500 Hz) and a small lift-off tock"""
    n = B.n_of(0.6); t = _t(n)
    rasp = B.band_noise(n, 500, 1500, B.envelope([(0, 0), (0.1, 0.8), (0.75, 0.6), (0.8, 0), (1, 0)], n)
                        * (0.6 + 0.4 * np.sin(2 * np.pi * 34 * t) ** 2), seed=seed) * 0.10
    i = B.n_of(0.48)
    tock = _metal(seed + 3, 420.0, partials=(1.0, 2.2), decays=(0.03, 0.01), amp=0.20, dur=0.12, lp=2000)
    rasp[i:i + len(tock)] += tock[: n - i]
    return _lp(rasp, 2200)


def capon(seed):
    """a pipe cap screwed on: thread friction and a seat click"""
    n = B.n_of(0.75); t = _t(n)
    rasp = B.band_noise(n, 500, 1500, B.envelope([(0, 0), (0.1, 0.8), (0.75, 0.6), (0.8, 0), (1, 0)], n)
                        * (0.6 + 0.4 * np.sin(2 * np.pi * 30 * t) ** 2), seed=seed) * 0.10
    i = B.n_of(0.6)
    seat = _metal(seed + 3, 260.0, partials=(1.0, 2.5), decays=(0.05, 0.02), amp=0.24, dur=0.15, lp=1800)
    rasp[i:i + len(seat)] += seat[: n - i]
    return _lp(rasp, 2200)


def stamp(seed):
    """a rubber stamp on a painted plate: a soft low thump with a little rubbery slap"""
    n = B.n_of(0.3)
    out = _thump(n, 150, 90, 0.035, 0.7) + B.hit(n, 250, 1400, 0.008, seed) * 0.18
    return B._lead(_lp(out, 2000) * 0.6)


def paper(seed):
    """a paper slide: a soft scrape and a small stop"""
    n = B.n_of(0.42)
    out = B.band_noise(n, 350, 2200, B.envelope([(0, 0), (0.3, 0.7), (0.75, 0.5), (0.8, 0), (1, 0)], n), seed=seed,
                       tilt=-0.5) * 0.2
    i = B.n_of(0.33); out[i:] += _thump(n - i, 220, 160, 0.015, 0.18)
    return _lp(out, 2600)


def tag(seed):
    """a manila tag flicked: a short soft paper tap"""
    n = B.n_of(0.12); t = _t(n)
    x = B.band_noise(n, 300, 2000, np.exp(-t / 0.012), seed=seed) * 0.35 + _thump(n, 240, 170, 0.012, 0.2)
    return B._lead(_lp(x, 2400) * 0.7)


def pen(seed):
    """a pen on a ledger page: a short grainy scratch, kept under 3.2 kHz"""
    n = B.n_of(0.5); t = _t(n)
    env = B.envelope([(0, 0), (0.1, 1), (0.8, 0.7), (1, 0)], n) * (0.65 + 0.35 * np.sin(2 * np.pi * 13 * t) ** 2)
    return B._lead(_lp(B.band_noise(n, 900, 3000, env, seed=seed, tilt=-0.4) * 0.14, 3200))


def brush(seed):
    """a paint brush on concrete: a soft low swish"""
    n = B.n_of(0.45)
    env = B.envelope([(0, 0), (0.2, 1), (0.7, 0.6), (1, 0)], n)
    return B._lead(_lp(B.band_noise(n, 300, 1600, env, seed=seed, tilt=-0.7) * 0.18, 1800))


def tick(seed, dur=0.8):
    """small soft ticks (cells counted, a tally, the hole hopping round)"""
    dur = float(np.clip(dur, 0.2, 5.0))
    out = _scatter(seed, dur, lambda u: 9.0, lambda s, a: _tk(s, a * 0.18, f=(700, 900), dec=0.003), jitter=0.25)
    return _lp(out, 2400)


def tap(seed):
    """a small metal tap"""
    return B._lead(_metal(seed, 880.0, partials=(1.0, 2.7), decays=(0.04, 0.012), amp=0.16, dur=0.15, lp=2400))


def relay(seed):
    """a small terminal switching on: a relay click and a faint 120 Hz hum that swells and settles"""
    n = B.n_of(0.6); t = _t(n)
    hum = np.sin(2 * np.pi * 120 * t) * B.envelope([(0, 0), (0.2, 0.6), (0.6, 0.3), (1, 0)], n) * 0.06
    c = _tk(seed, 0.3, f=(650, 800), dec=0.003, lp=2200)
    hum[:len(c)] += c
    return B._lead(_lp(hum, 2200))


def drip(seed):
    """a paper certificate dropped into a tank: a soft plop"""
    n = B.n_of(0.25); t = _t(n)
    b = _bubble(seed, 0.35, f0=(280, 420), up=2.2, dec=0.03, lp=1800)
    sp = B.band_noise(n, 400, 1600, np.exp(-t / 0.03), seed=seed) * 0.08
    sp[:len(b)] += b
    return B._lead(_lp(sp, 1800))


def air(seed, dur=1.0):
    """a very soft air movement"""
    dur = float(np.clip(dur, 0.4, 4.0))
    n = B.n_of(dur + 0.5); t = _t(n)
    env = np.sin(np.pi * np.clip(t / (dur + 0.5), 0, 1)) ** 1.6
    x = B.band_noise(n, B.sweep(150, 240, n), B.sweep(600, 1000, n), env, seed=seed, tilt=-0.8) * 0.28
    return _lp(x, 1400)


B.SOUNDS.update(room=room, crow=crow, trickle=trickle, pour=pour, gurgle=gurgle, valve=valve, clunk=clunk, capoff=capoff,
                capon=capon, stamp=stamp, paper=paper, tag=tag, pen=pen, brush=brush, tick=tick, tap=tap, relay=relay,
                drip=drip, air=air)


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
