"""The film's sound-effects track: the skill's build_sfx.py synthesis (read-only, imported) plus THE SITE MODEL's own sounds,
all synthesised (nothing to license), kept small and soft:
    laser    a short laser-engraver hiss: a thin bright hiss with a faint whine and a tiny tick at its start (U plates)
    clack    one basswood block set down: a short hollow wooden knock (a small resonance near 1.1-1.6 kHz) and a soft thud
    clacks   a short settling run of wooden clacks (blocks set down one by one, models, figures)
    lift     blocks lifted off a row: a light wooden tick and a soft card brush
    thud     a grey-card weight set down: a muffled low thud
    card     a sheet of card or foam board slid into place: a short soft brush (low-mid noise)
    pencil   a pencil line drawn: a light graphite scratch (grainy, 2-6 kHz, very soft)
    marker   a highlighter stroke: a soft felt squeak-free swipe
    winch    the model crane's winch: a small geared whirr rising, a click at the stop
    till     an adding machine's dot-matrix chatter: a short burst of tiny needle clicks and a paper advance
    liner    a line-marking roll: a small wheel rolling with a soft spray hiss
    punch    a ticket punch: a crisp metal click and the paper disc's tiny flick
    toycar   a toy car's roll: small wheels on card, a soft rising rumble
    pop      a soft pop as a label lights (low, round)
    roll     the camera gliding over the model (the lead van): a soft rubber-tyre roll, low and brief
    glint    (finale) a soft run of high-mid glints as the light runs the route
    riser    the skill's, for the lift-off (soft)

    python3 .claude/skills/cinematic-film/scripts/render.py --project films/L027_mcdonalds --cues   # finale._sound
    python3 films/L027_mcdonalds/make_sfx.py                                                     # -> audio/sfx.wav

Before it writes the track, a guard turns down any cue that would sit under a spoken word with less than 8 dB of margin in
the voice's 1-4 kHz band, counting the ducked score of the last mix (audio/mix_music.wav) too (sfx_cues_final.json keeps
the gains used). (build_sfx.py alone refuses these cue kinds, and tools/film_build.sh ... final would drop the score:
STATE.md "Done (stage 4)" has the commands.)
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


def laser(seed):
    """a short laser-engraver hiss: band noise 5-9 kHz swelling over 0.35 s, a faint whine (3.2 kHz) and a start tick"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.42); t = _t(n)
    env = B.envelope([(0, 0), (0.08, 0.8), (0.7, 1.0), (1, 0)], n)
    out = B.band_noise(n, 5000, 9000, env, seed=seed, tilt=0.1) * 0.42
    out += np.sin(2 * np.pi * (3150 + 40 * np.sin(2 * np.pi * 7 * t)) * t) * env * 0.05
    out += B.hit(n, 3000, 9000, 0.002, seed + 3) * 0.25
    out *= 1 + 0.25 * np.sin(2 * np.pi * rng.uniform(55, 70) * t)
    return B._lead(out * 0.6)


def clack(seed):
    """one basswood block set down: a hollow wooden knock (two damped resonances) and a soft low thud"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.12); t = _t(n)
    f1 = rng.uniform(1050, 1350)
    out = np.sin(2 * np.pi * f1 * t) * np.exp(-t / 0.014) * 0.55
    out += np.sin(2 * np.pi * f1 * 1.62 * t) * np.exp(-t / 0.008) * 0.22
    out += np.sin(2 * np.pi * B.sweep(210, 140, n) * t) * np.exp(-t / 0.022) * 0.45
    out += B.hit(n, 1500, 5000, 0.0015, seed + 7) * 0.25
    return B._lead(out * 0.6)


def clacks(seed):
    """a short settling run of wooden clacks (decelerating, softer)"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.85); out = np.zeros(n)
    at = 0.0
    for k in range(7):
        s = B.n_of(at)
        if s >= n:
            break
        c = clack(seed * 13 + k)
        out[s:s + len(c)] += c[: n - s] * (1 - k / 9)
        at += 0.07 + 0.018 * k + rng.uniform(0, 0.015)
    return out * 0.8


def lift(seed):
    """blocks lifted off a row: a light wooden tick and a soft card brush"""
    n = B.n_of(0.4)
    out = B.band_noise(n, 400, 2200, B.envelope([(0, 0), (0.2, 0.7), (1, 0)], n), seed=seed, tilt=-0.4) * 0.35
    c = clack(seed + 5)
    out[:len(c)] += c * 0.6
    return out


def thud(seed):
    """a grey-card weight set down: a muffled low thud with a little card rattle"""
    n = B.n_of(0.22); t = _t(n)
    out = np.sin(2 * np.pi * B.sweep(120, 70, n) * t) * np.exp(-t / 0.05) * 0.8
    out += B.band_noise(n, 300, 1400, np.exp(-t / 0.03), seed=seed) * 0.2
    return B._lead(out * 0.7)


def card(seed):
    """a sheet of card slid into place: a short soft brush (300-1800 Hz) with a gentle swell"""
    n = B.n_of(0.38)
    return B.band_noise(n, 300, 1800, B.envelope([(0, 0), (0.35, 0.8), (0.8, 0.5), (1, 0)], n), seed=seed, tilt=-0.6) * 0.45


def pencil(seed):
    """a pencil line: a light graphite scratch (grainy band noise 2-6 kHz), short and soft"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.45); t = _t(n)
    grain = (rng.random(n) < 0.08).astype(float) * 0.5 + 0.5
    env = B.envelope([(0, 0), (0.15, 1.0), (0.85, 0.8), (1, 0)], n)
    return B._lead(B.band_noise(n, 2000, 6000, env * grain, seed=seed, tilt=-0.2) * 0.28)


def marker(seed):
    """a highlighter stroke: a soft felt swipe (800-3500 Hz), short"""
    n = B.n_of(0.36)
    return B._lead(B.band_noise(n, 800, 3500, B.envelope([(0, 0), (0.3, 0.9), (1, 0)], n) ** 1.4, seed=seed, tilt=-0.3) * 0.32)


def winch(seed):
    """the model crane's winch: a small geared whirr (a buzz at about 28 teeth a second, filtered) rising, a click at the stop"""
    n = B.n_of(0.9); t = _t(n)
    rate = B.sweep(24, 32, n)
    ph = np.cumsum(rate) / B.SR
    teeth = (np.mod(ph, 1.0) < 0.12).astype(float)
    body = B.band_noise(n, 500, 2500, np.ones(n), seed=seed) * teeth
    body = np.convolve(body, np.ones(12) / 12, mode="same")
    hum = np.sin(2 * np.pi * B.sweep(180, 230, n) * t) * 0.15
    env = B.envelope([(0, 0), (0.1, 0.8), (0.85, 1.0), (1, 0)], n)
    out = (body * 1.6 + hum) * env * 0.45
    c = clack(seed + 3)
    s = B.n_of(0.82)
    out[s:s + len(c)] += c[: n - s] * 0.5
    return B._lead(out)


def till(seed):
    """an adding machine printing a line: a quick burst of tiny dot-matrix needle clicks, then a short paper advance"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.42); out = np.zeros(n)
    at = 0.0
    while at < 0.24:
        m = B.n_of(0.006); s = B.n_of(at)
        out[s:s + m] += B.hit(m, 2500, 6500, 0.0012, int(at * 1e4) + seed)[: n - s] * (0.5 + 0.3 * rng.random())
        at += rng.uniform(0.010, 0.018)
    k = B.n_of(0.12); s = B.n_of(0.27)
    out[s:s + k] += B.band_noise(k, 300, 1500, B.envelope([(0, 0), (0.3, 0.6), (1, 0)], k), seed=seed + 9)[: n - s] * 0.4
    return B._lead(out * 0.55)


def liner(seed):
    """a line-marking roll: a small wheel rolling (a low ticking rumble) with a soft spray hiss over it"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.7); t = _t(n)
    env = B.envelope([(0, 0), (0.12, 0.9), (0.85, 0.8), (1, 0)], n)
    rumble = B.band_noise(n, 120, 600, env, seed=seed, tilt=-0.5) * (1 + 0.5 * np.sin(2 * np.pi * rng.uniform(14, 18) * t))
    spray = B.band_noise(n, 2500, 6500, env, seed=seed + 1, tilt=0.0) * 0.22
    return B._lead((rumble * 0.5 + spray) * 0.6)


def punch(seed):
    """a ticket punch: a crisp metal click (3-5 kHz ring) over a short low thunk, and the paper disc's tiny flick"""
    n = B.n_of(0.2); t = _t(n)
    out = np.sin(2 * np.pi * 3600 * t) * np.exp(-t / 0.006) * 0.4 + np.sin(2 * np.pi * 5200 * t) * np.exp(-t / 0.004) * 0.25
    out += np.sin(2 * np.pi * B.sweep(260, 160, n) * t) * np.exp(-t / 0.02) * 0.5
    f = B.hit(B.n_of(0.01), 3000, 8000, 0.002, seed)
    s = B.n_of(0.09)
    out[s:s + len(f)] += f * 0.3
    return B._lead(out * 0.6)


def toycar(seed):
    """a toy car's roll: small wheels on card, a soft rumble rising and passing"""
    rng = np.random.default_rng(seed)
    n = B.n_of(1.4); t = _t(n)
    env = B.envelope([(0, 0), (0.15, 0.6), (0.6, 1.0), (1, 0)], n)
    out = B.band_noise(n, B.sweep(150, 260, n), B.sweep(700, 1300, n), env, seed=seed, tilt=-0.4) * 0.5
    out *= 1 + 0.35 * np.sin(2 * np.pi * B.sweep(9, 16, n) * t + rng.uniform(0, 6))
    return out * 0.6


def pop(seed):
    """a soft pop as a label lights: a round low puff (a sine 300 -> 170 Hz) with a breath of noise"""
    n = B.n_of(0.14); t = _t(n)
    out = np.sin(2 * np.pi * B.sweep(300, 170, n) * t) * np.exp(-t / 0.028) * 0.7
    out += B.band_noise(n, 200, 1200, np.exp(-t / 0.015), seed=seed) * 0.15
    return out


def roll(seed):
    """the camera gliding over the model: a soft rubber-tyre roll (low, a gentle swell and fade)"""
    n = B.n_of(0.75)
    env = B.envelope([(0, 0), (0.45, 1), (1, 0)], n) ** 1.5
    return B.band_noise(n, B.sweep(120, 220, n), B.sweep(900, 1500, n), env, seed=seed, tilt=-0.7) * 0.6


def glint(seed):
    """(finale) a soft run of high-mid glints (2.2-3.6 kHz) as the light runs the route"""
    rng = np.random.default_rng(seed)
    n = B.n_of(2.2); out = np.zeros(n)
    for i in range(18):
        s = B.n_of(i * 0.11 + rng.uniform(0, 0.03)); m = B.n_of(0.18); t = _t(m)
        c = np.sin(2 * np.pi * rng.uniform(2200, 3600) * t) * np.exp(-t / 0.05)
        out[s:s + m] += c[: n - s] * 0.35 * (1 - i / 24)
    return out


B.SOUNDS.update(laser=laser, clack=clack, clacks=clacks, lift=lift, thud=thud, card=card, pencil=pencil, marker=marker,
                winch=winch, till=till, liner=liner, punch=punch, toycar=toycar, pop=pop, roll=roll, glint=glint)


SFX_DB = -8.0                       # the effects bus gain in the mix (mix_soundtrack.py --sfx-db), for the guard below
GUARD_DB = 8.0                      # every word keeps at least this much more voice than effects + score in 1-4 kHz


def _bed(cues, total, gains):
    bed = B.Bed(total)
    for i, c in enumerate(cues):
        fn = B.SOUNDS[c["type"]]
        kw = {"dur": c["dur"]} if "dur" in c and "dur" in inspect.signature(fn).parameters else {}
        sd = c.get("seed", 100 + i)
        bed.add(fn(seed=sd, **kw), max(c["t"], 0), gain=gains[i], pan=((sd * 37) % 11 - 5) / 20)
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
    lens = [len(B.SOUNDS[c["type"]](seed=c.get("seed", 100 + i), **({"dur": c["dur"]} if "dur" in c and "dur" in
                                                       inspect.signature(B.SOUNDS[c["type"]]).parameters else {}))) / B.SR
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
