"""The film's score and its room, synthesised here (nothing to license, no melody from any record): THE CHECK-UP ROOM
AFTER HOURS.

A calm, curious bed in D minor / F major, about 88 bpm (a whole number of bars over the film): a soft electric piano
(two-operator FM with a fast-falling index, chord tones only), a warm low-passed pad, a round sine bass and a light
brush pulse (filtered noise) from the row of families onward. Accents: a soft two-tone monitor 'blip' (the clinic)
when a figure lands, a slow rising swell while the richest tenth's post climbs and a low bloom when it stops.

  the hook (lines 1-3)        Dm - Bb - F - C, the piano picks out the chord; a blip on 'two hundred'
  the row (lines 4-5)         Dm - Bb, the pulse comes in; a blip on 'median'
  the pull (lines 6-8)        Gm - Bb - C - Dm, the swell under the climb, a bloom on 'nine'; a blip on 'three'
  the chart (lines 9-10)      F - C - Dm - Bb, brighter; blips on 'thirty-three' and 'five hundred'
  the lesson (lines 11-12)    Bb - C - Dm, thinner; the last bar rests on Dm so the loop falls back into the hook

Room (in the same file, so the mixer ducks it with the music): an air-handler hush and a faint 60 Hz fluorescent hum.
What rings past the end wraps to the start, so the Short loops seamlessly. Timing comes from scene.py
(audio/timing.json + words.json), so a new voice re-times it.

  python3 films/155_net_worth_median_vs_average/make_score.py      -> audio/score.wav (48 kHz stereo, the film's length)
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
BPM = 88.0
NOTES = {"C": -9, "C#": -8, "Db": -8, "D": -7, "D#": -6, "Eb": -6, "E": -5, "F": -4, "F#": -3, "G": -2, "G#": -1, "A": 0,
         "A#": 1, "Bb": 1, "B": 2}


def hz(name):
    n, octv = name[:-1], int(name[-1])
    return A4 * 2 ** ((NOTES[n] + 12 * (octv - 4)) / 12)


def lp(x, fc):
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


def epiano(f, amp, dur=1.8, decay=0.9):
    """A soft electric piano: FM ratio 1 with a fast-falling index (the tine's bark), a touch of the 14th partial."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    idx = 1.6 * np.exp(-t / 0.12) + 0.25
    x = np.sin(2 * np.pi * f * t + idx * np.sin(2 * np.pi * f * t))
    x += 0.08 * np.sin(2 * np.pi * f * 14.0 * t) * np.exp(-t / 0.03)
    env = np.minimum(1, t / 0.004) * np.exp(-t / decay) * np.minimum(1, (dur - t) / 0.06)
    return norm(x * env, amp)


def pad(freqs, amp, dur, attack=0.9, release=1.0, fc=1100.0):
    """A warm pad: per note two detuned additive saws (10 partials), slow swell, low-passed."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for f in freqs:
        for det in (-0.0035, 0.0035):
            ff = f * (1 + det)
            for k in range(1, 11):
                if k * ff > 5000:
                    break
                x += np.sin(2 * np.pi * k * ff * t + k * 1.1 + det * 700) / k
    x = lp(x, fc)
    env = np.minimum(1, t / attack) * np.minimum(1, np.maximum(0, (dur - t) / release))
    env *= 1 + 0.05 * np.sin(2 * np.pi * 0.3 * t)
    return norm(x * env, amp)


def bass(f, amp, dur, decay=0.9):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * f * t) + 0.15 * np.sin(2 * np.pi * 2 * f * t)
    env = np.minimum(1, t / 0.02) * np.exp(-t / decay) * np.minimum(1, (dur - t) / 0.08)
    return norm(x * env, amp)


def brush(amp, seed):
    """A soft brush on a snare: band-passed noise, a short swish."""
    n = int(0.12 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed)
    x = band(rng.standard_normal(n), 2500, 9000) * np.exp(-t / 0.035) * np.minimum(1, t / 0.006)
    return norm(x, amp)


def blip(amp, f=1318.5):
    """A clinic monitor's soft blip: two short sine tones a fifth apart."""
    out = []
    for k, ff in enumerate((f, f * 1.5)):
        n = int(0.09 * SR)
        t = np.arange(n) / SR
        x = np.sin(2 * np.pi * ff * t) * np.minimum(1, t / 0.004) * np.minimum(1, (0.09 - t) / 0.02)
        out.append(x * (1.0 if k == 0 else 0.7))
    gap = np.zeros(int(0.05 * SR))
    return norm(np.concatenate([out[0], gap, out[1]]), amp)


def swell(f0, f1, amp, dur):
    """A slow rising pad tone (the climb): a gliding saw stack, low-passed, fading in."""
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = f0 * (f1 / f0) ** (t / dur)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = sum(np.sin(k * ph) / k for k in range(1, 8))
    x = lp(x, 1800.0)
    env = (t / dur) ** 1.5 * np.minimum(1, (dur - t) / 0.05)
    return norm(x * env, amp)


def reverb(x, secs=2.2, mix=0.26, seed=7):
    rng = np.random.default_rng(seed)
    n = int(secs * SR)
    t = np.arange(n) / SR
    outs = []
    for ch in range(2):
        ir = rng.standard_normal(n) * np.exp(-t * 6.9 / secs)
        k = np.exp(-np.arange(32) / 7.0)
        ir = np.convolve(ir, k / k.sum(), mode="same")
        ir[: int(0.022 * SR)] = 0
        ir /= np.sqrt((ir ** 2).sum())
        m = len(x) + n - 1
        nfft = 1 << (m - 1).bit_length()
        wet = np.fft.irfft(np.fft.rfft(x, nfft) * np.fft.rfft(ir, nfft), nfft)
        full = wet[: len(x)].copy()           # the reverb tail past the end wraps to the start (the Short loops)
        tail = wet[len(x): m]
        full[: len(tail)] += tail
        outs.append((1 - mix) * x + mix * full * 2.0)
    return np.stack(outs, 1)


CHORDS = {"Dm": ["D4", "F4", "A4"], "Bb": ["Bb3", "D4", "F4"], "F": ["F3", "A3", "C4"], "C": ["C4", "E4", "G4"],
          "Gm": ["G3", "Bb3", "D4"]}
ROOT_OF = {"Dm": "D2", "Bb": "Bb1", "F": "F1", "C": "C2", "Gm": "G1"}


def up(n, k=1):
    return n[:-1] + str(int(n[-1]) + k)


def main():
    doc = engine.Doc(HERE)
    spec = importlib.util.spec_from_file_location("scene", HERE / "scene.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    m.build_film(doc)
    T = m.Timing(doc)
    L, E, W = T.L, T.E, T.W
    dur = doc.duration
    N = int(round(dur * SR))
    nbars = max(4, int(round(dur / (4 * 60 / BPM))))
    bar = dur / nbars
    beat = bar / 4
    t_row = L(4) - 0.3
    t_pull = L(6) - 0.3
    t_chart = L(9) - 0.3
    t_les = L(11) - 0.3
    pad_ = int(5 * SR)
    pd, ep, bs, pu, fx = (np.zeros(N + pad_) for _ in range(5))
    starts = [L(i) for i in sorted(doc.seg)]

    def clear(tb_):
        """No piano note or bass starting just before or on a line's first word (it must cut through)."""
        return not any(s0 - 0.65 <= tb_ <= s0 + 0.12 for s0 in starts)

    def put(buf, sig, t0):
        i = int(round(t0 * SR))
        j = min(len(buf), i + len(sig))
        if j > i >= 0:
            buf[i:j] += sig[: j - i]

    last = nbars - 1
    for b in range(nbars):
        t0 = b * bar
        if t0 < t_row:
            ch = ["Dm", "Bb", "F", "C"][b % 4]
        elif t0 < t_pull:
            ch = ["Dm", "Bb"][b % 2]
        elif t0 < t_chart:
            ch = ["Gm", "Bb", "C", "Dm"][b % 4]
        elif t0 < t_les:
            ch = ["F", "C", "Dm", "Bb"][b % 4]
        else:
            ch = ["Bb", "C", "Dm", "Dm"][b % 4]
        if b == last:
            ch = "Dm"
        notes = CHORDS[ch]
        put(pd, pad([hz(nn) for nn in notes], 0.10 if t0 < t_les else 0.08, bar * 1.12, 0.9, 1.0), t0)
        if clear(t0):
            put(bs, bass(hz(ROOT_OF[ch]) * 2, 0.15, bar * 0.95, 1.1), t0)
        tones = [up(n) for n in notes]
        for k in range(4):
            tq = t0 + k * beat
            if b == last and k > 0:
                continue
            if t0 < t_les:
                if k in (0, 2) and clear(tq):
                    put(ep, epiano(hz(tones[(b + k // 2) % 3]), 0.06), tq)
                if k == 3 and t_row <= t0 < t_les and clear(tq + beat / 2):
                    put(ep, epiano(hz(tones[(b + 2) % 3]), 0.035, 1.2, 0.5), tq + beat / 2)
            elif k == 0 and clear(tq):
                put(ep, epiano(hz(tones[b % 3]), 0.05, 2.4, 1.2), tq)
            if t_row <= t0 < t_les and k in (1, 3):                    # the brush pulse on 2 and 4
                put(pu, brush(0.03 if k == 1 else 0.022, 700 + 4 * b + k), tq)
    # accents
    for tb in (W(2, "Two"), W(5, "median"), W(6, "average"), W(8, "three") + 0.38, W(9, "thirty-three"),
               W(10, "five hundred")):
        put(fx, blip(0.022), tb + 0.02)
    t_up0, t_up1 = W(7, "tenth") - 0.05, W(7, "nine") - 0.04
    put(fx, swell(hz("D3"), hz("D4"), 0.05, max(0.4, t_up1 - t_up0)), t_up0)
    put(fx, bass(hz("D1") * 2, 0.11, 2.6, 1.7), t_up1)
    put(fx, epiano(hz("A5"), 0.035, 2.0, 1.0), t_up1 + 0.03)
    music = lp(0.8 * pd + bs + ep + pu, 7000.0)
    # the room: an air-handler hush and a fluorescent hum (loops)
    tt = np.arange(N + pad_) / SR
    rng = np.random.default_rng(55)
    hush = lp(rng.standard_normal(N + pad_), 700.0)
    hum = np.sin(2 * np.pi * 60 * tt) + 0.4 * np.sin(2 * np.pi * 120 * tt + 1)
    fx += norm(hush, 0.004) + norm(hum, 0.0010)
    music[:len(music) - N] += music[N:]
    fx[:len(fx) - N] += fx[N:]
    music, fx = music[:N], fx[:N]
    st = reverb(music)
    st += reverb(fx, 1.6, 0.22, 9)
    st *= 0.5 / max(np.abs(st).max(), 1e-9)
    out = HERE / "audio" / "score.wav"
    pcm = (np.clip(st, -1, 1) * 32767).astype("<i2")
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(out, f"{dur:.2f} s, {nbars} bars of 4/4, beat {beat:.3f} s ({60 / beat:.1f} bpm), row {t_row:.2f}, "
          f"pull {t_pull:.2f}, chart {t_chart:.2f}, lesson from {t_les:.2f}")


if __name__ == "__main__":
    main()
