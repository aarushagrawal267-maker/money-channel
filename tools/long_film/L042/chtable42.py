"""Prints the chapter table (lines, start, end, length, words) from films/L042_india_salary/audio/timing.json, for STATE.md.
Words: spelled-out acronyms ("E M I", "R B I", "S B I's", "N B F Cs") count as one word; the split() count is printed too."""
import json, re, sys
P = "/home/user/money-channel/films/L042_india_salary"
tim = json.load(open(sys.argv[1] if len(sys.argv) > 1 else f"{P}/audio/timing.json"))
seg = {s["id"]: s for s in tim["segments"]}
sc = json.load(open(f"{P}/script.json"))


def nwords(s):
    return len(re.sub(r"\b(?:[A-Z] ){1,4}[A-Z](?:'s|s)?\b", "ACR", s).split())


words = {l["id"]: nwords(l["spoken"]) for t in sc["takes"] for l in t["lines"]}
wsplit = {l["id"]: len(l["spoken"].split()) for t in sc["takes"] for l in t["lines"]}
CH = [(1, "I Three worlds of work (with the hook)", 1, 25, "row 1 (y 0), right", "BUILT (stage 1)"),
      (2, "II Average vs typical", 26, 40, "row 2 (y 3,000), left", "placeholder (stage 2)"),
      (3, "III Nominal vs real", 41, 54, "row 3 (y 6,000), right", "placeholder (stage 2)"),
      (4, "IV What moves earnings", 55, 67, "row 4 (y 9,000), left", "placeholder (stage 3)"),
      (5, "V The tax mirror", 68, 79, "row 5 (y 12,000), right", "placeholder (stage 3)"),
      (6, "VI Questions to ask", 80, 92, "row 6 (y 15,000), left", "placeholder (stage 4)")]
print("| Ch | Module | Lines | Start (L first) | End (E last) | Length | Words | Row, direction | State |")
print("|---|---|---|---|---|---|---|---|---|")
for n, name, a, b, row, st in CH:
    s, e = seg[a]["start"], seg[b]["end"]
    w = sum(words[i] for i in range(a, b + 1))
    print(f"| {n} {name} | `chapters/ch{n:02d}.py` | {a}-{b} | {s:.2f} | {e:.2f} | {e - s:.1f} s | {w} | {row} | {st} |")
s, e = seg[93]["start"], seg[95]["end"]
w = words[93] + words[94] + words[95]
print(f"| Finale | `chapters/finale.py` | 93-95 | {s:.2f} | {e:.2f} | {e - s:.1f} s + {tim['total_duration'] - e:.2f} s tail "
      f"(end {tim['total_duration']:.2f}) | {w} | U6, then the lift-off to the whole station | placeholder (stage 4) |")
tot = sum(words.values())
m, sec = divmod(tim["total_duration"], 60)
print(f"\nTotal {tim['total_duration']:.3f} s ({int(m)}:{sec:04.1f}), {tot} spoken words ({sum(wsplit.values())} by split()), "
      f"{len(words)} lines; end screen {seg[94]['start'] - 0.4:.3f}-{seg[94]['start'] + 15.6:.3f}")
for a, b in ((1, 25), (26, 54), (55, 79), (80, 95)):
    print(f"lines {a}-{b}: {sum(words[i] for i in range(a, b + 1))} words, {seg[b]['end'] - seg[a]['start']:.1f} s")
