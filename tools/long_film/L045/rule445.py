"""Rule 5 (show a phrase one way): python3 rule4.py PROJECT first last
For each line, the texts visible in the frame while it is spoken that repeat 3+ consecutive spoken words."""
import io, contextlib, math, re, sys, pathlib
proj = pathlib.Path(sys.argv[1]).resolve()
first, last = int(sys.argv[2]), int(sys.argv[3])
ROOT = pathlib.Path("/home/user/money-channel")
sys.path.insert(0, str(ROOT / ".claude/skills/cinematic-film/scripts"))
sys.path.insert(0, "/tmp/claude-0/s/304593061043/scratchpad/L045/tools")
import render
with contextlib.redirect_stdout(io.StringIO()):
    film, r, doc = render.make(proj, "1920x1080")
import checks_lib as C
toks = lambda s: [w for w in re.sub(r"[^a-z' ]", " ", s.lower().replace("-", " ")).split() if w]
seg = {s["id"]: s for s in doc.timing["segments"]} if hasattr(doc, "timing") else None
import json
seg = {s["id"]: s for s in json.load(open(proj / "audio" / "timing.json"))["segments"]}
for i in range(first, last + 1):
    sp = toks(seg[i]["vo"])
    grams = {tuple(sp[k:k + 3]) for k in range(len(sp) - 2)}
    hits = set()
    t = seg[i]["start"]
    while t <= seg[i]["end"]:
        for (it, s, *_rest) in C.visible_texts(film, r.res, t):
            tw = toks(s)
            for k in range(len(tw) - 2):
                if tuple(tw[k:k + 3]) in grams:
                    hits.add(("QUOTE (RECREATION, accepted) " if getattr(it, "quote", False) else "") + s)
        t += 0.25
    for h in sorted(hits):
        print(f"line {i}: {h!r}  <->  {seg[i]['vo']!r}")
print("done", first, last)
