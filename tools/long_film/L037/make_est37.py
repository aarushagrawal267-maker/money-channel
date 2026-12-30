"""Scratch copy of the film with an ESTIMATED timing (3.0 spoken words a second, gap_after), so the scene can be probed
before the voice exists:  python3 make_est37.py  ->  scratchpad/L037/est/  (probe with L037_PROJECT=...).
scene.py / items.py / facts.py / chapters / fonts / assets are SYMLINKS to the film (edits show at once)."""
import json, os, pathlib, shutil
SRC = pathlib.Path("/home/user/money-channel/films/L037_retirement_number")
DST = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L037/est")
DST.mkdir(parents=True, exist_ok=True)
for name in ("scene.py", "items.py", "facts.py", "probe_ch.py", "chapters", "fonts", "assets", "photos.json"):
    d = DST / name
    if d.is_symlink():
        d.unlink()
    elif d.exists():
        shutil.rmtree(d) if d.is_dir() else d.unlink()
    if (SRC / name).exists():
        os.symlink(SRC / name, d)
for name in ("script.json", "meta.json"):
    shutil.copy(SRC / name, DST / name)
(DST / "out").mkdir(exist_ok=True)
(DST / "audio").mkdir(exist_ok=True)
sc = json.loads((SRC / "script.json").read_text())
lines = [(t["take"], l) for t in sc["takes"] for l in t["lines"]]
cur, segs = 0.4, []
for k, (take, l) in enumerate(lines):
    dur = max(1.0, len(l["spoken"].split()) / 3.0)
    segs.append({"id": l["id"], "scene": take, "caption": l["text"], "vo": l["spoken"], "start": round(cur, 3),
                 "end": round(cur + dur, 3), "duration": round(dur, 3)})
    cur += dur + l.get("gap_after", 0.45)
tail = json.loads((SRC / "meta.json").read_text()).get("tail", 10.0)
total = round(segs[-1]["end"] + tail, 3)
(DST / "audio" / "timing.json").write_text(json.dumps({"total_duration": total, "lead_in": 0.4, "tail_out": tail,
                                                       "tempo": 1.0, "segments": segs}, indent=1))
print(DST, total)
