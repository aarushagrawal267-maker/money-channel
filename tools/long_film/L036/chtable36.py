"""Prints the chapter table (lines, start, end, length, words) from films/L036_scam_1992/audio/timing.json, for STATE.md."""
import json
P = "/home/user/money-channel/films/L036_scam_1992"
tim = json.load(open(f"{P}/audio/timing.json"))
seg = {s["id"]: s for s in tim["segments"]}
sc = json.load(open(f"{P}/script.json"))
words = {l["id"]: len(l["spoken"].split()) for t in sc["takes"] for l in t["lines"]}
CH = [(1, "I Two markets", 1, 27, "roof 1 (y 0), right", "BUILT (stage 1)"),
      (2, "II The paper", 28, 44, "roof 2 (y 4,800), left", "placeholder (stage 2)"),
      (3, "III The boom", 45, 55, "roof 3 (y 9,600), right", "placeholder (stage 2)"),
      (4, "IV The break", 56, 72, "roof 4 (y 14,400), left", "placeholder (stage 3)"),
      (5, "V What was found", 73, 87, "roof 5 (y 19,200), right", "placeholder (stage 3)"),
      (6, "VI What changed", 88, 107, "roof 6 (y 24,000), left", "placeholder (stage 4)")]
print("| Ch | Module | Lines | Start (L first) | End (E last) | Length | Words | Roof, direction | State |")
print("|---|---|---|---|---|---|---|---|---|")
for n, name, a, b, row, st in CH:
    s, e = seg[a]["start"], seg[b]["end"]
    w = sum(words[i] for i in range(a, b + 1))
    print(f"| {n} {name} | `chapters/ch{n:02d}.py` | {a}-{b} | {s:.2f} | {e:.2f} | {e - s:.1f} s | {w} | {row} | {st} |")
s, e = seg[108]["start"], seg[109]["end"]
w = words[108] + words[109]
print(f"| Finale | `chapters/finale.py` | 108-109 | {s:.2f} | {e:.2f} | {e - s:.1f} s + {tim['total_duration'] - e:.2f} s tail "
      f"(end {tim['total_duration']:.2f}) | {w} | U6, then the lift-off to the whole roofscape | placeholder (stage 4) |")
tot = sum(words.values())
m, sec = divmod(tim["total_duration"], 60)
print(f"\nTotal {tim['total_duration']:.3f} s ({int(m)}:{sec:04.1f}), {tot} spoken words, {len(words)} lines; end screen "
      f"{seg[108]['start'] - 0.4:.3f}-{seg[108]['start'] + 15.6:.3f}")
for a, b in ((1, 27), (28, 55), (56, 87), (88, 109)):
    print(f"lines {a}-{b}: {sum(words[i] for i in range(a, b + 1))} words, {seg[b]['end'] - seg[a]['start']:.1f} s")
