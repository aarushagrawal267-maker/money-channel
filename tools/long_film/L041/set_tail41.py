"""Sets films/L041_home_loan/meta.json tail so the end screen is exactly the last 16.0 s from L(93) - 0.4 (timing.json's
lines don't move with the tail). Then re-run: KEEP_TAKES=1 tools/film_build.sh films/L041_home_loan voice"""
import json, pathlib
P = pathlib.Path("/home/user/money-channel/films/L041_home_loan")
tim = json.load(open(P / "audio" / "timing.json"))
seg = {s["id"]: s for s in tim["segments"]}
start = seg[93]["start"] - 0.4
tail = round(start + 16.0 - seg[94]["end"], 3)
m = json.load(open(P / "meta.json"))
print("L93", seg[93]["start"], "E94", seg[94]["end"], "old tail", m.get("tail"), "-> tail", tail, "; total would be",
      round(seg[94]["end"] + tail, 3), "end screen", round(start, 3), round(start + 16, 3))
m["tail"] = tail
json.dump(m, open(P / "meta.json", "w"), indent=1, ensure_ascii=False)
