"""Scratch copy of the film with an ESTIMATED timing (3.52 spoken words a second, gap_after or 0.45 s), so the scene
can be probed before the voice exists:  python3 make_est.py  ->  scratchpad/L029/est/  (probe with L029_PROJECT=...)"""
import json, os, pathlib, shutil
SRC = pathlib.Path("/home/user/money-channel/films/L029_debt_payoff")
DST = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L029/est")
DST.mkdir(parents=True, exist_ok=True)
for name in ("scene.py", "items.py", "facts.py", "script.json", "meta.json", "photos.json", "probe_ch.py"):
    if (SRC / name).exists():
        shutil.copy(SRC / name, DST / name)
for d in ("chapters", "fonts", "assets"):
    if (DST / d).is_symlink() or (DST / d).exists():
        if (DST / d).is_symlink():
            (DST / d).unlink()
        else:
            shutil.rmtree(DST / d)
    if (SRC / d).exists():
        os.symlink(SRC / d, DST / d)
(DST / "out").mkdir(exist_ok=True)
(DST / "audio").mkdir(exist_ok=True)
sc = json.loads((SRC / "script.json").read_text())
lines = [(t["take"], l) for t in sc["takes"] for l in t["lines"]]
cur, segs = 0.4, []
for k, (take, l) in enumerate(lines):
    dur = max(1.0, len(l["spoken"].split()) / 3.52)
    segs.append({"id": l["id"], "scene": take, "caption": l["text"], "vo": l["spoken"], "start": round(cur, 3),
                 "end": round(cur + dur, 3), "duration": round(dur, 3)})
    last = k == len(lines) - 1 or lines[k + 1][0] != take
    cur += dur + l.get("gap_after", 1.0 if last else 0.45)
tail = json.loads((SRC / "meta.json").read_text()).get("tail", 9.5)
total = round(segs[-1]["end"] + tail, 3)
(DST / "audio" / "timing.json").write_text(json.dumps({"total_duration": total, "lead_in": 0.4, "tail_out": tail,
                                                       "tempo": 1.0, "segments": segs}, indent=1))
print(DST, total)
