"""python3 line_retest34.py PROJECT LINE_ID [AUDIO=audio/mix.m4a]: Whisper medium.en (beam 5) on one line of a mix with three
windows (is a mishearing stable or the decoder's chance?). soundfile -> numpy -> faster_whisper."""
import json, os, subprocess, sys, tempfile
import numpy as np, soundfile as sf
from faster_whisper import WhisperModel
proj, lid = sys.argv[1], int(sys.argv[2]); aud = sys.argv[3] if len(sys.argv) > 3 else "audio/mix.m4a"
seg = {s["id"]: s for s in json.load(open(os.path.join(proj, "audio", "timing.json")))["segments"]}[lid]
with tempfile.TemporaryDirectory() as td:
    a16 = os.path.join(td, "a.wav")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", os.path.join(proj, aud), "-ar", "16000", "-ac", "1", a16], check=True)
    x, _ = sf.read(a16, dtype="float32")
m = WhisperModel("medium.en", device="cpu", compute_type="int8", cpu_threads=4)
for pre, post in ((0.15, 0.25), (0.35, 0.25), (0.05, 0.45), (0.25, 0.6)):
    a, b = int((seg["start"] - pre) * 16000), int((seg["end"] + post) * 16000)
    y = np.concatenate([np.zeros(8000, np.float32), x[a:b], np.zeros(8000, np.float32)])
    segs, _ = m.transcribe(y, language="en", beam_size=5)
    print(f"[-{pre}, +{post}]", " ".join(q.text for q in segs).strip())
