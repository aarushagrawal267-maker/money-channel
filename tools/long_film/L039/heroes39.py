"""Sets hero / typed of every line of films/L039_rupee_vs_dollar/script.json (lines 1-24 = what chapter 1 builds; 25-97 =
stage 1's PLAN, marked "PLAN": later stages refine them with their own heroes39_sN.py) and the fact_notes. Asserts that
id / text / spoken / gap_after are unchanged against script_voiced.json (the frozen voice). Then run make_beats.py."""
import json, pathlib, sys
P = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L039_rupee_vs_dollar") / "script.json"
REF = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L039/script_voiced.json")
H = {
 1: ("1A at frame 0: the question; one brass rule, two coin rows; the 3.32-coin row is ringed on 'three'",
     "WHY DOES THE RUPEE / KEEP FALLING? · ₹0 … ₹100 · ₹3.32 · 1947-48 · RBI FISCAL-YEAR AVERAGE · TIED TO STERLING · ONE COIN = ₹1 · A ROW = RUPEES NEEDED FOR $1 · DRAWN COINS AND WEIGHTS ARE GENERIC, NOT REAL DESIGNS"),
 2: ("1A: the 92.91-coin row (23 Dec 2026, FBIL) pings at its end on 'ninety-two'", "23 DEC 2026 · FBIL REFERENCE RATE · ₹92.91"),
 3: ("1A: ×28 lands on 'Twenty-eight'; the long row underlined in peacock", "×28 · IN RUPEES · PER DOLLAR"),
 4: ("1A: the question underlined in peacock on 'falling'", "(the frame-0 question)"),
 5: ("1A: the reading slip lights on 'price'", "THE RATE = RUPEES FOR $1"),
 6: ("1A: BIGGER NUMBER = WEAKER RUPEE lights with it", "BIGGER NUMBER = WEAKER RUPEE"),
 7: ("1B: JULY 1991 lights on 'July'; ≈ ₹26 lands on 'twenty-six'", "IMPORT COVER: THEN AND NOW · ONE SQUARE = ONE WEEK OF IMPORTS · JULY 1991 · ≈ ₹26 · 8 JUL 1991: ₹25.86 · NEW YORK RATE · FED H.10"),
 8: ("1B: two week slips light on 'two' (≈ 2 WEEKS); the gold crate glints on 'gold'", "≈ 2 WEEKS · “A MERE FORTNIGHT” · BUDGET SPEECH · 24 JUL 1991 · GOLD SHIPPED ABROAD · MAY AND JULY 1991"),
 9: ("1B: LATE 2026, ≈ ₹93 on 'ninety-three'; 43.3 week slips light on 'ten' (≈10 MONTHS); the reserves slip on 'reserves'", "LATE 2026 · ≈ ₹93 · 23 DEC 2026: ₹92.91 · FBIL REFERENCE RATE · ≈10 MONTHS · “AROUND 10 MONTHS” · RBI · 4 DEC 2026 · $700.9 BILLION · RESERVES · AS ON 18 DEC 2026 · RBI"),
 10: ("1B: the 2 slips ringed, the 43.3 slips bracketed (one measure, two moments)", "(marks only)"),
 11: ("1C: three maroon ledgers tied with cotton string; slip A and tag A light on 'falling'", "THREE SEALED LEDGERS · QUESTION A · WHY THE LONG CLIMB, · EVER SINCE 1947? · OPENED IN III · A"),
 12: ("1C: slip B and tag B light on 'stop'", "QUESTION B · THE RBI: · CAN IT HOLD THE LINE? · OPENED IN IV · B"),
 13: ("1C: slip C and tag C light on 'bad'", "QUESTION C · WEAKER = WORSE? · WHO GAINS, WHO PAYS · OPENED IN V · C"),
 14: ("1D: THE FIXED YEARS: a £ weight and the 1947-48 row (3.32 coins) on its brass rule", "THE FIXED YEARS · POUND STERLING · ₹0 … ₹8 · 1947-48: ₹3.32 · RBI · FISCAL-YEAR AVERAGE"),
 15: ("1D: a cotton thread ties the row to the £ weight on 'tied'", "PEGGED TO STERLING · RBI"),
 16: ("1D: the row steps to 4.76 coins on 'thirty'; the devaluation lands", "19 SEP 1949 · DEVALUED 30.5% · AS THE STERLING AREA DID · RBI CHRONOLOGY"),
 17: ("1D: ≈ ₹4.76 lands on 'four'; the flat span underlined on 'seventeen'", "≈ ₹4.76 · RBI FISCAL-YEAR AVERAGES · ₹4.76–4.79 · SEP 1949 TO JUN 1966 · ≈ 16.7 YEARS · COMPUTED"),
 18: ("1E: MON 6 JUN 1966 on 'sixth'; the row steps 4.76 -> 7.50 coins on 'seven'", "MON 6 JUN 1966 · RUPEES FOR $1 · WAS ₹4.76 · ₹7.50 · BEFORE: OFFICIAL RATE 1960–65 · WORLD BANK (IMF) · CALENDAR-YEAR AVERAGE · AFTER: FROM 6 JUN 1966 · RBI CHRONOLOGY"),
 19: ("1E: +57.5% lands on 'fifty-seven'", "+57.5% · RUPEES NEEDED PER DOLLAR"),
 20: ("1E: the brass bar (what ₹100 fetched) shortens $21.00 -> $13.33; −36.5% on 'thirty-six'", "WHAT ₹100 FETCHED, IN DOLLARS · COMPUTED · $21.00 · $13.33 · −36.5% · DOLLAR VALUE OF ONE RUPEE · THE RBI'S MEASURE · ONE EVENT, TWO MEASURES"),
 21: ("1F: FROM 25 SEP 1975 on 'seventy-five'; the thread ties the rows to a cane basket; 1975-1985 rows fill", "FROM 25 SEP 1975 · TIED TO A BASKET · 1975 · ₹8.38 · 1980 · ₹7.86 · 1985 · ₹12.37 · WORLD BANK (IMF) · CALENDAR-YEAR AVERAGES · SET BY THE RBI · ±5% BAND · TO 1992"),
 22: ("1F: the 1990 row fills to 17.50 coins on 'seventeen'", "1990 · ₹17.50"),
 23: ("1F: the thread pulls taut and trembles on 'pressure'", "(the thread)"),
 24: ("1F: the thread SNAPS on 'broke'; 1991 lands; NEXT: II · 1991; the arrow out RIGHT; the turn to U1 / J2",
      "1991 · NEXT: II · 1991 · (U1) CLOSED I · THE FIXED YEARS / ₹3.32 → ₹4.76 → ₹7.50 → ₹17.50 / SET BY OFFICIALS, NOT PRICES"),
}
PLAN = {
 25: "2A PLAN: 1990, the Gulf War: an oil drum / tanker token beside a 1990 coin row (₹17.50, World Bank); the oil-price note in the Economic Survey's words",
 26: "2A PLAN: foreign currency $3.1 BILLION · AUG 1990 (RBI) as brass tokens (ONE TOKEN = $1 BILLION): 3.1 tokens",
 27: "2B PLAN: MAY 1991 · 20 TONNES · LEASED TO SBI TO SELL ABROAD (Economic Survey): the first gold crate leaves (P02 gold bars, illustrative)",
 28: "2B PLAN: a RECREATION card: 'A default on payments ... had become a serious possibility' (Economic Survey 1991-92, its exact words)",
 29: "2C PLAN: 1 & 3 JULY 1991: the 1990 row steps in two steps (New York rates 21.13 -> 23.09 -> 26.28, settled 25.86 on 8 Jul): ABOUT 18% (RBI, Economic Survey)",
 30: "2C PLAN: the RBI's reason: 'in line with the inflation differential with major trading partners' (RBI, 28 Jan 2004) on a RECREATION card: plants force 1",
 31: "2D PLAN: 12 JUL 1991 · $975 MILLION (RBI): the 3.1 tokens drain to 0.975 of one token; the same measure as 2026 (foreign currency assets)",
 32: "2D PLAN: JULY 1991 · 47 TONNES · RBI TO THE BANK OF ENGLAND: the second crate (a schematic route Mumbai -> London, ILLUSTRATION, not a map)",
 33: "2E PLAN: a RECREATION of the budget speech line (24 Jul 1991): 'would suffice to finance imports for a mere fortnight'; 1B's two week slips return",
 34: "2E PLAN: ≈ $600 MILLION RAISED; THE PLEDGED GOLD BROUGHT BACK (Economic Survey 1991-92): the crate returns",
 35: "2F PLAN: MARCH 1992 · LERMS: 10 slots, 6 at market rates (peacock), 4 at the official rate (RBI, 28 Jan 2004)",
 36: "2F PLAN: 1 MAR 1993 · ONE RATE · SET BY THE MARKET (New York: 30.27 on 26 Feb -> 33.50 on 1 Mar); ≈ ₹31.37 MAR 1993 TO AUG 1995 (RBI) on screen; the cut thread from 1F lies loose: the market now",
 37: "2F PLAN: NEXT: III · THE THREE FORCES; the arrow out LEFT",
 38: "3A PLAN: QUESTION A's NEW ledger is untied (stage 2 answers loop A); THREE FORCES heading (P04 vegetable market for prices)",
 39: "3A PLAN: two price jars / stacks 1993 = 1: India ×7.5, US ×2.2 (World Bank CPI; BLS CPI-U via FRED; COMPUTED)",
 40: "3B PLAN: the gap line: ≈ 3.9% A YEAR · COMPUTED",
 41: "3B PLAN: two lines from 1993 = 100 on one chart: the price gap (337 by 2025) and rupees per dollar (279): CLOSE, NOT EXACT · 3.3% vs 3.9% A YEAR · COMPUTED; the 1960 honesty check on screen (4.6% vs 3.3%: the fixed years)",
 42: "3B PLAN: each rupee buys less: a small coin-and-basket picture (illustration)",
 43: "3C PLAN: money flows: P03 the Federal Reserve; US RATES · FEAR",
 44: "3C PLAN: 22 MAY 2013 · THE FED SIGNALS A TAPER (RBI); FII OUTFLOW OVER $13.4 BILLION (RBI) as tokens leaving",
 45: "3C PLAN: the coin row 55.52 -> 68.36 (RBI reference rate, 22 May -> 28 Aug 2013) · 98 DAYS",
 46: "3D PLAN: the current account: a brass balance or two stacks of tokens on one axis (ONE TOKEN = $1 BILLION)",
 47: "3D PLAN: OUT: petroleum $173.9 bn (RBI BoP) + gold $72.0 bn (commerce ministry via PTI) = 245.9 tokens · FY2025-26",
 48: "3D PLAN: IN: services $421.3 bn, of which software $221.4 bn (RBI survey)",
 49: "3D PLAN: remittances $150.7 bn (World Bank, calendar 2025; ranking COMPUTED): a separate stack, not added to the RBI bars; India 2.3× Mexico",
 50: "3D PLAN: DEFICIT $25.2 BILLION · 0.6% OF GDP · FY2025-26 (RBI)",
 51: "3E PLAN: the payoff of loop A: PRICES = THE TREND · OIL AND FLOWS = THE SWINGS (stage 2 re-words if rule 5 bites); NEXT: IV",
 52: "4A PLAN: 2026: Indian crude basket $114.5 (Apr), the RBI's words (5 Jun 2026); P01 the RBI building",
 53: "4A PLAN: the coin row to 96.84: WEAKEST REFERENCE RATE OF 2026 (TO 23 DEC): ₹96.84 · 20 MAY · FBIL (never 'record')",
 54: "4A PLAN: the broad dollar index 119.61 (2 Jan) vs 119.16 (20 May 2026) (FRED): no stronger",
 55: "4A PLAN: India's own slide: oil bill + FPI outflow FY2025-26 $16.4 bn (RBI) on screen",
 56: "4B PLAN: the reserves as a brass strongbox of tokens: $700.9 BILLION · AS ON 18 DEC 2026 · RBI (FCA $584.6 bn + gold $93.3 bn + SDR + IMF)",
 57: "4B PLAN: sells / buys: tokens leave and return (illustration)",
 58: "4B PLAN: QUESTION B's NEW ledger untied: a RECREATION card 'We do not target any specific level or band' (RBI, 5 Jun 2026)",
 59: "4B PLAN: '... curb excessive volatility and prevent disorderly market movements' (same statement)",
 60: "4C PLAN: 2026 reserves on one axis from 0: 728.5 (27 Feb) -> 666.9 (26 Jun) (RBI WSS); two bands: FCA and gold",
 61: "4C PLAN: of the $61.6 bn fall, $29.1 bn GOLD (PRICE) and $32.1 bn FOREIGN CURRENCY (COMPUTED): nearly half",
 62: "4C PLAN: THE RBI USED PART OF ITS RESERVES (never an amount: not read in an RBI source)",
 63: "4D PLAN: 8 JUN 2026 · SWAP WINDOW · NRI DOLLAR DEPOSITS · 3-5 YEARS (RBI circular): sell to the RBI now, buy back at the same rate (a two-leg arrow)",
 64: "4D PLAN: NET NRI DEPOSITS $122.8 BILLION · JUL-SEP 2026 (RBI BoP)",
 65: "4D PLAN: reserves $785.7 bn on 4 SEP 2026 (RBI WSS): the year's high",
 66: "4E PLAN: managed float: THE MARKET SETS THE LEVEL · THE RBI SLOWS THE SPEED; the 2013 swap ($34 bn, RBI) as a dated footnote",
 67: "4F PLAN: NEXT: V · WHO WINS, WHO LOSES",
 68: "5A PLAN: one coin added to the rate (₹1) and a year's dollar flows",
 69: "5A PLAN: software $221.4 bn -> ≈ ₹22,140 CRORE MORE · ON PAPER · COMPUTED (USD-invoiced, RBI)",
 70: "5A PLAN: remittances $150.7 bn (2025) -> ≈ ₹15,071 CRORE · ON PAPER · COMPUTED",
 71: "5B PLAN: petroleum imports $173.9 bn -> ≈ ₹17,390 CRORE MORE · ON PAPER · COMPUTED",
 72: "5B PLAN: CONTRACTS, HEDGES, PRICES AND VOLUMES MOVE: no company named",
 73: "5C PLAN: MAY 2026 · PETROL +7.4% · DIESEL +8.4% (RBI)",
 74: "5C PLAN: a $50,000 year abroad (ILLUSTRATION): ₹39.33 LAKH at 2022's FBIL average (P05 baggage claim)",
 75: "5C PLAN: ₹46.45 LAKH at 23 DEC 2026 (FBIL) · +18% · COMPUTED",
 76: "5D PLAN: the real exchange rate (RBI, 40 currencies, 2015-16 = 100)",
 77: "5D PLAN: FY2024-25 NEER 91.03 (9% WEAKER) · RBI BULLETIN 23 OCT 2026",
 78: "5D PLAN: REER 105.41 (5% STRONGER AFTER INFLATION)",
 79: "5D PLAN: the nominal fall did not cover the inflation gap (COMPUTED)",
 80: "5E PLAN: QUESTION C's NEW ledger untied: WEAKER ≠ WORSE; speed is another matter; NEXT: VI",
 81: "6A PLAN: fast falls: 2013 (98 days) and 2026 side by side, dated",
 82: "6A PLAN: 'can be absorbers or amplifiers of macroeconomic shocks' (RBI, 4 Dec 2026) on a RECREATION card",
 83: "6B PLAN: FOUR HABITS · NO FORECASTS",
 84: "6B PLAN: habit 1: plan in rupees, keep a cushion",
 85: "6B PLAN: 2013: $50,000 = ₹27.76 LAKH (22 May) -> ₹34.18 LAKH (28 Aug) · 98 DAYS (RBI reference rate; COMPUTED)",
 86: "6C PLAN: habit 2: a new low is a headline, not a signal",
 87: "6C PLAN: WEAKEST REFERENCE RATE OF 2026 (TO 23 DEC): ₹96.84 · 20 MAY · FBIL -> ₹92.91 · 23 DEC 2026 · FBIL",
 88: "6D PLAN: habit 3: watch the drivers (the inflation gap, oil, US rates)",
 89: "6D PLAN: INDIA CPI 6.17% · NOV 2026 · MOSPI (PROVISIONAL) vs US CPI-U ≈ 3.7% · NOV 2026 (COMPUTED from BLS via FRED)",
 90: "6D PLAN: AS OF DECEMBER 2026: FED 4.00-4.25% · RBI REPO 6.00%",
 91: "6E PLAN: habit 4: the RBI smooths; no promised level (its own words, 5 Jun 2026)",
 92: "6F PLAN: the three ledgers, all open: A answered",
 93: "6F PLAN: B answered",
 94: "6F PLAN: C answered",
 95: "6F PLAN: FOR EDUCATION ONLY · NOT FINANCIAL ADVICE · NOT A FORECAST; the turn onto U6 and the lift-off",
 96: "FINALE PLAN: back at 1A's scale: the 28× rows (₹3.32 -> ₹92.91), 79 YEARS",
 97: "FINALE PLAN: the inflation-gap line drawn over the market years (1993-2025: the PPP path ≈ ₹105 vs ₹87.16 actual, COMPUTED): MOSTLY PRICES; the room in the left 54 %",
}
NOTES = [
 "No new research: every fact, figure, date and quote comes from pipeline/specs/L039_rupee_vs_dollar_research.py and _sources.md (built 31 Dec 2026). facts.py copies its MODEL BLOCK verbatim and computes every on-screen and spoken number with asserts.",
 "CARE (research file): no politics ('the government', 'the RBI', with dates; no minister, party or PM); no forecasts or advice; every 'today' figure dated; rate source types named and never mixed on one label; 'fall' one way per sentence; inflation gap honest (COMPUTED); weaker is not worse but costs shown; 1991 as the documents word it; reserves honestly; causes only where sourced (1991, 2013, 2026); winners/losers arithmetic on paper; coins not notes.",
 "THE 2026 LOW: ₹96.8441 on 20 May 2026 is FBIL's weakest REFERENCE rate of 2026 up to 23 Dec (not the all-time intraday record): voice 'about ninety-seven rupees at its weakest, in May 2026' (lines 53, 87); screen F.LOW_2026_LABEL.",
 "Lines 1-3: RBI FAQ 'Exchange Rate - 1945-1971' (15 Sep 2016): 1947-48 average Rs 331.75 per 100 US$ = Rs 3.3175 (1946-47: 3.3197) -> 'about three rupees thirty-two paise'; FBIL USD/INR reference rate Wed 23 Dec 2026 92.9061 (FBIL API, read 31 Dec 2026); 92.9061 / 3.3175 = 28.0 (COMPUTED).",
 "Lines 7-10: New York rate 8 Jul 1991 25.86 (Fed H.10 via FRED) -> 'about twenty-six'; 'would suffice to finance imports for a mere fortnight' (budget speech, 24 Jul 1991); 'barely enough for two weeks of imports' (budget speech, 29 Feb 1992); gold sent abroad May and July 1991 (Economic Survey 1991-92); 'import cover of around 10 months' and reserves US$ 699.4 bn on 27 Nov 2026 (RBI Governor's statement, 4 Dec 2026); reserves US$ 700,869 mn as on 18 Dec 2026 (RBI WSS, 25 Dec 2026); FBIL Nov 2026 average 93.65, 23 Dec 92.91 -> 'about ninety-three'. 10 months = 43.3 weeks (COMPUTED, 52/12 a month).",
 "Lines 15-17: 'pegged to the pound sterling' (RBI Report on Currency and Finance 2002-03, 28 Jan 2004); 19 Sep 1949 'Rupee devalued by 30.5% ... consequent to the devaluation by other sterling area countries' (RBI chronology); RBI fiscal-year averages 1950-51 to 1963-64: 4.76-4.79; official rate 1960-65 4.7619 (World Bank/IMF); 19 Sep 1949 -> 6 Jun 1966 = 16.7 years (COMPUTED).",
 "Lines 18-20: 6 Jun 1966 'Rupee devalued by 36.5% ... US Dollar ... earlier ... Rs 4.75 now rose to Rs 7.50' (RBI chronology); 7.50 / 4.7619 - 1 = +57.5% rupees per dollar; 1 - 4.7619 / 7.50 = 36.5% (COMPUTED; matches RBI); ₹100 fetched $21.00 -> $13.33 (COMPUTED from the same two rates).",
 "Lines 21-24: 25 Sep 1975 rupee linked to a basket of currencies; 1975-1992 set by the RBI within +/-5% (RBI chronology; RBI 28 Jan 2004); World Bank (IMF) calendar averages 1975 8.3759, 1980 7.8629, 1985 12.3687, 1990 17.5035.",
 "Lines 25-37 (ch II): Gulf War oil prices (Economic Survey 1991-92); FCA $3.1 bn Aug 1990 -> $975 mn 12 Jul 1991 (RBI 2004); 20 t leased to SBI to sell abroad (May 1991) and 47 t shipped by the RBI to the Bank of England (July), about $600 million, the pledged gold brought back (Economic Survey 1991-92); 'a default ... had become a serious possibility in June 1991' (same); 1 and 3 Jul 1991 about 18% (RBI chronology; Economic Survey); 'in line with the inflation differential with major trading partners' (RBI 2004); LERMS March 1992, 60% at market rates; unified 1 Mar 1993 (RBI 2004; Economic Survey 1993-94).",
 "Lines 38-51 (ch III): India CPI (World Bank, 2010=100) 1993 31.06 -> 2025 233.06 (x7.5); US CPI-U (BLS via FRED) 144.458 -> 321.943 (x2.2); gap 3.9% a year vs rupee 3.3% a year on FRED annual rates (COMPUTED; same 3.3% on World Bank rates); 22 May 2013 taper signal, FII outflows over $13.4 bn (RBI, 28 Jan 2014); RBI reference rates 55.5220 (22 May 2013) and 68.3611 (28 Aug 2013), 98 days; FY2025-26 POL imports $173.9 bn, services exports $421.3 bn, CAD $25.2 bn = 0.6% of GDP (RBI BoP, 8 Jun 2026); gold imports $71.98 bn (commerce ministry via PTI, 17 Apr 2026); software services exports $221.4 bn (RBI survey, 18 Sep 2026); remittances 2025 $150.71 bn, the largest (World Bank WDI; ranking COMPUTED).",
 "Lines 52-67 (ch IV): 'sharply escalating energy prices' and 'geopolitical impasse in West Asia' (RBI, 5 Jun 2026); 20 May 2026 96.8441 (FBIL); broad dollar index 119.61 (2 Jan) vs 119.16 (20 May 2026) (FRED); FPI net outflow $16.4 bn FY2025-26 (RBI); 'We do not target any specific level or band' and 'we will curb excessive volatility' (RBI, 5 Jun 2026); reserves 728,494 (27 Feb) -> 666,933 (26 Jun 2026): -61.6 bn, gold -29.1 bn, FCA -32.1 bn (RBI WSS; COMPUTED); swap facility for fresh 3-5 year FCNR(B) deposits, 8 Jun 2026 (RBI circular); NRI deposits net $122.8 bn Jul-Sep 2026 (RBI BoP, 1 Dec 2026); reserves 785,706 on 4 Sep 2026 (RBI WSS).",
 "Lines 68-80 (ch V): per Rs 1 on the rate: 221.4 bn x Rs 1 = Rs 22,140 crore (software), 150.71 bn = Rs 15,071 crore (remittances, 2025), 173.9 bn = Rs 17,390 crore (petroleum imports) - arithmetic on paper (COMPUTED); petrol +7.4%, diesel +8.4% in May 2026 (RBI, 5 Jun 2026); $50,000 (ILLUSTRATION) x 78.6531 (FBIL 2022 average) = Rs 39.33 lakh, x 92.9061 (23 Dec 2026) = Rs 46.45 lakh; RBI 40-currency NEER 91.03 / REER 105.41 in 2024-25 (2015-16 = 100; RBI Bulletin, 23 Oct 2026).",
 "Lines 81-97 (ch VI, finale): 'Exchange rate adjustments can be absorbers or amplifiers of macroeconomic shocks' (RBI, 4 Dec 2026); 2013: $50,000 x 55.522 = Rs 27.76 lakh, x 68.3611 = Rs 34.18 lakh, 98 days (COMPUTED); India CPI 6.17% Nov 2026 (MoSPI, 14 Dec 2026, provisional); US CPI-U Nov 2026 / Nov 2025 = +3.7% (COMPUTED from FRED); Fed target 4.00-4.25% from 10 Dec 2026 (Federal Reserve); RBI repo 6.00% (4 Dec 2026); 1947-48 -> 23 Dec 2026 = 79 years (COMPUTED).",
 "Chronology (make_beats reads any 4-digit year in `text`): take 1 is the hook (exempt); after it, years only move forward (FY2025-26 / FY2024-25 are written so; back-references use 'the taper tantrum', 'four years earlier'). Years shown only on screen are free.",
 "Pronunciation test (name_test39.py; small.en + medium.en, beam 5): 'paise' heard 'pays' -> spoken 'pie-say' (heard 'paise' by both); 'FBIL' heard 'FBI-L' -> never voiced ('the official benchmark rate'); rupee, rupees, devaluation, sterling, sterling-area, RBI, remittances, taper, tapering, lakh, crore, fortnight, NRI dollar deposits, real exchange rate, Bank of England, State Bank of India, absorbers or amplifiers, GDP heard right.",
]


def main():
    doc = json.loads(P.read_text())
    ref = json.loads(REF.read_text())
    a = [(l["id"], l["text"], l["spoken"], l["gap_after"]) for t in doc["takes"] for l in t["lines"]]
    b = [(l["id"], l["text"], l["spoken"], l["gap_after"]) for t in ref["takes"] for l in t["lines"]]
    assert a == b, "the voiced fields changed: the voice is frozen"
    for t in doc["takes"]:
        for l in t["lines"]:
            i = l["id"]
            if i in H:
                l["hero"], l["typed"] = H[i]
            else:
                l["hero"], l["typed"] = PLAN[i], "PLAN"
    doc["fact_notes"] = NOTES
    P.write_text(json.dumps(doc, indent=1, ensure_ascii=False))
    print("hero / typed set for", len(a), "lines;", len(NOTES), "fact notes")


if __name__ == "__main__":
    main()
