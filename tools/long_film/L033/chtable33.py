"""Prints the chapter table (lines, start, end, length, words) from films/L033_nokia/audio/timing.json, for STATE.md."""
import json
P = "/home/user/money-channel/films/L033_nokia"
tim = json.load(open(f"{P}/audio/timing.json"))
seg = {s["id"]: s for s in tim["segments"]}
sc = json.load(open(f"{P}/script.json"))
words = {l["id"]: len(l["spoken"].split()) for t in sc["takes"] for l in t["lines"]}
CH = [(1, "I The mill on the rapids", 1, 21, "reach 1 (y 0), right", "BUILT (stage 1)"),
      (2, "II Sell the past", 22, 31, "reach 2 (y 4,200), left", "placeholder (stage 2)"),
      (3, "III Four in ten", 32, 44, "reach 3 (y 8,400), right", "placeholder (stage 2)"),
      (4, "IV The fall", 45, 65, "reach 4 (y 12,600), left", "placeholder (stage 3)"),
      (5, "V The sale", 66, 76, "reach 5 (y 16,800), right", "placeholder (stage 3)"),
      (6, "VI What was left", 77, 98, "reach 6 (y 21,000), left", "placeholder (stage 4)")]
print("| Ch | Module | Lines | Start (L first) | End (E last) | Length | Words | Reach, direction | State |")
print("|---|---|---|---|---|---|---|---|---|")
for n, name, a, b, row, st in CH:
    s, e = seg[a]["start"], seg[b]["end"]
    w = sum(words[i] for i in range(a, b + 1))
    print(f"| {n} {name} | `chapters/ch{n:02d}.py` | {a}-{b} | {s:.2f} | {e:.2f} | {e - s:.1f} s | {w} | {row} | {st} |")
s, e = seg[99]["start"], seg[100]["end"]
w = words[99] + words[100]
print(f"| Finale | `chapters/finale.py` | 99-100 | {s:.2f} | {e:.2f} | {e - s:.1f} s + {tim['total_duration'] - e:.2f} s tail "
      f"(end {tim['total_duration']:.2f}) | {w} | U6, then the lift-off to the whole river | placeholder (stage 4) |")
tot = sum(words.values())
m, sec = divmod(tim["total_duration"], 60)
print(f"\nTotal {tim['total_duration']:.3f} s ({int(m)}:{sec:04.1f}), {tot} spoken words, {len(words)} lines; end screen "
      f"{seg[99]['start'] - 0.4:.3f}-{seg[99]['start'] + 15.6:.3f}")
for a, b in ((22, 44), (45, 76), (77, 98)):
    print(f"lines {a}-{b}: {sum(words[i] for i in range(a, b + 1))} words, {seg[b]['end'] - seg[a]['start']:.1f} s")
