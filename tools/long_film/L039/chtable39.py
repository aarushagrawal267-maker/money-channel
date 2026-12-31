"""Prints the chapter table (lines, start, end, length, words) from films/L039_rupee_vs_dollar/audio/timing.json, for STATE.md."""
import json
P = "/home/user/money-channel/films/L039_rupee_vs_dollar"
tim = json.load(open(f"{P}/audio/timing.json"))
seg = {s["id"]: s for s in tim["segments"]}
sc = json.load(open(f"{P}/script.json"))
words = {l["id"]: len(l["spoken"].split()) for t in sc["takes"] for l in t["lines"]}
CH = [(1, "I The fixed years (with the hook)", 1, 24, "row 1 (y 0), right", "BUILT (stage 1)"),
      (2, "II Two weeks of dollars", 25, 37, "row 2 (y 3,000), left", "placeholder (stage 2)"),
      (3, "III The three forces", 38, 51, "row 3 (y 6,000), right", "placeholder (stage 2)"),
      (4, "IV What the RBI does", 52, 67, "row 4 (y 9,000), left", "placeholder (stage 3)"),
      (5, "V Who wins, who loses", 68, 80, "row 5 (y 12,000), right", "placeholder (stage 3)"),
      (6, "VI What you can take", 81, 95, "row 6 (y 15,000), left", "placeholder (stage 4)")]
print("| Ch | Module | Lines | Start (L first) | End (E last) | Length | Words | Row, direction | State |")
print("|---|---|---|---|---|---|---|---|---|")
for n, name, a, b, row, st in CH:
    s, e = seg[a]["start"], seg[b]["end"]
    w = sum(words[i] for i in range(a, b + 1))
    print(f"| {n} {name} | `chapters/ch{n:02d}.py` | {a}-{b} | {s:.2f} | {e:.2f} | {e - s:.1f} s | {w} | {row} | {st} |")
s, e = seg[96]["start"], seg[97]["end"]
w = words[96] + words[97]
print(f"| Finale | `chapters/finale.py` | 96-97 | {s:.2f} | {e:.2f} | {e - s:.1f} s + {tim['total_duration'] - e:.2f} s tail "
      f"(end {tim['total_duration']:.2f}) | {w} | U6, then the lift-off to the whole room | placeholder (stage 4) |")
tot = sum(words.values())
m, sec = divmod(tim["total_duration"], 60)
print(f"\nTotal {tim['total_duration']:.3f} s ({int(m)}:{sec:04.1f}), {tot} spoken words, {len(words)} lines; end screen "
      f"{seg[96]['start'] - 0.4:.3f}-{seg[96]['start'] + 15.6:.3f}")
for a, b in ((1, 24), (25, 51), (52, 80), (81, 97)):
    print(f"lines {a}-{b}: {sum(words[i] for i in range(a, b + 1))} words, {seg[b]['end'] - seg[a]['start']:.1f} s")
