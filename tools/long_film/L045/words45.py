"""print each spoken word of lines A..B with its heard time (kit.Timing W of that word index); words42.py PROJECT A B"""
import sys, pathlib, json
ROOT = pathlib.Path("/home/user/money-channel")
sys.path.insert(0, str(ROOT / ".claude/skills/cinematic-film/scripts"))
sys.path.insert(0, str(ROOT / "films/_kit"))
from engine import Doc
import kit
proj = pathlib.Path(sys.argv[1]).resolve()
a, b = int(sys.argv[2]), int(sys.argv[3])
doc = Doc(proj)
T = kit.Timing(doc)
wj = json.load(open(proj / "audio" / "words.json"))["lines"]
seg = {s["id"]: s for s in json.load(open(proj / "audio" / "timing.json"))["segments"]}
for i in range(a, b + 1):
    words = seg[i]["vo"].split()
    ts = wj[str(i)]
    print(f"{i}  L={T.L(i):.2f} E={T.E(i):.2f}")
    print("   " + "  ".join(f"{w}@{t[0]:.2f}" for w, t in zip(words, ts)))
