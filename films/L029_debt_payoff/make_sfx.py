"""The film's sound-effects track: the skill's build_sfx.py synthesis (read-only, imported) plus THE PUMP ROOM's own
sounds, all synthesised (nothing to license), kept small and soft:
    clank    a brass cover plate shaking loose and dropping off a U sign: a dull metal clank and a small rattle after it
    valve    a valve wheel turned: a short dry squeak, then the valve's soft clunk (the vermilion levers, the gate valves)
    valvek   the same valve turned under a word: only its low, soft clunk (no squeak to mask a word)
    clunk    a heavier metal clunk (the pump's lock pin)
    plink    a water drop landing on a tank's ink: a small rising plink with a bubble (the hero tanks only)
    water    water running in a pipe: a short low gurgle (pipes filling, rolls)
    glide    the camera gliding along the main pipe: water rushing through the glass, low and brief
    pipeflow (finale) water running the whole length of the main pipe under the vermilion run
    odo      an odometer's drums turning: soft mechanical ticks at `rate` a second over `dur` (the month dials)
    tick     a gauge needle's tick (rate gauges, the rail, the house gauge, the month cells)
    ticks    a soft run of ticks (the figures inked in a sweep)
    pen      a pen scratching on chart paper (the chart recorders, the statement's box, a bracket)
    timer    a mechanical interval timer ticking over `dur` (5D's 15 months)
    ding     the timer's small bell at its end (partials under 4 kHz)
    pour     + $270 poured into a tank: a soft liquid pour
    bell     a small bell (4E's finish flag; the finale's "start")
    tap      a soft tap on enamel (plates lit, badges, numerals repainted, bands of ink)
    slide    an enamel tag wiped in: a short soft brush
    marker   a highlighter stroke: a soft felt swipe
    chain    a brass chain drawn out: small link clinks
    riser    the skill's, for the lift-off (soft)

    python3 .claude/skills/cinematic-film/scripts/render.py --project films/L029_debt_payoff --cues   # chapters/finale._sound
    python3 films/L029_debt_payoff/make_sfx.py                                                      # -> audio/sfx.wav

Before it writes the track, a guard turns down any cue that would sit under a spoken word with less than 8 dB of margin in
the voice's 1-4 kHz band, counting the ducked score of the last mix (audio/mix_music.wav) too (sfx_cues_final.json keeps
the gains used). (build_sfx.py alone refuses these cue kinds, and tools/film_build.sh ... final would drop the score and
the end-screen caption placement: STATE.md "Done (stage 4)" has the commands.) L028's method (its guard code, copied).
"""
import inspect
import json
import pathlib
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / ".claude" / "skills" / "cinematic-film" / "scripts"))
import build_sfx as B                                                   # noqa: E402


def _t(n):
    return np.arange(n) / B.SR


def _thump(n, f0, f1, decay, amp=1.0):
    t = _t(n)
    return np.sin(2 * np.pi * np.cumsum(B.sweep(f0, f1, n)) / B.SR) * np.exp(-t / decay) * amp


def _metal(n, parts, seed):
    rng = np.random.default_rng(seed)
    t = _t(n)
    out = np.zeros(n)
    for f, a, d in parts:
        out += np.sin(2 * np.pi * f * rng.uniform(0.985, 1.015) * t + rng.uniform(0, 6)) * np.exp(-t / d) * a
    return out


def clank(seed):
    """a brass cover plate shaking loose and dropping: a dull metal clank, then a small rattle as it settles"""
    n = B.n_of(0.75)
    out = _thump(n, 140, 72, 0.06, 0.8)
    out += _metal(n, ((520, 0.22, 0.12), (830, 0.16, 0.09), (1310, 0.09, 0.06), (2050, 0.04, 0.035)), seed)
    out += B.hit(n, 300, 2400, 0.012, seed + 1) * 0.3
    s = B.n_of(0.11)
    r2 = _metal(n - s, ((610, 0.08, 0.05), (1180, 0.05, 0.03)), seed + 2) + _thump(n - s, 180, 110, 0.02, 0.25)
    out[s:] += r2
    return B._lead(out * 0.6)


def valve(seed):
    """a valve wheel turned: a short dry squeak (a gliding tone with grain), then the valve's soft clunk"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.5); t = _t(n)
    sq_n = B.n_of(0.17)
    ts = t[:sq_n]
    f = B.sweep(rng.uniform(820, 900), rng.uniform(1150, 1300), sq_n) * (1 + 0.03 * np.sin(2 * np.pi * 38 * ts))
    sq = np.sin(2 * np.pi * np.cumsum(f) / B.SR) * B.envelope([(0, 0), (0.25, 1.0), (0.8, 0.7), (1, 0)], sq_n)
    sq *= 0.65 + 0.35 * (rng.random(sq_n) < 0.3)
    out = np.zeros(n)
    out[:sq_n] += sq * 0.13
    s = B.n_of(0.19)
    cl = _thump(n - s, 170, 95, 0.035, 0.6) + _metal(n - s, ((440, 0.1, 0.05), (930, 0.05, 0.03)), seed + 1)
    out[s:] += cl
    return B._lead(out * 0.7)


def valvek(seed):
    """a valve wheel turned under a word: no squeak, only the valve's soft low clunk (under about 600 Hz)"""
    n = B.n_of(0.25)
    out = _thump(n, 150, 90, 0.03, 0.7) + _metal(n, ((330, 0.08, 0.04),), seed)
    return out * 0.6


def clunk(seed):
    """a heavier metal clunk (the pump's lock pin going home)"""
    n = B.n_of(0.5)
    out = _thump(n, 110, 62, 0.07, 0.9) + _metal(n, ((380, 0.16, 0.1), (690, 0.1, 0.07), (1150, 0.05, 0.04)), seed)
    out += B.hit(n, 250, 1800, 0.015, seed + 2) * 0.25
    return B._lead(out * 0.65)


def plink(seed):
    """a water drop landing on ink: a small plink whose pitch rises (a bubble's resonance), and a faint splash"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.22); t = _t(n)
    f0 = rng.uniform(760, 880)
    f = f0 * (1 + 0.9 * (1 - np.exp(-t / 0.018)))
    out = np.sin(2 * np.pi * np.cumsum(f) / B.SR) * np.exp(-t / 0.045)
    out *= np.minimum(1.0, t / 0.002)
    out += B.band_noise(n, 400, 1800, np.exp(-t / 0.012), seed=seed) * 0.08
    return out * 0.55


def _gurgle(n, lo, hi, seed, depth=0.5, rate=(6, 11)):
    rng = np.random.default_rng(seed)
    t = _t(n)
    m = 1 + depth * np.sin(2 * np.pi * rng.uniform(*rate) * t + rng.uniform(0, 6)) * np.sin(2 * np.pi * rng.uniform(1.5, 3) * t)
    return B.band_noise(n, lo, hi, np.ones(n), seed=seed, tilt=-0.6) * np.clip(m, 0.2, 2.0)


def water(seed):
    """water running into a pipe: a short low gurgle"""
    n = B.n_of(0.65)
    env = B.envelope([(0, 0), (0.2, 1.0), (0.7, 0.7), (1, 0)], n)
    return B._lead(_gurgle(n, 160, 900, seed) * env * 0.38)


def glide(seed):
    """the camera gliding along the main pipe: water rushing through the glass, low and brief"""
    n = B.n_of(0.7)
    env = B.envelope([(0, 0), (0.45, 1), (1, 0)], n) ** 1.5
    out = B.band_noise(n, B.sweep(200, 340, n), B.sweep(700, 1000, n), env, seed=seed, tilt=-0.8) * 0.45
    return out + _gurgle(n, 150, 600, seed + 3, depth=0.4) * env * 0.12


def pipeflow(seed, dur=2.2):
    """(finale) water running the whole length of the main pipe: a slow low swell and a gentle fall"""
    n = B.n_of(dur)
    env = B.envelope([(0, 0), (0.25, 0.8), (0.75, 1.0), (1, 0)], n)
    return (B.band_noise(n, B.sweep(180, 260, n), B.sweep(700, 900, n), env, seed=seed, tilt=-0.7) * 0.36 +
            _gurgle(n, 150, 650, seed + 1, depth=0.35) * env * 0.12)


def _click(seed, amp=1.0, hi=(1150, 1350)):
    n = B.n_of(0.05); t = _t(n)
    rng = np.random.default_rng(seed)
    out = np.sin(2 * np.pi * rng.uniform(*hi) * t) * np.exp(-t / 0.004) * 0.35
    out += np.sin(2 * np.pi * rng.uniform(380, 440) * t) * np.exp(-t / 0.009) * 0.45
    return out * amp


def _wclick(seed, amp=1.0):
    """a woody, low mechanical click (under 1 kHz: it can tick under the voice without masking it)"""
    n = B.n_of(0.05); t = _t(n)
    rng = np.random.default_rng(seed)
    out = np.sin(2 * np.pi * rng.uniform(560, 640) * t) * np.exp(-t / 0.006) * 0.30
    out += np.sin(2 * np.pi * rng.uniform(230, 270) * t) * np.exp(-t / 0.012) * 0.5
    return out * np.minimum(1.0, t / 0.0015) * amp


def odo(seed, dur=1.0, rate=6.0):
    """an odometer's drums turning: soft mechanical ticks at `rate` a second over dur"""
    dur = float(np.clip(dur, 0.1, 8.0)); rate = float(np.clip(rate, 2.0, 10.0))
    n = B.n_of(dur + 0.1); out = np.zeros(n)
    k, at = 0, 0.0
    while at <= dur:
        s = B.n_of(at); c = _wclick(seed * 17 + k, 0.8 if k % 2 else 1.0)
        out[s:s + len(c)] += c[: n - s]
        at += 1.0 / rate; k += 1
    return out * 0.6


def tick(seed):
    """a gauge needle's tick"""
    return _click(seed) * 0.6


def ticks(seed):
    """a soft run of ticks (figures inked in a sweep)"""
    return odo(seed, 0.7, 9.0) * 0.6


def pen(seed):
    """a pen scratching on chart paper: a soft grainy scratch (low-passed, nothing harsh)"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.6)
    grain = (rng.random(n) < 0.07).astype(float) * 0.5 + 0.5
    env = B.envelope([(0, 0), (0.12, 1.0), (0.85, 0.8), (1, 0)], n)
    return B._lead(B.band_noise(n, 1400, 3600, env * grain, seed=seed, tilt=-0.4) * 0.22)


def timer(seed, dur=3.0):
    """a mechanical interval timer ticking over dur: a soft tick-tock, five a second"""
    dur = float(np.clip(dur, 0.3, 8.0))
    n = B.n_of(dur + 0.1); out = np.zeros(n)
    k, at = 0, 0.0
    while at <= dur:
        s = B.n_of(at)
        c = _wclick(seed * 13 + k, 0.9 if k % 2 == 0 else 0.6)
        if k % 2:
            c = np.interp(np.arange(len(c)) * 0.9, np.arange(len(c)), c)       # the 'tock': a touch lower
        out[s:s + len(c)] += c[: n - s]
        at += 0.2; k += 1
    return out * 0.55


def ding(seed):
    """the timer's small bell at its end: inharmonic partials, all under 4 kHz"""
    n = B.n_of(1.1); t = _t(n)
    out = np.zeros(n)
    for f, a, d in ((1180, 0.30, 0.45), (2420, 0.12, 0.28), (3260, 0.05, 0.16)):
        out += np.sin(2 * np.pi * f * t) * np.exp(-t / d) * a
    return out * np.minimum(1.0, t / 0.003) * 0.7


def pour(seed):
    """+ $270 poured into a tank: a soft liquid pour with a gurgle"""
    n = B.n_of(0.8)
    env = B.envelope([(0, 0), (0.15, 0.9), (0.8, 0.7), (1, 0)], n)
    return (_gurgle(n, 250, 1500, seed, depth=0.6, rate=(9, 14)) * env * 0.36)


def bell(seed):
    """a small bell (the finish flag; the finale's 'start'): soft, partials under 4 kHz, a long decay"""
    n = B.n_of(1.8); t = _t(n)
    out = np.zeros(n)
    for f, a, d in ((880, 0.30, 0.9), (1760, 0.10, 0.6), (2430, 0.09, 0.4), (2990, 0.04, 0.25)):
        out += np.sin(2 * np.pi * f * t + 0.3) * np.exp(-t / d) * a
    return out * np.minimum(1.0, t / 0.004) * 0.65


def tap(seed):
    """a soft tap on enamel: a muted thump and a small damped ping"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.16); t = _t(n)
    out = _thump(n, rng.uniform(230, 260), 160, 0.022, 0.6)
    out += np.sin(2 * np.pi * rng.uniform(1300, 1500) * t) * np.exp(-t / 0.012) * 0.10
    return out


def slide(seed):
    """an enamel tag wiped in: a short soft brush"""
    n = B.n_of(0.32)
    return B.band_noise(n, 300, 1700, B.envelope([(0, 0), (0.35, 0.8), (0.8, 0.5), (1, 0)], n), seed=seed, tilt=-0.6) * 0.36


def marker(seed):
    """a highlighter stroke: a soft felt swipe (800-3200 Hz)"""
    n = B.n_of(0.34)
    return B._lead(B.band_noise(n, 800, 3200, B.envelope([(0, 0), (0.3, 0.9), (1, 0)], n) ** 1.4, seed=seed, tilt=-0.3) * 0.28)


def chain(seed):
    """a brass chain drawn out: small link clinks"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.6); out = np.zeros(n)
    for k in range(7):
        s = B.n_of(0.06 * k + rng.uniform(0, 0.02))
        c = _metal(B.n_of(0.08), ((rng.uniform(1700, 2300), 0.12, 0.02), (rng.uniform(900, 1100), 0.08, 0.025)), seed + k)
        out[s:s + len(c)] += c[: n - s]
    return out * 0.7


B.SOUNDS.update(clank=clank, valve=valve, valvek=valvek, clunk=clunk, plink=plink, water=water, glide=glide, pipeflow=pipeflow, odo=odo,
                tick=tick, ticks=ticks, pen=pen, timer=timer, ding=ding, pour=pour, bell=bell, tap=tap, slide=slide,
                marker=marker, chain=chain)


SFX_DB = -8.0                       # the effects bus gain in the mix (mix_soundtrack.py --sfx-db), for the guard below
GUARD_DB = 8.0                      # every word keeps at least this much more voice than effects + score in 1-4 kHz


def _kw(fn, c):
    return {k: c[k] for k in ("dur", "rate") if k in c and k in inspect.signature(fn).parameters}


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


def guard(cues, total):
    """The voice always wins: render the effects as the mix will hear them (Bed.render's peak normalisation, then the
    bus gain) plus the ducked score of the last mix, compare every spoken word (audio/words.json) with them in the
    voice's 1-4 kHz band over the same span, and turn down the cues that sound under a word that keeps less than
    GUARD_DB of margin; repeat. Returns the gains."""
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
        ev.append(_band(x) if len(x) and np.sqrt((x ** 2).mean()) > 10 ** (-40 / 20) else None)   # (a silent cut: skip)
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
    for it in range(8):
        buf = _bed(cues, total, gains).buf
        peak = np.max(np.abs(buf)) or 1.0
        mono = (buf[0] + buf[1]) / np.sqrt(2) / peak * 10 ** (-1 / 20) * 10 ** (SFX_DB / 20)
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
            gains[i] = max(0.02, gains[i] * 0.72)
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
        c["seed"] = 100 + i                                           # each cue keeps its own sound when others are left out
    gains = guard(cues, total)
    # a cue the guard had to push under 0.03 is inaudible anyway: it is left out (it sat under a soft word)
    keep = [i for i, g in enumerate(gains) if g >= 0.03]
    dropped = len(cues) - len(keep)
    cues, gains = [cues[i] for i in keep], [gains[i] for i in keep]
    if dropped:
        print(f"left out {dropped} cues the guard turned down below 0.03")
    changed = sum(1 for c, g in zip(cues, gains) if abs(c.get("gain", 1.0) - g) > 1e-9)
    for c, g in zip(cues, gains):
        c["gain"] = round(g, 4)
    (HERE / "sfx_cues_final.json").write_text(json.dumps({"duration": total, "cues": cues, "guarded": changed,
                                                          "left_out": dropped}, indent=1))
    out = HERE / "audio" / "sfx.wav"
    _bed(cues, total, gains).render(out)
    kinds = {}
    for c in cues:
        kinds[c["type"]] = kinds.get(c["type"], 0) + 1
    print(f"sfx: {out}  ({len(cues)} cues, {changed} turned down by the guard, {total:.1f}s)  " +
          ", ".join(f"{k} {v}" for k, v in sorted(kinds.items())))


if __name__ == "__main__":
    main()
