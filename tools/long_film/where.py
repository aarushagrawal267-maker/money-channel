import sys, numpy as np, soundfile as sf, subprocess, tempfile, os
from faster_whisper import WhisperModel
wav, t0, t1 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
with tempfile.TemporaryDirectory() as td:
    a = os.path.join(td, "a.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t0), "-to", str(t1), "-i", wav, "-ar", "16000", "-ac", "1", a], check=True)
    x, _ = sf.read(a, dtype="float32")
m = WhisperModel("small.en", device="cpu", compute_type="int8")
segs, _ = m.transcribe(x, language="en", beam_size=5, word_timestamps=True)
for s in segs:
    for w in s.words:
        print(f"{t0 + w.start:7.2f} {t0 + w.end:7.2f} {w.word}")
