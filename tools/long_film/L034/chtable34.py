"""Prints the chapter table (lines, start, end, length, words) from films/L034_buy_a_stock/audio/timing.json, for STATE.md."""
import json
P = "/home/user/money-channel/films/L034_buy_a_stock"
tim = json.load(open(f"{P}/audio/timing.json"))
seg = {s["id"]: s for s in tim["segments"]}
sc = json.load(open(f"{P}/script.json"))
words = {l["id"]: len(l["spoken"].split()) for t in sc["takes"] for l in t["lines"]}
CH = [(1, "I The tap", 1, 25, "row 1 (y 0), right", "BUILT (stage 1)"),
      (2, "II The book", 26, 39, "row 2 (y 4,200), left", "placeholder (stage 2)"),
      (3, "III The middle", 40, 56, "row 3 (y 8,400), right", "placeholder (stage 2)"),
      (4, "IV The vault", 57, 72, "row 4 (y 12,600), left", "placeholder (stage 3)"),
      (5, "V The bill", 73, 85, "row 5 (y 16,800), right", "placeholder (stage 3)"),
      (6, "VI The guard rails", 86, 104, "row 6 (y 21,000), left", "placeholder (stage 4)")]
print("| Ch | Module | Lines | Start (L first) | End (E last) | Length | Words | Reach, direction | State |")
print("|---|---|---|---|---|---|---|---|---|")
for n, name, a, b, row, st in CH:
    s, e = seg[a]["start"], seg[b]["end"]
    w = sum(words[i] for i in range(a, b + 1))
    print(f"| {n} {name} | `chapters/ch{n:02d}.py` | {a}-{b} | {s:.2f} | {e:.2f} | {e - s:.1f} s | {w} | {row} | {st} |")
s, e = seg[105]["start"], seg[106]["end"]
w = words[105] + words[106]
print(f"| Finale | `chapters/finale.py` | 105-106 | {s:.2f} | {e:.2f} | {e - s:.1f} s + {tim['total_duration'] - e:.2f} s tail "
      f"(end {tim['total_duration']:.2f}) | {w} | U6, then the lift-off to the whole floor | placeholder (stage 4) |")
tot = sum(words.values())
m, sec = divmod(tim["total_duration"], 60)
print(f"\nTotal {tim['total_duration']:.3f} s ({int(m)}:{sec:04.1f}), {tot} spoken words, {len(words)} lines; end screen "
      f"{seg[105]['start'] - 0.4:.3f}-{seg[105]['start'] + 15.6:.3f}")
for a, b in ((1, 25), (26, 56), (57, 85), (86, 106)):
    print(f"lines {a}-{b}: {sum(words[i] for i in range(a, b + 1))} words, {seg[b]['end'] - seg[a]['start']:.1f} s")
