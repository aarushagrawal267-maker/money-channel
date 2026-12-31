"""Whisper medium.en (beam 5) on ONE line of the mix and of the bare voice, in several windows:
python3 line_retest37.py PROJECT LINE_ID"""
import json, os, subprocess, sys, tempfile
import numpy as np, soundfile as sf
from faster_whisper import WhisperModel
proj, lid = sys.argv[1], int(sys.argv[2])
seg = {s["id"]: s for s in json.load(open(os.path.join(proj, "audio", "timing.json")))["segments"]}
def load(name):
    with tempfile.TemporaryDirectory() as td:
        a = os.path.join(td, "a.wav")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", os.path.join(proj, "audio", name), "-ar", "16000", "-ac", "1", a], check=True)
        x, _ = sf.read(a, dtype="float32")
    return x
m = WhisperModel("medium.en", device="cpu", compute_type="int8", cpu_threads=2)
s = seg[lid]
for name in ("mix.m4a", "narration.m4a"):
    x = load(name)
    for pre, post in ((0.15, 0.25), (0.3, 0.25), (0.1, 0.4), (0.25, 0.1)):
        a, b = int((s["start"] - pre) * 16000), int((s["end"] + post) * 16000)
        y = np.concatenate([np.zeros(8000, np.float32), x[a:b], np.zeros(8000, np.float32)])
        segs, _ = m.transcribe(y, language="en", beam_size=5)
        print(name, pre, post, " ".join(q.text for q in segs).strip(), flush=True)
