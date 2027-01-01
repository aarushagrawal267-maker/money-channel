"""measure text widths in world px with the film's fonts: tw42.py 'TEXT|size|font' ..."""
import sys, pathlib, io, contextlib
ROOT = pathlib.Path("/home/user/money-channel")
sys.path.insert(0, str(ROOT / ".claude/skills/cinematic-film/scripts"))
sys.path.insert(0, str(ROOT / "films/_kit"))
from engine import Doc
import kit
doc = Doc(pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L043/est"))
res = doc.res()
for a in sys.argv[1:]:
    t, s, f = a.split("|")
    print(f"{kit.text_width(res, t, float(s), f, 0.03):7.0f}  {t!r} {s} {f}")
