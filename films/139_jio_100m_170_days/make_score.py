"""The film's score and its weather, synthesised here (nothing to license): a telecom tower in the monsoon at night.

Music, in D minor at about 100 bpm (a whole number of bars over the film): a soft analogue-style pad (detuned saw stacks
through a dark low-pass, Dm | Bb | F | C), a pulsing low synth bass on the eighths (ducked on every beat like a
sidechain), and "signal pings": short glassy sine plucks on the chord tones, sparse at first, then running in
sixteenths through the 170 days (lines 5-6) and stopping on 'a hundred million' with a soft cymbal swell. A low roll of
distant thunder carries the dive down the tower (after line 2). After 'gift' (line 9) the pulse stops for a bar and the
pad holds. The lesson (lines 11-12) lifts to Bb | F | C | Dm, and the last bar sits on A (the dominant) so the loop
closes into D minor. What rings past the end wraps to the start, so the Short loops seamlessly.

Weather (part of the same file, so the mixer ducks it with the music): steady monsoon rain (shaped noise with a slow
flutter) and a few drips off the steel, all film long.

Timing comes from scene.py (audio/timing.json + words.json), so a new voice re-times it.

  python3 films/139_jio_100m_170_days/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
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


def pad_chord(freqs, dur, amp, seed, fc=900.0):
    """Detuned saw stacks, slow attack and release, dark low-pass: a warm analogue pad."""
    n = int((dur + 1.6) * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    for f in freqs:
        for det in (-0.14, 0.0, 0.14):
            ph = rng.uniform(0, 2 * np.pi)
            vib = 1 + 0.0012 * np.sin(2 * np.pi * 4.6 * t + ph)
            for k in range(1, 9):
                x += np.sin(2 * np.pi * f * (1 + det / 100) * k * t * vib + ph * k) / k ** 1.1
    env = np.minimum(1, t / 0.6) * np.where(t < dur, 1.0, np.exp(-(t - dur) / 0.5))
    x = onepole_lp(x * env, fc)
    return x / max(1e-9, np.abs(x).max()) * amp


def bass_note(f, dur, amp):
    """A low synth bass note: a sine with a little saw, a quick attack and a short decay."""
    n = int((dur + 0.05) * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) + 0.25 * sum(np.sin(2 * np.pi * f * k * t) / k for k in range(2, 6))
    env = np.minimum(1, t / 0.006) * np.exp(-t / (dur * 0.7))
    x = onepole_lp(x * env, 420.0)
    return x / max(1e-9, np.abs(x).max()) * amp


def bell(f, amp, dur=1.6):
    """A soft bell: a fundamental and two inharmonic partials, each decaying at its own rate."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = (np.sin(2 * np.pi * f * t) * np.exp(-t / 0.9) + 0.45 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t / 0.35)
         + 0.2 * np.sin(2 * np.pi * f * 5.40 * t) * np.exp(-t / 0.15))
    x *= np.minimum(1, t / 0.002)
    return x / max(1e-9, np.abs(x).max()) * amp


def roll(dur, amp, seed, beat):
    """A snare-like drum roll: filtered noise strokes on sixteenth-note triplets, rising to amp."""
    n = int((dur + 0.3) * SR)
    rng = np.random.default_rng(seed)
    x = np.zeros(n)
    step = beat / 6
    k = 0
    while k * step < dur:
        i = int(k * step * SR)
        m = int(0.09 * SR)
        tt = np.arange(m) / SR
        s = band(rng.standard_normal(m), 900, 7000) * np.exp(-tt / 0.03)
        g = (0.2 + 0.8 * (k * step / dur) ** 1.6) * (1.0 if k % 3 == 0 else 0.7)
        j = min(n, i + m)
        x[i:j] += s[: j - i] * g
        k += 1
    return x / max(1e-9, np.abs(x).max()) * amp


def swell(amp, seed, dur=2.2):
    """A soft cymbal swell after a reveal: bright noise, a quick bloom, a long tail."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = band(rng.standard_normal(n), 4000, 14000) * np.minimum(1, t / 0.03) * np.exp(-t / 0.7)
    return x / max(1e-9, np.abs(x).max()) * amp


def reverb(x, secs=2.4, mix=0.28, seed=7):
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




def ping(f, amp, dur=0.5):
    """A glassy signal ping: a sine and its octave with a fast decay and a touch of shimmer."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.12) + 0.3 * np.sin(2 * np.pi * f * 2.0 * t) * np.exp(-t / 0.05)
    x *= np.minimum(1, t / 0.0015)
    return x / max(1e-9, np.abs(x).max()) * amp


def thunder(dur, amp, seed):
    """Distant thunder: low-passed noise that swells and rolls away, with a few slower crumbles."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = band(rng.standard_normal(n), 25, 220)
    crumble = 1 + 0.6 * np.abs(band(rng.standard_normal(n), 2, 9)) / 0.05
    env = np.minimum(1, t / 0.35) ** 2 * np.exp(-np.maximum(0, t - 0.35) / (dur * 0.35))
    x = x * env * np.clip(crumble / crumble.max() * 2, 0.3, 1.5)
    return x / max(1e-9, np.abs(x).max()) * amp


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
    t_hund = W(6, "hundred")
    t_run0 = L(5) - 0.2                                   # pings run in sixteenths through the 170 days
    t_gift = W(9, "gift")
    t_hush1 = t_gift + bar                                # the pulse is silent for a bar after 'gift'
    t_les = L(11) - 0.2                                   # the lesson: lifts to Bb
    t_dive = E(2)
    pad = int(4 * SR)
    pd, bs, bl, fx = (np.zeros(N + pad) for _ in range(4))

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    seed = 1
    minor = [[hz("D2"), hz("A2"), hz("D3"), hz("F3")], [hz("Bb1"), hz("F2"), hz("Bb2"), hz("D3")],
             [hz("F2"), hz("C3"), hz("F3"), hz("A3")], [hz("C2"), hz("G2"), hz("C3"), hz("E3")]]
    lift = [[hz("Bb1"), hz("F2"), hz("Bb2"), hz("D3")], [hz("F2"), hz("C3"), hz("F3"), hz("A3")],
            [hz("C2"), hz("G2"), hz("C3"), hz("E3")], [hz("D2"), hz("A2"), hz("D3"), hz("F3")]]
    dom = [hz("A1"), hz("E2"), hz("A2"), hz("C#3")]
    roots_minor = ["D2", "Bb1", "F1", "C2"]
    roots_lift = ["Bb1", "F1", "C2", "D2"]
    tones_minor = [["D5", "F5", "A5", "D6"], ["Bb4", "D5", "F5", "Bb5"], ["F5", "A5", "C6", "F6"], ["C5", "E5", "G5", "C6"]]
    tones_lift = [["Bb4", "D5", "F5", "Bb5"], ["F5", "A5", "C6", "F6"], ["C5", "E5", "G5", "C6"], ["D5", "F5", "A5", "D6"]]
    last = nbars - 1
    for b in range(nbars):
        t0 = b * bar
        lesson = t0 >= t_les - 0.3 and b != last
        ch = (lift if lesson else minor)[b % 4]
        if b == last:
            ch = dom                                      # the last bar: A (the dominant) back into D minor at the loop
        put(pd, pad_chord(ch, bar, 0.15, seed), t0)
        seed += 1
    for b in range(nbars):
        lesson = b * bar >= t_les - 0.3 and b != last
        rn = (roots_lift if lesson else roots_minor)[b % 4]
        if b == last:
            rn = "A1"
        for k in range(8):
            t0 = b * bar + k * beat / 2
            if t_gift - 0.05 <= t0 < t_hush1:
                continue
            acc = 1.0 if k % 2 == 0 else 0.55
            put(bs, bass_note(hz(rn), beat / 2, 0.26 * acc), t0)
        tones = (tones_lift if lesson else tones_minor)[b % 4]
        if b == last:
            tones = ["A4", "C#5", "E5", "A5"]
        for k in range(16):
            tk = b * bar + k * beat / 4
            run = t_run0 <= tk < t_hund - 0.03
            if t_gift - 0.05 <= tk < t_hush1:
                continue
            if run:
                g = 0.035 + 0.03 * (tk - t_run0) / max(0.1, t_hund - t_run0)
                put(bl, ping(hz(tones[k % 4]), g), tk)
            elif k in (2, 7, 10, 15) and not (t_hund <= tk < t_hund + bar / 2):
                put(bl, ping(hz(tones[(k // 2) % 4]), 0.03), tk)
    # the arrival of 'a hundred million': a soft swell; the dive: distant thunder
    put(fx, swell(0.05, seed), t_hund)
    seed += 1
    put(fx, thunder(3.2, 0.12, seed), t_dive - 0.25)
    seed += 1
    # weather: steady rain and a few drips off the steel, all film long (loops)
    rng = np.random.default_rng(77)
    tt = np.arange(N + pad) / SR
    rain = band(rng.standard_normal(N + pad), 500, 9000) * (0.9 + 0.1 * np.sin(2 * np.pi * tt / dur * 3))
    rain += 0.5 * band(rng.standard_normal(N + pad), 150, 600)
    bed = rain / max(1e-9, np.abs(rain).max()) * 0.035
    for k in range(int(dur * 1.3)):
        td = rng.uniform(0, dur)
        put(fx, ping(rng.uniform(1800, 3200), 0.006, 0.12), td)
    fx += bed
    # a soft duck on every beat (the pad breathes with the pulse), off during the hush
    duck = np.ones(N + pad)
    nb_ = int((N + pad) / SR / beat) + 1
    for k in range(nb_):
        t0 = k * beat
        if t_gift - 0.05 <= t0 < t_hush1:
            continue
        i = int(t0 * SR)
        mlen = int(0.22 * SR)
        j = min(len(duck), i + mlen)
        duck[i:j] *= 1 - 0.28 * np.exp(-np.arange(j - i) / (0.07 * SR))
    pd *= duck
    for buf in (pd, bs, bl, fx):                          # loop: what rings past the end wraps to the start
        buf[:len(buf) - N] += buf[N:]
    pd, bs, bl, fx = pd[:N], bs[:N], bl[:N], fx[:N]
    music = pd + bs + onepole_lp(bl, 9000.0)
    st = reverb(music)
    st += np.stack([fx, fx], 1)
    peak = np.abs(st).max()
    st *= 0.5 / max(peak, 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), run {t_run0:.2f}-{t_hund:.2f}, "
          f"hush {t_gift:.2f}-{t_hush1:.2f}, lesson from {t_les:.2f}, thunder {t_dive:.2f}")


if __name__ == "__main__":
    main()
