"""The film's score, synthesised here (nothing to license): night shift on the bottling line. A steady pulse in
D minor, 4/4 at about 100 bpm: a soft low bass on the eighths, a glass "tink" on the off-beats (bottles touching on the
line), a muted mallet picking out the chord, a warm pad and a soft machine thump on beats 1 and 3.
All of it is sines, simple harmonic stacks and filtered noise.

  python3 films/132_new_coke_79_days/make_score.py      -> audio/score.wav (48 kHz stereo, exactly the film's length)

The film's length is split into a whole number of 4/4 bars, so the music ends where it began and the Short loops
seamlessly: the last bar is A7, leading back to the first Dm. Lines 1-4 run on Dm Bb F C; on "replaced" (line 5) the
pulse stops for one bar (pad and bass only); the hotline (line 6) runs on darker Gm A7 with the mallet in sixteenths;
from "came back" (line 7) the chords turn to the major side (F C Bb F) until the loop line; the glass tinks stop under
the twist (line 9) for a breath. Timing comes from scene.py (audio/timing.json + words.json), so a new voice re-times
it. mix_soundtrack.py ducks it under the voice."""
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


def hz(name):
    """'A4', 'C#5', 'Bb3' -> Hz (equal temperament)."""
    names = {"C": -9, "D": -7, "E": -5, "F": -4, "G": -2, "A": 0, "B": 2}
    n = names[name[0]]
    rest = name[1:]
    if rest[0] in "#b":
        n += 1 if rest[0] == "#" else -1
        rest = rest[1:]
    return A4 * 2 ** ((n + 12 * (int(rest) - 4)) / 12)


MAIN = ["Dm", "Bb", "F", "C"]
DARK = ["Gm", "A7"]
BRIGHT = ["F", "C", "Bb", "F"]
CHORD = {"Dm": ["D3", "F3", "A3"], "Bb": ["D3", "F3", "Bb3"], "F": ["F3", "A3", "C4"], "C": ["E3", "G3", "C4"],
         "Gm": ["D3", "G3", "Bb3"], "A7": ["C#3", "G3", "A3"]}
BASS = {"Dm": "D2", "Bb": "Bb1", "F": "F1", "C": "C2", "Gm": "G1", "A7": "A1"}
ARP = {"Dm": ["D4", "F4", "A4", "F4"], "Bb": ["D4", "F4", "Bb4", "F4"], "F": ["F4", "A4", "C5", "A4"], "C": ["E4", "G4", "C5", "G4"],
       "Gm": ["D4", "G4", "Bb4", "G4"], "A7": ["C#4", "E4", "G4", "A4"]}


def mallet(freq, amp, seed=0, decay=0.35):
    """A muted mallet: fundamental, a 4x partial that dies fast, a soft knock."""
    n = int(decay * 3 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.sin(2 * np.pi * freq * t) * np.exp(-t / decay)
    x += 0.25 * np.sin(2 * np.pi * freq * 3.98 * t + rng.uniform(0, 6.28)) * np.exp(-t / (decay * 0.15))
    x += 0.04 * rng.standard_normal(n) * np.exp(-t / 0.003)
    return x * np.minimum(1.0, t / 0.002) * amp


def bass(freq, dur, amp):
    """A soft low bass note: sine + a little second and third harmonic, short decay."""
    n = int((dur + 0.2) * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * freq * t) + 0.3 * np.sin(4 * np.pi * freq * t) + 0.1 * np.sin(6 * np.pi * freq * t)
    env = np.minimum(1.0, t / 0.008) * np.exp(-t / (dur * 0.9))
    return x * env * amp


def pad(freqs, dur, amp, seed=0):
    """A warm pad: two slightly detuned stacks per note, slow attack and release."""
    n = int((dur + 0.6) * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    for f in freqs:
        for det in (-0.003, 0.003):
            ph = rng.uniform(0, 6.28)
            for k in range(1, 5):
                x += np.sin(2 * np.pi * f * (1 + det) * k * t + ph * k) / k ** 1.6
    env = np.minimum(1.0, t / 0.35)
    nd = int(dur * SR)
    env[nd:] *= np.exp(-(t[nd:] - dur) / 0.3)
    return x / (3.0 * len(freqs)) * env * amp


def tick(amp, seed=0):
    """A light clock tick: a very short band of high noise."""
    n = int(0.03 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = rng.standard_normal(n)
    x = np.diff(np.concatenate([[0], x]))
    return x * np.exp(-t / 0.004) * amp


def tink(freq, amp, seed=0):
    """A glass tink: two inharmonic partials that ring briefly (bottles touching)."""
    n = int(0.5 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.sin(2 * np.pi * freq * t) * np.exp(-t / 0.09)
    x += 0.5 * np.sin(2 * np.pi * freq * 2.76 * t + rng.uniform(0, 6.28)) * np.exp(-t / 0.05)
    x += 0.2 * np.sin(2 * np.pi * freq * 5.4 * t) * np.exp(-t / 0.02)
    return x * np.minimum(1.0, t / 0.0015) * amp


def thump(amp):
    """A soft machine thump: a short low sine drop."""
    n = int(0.25 * SR)
    t = np.arange(n) / SR
    f = 70 * np.exp(-t / 0.08) + 42
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.07) * amp


def onepole_lp(x, fc):
    n = len(x)
    nfft = 1 << (n - 1).bit_length()
    f = np.fft.rfftfreq(nfft, 1 / SR)
    h = 1 / np.sqrt(1 + (f / fc) ** 2)
    return np.fft.irfft(np.fft.rfft(x, nfft) * h, nfft)[:n]


def reverb(x, secs=2.4, mix=0.3, seed=7):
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
    T = m.Timing(doc)
    L, W, E = T.L, T.W, T.E
    dur = doc.duration
    N = int(round(dur * SR))
    nbars = max(4, int(round(dur / (4 * 60 / 100.0))))
    bar = dur / nbars
    beat = bar / 4
    t_stop = W(5, "replaced")                                       # one bar of pad and bass only
    t_dark0, t_dark1 = L(6) - 0.15, W(7, "came") - 0.1              # the hotline: darker chords, sixteenths
    t_bright0, t_bright1 = W(7, "came") - 0.1, L(12) - 0.1          # the return: the major side
    t_breath0, t_breath1 = L(9) - 0.05, W(9, "loved")               # no glass under the twist
    chords = []
    for b in range(nbars):
        tm = b * bar + bar * 0.5
        if b == nbars - 1:
            chords.append("A7")
        elif t_dark0 <= tm < t_dark1:
            chords.append(DARK[(b - int(t_dark0 / bar)) % 2])
        elif t_bright0 <= tm < t_bright1:
            chords.append(BRIGHT[(b - int(t_bright0 / bar)) % 4])
        else:
            chords.append(MAIN[b % 4])
    assert chords[0] == "Dm" and chords[-1] == "A7"
    x = np.zeros(N + int(5 * SR))
    mal, low, pd, gl, th = (np.zeros_like(x) for _ in range(5))

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    seed = 1
    for b, ch in enumerate(chords):
        tb = b * bar
        tm = tb + bar * 0.5
        put(pd, pad([hz(nm) for nm in CHORD[ch]], bar * 0.98, 0.06, seed), tb)
        quiet = t_stop - 0.1 <= tm < t_stop + bar - 0.1
        for k in range(8):
            put(low, bass(hz(BASS[ch]), beat * 0.45, 0.16 if k % 2 == 0 else 0.1), tb + k * beat / 2)
        if quiet:
            continue
        for k in (0, 2):
            put(th, thump(0.22), tb + k * beat)
        for k in range(8):
            t0 = tb + k * beat / 2
            put(mal, mallet(hz(ARP[ch][k % 4]), 0.045 if k % 2 == 0 else 0.03, seed), t0)
            seed += 1
            if t_dark0 <= t0 < t_dark1:
                put(mal, mallet(hz(ARP[ch][(k + 2) % 4]) * 2, 0.024, seed), t0 + beat / 4)
                seed += 1
        if not (t_breath0 <= tm < t_breath1):
            for k in range(4):
                put(gl, tink(hz("E6") * (1.0 if k % 2 == 0 else 1.122), 0.035, seed), tb + k * beat + beat / 2)
                seed += 1
    for buf in (mal, low, pd, gl, th):                                     # loop: what rings past the end wraps
        buf[:len(buf) - N] += buf[N:]
    mal, low, pd, gl, th = mal[:N], low[:N], pd[:N], gl[:N], th[:N]
    mixd = onepole_lp(mal, 5200.0) + onepole_lp(pd, 2200.0) + onepole_lp(low, 700.0) + onepole_lp(gl, 9000.0) * 0.8 \
        + onepole_lp(th, 400.0)
    st = reverb(mixd)
    peak = np.abs(st).max()
    st *= 0.5 / max(peak, 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), stop at {t_stop:.2f}, "
          f"dark {t_dark0:.2f}-{t_dark1:.2f}, bright {t_bright0:.2f}-{t_bright1:.2f}; chords {' '.join(chords)}")


if __name__ == "__main__":
    main()
