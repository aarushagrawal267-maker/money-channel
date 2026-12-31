"""text widths at given sizes in L038's fonts: python3 tw38.py font size "text" ["text" ...]"""
import sys, pathlib
sys.path.insert(0, "/home/user/money-channel/.claude/skills/cinematic-film/scripts"); sys.path.insert(0, "/home/user/money-channel/films/_kit")
from engine import Res
import kit
res = Res(1.0, None, pathlib.Path("/home/user/money-channel/films/L038_maruti_800/fonts"))
font, size = sys.argv[1], float(sys.argv[2])
tr = {"mono": 0.0, "monob": 0.02, "stencil": 0.05, "fig": 0.02}.get(font, 0.04)
for s in sys.argv[3:]:
    print(f"{kit.text_width(res, s, size, font, tr):7.0f}  {s}")
