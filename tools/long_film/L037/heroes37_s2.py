"""Stage 2: hero / typed of lines 26-58 (chapters II-III) of films/L037_retirement_number/script.json, as chapters/ch02.py
and ch03.py build them (stage 1's PLAN notes replaced). Asserts id / text / spoken / gap_after of ALL lines unchanged
against the voiced copy (scratchpad/L037/script_voiced.json, or tools/long_film/L037/script_voiced.json). Lines outside
26-58 are not touched. Then run: python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L037_retirement_number"""
import json, pathlib, sys
P = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L037_retirement_number") / "script.json"
V = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L037/script_voiced.json")
if not V.exists():
    V = pathlib.Path(__file__).resolve().parent / "script_voiced.json"
H = {
 26: ("2A: a brass block engraved 4 over 100 turns upside down on 'upside down' (100 over 4); 1 ÷ 0.04 = 25 lands on 'twenty-five'",
      "FROM A RATE TO A MULTIPLE · COMPUTED · MULTIPLE = 1 ÷ STARTING RATE · 1 GLASS = 1 YEAR'S SPENDING · 4% = 4 ÷ 100 · 1 ÷ 0.04 = 25"),
 27: ("2A: the rack of 25 glasses fills on 'shortcut' (three racks laid out as ghosts on one scale)", "4% · 25×"),
 28: ("2A: the 28.6 rack fills on 'twenty-nine', the 33⅓ rack on 'thirty-three'; a dashed line at glass 25", "3.5% · ≈ 28.6× · 3% · 33⅓×"),
 29: ("2B, pushed in: a card lying face down turns over on 'assumption'", "HOW LONG 25 GLASSES LAST · ILLUSTRATION · ONE GLASS = ONE YEAR OF SPENDING · ? · THE HIDDEN ASSUMPTION"),
 30: ("2B, the pull-back: 25 full glasses over a year ruler 1-30; glass 1 runs on 'twenty-fifth'",
      "?? YEARS · YEAR 1 5 10 15 20 25 30 · ONE GLASS = 1/25 OF THE POT AT THE START · VALUED AT TODAY'S PRICES"),
 31: ("2B: the card's face lit on 'keeps'; glasses 2-25 run one a year, the ruler's notches lighting with them", "RETURNS = INFLATION · NO REAL GROWTH · NO TAX OR FEES"),
 32: ("2B: five dashed empty slots for years 26-30 on 'Not thirty'; 25 lands on 'Twenty-five'", "NOT 30 · YEARS 26–30: NOTHING LEFT · 25 YEARS"),
 33: ("2C: the same row under a brass sand rail; growth sand trickles into the glasses on 'keeps earning'",
      "WHAT GROWTH ADDS · ILLUSTRATION · STEADY RETURNS, NO TAX OR FEES · THE 25 GLASSES · + GROWTH ON THE MONEY STILL IN THE POT · YEARS 0-35"),
 34: ("2C: the five slots fill one by one; ≈ +1.3% lands on 'one point three'", "≈ +1.3% A YEAR ABOVE INFLATION"),
 35: ("2C: on the same year scale a $1M tube lying in chocks fills: ≈ 28.5 years on 'twenty-eight'",
      "$ EXAMPLE · $1M · $40,000 + 3% A YEAR (3% INFLATION ASSUMED) · 1 POINT ABOVE · ≈ 28.5 YEARS"),
 36: ("2C: the second tube fills: ≈ 33.6 years on 'thirty-three'", "2 POINTS ABOVE · ≈ 33.6 YEARS"),
 37: ("2D: the 4% rule's 30 glasses all run down on 'capital'; the five growth glasses bracketed on 'growth'",
      "CAPITAL, NOT JUST GROWTH · ILLUSTRATION · COMPUTED · THE 4% RULE · 25 + 5 FROM GROWTH · EMPTIED TO ZERO · FROM GROWTH"),
 38: ("2D: 33⅓ glasses (3%) lit on 'three', the 30-year line on 'thirty'; the last 3⅓ dim on 'trail'",
      "3% START · 33⅓ GLASSES · 30 YEARS · ≈ −0.7% REAL A YEAR · STILL"),
 39: ("2E: twelve tall return cards at the steady height; their bars jump to uneven heights on 'not'",
      "REAL YEARS ARE UNEVEN · YEARLY RETURNS · ILLUSTRATION · NOT DATA · THE STEADY ASSUMPTION"),
 40: ("2F: the uneven cards twice, the lower strip turned end for end; ORDER > AVERAGE on 'matter'; NEXT and the gold arrow out LEFT",
      "SAME CARDS, ANOTHER ORDER · ONE ORDER · REVERSED · ORDER > AVERAGE · AVERAGE: UNCHANGED · NEXT: III · ORDER OF RETURNS"),
 41: ("3A: two oak ledges, RETIREE A and B, each a strip of 30 return cards face down; 25 glasses fill on 'million'",
      "TWO RETIREES · ILLUSTRATION · SAME 30 RETURNS IN OPPOSITE ORDER · NOT REAL DATA · RETIREE A · RETIREE B · $1M EACH = 25 GLASSES OF $40,000"),
 42: ("3A: the first withdrawal glass on 'forty', two growing glasses on 'three'", "$40,000 IN YEAR 1 · THEN +3% A YEAR · $40,000 · $41,200 · $42,436 · +3%"),
 43: ("3A: both strips turn face up on 'thirty' (bars only: gains up in gold, losses down, pale); AVERAGE on 'averaging'", "AVERAGE: 6% A YEAR"),
 44: ("3A: B's cards slide end for end on 'order'", "(3A holds)"),
 45: ("3B: A's three loss cards light and get their figures on 'twenty' / 'ten' / 'six'; A's pot drains a year at a time",
      "RETIREE A: THE LOSSES COME FIRST · −20% · −10% · −6% · WITHDRAWALS: $40,000, THEN +3% A YEAR · 1 GLASS = $40,000 · YEAR ??"),
 46: ("3B: +8% × 27 on 'eight'; the year cursor runs on along the cards, the pot draining in step", "+8% × 27"),
 47: ("3B: the cursor reaches card 23 and the pot is empty: YEAR 23 on 'twenty-three' (cards 24-30 dim)", "YEAR 23 · THE POT IS EMPTY"),
 48: ("3C: B's strip (losses last) over B's pot (a rack of 78): it rises, then three losses on 'bad years last'; ≈ $1.8 MILLION on 'one point eight'",
      "RETIREE B: THE LOSSES COME LAST · ≈ $1.8 MILLION · ≈ 46 GLASSES OF $40,000 · COMPUTED · A: EMPTY IN YEAR 23"),
 49: ("3C: three cards lit on their words", "RETURNS: SAME · AVERAGE: SAME · ORDER: REVERSED"),
 50: ("3D: six glasses lose a fifth (PRICES −20%); on 'sell' glass 1 and a quarter of glass 2 fill the one-year measure; on 'never' the rest recover",
      "WHY THE ORDER MATTERS · ILLUSTRATION · A 20% FALL IN YEAR 1, THEN A RECOVERY · PRICES −20% · 1¼ GLASSES SOLD · FOR ONE YEAR'S SPENDING · 1 YEAR · PRICES RECOVER · THE SOLD SAND MISSES IT"),
 51: ("3D, pushed in: Bengen's sentence on a RECREATION page, highlighted on 'averages' and 'logical'",
      "W. BENGEN · OCT 1994 · RECREATION · HIS WORDS (page: The logical fallacy that got our hypothetical planner into trouble ...)"),
 52: ("3E: 1,000 thin tubes fill on 'simulations'; 100 run dry on 'same'",
      "MORNINGSTAR · DEC 2025 · SIMULATIONS · PUBLISHED 3 DEC 2025 (\"FOR 2026\") · A RESEARCH SOURCE · 1,000 SIMULATED TRIALS · PASS = AT LEAST 900 END WITH MONEY LEFT"),
 53: ("3E: the first share tube fills; NEARLY 70% lands on 'seventy'", "THE TRIALS THAT RAN OUT: · NEARLY 70% · INVESTMENTS DOWN BY YEAR 5"),
 54: ("3E: the second share tube; ABOUT 4% on 'four'", "GAINS IN THE FIRST 5 YEARS: · ABOUT 4% · LATER RAN OUT"),
 55: ("3F: a thermometer of prices rises from 'Inflation'", "WHEN PRICES JUMP EARLY · PRICES · +10% +20% +30% · 30 YRS · QUESTION A"),
 56: ("3F: 1966 on 'worst'; MORE THAN +25% on 'twenty-five' (the gold mark)", "BENGEN'S HARDEST START · 1966 · MORE THAN +25% · IN THE FIRST 5 YEARS · MORNINGSTAR · DEC 2025"),
 57: ("3F: 1E's tube fills to 33 years over the 30-year goal on 'thirty-three'", "EVEN SO: 4% LASTED · 33 YEARS · 33 · BENGEN · OCT 1994"),
 58: ("3F: a NEW lying glass A stands up on 'almost' and is ringed (OPEN QUESTION A answered); NEXT and the gold arrow out RIGHT; then the turn: U3, down the ladder to J4",
      "QUESTION A · WHICH START YEARS NEARLY FAILED? · ANSWERED: STARTS LIKE 1966 · NEXT: IV · ESTIMATES, DATED"),
}
doc = json.load(open(P))
ref = json.load(open(V))
rl = {l["id"]: l for t in ref["takes"] for l in t["lines"]}
n = 0
for t in doc["takes"]:
    for l in t["lines"]:
        r = rl[l["id"]]
        assert (l["id"], l["text"], l["spoken"], l["gap_after"]) == (r["id"], r["text"], r["spoken"], r["gap_after"]), l["id"]
        if l["id"] in H:
            l["hero"], l["typed"] = H[l["id"]]
            n += 1
assert n == len(H) == 33 and len(rl) == 110
json.dump(doc, open(P, "w"), indent=1, ensure_ascii=False)
print("hero / typed written for lines 26-58:", n)
