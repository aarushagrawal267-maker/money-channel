"""The film's sound-effects track: the skill's build_sfx.py synthesis (read-only, imported) plus THE MILL's own sounds, all
synthesised (nothing to license), kept small and soft, nothing harsh, little above 4 kHz:
    hum       the line shaft's low hum under a glide, with a leather belt's slap or two (short, under 700 Hz)
    brush     a sign-writer's brush stroke on brick (a U sign's payoff painted on)
    numeral   a short brush dab (a J numeral repainted cobalt)
    tap       a soft knock on wood (a name tape lit, a ping)
    type      a typewriter's few keys (a typed page's first highlight)
    stamp     a rubber stamp's thump on paper (2C: NO LAWYERS)
    tick      a stopwatch ticking (2C: the 15-minute dial), `dur`
    brass     a small brass plate tapped (2F, 3E's plates, 3C's date plates, the finale's 12.5¢ plate)
    stitch    a short machine stitch (4A: the seam sewn)
    shuttle   a loom shuttle's woody clack as it lands (6B: the shuttle race)
    weave     a short run of loom picks (5E's cloth woven, 6C's band)
    wind      a bobbin winding: a soft spindle whirr rising (big bobbin fills; 5F's thread climbing), `dur`
    unwind    bobbins unwinding: the whirr falling (5A)
    train     a train of flatcars rolling in on rails (4E), `dur`
    gauge     a pressure gauge's needle swinging (a soft creak and a tick) (5B)
    counter   a tally counter's wheels clicking (5C), `dur`
    slide     an enamel slat sliding into its board (5D)
    strike    a quick pen stroke through a tape (6A)
    check     a pencil tick (6F)
    pen       a bracket drawn on (soft pen)
    floor     storey 3's working floor (chapter III): a low clatter of looms and spindles, a belt's slap, the shaft's hum;
              over its last `wind` seconds everything coasts to a stop (line 41: "... the looms went quiet")
    spinup    storey 4 spinning up (line 58): the belt and shaft whir and the floor clatter rising to full speed over
              `rise` s, a steady louder run, thinning as the camera climbs away, `dur`
    bell      a mill bell's single soft strike from the cupola (two turns only), partials under 4 kHz
    air       the lift-off: a very soft outdoor air swell (no bright noise)
    millrun   the whole mill running, far off (the end screen): a low hum and a slow distant clatter, `dur`

    python3 .claude/skills/cinematic-film/scripts/render.py --project films/L031_buffett --cues   # chapters/finale._sound
    python3 films/L031_buffett/make_sfx.py                                                       # -> audio/sfx.wav

Before it writes the track, a guard turns down any cue that would sit under a spoken word with less than 8 dB of margin in
the voice's 1-4 kHz band, counting the ducked score of the last mix (audio/mix_music.wav) too (sfx_cues_final.json keeps
the gains used). The guard is L030's (via L025-L029), copied. (tools/film_build.sh ... final would drop these sounds, the
score and the end-screen caption placement: STATE.md "Done (stage 4)" has the commands.)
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
    """a woody knock: a low body tone and a short bright tick, low-passed under about 3.5 kHz"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.09); t = _t(n)
    out = np.sin(2 * np.pi * rng.uniform(*f) * t) * np.exp(-t / (dec * 2.2)) * 0.6
    out += np.sin(2 * np.pi * rng.uniform(*hi) * t) * np.exp(-t / dec) * 0.25
    out += B.band_noise(n, 500, 3000, np.exp(-t / 0.003), seed=seed) * 0.15
    return out * np.minimum(1.0, t / 0.0008) * amp


def _scatter(seed, dur, rate_fn, click, amp_fn=None, jitter=0.15):
    """clicks at rate_fn(u) a second over dur (u = 0..1 along it); amplitude amp_fn(u)"""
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


def _slap(seed, amp=1.0):
    """a leather belt's slap: a low flap thud with a little leathery noise"""
    n = B.n_of(0.12); t = _t(n)
    out = _thump(n, 150, 90, 0.025, 0.6)
    out += B.band_noise(n, 200, 900, np.exp(-t / 0.012), seed=seed, tilt=-0.5) * 0.35
    return out * amp


def _shafthum(n, seed, f=55.0):
    t = _t(n)
    x = np.sin(2 * np.pi * f * 2 * t) * 0.5 + np.sin(2 * np.pi * f * 3 * t) * 0.22 + np.sin(2 * np.pi * f * 4.02 * t) * 0.1
    x += B.band_noise(n, 90, 420, np.ones(n), seed=seed, tilt=-0.9) * 0.22
    return x


def hum(seed):
    """the line shaft's low hum under a glide, a belt slap or two"""
    n = B.n_of(1.0)
    env = B.envelope([(0, 0), (0.35, 1), (1, 0)], n) ** 1.3
    x = _shafthum(n, seed)
    for at in (0.22, 0.58):
        s = _slap(seed + int(at * 100), 0.5)
        i = B.n_of(at); x[i:i + len(s)] += s[: n - i]
    return _lp(x, 700) * env * 0.5


def brush(seed):
    """a sign-writer's brush stroke on brick: soft bristle noise, a swell and a lift"""
    n = B.n_of(0.6)
    env = B.envelope([(0, 0), (0.15, 0.9), (0.7, 0.7), (1, 0)], n)
    rng = np.random.default_rng(seed)
    grain = 0.7 + 0.3 * (rng.random(n) < 0.05)
    x = B.band_noise(n, 300, 2600, env * grain, seed=seed, tilt=-0.6) * 0.32
    return B._lead(_lp(x, 3200))


def numeral(seed):
    n = B.n_of(0.3)
    x = B.band_noise(n, 350, 2400, B.envelope([(0, 0), (0.2, 1), (1, 0)], n), seed=seed, tilt=-0.6) * 0.3
    return B._lead(_lp(x, 3000))


def tap(seed):
    """a soft knock on wood"""
    return _knock(seed, 0.55, f=(300, 360), hi=(1000, 1200), dec=0.005)


def type(seed):                                                        # noqa: A001  (the cue kind's name)
    """a typewriter's few keys: three or four strikes and a soft carriage tick, low-passed"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.6); out = np.zeros(n)
    at = 0.0
    for k in range(int(rng.integers(3, 5))):
        c = _knock(seed * 7 + k, rng.uniform(0.6, 0.9), f=(700, 820), hi=(1700, 2300), dec=0.004)
        i = B.n_of(at); out[i:i + len(c)] += c[: n - i]
        at += rng.uniform(0.09, 0.14)
    return B._lead(_lp(out, 3400) * 0.6)


def stamp(seed):
    """a rubber stamp's thump on paper on a wooden desk"""
    n = B.n_of(0.4)
    out = _thump(n, 140, 80, 0.05, 0.85) + B.hit(n, 250, 1600, 0.012, seed) * 0.3
    return B._lead(_lp(out, 3000) * 0.7)


def tick(seed, dur=0.8):
    """a stopwatch ticking, five ticks a second"""
    dur = float(np.clip(dur, 0.3, 4.0))
    out = _scatter(seed, dur, lambda u: 5.0, lambda s, a: _knock(s, a * 0.5, f=(900, 1000), hi=(2000, 2400), dec=0.002),
                   jitter=0.0)
    return _lp(out, 3400) * 0.6


def brass(seed):
    """a small brass plate tapped: a short metallic ring, partials under 3.5 kHz"""
    rng = np.random.default_rng(seed)
    n = B.n_of(0.6); t = _t(n)
    out = np.zeros(n)
    for f, a, d in ((880, 0.25, 0.20), (1390, 0.12, 0.12), (2240, 0.06, 0.07), (3010, 0.03, 0.04)):
        out += np.sin(2 * np.pi * f * rng.uniform(0.99, 1.01) * t + rng.uniform(0, 6)) * np.exp(-t / d) * a
    k_ = _knock(seed + 3, 0.4, f=(260, 300), hi=(900, 1100))
    out[:len(k_)] += k_
    return B._lead(out * np.minimum(1.0, t / 0.002) * 0.7)


def stitch(seed):
    """a short machine stitch: needle strokes at 14 a second for 0.5 s"""
    out = _scatter(seed, 0.5, lambda u: 14.0, lambda s, a: _knock(s, a * 0.45, f=(500, 600), hi=(1400, 1700), dec=0.003),
                   jitter=0.05)
    return _lp(out, 3000) * 0.6


def shuttle(seed):
    """a loom shuttle landing in its box: a woody clack and a short rattle"""
    n = B.n_of(0.25); out = np.zeros(n)
    c = _knock(seed, 1.0, f=(380, 450), hi=(1200, 1500), dec=0.007)
    out[:len(c)] += c
    r = _knock(seed + 1, 0.35, f=(520, 600), hi=(1500, 1800), dec=0.004)
    i = B.n_of(0.05); out[i:i + len(r)] += r[: n - i]
    return B._lead(_lp(out, 3200) * 0.7)


def weave(seed, dur=0.7):
    """a short run of loom picks (shuttle clacks and the reed's beat)"""
    dur = float(np.clip(dur, 0.3, 2.5))
    out = _scatter(seed, dur, lambda u: 6.0, lambda s, a: shuttle(s)[: B.n_of(0.2)] * a, jitter=0.05)
    return out * 0.7


def wind(seed, dur=1.0):
    """a bobbin winding: a soft spindle whirr rising in pitch, a faint rattle"""
    dur = float(np.clip(dur, 0.3, 4.0))
    n = B.n_of(dur + 0.2); t = _t(n)
    f = B.sweep(140, 260, n)
    ph = 2 * np.pi * np.cumsum(f) / B.SR
    x = (np.sin(ph) * 0.4 + np.sin(2 * ph) * 0.18 + np.sin(3 * ph) * 0.06)
    x += B.band_noise(n, 300, 1400, np.ones(n), seed=seed, tilt=-0.4) * 0.12
    env = np.minimum(1.0, t / 0.15) * np.clip((dur + 0.2 - t) / 0.3, 0, 1)
    return _lp(x, 1600) * env * 0.45


def unwind(seed, dur=1.3):
    """bobbins unwinding: the whirr falling, loose thread flapping"""
    dur = float(np.clip(dur, 0.3, 3.0))
    n = B.n_of(dur + 0.2); t = _t(n)
    f = B.sweep(260, 120, n)
    ph = 2 * np.pi * np.cumsum(f) / B.SR
    x = np.sin(ph) * 0.35 + np.sin(2 * ph) * 0.12
    x += B.band_noise(n, 250, 1200, B.envelope([(0, 0.2), (0.5, 1), (1, 0.3)], n), seed=seed, tilt=-0.5) * 0.15
    env = np.minimum(1.0, t / 0.1) * np.clip((dur + 0.2 - t) / 0.4, 0, 1)
    return _lp(x, 1500) * env * 0.45


def train(seed, dur=1.3):
    """flatcars rolling in on rails: a low rumble, rail-joint clicks slowing, a soft stop"""
    dur = float(np.clip(dur, 0.6, 3.0))
    n = B.n_of(dur + 0.4); t = _t(n)
    env = B.envelope([(0, 0), (0.2, 1), (0.8, 0.8), (1, 0)], n)
    x = B.band_noise(n, 50, 260, env, seed=seed, tilt=-0.8) * 0.5
    clicks = _scatter(seed, dur, lambda u: 7.0 * (1.0 - 0.75 * u),
                      lambda s, a: _knock(s, a * 0.6, f=(240, 300), hi=(700, 900), dec=0.006), jitter=0.05)
    x[:len(clicks)] += clicks[:n]
    return _lp(x, 1500) * 0.6


def gauge(seed, dur=1.0):
    """a pressure gauge's needle swinging: a soft creak, then a small tick as it settles"""
    n = B.n_of(dur + 0.3); t = _t(n)
    f = B.sweep(400, 700, n)
    ph = 2 * np.pi * np.cumsum(f) / B.SR
    cr = np.sin(ph) * (0.5 + 0.5 * np.sin(2 * np.pi * 37 * t)) * B.envelope([(0, 0), (0.2, 0.5), (0.7, 0.4), (0.8, 0), (1, 0)], n)
    out = cr * 0.12
    c = _knock(seed, 0.6, f=(800, 900), hi=(1800, 2100), dec=0.003)
    i = B.n_of(dur * 0.8); out[i:i + len(c)] += c[: n - i]
    return _lp(out, 3000) * 0.7


def counter(seed, dur=1.9):
    """a tally counter's wheels clicking, quickly, then the last click"""
    dur = float(np.clip(dur, 0.3, 4.0))
    out = _scatter(seed, dur, lambda u: 12.0, lambda s, a: _knock(s, a * 0.4, f=(620, 700), hi=(1500, 1800), dec=0.003),
                   jitter=0.1)
    return _lp(out, 3200) * 0.6


def slide(seed):
    """an enamel slat sliding into its board: a soft scrape and a small stop"""
    n = B.n_of(0.45)
    out = B.band_noise(n, 400, 2200, B.envelope([(0, 0), (0.3, 0.7), (0.75, 0.5), (0.8, 0), (1, 0)], n), seed=seed,
                       tilt=-0.5) * 0.25
    i = B.n_of(0.34); out[i:] += _thump(n - i, 240, 170, 0.015, 0.35)
    return out


def strike(seed):
    """a quick pen stroke through a tape"""
    n = B.n_of(0.25)
    return B._lead(B.band_noise(n, 900, 2800, B.envelope([(0, 0), (0.2, 1), (1, 0)], n) ** 1.2, seed=seed, tilt=-0.4) * 0.22)


def check(seed):
    """a pencil tick"""
    n = B.n_of(0.18)
    return B._lead(B.band_noise(n, 1000, 2800, B.envelope([(0, 0), (0.3, 1), (0.45, 0.3), (0.6, 0.9), (1, 0)], n),
                                seed=seed, tilt=-0.4) * 0.2)


def pen(seed):
    n = B.n_of(0.4)
    return B._lead(B.band_noise(n, 1000, 2600, B.envelope([(0, 0), (0.12, 1.0), (0.85, 0.8), (1, 0)], n), seed=seed,
                                tilt=-0.5) * 0.18)


def _floor_bed(seed, dur, speed):
    """a working textile floor: loom picks (two looms, out of step), a spinning frame's spindle hum, a belt slap, the
    shaft's hum; speed(u) 0..1 scales the pick rate and the hum's level (u = 0..1 along dur)"""
    n = B.n_of(dur + 0.3); t = _t(n)
    u = np.clip(t / dur, 0, 1)
    sp = np.array([speed(v) for v in u[:: 480]])
    sp = np.interp(np.arange(n), np.arange(0, n, 480)[: len(sp)], sp)
    x = _shafthum(n, seed) * (0.55 + 0.45 * sp)
    # the spinning frame: a soft spindle tone whose pitch follows the speed
    f = 110 + 90 * sp
    ph = 2 * np.pi * np.cumsum(f) / B.SR
    x += (np.sin(ph) * 0.18 + np.sin(2 * ph) * 0.07) * sp
    # the loom picks (two looms, about 2.3 and 2.0 picks a second at full speed) and a belt slap now and then
    for k, (rate, f0) in enumerate(((2.3, (300, 360)), (2.0, (260, 320)))):
        picks = _scatter(seed + 11 * k, dur, lambda v, r=rate: r * speed(v),
                         lambda s, a, f0=f0: _knock(s, a * 0.55, f=f0, hi=(800, 1000), dec=0.008), jitter=0.04)
        x[:len(picks)] += picks[:n]
    slaps = _scatter(seed + 40, dur, lambda v: 0.7 * speed(v), lambda s, a: _slap(s, a * 0.45), jitter=0.3)
    x[:len(slaps)] += slaps[:n]
    return _lp(x, 900)


def floor(seed, dur=40.0, wind=0.9, hold=0.0):
    """storey 3's working floor, coasting to a stop over `wind` seconds that end `hold` seconds before the end; through
    the hold only the shaft's hum stays, low"""
    dur = float(max(dur, wind + hold + 1.0))
    w0, w1 = (dur - hold - wind) / dur, (dur - hold) / dur

    def speed(u):
        if u <= w0:
            return 1.0
        v = min(1.0, (u - w0) / (w1 - w0))
        return max(0.0, 1.0 - v) ** 1.4
    x = _floor_bed(seed, dur, speed)
    n = len(x); t = _t(n)
    env = np.minimum(1.0, t / 2.0) * np.clip((dur + 0.3 - t) / 0.5, 0, 1)
    return x * env * 0.5


def spinup(seed, dur=3.6, rise=0.75):
    """storey 4 spinning up: from a normal run to full speed over `rise`, then a steady louder run, thinning out"""
    dur = float(np.clip(dur, rise + 0.5, 8.0))
    r = rise / dur

    def speed(u):
        return 0.35 + 0.65 * min(1.0, u / r)
    x = _floor_bed(seed, dur, speed)
    n = len(x); t = _t(n)
    # a belt and shaft whir rising with the speed
    f = np.interp(t, [0, rise, dur + 0.3], [90, 190, 190])
    ph = 2 * np.pi * np.cumsum(f) / B.SR
    x += np.sin(ph) * 0.20 * np.clip(t / rise, 0, 1)
    env = np.interp(t, [0, rise, rise + 0.5, dur * 0.55, dur + 0.3], [0.35, 0.8, 1.0, 0.85, 0.0])
    return _lp(x, 900) * env * 0.55


def bell(seed):
    """a mill bell's single soft strike from the cupola: bronze partials (hum, prime, tierce, quint), all under 4 kHz"""
    n = B.n_of(2.6); t = _t(n)
    out = np.zeros(n)
    f0 = 392.0
    for k_, a, d in ((0.5, 0.18, 2.2), (1.0, 0.30, 1.4), (1.19, 0.12, 1.0), (1.5, 0.10, 0.8), (2.0, 0.08, 0.6),
                     (2.51, 0.04, 0.35), (3.01, 0.02, 0.25)):
        out += np.sin(2 * np.pi * f0 * k_ * t + 0.3 * k_) * np.exp(-t / d) * a
    return _lp(out * np.minimum(1.0, t / 0.005), 3600) * 0.55


def air(seed, dur=2.0):
    """the lift-off: a very soft outdoor air swell"""
    dur = float(np.clip(dur, 0.5, 4.0))
    n = B.n_of(dur + 0.6); t = _t(n)
    env = np.clip(t / dur, 0, 1) ** 1.6 * np.clip((dur + 0.6 - t) / 0.8, 0, 1)
    x = B.band_noise(n, B.sweep(150, 260, n), B.sweep(600, 1100, n), env, seed=seed, tilt=-0.8) * 0.35
    return _lp(x, 1500)


def millrun(seed, dur=16.0):
    """the whole mill running, far off: a low hum and a slow distant clatter (the end screen)"""
    dur = float(np.clip(dur, 2.0, 30.0))
    x = _floor_bed(seed, dur, lambda u: 0.8)
    n = len(x); t = _t(n)
    env = np.minimum(1.0, t / 1.5) * np.clip((dur + 0.3 - t) / 2.5, 0, 1)
    return _lp(x, 500) * env * 0.4


B.SOUNDS.update(hum=hum, brush=brush, numeral=numeral, tap=tap, type=type, stamp=stamp, tick=tick, brass=brass,
                stitch=stitch, shuttle=shuttle, weave=weave, wind=wind, unwind=unwind, train=train, gauge=gauge,
                counter=counter, slide=slide, strike=strike, check=check, pen=pen, floor=floor, spinup=spinup, bell=bell,
                air=air, millrun=millrun)


SFX_DB = -8.0                       # the effects bus gain in the mix (mix_soundtrack.py --sfx-db), for the guard below
GUARD_DB = 8.0                      # every word keeps at least this much more voice than effects + score in 1-4 kHz
PARAMS = ("dur", "rate", "wind", "rise", "hold")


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
    keep = [i for i, g in enumerate(gains) if g >= 0.03]              # a cue the guard pushed under 0.03 is left out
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
