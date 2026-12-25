"""The film's sound-effects track: the skill's build_sfx.py synthesis (read-only, imported) plus THE PATTERN BENCH's own
sounds, all synthesised (nothing to license), kept small and soft:
    die      a brass die pressed into a leather tag: a low thunk, a short dull metal ring, the press's chunk (U tags, brand tag)
    stamp    a rubber ink stamp: a soft thump and a rubbery slap
    tap      a soft mallet tap on leather (labels lit, chips, the seats, the J numerals)
    mallet   a heavier mallet tap on leather (the closing line)
    snap     a leather tag snapped into place: a quick slap and a small flex
    studs    rubber studs set down one by one: a decelerating run of soft rubber thups (stud sheets, pair icons)
    flick    studs that travel: soft rubber flicks, one per stud
    slide    a card or plate slid on leather: a short soft brush
    peel     the rubber sheet peeled off the waffle iron: a sticky, grainy tear
    tumble   studs breaking off and falling: a few soft rubber bounces
    punch    an awl punch through rubber: a crisp small click over a short thunk
    snip     the round knife cutting thread: a quick bright slice
    zip      a harness needle pulling waxed thread through leather: a short grainy zip, a small tug at its end
    stitches a run of short zips, one per stitch (the stitch row)
    ting     the plain gold ring: a soft metallic ting (partials under 4 kHz)
    knock    the judge's gavel: a wooden knock
    clunk    the waffle iron's lid: a heavier metal clunk
    pour     liquid urethane poured: a soft viscous glug
    pencil   a pencil line on manila: a light graphite scratch
    marker   a highlighter stroke: a soft felt swipe
    glide    the camera gliding along the seam (the needle leading): a soft thread drawn through leather, low and brief
    seamrun  (finale) a long soft thread drawn the length of the seam as the light runs it
    riser    the skill's, for the lift-off (soft)

    python3 .claude/skills/cinematic-film/scripts/render.py --project films/L028_nike --cues   # chapters/finale._sound
    python3 films/L028_nike/make_sfx.py                                                      # -> audio/sfx.wav

Before it writes the track, a guard turns down any cue that would sit under a spoken word with less than 8 dB of margin in
the voice's 1-4 kHz band, counting the ducked score of the last mix (audio/mix_music.wav) too (sfx_cues_final.json keeps
the gains used). (build_sfx.py alone refuses these cue kinds, and tools/film_build.sh ... final would drop the score and
the end-screen caption placement: STATE.md "Done (stage 4)" has the commands.)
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


def die(seed):
    """a brass die pressed into a leather tag: a low thunk, a dull short metal ring, the press's chunk"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.42); t = _t(n)
    out = _thump(n, 150, 68, 0.07, 0.95)
    for f, a, d in ((rng.uniform(820, 880), 0.16, 0.05), (rng.uniform(1380, 1460), 0.09, 0.035), (2210, 0.04, 0.02)):
        out += np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) * np.exp(-t / d) * a
    out += B.hit(n, 300, 2200, 0.018, seed + 3) * 0.32
    return B._lead(out * 0.65)


def stamp(seed):
    """a rubber ink stamp: a soft thump and a rubbery slap"""
    n = B.n_of(0.2)
    out = _thump(n, 190, 105, 0.04, 0.8) + B.hit(n, 400, 1800, 0.014, seed) * 0.3
    return B._lead(out * 0.6)


def tap(seed):
    """a soft mallet tap on leather: a muted round thump and a breath of leather"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.16)
    out = _thump(n, rng.uniform(210, 240), 150, 0.028, 0.75) + B.hit(n, 300, 1500, 0.008, seed) * 0.16
    return out


def mallet(seed):
    """a heavier mallet tap on leather (the closing line)"""
    n = B.n_of(0.3)
    out = _thump(n, 165, 96, 0.055, 0.85) + B.hit(n, 250, 1200, 0.012, seed) * 0.18
    return B._lead(out)


def snap(seed):
    """a leather tag snapped into place: a quick slap and a small flex"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.16)
    out = B.hit(n, 600, 3200, 0.006, seed) * 0.42 + _thump(n, 230, 170, 0.02, 0.35)
    s = B.n_of(rng.uniform(0.025, 0.04))
    f = B.hit(B.n_of(0.05), 700, 2600, 0.005, seed + 1) * 0.16
    out[s:s + len(f)] += f[: n - s]
    return B._lead(out * 0.8)


def _thup(seed, amp=1.0):
    rng = np.random.default_rng(seed)
    n = B.n_of(0.09)
    return (_thump(n, rng.uniform(240, 290), 170, 0.018, 0.7) + B.hit(n, 300, 1200, 0.007, seed) * 0.22) * amp


def studs(seed, dur=0.6):
    """rubber studs set down one by one: a decelerating run of soft rubber thups"""
    rng = np.random.default_rng(seed)
    dur = float(np.clip(dur, 0.3, 1.1))
    n = B.n_of(dur + 0.15); out = np.zeros(n)
    k, at = 0, 0.0
    while at < dur and k < 9:
        s = B.n_of(at); c = _thup(seed * 13 + k, 1 - k / 12)
        out[s:s + len(c)] += c[: n - s]
        at += dur / 7 * (0.8 + 0.06 * k) + rng.uniform(0, 0.012)
        k += 1
    return out * 0.85


def _fwip(seed, amp=1.0):
    n = B.n_of(0.09)
    env = B.envelope([(0, 0), (0.4, 1.0), (1, 0)], n)
    out = B.band_noise(n, B.sweep(700, 1500, n), B.sweep(1600, 2800, n), env, seed=seed, tilt=-0.3) * 0.28
    c = _thup(seed + 5, 0.4)
    s = B.n_of(0.06)
    out[s:s + len(c)] += c[: n - s]
    return out * amp


def flick(seed, dur=0.5):
    """studs that travel: soft rubber flicks, one per stud over dur"""
    dur = float(np.clip(dur, 0.2, 1.4))
    n = B.n_of(dur + 0.2); out = np.zeros(n)
    m = int(np.clip(round(dur / 0.11), 2, 10))
    for k in range(m):
        s = B.n_of(dur * k / max(1, m - 1)); c = _fwip(seed * 7 + k, 1 - k / (m * 2.2))
        out[s:s + len(c)] += c[: n - s]
    return B._lead(out * 0.8)


def slide(seed):
    """a card or plate slid on leather: a short soft brush"""
    n = B.n_of(0.36)
    return B.band_noise(n, 300, 1700, B.envelope([(0, 0), (0.35, 0.8), (0.8, 0.5), (1, 0)], n), seed=seed, tilt=-0.6) * 0.42


def peel(seed):
    """the rubber sheet peeled off the iron: a sticky, grainy tear"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.55); t = _t(n)
    grain = 0.55 + 0.45 * (rng.random(n) < 0.05)
    env = B.envelope([(0, 0), (0.15, 0.8), (0.8, 1.0), (1, 0)], n)
    out = B.band_noise(n, 500, 2800, env * grain, seed=seed, tilt=-0.2) * 0.35
    return B._lead(out * (1 + 0.3 * np.sin(2 * np.pi * 23 * t)))


def tumble(seed):
    """studs breaking off and falling: a few soft rubber bounces"""
    n = B.n_of(0.8); out = np.zeros(n)
    for k, (at, a) in enumerate(((0.0, 0.9), (0.16, 0.7), (0.3, 0.55), (0.41, 0.4), (0.5, 0.3), (0.57, 0.2))):
        s = B.n_of(at); c = _thup(seed * 11 + k, a)
        out[s:s + len(c)] += c[: n - s]
    return out * 0.8


def punch(seed):
    """an awl punch through rubber: a crisp small click over a short thunk, the disc's flick"""
    n = B.n_of(0.18); t = _t(n)
    out = np.sin(2 * np.pi * 3100 * t) * np.exp(-t / 0.0035) * 0.32 + np.sin(2 * np.pi * 1850 * t) * np.exp(-t / 0.007) * 0.28
    out += _thump(n, 230, 140, 0.016, 0.55)
    f = B.hit(B.n_of(0.012), 1500, 4000, 0.003, seed)
    s = B.n_of(0.07)
    out[s:s + len(f)] += f * 0.18
    return B._lead(out * 0.6)


def snip(seed):
    """the round knife cutting thread: a quick bright slice and a tiny metal tick"""
    n = B.n_of(0.16); t = _t(n)
    env = B.envelope([(0, 0), (0.15, 1.0), (1, 0)], n) ** 1.6
    out = B.band_noise(n, B.sweep(3800, 2200, n), B.sweep(6500, 4200, n), env, seed=seed) * 0.32
    out += np.sin(2 * np.pi * 2600 * t) * np.exp(-t / 0.01) * 0.12
    return B._lead(out * 0.7)


def _zip(seed, dur, amp=1.0):
    rng = np.random.default_rng(seed)
    n = B.n_of(dur); t = _t(n)
    grain = 0.6 + 0.4 * np.sin(2 * np.pi * rng.uniform(30, 42) * t) ** 2
    env = B.envelope([(0, 0), (0.2, 0.9), (0.85, 1.0), (1, 0)], n)
    out = B.band_noise(n, B.sweep(1100, 1700, n), B.sweep(2600, 3800, n), env * grain, seed=seed, tilt=-0.4) * 0.26
    tug = _thump(B.n_of(0.06), 180, 130, 0.015, 0.22)
    s = max(0, n - len(tug))
    out[s:s + len(tug)] += tug[: n - s]
    return out * amp


def needle_zip(seed, dur=0.35):
    """a harness needle pulling waxed thread through leather: a short grainy zip and a small tug"""
    return B._lead(_zip(seed, float(np.clip(dur, 0.18, 0.8))))


def stitches(seed, dur=1.2):
    """a run of short zips, one per stitch"""
    dur = float(np.clip(dur, 0.4, 2.0))
    n = B.n_of(dur + 0.2); out = np.zeros(n)
    m = int(np.clip(round(dur / 0.14), 3, 12))
    for k in range(m):
        s = B.n_of(dur * k / max(1, m - 1)); c = _zip(seed * 5 + k, 0.11, 0.8)
        out[s:s + len(c)] += c[: n - s]
    return out


def ting(seed):
    """the plain gold ring: a soft metallic ting (inharmonic partials, all under 4 kHz)"""
    n = B.n_of(0.9); t = _t(n)
    out = np.zeros(n)
    for f, a, d in ((1590, 0.3, 0.35), (2470, 0.16, 0.25), (3380, 0.07, 0.15)):
        out += np.sin(2 * np.pi * f * t) * np.exp(-t / d) * a
    out *= np.minimum(1.0, t / 0.003)
    return out * 0.7


def knock(seed):
    """the judge's gavel on its block: a hard wooden knock"""
    n = B.n_of(0.25); t = _t(n)
    out = np.sin(2 * np.pi * 620 * t) * np.exp(-t / 0.03) * 0.5 + np.sin(2 * np.pi * 1130 * t) * np.exp(-t / 0.018) * 0.28
    out += _thump(n, 140, 90, 0.04, 0.6) + B.hit(n, 1200, 4000, 0.004, seed) * 0.2
    return B._lead(out * 0.7)


def clunk(seed):
    """the waffle iron's lid shutting: a heavier metal clunk"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.6); t = _t(n)
    out = _thump(n, 95, 58, 0.09, 1.0)
    for f, a, d in ((420, 0.2, 0.16), (690, 0.14, 0.12), (1130, 0.08, 0.08), (1710, 0.04, 0.05)):
        out += np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) * np.exp(-t / d) * a
    out += B.hit(n, 250, 2000, 0.02, seed + 2) * 0.3
    return B._lead(out * 0.7)


def pour(seed):
    """liquid urethane poured: a soft viscous glug"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.7); t = _t(n)
    env = B.envelope([(0, 0), (0.2, 0.8), (0.8, 0.7), (1, 0)], n)
    out = B.band_noise(n, 180, 900, env, seed=seed, tilt=-0.5) * 0.4 * (1 + 0.5 * np.sin(2 * np.pi * rng.uniform(5, 7) * t))
    return out * 0.7


def pencil(seed):
    """a pencil line on manila: a light graphite scratch (grainy, 2-5 kHz, very soft)"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.42)
    grain = (rng.random(n) < 0.08).astype(float) * 0.5 + 0.5
    env = B.envelope([(0, 0), (0.15, 1.0), (0.85, 0.8), (1, 0)], n)
    return B._lead(B.band_noise(n, 2000, 5200, env * grain, seed=seed, tilt=-0.2) * 0.26)


def marker(seed):
    """a highlighter stroke: a soft felt swipe (800-3200 Hz)"""
    n = B.n_of(0.34)
    return B._lead(B.band_noise(n, 800, 3200, B.envelope([(0, 0), (0.3, 0.9), (1, 0)], n) ** 1.4, seed=seed, tilt=-0.3) * 0.3)


def glide(seed):
    """the camera gliding along the seam, the needle leading: a soft thread drawn through leather, low and brief"""
    n = B.n_of(0.7); t = _t(n)
    env = B.envelope([(0, 0), (0.45, 1), (1, 0)], n) ** 1.5
    out = B.band_noise(n, B.sweep(350, 600, n), B.sweep(1400, 2000, n), env, seed=seed, tilt=-0.7) * 0.5
    return out * (1 + 0.18 * np.sin(2 * np.pi * 26 * t))


def seamrun(seed, dur=2.6):
    """(finale) a long soft thread drawn the length of the seam: a slow grainy rise, a gentle fall"""
    n = B.n_of(dur); t = _t(n)
    env = B.envelope([(0, 0), (0.25, 0.7), (0.75, 1.0), (1, 0)], n)
    grain = 0.65 + 0.35 * np.sin(2 * np.pi * B.sweep(14, 22, n) * t) ** 2
    return B.band_noise(n, B.sweep(500, 900, n), B.sweep(1600, 2600, n), env * grain, seed=seed, tilt=-0.6) * 0.4


B.SOUNDS.update(die=die, stamp=stamp, tap=tap, mallet=mallet, snap=snap, studs=studs, flick=flick, slide=slide, peel=peel,
                tumble=tumble, punch=punch, snip=snip, zip=needle_zip, stitches=stitches, ting=ting, knock=knock, clunk=clunk,
                pour=pour, pencil=pencil, marker=marker, glide=glide, seamrun=seamrun)


SFX_DB = -8.0                       # the effects bus gain in the mix (mix_soundtrack.py --sfx-db), for the guard below
GUARD_DB = 8.0                      # every word keeps at least this much more voice than effects + score in 1-4 kHz


def _kw(fn, c):
    return {"dur": c["dur"]} if "dur" in c and "dur" in inspect.signature(fn).parameters else {}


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
