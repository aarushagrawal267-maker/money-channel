"""Prints the chapter table (lines, start, end, length, words) from films/L029_debt_payoff/audio/timing.json."""
import json
P = "/home/user/money-channel/films/L029_debt_payoff"
tim = json.load(open(P + "/audio/timing.json"))
seg = {s["id"]: s for s in tim["segments"]}
sc = json.load(open(P + "/script.json"))
lines = {l["id"]: l for t in sc["takes"] for l in t["lines"]}
CH = [(1, "I The shoe dog", 1, 18, "row 1 (y 0), right", "BUILT (stage 1)"),
      (2, "II The breakup, and a $35 logo", 19, 29, "row 2 (y 2,700), left", "placeholder (stage 2)"),
      (3, "III The waffle iron", 30, 41, "row 3 (y 5,400), right", "placeholder (stage 2)"),
      (4, "IV Growing broke", 42, 54, "row 4 (y 8,100), left", "placeholder (stage 3)"),
      (5, "V Going public, and the Jordan bet", 55, 69, "row 5 (y 10,800), right", "placeholder (stage 3)"),
      (6, "VI Nike today, and three lessons", 70, 91, "row 6 (y 13,500), left", "placeholder (stage 4)")]
print("| Ch | Module | Lines | Start (L first) | End (E last) | Length | Words | Row, direction | State |")
print("|---|---|---|---|---|---|---|---|---|")
tot_w = 0
for n, name, a, b, row, state in CH:
    w = sum(len(lines[i]["spoken"].split()) for i in range(a, b + 1))
    tot_w += w
    print(f"| {n} {name} | `chapters/ch{n:02d}.py` | {a}-{b} | {seg[a]['start']:.2f} | {seg[b]['end']:.2f} | "
          f"{seg[b]['end'] - seg[a]['start']:.1f} s | {w} | {row} | {state} |")
w = sum(len(lines[i]["spoken"].split()) for i in (92, 93))
tot_w += w
tail = tim["total_duration"] - seg[93]["end"]
print(f"| Finale | `chapters/finale.py` | 92-93 | {seg[92]['start']:.2f} | {seg[93]['end']:.2f} | "
      f"{seg[93]['end'] - seg[92]['start']:.1f} s + {tail:.2f} s tail (end {tim['total_duration']:.2f}) | {w} | U6, then the lift-off to the whole hide | placeholder (stage 4) |")
print("words", tot_w, "total", tim["total_duration"], "end screen", round(seg[92]["start"] - 0.4, 3), round(seg[92]["start"] - 0.4 + 16, 3))
