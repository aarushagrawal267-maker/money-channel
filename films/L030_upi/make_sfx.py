"""The film's sound-effects track: the skill's build_sfx.py synthesis (read-only, imported) plus THE EXCHANGE's own sounds,
all synthesised (nothing to license), kept small and soft, nothing harsh, little above 4 kHz:
    shutter   a U sign's black Bakelite drop shutter falling on its hinge: a dry Bakelite clack and a small bounce
    stamp     a STATUS plate under glass settling: a soft thunk with a faint glassy tick
    breaker   3A's breaker tripping on the fuse panel: a snap and a low thump
    relay     one relay pulling in: a tiny armature click (a J numeral repainted, a call put through)
    relays    a burst of relay clicks at `rate` a second over `dur` (a lamp field, the curve or a jack grid lighting)
    cascade   (finale) the whole board's relays pulling in on "Now": a dense swell of clicks
    dropall   (finale) relays dropping out as the board goes dark on "Ten"
    dropout   6A's "disrupted": relays dropping out (a falling cluster of clicks and a low thud), then near-silence
    lampk     a lamp cap lighting on a designation strip: a very soft relay tick
    tap       a soft tap on Bakelite (plates lit)
    plug      a brass plug seated in a jack: a short metal scrape and a solid click
    cardslide 2A's directory card sliding into its chrome holder
    lever     6E: a lever key thrown: a firm sprung clack with a small metallic ring
    tele      5E: a teleprinter's clatter as a row types on (a short run of hammer strikes, low-passed)
    meter     the call meter's drums ticking (soft woody ticks under 1 kHz, `dur`)
    buzz      a faulty lamp's faint electrical buzz (5F, 6A), intermittent like the flicker
    hum       the exchange's low hum under a glide along the trunk line (short, under 600 Hz)
    bell      an exchange bell's single soft strike (three turns), partials under 4 kHz
    marker, pen, slide, riser   soft versions of the skill's

    python3 .claude/skills/cinematic-film/scripts/render.py --project films/L030_upi --cues   # chapters/finale._sound
    python3 films/L030_upi/make_sfx.py                                                      # -> audio/sfx.wav

Before it writes the track, a guard turns down any cue that would sit under a spoken word with less than 8 dB of margin in
the voice's 1-4 kHz band, counting the ducked score of the last mix (audio/mix_music.wav) too (sfx_cues_final.json keeps
the gains used). (build_sfx.py alone refuses these cue kinds, and tools/film_build.sh ... final would drop the score and
the end-screen caption placement: STATE.md "Done (stage 4)" has the commands.) The guard is L029's (via L025-L028), copied.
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


def _lp(x, fc):
    from scipy.signal import butter, sosfilt
    return sosfilt(butter(4, fc / (B.SR / 2), output="sos"), x)


def _click(seed, amp=1.0, hi=(1500, 2300), lo=(380, 470), dec=0.0035):
    """one relay armature click: a tiny bright tick and a woody knock, low-passed under about 3.5 kHz"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.06); t = _t(n)
    out = np.sin(2 * np.pi * rng.uniform(*hi) * t) * np.exp(-t / dec) * 0.35
    out += np.sin(2 * np.pi * rng.uniform(*lo) * t) * np.exp(-t / (dec * 2.6)) * 0.5
    out += B.band_noise(n, 600, 3200, np.exp(-t / 0.002), seed=seed) * 0.12
    return out * np.minimum(1.0, t / 0.0008) * amp


def _wclick(seed, amp=1.0):
    """a woody, low mechanical tick (under 1 kHz: it can tick under the voice without masking it)"""
    n = B.n_of(0.05); t = _t(n)
    rng = np.random.default_rng(seed)
    out = np.sin(2 * np.pi * rng.uniform(560, 640) * t) * np.exp(-t / 0.006) * 0.30
    out += np.sin(2 * np.pi * rng.uniform(230, 270) * t) * np.exp(-t / 0.012) * 0.5
    return out * np.minimum(1.0, t / 0.0015) * amp


def _scatter(seed, dur, rate, amp_fn=None, click=None, jitter=0.6):
    """clicks scattered at about `rate` a second over dur (random spacing), amplitude amp_fn(u) along the run"""
    rng = np.random.default_rng(seed)
    n = B.n_of(dur + 0.1); out = np.zeros(n)
    at, k = 0.0, 0
    while at < dur:
        u = at / max(dur, 1e-6)
        a = (amp_fn(u) if amp_fn else 1.0) * rng.uniform(0.55, 1.0)
        c = (click or _click)(seed * 31 + k, a)
        s = B.n_of(at)
        out[s:s + len(c)] += c[: n - s]
        at += (1.0 / rate) * rng.uniform(1 - jitter, 1 + jitter); k += 1
    return out


def shutter(seed):
    """the drop shutter falling on its hinge: a dry Bakelite clack (no metal ring) and a small bounce"""
    n = B.n_of(0.5)
    out = _thump(n, 190, 110, 0.035, 0.75) + B.hit(n, 400, 2600, 0.008, seed) * 0.45
    out += _metal(n, ((720, 0.08, 0.02), (1240, 0.05, 0.015)), seed + 1)
    s = B.n_of(0.085)
    out[s:] += (_thump(n - s, 170, 120, 0.02, 0.3) + B.hit(n - s, 500, 2200, 0.005, seed + 2) * 0.18)
    return B._lead(_lp(out, 3800) * 0.7)


def stamp(seed):
    """a STATUS plate under glass settling: a soft thunk and a faint glassy tick"""
    n = B.n_of(0.45); t = _t(n)
    out = _thump(n, 150, 85, 0.05, 0.8) + B.hit(n, 250, 1500, 0.01, seed) * 0.25
    out += np.sin(2 * np.pi * 2650 * t) * np.exp(-t / 0.03) * 0.05 + np.sin(2 * np.pi * 3380 * t) * np.exp(-t / 0.02) * 0.03
    return B._lead(out * 0.65)


def breaker(seed):
    """a breaker tripping: a firm snap and a low thump"""
    n = B.n_of(0.45)
    out = np.zeros(n)
    c = _click(seed, 1.5, hi=(1700, 2100), lo=(480, 560), dec=0.005)
    out[:len(c)] += c
    out += _thump(n, 120, 70, 0.07, 0.8)
    return B._lead(out * 0.6)


def relay(seed):
    """one relay pulling in"""
    return _click(seed, 0.8)


def relays(seed, dur=0.6, rate=24.0):
    """a burst of relay clicks (lamps lighting in numbers): a quick swell, then thinning"""
    dur = float(np.clip(dur, 0.15, 4.0)); rate = float(np.clip(rate, 6.0, 40.0))
    out = _scatter(seed, dur, rate, amp_fn=lambda u: min(1.0, 0.4 + 2.0 * u) * (1.0 - 0.5 * u))
    return _lp(out, 3600) * 0.5


def cascade(seed, dur=0.6):
    """(finale) the whole board's relays pulling in: a dense swell of clicks with a soft low bloom under it"""
    dur = float(np.clip(dur, 0.3, 2.0))
    out = _scatter(seed, dur, 70.0, amp_fn=lambda u: np.sin(np.pi * min(1.0, u * 1.2)) ** 0.7, jitter=0.9)
    n = len(out); t = _t(n)
    out += np.sin(2 * np.pi * 110 * t) * B.envelope([(0, 0), (0.4, 1), (1, 0)], n) * 0.05
    return _lp(out, 3400) * 0.45


def _fall(seed, k, gap, amp):
    n = B.n_of(gap * k + 0.3); out = np.zeros(n)
    for i in range(k):
        c = _click(seed * 7 + i, amp * (1.0 - 0.18 * i), hi=(1100, 1500), lo=(300, 380), dec=0.005)
        s = B.n_of(gap * i * (1 + 0.15 * i))
        out[s:s + len(c)] += c[: n - s]
    return out


def dropout(seed):
    """6A's 'disrupted': relays dropping out, a falling cluster of clicks over a low thud, then nothing"""
    out = _fall(seed, 5, 0.045, 1.0)
    n = len(out)
    out += _thump(n, 110, 55, 0.09, 0.55)
    return _lp(out, 3000) * 0.6


def dropall(seed):
    """(finale) the board going dark on 'Ten': a softer falling cluster"""
    return _lp(_fall(seed, 6, 0.06, 0.6), 2800) * 0.5


def lampk(seed):
    """a lamp cap lighting on a strip: a very soft relay tick"""
    return _click(seed, 0.45)


def tap(seed):
    """a soft tap on Bakelite"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.14); t = _t(n)
    out = _thump(n, rng.uniform(260, 300), 180, 0.018, 0.55)
    out += np.sin(2 * np.pi * rng.uniform(1100, 1300) * t) * np.exp(-t / 0.008) * 0.08
    return out


def plug(seed):
    """a brass plug seated in a jack: a short metal scrape, then a solid click"""
    n = B.n_of(0.32); out = np.zeros(n)
    sc = B.n_of(0.11)
    out[:sc] += B.band_noise(sc, 900, 3200, B.envelope([(0, 0), (0.3, 0.8), (1, 0.3)], sc), seed=seed, tilt=-0.4) * 0.12
    c = _click(seed + 1, 1.2, hi=(1300, 1700), lo=(420, 500), dec=0.006)
    s = B.n_of(0.1)
    out[s:s + len(c)] += c[: n - s]
    out[s:] += _thump(n - s, 200, 140, 0.02, 0.3)
    return B._lead(_lp(out, 3600) * 0.7)


def cardslide(seed):
    """a card sliding into a chrome holder: a soft paper slide and a small stop"""
    n = B.n_of(0.42)
    out = B.band_noise(n, 500, 2600, B.envelope([(0, 0), (0.25, 0.7), (0.75, 0.5), (0.8, 0), (1, 0)], n), seed=seed, tilt=-0.5) * 0.28
    s = B.n_of(0.33)
    out[s:] += _thump(n - s, 230, 170, 0.015, 0.35)
    return out


def lever(seed):
    """a lever key thrown: a firm sprung clack and a small metallic ring (under 3 kHz)"""
    n = B.n_of(0.4)
    out = _thump(n, 230, 140, 0.025, 0.7) + B.hit(n, 600, 2600, 0.006, seed) * 0.4
    out += _metal(n, ((960, 0.07, 0.08), (1530, 0.04, 0.05), (2210, 0.02, 0.03)), seed + 1)
    return B._lead(_lp(out, 3500) * 0.7)


def tele(seed):
    """a teleprinter's clatter as a row types on: hammer strikes at about 14 a second for 0.45 s, low-passed"""
    out = _scatter(seed, 0.45, 14.0, click=lambda s_, a: _click(s_, a, hi=(1100, 1500), lo=(300, 360), dec=0.004),
                   jitter=0.25)
    n = len(out)
    out += B.band_noise(n, 150, 700, B.envelope([(0, 0), (0.1, 1), (0.9, 1), (1, 0)], n), seed=seed + 9) * 0.03
    return _lp(out, 3000) * 0.5


def meter(seed, dur=2.0):
    """the call meter's drums ticking: soft woody ticks, eight a second"""
    dur = float(np.clip(dur, 0.3, 6.0))
    n = B.n_of(dur + 0.1); out = np.zeros(n)
    k, at = 0, 0.0
    while at <= dur:
        s = B.n_of(at); c = _wclick(seed * 17 + k, 0.8 if k % 2 else 1.0)
        out[s:s + len(c)] += c[: n - s]
        at += 1.0 / 8.0; k += 1
    env = np.minimum(1.0, np.arange(n) / B.n_of(0.25)) * np.clip((n - np.arange(n)) / B.n_of(0.3), 0, 1)
    return out * env * 0.55


def buzz(seed, dur=1.5):
    """a faulty lamp's faint electrical buzz: 100 Hz with low harmonics, gated like the flicker"""
    dur = float(np.clip(dur, 0.2, 4.0))
    n = B.n_of(dur); t = _t(n)
    x = sum(np.sin(2 * np.pi * 100 * k * t) / k for k in range(1, 9))
    x = _lp(x, 1400)
    tt = t + seed * 0.37
    s = np.sin(tt * 31.0) * np.sin(tt * 7.7 + 1.3) + 0.35 * np.sin(tt * 53.0)
    gate = np.where(s > 0.15, 1.0, np.where(s > -0.4, 0.25, 0.0))
    gate = np.convolve(gate, np.ones(240) / 240, mode="same")
    env = np.minimum(1.0, t / 0.2) * np.clip((dur - t) / 0.3, 0, 1)
    return x * gate * env * 0.18


def hum(seed):
    """the exchange's low hum under a glide: 50 Hz and low harmonics swelling briefly, a whisper of relays far off"""
    n = B.n_of(0.9); t = _t(n)
    env = B.envelope([(0, 0), (0.4, 1), (1, 0)], n) ** 1.4
    x = (np.sin(2 * np.pi * 100 * t) * 0.5 + np.sin(2 * np.pi * 150 * t) * 0.3 + np.sin(2 * np.pi * 200 * t) * 0.15
         + np.sin(2 * np.pi * 300 * t) * 0.06)
    x += B.band_noise(n, 120, 500, np.ones(n), seed=seed, tilt=-0.8) * 0.25
    r = _scatter(seed, 0.8, 10.0, amp_fn=lambda u: 0.25)[:n]
    x[:len(r)] += _lp(r, 1500)
    return x * env * 0.45


def bell(seed):
    """an exchange bell's single soft strike: inharmonic gong partials, all under 4 kHz, a long gentle decay"""
    n = B.n_of(2.2); t = _t(n)
    out = np.zeros(n)
    for f, a, d in ((740, 0.30, 1.1), (1480, 0.08, 0.7), (2010, 0.10, 0.5), (2620, 0.05, 0.35), (3270, 0.02, 0.2)):
        out += np.sin(2 * np.pi * f * t + 0.4) * np.exp(-t / d) * a
    return out * np.minimum(1.0, t / 0.004) * 0.6


def marker(seed):
    """a highlighter stroke: a soft felt swipe (800-3000 Hz)"""
    n = B.n_of(0.34)
    return B._lead(B.band_noise(n, 800, 3000, B.envelope([(0, 0), (0.3, 0.9), (1, 0)], n) ** 1.4, seed=seed, tilt=-0.3) * 0.26)


def pen(seed):
    """a bracket drawn on: a soft grainy pen line (low-passed)"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.45)
    grain = (rng.random(n) < 0.07).astype(float) * 0.5 + 0.5
    env = B.envelope([(0, 0), (0.12, 1.0), (0.85, 0.8), (1, 0)], n)
    return B._lead(B.band_noise(n, 1000, 2800, env * grain, seed=seed, tilt=-0.5) * 0.2)


def slide(seed):
    """an enamel tag wiped in: a short soft brush"""
    n = B.n_of(0.32)
    return B.band_noise(n, 300, 1700, B.envelope([(0, 0), (0.35, 0.8), (0.8, 0.5), (1, 0)], n), seed=seed, tilt=-0.6) * 0.34


def riser(seed, dur=2.0):
    """the lift-off: a very soft low swell (no bright noise)"""
    dur = float(np.clip(dur, 0.5, 4.0))
    n = B.n_of(dur); t = _t(n)
    env = (t / dur) ** 2 * np.clip((dur + 0.05 - t) / 0.25, 0, 1)
    x = B.band_noise(n, B.sweep(120, 260, n), B.sweep(500, 1200, n), env, seed=seed, tilt=-0.7) * 0.35
    x += np.sin(2 * np.pi * np.cumsum(B.sweep(70, 110, n)) / B.SR) * env * 0.12
    return x


B.SOUNDS.update(shutter=shutter, stamp=stamp, breaker=breaker, relay=relay, relays=relays, cascade=cascade, dropall=dropall,
                dropout=dropout, lampk=lampk, tap=tap, plug=plug, cardslide=cardslide, lever=lever, tele=tele, meter=meter,
                buzz=buzz, hum=hum, bell=bell, marker=marker, pen=pen, slide=slide, riser=riser)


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
