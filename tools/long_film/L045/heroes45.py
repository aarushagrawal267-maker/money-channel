"""L045_car_true_cost: hero / typed of every line (1-23 = what chapter I builds; 24-92 = stage 1's PLAN, marked "PLAN": later
stages refine their own lines with heroes45_sN.py) and the fact_notes. Asserts id / text / spoken / gap_after unchanged against
script_voiced.json (once it exists). Then run make_beats.py (0 warnings)."""
import json
import pathlib
import sys

P = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L045_car_true_cost/script.json")
VOICED = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L045/script_voiced.json")
doc = json.loads(P.read_text())
if VOICED.exists():
    v = json.loads(VOICED.read_text())
    a = [(l["id"], l["text"], l["spoken"], l["gap_after"]) for t in doc["takes"] for l in t["lines"]]
    b = [(l["id"], l["text"], l["spoken"], l["gap_after"]) for t in v["takes"] for l in t["lines"]]
    assert a == b, "the voice fields changed: the voice is FROZEN"

H = {
 1: ("1A frame 0 (moving): a steel tape measure is pulled out along ONE linear axis ($0-$1,100 a month) as the camera pushes in; "
     "a roll of white floor tape unrolls to $773 on 'seven'", "PER MONTH · 1 TAPE SEGMENT = $100 A MONTH · MONTHLY LOAN PAYMENT · $773"),
 2: ("1A: the Experian receipt lies beside the tapes", "EXPERIAN · Q3 2026 · RELEASED · 3 DEC 2026"),
 3: ("1A: the cost row: its label and an orange roll waiting at $0", "ALL-IN COST · NEW CAR · $?,???"),
 4: ("1A: the orange tape unrolls to $1,072 on 'thousand' (1.39 times the white one, same scale); the AAA receipt", "$1,072 · AAA · YOUR DRIVING · COSTS 2026 · 15 SEP 2026"),
 5: ("1A: the assumptions land on masking tape under the orange tape", "NEW CAR · 5 YEARS · 75,000 MILES"),
 6: ("1A: sprayed in orange under the chart", "TWO DIFFERENT MEASURES · NOT A SUM"),
 7: ("1A: a dashed orange line drops from the end of the white tape to the orange one; a bracket over the extra stretch",
     "≈ 1.39 × · $1,072 ÷ $773 · COMPUTED"),
 8: ("1A: the last third of the orange tape is peeled away, leaving a dashed empty block", "≈ 1/3 · NO BILL · 34% OF THE COST · WHAT IS IT?"),
 9: ("1B: three manila work-order tags; A lit as the camera lands, B lit on 'bigger'", "THREE QUESTIONS · A · THE COST WITH NO BILL? · B · SMALLER PAYMENT · BIGGER WHAT?"),
 10: ("1B: tag C lit on 'cheaper'", "C · USED: REALLY CHEAPER? · ANSWER: CHAPTER V"),
 11: ("1B: sprayed under the tags", "US DATA ONLY · EVERY FIGURE DATED · EVERY SOURCE SHOWN"),
 12: ("1B: the hand-off on masking tape and an orange arrow out", "NEXT: I · PRICES, 2019 – 2026"),
 13: ("1C: a price tape measure ($0-$60K); the bottom slate tape unrolls to $51,091 on 'fifty' (NOV 2026, as first published)",
      "THE PRICE OF ENTRY · NOV 2026 · $51,091 · KBB · AS FIRST PUBLISHED"),
 14: ("1C: the top tape unrolls to $38,948 on 'thirty' (DEC 2019)", "DEC 2019 · $38,948 · DEC 2019: 3 JAN 2020"),
 15: ("1C: the middle tape unrolls to $47,077 on 'forty' (DEC 2021)", "DEC 2021 · $47,077 · THEN A RECORD"),
 16: ("1C: a dashed line where 2019 ended; a bracket to where 2026 ends", "+31% IN DOLLARS · COMPUTED"),
 17: ("1D: the same three tapes on the same scale; the CPI-U label", "IN NOV 2026 DOLLARS · ALL PRICES +31% · CPI-U, DEC 2019 → NOV 2026"),
 18: ("1D: striped orange tape extends the 2019 tape to $50,932 on 'fifty'", "$50,932 · SOLID = DOLLARS OF THE DAY · STRIPED = INFLATION ADDED"),
 19: ("1D: a dashed line at $51,091 through the rows; the 2021 tape extends to $56,742 on 'peak'",
      "ABOUT LEVEL · +0.3% · $56,742 · ≈ 10% BELOW THE 2021 PEAK · -10.0% · COMPUTED · CPI-U, NOV 2026 DOLLARS"),
 20: ("1E: the monthly tape measure again (same scale as 1A); two white rolls wait at $0", "THE MONTHLY PAYMENT · Q3 2019 · Q3 2026"),
 21: ("1E: $553 on 'five', $773 on 'six'; a bracket over the extra stretch; +40% on 'forty'", "$553 · $773 · +40% · COMPUTED · NOMINAL"),
 22: ("1F: the new price as a dashed outline; the used asking price unrolls to $26,955 on 'seven'",
      "A USED CAR · NEW · $51,091 · KBB, NOV 2026 · USED · $26,955 · AVERAGE ASKING PRICE · COX AUTOMOTIVE"),
 23: ("1F: a generic car (no badge) rolls onto the floor on 'driveway'; the hand-off and an orange arrow out", "NEXT: II · THE WHOLE BILL"),
}
PLAN = {
 24: ("PLAN 2A: the $1,072 tape comes back, re-laid in six colours as each part is named; AAA receipt", "AAA 2026 · PER YEAR"),
 25: ("PLAN 2A: the blue insurance tape lands; AAA's driver profile on a receipt", "INSURANCE · $2,098 · FULL COVERAGE"),
 26: ("PLAN 2A: the yellow fuel tape; AAA priced fuel at $4.15", "FUEL · $2,598 · AAA: $4.152/GAL"),
 27: ("PLAN 2A: an EIA receipt beside AAA's price", "EIA · NOV 2026 · REGULAR · $3.82/GAL"),
 28: ("PLAN 2B: the green tape", "MAINTENANCE + TIRES · $1,760"),
 29: ("PLAN 2B: the violet tape", "LOAN INTEREST · $1,184"),
 30: ("PLAN 2B: the teal tape", "LICENSE + TAXES · $802"),
 31: ("PLAN 2C: the dashed block, no receipt", "? · $4,422 · NO BILL"),
 32: ("PLAN 2C: the total with its assumptions", "$12,863 / YR · $35 / DAY · 86¢ / MI · NEW CAR · 5 YEARS · 75,000 MILES"),
 33: ("PLAN 2D: seven category tapes true to scale", "SMALL SEDAN $9,259 · HALF-TON PICKUP $16,449"),
 34: ("PLAN 2E: three mileages", "10K MI $10,992 · 15K MI $12,863 · 20K MI $14,799"),
 35: ("PLAN 2F: medium sedans, fuel per year", "MEDIUM SEDANS · ELECTRIC $712.50 · GAS $2,215 · HYBRID $1,436"),
 36: ("PLAN 2F: the totals side by side within the category", "$13,662 · $10,582 · $10,204 · AAA: NOT COMPARABLE WITH THE AVERAGE"),
 37: ("PLAN 2F: the depreciation part glows; NEXT: III", "NEXT: III"),
 38: ("PLAN 3A: the dashed block fills charcoal", "DEPRECIATION"),
 39: ("PLAN 3A", "$4,422 / YR · $22,110 · 5 YEARS"),
 40: ("PLAN 3A: answer A ticked", "34% · BIGGEST PART"),
 41: ("PLAN 3A: sold, traded, written off", "NO BILL · PAID AT THE END"),
 42: ("PLAN 3B: KBB's table as shrinking tapes", "KBB · 84% LEFT AFTER YEAR 1"),
 43: ("PLAN 3B", "72% · 61% · 45%"),
 44: ("PLAN 3C: other measures", "ISEECARS · 41.8% LOST · ASKING PRICES"),
 45: ("PLAN 3C", "9.6% – 63.1% BY MODEL"),
 46: ("PLAN 3D: the spread", "A SPREAD, NOT ONE TRUTH"),
 47: ("PLAN 3F: NEXT: IV", "NEXT: IV · THE LOAN"),
 48: ("PLAN 4A: Experian's average new loan", "EXPERIAN · Q3 2026 · $43,898"),
 49: ("PLAN 4A: the formula once", "6.36% · 69.3 MONTHS · PAYMENT = P × r / (1 − (1 + r)^−n)"),
 50: ("PLAN 4B: term shares", "LONGER THAN 72 MONTHS · 35.5%"),
 51: ("PLAN 4B", "Q3 2024 · 29.0%"),
 52: ("PLAN 4B: 19 of 100 squares", "$1,000+ · 19 IN 100"),
 53: ("PLAN 4C: the same loan, one rate", "ILLUSTRATION · SAME RATE, EVERY TERM"),
 54: ("PLAN 4C: 48 months", "48 MO · $1,038 · $5,936"),
 55: ("PLAN 4C: 72 months", "72 MO · $735 · $9,022"),
 56: ("PLAN 4C: 84 months", "84 MO · $649 · −$389"),
 57: ("PLAN 4D: answer B ticked", "$10,609 · +$4,673 INTEREST"),
 58: ("PLAN 4D", "SMALLER PAYMENT · BIGGER TOTAL"),
 59: ("PLAN 4E: value vs balance, ILLUSTRATION", "VALUE · OWED · ILLUSTRATION"),
 60: ("PLAN 4E", "SHORTFALL → NEXT LOAN"),
 61: ("PLAN 4F: NEXT: V", "NEXT: V"),
 62: ("PLAN 5A: BLS 2025 grid", "BLS · 2025 · TRANSPORTATION 16.5%"),
 63: ("PLAN 5A", "$13,492 / YR · $1,124 / MO · HOUSING 33.9%"),
 64: ("PLAN 5B", "ALL HOUSEHOLDS · 1.9 VEHICLES"),
 65: ("PLAN 5B", "AAA'S ONE NEW CAR ≈ 95% OF IT"),
 66: ("PLAN 5C: used vs new, ILLUSTRATION", "ILLUSTRATION · ASSUMPTIONS ON SCREEN"),
 67: ("PLAN 5C", "3 YEARS OLD · 5 YEARS · 75,000 MILES"),
 68: ("PLAN 5D", "NEW · $64,315"),
 69: ("PLAN 5D", "USED · $55,401 · −$9,312 · +$396"),
 70: ("PLAN 5E: answer C ticked", "REPAIRS 1.5× · 2× · GAP GONE"),
 71: ("PLAN 5F: NEXT: VI", "NEXT: VI"),
 72: ("PLAN 6A: AAA's own sentence on a RECREATION card", "RECREATION · REAL WORDS"),
 73: ("PLAN 6A", "PLACE · DRIVER · MODEL · MILES"),
 74: ("PLAN 6A", "KBB · MONTHLY"),
 75: ("PLAN 6B: Census ACS 2025", "CENSUS ACS · 2025 · 69.8%"),
 76: ("PLAN 6B", "3.8%"),
 77: ("PLAN 6C: the set-aside piles", "$149 / MO"),
 78: ("PLAN 6C", "0%: $8,914 · 4%: ≈ $9,849 · ASSUMED"),
 79: ("PLAN 6C", "ILLUSTRATION · NO FORECAST · NOT ADVICE"),
 80: ("PLAN 6D: a commonly cited rule of thumb", "20/4/10 · VERSIONS DIFFER"),
 81: ("PLAN 6D", "≈ $116,000 · ILLUSTRATION"),
 82: ("PLAN 6D", "MEAN PRE-TAX INCOME $110,847 · BLS 2025"),
 83: ("PLAN 6E: questions, not rules", "QUESTIONS"),
 84: ("PLAN 6E", "TOTAL COST?"),
 85: ("PLAN 6E", "TOTAL INTEREST?"),
 86: ("PLAN 6E", "WORTH AT THE END?"),
 87: ("PLAN 6E", "INSURANCE?"),
 88: ("PLAN 6E", "YOUR MILES?"),
 89: ("PLAN 6F", "HOW LONG?"),
 90: ("PLAN finale: the hook's two tapes BIG", "$773"),
 91: ("PLAN finale: the $1,072 tape in six colours", "$1,072 · SIX PARTS"),
 92: ("PLAN finale: the depreciation block labelled; FOR EDUCATION ONLY", "DEPRECIATION · FOR EDUCATION ONLY · NOT FINANCIAL ADVICE"),
}
NOTES = [
 "NO NEW RESEARCH: every figure, date and quote comes from pipeline/specs/L045_car_true_cost_research.py and its sources.md "
 "(researched 1 Jan 2027); facts.py carries the research file's constants, functions, derived values and asserts VERBATIM (the "
 "MODEL BLOCK) and asserts every figure and rounding the voice says (the FILM BLOCK, line numbers in its comments).",
 "TITLE: the research's TITLE_IDEA 'How Much Does a New Car Really Cost? $1,072 a Month' (51 characters): the searched question "
 "first (search = 35% of views, docs/analytics/2026-12-30.md), the gap paid by chapters II-III; $1,072 = AAA's $1,071.92 a month "
 "(Your Driving Costs 2026, released 15 Sep 2026: a new car, 5 years, 75,000 miles). Not one of the Shorts' titles (068/111, "
 "031/102, 152).",
 "HOOK: $773 = Experian's average new-car loan payment, Q3 2026 (State of the Automotive Finance Market, released 3 Dec 2026, slide "
 "33). $1,072 = AAA's $12,863 a year / 12 = $1,071.92. Two different measures (the payment repays a loan; AAA's cost counts "
 "depreciation instead), never added. 1.39x = $1,071.92 / $773 (COMPUTED: 'almost forty percent more'). Depreciation = $4,422 of "
 "$12,863.50 = 34.4% ('about a third').",
 "CHAPTER I: KBB ATP $51,091 (Nov 2026, Cox Automotive 9 Dec 2026; voice 'about fifty-one thousand', dated), $38,948 (Dec 2019, "
 "KBB 3 Jan 2020) and $47,077 (Dec 2021, KBB 11 Jan 2022), all as first published; +31.2% in dollars; CPI-U all items Dec 2019 "
 "256.974 -> Nov 2026 336.040 (+30.8%; BLS, read through the page tool): $50,932 and $56,742 in Nov 2026 dollars (COMPUTED); "
 "+0.3% and -10.0% after inflation. Experian average new payment Q3 2019 $553 -> Q3 2026 $773 (+39.8%, slide 34). Cox Automotive "
 "average used LISTING (asking) price $26,955, Nov 2026 (11 Dec 2026; voice 'about twenty-seven thousand', dated).",
 "CHAPTERS II-VI (the plan; later stages build them): AAA's parts (insurance $2,098; fuel $2,598 = 17.32 cents x 15,000 at "
 "AAA's $4.152 a gallon; maintenance, repair, tires $1,759.50 = 11.73 cents x 15,000; finance $1,184; license, registration, "
 "taxes $802; depreciation $4,422); EIA regular gasoline Nov 2026 $3.820; AAA range $9,259-$16,449 and $10,992 / $14,799; AAA "
 "medium sedans EV / gas / hybrid; KBB depreciation table 84/72/61/52/45%; iSeeCars 41.8% (9.6-63.1%); Experian Q3 2026 loan "
 "$43,898 at 6.36% for 69.26 months, 35.47% over 72 months (29.04% in Q3 2024), 19.08% of new loan payments $1,000+; the "
 "LOAN_GRID (ILLUSTRATION, same rate every term): $1,038 / $856 / $735 / $649 and $5,936 / $7,464 / $9,022 / $10,609; BLS CE "
 "2025: transportation 16.5%, $13,492, 1.9 vehicles; USED_5Y (ILLUSTRATION): $64,315 vs $55,401 / $59,800 / $64,199; Census ACS "
 "2025 69.8% / 3.8%; GAP_SET_ASIDE (ILLUSTRATION, assumed 0% / 4%): $8,914 / $9,849; 20/4/10 payment-only income ~$116,000 vs "
 "the mean pre-tax income $110,847.",
 "THE DATE RULE: every 'today' figure carries its date and source on screen (F.SRC_KBB, SRC_EXP, SRC_AAA, SRC_BLS, SRC_EIA, "
 "SRC_ACS, SRC_COX, SRC_CPI). TIME_SENSITIVE: KBB's price and Cox's used price are dated and ROUNDED in the voice; the screen has "
 "the exact figure 'AS FIRST PUBLISHED'. Chronology lint: after take 1 the only 4-digit years in `text` are 2025 (lines 62, 75).",
 "LEFT OUT (research LEFT_OUT / CARE): Edmunds figures (SECOND) are not voiced; no brand, model, dealer, lender, insurer or app; "
 "no politics or causes for price moves; no 'loses 10% off the lot'; AAA 2026 vs 2025 not compared; no other countries.",
 "PRONUNCIATION TEST (tools/long_film/L045/names.txt, names_test.log; Chatterbox + Whisper small.en / medium.en, beam 5): Triple A "
 "(heard AAA), Experian, Kelley Blue Book, Edmunds (medium 'Edmonds'), depreciation, amortization, sixty-nine months, per mile: "
 "right; 'iSeeCars' was heard 'Icy cars' / 'IC cars', 'Eye-See-Cars' was heard 'iSeeCars' by medium: spoken 'Eye-See-Cars'; "
 "'twenty, four, ten' was heard '2410': spoken 'twenty slash four slash ten' (heard 20-4-10).",
]
n = 0
for t in doc["takes"]:
    for l in t["lines"]:
        hero, typed = H.get(l["id"]) or PLAN[l["id"]]
        l["hero"], l["typed"] = hero, typed
        n += 1
assert n == 92
doc["fact_notes"] = NOTES
P.write_text(json.dumps(doc, indent=1, ensure_ascii=False) + "\n")
print("hero / typed written for", n, "lines")
