"""Builds films/L030_upi/audio/voice_check.json for all lines: takes 2-6 from audio/voice_check_part2.json (cb30.py, the
same model, seeds and settings as tools/chatterbox_film.py, acronym-aware check), take 1 from the first build's log
(scratchpad/L030/chatterbox_part1.log: the match chatterbox_film.py printed) with the heard text re-transcribed from the
split line clip by Whisper small.en (beam 1, as chatterbox_film.py hears)."""
import difflib, json, re, subprocess, tempfile, os
import numpy as np, soundfile as sf
from faster_whisper import WhisperModel
P = "/home/user/money-channel/films/L030_upi"
script = json.load(open(f"{P}/script.json"))
lines = {l["id"]: l for t in script["takes"] for l in t["lines"]}
part2 = {r[0]: r for r in json.load(open(f"{P}/audio/voice_check_part2.json"))}
log = {}
for s in open("/tmp/claude-0/s/304593061043/scratchpad/L030/chatterbox_part1.log"):
    m = re.match(r"line\s+(\d+) match ([0-9.]+)", s)
    if m:
        log[int(m.group(1))] = float(m.group(2))
asr = WhisperModel("small.en", device="cpu", compute_type="int8")
out = []
for i in sorted(lines):
    if i in part2:
        out.append(part2[i]); continue
    with tempfile.TemporaryDirectory() as td:
        a16 = os.path.join(td, "a.wav")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{P}/audio/lines/seg{i:02d}.wav", "-ar", "16000", "-ac", "1", a16], check=True)
        x, _ = sf.read(a16, dtype="float32")
    heard = " ".join(s.text for s in asr.transcribe(x, language="en", beam_size=1)[0]).strip()
    out.append([i, log.get(i), True, lines[i]["spoken"], heard])
    print(i, log.get(i), heard)
json.dump(out, open(f"{P}/audio/voice_check.json", "w"), indent=1)
print(len(out), "lines")
