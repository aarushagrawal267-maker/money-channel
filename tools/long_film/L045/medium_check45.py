"""(L045 copy: norm() maps Triple A / Eye-See-Cars / slash.) Second voice check: every line clip (audio/lines/segNN.wav) heard by Whisper medium.en, beam 5.
   python3 medium_check.py films/121_ipl_money [ids,comma]  -> audio/voice_check_medium.json"""
import difflib, json, os, re, subprocess, sys, tempfile
import numpy as np, soundfile as sf
from faster_whisper import WhisperModel
proj = sys.argv[1]
only = {int(x) for x in sys.argv[2].split(",")} if len(sys.argv) > 2 else None
script = json.load(open(os.path.join(proj, "script.json")))
lines = [l for t in script["takes"] for l in t["lines"]]
NUMW = set("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
           "seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand million "
           "billion trillion percent point dollars dollar cents cent and a".split())
def norm(s):
    s = s.lower().replace("-", " ")
    for a_, b_ in (("triple a", "aaa"), ("eye see cars", "iseecars"), ("icy cars", "iseecars"), ("ic cars", "iseecars"),
                   ("i see cars", "iseecars"), (" slash ", " "), ("u.s.", "us"), ("edmonds", "edmunds"), ("kelly", "kelley")):
        s = s.replace(a_, b_)                                       # L045: the respelled names as Whisper writes them
    toks = re.sub(r"[^a-z0-9$%., ]", " ", s).split()
    return [t.strip(".,") for t in toks if t.strip(".,") and t.strip(".,") not in NUMW and not re.search(r"[0-9$%]", t)]
m = WhisperModel("medium.en", device="cpu", compute_type="int8")
out = []
for l in lines:
    if only and l["id"] not in only:
        continue
    wav = os.path.join(proj, "audio", "lines", f"seg{l['id']:02d}.wav")
    with tempfile.TemporaryDirectory() as td:
        a16 = os.path.join(td, "a.wav")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", wav, "-ar", "16000", "-ac", "1", a16], check=True)
        x, _ = sf.read(a16, dtype="float32")
    x = np.concatenate([np.zeros(8000, np.float32), x, np.zeros(8000, np.float32)])   # 0.5 s of air each side
    segs, _ = m.transcribe(x, language="en", beam_size=5)
    heard = " ".join(s.text for s in segs).strip()
    r = difflib.SequenceMatcher(None, norm(l["spoken"]), norm(heard)).ratio()
    out.append([l["id"], round(r, 2), l["spoken"], heard])
    print(f"{l['id']:3d} {r:.2f}  {heard}", flush=True)
dst = os.path.join(proj, "audio", "voice_check_medium.json")
if only and os.path.exists(dst):
    old = {r[0]: r for r in json.load(open(dst))}
    for r in out:
        old[r[0]] = r
    out = [old[k] for k in sorted(old)]
json.dump(out, open(dst, "w"), indent=1)
