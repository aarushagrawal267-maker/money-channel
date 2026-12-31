"""Prints the chapter table (lines, start, end, length, words) from films/L040_amul/audio/timing.json, for STATE.md."""
import json, sys
P = "/home/user/money-channel/films/L040_amul"
tim = json.load(open(sys.argv[1] if len(sys.argv) > 1 else f"{P}/audio/timing.json"))
seg = {s["id"]: s for s in tim["segments"]}
sc = json.load(open(f"{P}/script.json"))
words = {l["id"]: len(l["spoken"].split()) for t in sc["takes"] for l in t["lines"]}
CH = [(1, "I The middleman problem (with the hook)", 1, 23, "row 1 (y 0), right", "BUILT (stage 1)"),
      (2, "II The winter flood", 24, 38, "row 2 (y 3,000), left", "placeholder (stage 2)"),
      (3, "III The Anand pattern", 39, 51, "row 3 (y 6,000), right", "placeholder (stage 2)"),
      (4, "IV Operation Flood", 52, 68, "row 4 (y 9,000), left", "placeholder (stage 3)"),
      (5, "V Amul today", 69, 77, "row 5 (y 12,000), right", "placeholder (stage 3)"),
      (6, "VI Why it worked, and its limits", 78, 93, "row 6 (y 15,000), left", "placeholder (stage 4)")]
print("| Ch | Module | Lines | Start (L first) | End (E last) | Length | Words | Row, direction | State |")
print("|---|---|---|---|---|---|---|---|---|")
for n, name, a, b, row, st in CH:
    s, e = seg[a]["start"], seg[b]["end"]
    w = sum(words[i] for i in range(a, b + 1))
    print(f"| {n} {name} | `chapters/ch{n:02d}.py` | {a}-{b} | {s:.2f} | {e:.2f} | {e - s:.1f} s | {w} | {row} | {st} |")
s, e = seg[94]["start"], seg[95]["end"]
w = words[94] + words[95]
print(f"| Finale | `chapters/finale.py` | 94-95 | {s:.2f} | {e:.2f} | {e - s:.1f} s + {tim['total_duration'] - e:.2f} s tail "
      f"(end {tim['total_duration']:.2f}) | {w} | U6, then the lift-off to the whole yard | placeholder (stage 4) |")
tot = sum(words.values())
m, sec = divmod(tim["total_duration"], 60)
print(f"\nTotal {tim['total_duration']:.3f} s ({int(m)}:{sec:04.1f}), {tot} spoken words, {len(words)} lines; end screen "
      f"{seg[94]['start'] - 0.4:.3f}-{seg[94]['start'] + 15.6:.3f}")
for a, b in ((1, 23), (24, 51), (52, 77), (78, 95)):
    print(f"lines {a}-{b}: {sum(words[i] for i in range(a, b + 1))} words, {seg[b]['end'] - seg[a]['start']:.1f} s")
