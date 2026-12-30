"""Prints the chapter table (lines, start, end, length, words) from films/L037_retirement_number/audio/timing.json, for STATE.md."""
import json
P = "/home/user/money-channel/films/L037_retirement_number"
tim = json.load(open(f"{P}/audio/timing.json"))
seg = {s["id"]: s for s in tim["segments"]}
sc = json.load(open(f"{P}/script.json"))
words = {l["id"]: len(l["spoken"].split()) for t in sc["takes"] for l in t["lines"]}
CH = [(1, "I Where 4% came from", 1, 25, "shelf 1 (y 0), right", "BUILT (stage 1)"),
      (2, "II The 25× shortcut", 26, 40, "shelf 2 (y 3,000), left", "placeholder (stage 2)"),
      (3, "III The order of returns", 41, 58, "shelf 3 (y 6,000), right", "placeholder (stage 2)"),
      (4, "IV What researchers say now", 59, 71, "shelf 4 (y 9,000), left", "placeholder (stage 3)"),
      (5, "V India", 72, 86, "shelf 5 (y 12,000), right", "placeholder (stage 3)"),
      (6, "VI The levers and the lesson", 87, 107, "shelf 6 (y 15,000), left", "placeholder (stage 4)")]
print("| Ch | Module | Lines | Start (L first) | End (E last) | Length | Words | Shelf, direction | State |")
print("|---|---|---|---|---|---|---|---|---|")
for n, name, a, b, row, st in CH:
    s, e = seg[a]["start"], seg[b]["end"]
    w = sum(words[i] for i in range(a, b + 1))
    print(f"| {n} {name} | `chapters/ch{n:02d}.py` | {a}-{b} | {s:.2f} | {e:.2f} | {e - s:.1f} s | {w} | {row} | {st} |")
s, e = seg[108]["start"], seg[110]["end"]
w = words[108] + words[109] + words[110]
print(f"| Finale | `chapters/finale.py` | 108-110 | {s:.2f} | {e:.2f} | {e - s:.1f} s + {tim['total_duration'] - e:.2f} s tail "
      f"(end {tim['total_duration']:.2f}) | {w} | U6, then the lift-off to the whole wall | placeholder (stage 4) |")
tot = sum(words.values())
m, sec = divmod(tim["total_duration"], 60)
print(f"\nTotal {tim['total_duration']:.3f} s ({int(m)}:{sec:04.1f}), {tot} spoken words, {len(words)} lines; end screen "
      f"{seg[108]['start'] - 0.4:.3f}-{seg[108]['start'] + 15.6:.3f}")
for a, b in ((1, 25), (26, 58), (59, 86), (87, 110)):
    print(f"lines {a}-{b}: {sum(words[i] for i in range(a, b + 1))} words, {seg[b]['end'] - seg[a]['start']:.1f} s")
