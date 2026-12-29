"""Prints the chapter table (lines, start, end, length, words) from films/L030_upi/audio/timing.json, for STATE.md."""
import json
P = "/home/user/money-channel/films/L030_upi"
tim = json.load(open(f"{P}/audio/timing.json"))
seg = {s["id"]: s for s in tim["segments"]}
sc = json.load(open(f"{P}/script.json"))
words = {l["id"]: len(l["spoken"].split()) for t in sc["takes"] for l in t["lines"]}
CH = [(1, "I A cash country", 1, 17, "row 1 (y 0), right", "BUILT (stage 1)"),
      (2, "II One address for every bank", 18, 35, "row 2 (y 2,700), left", "placeholder (stage 2)"),
      (3, "III The shock and the spark", 36, 48, "row 3 (y 5,400), right", "placeholder (stage 2)"),
      (4, "IV The curve", 49, 67, "row 4 (y 8,100), left", "placeholder (stage 3)"),
      (5, "V Who pays for free", 68, 82, "row 5 (y 10,800), right", "placeholder (stage 3)"),
      (6, "VI Where it can crack", 83, 100, "row 6 (y 13,500), left", "placeholder (stage 4)")]
print("| Ch | Module | Lines | Start (L first) | End (E last) | Length | Words | Row, direction | State |")
print("|---|---|---|---|---|---|---|---|---|")
for n, name, a, b, row, st in CH:
    s, e = seg[a]["start"], seg[b]["end"]
    w = sum(words[i] for i in range(a, b + 1))
    print(f"| {n} {name} | `chapters/ch{n:02d}.py` | {a}-{b} | {s:.2f} | {e:.2f} | {e - s:.1f} s | {w} | {row} | {st} |")
s, e = seg[101]["start"], seg[102]["end"]
w = words[101] + words[102]
print(f"| Finale | `chapters/finale.py` | 101-102 | {s:.2f} | {e:.2f} | {e - s:.1f} s + {tim['total_duration'] - e:.2f} s tail "
      f"(end {tim['total_duration']:.2f}) | {w} | U6, then the lift-off to the whole board | placeholder (stage 4) |")
tot = sum(words.values())
m, sec = divmod(tim["total_duration"], 60)
print(f"\nTotal {tim['total_duration']:.2f} s ({int(m)}:{sec:04.1f}), {tot} spoken words, {len(words)} lines")
for a, b in ((18, 48), (49, 82), (83, 100)):
    print(f"lines {a}-{b}: {sum(words[i] for i in range(a, b + 1))} words, {seg[b]['end'] - seg[a]['start']:.1f} s")
