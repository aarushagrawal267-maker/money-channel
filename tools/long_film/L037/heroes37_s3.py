"""Stage 3: hero / typed of lines 59-86 (chapters IV-V) of films/L037_retirement_number/script.json, as chapters/ch04.py
and ch05.py build them (stage 1's PLAN notes replaced). Asserts id / text / spoken / gap_after of ALL lines unchanged
against the voiced copy (scratchpad/L037/script_voiced.json, or tools/long_film/L037/script_voiced.json). Lines outside
59-86 are not touched. Then run: python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L037_retirement_number"""
import json, pathlib, sys
P = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L037_retirement_number") / "script.json"
V = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L037/script_voiced.json")
if not V.exists():
    V = pathlib.Path(__file__).resolve().parent / "script_voiced.json"
H = {
 59: ("4A: six empty measuring tubes on one 0-5% scale with a dashed 4% line (Bengen 1994); the publication labels appear on 'every year'",
      "MORNINGSTAR'S YEARLY ESTIMATE · SINCE 2021 · A RESEARCH SOURCE · US RETIREES · DATES = WHEN PUBLISHED · 4.1% AS REPORTED BY BLOOMBERG · PUBLISHED · ESTIMATE · 2021 · 2022 · NOV 2023 · DEC 2024 · DEC 2025 · DASHED: 4%, BENGEN 1994 · 2021–22 RATES: AS CITED IN THE 2023–25 REPORTS"),
 60: ("4A: each tube fills and its figure lands on its word: 3.3 / 3.8 / 4.0 / 3.7 / 3.9", "3.3% · 3.8% · 4.0% · 3.7% · 3.9%"),
 61: ("4A: DEC 2026 on 'December', 4.1% on 'one'; A RECORD on 'record' (the tube ringed)", "DEC 2026 · 4.1% · A RECORD"),
 62: ("4B: a seesaw with the estimate's tube at its right end; a brass weight YIELDS drops on the left end on 'yields' and the tube rises; UP on 'rise'",
      "WHY THE ESTIMATE MOVES · TWO PULLS NAMED IN MORNINGSTAR'S REPORTS · A PICTURE, NOT A MODEL · BOND YIELDS UP · 4.15% TO 5.01% · US 10-YEAR TREASURY YIELD · START OF 2026 TO 4 DEC 2026 · VIA BLOOMBERG · THE ESTIMATE: UP · NOV 2023: UP TO 4.0% · ON HIGHER BOND YIELDS"),
 63: ("4B: a weight SHARES drops beside the tube on 'shares' and it sinks; SHARES EXPENSIVE on 'expensive', DOWN on 'fall'",
      "SHARES EXPENSIVE · DOWN · DEC 2024: DOWN TO 3.7% · ON PRICIER SHARES, LOWER YIELDS"),
 64: ("4C: four brass tags on hooks ('?' until their word): 30 YEARS on 'thirty', 9 IN 10 on 'nine-in-ten', ≈ 40% on 'forty'",
      "WHAT THE ESTIMATE ASSUMES · MORNINGSTAR'S BASE CASE FOR A NEW US RETIREE · 30 YEARS · 9 IN 10 TRIALS PASS · ≈ 40% IN SHARES · PASS = MONEY LEFT AFTER 30 YEARS · 40% SHARES: THE DEC 2026 BASE CASE, VIA BLOOMBERG"),
 65: ("4C: the fourth tag TAXES & FEES lit on 'taxes' and struck through on 'fees'", "TAXES & FEES · NOT INCLUDED"),
 66: ("4C: Dec 2025's tube at 3.9% drains through a brass siphon into a FEES beaker on 'cut'; 3.4% lands on 'three point four'",
      "PUBLISHED DEC 2025 · NO FEES: 3.9% · WITH 1% FEES: 3.4% · FEES"),
 67: ("4D: 35 glasses under 30 (the last five light on 'thirty-five': +5 YEARS); the 35-year tube fills to 3.5% under a dashed 3.9% line",
      "LONGER RETIREMENT, LOWER START · MORNINGSTAR · PUBLISHED DEC 2025 · SAME 90% TEST · ONE GLASS = ONE YEAR OF SPENDING · 30 YEARS · 35 YEARS · +5 YEARS · 3.9% · 3.5%"),
 68: ("4E: the 2025 tube fills to 4.7% beside 1994's 4% on 'seven'; HIS 2025 UPDATE ADDS lit on 'more kinds'",
      "BENGEN, THEN AND NOW · BENGEN, AS REPORTED BY MONEY.COM · 15 AUG 2025 · 1994 · 4% · AUG 2025 · 4.7% · HIS 1994 TEST · HALF US STOCKS · HALF US TREASURY NOTES · HIS 2025 UPDATE ADDS · INTERNATIONAL STOCKS · SMALL & MID-SIZE COMPANY STOCKS · = $47,000 IN YEAR 1 ON $1M"),
 69: ("4F, pushed in: one big glowing glass, THE US; A FAVORABLE CENTURY FOR RETURNS lit on 'good'",
      "BEYOND THE US · PFAU · JOURNAL OF FINANCIAL PLANNING · DEC 2010 · THE US · THE DATA BEHIND 4% · A FAVORABLE CENTURY FOR RETURNS"),
 70: ("4F, the pull-back on 'seventeen': 17 glasses fill; on 'only' 13 dim and 4 glow (bracketed); 4% SAFE IN 4 OF 17 lands on 'four'",
      "17 DEVELOPED MARKETS · 109 YEARS OF DATA · 4% SAFE IN 4 OF 17 · SAFE = LASTED 30 YEARS FROM EVERY START YEAR, EVEN WITH OPTIMISTIC ASSUMPTIONS · SCHEMATIC, SORTED · WHICH FOUR: NOT SHOWN · INDIA WAS NOT ONE OF THE 17"),
 71: ("4F: NEXT and the gold arrow out LEFT; then the turn: U4, down the ladder to J5", "NEXT: V · INDIA"),
 72: ("5A: two thermometers (pale columns); INDIA ≈ 6.1% lands on 'six point one'; two rows of 30 empty tubes on one scale",
      "PRICES: INDIA AND THE US · ILLUSTRATION · BILLS RISING A STEADY 6% (₹) AND 3% ($) · NOT A FORECAST · INDIA · US · ≈ 6.1% · A YEAR, AVERAGE · WORLD BANK · 2000–2024 · $ AND ₹ ARE SEPARATE EXAMPLES · NOT A CONVERSION"),
 73: ("5A: the US thermometer rises; ≈ 2.6% lands on 'two point six'", "≈ 2.6%"),
 74: ("5A: the ₹ bill's 30 tubes fill in a wave from 'fifty'; ≈ ₹2.7 LAKH / MONTH lands on 'two point seven'",
      "YEAR 1: ₹50,000 / MONTH · YEAR 30: ≈ ₹2.7 LAKH / MONTH"),
 75: ("5A: the $ bill's 30 tubes fill from 'forty'; ≈ $94,000 / YEAR lands on 'ninety-four'", "YEAR 1: $40,000 / YEAR · YEAR 30: ≈ $94,000 / YEAR"),
 76: ("5B: the ₹1.5 crore pot (25 glasses) drains year by year with its AGE ruler; EMPTY IN YEAR 29 on 'twenty-nine', AGE 88 on 'eighty-eight'",
      "THE ₹ POT, YEAR BY YEAR · ILLUSTRATION · RETURNS: A STEADY 7% · INFLATION: 6% · NO TAX OR FEES · RETIRE AT 60 · 1 GLASS = 1 YEAR'S SPENDING, AT THAT YEAR'S PRICES · AGE 60 … 90 · ₹1.5 CRORE · 4% · 25 GLASSES · EMPTY IN YEAR 29 · AGE 88"),
 77: ("5B: the ₹2 crore pot (33⅓) drains to ≈ 9.4 glasses at 90; ≈ ₹3.2 CRORE on 'three point two', AT 90 on 'ninety', ≈ ₹56 LAKH on 'fifty-six'",
      "₹2 CRORE · 3% · 33⅓ GLASSES · ≈ ₹3.2 CRORE AT 90 · ≈ ₹56 LAKH AT TODAY'S PRICES · ≈ 9.4 GLASSES LEFT · COMPUTED"),
 78: ("5C: the head lit on 'lower'; a row of 33⅓ glasses (25 lit, a dashed 4% line); question B's glass lying in its cradle",
      "BELOW 4%: TWO STUDIES FOR INDIA · BOTH WORKING PAPERS · FINDINGS AS SUMMARISED BY BUSINESS TODAY · 21 JUL 2025 · 1 GLASS = 1 YEAR'S SPENDING · 4%: 25× · QUESTION B"),
 79: ("5C: a schematic tray of 30 simulated cases fills on 'found'; 9 drain on 'nearly'; NEARLY 1 IN 3 lands on 'third'",
      "RAVI SARAOGI · WORKING PAPER, 2022 · SIMULATIONS AT A 4% START · SCHEMATIC · NEARLY 1 IN 3 · EMPTIED TOO SOON"),
 80: ("5C: RAJAN RAJU & RAVI SARAOGI lit on 'Rajan'; 3–3.5% lands on 'three'", "RAJAN RAJU & RAVI SARAOGI · WORKING PAPER, 2024 · 3–3.5%"),
 81: ("5C: glasses 26-33⅓ fill under a bracket and ≈ 29–33× lands on 'twenty-nine'; a NEW lying glass B stands up on 'thirty-three' and is ringed (OPEN QUESTION B answered)",
      "≈ 29–33× · QUESTION B · WHY DOES ONE INDIAN STUDY LAND BELOW 4%? · ANSWERED: HIGHER INFLATION"),
 82: ("5D: 100 brass tokens appear on 'reaches'; on an AGE ruler a gold bar of 18.3 years draws on 'eighteen'",
      "TIME: THE AVERAGE AND THE TAIL · SRS ABRIDGED LIFE TABLES 2016–20 · REGISTRAR GENERAL OF INDIA · AGE 60 70 80 90 100 · ≈ 18 MORE YEARS · AN AVERAGE · 18.3 AT 60 · 100 WHO REACH 60"),
 83: ("5D: on 'one in four' 74 tokens fade and 26 glow; 26 IN 100 lands on 'four'; the 85 mark and PASS 85 on 'eighty-five'", "26 IN 100 · PASS 85 · 85"),
 84: ("5D: a brass coin is tossed on 'coin'; a share tube fills to 45 beside a dashed 50; ≈ 45 IN 100 on 'flip'",
      "A MAN AND A WOMAN, BOTH 60: · COMPUTED · INDEPENDENT LIVES ASSUMED · COIN FLIP: 50 · ≈ 45 IN 100 · ONE OR BOTH PASS 85"),
 85: ("5E: a share tube of 8.15 million pensioners fills past a dashed HALF; 60% on 'half', UNDER ₹1,500 / MONTH on 'fifteen'",
      "EPS-95 PENSIONS · EPS-95 · LABOUR MINISTRY DATA (VIA PTI) · 31 MAR 2025 · 8.15 MILLION PENSIONERS · HALF · 60% · UNDER ₹1,500 / MONTH · ≈ 4.9 MILLION OF 8.15 MILLION"),
 86: ("5F: SAVE MORE? lit; 8⅓ dashed empty slots after 25 glasses on 'save'; NEXT and the gold arrow out RIGHT; then the turn: U5, down the ladder to J6",
      "SAVE MORE? · THE ONLY LEVER? · ONE GLASS = ONE YEAR OF SPENDING · THE GAP: ₹50 LAKH · NEXT: VI · THE LEVERS"),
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
assert n == len(H) == 28 and len(rl) == 110
json.dump(doc, open(P, "w"), indent=1, ensure_ascii=False)
print("hero / typed written for lines 59-86:", n)
