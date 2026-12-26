"""The film's score and its room, synthesised here (nothing to license): THE HIGH PASS, a mountain road at night.

Music in D (D E F G A C, a minor pentatonic with the 2nd), about 84 bpm (a whole number of bars over the film): a
single-cylinder THUMP (a low kick with a short exhaust puff, played "dug-dug" like the engine idling), a plucked
string (the koto-like pluck of earlier films, brighter), a held reed cluster, a tanpura-like drone, small bells.

  the hook (lines 1-2)        drone, the thump idling "dug-dug" on every beat, the pluck motif
  'breaking down' (line 3)    the thump stutters and stalls (silence but the drone); a low bell on 'lost'
  the board (line 4)          no thump; a slow low pluck, tense on F
  'took charge' (line 5)      a kick-start: three quick thumps, and the idle comes back
  the fixes (lines 6-8)       thump + a rising pluck ostinato; a bell on each fix
  the sweep (line 9)          the reed cluster swells as the lights switch on; a bright bell on 'ten'
  over 40x (line 10)          the thump doubles (every half beat); a bell on 'forty' and 'twelve'
  the pass (line 11)          the thump stops; bells and wind; the motif answered
  the dive (line 12)          a falling pluck run; the last bar rests on A so the loop falls back into D

Room (in the same file, so the mixer ducks it with the music): mountain wind in slow gusts. What rings past the end
wraps to the start, so the Short loops seamlessly. Timing comes from scene.py (audio/timing.json + words.json), so a
new voice re-times it.

  python3 films/144_royal_enfield_comeback/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
"""
import importlib.util
import pathlib
import sys
import wave

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / ".claude" / "skills" / "cinematic-film" / "scripts"))
import engine  # noqa: E402

SR = 48000
A4 = 440.0
BPM = 84.0
NOTES = {"C": -9, "C#": -8, "Db": -8, "D": -7, "D#": -6, "Eb": -6, "E": -5, "F": -4, "F#": -3, "G": -2, "G#": -1, "A": 0,
         "A#": 1, "Bb": 1, "B": 2}


def hz(name):
    n, octv = name[:-1], int(name[-1])
    return A4 * 2 ** ((NOTES[n] + 12 * (octv - 4)) / 12)


def onepole_lp(x, fc):
    nfft = 1 << (len(x) - 1).bit_length()
    f = np.fft.rfftfreq(nfft, 1 / SR)
    h = 1 / np.sqrt(1 + (f / fc) ** 4)
    return np.fft.irfft(np.fft.rfft(x, nfft) * h, nfft)[: len(x)]


def band(x, lo, hi):
    nfft = 1 << (len(x) - 1).bit_length()
    f = np.fft.rfftfreq(nfft, 1 / SR)
    h = ((f >= lo) & (f <= hi)).astype(float)
    return np.fft.irfft(np.fft.rfft(x, nfft) * h, nfft)[: len(x)]


def norm(x, amp):
    return x / max(1e-9, np.abs(x).max()) * amp


def pluck(f, amp, dur=1.8, seed=0):
    """A plucked string: harmonics shaped by the pluck point, the high ones dying first; the pitch starts
    a hair sharp and settles (the bridge), a short noise click."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    bend = 1 + 0.006 * np.exp(-t / 0.04)
    ph = np.cumsum(f * bend) / SR
    x = np.zeros(n)
    for k in range(1, 11):
        a = abs(np.sin(np.pi * k * 0.22)) / k ** 1.05
        x += a * np.sin(2 * np.pi * k * ph) * np.exp(-t / (1.3 / k ** 0.85))
    rng = np.random.default_rng(seed)
    x += 0.25 * band(rng.standard_normal(n), 1500, 6000) * np.exp(-t / 0.006)
    return norm(x * np.minimum(1, t / 0.002), amp)


def drum(amp, seed, low=1.0):
    """A soft taiko-like thump: a falling low sine and a dark burst of skin noise."""
    n = int(0.9 * SR)
    t = np.arange(n) / SR
    f = (52 + 70 * np.exp(-t / 0.05)) * low
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.32)
    rng = np.random.default_rng(seed)
    x += 0.35 * onepole_lp(rng.standard_normal(n), 400.0) * np.exp(-t / 0.05)
    return norm(x * np.minimum(1, t / 0.002), amp)


def block(amp, seed):
    """A woodblock (hyoshigi-like) click: a short hollow knock."""
    n = int(0.12 * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * 1180 * t) * np.exp(-t / 0.018) + 0.5 * np.sin(2 * np.pi * 2650 * t) * np.exp(-t / 0.008)
    rng = np.random.default_rng(seed)
    x += 0.3 * band(rng.standard_normal(n), 2000, 8000) * np.exp(-t / 0.003)
    return norm(x, amp)


def rin(f, amp, dur=4.0):
    """A struck bowl: inharmonic partials with long decays and a slow beat between two close copies."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for k, a, d in ((1.0, 1.0, 2.6), (2.71, 0.5, 1.6), (5.15, 0.25, 0.8), (8.43, 0.12, 0.4)):
        x += a * (np.sin(2 * np.pi * f * k * t) + 0.7 * np.sin(2 * np.pi * f * k * 1.0025 * t)) * np.exp(-t / d)
    return norm(x * np.minimum(1, t / 0.001), amp)


def sho(freqs, dur, amp, seed):
    """A held reed cluster: each tone a few soft harmonics with its own slow swell; long attack and release."""
    n = int((dur + 1.5) * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    for f in freqs:
        sw = 0.75 + 0.25 * np.sin(2 * np.pi * rng.uniform(0.2, 0.5) * t + rng.uniform(0, 6.3))
        for k, a in ((1, 1.0), (2, 0.35), (3, 0.15), (5, 0.05)):
            x += a * sw * np.sin(2 * np.pi * f * k * t + rng.uniform(0, 6.3))
    env = np.minimum(1, t / 0.9) * np.where(t < dur, 1.0, np.exp(-(t - dur) / 0.6))
    return norm(onepole_lp(x * env, 3500.0), amp)


def flute(f, dur, amp, seed):
    """A breathy bamboo flute: a sine with a slow vibrato that comes in late, and band-passed breath."""
    n = int((dur + 0.6) * SR)
    t = np.arange(n) / SR
    vib = 1 + 0.004 * np.clip((t - 0.4) / 0.6, 0, 1) * np.sin(2 * np.pi * 5.2 * t)
    ph = np.cumsum(f * vib) / SR
    rng = np.random.default_rng(seed)
    breath = band(rng.standard_normal(n), f * 0.8, f * 4.0)
    x = np.sin(2 * np.pi * ph) + 0.18 * np.sin(4 * np.pi * ph) + 0.22 * breath / max(1e-9, np.abs(breath).max())
    env = np.minimum(1, t / 0.25) * np.where(t < dur, 1.0, np.exp(-(t - dur) / 0.25))
    return norm(x * env, amp)


def drone(f, dur, amp):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) + 0.4 * np.sin(4 * np.pi * f * t + 0.5) + 0.12 * np.sin(6 * np.pi * f * t + 1.0)
    env = np.minimum(1, t / 0.5) * np.minimum(1, (dur - t) / 0.5)
    return norm(x * np.clip(env, 0, 1), amp)


def reverb(x, secs=2.4, mix=0.24, seed=7):
    rng = np.random.default_rng(seed)
    n = int(secs * SR)
    t = np.arange(n) / SR
    outs = []
    for ch in range(2):
        ir = rng.standard_normal(n) * np.exp(-t * 6.9 / secs)
        k = np.exp(-np.arange(32) / 7.0)
        ir = np.convolve(ir, k / k.sum(), mode="same")
        ir[: int(0.025 * SR)] = 0
        ir /= np.sqrt((ir ** 2).sum())
        m = len(x) + n - 1
        nfft = 1 << (m - 1).bit_length()
        wet = np.fft.irfft(np.fft.rfft(x, nfft) * np.fft.rfft(ir, nfft), nfft)
        full = wet[: len(x)].copy()           # the reverb tail past the end wraps to the start (the Short loops)
        tail = wet[len(x): m]
        full[: len(tail)] += tail
        outs.append((1 - mix) * x + mix * full * 2.0)
    return np.stack(outs, 1)


def thump(amp, seed, low=1.0):
    """One stroke of a big single: a low kick (falling sine) and a short, dark exhaust puff."""
    n = int(0.5 * SR)
    t = np.arange(n) / SR
    f = (48 + 60 * np.exp(-t / 0.03)) * low
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.13)
    rng = np.random.default_rng(seed)
    x += 0.45 * band(rng.standard_normal(n), 90, 700) * np.exp(-t / 0.035)
    return norm(x * np.minimum(1, t / 0.002), amp)


def wind(n, seed, dur):
    rng = np.random.default_rng(seed)
    tt = np.arange(n) / SR
    g = 0.6 + 0.4 * np.sin(2 * np.pi * tt / dur * 3 + 0.4) * np.sin(2 * np.pi * tt / dur * 5 + 1.1)
    return band(rng.standard_normal(n), 120, 1600) * g


def main():
    doc = engine.Doc(HERE)
    spec = importlib.util.spec_from_file_location("scene", HERE / "scene.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    m.build_film(doc)
    T = m.Timing(doc)
    L, W, E = T.L, T.W, T.E
    dur = doc.duration
    N = int(round(dur * SR))
    nbars = max(4, int(round(dur / (4 * 60 / BPM))))
    bar = dur / nbars
    beat = bar / 4
    t_break, t_lost = W(3, "breaking"), W(3, "lost")
    t_charge = W(5, "charge")
    t_buyers, t_engine, t_show, t_rides = W(6, "buyers"), W(7, "engine"), W(7, "showrooms"), W(7, "rides")
    t_outgrew = W(8, "outgrew")
    t_ten, t_forty, t_twelve = W(9, "ten"), W(10, "forty"), W(10, "twelve")
    t_fix, t_kill = W(11, "fixing"), W(11, "killing")
    t_stall0, t_stall1 = t_break - 0.05, t_charge - 0.45          # no idle: the engine has stalled
    t_double0, t_double1 = L(10) - 0.1, L(11) - 0.2               # the thump doubles
    t_pass0 = L(11) - 0.2                                         # the pass and the dive: no thump
    pad = int(5 * SR)
    pk, th, rd, bl, dn, fx = (np.zeros(N + pad) for _ in range(6))

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    motif = ["D4", "A4", "C5", "A4", "G4", "F4", "E4", "D4"]
    tense = ["D3", "F3", "E3", "F3"]
    rise = ["D4", "E4", "F4", "A4", "C5", "D5", "E5", "F5"]
    last = nbars - 1
    seed = 1
    put(dn, drone(hz("D2"), dur + 2, 0.05), 0.0)
    put(dn, drone(hz("A2"), dur + 2, 0.03), 0.0)
    put(dn, drone(hz("D3"), dur + 2, 0.012), 0.0)
    for b in range(nbars):
        t0 = b * bar
        mid = t0 + bar * 0.5
        board = L(4) - 0.2 <= mid < t_stall1
        for k in range(4):
            tb = t0 + k * beat
            if t_stall0 <= tb < t_stall1 or tb >= t_pass0:
                continue
            put(th, thump(0.17, seed + k), tb)                        # "dug"
            put(th, thump(0.10, seed + 20 + k, low=0.94), tb + beat * 0.36)   # "-dug"
            if t_double0 <= tb < t_double1:
                put(th, thump(0.12, seed + 40 + k), tb + beat * 0.5)
        if t0 >= t_pass0 and b != last:
            continue
        if b == last:
            for j, nt in enumerate(["A3", "D4", "E4", "A4"]):         # rest on A: falls back into D
                put(pk, pluck(hz(nt), 0.075, seed=seed + j), t0 + j * beat)
        elif board:
            for j, nt in enumerate(tense):
                put(pk, pluck(hz(nt), 0.07, dur=2.0, seed=seed + j), t0 + j * beat)
        elif L(6) - 0.2 <= mid < L(9):
            for j in range(8):
                put(pk, pluck(hz(rise[(j + b) % len(rise)]), 0.05 + 0.004 * j, seed=seed + j), t0 + j * beat / 2)
        elif not (t_stall0 <= mid < t_stall1):
            for j, nt in enumerate(motif):
                put(pk, pluck(hz(nt), 0.08 if j % 4 == 0 else 0.06, seed=seed + j), t0 + j * beat / 2)
            put(pk, pluck(hz("D5"), 0.035, seed=seed + 30), t0 + 3 * beat)
        seed += 1
    # the stall: the idle stutters out
    for i, dt in enumerate((0.0, 0.42, 0.95)):
        put(th, thump(0.15 - 0.04 * i, 200 + i, low=1.0 - 0.06 * i), t_stall0 + dt)
    put(bl, rin(hz("D4"), 0.07, dur=4.5), t_lost - 0.02)
    # 'took charge': a kick-start, three quick thumps
    for i in range(3):
        put(th, thump(0.14 + 0.03 * i, 210 + i), t_charge - 0.45 + 0.15 * i)
    put(bl, rin(hz("A4"), 0.06), t_charge - 0.02)
    for tt_, nt in ((t_buyers, "D5"), (t_engine, "E5"), (t_show, "F5"), (t_rides, "A5"), (t_outgrew, "D6")):
        put(bl, rin(hz(nt), 0.035, dur=2.5), tt_ - 0.02)
    # the sweep: a reed cluster swells as the lights switch on, a bright bell on 'ten'
    put(rd, sho([hz(n) for n in ("D4", "A4", "C5", "E5", "A5")], max(0.5, t_ten - L(9) + 0.6), 0.07, 3), L(9) - 0.3)
    put(bl, rin(hz("A5"), 0.08), t_ten - 0.02)
    put(bl, rin(hz("D6"), 0.05), t_forty - 0.02)
    put(bl, rin(hz("E6"), 0.045), t_twelve - 0.02)
    # the pass: bells on 'fixing' and 'killing', the motif answered high
    put(bl, rin(hz("D5"), 0.07, dur=5.0), t_fix - 0.02)
    put(bl, rin(hz("A5"), 0.045), t_kill - 0.02)
    for j, nt in enumerate(["A4", "C5", "D5", "E5", "D5", "C5", "A4", "G4"]):
        put(pk, pluck(hz(nt), 0.05, seed=300 + j), L(11) + j * beat / 2)
    # the dive: a falling run
    fall = ["D6", "C6", "A5", "G5", "F5", "E5", "D5", "C5", "A4", "G4", "F4", "E4", "D4"]
    t_d0, t_d1 = E(11) + 0.15, (last * bar) - 0.05
    for i, nt in enumerate(fall):
        put(pk, pluck(hz(nt), 0.045, dur=1.1, seed=400 + i), t_d0 + (t_d1 - t_d0) * i / (len(fall) - 1))
    # the room: mountain wind in slow gusts (loops)
    fx += norm(wind(N + pad, 77, dur), 0.014)
    bufs = [pk, th, rd, bl, dn, fx]
    for buf in bufs:                                  # loop: what rings past the end wraps to the start
        buf[:len(buf) - N] += buf[N:]
    pk, th, rd, bl, dn, fx = (b_[:N] for b_ in bufs)
    music = pk + th + rd + bl + dn
    st = reverb(music, secs=2.8, mix=0.26)
    st += np.stack([fx, fx], 1)
    st *= 0.5 / max(np.abs(st).max(), 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), stall {t_stall0:.2f}-"
          f"{t_stall1:.2f}, pass {t_pass0:.2f}")


if __name__ == "__main__":
    main()
