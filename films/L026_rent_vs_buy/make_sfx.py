"""The film's sound-effects track: the skill's build_sfx.py synthesis (read-only, imported) plus THE QUILT's own sounds,
all synthesised (nothing to license), kept small and soft, most of their energy above the voice's presence band:
    thread   a thread drawn through cloth: an airy rising hiss (3.5-9 kHz) and a tiny tug at its end (stitches sewn)
    button   one sewing button set down: a small hollow click (horn / bone, 3.4-4.4 kHz) with a soft body
    buttons  a short settling run of button clicks (buttons sewn onto a grid, or dropped into a pocket)
    snip     a pair of dressmaker's scissors: two quick metallic snips (money cut out: buttons going missing, patches cut)
    thimble  a thimble tapping a needle home: a small bright tink over a soft wooden knock (a payoff embroidered)
    pin      a pin pushed into a tape: a tiny high tick and a soft fabric "thup"
    dial     a sewing-machine dial turned: four quick ratchet clicks, slowing
    felt     a soft felt pop: a muffled low puff (a label, a house, a block lit)
    cloth    a piece of cloth sliding into place (low and soft)
    swish    the camera gliding over the quilt: a soft fabric swish
    shimmer  (finale) a soft run of high glints as the light runs the thread
    riser    the skill's, for the lift-off (soft)

    python3 .claude/skills/cinematic-film/scripts/render.py --project films/L026_rent_vs_buy --cues   # finale._sound
    python3 films/L026_rent_vs_buy/make_sfx.py                                                     # -> audio/sfx.wav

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


def thread(seed):
    """a thread drawn through cloth: band noise 3.5-9 kHz rising in, a soft scrape texture, a little tug (180 Hz) at the end"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.42); t = _t(n)
    env = B.envelope([(0, 0), (0.55, 1.0), (0.82, 0.7), (1, 0)], n) ** 1.3
    grain = 1 + 0.35 * np.sin(2 * np.pi * rng.uniform(40, 60) * t)
    out = B.band_noise(n, B.sweep(3500, 4600, n), B.sweep(7000, 9500, n), env * grain, seed=seed, tilt=0.2) * 0.5
    k = B.n_of(0.06); s = B.n_of(0.34)
    tug = np.sin(2 * np.pi * B.sweep(210, 150, k) * _t(k)) * np.exp(-_t(k) / 0.018) * 0.35
    out[s:s + k] += tug[: n - s]
    return B._lead(out)


def button(seed):
    """one button set down: a short click with a hollow resonance (3.4-4.4 kHz) and a soft low body"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.07); t = _t(n)
    f = rng.uniform(3400, 4400)
    out = np.sin(2 * np.pi * f * t + rng.uniform(0, 6.28)) * np.exp(-t / 0.008) * 0.55
    out += np.sin(2 * np.pi * f * 1.48 * t) * np.exp(-t / 0.005) * 0.25
    out += np.sin(2 * np.pi * rng.uniform(900, 1100) * t) * np.exp(-t / 0.006) * 0.12
    c = B.hit(B.n_of(0.004), 4000, 11000, 0.0012, seed + 5)
    out[:len(c)] += c * 0.35
    return B._lead(out * 0.6)


def buttons(seed):
    """a short settling run of button clicks (decelerating, getting softer)"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.9); out = np.zeros(n)
    at = 0.0
    for k in range(9):
        s = B.n_of(at)
        if s >= n:
            break
        c = button(seed * 17 + k)
        out[s:s + len(c)] += c[: n - s] * 0.9 * (1 - k / 11)
        at += 0.045 + 0.012 * k + rng.uniform(0, 0.012)
    return out * 0.8


def snip(seed):
    """dressmaker's scissors: two quick metallic snips (4.5-7 kHz ring over a short noise shear), the second softer"""
    rng = np.random.default_rng(seed)
    out = np.zeros(B.n_of(0.2))
    for k, g in ((0, 1.0), (1, 0.6)):
        n = B.n_of(0.06); t = _t(n)
        f = rng.uniform(4600, 6200)
        s_ = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.007) * 0.5 + np.sin(2 * np.pi * f * 1.37 * t) * np.exp(-t / 0.004) * 0.3
        s_ += B.band_noise(n, 3800, 11000, np.exp(-t / 0.006), seed=seed + k) * 0.6
        st = B.n_of(0.085 * k)
        out[st:st + n] += s_ * g
    return B._lead(out * 0.55)


def thimble(seed):
    """a thimble tapping the needle home: a small bright tink (inharmonic partials 3.1-7.4 kHz) over a soft wooden knock"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.32); t = _t(n)
    f0 = rng.uniform(3100, 3300)
    out = np.zeros(n)
    for r, a, d in ((1.0, 0.6, 0.07), (1.59, 0.4, 0.05), (2.35, 0.22, 0.03)):
        out += a * np.exp(-t / d) * np.sin(2 * np.pi * f0 * r * t + rng.uniform(0, 6.28))
    out += np.sin(2 * np.pi * B.sweep(150, 110, n) * t) * np.exp(-t / 0.035) * 0.55            # the knock under it
    out += B.hit(n, 600, 2500, 0.01, seed + 2) * 0.2
    out *= np.minimum(1.0, t / 0.0008)
    return B._lead(out * 0.5)


def pin(seed):
    """a pin pushed into a tape: a tiny high tick (5-9 kHz) and a soft low 'thup' of fabric"""
    n = B.n_of(0.09); t = _t(n)
    out = B.hit(n, 5000, 10000, 0.0025, seed) * 0.5
    out += np.sin(2 * np.pi * B.sweep(240, 160, n) * t) * np.exp(-t / 0.02) * 0.35
    return B._lead(out * 0.6)


def dial(seed):
    """a sewing-machine dial turned: four quick ratchet clicks (3.8-6 kHz), slowing"""
    rng = np.random.default_rng(seed)
    out = np.zeros(B.n_of(0.42))
    at = 0.0
    for k in range(4):
        n = B.n_of(0.02); t = _t(n)
        c = np.sin(2 * np.pi * rng.uniform(3800, 4600) * t) * np.exp(-t / 0.003) * 0.5 + B.hit(n, 4500, 9000, 0.0015, seed + k) * 0.5
        s = B.n_of(at)
        out[s:s + n] += c * (1 - 0.12 * k)
        at += 0.06 + 0.025 * k
    return B._lead(out * 0.6)


def felt(seed):
    """a soft felt pop: a muffled low puff (a sine 230 -> 140 Hz) with a breath of low noise"""
    n = B.n_of(0.16); t = _t(n)
    out = np.sin(2 * np.pi * B.sweep(230, 140, n) * t) * np.exp(-t / 0.03) * 0.7
    out += B.band_noise(n, 150, 900, np.exp(-t / 0.02), seed=seed) * 0.18
    return out


def cloth(seed):
    """a piece of cloth sliding into place: low soft noise (250-1400 Hz) with a gentle swell"""
    n = B.n_of(0.55)
    return B.band_noise(n, 250, 1400, B.envelope([(0, 0), (0.3, 0.8), (0.75, 0.6), (1, 0)], n), seed=seed, tilt=-0.6) * 0.55


def swish(seed):
    """the camera gliding over the quilt: a soft fabric swish (its band moving up, most of it above 2.5 kHz)"""
    n = B.n_of(0.55)
    return B.band_noise(n, B.sweep(500, 2500, n), B.sweep(2600, 7500, n), B.envelope([(0, 0), (0.45, 1), (1, 0)], n) ** 1.6,
                        seed=seed, tilt=-0.2) * 0.7


def shimmer(seed):
    """(finale) a soft run of high glints (4.2-7 kHz) as the light runs the thread"""
    rng = np.random.default_rng(seed)
    n = B.n_of(1.6); out = np.zeros(n)
    for i in range(16):
        s = B.n_of(i * 0.085 + rng.uniform(0, 0.03)); m = B.n_of(0.16); t = _t(m)
        c = np.sin(2 * np.pi * rng.uniform(4200, 7000) * t) * np.exp(-t / 0.04)
        out[s:s + m] += c[: n - s] * 0.4 * (1 - i / 20)
    return out


B.SOUNDS.update(thread=thread, button=button, buttons=buttons, snip=snip, thimble=thimble, pin=pin, dial=dial, felt=felt,
                cloth=cloth, swish=swish, shimmer=shimmer)


SFX_DB = -8.0                       # the effects bus gain in the mix (mix_soundtrack.py --sfx-db), for the guard below
GUARD_DB = 8.0                      # every word keeps at least this much more voice than effects + score in 1-4 kHz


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
