"""print L/E of lines (kit.Timing, words.json) and the 5->6 turn's mid-point; times42.py PROJECT A B [word checks]"""
import sys, pathlib
ROOT = pathlib.Path("/home/user/money-channel")
sys.path.insert(0, str(ROOT / ".claude/skills/cinematic-film/scripts"))
sys.path.insert(0, str(ROOT / "films/_kit"))
from engine import Doc
import kit
proj = pathlib.Path(sys.argv[1]).resolve()
a, b = int(sys.argv[2]), int(sys.argv[3])
doc = Doc(proj)
T = kit.Timing(doc)
print("duration", doc.duration)
for i in range(a, b + 1):
    print(i, round(T.L(i), 3), round(T.E(i), 3))
for w in sys.argv[4:]:
    i, word = w.split(":", 1)
    nth = 0
    if "#" in word:
        word, nth = word.split("#"); nth = int(nth)
    print(w, round(T.W(int(i), word, nth), 3))
