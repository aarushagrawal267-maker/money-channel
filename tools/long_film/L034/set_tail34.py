"""Sets films/L034_buy_a_stock/meta.json tail so the end screen is exactly the last 16.0 s from L(105) - 0.4 (timing.json's
lines don't move with the tail). Then re-run: KEEP_TAKES=1 tools/film_build.sh films/L034_buy_a_stock voice"""
import json, pathlib
P = pathlib.Path("/home/user/money-channel/films/L034_buy_a_stock")
tim = json.load(open(P / "audio" / "timing.json"))
seg = {s["id"]: s for s in tim["segments"]}
start = seg[105]["start"] - 0.4
tail = round(start + 16.0 - seg[106]["end"], 3)
m = json.load(open(P / "meta.json"))
print("L105", seg[105]["start"], "E106", seg[106]["end"], "old tail", m.get("tail"), "-> tail", tail, "; total would be",
      round(seg[106]["end"] + tail, 3), "end screen", round(start, 3), round(start + 16, 3))
m["tail"] = tail
json.dump(m, open(P / "meta.json", "w"), indent=1, ensure_ascii=False)
