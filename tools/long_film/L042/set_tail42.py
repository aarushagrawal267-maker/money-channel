"""Sets films/L042_india_salary/meta.json tail so the end screen is exactly the last 16.0 s from L(94) - 0.4 (the finale's
lines 93-95 last ~15.8 s, so the end screen starts after line 93: "₹22,699 a month is a true number, for fewer than one in
four."; timing.json's lines don't move with the tail). Then re-run: KEEP_TAKES=1 tools/film_build.sh films/L042_india_salary voice"""
import json, pathlib
P = pathlib.Path("/home/user/money-channel/films/L042_india_salary")
tim = json.load(open(P / "audio" / "timing.json"))
seg = {s["id"]: s for s in tim["segments"]}
start = seg[94]["start"] - 0.4
tail = round(start + 16.0 - seg[95]["end"], 3)
m = json.load(open(P / "meta.json"))
print("L94", seg[94]["start"], "E95", seg[95]["end"], "old tail", m.get("tail"), "-> tail", tail, "; total would be",
      round(seg[95]["end"] + tail, 3), "end screen", round(start, 3), round(start + 16, 3))
m["tail"] = tail
json.dump(m, open(P / "meta.json", "w"), indent=1, ensure_ascii=False)
