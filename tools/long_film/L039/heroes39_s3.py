"""Stage 3: hero / typed of lines 52-80 (chapters IV-V) of films/L039_rupee_vs_dollar/script.json, as chapters/ch04.py and
ch05.py build them (stage 1's PLAN notes replaced). Asserts id / text / spoken / gap_after of ALL lines unchanged against the
voiced copy (scratchpad/L039/script_voiced.json, or tools/long_film/L039/script_voiced.json). Lines outside 52-80 are not
touched. Quotes on typed RECREATION sheets are described, not copied (make_beats flags a typed phrase that is also spoken).
Then run: python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L039_rupee_vs_dollar"""
import json, pathlib, sys
P = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L039_rupee_vs_dollar") / "script.json"
V = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L039/script_voiced.json")
if not V.exists():
    V = pathlib.Path(__file__).resolve().parent / "script_voiced.json"
H = {
 52: ("4A: the RBI's words of 5 Jun 2026 (energy prices, West Asia) typed on a RECREATION sheet on 'Energy', marked on 'sharply'; 2026 · THE SLIDE on 'twenty-six'",
      "2026 · THE SLIDE · ONE COIN = ₹1 · ONE BRASS TOKEN = $1 BILLION · RBI · 5 JUN 2026 · GOVERNOR'S STATEMENT · [its words on the West Asia impasse and energy prices] · RECREATION"),
 53: ("4A: the 2026 coin row (1 JAN ₹89.98, FBIL) steps to ₹96.84 on 'ninety-seven'; the weakest-reference-rate label lights on 'weakest' (never 'record')",
      "₹0 … ₹100 · 1 JAN · ₹89.98 · ₹96.84 · WEAKEST REFERENCE RATE OF 2026 (TO 23 DEC): / ₹96.84 · 20 MAY · FBIL · RUPEES FOR $1 · FBIL REFERENCE RATE"),
 54: ("4A: the broad dollar index dial: the needle barely moves, 2 JAN 119.61 -> 20 MAY 119.16 on 'stronger' (FRED); −0.4% COMPUTED",
      "BROAD DOLLAR INDEX · FRED · 100 · 120 · 140 · 2 JAN · 119.61 -> 20 MAY · 119.16 · BARELY MOVED: −0.4% · COMPUTED"),
 55: ("4A: the oil drum glints on 'oil' ($114.5, Indian crude basket, Apr 2026); 16.4 tokens fly out of the INDIA tray on 'money' ($16.4 BN OUT)",
      "$114.5 · A BARREL · INDIAN CRUDE BASKET · APR 2026 AVERAGE · PPAC VIA RBI · 5 JUN 2026 · INDIA · $16.4 BN OUT · FPI NET OUTFLOWS · FY2025-26 · RBI · 8 JUN 2026"),
 56: ("4B: arrives pushed in on a closed brass-bound strongbox; the lid swings open on 'reserves', the camera pulls back: 700.9 tokens in four compartments lit on 'dollars' / 'currencies' / 'gold'; P01 the RBI, Mumbai",
      "FOREIGN EXCHANGE RESERVES · $700.9 BILLION · AS ON 18 DEC 2026 · RBI · FOREIGN CURRENCY ASSETS / DOLLARS AND OTHER CURRENCIES / $584.6 BN · GOLD / $93.3 BN · SDR $18.2 BN · IMF $4.7 BN · THE RBI, MUMBAI / PHOTO: DESIBOY101 · CC BY 4.0 / SEP 2024"),
 57: ("4B: a brass $ weight slides out to THE MARKET on 'sells', another comes back on 'buys' (ILLUSTRATION · NO AMOUNTS)",
      "THE MARKET · SELLS $ / IN A FAST SLIDE · BUYS $ / WHEN MONEY POURS IN · ILLUSTRATION · NO AMOUNTS"),
 58: ("4C: a NEW ledger B untied and opened on 'target' (1C's stay tied), the answer in pencil, ringed; the RBI's words of 5 Jun 2026 typed on a RECREATION sheet on 'said', marked on 'target'",
      "QUESTION B, ANSWERED · B · hold the line? / 1 · no level, no band / 2 · damps fast swings · QUESTION B / CAN IT HOLD THE LINE? / ANSWER: NO TARGET; IT DAMPS SWINGS · RBI · 5 JUN 2026 · GOVERNOR'S STATEMENT · [its words: no target level or band; market forces] · RECREATION"),
 59: ("4C: the same statement's words on volatility typed on a second RECREATION sheet on 'aim', marked on 'excessive'",
      "THE SAME STATEMENT · RBI · 5 JUN 2026 · [its words: curb excessive volatility, prevent disorderly movements] · RECREATION"),
 60: ("4D: reserves on one axis from $0 in stacked bands (RBI WSS): 27 FEB $728.5 BN on 'February', drawn to 26 JUN $666.9 BN on 'June'; −$61.6 BN on 'sixty-one' as 61.6 tokens in two piles",
      "RESERVES IN 2026 · ONE AXIS FROM $0 · RBI WSS, AS-ON DATES · ONE BRASS TOKEN = $1 BILLION · $0 … $800 · 27 FEB · $728.5 BN · 26 JUN · $666.9 BN · FOREIGN CURRENCY ASSETS · GOLD, AT MARKET PRICES · SDR + IMF · −$61.6 BN · 27 FEB TO 26 JUN · RBI WSS · + $0.4 BN SDR AND IMF"),
 61: ("4D: the gold pile (29.1 gold tokens) sheens and is ringed on 'gold'; ≈ 47% OF THE FALL (COMPUTED) on 'half'",
      "GOLD: −$29.1 BN · VALUED AT A LOWER PRICE · ≈ 47% OF THE FALL · COMPUTED"),
 62: ("4D: the foreign-currency pile (32.1 tokens) sheens on 'currency'; PART OF IT USED TO STEADY THE RUPEE on 'used' (no sale amount)",
      "FOREIGN CURRENCY: −$32.1 BN · PART OF IT USED TO STEADY THE RUPEE · WITH VALUATION CHANGES · NO SALE AMOUNT SHOWN"),
 63: ("4E: 8 JUN 2026 · SWAP WINDOW on 'eighth'; a two-leg arrow: a $ weight goes from A BANK to THE RBI on 'swap' (now, FBIL rate); the dashed return leg on 'three' (at maturity, the same rate)",
      "8 JUN 2026 · SWAP WINDOW · A BANK · THE RBI · NOW: THE BANK SELLS $ TO THE RBI / AT THE FBIL REFERENCE RATE · AT MATURITY (3 TO 5 YEARS) / IT BUYS THEM BACK AT THE SAME RATE · FOR FRESH FCNR(B) DEPOSITS · RBI CIRCULAR · 8 JUN 2026 · HISTORY: OPEN TO 16 OCT 2026 · NOT A RECOMMENDATION"),
 64: ("4E: 122.8 brass tokens pour in on 'brought' ($122.8 BN on 'twenty-two', net NRI deposits Jul-Sep 2026, RBI)",
      "$122.8 BN · NET NRI DEPOSITS · JUL-SEP 2026 · RBI · 1 DEC 2026 · ONE BRASS TOKEN = $1 BILLION"),
 65: ("4E: the reserves chart continues on the same scale: 26 JUN $666.9 BN -> 4 SEP $785.7 BN on 'eighty-six' (2026 HIGH) -> 18 DEC $700.9 BN",
      "RESERVES, CONTINUED · THE SAME SCALE · 26 JUN · 4 SEP · 18 DEC · $666.9 BN · $785.7 BN · 2026 HIGH · RBI WSS · $700.9 BN · 2013: FCNR(B) FUNDS AND SWAPS / BROUGHT $34 BN · RBI · 28 JAN 2014"),
 66: ("4F: a chart recorder (ILLUSTRATION): the pen zigzags; the level (dashed) lights on 'level'; a brass damper engages on 'slow' and the trace calms",
      "LEVEL AND SPEED · ILLUSTRATION · NOT DATA · WHERE IT SITS: / MARKET FORCES · HOW FAST IT MOVES: / RBI SMOOTHING · A BRAKE, NOT A WALL"),
 67: ("4F: a ₹ weight slides from PAYS to GAINS on 'pays' / 'gains'; NEXT and the arrow out LEFT; then the turn: U4, down to J5",
      "PAYS · GAINS · NEXT: V · WHO WINS, WHO LOSES · (U4) CLOSED IV · THE RBI / NO TARGET LEVEL OR BAND / IT SLOWS THE SPEED"),
 68: ("5A: one peacock coin drops onto the 23 Dec 2026 row on 'one' (+ ₹1); the camera pushes in on it, then pulls back on 'year' as two trays fill with tokens",
      "ONE RUPEE MORE PER DOLLAR · ₹0 … ₹100 · 23 DEC 2026 · ₹92.91 · FBIL REFERENCE RATE · ONE COIN = ₹1 · + ₹1 · IF A DOLLAR COST ₹1 MORE / ILLUSTRATION · ONE BRASS TOKEN = $1 BILLION · EACH TOKEN ($1 BN) × ₹1 = ₹100 CRORE"),
 69: ("5A: the software tray sheens and + ≈ ₹22,140 CRORE lands on 'twenty-two' (on paper, COMPUTED)",
      "SOFTWARE EXPORTS · FY2025-26 · $221.4 BN · RBI SURVEY · 18 SEP 2026 · INVOICED MAINLY IN DOLLARS · + ≈ ₹22,140 CRORE · ON PAPER · COMPUTED"),
 70: ("5A: the remittances tray sheens and + ≈ ₹15,071 CRORE lands on 'fifteen' (on paper, COMPUTED)",
      "MONEY SENT HOME · $150.7 BN · WORLD BANK · CALENDAR 2025 · + ≈ ₹15,071 CRORE · ON PAPER · COMPUTED"),
 71: ("5B: the petroleum tray (173.9 tokens) sheens and − ≈ ₹17,390 CRORE lands on 'seventeen'; the summing slip's last row with it",
      "WHO PAYS · PETROLEUM IMPORTS · FY2025-26 · $173.9 BN · RBI · 8 JUN 2026 · − ≈ ₹17,390 CRORE · ON PAPER · COMPUTED · ₹1 ON THE RATE, ONE YEAR OF FLOWS: · SOFTWARE EXPORTERS + ₹22,140 CRORE · FAMILIES + ₹15,071 CRORE · PETROLEUM IMPORTERS − ₹17,390 CRORE"),
 72: ("5B: an ON PAPER · COMPUTED stamp slams on 'paper'; REAL RESULTS DIFFER and its items light on 'contracts' / 'hedges' / 'prices' / 'shift' (no company named)",
      "ON PAPER · COMPUTED (stamp) · REAL RESULTS DIFFER: · CONTRACT TERMS · CURRENCY HEDGES · PRICE CHANGES · VOLUMES · NO COMPANY'S GAIN OR LOSS IS SHOWN"),
 73: ("5C: two pump dials tick to +7.4% on 'seven' (petrol) and +8.4% on 'eight' (diesel), each figure landing at once",
      "AT THE PUMP · MAY 2026 · PETROL · DIESEL · 0% … 10% · +7.4% · +8.4% · RISE OVER THE MONTH OF MAY 2026 · RBI · 5 JUN 2026"),
 74: ("5D: a generic suitcase; the $50,000 slip lights on 'fifty' (ILLUSTRATION); the first price tag ≈ ₹39.33 LAKH on 'thirty-nine'; P05 baggage claim",
      "A YEAR ABROAD · $50,000 · ONE YEAR OF STUDY ABROAD / ILLUSTRATION · ≈ ₹39.33 LAKH / 2022 AVERAGE / ₹78.65 · FBIL · BAGGAGE CLAIM (ILLUSTRATIVE) / PHOTO: TOASTYKEN · CC BY 2.0"),
 75: ("5D: the second price tag ≈ ₹46.45 LAKH on 'forty-six'; +18% COMPUTED",
      "≈ ₹46.45 LAKH / 23 DEC 2026 / ₹92.91 · FBIL · +18% · COMPUTED · THE SAME $50,000"),
 76: ("5E: NOMINAL VS REAL on 'real'; two brass bars at the base 100 on one scale from 0; REER = NEER ADJUSTED FOR PRICES on 'inflation'",
      "NOMINAL VS REAL · FY2024-25 · RBI BULLETIN · 23 OCT 2026 · REER BASED ON CPI (COMBINED) · 0 … 100 · 100 = 2015-16, THE BASE YEAR · NEER · PLAIN TERMS · REER · AFTER INFLATION · REER = NEER ADJUSTED FOR PRICES"),
 77: ("5E: 40 CURRENCIES on 'forty'; the NEER bar shortens to 91.03 on 'nine' (−9.0% · WEAKER)",
      "40 CURRENCIES, TRADE-WEIGHTED · 91.03 · −9.0% · WEAKER"),
 78: ("5E: the REER bar lengthens to 105.41 on 'five' (+5.4% · STRONGER)",
      "105.41 · +5.4% · STRONGER"),
 79: ("5E: a peacock bracket between the bar ends on 'kept'; the difference is prices (COMPUTED: REER ÷ NEER); later, Sep 2026, dated and provisional",
      "THE DIFFERENCE IS PRICES: · INDIA'S ROSE ≈ 16% MORE THAN ITS PARTNERS' · COMPUTED: 105.41 ÷ 91.03 · LATER, SEP 2026 (PROVISIONAL): / NEER 78.10 · REER 92.24"),
 80: ("5F: a NEW ledger C untied and opened on 'automatically' (1C's stay tied), the answer in pencil, 'speed' peacock on 'Speed', ringed; WEAKER ≠ WORSE; NEXT and the arrow out RIGHT; then the turn: U5, down to J6",
      "QUESTION C, ANSWERED · C · weaker = worse? / 1 · not by itself / 2 · speed matters · QUESTION C / WEAKER = WORSE? / ANSWER: NOT BY ITSELF; FAST FALLS HURT · WEAKER / ≠ WORSE · BUT FAST FALLS HURT · NEXT: VI · WHAT YOU CAN TAKE · (U5) CLOSED V · WINNERS AND LOSERS / EXPORTERS AND FAMILIES GAIN · IMPORTERS PAY / WEAKER ≠ WORSE · FAST HURTS"),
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
assert n == len(H) == 29 and len(rl) == 97
json.dump(doc, open(P, "w"), indent=1, ensure_ascii=False)
print("hero / typed written for lines 52-80:", n)
