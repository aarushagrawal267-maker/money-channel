"""The film's sound-effects track: the skill's build_sfx.py synthesis (read-only, imported) plus this board's own sounds,
all synthesised (nothing to license):
    blip    a soft electronic tick: a message bead running a trace (a short sine ping with a faint digital edge)
    clink   a gold pad landing: a small, bright metal clink (inharmonic partials, a quick decay)
    clinks  a run of clinks that settles, for a grid of pads filling gold (replaces the engine's 'ticks' on pads)
    chirp   a card tap: two quick rising tones, like a contactless reader answering
    relay   a relay clicking over in the turns (a sharp contact click, a low thunk, a small bounce)

    python3 .claude/skills/cinematic-film/scripts/render.py --project films/L025_credit_cards_business --cues
    python3 films/L025_credit_cards_business/make_sfx.py                                   # -> audio/sfx.wav

Before it writes the track, a guard turns down any cue that would sit under a spoken word with less than 8 dB of
margin in the voice's band (sfx_cues_final.json keeps the gains used).

(build_sfx.py alone refuses these cue kinds, and tools/film_build.sh ... final would drop the score: STATE.md "Done (stage 4)"
has the commands.)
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


def blip(seed):
    """a soft electronic tick: a sine at 3.6-4.2 kHz (above the voice's presence band), 35 ms, a faint octave and noise edge"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.06); t = _t(n)
    f = rng.uniform(3600, 4200)
    env = np.exp(-t / 0.012) * np.minimum(1.0, t / 0.0015)
    out = (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 2 * f * t + 0.4)) * env
    out += B.band_noise(n, 3000, 9000, env * 0.15, seed=seed)
    return B._lead(out * 0.6)


def clink(seed):
    """a gold pad landing: three inharmonic partials of a small plate (4.2-10 kHz), 90 ms, and a short click"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.18); t = _t(n)
    f0 = rng.uniform(4200, 4800)
    out = np.zeros(n)
    for r, a, d in ((1.0, 1.0, 0.05), (1.47, 0.6, 0.035), (2.09, 0.35, 0.022)):
        out += a * np.exp(-t / d) * np.sin(2 * np.pi * f0 * r * t + rng.uniform(0, 6.28))
    out *= np.minimum(1.0, t / 0.001)
    out[:B.n_of(0.004)] += B.hit(B.n_of(0.004), 4000, 12000, 0.0015, seed + 3)[:B.n_of(0.004)] * 0.4
    return B._lead(out * 0.45)


def clinks(seed):
    """a run of small clinks that settles (decelerating, getting softer): a grid of pads filling"""
    rng = np.random.default_rng(seed)
    n = B.n_of(1.0); out = np.zeros(n)
    at = 0.0
    for k in range(11):
        s = B.n_of(at)
        if s >= n:
            break
        c = clink(seed * 13 + k)
        g = 0.9 * (1 - k / 13)
        out[s:s + len(c)] += c[: n - s] * g
        at += 0.035 + 0.009 * k + rng.uniform(0, 0.01)
    return out * 0.8


def chirp(seed):
    """a card tap: two quick rising tones (2.6 -> 3.2 kHz, then 3.2 -> 3.9 kHz), 60 ms each, soft"""
    out = np.zeros(B.n_of(0.2))
    for k, (f0, f1) in enumerate(((2600, 3200), (3200, 3900))):
        n = B.n_of(0.06); t = _t(n)
        ph = 2 * np.pi * np.cumsum(B.sweep(f0, f1, n)) / B.SR
        env = np.sin(np.pi * np.minimum(1.0, t / 0.06)) ** 1.5
        s = B.n_of(0.075 * k)
        out[s:s + n] += np.sin(ph) * env * (0.8 if k == 0 else 1.0)
    return B._lead(out * 0.45)


def relay(seed):
    """a relay clicking over: a sharp contact click, a low thunk under it, a small bounce 9 ms later"""
    n = B.n_of(0.12); t = _t(n); out = np.zeros(n)
    c = B.hit(B.n_of(0.01), 2500, 9000, 0.0012, seed)
    out[:len(c)] += c
    out += np.sin(2 * np.pi * B.sweep(190, 120, n) * t) * np.exp(-t / 0.018) * 0.6
    b = B.hit(B.n_of(0.008), 2000, 7000, 0.001, seed + 1) * 0.45
    s = B.n_of(0.009)
    out[s:s + len(b)] += b
    return B._lead(out * 0.7)


B.SOUNDS.update(blip=blip, clink=clink, clinks=clinks, chirp=chirp, relay=relay)


SFX_DB = -8.0                       # the effects bus gain in the mix (mix_soundtrack.py --sfx-db), for the guard below
GUARD_DB = 8.0                      # every word keeps at least this much more voice than effects in 1-4 kHz


def _bed(cues, total, gains):
    bed = B.Bed(total)
    for i, c in enumerate(cues):
        fn = B.SOUNDS[c["type"]]
        kw = {"dur": c["dur"]} if "dur" in c and "dur" in inspect.signature(fn).parameters else {}
        bed.add(fn(seed=100 + i, **kw), max(c["t"], 0), gain=gains[i], pan=((i * 37) % 11 - 5) / 20)
    return bed


def _band(x):
    if len(x) < 64:
        return 1e-12
    F = np.fft.rfft(x * np.hanning(len(x))); f = np.fft.rfftfreq(len(x), 1 / 16000)
    return float((np.abs(F[(f >= 1000) & (f <= 4000)]) ** 2).sum()) + 1e-12


def guard(cues, total):
    """The voice always wins: render the effects as the mix will hear them (Bed.render's peak normalisation, then the
    bus gain), compare every spoken word (audio/words.json) with the effects in the voice's 1-4 kHz band over the same
    span, and turn down the cues that sound under a word that keeps less than GUARD_DB of margin; repeat. Returns gains."""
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
    stem = HERE / "audio" / "mix_music.wav"                           # the ducked score of the last mix (needs only voice + score)
    if stem.exists():
        mp = subprocess.run(["ffmpeg", "-v", "error", "-i", str(stem), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                            capture_output=True, check=True).stdout
        mu = np.frombuffer(mp, np.float32)
        music[:min(len(mu), len(music))] = mu[:len(music)]
    lens = [len(B.SOUNDS[c["type"]](seed=100 + i, **({"dur": c["dur"]} if "dur" in c and "dur" in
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
            gains[i] = max(0.04, gains[i] * 0.72)
        if not hit:
            break
        print(f"guard pass {it + 1}: {len(bad)} words under {GUARD_DB:.0f} dB; {len(hit)} cues turned down")
    return gains


def main():
    path = HERE / "sfx_cues.json"
    cues_doc = json.loads(path.read_text())
    cues, total = cues_doc["cues"], cues_doc["duration"]
    unknown = sorted({c["type"] for c in cues} - B.SOUNDS.keys())
    if unknown:
        sys.exit(f"unknown cue kinds: {unknown}")
    gains = guard(cues, total)
    changed = sum(1 for c, g in zip(cues, gains) if abs(c.get("gain", 1.0) - g) > 1e-9)
    for c, g in zip(cues, gains):
        c["gain"] = round(g, 4)
    (HERE / "sfx_cues_final.json").write_text(json.dumps({"duration": total, "cues": cues, "guarded": changed}, indent=1))
    out = HERE / "audio" / "sfx.wav"
    _bed(cues, total, gains).render(out)
    kinds = {}
    for c in cues:
        kinds[c["type"]] = kinds.get(c["type"], 0) + 1
    print(f"sfx: {out}  ({len(cues)} cues, {changed} turned down by the guard, {total:.1f}s)  " +
          ", ".join(f"{k} {v}" for k, v in sorted(kinds.items())))


if __name__ == "__main__":
    main()
