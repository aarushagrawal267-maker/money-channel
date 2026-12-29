"""The film's sound-effects track: the skill's build_sfx.py synthesis (read-only, imported) plus THE RIVER's own sounds, all
synthesised (nothing to license), kept small and soft, nothing harsh, little above 4 kHz. The river's world:
    water     a quiet running-water bed under the whole film (filtered noise with slow eddies, under 750 Hz), `dur`
    rapids    the white water round station 1D (a denser rush, low-passed at 700 Hz), `dur`, faded in and out
    glide     a soft water swish under a camera glide between two rafts (no whoosh)
    knock     a wooden knock: a plank laid or lit, a tally notch cut, a timber mark hammered in
    nail      two soft hammer taps: a lesson plank nailed down (6E)
    logs      pine logs rolled into a boom: a few hollow knocks in a quick run
    tap       a quiet wooden tap: a figure, a phone, a bar or a point counted
    spray     a spray-can hiss, low-passed (a stencil, SOLD / KEPT, a payoff sprayed on a U board)
    dab       a very short spray (a J board's numeral re-painted violet)
    pencil    a pencil stroke on paper (a page's first highlight, a drawn mark)
    paper     a paper slide (a name tag, a page placed)
    blip      a soft radio blip (a network sketch's link, a mast)
    belt      a soft conveyor-belt rattle under 4A only, `dur`
    gauge     a gauge staff's small ticks as the level rises (4C)
    tick      a soft dry tick (month cells, a time axis)
    click     a small switch click (3A's torch)
    stamp     a soft seal pressed on paper (6B's certificates)
    patter    many soft paper taps while a field of tags is inked (6C), `dur`
    hammer    a timber-marking hammer's quick taps while 26 log ends are marked (6C), `dur`
    splash    a soft splash: a plank sliding into the river, the small rafts sinking (6F)
    wind      a far, soft wind swell at a few chapter turns, `dur`
    air       the lift-off: a very soft air swell, `dur`

    python3 .claude/skills/cinematic-film/scripts/render.py --project films/L033_nokia --cues   # chapters/finale._sound
    python3 films/L033_nokia/make_sfx.py                                                       # -> audio/sfx.wav

Before it writes the track, a guard turns down any cue that would sit under a spoken word with less than 8 dB of margin in
the voice's 1-4 kHz band, counting the ducked score of the last mix (audio/mix_music.wav) too (sfx_cues_final.json keeps
the gains used). The guard is L025-L032's, with one change: the guard and the final render share ONE fixed scale (a
long water bed lies under every word, so the stock peak normalisation would undo every turn-down). (tools/film_build.sh ... final would drop these sounds, the score and
the end-screen caption placement: STATE.md "Done (stage 4)" has the commands.)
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


def _hp(x, fc, order=2):
    from scipy.signal import butter, sosfilt
    return sosfilt(butter(order, fc / (B.SR / 2), btype="high", output="sos"), x)


def _thump(n, f0, f1, decay, amp=1.0):
    t = _t(n)
    return np.sin(2 * np.pi * np.cumsum(B.sweep(f0, f1, n)) / B.SR) * np.exp(-t / decay) * amp


def _knock(seed, amp=1.0, f=(300, 380), hi=(900, 1150), dec=0.007):
    """a soft knock on pine: a low body tone and a short brighter tick, low-passed under about 3 kHz"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.12); t = _t(n)
    out = np.sin(2 * np.pi * rng.uniform(*f) * t) * np.exp(-t / (dec * 2.6)) * 0.65
    out += np.sin(2 * np.pi * rng.uniform(*hi) * t) * np.exp(-t / dec) * 0.22
    out += B.band_noise(n, 400, 2600, np.exp(-t / 0.003), seed=seed) * 0.14
    return out * np.minimum(1.0, t / 0.0008) * amp


def _scatter(seed, dur, rate_fn, click, amp_fn=None, jitter=0.15):
    rng = np.random.default_rng(seed)
    n = B.n_of(dur + 0.25); out = np.zeros(n)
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


def _eddies(n, seed, rate=0.13, depth=0.35):
    """slow random level changes (eddies in running water)"""
    rng = np.random.default_rng(seed)
    k = max(4, int(n / B.SR * rate * 4))
    pts = rng.uniform(1 - depth, 1 + depth * 0.5, k)
    return np.interp(np.arange(n), np.linspace(0, n, k), pts)


def water(seed, dur=60.0):
    """the river's running-water bed: soft noise shaped like distant water (tilted down, 80-750 Hz), with
    slow eddies and a faint burble. The film lays it in 12 s segments every 10 s (equal-power 2 s fades), so the word
    guard can turn down only the segment under a word that needs it."""
    dur = float(np.clip(dur, 2.0, 600.0))
    n = B.n_of(dur)
    x = B.band_noise(n, 80, 750, np.ones(n), seed=seed, tilt=-1.0) * 0.55
    x *= _eddies(n, seed + 1)
    burble = B.band_noise(n, 250, 700, np.ones(n), seed=seed + 2, tilt=-0.3)
    am = np.clip(np.sin(2 * np.pi * np.cumsum(2.5 + 1.5 * _eddies(n, seed + 3, 0.5, 0.6)) / B.SR), 0, 1) ** 3
    x += burble * am * 0.10
    t = _t(n)                                                        # equal-power fades: segments overlap by 2 s
    env = np.sin(np.pi / 2 * np.clip(t / 2.0, 0, 1)) * np.sin(np.pi / 2 * np.clip((dur - t) / 2.0, 0, 1))
    return _lp(x * env, 750, order=6)


def rapids(seed, dur=10.0):
    """white water round 1D: a denser, louder rush kept low (90-700 Hz) so it never masks a word, faded in and out over 2 s"""
    dur = float(np.clip(dur, 3.0, 60.0))
    n = B.n_of(dur)
    x = B.band_noise(n, 90, 750, np.ones(n), seed=seed, tilt=-0.8) * 0.6 * _eddies(n, seed + 5, 0.6, 0.3)
    t = _t(n)
    env = np.minimum(1.0, t / 2.0) * np.clip((dur - t) / 2.0, 0, 1)
    return _lp(x * env, 700, order=6)


def glide(seed):
    """a soft water swish under a camera glide (a paddle's stroke, far): filtered noise swelling and settling"""
    n = B.n_of(1.0); t = _t(n)
    env = B.envelope([(0, 0), (0.35, 1), (0.7, 0.45), (1, 0)], n) ** 1.3
    x = B.band_noise(n, B.sweep(180, 260, n), B.sweep(900, 1300, n), env, seed=seed, tilt=-0.8) * 0.35
    return _lp(x, 1500)


def knock(seed):
    return B._lead(_knock(seed, 0.6))


def nail(seed):
    """two soft hammer taps on a nail through pine"""
    n = B.n_of(0.35); out = np.zeros(n)
    for k, (at, a) in enumerate(((0.0, 0.55), (0.11, 0.42))):
        c = _knock(seed + k, a, f=(420, 500), hi=(1100, 1400), dec=0.005)
        i = B.n_of(at); out[i:i + len(c)] += c[: n - i]
    return B._lead(_lp(out, 3000))


def logs(seed):
    """pine logs rolled into a boom: four or five hollow knocks in a quick run, a soft rumble under them"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.75); out = np.zeros(n)
    at = 0.0
    for k in range(5):
        c = _knock(seed * 7 + k, 0.45 * (1 - 0.12 * k), f=(150, 210), hi=(520, 700), dec=0.012)
        i = B.n_of(at); out[i:i + len(c)] += c[: n - i]
        at += rng.uniform(0.07, 0.12)
    out += B.band_noise(n, 60, 400, B.envelope([(0, 0), (0.2, 1), (1, 0)], n), seed=seed, tilt=-1.0) * 0.10
    return B._lead(_lp(out, 1800))


def tap(seed):
    """a quiet wooden tap"""
    return B._lead(_knock(seed, 0.32, f=(520, 620), hi=(1300, 1500), dec=0.004))


def spray(seed, dur=0.55):
    """a spray-can hiss (a stencil sprayed), low-passed so it stays out of the voice's sibilance"""
    dur = float(np.clip(dur, 0.2, 1.2))
    n = B.n_of(dur)
    env = B.envelope([(0, 0), (0.06, 1), (0.85, 0.8), (1, 0)], n)
    x = B.band_noise(n, 700, 3000, env, seed=seed, tilt=-0.6) * 0.15
    k = _thump(B.n_of(0.05), 900, 700, 0.01, 0.05)                   # the can's valve: a tiny tick first
    x[:len(k)] += k
    return _lp(x, 3000)


def dab(seed):
    return spray(seed, 0.22) * 0.8


def pencil(seed):
    """a short pencil stroke on paper (kept under 3.4 kHz)"""
    n = B.n_of(0.3)
    env = B.envelope([(0, 0), (0.12, 1), (0.8, 0.7), (1, 0)], n)
    return B._lead(_lp(B.band_noise(n, 900, 3200, env, seed=seed, tilt=-0.3) * 0.15, 3400))


def paper(seed):
    """a paper slide on wood: a soft scrape and a small stop"""
    n = B.n_of(0.42)
    out = B.band_noise(n, 350, 2200, B.envelope([(0, 0), (0.3, 0.7), (0.75, 0.5), (0.8, 0), (1, 0)], n), seed=seed,
                       tilt=-0.5) * 0.2
    i = B.n_of(0.33); out[i:] += _thump(n - i, 220, 160, 0.015, 0.22)
    return _lp(out, 2800)


def blip(seed):
    """a soft radio blip: two short sine chirps a fifth apart, rounded, under 2 kHz"""
    n = B.n_of(0.22); t = _t(n)
    out = np.zeros(n)
    for k, (f0, f1, at) in enumerate(((880, 920, 0.0), (1320, 1380, 0.07))):
        m = B.n_of(0.09); tt = _t(m)
        s = np.sin(2 * np.pi * np.cumsum(B.sweep(f0, f1, m)) / B.SR) * np.sin(np.pi * tt / 0.09) ** 2 * 0.22
        i = B.n_of(at); out[i:i + m] += s[: n - i]
    return B._lead(_lp(out, 2000))


def belt(seed, dur=8.0):
    """a soft conveyor-belt rattle (4A): low rollers turning, a faint regular clack of phones on the belt"""
    dur = float(np.clip(dur, 1.0, 30.0))
    n = B.n_of(dur); t = _t(n)
    hum = B.band_noise(n, 70, 500, np.ones(n), seed=seed, tilt=-1.0) * 0.35
    hum *= 0.8 + 0.2 * np.sin(2 * np.pi * 7.4 * t)
    clk = _scatter(seed, dur, lambda u: 14.8, lambda s, a: _knock(s, a * 0.18, f=(600, 700), hi=(1200, 1400), dec=0.003),
                   jitter=0.25)[:n]
    env = np.minimum(1.0, t / 0.8) * np.clip((dur - t) / 1.0, 0, 1)
    return _lp((hum + clk) * env, 1800) * 0.8


def gauge(seed):
    """a gauge staff filling: a few small ticks speeding up, then settling"""
    out = _scatter(seed, 0.6, lambda u: 8 + 14 * u, lambda s, a: _knock(s, a * 0.25, f=(700, 800), hi=(1500, 1700),
                                                                         dec=0.003), jitter=0.1)
    return B._lead(_lp(out, 2600))


def tick(seed):
    return B._lead(_knock(seed, 0.22, f=(800, 900), hi=(1600, 1800), dec=0.0025))


def click(seed):
    """a small switch click (a torch)"""
    return B._lead(_lp(_knock(seed, 0.35, f=(900, 1000), hi=(1800, 2100), dec=0.002), 2800))


def stamp(seed):
    """a soft seal pressed onto paper on a wooden deck"""
    n = B.n_of(0.3)
    out = _thump(n, 160, 95, 0.04, 0.7) + B.hit(n, 250, 1400, 0.010, seed) * 0.22
    return B._lead(_lp(out, 2400) * 0.65)


def patter(seed, dur=1.0):
    """many soft paper taps (tags inked one after another)"""
    dur = float(np.clip(dur, 0.3, 4.0))
    out = _scatter(seed, dur, lambda u: 16.0 * (0.4 + 0.6 * np.sin(np.pi * min(u, 1.0))),
                   lambda s, a: _knock(s, a * 0.20, f=(520, 640), hi=(1200, 1450), dec=0.003), jitter=0.45)
    return _lp(out, 2600) * 0.7


def hammer(seed, dur=0.6):
    """a timber-marking hammer's quick taps on log ends (many marks in a run)"""
    dur = float(np.clip(dur, 0.2, 3.0))
    out = _scatter(seed, dur, lambda u: 24.0, lambda s, a: _knock(s, a * 0.28, f=(240, 300), hi=(800, 950), dec=0.006),
                   jitter=0.3)
    return _lp(out, 2400) * 0.8


def splash(seed):
    """a soft splash: a plank sliding into the river (a low plop, a short bright spray kept low, a ripple tail)"""
    n = B.n_of(0.9); t = _t(n)
    body = _thump(n, 220, 90, 0.07, 0.45)
    spr = B.band_noise(n, 500, 2600, B.envelope([(0, 0), (0.04, 1), (0.3, 0.3), (1, 0)], n), seed=seed, tilt=-0.4) * 0.16
    tail = B.band_noise(n, 200, 900, B.envelope([(0, 0), (0.15, 0.5), (1, 0)], n), seed=seed + 1, tilt=-0.8) * 0.10
    return B._lead(_lp((body + spr + tail) * np.minimum(1.0, t / 0.003), 2600))


def wind(seed, dur=2.5):
    """a far, soft wind swell over the forest (no whistle): low filtered noise rising and falling"""
    dur = float(np.clip(dur, 1.0, 5.0))
    n = B.n_of(dur); t = _t(n)
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.5
    x = B.band_noise(n, B.sweep(140, 220, n), B.sweep(500, 800, n), env, seed=seed, tilt=-0.9) * 0.35
    return _lp(x * (0.85 + 0.15 * _eddies(n, seed, 0.8, 0.5)), 900)


def air(seed, dur=2.0):
    """the lift-off: a very soft air swell"""
    dur = float(np.clip(dur, 0.5, 4.0))
    n = B.n_of(dur + 0.6); t = _t(n)
    env = np.clip(t / dur, 0, 1) ** 1.6 * np.clip((dur + 0.6 - t) / 0.8, 0, 1)
    x = B.band_noise(n, B.sweep(150, 260, n), B.sweep(600, 1100, n), env, seed=seed, tilt=-0.8) * 0.32
    return _lp(x, 1500)


B.SOUNDS.update(water=water, rapids=rapids, glide=glide, knock=knock, nail=nail, logs=logs, tap=tap, spray=spray, dab=dab,
                pencil=pencil, paper=paper, blip=blip, belt=belt, gauge=gauge, tick=tick, click=click, stamp=stamp,
                patter=patter, hammer=hammer, splash=splash, wind=wind, air=air)


SFX_DB = -8.0                       # the effects bus gain in the mix (mix_final.py --sfx-db), for the guard below
GUARD_DB = 8.0                      # every word keeps at least this much more voice than effects + score in 1-4 kHz
PARAMS = ("dur",)
LOW_ONLY = ()                       # (every effect here reaches the voice band a little: all are guarded)
FLOOR = {"water": 0.012, "rapids": 0.03}   # the beds are never cut out (a hole in the river would be heard)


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
    """ONE fixed scale for the guard and the final render: Bed.render normalises the whole track to its peak, so with a
    long water bed under everything, turning cues down and re-normalising gives the same levels back. The scale is set
    once, from the track as first laid (its peak to -1 dBFS), and kept."""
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
    """The voice always wins: render the effects as the mix will hear them (Bed.render's peak normalisation, then the
    bus gain) plus the ducked score of the last mix, compare every spoken word (audio/words.json) with them in the
    voice's 1-4 kHz band over the same span, and turn down the cues that sound under a word that keeps less than
    GUARD_DB of margin; repeat. Returns the gains. (A long bed under a failing word is turned down as a whole.)"""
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
                if c["type"] in LOW_ONLY:
                    continue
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
