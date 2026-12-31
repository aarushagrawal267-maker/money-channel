"""The film's sound-effects track: the skill's build_sfx.py primitives (read-only, imported) plus THE GADDI's own sounds, all
synthesised (nothing to license), kept small and soft, nothing harsh, little above 4 kHz. The world: an old Indian exchange
house's gaddi room on a late afternoon, seen from above:
    room      a quiet room in the afternoon under the whole film: a ceiling fan turning far off (a soft air wash swelling at the
              blade rate, 2.3 a second, 120-700 Hz) and a faint street murmur through the jaali (a distant 50-400 Hz rumble with
              slow swells); all under 1 kHz; `dur` (12 s segments every 10 s, so the word guard can turn one down)
    coin      coins clinking into a wooden groove (a coin row grows): small brass chinks in a quick wave over a soft wooden
              knock;  token  brass tokens set down in a tray or a pile (slightly heavier chinks)
    tick      small soft ticks (a dial's needle, week slips, cane baskets)
    slip      a paper slip pinned / a tag lit: a soft paper tap and a tiny pin click
    enamel    a J numeral filled with enamel: a small soft brass tap
    engrave   the payoff engraved into a U plaque: a soft metal scratch and a tap
    pencil    a pencil on paper (marks, brackets, a chart drawn; typing on a RECREATION sheet)
    string    a ledger's cotton string untied (a soft pull and a little slack pluck);  page  its cloth cover swung open
    crate     a pine crate of gold bars slid on the cotton;  bar  a brass bar / tokens slid;  weight  a brass weight set down
    cushion   a tufted cushion set down (a soft cotton thump);  lid  the strongbox lid lifted (a wooden creak and a knock)
    snap      the cotton thread snapping (1F: a short pluck and a recoil)
    scratch   the chart recorder: the pen's soft scratch and the damper engaging
    paper     paper dockets sliding apart;  stamp  a rubber stamp on paper
    air       a very soft air movement (a camera glide; the lift-off), `dur`
No sting, no cash register, no siren, nothing that gloats or alarms (chapters/finale.py _sound builds the list).

    python3 .claude/skills/cinematic-film/scripts/render.py --project films/L039_rupee_vs_dollar --cues   # chapters/finale._sound
    python3 films/L039_rupee_vs_dollar/make_sfx.py                                                       # -> audio/sfx.wav

Before it writes the track, a guard turns down any cue that would sit under a spoken word with less than 8 dB of margin in
the voice's 1-4 kHz band, counting the ducked score of the last mix (audio/mix_music.wav) too (sfx_cues_final.json keeps
the gains used). The guard and the final render share ONE fixed scale (L033-L038's method: a room bed lies under every
word, so the stock peak normalisation would undo every turn-down). Writes 24-bit PCM like build_sfx.py; reads the audio
through ffmpeg, so 24-bit files are read right. (L038's make_sfx.py is the model: its guard, its scale and its helpers are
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


# ---------------------------------------------------------------- the exchange house's sounds
def _fade(n, dur, f=2.0):
    t = _t(n)
    return np.sin(np.pi / 2 * np.clip(t / f, 0, 1)) * np.sin(np.pi / 2 * np.clip((dur - t) / f, 0, 1))


def room(seed, dur=12.0):
    """a quiet room in the afternoon: a ceiling fan turning far off (an air wash 120-700 Hz swelling at the blade rate, 2.3
    a second, gently uneven) and a faint street murmur through the jaali (50-400 Hz with slow swells); all under 1 kHz; 12 s
    segments with equal-power 2 s fades"""
    dur = float(np.clip(dur, 2.0, 600.0))
    n = B.n_of(dur); t = _t(n)
    rng = np.random.default_rng(seed)
    blade = 0.70 + 0.30 * np.sin(2 * np.pi * 2.3 * t + seed) ** 2 * (0.9 + 0.1 * np.sin(2 * np.pi * 0.11 * t))
    fan = B.band_noise(n, 120, 700, np.ones(n), seed=seed, tilt=-1.0) * 0.20 * blade
    swell = 0.75 + 0.25 * np.sin(2 * np.pi * rng.uniform(0.02, 0.05) * t + seed) * np.sin(2 * np.pi * 0.013 * t + 0.5 * seed)
    street = B.band_noise(n, 50, 400, np.ones(n), seed=seed + 1, tilt=-1.5) * 0.34 * swell
    return _lp((fan + street) * _fade(n, dur), 1000, order=6)


def _chink(seed, a, f0=2100.0, heavy=0.0):
    """one small brass coin landing: two inharmonic partials and a short contact noise (heavier = lower and longer)"""
    f = f0 * (1 - 0.35 * heavy)
    return _metal(seed, f, partials=(1.0, 2.31, 3.9), decays=(0.05 + 0.04 * heavy, 0.02, 0.008), amp=a * 0.10, dur=0.16, lp=3200)


def _knock(seed, a):
    """a soft wooden knock (a coin settling into the groove)"""
    n = B.n_of(0.08); t = _t(n)
    return _lp(_thump(n, 260, 190, 0.012, 0.3) + B.band_noise(n, 300, 1200, np.exp(-t / 0.006), seed=seed) * 0.15, 1800) * a


def coin(seed, dur=0.7):
    """coins clinking into a wooden groove: small brass chinks in a quick wave (fast, then thinning), each with a soft knock"""
    dur = float(np.clip(dur, 0.2, 2.0))
    out = _scatter(seed, dur, lambda u: 14.0 * (1 - 0.6 * u), lambda s, a: _chink(s, a) + np.pad(_knock(s, a * 0.5), (0, B.n_of(0.16) - B.n_of(0.08))), jitter=0.45)
    return _lp(out, 3200)


def token(seed, dur=0.8):
    """brass tokens set down in a tray or a pile: heavier chinks, a little slower"""
    dur = float(np.clip(dur, 0.2, 2.5))
    out = _scatter(seed, dur, lambda u: 10.0 * (1 - 0.5 * u), lambda s, a: _chink(s, a * 1.1, 1500.0, heavy=0.6), jitter=0.45)
    return _lp(out, 3000)


def tick(seed, dur=0.6):
    """small soft ticks (a dial's needle, week slips, cane baskets)"""
    dur = float(np.clip(dur, 0.2, 3.0))
    out = _scatter(seed, dur, lambda u: 8.0, lambda s, a: _tk(s, a * 0.12, f=(750, 950), dec=0.003), jitter=0.25)
    return _lp(out, 2400)


def slip(seed):
    """a paper slip pinned (lit): a soft paper tap (a short 400-2200 Hz flutter) and a tiny pin click"""
    n = B.n_of(0.25); t = _t(n)
    env = B.envelope([(0, 0), (0.08, 1), (0.5, 0.35), (1, 0)], n)
    x = B.band_noise(n, 400, 2200, env, seed=seed, tilt=-0.7) * 0.12
    x[: B.n_of(0.05)] += _tk(seed, 0.05, f=(900, 1100))[: B.n_of(0.05)]
    return B._lead(_lp(x, 2600))


def enamel(seed):
    """a J numeral filled with enamel: a small, soft brass tap (low, round, short)"""
    return B._lead(_metal(seed, 620.0, partials=(1.0, 2.7), decays=(0.09, 0.03), amp=0.14, dur=0.4, lp=2000))


def engrave(seed):
    """the payoff engraved into a brass plaque: a soft metal scratch (700-2500 Hz, an uneven stroke) and a final small tap"""
    n = B.n_of(0.6); t = _t(n)
    env = B.envelope([(0, 0), (0.1, 0.8), (0.7, 0.6), (0.8, 0), (1, 0)], n) * (0.6 + 0.4 * np.sin(2 * np.pi * 13 * t) ** 2)
    x = B.band_noise(n, 700, 2500, env, seed=seed, tilt=-0.6) * 0.09
    i = B.n_of(0.5)
    x[i:] += _metal(seed + 1, 900.0, partials=(1.0, 2.5), decays=(0.05, 0.015), amp=0.08, dur=0.1, lp=2400)[: n - i]
    return _lp(x, 2800)


def pencil(seed):
    """a pencil on paper: a short grainy stroke, kept under 3.2 kHz"""
    n = B.n_of(0.42); t = _t(n)
    env = B.envelope([(0, 0), (0.1, 1), (0.8, 0.7), (1, 0)], n) * (0.65 + 0.35 * np.sin(2 * np.pi * 11 * t) ** 2)
    return B._lead(_lp(B.band_noise(n, 900, 3000, env, seed=seed, tilt=-0.4) * 0.11, 3200))


def string(seed):
    """a ledger's cotton string untied: a soft pull (a short 300-1600 Hz swish) and a little slack pluck"""
    n = B.n_of(0.45); t = _t(n)
    env = B.envelope([(0, 0), (0.25, 1), (0.6, 0.4), (1, 0)], n)
    x = B.band_noise(n, 300, 1600, env, seed=seed, tilt=-0.6) * 0.13
    i = B.n_of(0.28); m = n - i
    x[i:] += np.sin(2 * np.pi * 180.0 * _t(m)) * np.exp(-_t(m) / 0.05) * 0.10
    return B._lead(_lp(x, 2000))


def page(seed):
    """a cloth-bound ledger cover swung open: a soft cloth swoosh and the pages' light rustle"""
    n = B.n_of(0.7)
    env = B.envelope([(0, 0), (0.3, 1), (0.7, 0.5), (1, 0)], n)
    x = B.band_noise(n, B.sweep(250, 400, n), B.sweep(1200, 2200, n), env, seed=seed, tilt=-0.6) * 0.15
    return _lp(x, 2600)


def crate(seed):
    """a pine crate slid on the cotton: a muffled wooden drag (120-700 Hz) and a soft settle"""
    n = B.n_of(0.7); t = _t(n)
    env = B.envelope([(0, 0), (0.2, 1), (0.75, 0.6), (1, 0)], n)
    x = B.band_noise(n, 120, 700, env, seed=seed, tilt=-0.8) * 0.20
    i = B.n_of(0.55); m = n - i
    x[i:] += _thump(m, 140, 90, 0.03, 0.25)
    return _lp(x, 1400)


def bar(seed):
    """a brass bar / a pile of tokens slid on the cotton: a soft low scrape (200-900 Hz)"""
    n = B.n_of(0.5)
    env = B.envelope([(0, 0), (0.2, 1), (0.8, 0.6), (1, 0)], n)
    return _lp(B.band_noise(n, 200, 900, env, seed=seed, tilt=-0.7) * 0.16, 1500)


def weight(seed):
    """a brass weight slid and set down: a short soft slide and a low brass knock"""
    n = B.n_of(0.6); t = _t(n)
    env = B.envelope([(0, 0), (0.15, 0.7), (0.6, 0.5), (0.65, 0), (1, 0)], n)
    x = B.band_noise(n, 250, 1000, env, seed=seed, tilt=-0.7) * 0.10
    i = B.n_of(0.38)
    x[i:] += _metal(seed + 1, 420.0, partials=(1.0, 2.6, 4.3), decays=(0.10, 0.04, 0.015), amp=0.16, dur=0.22, lp=1800)[: n - i]
    return _lp(x, 2000)


def cushion(seed):
    """a tufted cotton cushion set down: a soft, airy cotton thump"""
    n = B.n_of(0.45); t = _t(n)
    x = _thump(n, 120, 80, 0.05, 0.40) + B.band_noise(n, 150, 900, np.exp(-t / 0.05), seed=seed, tilt=-0.8) * 0.18
    return B._lead(_lp(x, 1200))


def lid(seed):
    """the strongbox lid lifted: a short wooden creak (a slow 300-700 Hz squeak, soft) and a knock as it stands"""
    n = B.n_of(0.9); t = _t(n)
    f = 330 + 220 * np.clip(t / 0.45, 0, 1)
    creak = np.sin(2 * np.pi * np.cumsum(f) / B.SR) * B.envelope([(0, 0), (0.1, 0.6), (0.45, 0.4), (0.5, 0), (1, 0)], n) * 0.05
    creak += B.band_noise(n, 300, 1200, B.envelope([(0, 0), (0.1, 0.6), (0.5, 0.3), (0.55, 0), (1, 0)], n), seed=seed) * 0.05
    i = B.n_of(0.6); m = n - i
    knock = np.zeros(n); knock[i:] = _thump(m, 170, 110, 0.03, 0.35) + B.band_noise(m, 200, 900, np.exp(-_t(m) / 0.01), seed=seed + 2) * 0.12
    return _lp(creak + knock, 1800)


def snap(seed):
    """a cotton thread snapping: a short dry pluck and a soft recoil swish"""
    n = B.n_of(0.4); t = _t(n)
    x = np.sin(2 * np.pi * 900.0 * t) * np.exp(-t / 0.006) * 0.15 + B.band_noise(n, 600, 2400, np.exp(-t / 0.01), seed=seed) * 0.10
    x += B.band_noise(n, 300, 1400, B.envelope([(0, 0), (0.1, 0), (0.3, 1), (1, 0)], n), seed=seed + 1) * 0.06
    return B._lead(_lp(x, 2800))


def scratch(seed):
    """the chart recorder: the pen's soft scratch on the tape and the damper engaging (a muted thunk)"""
    n = B.n_of(0.8); t = _t(n)
    env = B.envelope([(0, 0), (0.1, 0.8), (0.7, 0.5), (1, 0)], n) * (0.6 + 0.4 * np.sin(2 * np.pi * 17 * t) ** 2)
    x = B.band_noise(n, 800, 2600, env, seed=seed, tilt=-0.5) * 0.07
    x += _thump(n, 110, 75, 0.05, 0.25)
    return _lp(x, 2800)


def paper(seed):
    """paper dockets sliding apart: a soft paper slide (400-2000 Hz)"""
    n = B.n_of(0.55)
    env = B.envelope([(0, 0), (0.2, 1), (0.8, 0.5), (1, 0)], n)
    return _lp(B.band_noise(n, 400, 2000, env, seed=seed, tilt=-0.6) * 0.12, 2400)


def stamp(seed):
    """a rubber stamp brought down on paper: a dull thump (170 -> 90 Hz) and a short rubbery slap (300-1500 Hz)"""
    n = B.n_of(0.4); t = _t(n)
    x = _thump(n, 170, 90, 0.045, 0.6) + B.band_noise(n, 300, 1500, np.exp(-t / 0.012), seed=seed) * 0.28
    return B._lead(_lp(x, 2400) * 0.8)


def air(seed, dur=1.0):
    """a very soft air movement"""
    dur = float(np.clip(dur, 0.4, 4.0))
    n = B.n_of(dur + 0.5); t = _t(n)
    env = np.sin(np.pi * np.clip(t / (dur + 0.5), 0, 1)) ** 1.6
    x = B.band_noise(n, B.sweep(150, 240, n), B.sweep(600, 1000, n), env, seed=seed, tilt=-0.8) * 0.28
    return _lp(x, 1400)


B.SOUNDS.update(room=room, coin=coin, token=token, tick=tick, slip=slip, enamel=enamel, engrave=engrave, pencil=pencil,
                string=string, page=page, crate=crate, bar=bar, weight=weight, cushion=cushion, lid=lid, snap=snap,
                scratch=scratch, paper=paper, stamp=stamp, air=air)


SFX_DB = -8.0                       # the effects bus gain in the mix (mix_final.py --sfx-db), for the guard below
GUARD_DB = 8.0                      # every word keeps at least this much more voice than effects + score in 1-4 kHz
PARAMS = ("dur",)
FLOOR = {"room": 0.010}                    # the room bed is never cut out (a hole in the room would be heard)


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
