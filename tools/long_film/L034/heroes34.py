"""Sets hero / typed of every line of films/L034_buy_a_stock/script.json (lines 1-25 = what chapter 1 builds; 26-106 =
stage 1's PLAN, marked "PLAN": later stages refine them with their own heroes tool). Asserts id / text / spoken /
gap_after of every line unchanged against scratchpad/L034/script_voiced.json (the voice was built from it)."""
import json, pathlib
P = pathlib.Path("/home/user/money-channel/films/L034_buy_a_stock/script.json")
FROZEN = json.load(open("/tmp/claude-0/s/304593061043/scratchpad/L034/script_voiced.json"))
H = {
 1: ("FRAME 0 (1A tray, true scale): 2000 · SETTLEMENT, ABOUT 7–14 DAYS over 7 steel tiers + 7 pale dashed ones (ONE TIER = ONE DAY), all on screen at t = 0; the scale's 7 and 14 light on their words",
     "2000 · SETTLEMENT · ABOUT 7–14 DAYS · 7 · 14 · CALENDAR DAYS · ACCOUNT-PERIOD · SETTLEMENT · NSE REVIEW · 2000 · ONE TIER = ONE DAY"),
 2: ("1A: TODAY, the single tier lights orange on 'Today', T+1 (orange), ONE BUSINESS DAY; PAID OUT TO YOUR DEMAT BY 3:30 PM lights on 'three thirty'; MON (YOU BUY) -> TUE (BY 3:30 PM)",
     "TODAY · T+1 · ONE BUSINESS DAY · PAID OUT TO YOUR DEMAT BY 3:30 PM · NSE CLEARING · DIRECT TO CLIENTS SINCE 11 NOV 2024 · MON · YOU BUY · TUE · BY 3:30 PM · IF NEITHER IS A HOLIDAY"),
 3: ("1B: a GENERIC phone with an order ticket (BUY ₹10,000); a tap ripples on its orange BUY button on 'tap'",
     "BUY · ₹10,000 · LIMIT · MARKET · A GENERIC APP · NO REAL BROKER"),
 4: ("1B: ONE TRADE · FOUR HANDS: four numbered cards laid out pale on 'four'", "ONE TRADE · FOUR HANDS"),
 5: ("1B: the cards light one by one on their words, linked by orange arrows: BROKER (YOUR APP), EXCHANGE (NSE), CLEARING CORPORATION (NSE CLEARING), DEPOSITORY (NSDL / CDSL)",
     "BROKER · YOUR APP · EXCHANGE · NSE · CLEARING CORPORATION · NSE CLEARING · DEPOSITORY · NSDL / CDSL"),
 6: ("1B: ONE ORDER · ₹10,000 · BUY lights; THE ORDER (a steel tiffin carrier coded BUY) lands on the tray's dock on 'order'",
     "ONE ORDER · ₹10,000 · BUY · FOLLOWED TO THE END · BUY (the carrier's code)"),
 7: ("1C: OPEN QUESTION A lights on 'holding': THE APP SHOWS IT. / DOES THE APP HOLD IT? / ANSWERED AT STOP IV",
     "A · THE APP SHOWS IT. · DOES THE APP HOLD IT? · ANSWERED AT STOP IV"),
 8: ("1C: OPEN QUESTION B lights on 'thirty-eight': ZERO BROKERAGE, YET ≈ ₹38", "B · ZERO BROKERAGE · YET ≈ ₹38 · ANSWERED AT STOP V"),
 9: ("1C: question B's second line holds: OVER HALF IS A SINGLE TAX", "OVER HALF IS A SINGLE TAX"),
 10: ("1C: OPEN QUESTION C lights on 'undisclosed': 2019 · SEBI ORDER: A BROKER MOVED / CLIENTS' SHARES. WHAT STOPS IT NOW?",
      "C · 2019 · SEBI ORDER: A BROKER MOVED · CLIENTS' SHARES. WHAT STOPS IT NOW? · ANSWERED AT STOP VI"),
 11: ("1C: the three questions held", "(as above)"),
 12: ("1C: THE ROUTE · SIX STOPS: the stop cards I-VI light on their words; rings A, B, C appear beside IV, V, VI",
      "THE ROUTE · SIX STOPS · I TAP · II BOOK · III MIDDLE · IV VAULT · V BILL · VI GUARD RAILS · A · B · C"),
 13: ("1D: a steel clock at 8:55 (the minute hand turns orange on 'nine'), MONDAY, BEFORE 9:00 AM", "MONDAY · BEFORE 9:00 AM"),
 14: ("1D: the generic app again (₹10,000)", "BUY · ₹10,000 · A GENERIC APP · NO REAL BROKER"),
 15: ("1D: YOUR STOCKBROKER · SEBI-REGISTERED FIRM lights on 'stockbroker'", "YOUR STOCKBROKER · SEBI-REGISTERED FIRM"),
 16: ("1D: 1 SHARE · MARKET LOT IN DEMAT lights on 'one'", "1 SHARE · MARKET LOT IN DEMAT · NSE TRADING SYSTEM PAGE"),
 17: ("1E: LIMIT · YOU NAME THE PRICE lights on 'limit'", "LIMIT · YOU NAME THE PRICE · NSE'S DEFINITIONS · TRADING SYSTEM PAGE"),
 18: ("1E: MARKET · BEST PRICE ON OFFER, NOW lights on 'market'", "MARKET · BEST PRICE ON OFFER · NOW"),
 19: ("1E: the trading day on one scale (9:00 AM -> 3:30 PM): the pre-open sliver lights orange on 'pre-open' and is magnified: PRE-OPEN 9:00–9:15, ORDERS IN · 9:00–9:10, MATCH · BUFFER · TO 9:15",
      "PRE-OPEN 9:00–9:15 · ORDERS IN · 9:00–9:10 · MATCH · BUFFER · TO 9:15 · 9:00 AM · 3:30 PM · NSE · PRE-OPEN WEB PAGE · UPDATED 4 SEP 2026"),
 20: ("1E: the normal market fills the strip on 'normal': NORMAL MARKET 9:15–3:30", "NORMAL MARKET 9:15–3:30"),
 21: ("1E: TO THE EXCHANGE · NSE lights on 'N S E'; the carrier slides off on 'sends', re-coded NSE, and waits on 1F's dock",
      "TO THE EXCHANGE · NSE · NSE (the carrier's code)"),
 22: ("1F: THEN: 1994 (big); P03 A TRADING FLOOR, NEW YORK · NOT INDIA pinned; the NSE review page (RECREATION)",
      "1994 · NSE · ABOUT NSE · UPDATED 1 SEP 2026 · A TRADING FLOOR, NEW YORK · NOT INDIA · BERNARD GOTFRYD / LIBRARY OF CONGRESS · CC0"),
 23: ("1F: NSE BEGINS SCREEN TRADING lights on 'nineteen'; the page's 'open outcry' line highlighted on 'outcry'",
      "NSE BEGINS SCREEN TRADING · NSE'S MARKET REVIEW · 2000 · RECREATION · ONLY THE PUBLISHED WORDS"),
 24: ("1F: the page's 'matching or recording of trades' highlighted on 'match'", "(the page)"),
 25: ("1F: NEXT STOP: THE BOOK lights on 'book'; the orange arrow out right along the runner; the turn (U1 painted, J2)",
      "NEXT STOP: THE BOOK"),
}
PLAN = {
 26: "2A: the order book: two columns of GENERIC order slips (EXAMPLE ORDERS), each stamped TIME-STAMPED ON RECEIPT; NEAT+",
 27: "2A/2B: buy slips on one side, sell slips on the other", 28: "2B: price first, then time (two slips at the same price, the earlier first)",
 29: "2B: the best buy meets the best sell: tied with orange string, MATCHED (the carrier re-coded)",
 30: "2C: a limit too low waits in the book (a slip set aside)", 31: "2C: ANONYMOUS: both names hidden",
 32: "2D: ONE DAY AT NSE · NOV 2026: ≈ 4 CRORE TRADES", 33: "2D: ≈ ₹1.28 LAKH CRORE", 34: "2D: ≈ 1,800 A SECOND (9:15-3:30 average)",
 35: "2D: our ₹10,000 vs the average trade ₹31,330: two bars to scale (≈ 1/3)",
 36: "2E: P01 the BSE tower pinned; AS BSE TELLS IT: MID-1800s · BANYAN TREE", 37: "2E: 9 JUL 1875 · BROKERS' ASSOCIATION",
 38: "2E: 14 MAR 1995 · BOLT", 39: "2F: MATCHED with two empty boxes PAID? / DELIVERED? -> turn",
 40: "3A: novation: buyer -> NSE CLEARING <- seller", 41: "3A: the clearing corporation is the counterparty to both",
 42: "3A: IF ONE SIDE GOES UNDER: IT COMPLETES THE SETTLEMENT", 43: "3B: CORE SGF · OVER ₹13,700 CRORE · NOV 2026",
 44: "3B: SETTLEMENT SAFETY ≠ INVESTMENT SAFETY", 45: "3B: a price line falling, NOT COVERED (illustration)",
 46: "3C: the overnight clock: the tray darkens", 47: "3C: MON 9:00 PM · PROVISIONAL OBLIGATIONS", 48: "3C: TUE 9:00 AM · FINAL",
 49: "3C: TUE 10:30 AM · SELLER'S SHARES IN", 50: "3C: TUE 3:30 PM · PAID OUT TO YOUR DEMAT (since 11 Nov 2024); the carrier re-coded T+1",
 51: "3D: T+1 = MON + ONE BUSINESS DAY", 52: "3E: the shrinking cycle on 1A's scale: 14 / 5 / 3 / 2 tiers (2000-2003)",
 53: "3E: 20 YEARS ON T+2", 54: "3E: 27 JAN 2023 · T+1 (one tier, orange)",
 55: "3F: US: T+1 ON 28 MAY 2024 · ≈ 16 MONTHS LATER (SEC); Bloomberg's 'second after China' and OPTIONAL T+0 on screen only",
 56: "3F: WHERE AT 3:30? -> turn", 57: "4A: two depositories in plain type: NSDL · NOV 1996 and CDSL · 1999; a generic locker cabinet",
 58: "4A: 'demat' (NSDL coined the word)", 59: "4B: a GENERIC old-style certificate (ILLUSTRATION)", 60: "4B: BAD DELIVERY; much longer than two months",
 61: "4B: the NSE review's sentence on a RECREATION page (the voice reads it)", 62: "4B: TRANSFERS ONLY IN DEMAT · SINCE 1 APR 2019",
 63: "4C: who holds it? (pays OPEN QUESTION A)", 64: "4C: the locker IN YOUR NAME; the carrier delivers into it",
 65: "4C: BENEFICIAL OWNER: YOU · REGISTERED OWNER: THE DEPOSITORY (FIDUCIARY); the app as a window; ring A ANSWERED",
 66: "4C: declared benefits (dividends), a vote (SEBI investor charter)", 67: "4D: the CAS (generic statement page, RECREATION)",
 68: "4D: from the depository directly (NSDL)", 69: "4E: ONE TIER = 1 CRORE ACCOUNTS: 4.09 (MAR 2020)",
 70: "4E: 24.65 (30 NOV 2026), ≈ 6×", 71: "4E: 14 CRORE UNIQUE NSE INVESTORS (17 DEC 2026): ACCOUNTS ≠ PEOPLE", 72: "4F: NOW, THE BILL -> turn",
 73: "5A: the CONTRACT NOTE · AN EXAMPLE · RATES AS OF 29 DEC 2026 · SCENARIO A", 74: "5A: STT ₹10 + ₹10 (0.1% each side)",
 75: "5A: STAMP DUTY ₹1.50 (buy only, from 1 Jul 2020)", 76: "5A: EXCHANGE + SEBI ₹0.63 · GST ₹0.11", 77: "5A: DP CHARGE ₹15.34 (sell)",
 78: "5B: ₹37.59, UNDER 0.4%: the true-scale bar and its magnifier", 79: "5B: ₹20 = STT (more than half; ring B ANSWERED)",
 80: "5C: SCENARIO B: ₹69.45 vs ₹37.59 (the STT block identical)", 81: "5C: small on one trade", 82: "5D: the DP charge is flat: 1.5% OF A ₹1,000 SALE",
 83: "5E: ≈ ₹1,800 A YEAR (four round trips a month; ILLUSTRATION)", 84: "5F: capital-gains tax, one dated line (NOT TAX ADVICE)",
 85: "5F: FAST · CHEAP · SAFE? -> turn", 86: "6A: back to 1C's question C", 87: "6A: the SEBI order page (RECREATION, its words only)",
 88: "6A: ≈ ₹2,300 CRORE · 95,000+ CLIENTS", 89: "6A: 'misusing the PoA' · per NSE's interim report",
 90: "6B: NEARLY 83,000 GOT THEIRS BACK BY 2 DEC 2019 (PTI)", 91: "6B: 28 APR 2023: 7-YEAR BAN · ₹21 CRORE PENALTY (Business Standard)",
 92: "6C: what changed (ring C ANSWERED)", 93: "6C: 1 AUG 2020 · MARGIN = A PLEDGE IN YOUR OWN DEMAT", 94: "6C: 1 JUL 2023 · NO CLIENT MONEY WITH BROKERS OVERNIGHT",
 95: "6C: 1 JAN 2024 · UPI BLOCK", 96: "6C: 11 NOV 2024 · SHARES PAID OUT TO YOUR DEMAT", 97: "6D: NSE IPF · UP TO ₹35 LAKH PER CLAIM (13 Aug 2024)",
 98: "6D: NOT MARKET LOSSES", 99: "6D: SETTLEMENT SAFETY ≠ INVESTMENT SAFETY", 100: "6E: lesson 1 READ YOUR CONTRACT NOTE",
 101: "6E: lesson 2 COSTS ADD UP", 102: "6E: lesson 3 CHECK YOUR CAS", 103: "6E: lesson 4 LIMIT OR MARKET", 104: "6E: lesson 5 + PAST RETURNS / DISCLAIMER; the lift-off",
 105: "FINALE: the whole floor; 1A's two tier rows light again (7–14 DAYS vs T+1)", 106: "FINALE: the courier's route glints; ends at the locker IN YOUR NAME; end screen",
}
d = json.load(open(P))
fl = {l["id"]: l for t in FROZEN["takes"] for l in t["lines"]}
for t in d["takes"]:
    for l in t["lines"]:
        f = fl[l["id"]]
        assert (l["text"], l["spoken"], l["gap_after"]) == (f["text"], f["spoken"], f["gap_after"]), l["id"]
        if l["id"] in H:
            l["hero"], l["typed"] = H[l["id"]]
        else:
            l["hero"], l["typed"] = "PLAN: " + PLAN[l["id"]], ""
P.write_text(json.dumps(d, indent=1, ensure_ascii=False))
print("hero / typed set for", sum(len(t["lines"]) for t in d["takes"]), "lines")
