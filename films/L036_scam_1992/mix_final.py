"""The skill's mix_soundtrack.py (read-only, imported) with two changes (L031-L035's method; L035's mix_final.py copied):
 1. its pre-loudnorm limiter at -2.4 dBFS (0.76) instead of -0.9, so the few highest voice peaks are held a little lower
    and the -15 LUFS mix lands under about -1.5 dBTP after AAC;
 2. the care rules: the score must stay calm and LEVEL under lines 66-71 (the fall; "investors did nothing wrong") and
    very soft and level under lines 84-86 (the court outcomes): no swell, no dip. The stock mix ducks the score with a
    sidechain keyed by the voice, which lifts the score in every gap between lines. Here the key is the voice PLUS a steady
    hold signal from 0.35 s before line 66 to just after line 71, and from 0.35 s before line 84 to just after line 86
    (audio/duck_key.wav, written here, never heard: it only drives the compressor), so the ducking holds steady over those
    lines; everywhere else the key is the voice alone, exactly as the stock mix.
Same arguments as mix_soundtrack.py:
    python3 films/L036_scam_1992/mix_final.py --project films/L036_scam_1992 --music audio/score.wav --music-db -5 \\
        --sfx-db -8 --duck-ratio 3 --duck-threshold 0.03 --music-level 0.07 --music-eq-dip 4 [--stems]
"""
import json
import pathlib
import sys
import wave

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, "/home/user/money-channel/.claude/skills/cinematic-film/scripts")
import mix_soundtrack as M                                              # noqa: E402

_run = M.run
KEY = HERE / "audio" / "duck_key.wav"
HOLDS = ((66, 71), (84, 86))


def _write_key():
    t = json.loads((HERE / "audio" / "timing.json").read_text())
    seg = {s["id"]: s for s in t["segments"]}
    dur, sr = t["total_duration"], 48000
    n = int(dur * sr) + 1
    x = np.zeros(n)
    for a_id, b_id in HOLDS:
        a, b = seg[a_id]["start"] - 0.35, seg[b_id]["end"] + 0.05
        i0, i1 = int(a * sr), int(b * sr)
        tt = np.arange(i1 - i0) / sr
        sig = np.sin(2 * np.pi * 180.0 * tt) * 0.25                   # about -15 dBFS rms: above the voice's average level
        ramp = int(0.15 * sr)
        sig[:ramp] *= np.linspace(0, 1, ramp); sig[-ramp:] *= np.linspace(1, 0, ramp)
        x[i0:i1] = sig
    pcm = (np.stack([x, x], 1) * 32767).astype(np.int16)
    with wave.open(str(KEY), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm.tobytes())


def run(args, *a, **k):
    args = [x.replace("alimiter=limit=0.9:", "alimiter=limit=0.76:") if isinstance(x, str) else x for x in args]
    if any(isinstance(x, str) and "sidechaincompress" in x for x in args):
        ni = sum(1 for x in args if x == "-i")
        j = max(i for i, x in enumerate(args) if x == "-i") + 2
        args = args[:j] + ["-i", str(KEY)] + args[j:]
        g = args.index("-filter_complex") + 1
        args[g] = args[g].replace("[m][vk]sidechaincompress",
                                  f"[{ni}:a]aformat=sample_rates=48000:channel_layouts=stereo[hk];"
                                  "[vk][hk]amix=inputs=2:duration=first:normalize=0[vkh];[m][vkh]sidechaincompress")
    return _run(args, *a, **k)


M.run = run
if __name__ == "__main__":
    _write_key()
    M.main()
