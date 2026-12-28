"""The film's sound-effects track: the skill's build_sfx.py synthesis (read-only, imported) plus THE THAAN's own sounds, all
synthesised (nothing to license), kept small and soft, nothing harsh, little above 4 kHz. The counter's world:
    rustle    a bolt of cloth flapped and smoothed under a glide on the cloth rows (short, under 2.5 kHz)
    pipe      a faint hollow pipe resonance under a glide on the steel / pipe rows (low, a soft knock and a ring)
    stamp     a rubber stamp's thump on a paper ticket on the teak (a U ticket's payoff)
    tap       a soft tap of a card on wood (a ticket or a J numeral lit)
    pop       a soft pop (a link of THE CHAIN lit)
    pencil    a short pencil stroke (a speech page's first highlight)
    paper     a paper slip sliding on cloth (a clipping, the folding slip)
    pen       a nib writing a few strokes (the account book's entries)
    chalk     a short stroke of tailor's chalk (rings, the chalk map's route, the log rod's inked span)
    brass     a small brass plate tapped (2D / 2F's money plate, the finale's ₹150 plate)
    punch     a soft metal stamp on steel (4B's nameplate, thinned to two)
    gauge     a pressure gauge's needle swinging and settling with a tick (4C)
    drop      the crude payoff (line 49): a soft low drop into the slot, a short low shimmer, then nothing
    riser     a soft rising swell (no whoosh) for the push-in on "So that was the answer"
    snip      a pair of brass shears' single snip (once: 1F's A CUT)
    spray     a short soft spray-can hiss, low-passed (6A's stencils)
    patter    many soft paper taps while a field of swatches / figures is laid (1B, 3D, 6C)
    refinery  a refinery's far, low hum (row 4 from 4C to the 4->5 turn; row 6), very quiet, `dur`
    air       the lift-off: a very soft air swell (no bright noise)

    python3 .claude/skills/cinematic-film/scripts/render.py --project films/L032_dhirubhai --cues   # chapters/finale._sound
    python3 films/L032_dhirubhai/make_sfx.py                                                       # -> audio/sfx.wav

Before it writes the track, a guard turns down any cue that would sit under a spoken word with less than 8 dB of margin in
the voice's 1-4 kHz band, counting the ducked score of the last mix (audio/mix_music.wav) too (sfx_cues_final.json keeps
the gains used). The guard is L025-L031's, copied. (tools/film_build.sh ... final would drop these sounds, the score and the
end-screen caption placement: STATE.md "Done (stage 4)" has the commands.)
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


def _thump(n, f0, f1, decay, amp=1.0):
    t = _t(n)
    return np.sin(2 * np.pi * np.cumsum(B.sweep(f0, f1, n)) / B.SR) * np.exp(-t / decay) * amp


def _knock(seed, amp=1.0, f=(420, 520), hi=(1300, 1700), dec=0.006):
    """a soft knock: a low body tone and a short brighter tick, low-passed under about 3.5 kHz"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.09); t = _t(n)
    out = np.sin(2 * np.pi * rng.uniform(*f) * t) * np.exp(-t / (dec * 2.2)) * 0.6
    out += np.sin(2 * np.pi * rng.uniform(*hi) * t) * np.exp(-t / dec) * 0.25
    out += B.band_noise(n, 500, 3000, np.exp(-t / 0.003), seed=seed) * 0.15
    return out * np.minimum(1.0, t / 0.0008) * amp


def _scatter(seed, dur, rate_fn, click, amp_fn=None, jitter=0.15):
    rng = np.random.default_rng(seed)
    n = B.n_of(dur + 0.2); out = np.zeros(n)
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


def rustle(seed):
    """a bolt of cloth flapped and smoothed: a soft cloth swish with a small flap (short)"""
    n = B.n_of(0.7); t = _t(n)
    env = B.envelope([(0, 0), (0.25, 1), (0.55, 0.6), (1, 0)], n) ** 1.2
    rng = np.random.default_rng(seed)
    grain = 0.75 + 0.25 * np.abs(np.sin(2 * np.pi * rng.uniform(9, 14) * t))
    x = B.band_noise(n, 250, 2200, env * grain, seed=seed, tilt=-0.7) * 0.30
    f = _thump(B.n_of(0.12), 160, 110, 0.03, 0.25)
    i = B.n_of(0.18); x[i:i + len(f)] += f
    return _lp(x, 2500)


def pipe(seed):
    """a faint hollow pipe resonance: a soft low knock on a big pipe and its ring (a few modes under 1 kHz)"""
    rng = np.random.default_rng(seed)
    n = B.n_of(1.1); t = _t(n)
    out = np.zeros(n)
    f0 = rng.uniform(92, 104)
    for k_, a, d in ((1.0, 0.30, 0.55), (2.32, 0.14, 0.35), (3.9, 0.07, 0.22), (5.6, 0.03, 0.15)):
        out += np.sin(2 * np.pi * f0 * k_ * t + rng.uniform(0, 6)) * np.exp(-t / d) * a
    out += B.band_noise(n, 120, 700, B.envelope([(0, 0), (0.15, 1), (1, 0)], n), seed=seed, tilt=-0.8) * 0.10
    return _lp(out * np.minimum(1.0, t / 0.01), 1200) * 0.8


def stamp(seed):
    """a rubber stamp's thump on a paper ticket on the teak"""
    n = B.n_of(0.4)
    out = _thump(n, 150, 85, 0.05, 0.85) + B.hit(n, 250, 1500, 0.012, seed) * 0.3
    return B._lead(_lp(out, 2800) * 0.7)


def tap(seed):
    """a soft tap of a card on wood"""
    return _knock(seed, 0.5, f=(320, 380), hi=(1000, 1200), dec=0.005)


def pop(seed):
    """a soft pop (a link lit): a rounded low blip, no click"""
    n = B.n_of(0.14); t = _t(n)
    f = B.sweep(520, 300, n, 0.6)
    x = np.sin(2 * np.pi * np.cumsum(f) / B.SR) * np.exp(-t / 0.035) * np.minimum(1.0, t / 0.004)
    return B._lead(_lp(x, 1800) * 0.5)


def pencil(seed):
    """a short pencil stroke on paper (kept under 3.5 kHz)"""
    n = B.n_of(0.32); t = _t(n)
    env = B.envelope([(0, 0), (0.12, 1), (0.8, 0.7), (1, 0)], n)
    return B._lead(_lp(B.band_noise(n, 900, 3200, env, seed=seed, tilt=-0.3) * 0.16, 3400))


def paper(seed):
    """a paper slip sliding on cloth: a soft scrape and a small stop"""
    n = B.n_of(0.45)
    out = B.band_noise(n, 350, 2200, B.envelope([(0, 0), (0.3, 0.7), (0.75, 0.5), (0.8, 0), (1, 0)], n), seed=seed,
                       tilt=-0.5) * 0.22
    i = B.n_of(0.34); out[i:] += _thump(n - i, 220, 160, 0.015, 0.25)
    return _lp(out, 2800)


def pen(seed):
    """a nib writing a few short strokes"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.55); out = np.zeros(n)
    at = 0.0
    for k in range(4):
        d = rng.uniform(0.07, 0.11)
        m = B.n_of(d)
        s = B.band_noise(m, 1100, 3200, B.envelope([(0, 0), (0.3, 1), (1, 0)], m), seed=seed + k, tilt=-0.3) * 0.12
        i = B.n_of(at); out[i:i + m] += s[: n - i]
        at += d + rng.uniform(0.02, 0.05)
    return B._lead(_lp(out, 3400))


def chalk(seed):
    """a short stroke of tailor's chalk on cloth: a dry, soft grain (no squeak)"""
    n = B.n_of(0.4); t = _t(n)
    rng = np.random.default_rng(seed)
    env = B.envelope([(0, 0), (0.1, 1), (0.85, 0.8), (1, 0)], n)
    grain = 0.6 + 0.4 * (rng.random(n) < 0.08)
    return B._lead(_lp(B.band_noise(n, 600, 2800, env * grain, seed=seed, tilt=-0.5) * 0.18, 3200))


def brass(seed):
    """a small brass plate tapped: a short metallic ring, partials under 3.5 kHz"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.6); t = _t(n)
    out = np.zeros(n)
    for f, a, d in ((820, 0.25, 0.20), (1310, 0.12, 0.12), (2150, 0.06, 0.07), (2950, 0.03, 0.04)):
        out += np.sin(2 * np.pi * f * rng.uniform(0.99, 1.01) * t + rng.uniform(0, 6)) * np.exp(-t / d) * a
    k_ = _knock(seed + 3, 0.4, f=(260, 300), hi=(900, 1100))
    out[:len(k_)] += k_
    return B._lead(out * np.minimum(1.0, t / 0.002) * 0.7)


def punch(seed):
    """a soft metal stamp on a steel plate: a dull clank, low"""
    n = B.n_of(0.35); t = _t(n)
    out = _thump(n, 210, 140, 0.03, 0.6)
    for f, a, d in ((640, 0.10, 0.08), (1020, 0.05, 0.05)):
        out += np.sin(2 * np.pi * f * t) * np.exp(-t / d) * a
    return B._lead(_lp(out, 2500) * 0.7)


def gauge(seed):
    """a pressure gauge's needle swinging: a soft creak, then a small tick as it settles"""
    dur = 0.9
    n = B.n_of(dur + 0.3); t = _t(n)
    f = B.sweep(380, 620, n)
    ph = 2 * np.pi * np.cumsum(f) / B.SR
    cr = np.sin(ph) * (0.5 + 0.5 * np.sin(2 * np.pi * 37 * t)) * B.envelope([(0, 0), (0.2, 0.5), (0.7, 0.4), (0.8, 0),
                                                                              (1, 0)], n)
    out = cr * 0.10
    c = _knock(seed, 0.6, f=(800, 900), hi=(1700, 2000), dec=0.003)
    i = B.n_of(dur * 0.8); out[i:i + len(c)] += c[: n - i]
    return _lp(out, 3000) * 0.7


def drop(seed):
    """the crude payoff: a soft low drop into the slot (a round low 'plop' and a short low shimmer), then nothing"""
    n = B.n_of(1.0); t = _t(n)
    f = B.sweep(180, 70, n, 0.5)
    body = np.sin(2 * np.pi * np.cumsum(f) / B.SR) * np.exp(-t / 0.16) * 0.8
    sh = np.zeros(n)
    for fr, a in ((392, 0.05), (523, 0.035), (784, 0.02)):
        sh += np.sin(2 * np.pi * fr * t) * np.exp(-t / 0.35) * a
    sh *= np.minimum(1.0, t / 0.08)
    return B._lead(_lp((body + sh) * np.minimum(1.0, t / 0.004), 1600) * 0.8)


def riser(seed, dur=0.8):
    """a soft rising swell, no whoosh: a filtered band and a low tone climbing gently, peaking at the end"""
    dur = float(np.clip(dur, 0.3, 2.0))
    n = B.n_of(dur + 0.25); t = _t(n)
    env = np.clip(t / dur, 0, 1) ** 2.0 * np.clip((dur + 0.25 - t) / 0.25, 0, 1)
    x = B.band_noise(n, B.sweep(160, 380, n), B.sweep(700, 1500, n), env, seed=seed, tilt=-0.9) * 0.25
    x += np.sin(2 * np.pi * np.cumsum(B.sweep(110, 196, n, 1.2)) / B.SR) * env * 0.20
    return _lp(x, 1600)


def snip(seed):
    """brass shears' single snip: two blades meeting, a soft metallic shear (low-passed)"""
    n = B.n_of(0.22); t = _t(n)
    sh = B.band_noise(n, 900, 3200, B.envelope([(0, 0), (0.3, 1), (0.55, 0.2), (1, 0)], n), seed=seed, tilt=-0.2) * 0.18
    c = _knock(seed + 1, 0.5, f=(700, 800), hi=(1800, 2200), dec=0.003)
    i = B.n_of(0.09); sh[i:i + len(c)] += c[: n - i]
    return B._lead(_lp(sh, 3300))


def spray(seed):
    """a short soft spray-can hiss, low-passed so it stays out of the voice's sibilance"""
    n = B.n_of(0.5)
    env = B.envelope([(0, 0), (0.08, 1), (0.8, 0.85), (1, 0)], n)
    return _lp(B.band_noise(n, 700, 3000, env, seed=seed, tilt=-0.6) * 0.14, 3000)


def patter(seed, dur=1.5):
    """many soft paper taps (swatches or paper figures laid) at a rate that rises then falls"""
    dur = float(np.clip(dur, 0.3, 5.0))
    out = _scatter(seed, dur, lambda u: 14.0 * (0.4 + 0.6 * np.sin(np.pi * min(u, 1.0))),
                   lambda s, a: _knock(s, a * 0.25, f=(500, 640), hi=(1200, 1500), dec=0.003), jitter=0.45)
    return _lp(out, 2600) * 0.7


def refinery(seed, dur=30.0):
    """a refinery's far, low hum: two slow-beating low tones, a soft broadband rumble under 300 Hz"""
    dur = float(np.clip(dur, 2.0, 200.0))
    n = B.n_of(dur); t = _t(n)
    x = np.sin(2 * np.pi * 58.0 * t) * 0.30 + np.sin(2 * np.pi * 58.7 * t) * 0.22 + np.sin(2 * np.pi * 116.3 * t) * 0.08
    x += B.band_noise(n, 40, 300, np.ones(n), seed=seed, tilt=-1.0) * 0.35
    x *= 0.85 + 0.15 * np.sin(2 * np.pi * 0.07 * t)
    env = np.minimum(1.0, t / 2.5) * np.clip((dur - t) / 2.5, 0, 1)
    return _lp(x, 320) * env * 0.5


def air(seed, dur=2.0):
    """the lift-off: a very soft air swell"""
    dur = float(np.clip(dur, 0.5, 4.0))
    n = B.n_of(dur + 0.6); t = _t(n)
    env = np.clip(t / dur, 0, 1) ** 1.6 * np.clip((dur + 0.6 - t) / 0.8, 0, 1)
    x = B.band_noise(n, B.sweep(150, 260, n), B.sweep(600, 1100, n), env, seed=seed, tilt=-0.8) * 0.35
    return _lp(x, 1500)


B.SOUNDS.update(rustle=rustle, pipe=pipe, stamp=stamp, tap=tap, pop=pop, pencil=pencil, paper=paper, pen=pen, chalk=chalk,
                brass=brass, punch=punch, gauge=gauge, drop=drop, riser=riser, snip=snip, spray=spray, patter=patter,
                refinery=refinery, air=air)


SFX_DB = -8.0                       # the effects bus gain in the mix (mix_final.py --sfx-db), for the guard below
GUARD_DB = 8.0                      # every word keeps at least this much more voice than effects + score in 1-4 kHz
PARAMS = ("dur",)
LOW_ONLY = ("refinery",)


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
    for it in range(10):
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
                if c["type"] in LOW_ONLY:                             # a low texture (under 320 Hz): not in the voice's band
                    continue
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
        c["seed"] = 100 + i
    gains = guard(cues, total)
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
