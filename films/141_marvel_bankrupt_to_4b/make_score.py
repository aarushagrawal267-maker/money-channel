"""The film's score and its room, synthesised here (nothing to license): a comic artist's drafting table at night.

Music, a small-hours caper combo in D minor at about 100 bpm (a whole number of bars over the film), swung eighths:
a plucked upright bass walking in quarter notes (Dm | Bb | Gm | A), a brushed snare on 2 and 4 and a soft kick on 1 and
3, a ride cymbal in a swung "ding, ding-da" pattern, a warm low pad, a vibraphone answering on the offbeats, and short
muted-brass stabs (filtered saw stacks) on the big hits: the $4 billion, BANKRUPT (the brass falls and the band stops
for a beat and a half), the $525 million, the lesson. Lines 6-7 (the collateral, non-recourse) sit on a pedal A with
the ride alone; lines 8-9 (Iron Man, Disney) lift to F | C | Bb | C while a vibraphone arpeggio climbs as the dot panel
fills; the lesson stays lifted, and the last bar sits on A7 (the dominant) so the loop closes into D minor. What rings
past the end wraps to the start, so the Short loops seamlessly.

Room (in the same file, so the mixer ducks it with the music): faint night air and the lamp's transformer hum.

Timing comes from scene.py (audio/timing.json + words.json), so a new voice re-times it.

  python3 films/141_marvel_bankrupt_to_4b/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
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
BPM = 100.0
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
    """A plucked upright bass: a few harmonics that die fast (the high ones faster), a thump, a tiny pitch drop."""
    n = int((dur + 0.08) * SR)
    t = np.arange(n) / SR
    bend = 1 + 0.012 * np.exp(-t / 0.03)
    x = np.zeros(n)
    for k, a in ((1, 1.0), (2, 0.55), (3, 0.3), (4, 0.16), (5, 0.08)):
        x += a * np.sin(2 * np.pi * f * k * np.cumsum(bend) / SR) * np.exp(-t / (0.5 / k ** 0.7))
    x += 0.5 * np.sin(2 * np.pi * 70 * t) * np.exp(-t / 0.02)
    env = np.minimum(1, t / 0.004) * np.where(t < dur, 1.0, np.exp(-(t - dur) / 0.04))
    return norm(onepole_lp(x * env, 900.0), amp)


def kick(amp):
    n = int(0.3 * SR)
    t = np.arange(n) / SR
    f = 46 + 60 * np.exp(-t / 0.03)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.12)
    return norm(x, amp)


def brush(amp, seed, dur=0.16):
    """A brushed snare: band-passed noise with a soft attack and a short smear."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = band(rng.standard_normal(n), 700, 6000) * np.minimum(1, t / 0.008) * np.exp(-t / 0.06)
    return norm(x, amp)


def ride(amp, seed, dur=0.6):
    """A ride cymbal tap: bright noise with a metallic ring (inharmonic partials)."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = band(rng.standard_normal(n), 5000, 13000) * np.exp(-t / 0.18)
    for f in (3150, 4420, 5870):
        x += 0.25 * np.sin(2 * np.pi * f * t) * np.exp(-t / 0.35)
    x *= np.minimum(1, t / 0.001)
    return norm(x, amp)


def pad_chord(freqs, dur, amp, seed, fc=650.0):
    """Detuned saw stacks, slow attack and release, dark low-pass: a warm, quiet bed."""
    n = int((dur + 1.4) * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    for f in freqs:
        for det in (-0.1, 0.0, 0.1):
            ph = rng.uniform(0, 2 * np.pi)
            for k in range(1, 7):
                x += np.sin(2 * np.pi * f * (1 + det / 100) * k * t + ph * k) / k ** 1.2
    env = np.minimum(1, t / 0.6) * np.where(t < dur, 1.0, np.exp(-(t - dur) / 0.5))
    return norm(onepole_lp(x * env, fc), amp)


def vibe(f, amp, dur=1.4):
    """A vibraphone note: sine + a little 4th partial, a soft mallet attack, a slow motor tremolo."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = (np.sin(2 * np.pi * f * t) + 0.12 * np.sin(2 * np.pi * f * 4.0 * t) * np.exp(-t / 0.08))
    x *= np.exp(-t / 0.75) * (1 + 0.25 * np.sin(2 * np.pi * 5.5 * t)) * np.minimum(1, t / 0.004)
    return norm(x, amp)


def brass(freqs, amp, dur=0.32, fall=False):
    """A muted brass stab: saw stacks through a low-pass that opens fast and closes (the 'blat'); fall=True bends the
    chord down at the end (a fall-off)."""
    n = int((dur + 0.5) * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    bend = np.ones(n)
    if fall:
        bend = 1 - 0.18 * np.clip((t - dur * 0.6) / (dur + 0.3), 0, 1) ** 1.5
    for f in freqs:
        ph = np.cumsum(f * bend) / SR
        for k in range(1, 12):
            x += np.sin(2 * np.pi * k * ph) / k
    env = np.minimum(1, t / 0.012) * np.where(t < dur, 1.0, np.exp(-(t - dur) / (0.25 if fall else 0.08)))
    bright = onepole_lp(x, 2600.0) * np.exp(-t / 0.09)
    dark = onepole_lp(x, 700.0)
    return norm((0.6 * bright + dark) * env, amp)


def reverb(x, secs=1.8, mix=0.22, seed=7):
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
    sw = beat * 2 / 3                                      # the swung second eighth
    t_four, t_bank, t_525, t_own = W(1, "Four"), W(3, "bankruptcy"), W(5, "five", 1), W(10, "own")
    t_stop0, t_stop1 = t_bank + 0.05, t_bank + 1.5 * beat + 0.05   # the band stops after BANKRUPT
    t_ped0, t_ped1 = L(6) - 0.3, L(8) - 0.2                # pedal A, ride alone (collateral, non-recourse)
    t_lift = L(8) - 0.2                                    # Iron Man, Disney, the lesson: lifted
    t_back = L(11) - 0.1                                   # the loop line: back to D minor, A7 last
    t_dots0, t_dots1 = W(9, "Disney"), W(9, "characters") + 0.1
    pad = int(4 * SR)
    pd, bs, dr, vb, br, fx = (np.zeros(N + pad) for _ in range(6))

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    minor = [("D", ["D3", "F3", "A3"], ["D2", "F2", "A2", "C3"]), ("Bb", ["D3", "F3", "Bb3"], ["Bb1", "D2", "F2", "A2"]),
             ("Gm", ["D3", "G3", "Bb3"], ["G1", "Bb1", "D2", "F2"]), ("A", ["C#3", "E3", "A3"], ["A1", "C#2", "E2", "G2"])]
    lift = [("F", ["C3", "F3", "A3"], ["F1", "A1", "C2", "E2"]), ("C", ["C3", "E3", "G3"], ["C2", "E2", "G2", "B1"]),
            ("Bb", ["D3", "F3", "Bb3"], ["Bb1", "D2", "F2", "A2"]), ("C", ["C3", "E3", "G3"], ["C2", "E2", "G2", "E2"])]
    a7 = ("A7", ["C#3", "G3", "A3"], ["A1", "C#2", "E2", "G2"])
    vib_minor = [["A4", "F5"], ["F4", "D5"], ["G4", "D5"], ["E4", "C#5"]]
    vib_lift = [["A4", "C5"], ["G4", "E5"], ["F4", "D5"], ["G4", "E5"]]
    seed = 1
    last = nbars - 1
    for b in range(nbars):
        t0 = b * bar
        lifted = t_lift - 0.3 <= t0 < t_back - 0.3 and b != last
        name, ch, walk = (lift if lifted else minor)[b % 4]
        vibs = (vib_lift if lifted else vib_minor)[b % 4]
        if b == last:
            name, ch, walk = a7
            vibs = ["G4", "C#5"]
        pedal = t_ped0 <= t0 + bar * 0.5 < t_ped1
        if pedal:
            ch, walk = ["C#3", "E3", "A3"], ["A1", "A1", "A1", "A1"]
        put(pd, pad_chord([hz(n) for n in ch], bar, 0.09, seed), t0)
        seed += 1
        for k in range(4):
            tb = t0 + k * beat
            if t_stop0 <= tb < t_stop1:
                continue
            put(bs, pluck_bass(hz(walk[k]), beat * 0.92, (0.26 if k % 2 == 0 else 0.21) * (0.7 if pedal else 1.0)), tb)
            if not pedal:
                if k % 2 == 0:
                    put(dr, kick(0.11), tb)
                else:
                    put(dr, brush(0.07, seed + k), tb)
            # the ride: ding (beat), ding-da on 2 and 4 (the swung eighth before the next beat)
            put(dr, ride(0.045 if k % 2 == 0 else 0.05, seed + 10 + k), tb)
            if k % 2 == 1:
                put(dr, ride(0.03, seed + 20 + k), tb + sw)
        if not (t_stop0 <= t0 + 1.5 * beat < t_stop1):
            for j, nt in enumerate(vibs):                  # vibes answer on the "and" of 2
                put(vb, vibe(hz(nt), 0.05), t0 + beat + sw + 0.015 * j)
    # vibraphone arpeggio climbing while the dot panel fills
    arp = ["F4", "A4", "C5", "E5", "F5", "A5", "C6", "E6"]
    for j, nt in enumerate(arp):
        put(vb, vibe(hz(nt), 0.045, 1.0), t_dots0 + (t_dots1 - t_dots0) * j / (len(arp) - 1))
    # brass stabs on the hits
    put(br, brass([hz(n) for n in ("D3", "F3", "A3", "D4")], 0.16, 0.28), t_four - 0.02)
    put(br, brass([hz(n) for n in ("Bb2", "D3", "F3", "Bb3")], 0.15, 0.36, fall=True), t_bank - 0.03)
    put(br, brass([hz(n) for n in ("C3", "E3", "G3", "C4")], 0.13, 0.24), t_525 - 0.02)
    put(br, brass([hz(n) for n in ("F3", "A3", "C4", "F4")], 0.15, 0.3), t_own - 0.02)
    # the room: night air and the lamp's transformer hum (loops)
    rng = np.random.default_rng(77)
    tt = np.arange(N + pad) / SR
    hum = sum(np.sin(2 * np.pi * 60 * k * tt + k) / k ** 1.6 for k in (1, 2, 3))
    air = band(rng.standard_normal(N + pad), 150, 3000) * (0.9 + 0.1 * np.sin(2 * np.pi * tt / dur * 3))
    fx += norm(hum, 0.004) + norm(air, 0.014)
    for buf in (pd, bs, dr, vb, br, fx):                  # loop: what rings past the end wraps to the start
        buf[:len(buf) - N] += buf[N:]
    pd, bs, dr, vb, br, fx = pd[:N], bs[:N], dr[:N], vb[:N], br[:N], fx[:N]
    music = pd + bs + dr + vb + br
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
