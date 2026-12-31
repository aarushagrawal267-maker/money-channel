"""Stage 2: hero / typed of lines 25-51 (chapters II-III) of films/L039_rupee_vs_dollar/script.json, as chapters/ch02.py and
ch03.py build them (stage 1's PLAN notes replaced). Asserts id / text / spoken / gap_after of ALL lines unchanged against the
voiced copy (scratchpad/L039/script_voiced.json, or tools/long_film/L039/script_voiced.json). Lines outside 25-51 are not
touched. Quotes on typed RECREATION sheets are described, not copied (make_beats flags a typed phrase that is also spoken).
Then run: python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L039_rupee_vs_dollar"""
import json, pathlib, sys
P = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L039_rupee_vs_dollar") / "script.json"
V = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L039/script_voiced.json")
if not V.exists():
    V = pathlib.Path(__file__).resolve().parent / "script_voiced.json"
H = {
 25: ("2A: the Economic Survey's words on the Gulf War and oil typed on a RECREATION sheet (marked on 'oil'); a steel oil drum glints on 'oil'; UP SHARPLY on 'sharply'",
      "1990 · GULF WAR · ONE BRASS TOKEN = $1 BILLION · ECONOMIC SURVEY 1991-92 / THE PAYMENTS CRISIS · [its words on the Gulf War and oil prices] · RECREATION · OIL PRICES / UP SHARPLY"),
 26: ("2A: 3.1 brass tokens drop onto the cotton on 'three' ($3.1 BILLION, Aug 1990, RBI); DRAINING on 'drain'",
      "FOREIGN CURRENCY ASSETS · $3.1 BILLION · AUG 1990 · RBI · DRAINING"),
 27: ("2B: a crate of generic gold glints on 'gold' and slides off the gaddi on 'abroad' (20 TONNES on 'twenty'; no buyer named); P02 gold bars, illustrative",
      "MAY 1991 · 20 TONNES · LEASED TO SBI / FOR SALE ABROAD · OPTION TO REPURCHASE IN 6 MONTHS · ECONOMIC SURVEY 1991-92 · GONE ABROAD · GOLD BARS (ILLUSTRATIVE) / PHOTO: BRIAN GIESEN / CC BY 2.0"),
 28: ("2B: the Economic Survey's words on a default typed on a RECREATION sheet, marked on 'default' and 'serious'",
      "ECONOMIC SURVEY 1991-92 / THE PAYMENTS CRISIS · [its words: a default had become a serious possibility in June 1991] · RECREATION"),
 29: ("2C: 1F's ladder continues (1990 pale); the 1991 row (28 Jun ₹21.13, New York) steps on 'first' (1 Jul ₹23.09) and 'third' (3 Jul ₹26.28); ≈ 18% on 'eighteen'",
      "1 & 3 JULY 1991 · ONE COIN = ₹1 · ₹0 … ₹30 · 1990 AVERAGE / ₹17.50 / WORLD BANK (IMF) · 28 JUN / ₹21.13 · 1 JUL / ₹23.09 · 3 JUL / ₹26.28 · RUPEES FOR $1 IN 1991 / NEW YORK RATE / FED H.10 · ≈ 18% · OFF THE RUPEE'S / DOLLAR VALUE · RBI CHRONOLOGY · ECONOMIC SURVEY 1991-92 · NEW YORK: 28 JUN TO 8 JUL / = 18.3% / COMPUTED"),
 30: ("2C: the RBI's reason typed on a RECREATION sheet on 'reason', marked on 'inflation'; FORCE 1 · PRICES lights",
      "RBI · REPORT ON CURRENCY AND FINANCE · 28 JAN 2004 · [its words: in line with the inflation differential with major trading partners] · RECREATION · FORCE 1 / PRICES / SEE III"),
 31: ("2D: arrives pushed in on 1990's 3.1 tokens; on 'seventy-five' they drain to 0.975 of one token ($975 MILLION); the camera pulls back as 584.6 tokens pour in beside it: ≈ 600×",
      "12 JUL 1991 · AUG 1990: $3.1 BILLION · $975 MILLION · FOREIGN CURRENCY ASSETS / RBI · −69% / COMPUTED · $584.6 BILLION · 18 DEC 2026 / SAME MEASURE / RBI · ≈ 600× · COMPUTED · ONE BRASS TOKEN = $1 BILLION"),
 32: ("2D: the second crate (47 TONNES on 'forty-seven') rides a dashed route off the station on 'England' (a schematic illustration)",
      "47 TONNES · SHIPPED BY THE RBI · JULY 1991 · ECONOMIC SURVEY 1991-92 · TO LONDON · ROUTE: ILLUSTRATION / NOT A MAP"),
 33: ("2E: the budget speech's words typed on a RECREATION sheet on 'told' (no speaker named), the fortnight marked; 1B's two week slips light on 'fortnight'",
      "24 JUL 1991 · BUDGET SPEECH / 24 JUL 1991 · THE GOVERNMENT / IN PARLIAMENT · [its words on the reserves and import cover] · RECREATION · ≈ 2 WEEKS · ONE SQUARE = ONE WEEK OF IMPORTS"),
 34: ("2E: ≈ $600 MILLION on 'six'; the pledged crate slides back into its dashed spot on 'back', ringed; the 20 t spot stays empty",
      "MAY / 20 T · LEASED FOR SALE · JULY / 47 T · PLEDGED · ≈ $600 MILLION · RAISED BY THE GOLD / MAY AND JULY · ECONOMIC SURVEY 1991-92 · PLEDGED 47 T / BROUGHT BACK · BY FEB 1992"),
 35: ("2F: ten dockets split on 'sixty': 6 with a peacock band (60%), 4 with a brass band (40%)",
      "MARCH 1992 · LERMS · 60% · AT MARKET RATES · 40% · AT THE OFFICIAL RATE · ONE SLIP = 10% OF EXCHANGE EARNINGS · RBI / 28 JAN 2004"),
 36: ("2F: 1F's snapped thread lies loose by a cut weight; the 1993 row fills on 'first' (26 Feb ₹30.27, New York) and steps to ₹33.50 on 'one'; UNIFIED on 'market'",
      "1 MAR 1993 · ONE RATE · NO PEG / NO BAND · ₹0 … ₹35 · 26 FEB 1993 / ₹30.27 · 1 MAR 1993 / ₹33.50 · RUPEES FOR $1 / NEW YORK RATE / FED H.10 · UNIFIED · MARKET-DETERMINED / RBI · MAR 1993 TO AUG 1995: ≈ ₹31.37 / RBI"),
 37: ("2F: a dashed climbing arrow and '?' on 'climbing'; NEXT and the peacock arrow out LEFT; then the turn: U2, down the sheesham to J3",
      "? · NEXT: III / THE THREE FORCES · (U2) CLOSED II / 1991 · ≈ 2 WEEKS OF IMPORTS / GOLD ABROAD · FROM 1 MAR 1993: THE MARKET"),
 38: ("3A: arrives pushed in on a NEW ledger A (1C's stay tied): untied on 'move', opened, the answer in pencil, '1 · prices' on 'prices', ringed; the pull-back",
      "A · [in pencil: the long climb / 1 prices / 2 money flows / 3 the current account] · QUESTION A / WHY THE LONG CLIMB? / ANSWER: THREE FORCES · FIRST FORCE: PRICES"),
 39: ("3A: ONE BASKET = PRICES IN 1993: India's row fills to 7.5 baskets on 'seven' (×7.5), the US row to 2.2 on 'two' (×2.2); P04 an Indian market",
      "ONE BASKET = PRICES IN 1993 · INDIA · ×7.5 · US · ×2.2 · CONSUMER PRICES / 1993 TO 2025 / COMPUTED · INDIA CPI: WORLD BANK (IMF) · US CPI-U: BLS VIA FRED (2025: 11 MONTHS) · AN INDIAN MARKET / PHOTO: SHANKAR S. / CC BY 2.0"),
 40: ("3B: the price-gap thread is pinned 1993 -> 2025 (1993 = 100, to 337) on 'gap'; ≈ 3.9% A YEAR on 'three'",
      "PRICE GAP VS RATE / 1993 = 100 · 0 / 100 / 200 / 300 · 1993 / 2000 / 2025 · 337 · ≈ 3.9% A YEAR · PRICE GAP (INDIA ÷ US) / COMPUTED · DOTS: THE YEARS WITH DATA FOR BOTH · RATES: NEW YORK (FED H.10), YEAR AVERAGES"),
 41: ("3B: the rupee thread (to 279) on 'dollar'; ≈ 3.3% A YEAR on 'three'; CLOSE, BUT NOT THE SAME on 'close'; the 1960 honesty check lights",
      "279 · ≈ 3.3% A YEAR · RUPEES PER $1 / COMPUTED · CLOSE, BUT NOT THE SAME · THE RUPEE FELL A LITTLE LESS · HONESTY CHECK: FROM 1960 / RUPEE 4.6% A YEAR / GAP 3.3% / FIXED YEARS HELD IT UP / THEN TWO DEVALUATIONS / COMPUTED"),
 42: ("3B: what ₹1 buys in India: a full basket in 1993, a sliver (≈ 0.13) in 2025, lit on 'buys'",
      "WHAT ₹1 BUYS IN INDIA / COMPUTED · 1993 · 2025: ≈ 0.13"),
 43: ("3C: SECOND FORCE on 'Second'; P03 the Fed; US RATES UP / OR FEAR on 'rates' / 'fear'",
      "SECOND FORCE: MONEY FLOWS · THE FED, WASHINGTON / PHOTO: PEDRIK / CC BY 2.0 · US RATES UP · OR FEAR · INDIA · ONE BRASS TOKEN = $1 BILLION"),
 44: ("3C: WED 22 MAY 2013 on 'twenty-second', the taper signal (RBI) on 'hinted'; on 'rushed' 13.4 tokens fly out of the India tray to beside the Fed",
      "WED 22 MAY 2013 · CAUSE, PER THE RBI: / THE FED'S TAPER SIGNAL / RBI · 28 JAN 2014 · OVER $13.4 BILLION OUT · FII NET OUTFLOWS / 22 MAY TO 3 SEP 2013 / RBI"),
 45: ("3C: 98 DAYS on 'ninety-eight'; the 2013 row fills to 55.52 coins on 'fifty-five' and steps to 68.36 on 'sixty-eight'",
      "₹0 … ₹70 · 98 DAYS · 22 MAY / ₹55.52 · ₹68.36 · 28 AUG 2013 · RBI REFERENCE RATE / ONE COIN = ₹1"),
 46: ("3D: THIRD FORCE on 'Third'; two equal dashed trays, EARNED and PAID OUT light on 'earned' / 'spent'",
      "THIRD FORCE: CURRENT ACCOUNT · FY2025-26 (APR 2025 TO MAR 2026) · ONE BRASS TOKEN = $1 BILLION · PAID / OUT · EARNED"),
 47: ("3D: PAID OUT fills with petroleum tokens on 'seventy-four', gold tokens on 'seventy-two'; = $245.9 BN (COMPUTED)",
      "PETROLEUM $173.9 BN / RBI / 8 JUN 2026 · GOLD $72.0 BN / COMMERCE MINISTRY DATA VIA PTI · = $245.9 BN · COMPUTED"),
 48: ("3D: EARNED fills with services tokens on 'twenty-one' ($421.3 BN); a peacock bracket over the software part on 'software'",
      "$421.3 BN · SERVICES / RBI · OF WHICH SOFTWARE $221.4 BN / RBI SURVEY"),
 49: ("3E: remittances as a SEPARATE stack in a dashed tray, same tokens, on 'fifty-one' ($150.7 BN, World Bank, calendar 2025)",
      "SENT HOME, AND THE BALANCE · SENT / HOME · $150.7 BN · PERSONAL REMITTANCES / WORLD BANK / CALENDAR 2025 · MOST OF ANY COUNTRY / 2.3× MEXICO / COMPUTED · A SEPARATE STACK: NOT ADDED TO THE RBI'S FY FIGURES"),
 50: ("3E: 25.2 tokens drop on 'twenty-five', ringed ($25.2 BN); = 0.6% OF GDP on 'zero'",
      "DEFICIT · $25.2 BN · = 0.6% OF GDP · CURRENT-ACCOUNT DEFICIT / FY2025-26 / RBI · ALL GOODS, SERVICES, INCOME AND TRANSFERS"),
 51: ("3F: PRICES = THE TREND (a dashed peacock line on 'prices'); OIL · MONEY FLOWS = THE SWINGS (a dark thread winding round it on 'Oil'); NEXT and the arrow out RIGHT; then the turn: U3, down to J4",
      "QUESTION A, ANSWERED · ILLUSTRATION · NOT DATA · PRICES / = THE TREND · OIL · MONEY FLOWS / = THE SWINGS · NEXT: IV / WHAT THE RBI DOES · (U3) CLOSED III / THE THREE FORCES · PRICES · MONEY FLOWS · CURRENT ACCOUNT · PRICES SET THE TREND"),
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
assert n == len(H) == 27 and len(rl) == 97
json.dump(doc, open(P, "w"), indent=1, ensure_ascii=False)
print("hero / typed written for lines 25-51:", n)
