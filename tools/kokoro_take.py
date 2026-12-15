"""Kokoro voice for cinematic-film takes: python3 tools/kokoro_take.py IN.txt OUT.wav [voice] [speed] [pause_ms]
IN.txt has one line per paragraph (blank-line separated). Each paragraph is voiced with the same voice and joined
with a fixed pause, so split_takes.py cuts cleanly between lines."""
import os, sys, numpy as np, soundfile as sf
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from kokoro_onnx import Kokoro
src, out = sys.argv[1], sys.argv[2]
voice = sys.argv[3] if len(sys.argv) > 3 else "af_heart"
speed = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
pause = int(sys.argv[5]) if len(sys.argv) > 5 else 650
k = Kokoro(os.path.join(ROOT, "models", "kokoro-v1.0.onnx"), os.path.join(ROOT, "models", "voices-v1.0.bin"))
paras = [p.strip().replace("\n", " ") for p in open(src).read().split("\n\n") if p.strip()]
chunks, sr = [], 24000
for i, p in enumerate(paras):
    a, sr = k.create(p, voice=voice, speed=speed, lang="en-us")
    a = np.asarray(a, dtype=np.float32)
    nz = np.flatnonzero(np.abs(a) > 0.01)                    # trim the model's own leading/trailing silence
    if len(nz): a = a[max(0, nz[0] - int(0.03 * sr)): nz[-1] + int(0.08 * sr)]
    chunks.append(a)
    if i < len(paras) - 1:
        chunks.append(np.zeros(int(sr * pause / 1000), dtype=np.float32))
sf.write(out, np.concatenate(chunks), sr)
