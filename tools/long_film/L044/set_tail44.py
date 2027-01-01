"""Sets films/L044_nirma/meta.json tail so the end screen is exactly the last 16.0 s from L(92) - 0.4 (the finale's
lines 92-94 last about 11.5 s and are all spoken over the end-screen composition, as L042's placeholder parked the station
from L(93) - 0.45; timing.json's lines don't move with the tail). Then re-run: KEEP_TAKES=1 tools/film_build.sh films/L044_nirma voice"""
import json, pathlib
P = pathlib.Path("/home/user/money-channel/films/L044_nirma")
tim = json.load(open(P / "audio" / "timing.json"))
seg = {s["id"]: s for s in tim["segments"]}
start = seg[92]["start"] - 0.4
tail = round(max(0.6, start + 16.0 - seg[94]["end"]), 3)
m = json.load(open(P / "meta.json"))
print("L92", seg[92]["start"], "E94", seg[94]["end"], "old tail", m.get("tail"), "-> tail", tail, "; total would be",
      round(seg[94]["end"] + tail, 3), "end screen", round(seg[94]["end"] + tail - 16, 3), round(seg[94]["end"] + tail, 3))
m["tail"] = tail
json.dump(m, open(P / "meta.json", "w"), indent=1, ensure_ascii=False)
