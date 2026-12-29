"""Sets films/L033_nokia/meta.json tail so the end screen is exactly the last 16.0 s from L(99) - 0.4 (timing.json's
lines don't move with the tail). Then re-run: KEEP_TAKES=1 tools/film_build.sh films/L033_nokia voice"""
import json, pathlib
P = pathlib.Path("/home/user/money-channel/films/L033_nokia")
tim = json.load(open(P / "audio" / "timing.json"))
seg = {s["id"]: s for s in tim["segments"]}
start = seg[99]["start"] - 0.4
tail = round(start + 16.0 - seg[100]["end"], 3)
m = json.load(open(P / "meta.json"))
print("L99", seg[99]["start"], "E100", seg[100]["end"], "old tail", m.get("tail"), "-> tail", tail, "; total would be",
      round(seg[100]["end"] + tail, 3), "end screen", round(start, 3), round(start + 16, 3))
m["tail"] = tail
json.dump(m, open(P / "meta.json", "w"), indent=1, ensure_ascii=False)
