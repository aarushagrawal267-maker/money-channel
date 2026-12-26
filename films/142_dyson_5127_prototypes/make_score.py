"""The film's score and its room, synthesised here (nothing to license): a tinkerer's shed at night.

Music, a patient workshop groove in E minor at about 96 bpm (a whole number of bars over the film), straight eighths:
a round plucked bass (Em | C | G | D), a soft kick on 1 and 3, a metal tap on 2 and 4 (a screwdriver on a vice: a short
band-passed click with a ringing partial) and a ratchet tick on the off-beats, a warm low pad, and a marimba motif
(the same four notes, over and over: iteration) answered every bar. Line 5 (prototype after prototype): the motif
doubles to sixteenths while the log is drawn, then the band stops dead on 'failed' for a beat and a half under a low
falling stab. Line 6 (the makers said no) sits on a pedal C with the taps alone. Lines 7-11 (Japan, the G-Force, the
DC01, fourteen years, the lesson) lift to G | D | Em | C with a bell (a struck FM tone) on the G-Force and on 14 YEARS;
the last bar sits on B7 (the dominant) so the loop closes into E minor. What rings past the end wraps to the start, so
the Short loops seamlessly.

Room (in the same file, so the mixer ducks it with the music): night air in the shed and the work lamp's hum.

Timing comes from scene.py (audio/timing.json + words.json), so a new voice re-times it.

  python3 films/142_dyson_5127_prototypes/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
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
BPM = 96.0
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


def pluck_bass(f, dur, amp):
    """A round plucked bass: a few harmonics that die fast (the high ones faster), a soft thump."""
    n = int((dur + 0.08) * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for k, a in ((1, 1.0), (2, 0.45), (3, 0.2), (4, 0.08)):
        x += a * np.sin(2 * np.pi * f * k * t) * np.exp(-t / (0.6 / k ** 0.7))
    x += 0.4 * np.sin(2 * np.pi * 60 * t) * np.exp(-t / 0.02)
    env = np.minimum(1, t / 0.005) * np.where(t < dur, 1.0, np.exp(-(t - dur) / 0.05))
    return norm(onepole_lp(x * env, 800.0), amp)


def kick(amp):
    n = int(0.3 * SR)
    t = np.arange(n) / SR
    f = 44 + 55 * np.exp(-t / 0.03)
    return norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.13), amp)


def tap(amp, seed, f0=2300.0, dur=0.25):
    """A metal tap (a screwdriver on a vice): band-passed click + one ringing inharmonic partial pair."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = band(rng.standard_normal(n), 1500, 7000) * np.exp(-t / 0.012)
    x += 0.5 * np.sin(2 * np.pi * f0 * t) * np.exp(-t / 0.07) + 0.3 * np.sin(2 * np.pi * f0 * 1.47 * t) * np.exp(-t / 0.05)
    return norm(x * np.minimum(1, t / 0.0008), amp)


def tick(amp, seed):
    """A ratchet tick: a tiny bright click."""
    n = int(0.05 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    return norm(band(rng.standard_normal(n), 3000, 11000) * np.exp(-t / 0.004), amp)


def pad_chord(freqs, dur, amp, seed, fc=600.0):
    """Detuned saw stacks, slow attack and release, dark low-pass: a warm, quiet bed."""
    n = int((dur + 1.4) * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    for f in freqs:
        for det in (-0.12, 0.0, 0.12):
            ph = rng.uniform(0, 2 * np.pi)
            for k in range(1, 7):
                x += np.sin(2 * np.pi * f * (1 + det / 100) * k * t + ph * k) / k ** 1.2
    env = np.minimum(1, t / 0.6) * np.where(t < dur, 1.0, np.exp(-(t - dur) / 0.5))
    return norm(onepole_lp(x * env, fc), amp)


def marimba(f, amp, dur=0.7):
    """A marimba note: fundamental + the 4th and 10th partials (bar modes), a woody fast decay."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = (np.sin(2 * np.pi * f * t) * np.exp(-t / 0.28) + 0.25 * np.sin(2 * np.pi * f * 3.93 * t) * np.exp(-t / 0.05)
         + 0.06 * np.sin(2 * np.pi * f * 9.2 * t) * np.exp(-t / 0.015))
    return norm(x * np.minimum(1, t / 0.002), amp)


def bell(f, amp, dur=2.2):
    """A struck FM bell (carrier f, modulator 1.4 f, index falling)."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    idx = 3.0 * np.exp(-t / 0.4)
    x = np.sin(2 * np.pi * f * t + idx * np.sin(2 * np.pi * f * 1.4 * t)) * np.exp(-t / 0.9)
    return norm(x * np.minimum(1, t / 0.002), amp)


def stab(freqs, amp, dur=0.3, fall=False):
    """A soft low stab: saw stacks through a low-pass that opens fast and closes; fall=True bends it down."""
    n = int((dur + 0.5) * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    bend = np.ones(n)
    if fall:
        bend = 1 - 0.2 * np.clip((t - dur * 0.4) / (dur + 0.3), 0, 1) ** 1.5
    for f in freqs:
        ph = np.cumsum(f * bend) / SR
        for k in range(1, 10):
            x += np.sin(2 * np.pi * k * ph) / k
    env = np.minimum(1, t / 0.01) * np.where(t < dur, 1.0, np.exp(-(t - dur) / (0.3 if fall else 0.1)))
    bright = onepole_lp(x, 2000.0) * np.exp(-t / 0.08)
    dark = onepole_lp(x, 600.0)
    return norm((0.5 * bright + dark) * env, amp)


def reverb(x, secs=1.6, mix=0.2, seed=7):
    rng = np.random.default_rng(seed)
    n = int(secs * SR)
    t = np.arange(n) / SR
    outs = []
    for ch in range(2):
        ir = rng.standard_normal(n) * np.exp(-t * 6.9 / secs)
        k = np.exp(-np.arange(32) / 7.0)
        ir = np.convolve(ir, k / k.sum(), mode="same")
        ir[: int(0.02 * SR)] = 0
        ir /= np.sqrt((ir ** 2).sum())
        m = len(x) + n - 1
        nfft = 1 << (m - 1).bit_length()
        wet = np.fft.irfft(np.fft.rfft(x, nfft) * np.fft.rfft(ir, nfft), nfft)
        full = wet[: len(x)].copy()           # the reverb tail past the end wraps to the start (the Short loops)
        tail = wet[len(x): m]
        full[: len(tail)] += tail
        outs.append((1 - mix) * x + mix * full * 2.0)
    return np.stack(outs, 1)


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
    t_five = W(1, "Five")
    t_draw0, t_draw1 = W(5, "prototype"), W(5, "Five", 0)
    t_failed = W(5, "failed")
    t_stop0, t_stop1 = t_failed + 0.05, t_failed + 1.5 * beat + 0.05
    t_ped0, t_ped1 = L(6) - 0.3, L(7) - 0.25                 # pedal C (the makers said no)
    t_lift, t_back = L(7) - 0.25, L(12) - 0.1
    t_gf, t_14, t_no = W(7, "G-Force"), W(10, "Fourteen"), W(6, "no")
    pad = int(4 * SR)
    pd, bs, dr, mr, br, fx = (np.zeros(N + pad) for _ in range(6))

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    minor = [("Em", ["E3", "G3", "B3"], ["E2", "E2", "B1", "D2"]), ("C", ["E3", "G3", "C4"], ["C2", "C2", "G1", "B1"]),
             ("G", ["D3", "G3", "B3"], ["G1", "G1", "D2", "F#2"]), ("D", ["D3", "F#3", "A3"], ["D2", "D2", "A1", "C#2"])]
    lift = [("G", ["D3", "G3", "B3"], ["G1", "G1", "D2", "B1"]), ("D", ["D3", "F#3", "A3"], ["D2", "D2", "A1", "F#2"]),
            ("Em", ["E3", "G3", "B3"], ["E2", "E2", "B1", "G2"]), ("C", ["E3", "G3", "C4"], ["C2", "C2", "G1", "E2"])]
    b7 = ("B7", ["D#3", "A3", "B3"], ["B1", "B1", "F#2", "A1"])
    motif_minor = [["E4", "G4", "B4", "G4"], ["E4", "G4", "C5", "G4"], ["D4", "G4", "B4", "G4"], ["D4", "F#4", "A4", "F#4"]]
    motif_lift = [["D4", "G4", "B4", "D5"], ["D4", "F#4", "A4", "D5"], ["E4", "G4", "B4", "E5"], ["E4", "G4", "C5", "E5"]]
    seed = 1
    last = nbars - 1
    for b in range(nbars):
        t0 = b * bar
        lifted = t_lift - 0.3 <= t0 < t_back - 0.3 and b != last
        name, ch, walk = (lift if lifted else minor)[b % 4]
        mot = (motif_lift if lifted else motif_minor)[b % 4]
        if b == last:
            name, ch, walk = b7
            mot = ["D#4", "F#4", "A4", "F#4"]
        pedal = t_ped0 <= t0 + bar * 0.5 < t_ped1
        if pedal:
            ch, walk = ["E3", "G3", "C4"], ["C2", "C2", "C2", "C2"]
        put(pd, pad_chord([hz(n) for n in ch], bar, 0.085, seed), t0)
        seed += 1
        for k in range(4):
            tb = t0 + k * beat
            if t_stop0 <= tb < t_stop1:
                continue
            put(bs, pluck_bass(hz(walk[k]), beat * 0.9, (0.25 if k % 2 == 0 else 0.2) * (0.75 if pedal else 1.0)), tb)
            if not pedal:
                if k % 2 == 0:
                    put(dr, kick(0.11), tb)
            if k % 2 == 1:
                put(dr, tap(0.055, seed + k, 2300 if k == 1 else 2050), tb)
            put(dr, tick(0.02, seed + 30 + k), tb + beat / 2)
        # the marimba motif: eighths on beats 1-2 (sixteenths while the log is drawn); rests in the stop and pedal
        dense = t_draw0 - 0.1 <= t0 + bar * 0.5 <= t_draw1 + 0.3
        if not pedal and not (t_stop0 - beat <= t0 + beat < t_stop1):
            step = beat / 4 if dense else beat / 2
            reps = 4 if dense else 1
            for r in range(reps):
                for j, nt in enumerate(mot):
                    tt = t0 + (r * 4 + j) * step
                    if t_stop0 <= tt < t_stop1 or tt >= t0 + bar:
                        continue
                    put(mr, marimba(hz(nt), 0.06 if not dense else 0.05), tt)
            if not dense:
                put(mr, marimba(hz(mot[2]) * 2, 0.035), t0 + 2 * beat + beat / 2)    # the answer
    # stabs and bells on the hits
    put(br, stab([hz(n) for n in ("E3", "G3", "B3", "E4")], 0.14, 0.26), t_five - 0.02)
    put(br, stab([hz(n) for n in ("C3", "Eb3", "G3", "C4")], 0.14, 0.4, fall=True), t_failed - 0.02)
    put(br, stab([hz(n) for n in ("C2", "G2", "C3")], 0.12, 0.3), t_no - 0.02)
    put(mr, bell(hz("B5"), 0.06), t_gf - 0.02)
    put(mr, bell(hz("G5"), 0.05), t_14 - 0.02)
    # the room: night air in the shed and the lamp's hum (loops)
    rng = np.random.default_rng(77)
    tt = np.arange(N + pad) / SR
    hum = sum(np.sin(2 * np.pi * 50 * k * tt + k) / k ** 1.6 for k in (1, 2, 3))
    air = band(rng.standard_normal(N + pad), 120, 2500) * (0.9 + 0.1 * np.sin(2 * np.pi * tt / dur * 3))
    fx += norm(hum, 0.004) + norm(air, 0.014)
    for buf in (pd, bs, dr, mr, br, fx):                  # loop: what rings past the end wraps to the start
        buf[:len(buf) - N] += buf[N:]
    pd, bs, dr, mr, br, fx = pd[:N], bs[:N], dr[:N], mr[:N], br[:N], fx[:N]
    music = pd + bs + dr + mr + br
    st = reverb(music)
    st += np.stack([fx, fx], 1)
    st *= 0.5 / max(np.abs(st).max(), 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), stop {t_stop0:.2f}-"
          f"{t_stop1:.2f}, pedal {t_ped0:.2f}-{t_ped1:.2f}, lift {t_lift:.2f}-{t_back:.2f}")


if __name__ == "__main__":
    main()
