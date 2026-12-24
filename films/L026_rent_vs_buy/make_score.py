"""The film's quiet score, synthesised (no samples, nothing to license): python3 films/L026_rent_vs_buy/make_score.py
-> audio/score.wav (48 kHz stereo). Deterministic: re-running writes the same file.

A homely waltz for the quilt under the lamp: a slow 3/4 (66 beats a minute, a bar = 2.73 s) on a soft FELT PIANO (each
note a few slightly stretched partials with a felt-muted attack: the hammer's thump, quick high decay, a long warm low
tail), in F major: a low root on the first beat, a soft two-note chord on the second and third (the "oom-pah-pah" laid
right back), and every other bar a single melody note from the chord, held. Nothing above about 2.6 kHz: partials past it
are left out and the whole bed goes through a gentle low-pass, so it never competes with the voice's consonants.
Each chapter's progression swells in after its first line starts and dies away inside the turn (the U label's thimble tap
is heard alone); the finale swells in under the lift-off, cadences (B flat, C, F) as the whole quilt is reached and holds F
through the end screen, about 5 dB lower once the voice has ended, fading with the picture. mix_soundtrack.py ducks it:
    mix_soundtrack.py --project films/L026_rent_vs_buy --music audio/score.wav --music-db -5 --sfx-db -8 \
        --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4

    I  F  Dm  Bb  C      II  Dm  Bb  F  C      III  Am  Dm  Bb  C      IV  Bb  F  Gm  C
    V  F  Am  Bb  C  F  Dm  Gm  C            VI  Dm  Bb  F  C  Bb  C  F  F            finale  Bb  C  F ...
"""
import json
import math
import pathlib
import subprocess
import sys
import wave

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
SR = 48000
BPM = 66.0
BEAT = 60.0 / BPM
BAR = 3 * BEAT
FMAX = 2600.0                                    # no partial above this

timing = json.loads((HERE / "audio" / "timing.json").read_text())
DUR = timing["total_duration"]
seg = {s["id"]: s for s in timing["segments"]}
LINES = {1: (1, 20), 2: (21, 35), 3: (36, 53), 4: (54, 71), 5: (72, 85), 6: (86, 106)}

NOTE = {n: i for i, n in enumerate(["C", "Db", "D", "Eb", "E", "F", "Gb", "G", "Ab", "A", "Bb", "B"])}


def hz(name, octave):
    return 440.0 * 2 ** ((NOTE[name] + 12 * (octave + 1) - 69) / 12.0)


# chords: (root, third, fifth) by name; the bass plays the root in octave 2, the chord in octave 3-4
CH = {"F": ("F", "A", "C"), "Dm": ("D", "F", "A"), "Bb": ("Bb", "D", "F"), "C": ("C", "E", "G"), "Am": ("A", "C", "E"),
      "Gm": ("G", "Bb", "D")}
PROG = {1: ["F", "Dm", "Bb", "C"], 2: ["Dm", "Bb", "F", "C"], 3: ["Am", "Dm", "Bb", "C"], 4: ["Bb", "F", "Gm", "C"],
        5: ["F", "Am", "Bb", "C", "F", "Dm", "Gm", "C"], 6: ["Dm", "Bb", "F", "C", "Bb", "C", "F", "F"]}
FINALE = ["Bb", "C", "F", "F", "Bb", "F", "F", "F", "F"]


def piano(f, dur, vel, seed):
    """one felt-piano note: stretched partials up to FMAX, each with its own decay; a felt attack and a hammer thump"""
    rng = np.random.default_rng(seed)
    n = int((dur + 0.25) * SR)
    t = np.arange(n) / SR
    tau0 = 2.6 * (220.0 / f) ** 0.45                      # low notes ring longer
    out = np.zeros(n)
    for k in range(1, 9):
        fk = f * k * math.sqrt(1 + 0.00035 * k * k)
        if fk > FMAX:
            break
        a = (1.0 / k ** 1.25) * math.exp(-0.5 * (k - 1))   # the felt: upper partials muted
        tau = tau0 / (1 + 0.85 * (k - 1))
        out += a * np.exp(-t / tau) * np.sin(2 * math.pi * fk * t + rng.uniform(0, 6.28))
    att = np.minimum(1.0, t / 0.007) ** 1.5
    out *= att
    th = np.exp(-t / 0.012) * np.sin(2 * math.pi * min(f, 160) * 0.5 * t) * 0.25     # the hammer's soft thump
    out += th
    rel = np.ones(n)                                       # the damper at the note's end
    r0 = int(dur * SR)
    if r0 < n:
        rel[r0:] = np.exp(-np.arange(n - r0) / (0.08 * SR))
    return out * rel * vel


def add(buf, sig, at, pan):
    i0 = int(at * SR)
    if i0 >= buf.shape[0] or i0 + len(sig) <= 0:
        return
    s0 = max(0, -i0)
    i0 = max(0, i0)
    i1 = min(buf.shape[0], i0 + len(sig) - s0)
    x = sig[s0:s0 + (i1 - i0)]
    buf[i0:i1, 0] += x * math.sqrt(0.5 * (1 - pan))
    buf[i0:i1, 1] += x * math.sqrt(0.5 * (1 + pan))


def waltz(buf, t0, t1, prog, seed, mel_every=2):
    """bars of 3/4 from t0 while they start before t1, cycling the progression"""
    rng = np.random.default_rng(seed)
    b = 0
    mel_prev = None
    while t0 + b * BAR < t1:
        name = prog[b % len(prog)]
        r, th, fi = CH[name]
        tb = t0 + b * BAR
        bass_oct = 2 if NOTE[r] >= NOTE["F"] else 3            # F2 .. Bb2, C3 / D3: a warm low root
        add(buf, piano(hz(r, bass_oct), BAR * 0.98, 0.40, seed + 7 * b), tb, -0.15)
        for beat in (1, 2):
            v = 0.24 if beat == 1 else 0.20
            for j, nm in enumerate((th, fi)):
                oc = 3 if NOTE[nm] >= NOTE["E"] else 4
                add(buf, piano(hz(nm, oc), BEAT * 0.9, v, seed + 7 * b + 2 * beat + j), tb + beat * BEAT + 0.012 * j,
                    0.18 + 0.1 * j)
        if b % mel_every == 0:                             # a single melody note, held two beats (sometimes three)
            cand = [hz(x, 5 if NOTE[x] <= NOTE["D"] else 4) for x in (r, th, fi)]
            if mel_prev is not None:
                cand.sort(key=lambda f: abs(math.log(f / mel_prev)))
                pick = cand[0] if rng.random() < 0.6 else cand[1]
            else:
                pick = cand[1]
            mel_prev = pick
            hold = BEAT * (2.0 if rng.random() < 0.6 else 2.9)
            add(buf, piano(pick, hold, 0.30, seed + 500 + b), tb + 0.02, 0.05)
        b += 1


def envelope(n, a_n, r_n):
    e = np.ones(n)
    a_n, r_n = min(a_n, n // 2), min(r_n, n // 2)
    e[:a_n] = np.sin(np.linspace(0, math.pi / 2, a_n)) ** 2
    e[n - r_n:] = np.cos(np.linspace(0, math.pi / 2, r_n)) ** 2
    return e


def section(out, t0, t1, prog, seed, attack=2.6, release=2.2, mel_every=2):
    tmp = np.zeros_like(out)
    waltz(tmp, t0, t1, prog, seed, mel_every)
    i0, i1 = max(0, int(t0 * SR)), min(out.shape[0], int(t1 * SR))
    env = np.zeros(out.shape[0])
    env[i0:i1] = envelope(i1 - i0, int(attack * SR), int(release * SR))
    out += tmp * env[:, None]


def lowpass(x, fc):
    from scipy.signal import butter, sosfiltfilt
    sos = butter(2, fc / (SR / 2), btype="low", output="sos")
    return sosfiltfilt(sos, x, axis=0)


def main():
    out = np.zeros((int(DUR * SR) + 1, 2))
    for ch, (a, b) in LINES.items():
        t0 = seg[a]["start"] - 0.3
        t1 = seg[b]["end"] + 1.3                                    # dies away inside the 2.4 s turn
        section(out, t0, t1, PROG[ch], seed=100 * ch, mel_every=2 if ch != 6 else 2)
    t_fin = seg[106]["end"] - 0.1                                   # the finale: swells under the lift-off, holds the end
    fin = np.zeros_like(out)
    section(fin, t_fin, DUR, FINALE, seed=900, attack=1.8, release=3.0, mel_every=1)
    t_v = seg[108]["end"]                                           # once the voice has ended the mix stops ducking it
    g = np.ones(out.shape[0])
    i0, i1 = int(t_v * SR), int((t_v + 1.5) * SR)
    g[i0:i1] = np.linspace(1.0, 0.56, i1 - i0); g[i1:] = 0.56
    out += fin * g[:, None]
    # a gentle pre-duck: 4 dB down while the narrator speaks (ramps of 0.12 s), so a line's first word never meets the
    # score at full level before the mix's side-chain ducker has closed
    pre = np.ones(out.shape[0])
    for s_ in timing["segments"]:
        a_, b_ = int((s_["start"] - 0.18) * SR), int((s_["end"] + 0.05) * SR)
        pre[max(0, a_):max(0, b_)] = 10 ** (-4 / 20)
    k_ = int(0.12 * SR)
    pre = np.convolve(pre, np.ones(k_) / k_, mode="same")
    out *= pre[:, None]
    out = lowpass(out, 2600.0)
    peak = np.abs(out).max()
    out *= 0.5 / peak                                               # -6 dBFS peak; mix_soundtrack sets the level
    pcm = (out * 32767).astype(np.int16)
    path = HERE / "audio" / "score.wav"
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True)
    lufs = [l for l in r.stderr.splitlines() if l.strip().startswith("I:")]
    print(path, f"{DUR:.2f} s", lufs[-1].strip() if lufs else "")


if __name__ == "__main__":
    sys.exit(main())
