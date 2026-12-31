"""The film's sound-effects track: the skill's build_sfx.py primitives (read-only, imported) plus THE HOURGLASS SHELVES'
own sounds, all synthesised (nothing to license), kept small and soft, nothing harsh, little above 4 kHz. The world: an
oak shelving wall in a quiet room in late-afternoon light, money as gold sand in hourglasses and measuring tubes:
    room      a quiet room under the whole film: a far, soft wash through an open window (40-900 Hz, slow swells), `dur`
              (12 s segments every 10 s, so the word guard can turn one down)
    birds     far birds outside the window: two to four short chirps, low-passed under 3.6 kHz, very quiet; only in the
              turns between chapters and in the long gaps
    sand      gold sand running: a fine grainy trickle (glasses running, tubes filling, pours, the pot draining), `dur`
    glass     a glass set down on oak: a dull wooden knock with a faint glass ring (rows laid out, a glass stood up)
    brass     a brass weight set down on oak (2A's block turning over, 4B's weights, a tap turned)
    lever     a brass signal-box lever pulled over: a few ratchet clicks and a soft brass seat (chapter VI)
    card      a card slid into its brass holder / turned over (cards, return cards, flip cards)
    page      a typeset page laid down (RECREATION pages)
    pencil    a pencil on paper (a page's first highlight, brackets, dashed slots, a strike)
    brush     a sign-writer's brush on the painted plank (a payoff written on a U plate, a J numeral re-painted)
    creak     a library ladder creaking softly (the turn down beside the ladder at every chapter's end)
    tick      small soft ticks (tubes filling in a rack, a ruler's notches, tokens), `dur`
    clock     a soft clock far off in the room, one tock a second (under chapter III, the order of returns), `dur`
    tag       a brass luggage tag swinging on its hook (a soft small chink)
    coin      a brass coin landing on oak (5D's coin flip)
    air       a very soft air movement (a camera glide; the lift-off), `dur`
No sting, no cash register, nothing that gloats or alarms; 5D-5E are kept to soft tokens and the coin (chapters/finale.py
_sound builds the list).

    python3 .claude/skills/cinematic-film/scripts/render.py --project films/L037_retirement_number --cues   # chapters/finale._sound
    python3 films/L037_retirement_number/make_sfx.py                                                       # -> audio/sfx.wav

Before it writes the track, a guard turns down any cue that would sit under a spoken word with less than 8 dB of margin in
the voice's 1-4 kHz band, counting the ducked score of the last mix (audio/mix_music.wav) too (sfx_cues_final.json keeps
the gains used). The guard and the final render share ONE fixed scale (L033-L036's method: a room bed lies under every
word, so the stock peak normalisation would undo every turn-down). Writes 24-bit PCM like build_sfx.py. (L036's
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


# ---------------------------------------------------------------- the shelves' sounds
def room(seed, dur=12.0):
    """a quiet room in late-afternoon light: a far soft wash through an open window (40-420 Hz with slow swells, a fainter
    300-900 Hz air), all under 1 kHz; 12 s segments with equal-power 2 s fades"""
    dur = float(np.clip(dur, 2.0, 600.0))
    n = B.n_of(dur); t = _t(n)
    rng = np.random.default_rng(seed)
    swell = 0.78 + 0.22 * np.sin(2 * np.pi * rng.uniform(0.03, 0.07) * t + seed) * np.sin(2 * np.pi * 0.019 * t + 0.9 * seed)
    low = B.band_noise(n, 40, 420, np.ones(n), seed=seed, tilt=-1.5) * 0.40 * swell
    air_ = B.band_noise(n, 300, 900, np.ones(n), seed=seed + 1, tilt=-0.9) * 0.09
    env = np.sin(np.pi / 2 * np.clip(t / 2.0, 0, 1)) * np.sin(np.pi / 2 * np.clip((dur - t) / 2.0, 0, 1))
    return _lp((low + air_) * env, 1000, order=6)


def birds(seed):
    """far birds outside the window: two to four short chirps (a quick upward sweep 2.1 -> 3.1 kHz with a little warble),
    far away (low-passed at 3.6 kHz), each followed by a breath of air"""
    rng = np.random.default_rng(seed)
    k_ = int(rng.integers(2, 5))
    n = B.n_of(0.32 * k_ + 0.5); out = np.zeros(n)
    at = 0.0
    for j in range(k_):
        d = rng.uniform(0.05, 0.10); m = B.n_of(d); tt = _t(m)
        f0, f1 = rng.uniform(2000, 2300), rng.uniform(2800, 3200)
        f = f0 + (f1 - f0) * (tt / d) ** 0.7 + 120 * np.sin(2 * np.pi * 38 * tt)
        env = np.sin(np.pi * np.clip(tt / d, 0, 1)) ** 1.5
        ch = np.sin(2 * np.pi * np.cumsum(f) / B.SR) * env
        i = B.n_of(at); out[i:i + m] += ch[: n - i]
        at += d + rng.uniform(0.12, 0.28)
    return _lp(out, 3600, order=6) * 0.35


def sand(seed, dur=1.0):
    """gold sand running: a fine grainy trickle (tiny grains, about 260 a second, 500-2600 Hz) and a soft hiss under it,
    low-passed at 2.8 kHz"""
    dur = float(np.clip(dur, 0.2, 3.0))
    n = B.n_of(dur + 0.25); t = _t(n)
    env = B.envelope([(0, 0), (0.12, 1), (0.75, 0.85), (1, 0)], n)
    hiss = B.band_noise(n, 600, 2400, env, seed=seed, tilt=-0.6) * 0.07
    grains = _scatter(seed, dur, lambda u: 260.0, lambda s, a: _tk(s, a * 0.07, f=(1400, 2400), dec=0.0012, lp=2800),
                      jitter=0.9)[:n]
    grains = np.pad(grains, (0, max(0, n - len(grains))))[:n]
    return _lp(hiss + grains * env, 2800)


def glass(seed):
    """an hourglass set down on oak: a dull wooden knock (a low thump and a short 300-1400 Hz knock) and a faint glass ring
    (two soft partials near 1.7 / 2.6 kHz, gone in a quarter of a second)"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.45); t = _t(n)
    knock = _thump(n, 190, 120, 0.025, 0.5) + B.band_noise(n, 300, 1400, np.exp(-t / 0.012), seed=seed) * 0.22
    f = rng.uniform(1650, 1800)
    ring = (np.sin(2 * np.pi * f * t) + 0.4 * np.sin(2 * np.pi * f * 1.52 * t + 1.0)) * np.exp(-t / 0.22) * 0.05
    return B._lead(_lp(knock + ring, 3000) * 0.6)


def brass(seed):
    """a brass weight set down on oak: a few low brass modes and a dull thump"""
    n = B.n_of(0.5)
    m = _metal(seed, 205.0, partials=(1.0, 2.4, 3.9), decays=(0.22, 0.08, 0.04), amp=0.30, dur=0.5, lp=2000)
    return B._lead(_lp(m + _thump(n, 115, 72, 0.035, 0.40), 2000) * 0.7)


def lever(seed):
    """a brass signal-box lever pulled over: five ratchet clicks over 0.3 s and a soft brass seat at the end"""
    n = B.n_of(0.75); out = np.zeros(n)
    rng = np.random.default_rng(seed)
    for k in range(5):
        c = _tk(seed + k, 0.20 * (0.8 + 0.2 * rng.random()), f=(900, 1150), dec=0.003, lp=2600)
        i = B.n_of(0.06 * k); out[i:i + len(c)] += c[: n - i]
    seat = _metal(seed + 9, 260.0, partials=(1.0, 2.3, 4.0), decays=(0.12, 0.05, 0.02), amp=0.26, dur=0.4, lp=1900)
    i = B.n_of(0.33); out[i:i + len(seat)] += seat[: n - i]
    return B._lead(_lp(out, 2600))


def card(seed):
    """a card slid into its brass holder: a soft paper scrape and a small stop"""
    n = B.n_of(0.36)
    out = B.band_noise(n, 400, 2200, B.envelope([(0, 0), (0.25, 0.7), (0.7, 0.45), (0.78, 0), (1, 0)], n), seed=seed,
                       tilt=-0.5) * 0.18
    i = B.n_of(0.27); out[i:] += _thump(n - i, 240, 170, 0.012, 0.16)
    return _lp(out, 2600)


def page(seed):
    """a typeset page laid down: a soft swish of paper and a gentle settle"""
    n = B.n_of(0.55); t = _t(n)
    env = B.envelope([(0, 0), (0.3, 0.8), (0.65, 0.4), (1, 0)], n)
    out = B.band_noise(n, 300, 2400, env, seed=seed, tilt=-0.8) * 0.17
    i = B.n_of(0.36); out[i:] += _thump(n - i, 160, 110, 0.02, 0.12)
    return _lp(out, 2600)


def pencil(seed):
    """a pencil on paper: a short grainy stroke, kept under 3.2 kHz"""
    n = B.n_of(0.42); t = _t(n)
    env = B.envelope([(0, 0), (0.1, 1), (0.8, 0.7), (1, 0)], n) * (0.65 + 0.35 * np.sin(2 * np.pi * 11 * t) ** 2)
    return B._lead(_lp(B.band_noise(n, 900, 3000, env, seed=seed, tilt=-0.4) * 0.12, 3200))


def brush(seed):
    """a sign-writer's brush on the painted plank: a soft low swish"""
    n = B.n_of(0.5)
    env = B.envelope([(0, 0), (0.2, 1), (0.7, 0.6), (1, 0)], n)
    return B._lead(_lp(B.band_noise(n, 300, 1600, env, seed=seed, tilt=-0.7) * 0.17, 1800))


def creak(seed, dur=0.9):
    """a library ladder creaking softly: wood friction (250-750 Hz) in stick-slip pulses whose rate drifts, low-passed"""
    dur = float(np.clip(dur, 0.4, 2.0))
    n = B.n_of(dur + 0.2); t = _t(n)
    rng = np.random.default_rng(seed)
    rate = 28 + 14 * np.sin(2 * np.pi * rng.uniform(0.6, 1.1) * t + seed)
    ph = 2 * np.pi * np.cumsum(rate) / B.SR
    stick = np.clip(np.sin(ph), 0, 1) ** 6
    env = B.envelope([(0, 0), (0.2, 1), (0.7, 0.8), (1, 0)], n)
    x = B.band_noise(n, 250, 750, env * (0.25 + 0.75 * stick), seed=seed, tilt=-0.3) * 0.22
    return _lp(x, 1500)


def tick(seed, dur=0.8):
    """small soft ticks (tubes filling in a rack, a ruler's notches lighting, tokens)"""
    dur = float(np.clip(dur, 0.2, 5.0))
    out = _scatter(seed, dur, lambda u: 9.0, lambda s, a: _tk(s, a * 0.16, f=(800, 1000), dec=0.003), jitter=0.25)
    return _lp(out, 2400)


def clock(seed, dur=10.0):
    """a soft clock far off in the room: one wooden tock a second (tick and tock a little apart in pitch), low-passed at
    1.8 kHz; `dur` (10 s segments)"""
    dur = float(np.clip(dur, 1.0, 30.0))
    n = B.n_of(dur + 0.2); out = np.zeros(n)
    k, at = 0, 0.05
    while at < dur:
        c = _tk(seed + k, 0.15, f=(1050, 1100) if k % 2 == 0 else (880, 920), dec=0.006, lp=1800)
        i = B.n_of(at); out[i:i + len(c)] += c[: n - i]
        k += 1; at += 1.0
    t = _t(n)
    env = np.sin(np.pi / 2 * np.clip(t / 0.8, 0, 1)) * np.sin(np.pi / 2 * np.clip((dur + 0.2 - t) / 0.8, 0, 1))
    return _lp(out * env, 1800)


def tag(seed):
    """a brass luggage tag swinging on its hook: a soft small chink"""
    return B._lead(_metal(seed, 1180.0, partials=(1.0, 2.6), decays=(0.05, 0.018), amp=0.11, dur=0.18, lp=2600))


def coin(seed):
    """a brass coin landing on oak: three bounces, each softer and closer"""
    n = B.n_of(0.6); out = np.zeros(n)
    for k, (at, a) in enumerate(((0.0, 0.22), (0.16, 0.13), (0.26, 0.07))):
        c = _metal(seed + k, 1350.0, partials=(1.0, 2.3), decays=(0.06, 0.02), amp=a, dur=0.2, lp=2600)
        i = B.n_of(at); out[i:i + len(c)] += c[: n - i]
    return B._lead(_lp(out, 2600))


def air(seed, dur=1.0):
    """a very soft air movement"""
    dur = float(np.clip(dur, 0.4, 4.0))
    n = B.n_of(dur + 0.5); t = _t(n)
    env = np.sin(np.pi * np.clip(t / (dur + 0.5), 0, 1)) ** 1.6
    x = B.band_noise(n, B.sweep(150, 240, n), B.sweep(600, 1000, n), env, seed=seed, tilt=-0.8) * 0.28
    return _lp(x, 1400)


B.SOUNDS.update(room=room, birds=birds, sand=sand, glass=glass, brass=brass, lever=lever, card=card, page=page, pencil=pencil,
                brush=brush, creak=creak, tick=tick, clock=clock, tag=tag, coin=coin, air=air)


SFX_DB = -8.0                       # the effects bus gain in the mix (mix_final.py --sfx-db), for the guard below
GUARD_DB = 8.0                      # every word keeps at least this much more voice than effects + score in 1-4 kHz
PARAMS = ("dur",)
FLOOR = {"room": 0.010, "clock": 0.004}   # the room bed is never cut out (a hole in the room would be heard)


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
