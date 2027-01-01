"""(L044 copy of L043's mix_check35.py) Whisper medium.en (beam 5) on the FINAL MIX, line by line (L032's mix_check method): python3 mix_check35.py PROJECT OUT.json
audio/mix.m4a and audio/narration.m4a are decoded to 16 kHz mono wavs, read with soundfile (faster_whisper fails on a file
path here) and each line [L - 0.15, E + 0.25] is transcribed from the mix; a line under 0.97 is transcribed again from the
bare voice, so masking (mix worse than voice) can be told from the voice's own sounds. Writes OUT.json; never touches the
voice files."""
import difflib, json, os, re, subprocess, sys, tempfile
import numpy as np, soundfile as sf
from faster_whisper import WhisperModel
proj, dst = sys.argv[1], sys.argv[2]
script = json.load(open(os.path.join(proj, "script.json")))
lines = [l for t in script["takes"] for l in t["lines"]]
IDS = {int(v) for v in os.environ.get("IDS", "").split(",") if v.strip()}       # (L040) IDS=2,19 checks only those lines
lines = [l for l in lines if not IDS or l["id"] in IDS]
seg = {s["id"]: s for s in json.load(open(os.path.join(proj, "audio", "timing.json")))["segments"]}
NUMW = set("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
           "seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand million "
           "billion trillion percent point dollars dollar euros euro cents cent and a".split())
def norm(s):
    toks = re.sub(r"[^a-z0-9$%€., ]", " ", s.lower().replace("-", " ")).split()
    return [t.strip(".,") for t in toks if t.strip(".,") and t.strip(".,") not in NUMW and not re.search(r"[0-9$%€]", t)]
def load(name):
    with tempfile.TemporaryDirectory() as td:
        a16 = os.path.join(td, "a.wav")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", os.path.join(proj, "audio", name), "-ar", "16000", "-ac", "1",
                        a16], check=True)
        x, _ = sf.read(a16, dtype="float32")
    return x
mix, voice = load("mix.m4a"), load("narration.m4a")
m = WhisperModel("medium.en", device="cpu", compute_type="int8", cpu_threads=int(os.environ.get("WT", "4")))
def hear(x, l):
    s = seg[l["id"]]
    a, b = int(max(0, s["start"] - 0.15) * 16000), int((s["end"] + 0.25) * 16000)
    y = np.concatenate([np.zeros(8000, np.float32), x[a:b], np.zeros(8000, np.float32)])
    segs, _ = m.transcribe(y, language="en", beam_size=5)
    h = " ".join(q.text for q in segs).strip()
    return h, difflib.SequenceMatcher(None, norm(l["spoken"]), norm(h)).ratio()
out = []
for l in lines:
    hm, rm = hear(mix, l)
    row = dict(id=l["id"], mix=round(rm, 3), heard_mix=hm, spoken=l["spoken"])
    if rm < 0.97:
        hv, rv = hear(voice, l)
        row.update(voice=round(rv, 3), heard_voice=hv)
    out.append(row)
    print(f"{l['id']:3d} mix {rm:.2f}" + (f" voice {row['voice']:.2f}" if "voice" in row else "") + f"  {hm}", flush=True)
json.dump(out, open(dst, "w"), indent=1, ensure_ascii=False)
print("mean", round(float(np.mean([r["mix"] for r in out])), 3), "worse than voice:",
      [r["id"] for r in out if "voice" in r and r["mix"] < r["voice"] - 0.02])
