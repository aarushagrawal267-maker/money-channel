"""Sets films/L045_car_true_cost/meta.json tail so the end screen is exactly the last 16.0 s from L(90) - 0.4 (the finale's
lines 90-92 last about 11.5 s and are all spoken over the end-screen composition, as L042's placeholder parked the station
from L(93) - 0.45; timing.json's lines don't move with the tail). Then re-run: KEEP_TAKES=1 tools/film_build.sh films/L045_car_true_cost voice"""
import json, pathlib
P = pathlib.Path("/home/user/money-channel/films/L045_car_true_cost")
tim = json.load(open(P / "audio" / "timing.json"))
seg = {s["id"]: s for s in tim["segments"]}
start = seg[90]["start"] - 0.4
tail = round(max(0.6, start + 16.0 - seg[92]["end"]), 3)
m = json.load(open(P / "meta.json"))
print("L90", seg[90]["start"], "E92", seg[92]["end"], "old tail", m.get("tail"), "-> tail", tail, "; total would be",
      round(seg[92]["end"] + tail, 3), "end screen", round(seg[92]["end"] + tail - 16, 3), round(seg[92]["end"] + tail, 3))
m["tail"] = tail
json.dump(m, open(P / "meta.json", "w"), indent=1, ensure_ascii=False)
