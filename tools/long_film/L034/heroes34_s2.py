"""Stage 2: hero / typed of lines 26-56 of films/L034_buy_a_stock/script.json = what chapters 2-3 build. Asserts id / text /
spoken / gap_after of EVERY line unchanged against scratchpad/L034/script_frozen.json (the voice was built from it) and
that no line outside 26-56 changes at all. Then run make_beats.py."""
import json, pathlib
P = pathlib.Path("/home/user/money-channel/films/L034_buy_a_stock/script.json")
FROZEN = json.load(open("/tmp/claude-0/s/304593061043/scratchpad/L034/script_frozen.json"))
H = {
 26: ("2A (push-in on the stamp): GENERIC EXAMPLE order slips fly in and pile up; a rubber stamp presses each with its number and time; EVERY ORDER TIME-STAMPED ON RECEIPT lights on 'time-stamps'",
      "NSE · NEAT+ · NSE · TRADING SYSTEM PAGE · UPDATED 28 FEB 2024 · EVERY ORDER TIME-STAMPED ON RECEIPT · EXAMPLE ORDERS · NO REAL COMPANY · BUY / SELL · ₹99.80-₹100.30 · #0411-#0426 · 09:15-09:17 · YOURS"),
 27: ("2A (pull back): on 'Buy orders' the BUY slips slide into the left column, on 'sell orders' the SELL slips into the right (orange chalk loops)",
      "(the slips)"),
 28: ("2B: the book re-sorts, best price first, on 'price' (rule card 1); the two ₹100.00 buys light on 'same', their stamps ringed, the earlier (#0417, YOURS) moves ahead on 'earlier' (rule card 2)",
      "NSE · PRICE-TIME PRIORITY · 1 BEST PRICE FIRST · BUY: HIGHEST · SELL: LOWEST · 2 SAME PRICE? EARLIEST STAMP FIRST · 'THE ORDER THAT IS ENTERED FIRST' · NSE · BEST BUY · BEST SELL"),
 29: ("2B: BEST BUY / BEST SELL light; on 'matched' the orange string ties the two top slips (knot, MATCHED); the courier re-coded MATCHED",
      "MATCHED · MATCHED (the carrier's code)"),
 30: ("2C: a LIMIT slip at ₹98.50 slides in under the lowest sell (₹100.10): BELOW THE LOWEST SELL on 'low'; set aside under a brass paperweight on 'waits': IT WAITS",
      "LOWEST SELL NOW · BUY · LIMIT · ₹98.50 · ₹100.10 · BELOW THE LOWEST SELL · IT WAITS"),
 31: ("2C: ANONYMOUS lights; the BUYER and SELLER cards (a blank NAME line, never a person) light on their words and flip face down on 'never' ('?' HIDDEN)",
      "ANONYMOUS · 'AN ANONYMOUS ORDER DRIVEN SYSTEM' · NSE, 2000 · BUYER · SELLER · NAME · HIDDEN · NEITHER SIDE SEES THE OTHER'S NAME"),
 32: ("2D: ONE DAY AT NSE · NOV 2026 day sheet: ≈ 4 CRORE trades lands on 'four'",
      "ONE DAY AT NSE · NOV 2026 · CASH MARKET · DAILY AVERAGES · NSE MARKET PULSE · DEC 2026 (NOV 2026 DATA) · TRADES · ≈ 4 CRORE"),
 33: ("2D: ≈ ₹1.28 LAKH CRORE turnover lands on 'one'", "TURNOVER · ≈ ₹1.28 LAKH CRORE"),
 34: ("2D: a TRUE-SCALE tally: 1,800 dots fill in exactly one second on 'eighteen' (the average pace); ≈ 1,800 A SECOND",
      "≈ 1,800 A SECOND · AVERAGE, 9:15–3:30 · COMPUTED · 1 DOT = 1 TRADE"),
 35: ("2D: our order vs the average trade, two bars on one scale; ≈ 1/3 on 'third'",
      "AVERAGE TRADE · ₹31,330 · OUR ORDER · ₹10,000 · ≈ 1/3 · COMPUTED · ₹10,000 ÷ ₹31,330"),
 36: ("2E: P01 the BSE tower pinned (credited); AS TOLD BY BSE; MID-1800s lands on 'mid', BANYAN TREE lights and a dried banyan leaf is set down on 'banyan'",
      "AS TOLD BY BSE · BSE TOWER, DALAL STREET, MUMBAI · PHOTO: NIYANTHA · CC BY 2.0 · MID-1800s · BANYAN TREE · WHERE BROKERS MET · BUSINESS STANDARD · 9 JUL 2015 & 18 JUL 2025"),
 37: ("2E: 1875 · 9 JUL 1875 land on 'eighteen seventy-five'; BROKERS' ASSOCIATION on 'association'", "1875 · 9 JUL 1875 · BROKERS' ASSOCIATION"),
 38: ("2E: 1995 · 14 MAR 1995 land on 'nineteen ninety-five'; BOLT · BSE'S ON-LINE SYSTEM on 'launched'", "1995 · 14 MAR 1995 · BOLT · BSE'S ON-LINE SYSTEM"),
 39: ("2F: the matched pair (YOURS + the seller's slip, tied); the docket: MATCHED ticked on 'matched', PAID? on 'paid', DELIVERED? on 'delivered'; the orange arrow out left; the turn (U2 painted, J3)",
      "YOUR ORDER · ₹10,000 · MATCHED · PAID? · DELIVERED?"),
 40: ("3A: 1B's card 3 lights on 'clearing'; BUYER (YOU) and SELLER face down, tied; the steel block NSE CLEARING set down between them on 'N S E Clearing', the string re-tied through it; the courier re-coded CLEAR",
      "3 · CLEARING CORPORATION · NSE CLEARING · BUYER · YOU · SELLER · NSE CLEARING · THE CLEARING CORPORATION · 'STANDS AS COUNTER PARTY FOR ALL TRADES' · NSE REVIEW 2000 · ON NSCCL, NOW NSE CLEARING · CLEAR (the carrier's code)"),
 41: ("3A: BUYS FROM ALL SELLERS lights on 'buyer to every seller', SELLS TO ALL BUYERS on 'seller to every buyer'", "BUYS FROM ALL SELLERS · SELLS TO ALL BUYERS"),
 42: ("3A: the seller's card fades from its dashed place on 'goes under'; IF A SIDE FAILS: THE TRADE STILL SETTLES on 'steps'; a tick on the buyer's string on 'completes'",
      "IF A SIDE FAILS: THE TRADE STILL SETTLES"),
 43: ("3B: a padlocked steel strongbox (CORE SGF) unlocks on 'sits', opens on 'guarantee'; inside, OVER ₹13,700 CRORE lands on 'thirteen'",
      "CORE SETTLEMENT GUARANTEE FUND · NSE CLEARING · ALL SEGMENTS · NOV 2026 · CORE SGF · OVER · ₹13,700 CRORE"),
 44: ("3B: SETTLEMENT SAFETY ≠ INVESTMENT SAFETY across the tray on 'not'", "SETTLEMENT SAFETY ≠ INVESTMENT SAFETY"),
 45: ("3B: a share price on a paper card falls on 'falls' (ILLUSTRATION · NO REAL COMPANY), the drop bracketed; NOT COVERED stamped on 'cover'",
      "ILLUSTRATION · NO REAL COMPANY · NOT COVERED"),
 46: ("3C: 1D's clock (big, MON / TUE day window) sweeps from 3:30 PM; MONDAY; the tray darkens for the night", "MONDAY · MON · NSE CLEARING · SETTLEMENT PAGE · 10 MAR 2026"),
 47: ("3C: the clock reaches 9:00 PM on 'nine': MON 9:00 PM · PROVISIONAL OBLIGATIONS; the camera pushes in on the clock", "MON 9:00 PM · PROVISIONAL OBLIGATIONS"),
 48: ("3C: the hands spin through the night to 9:00 AM, the window turns TUE, the tray relights on 'Tuesday'; TUESDAY; pull back to TUE 9:00 AM · FINAL OBLIGATIONS",
      "TUE · TUESDAY · TUE 9:00 AM · FINAL OBLIGATIONS"),
 49: ("3C: 10:30 on 'ten': TUE 10:30 AM · SELLER'S SHARES IN", "TUE 10:30 AM · SELLER'S SHARES IN"),
 50: ("3C: 3:30 on 'three': TUE 3:30 PM · PAID INTO YOUR DEMAT · DIRECT FROM NSE CLEARING · SINCE 11 NOV 2024; the courier re-coded T+1 on 'paid'",
      "TUE 3:30 PM · PAID INTO YOUR DEMAT · DIRECT FROM NSE CLEARING · SINCE 11 NOV 2024 · T+1 (the carrier's code)"),
 51: ("3D: T+1 = two of 1A's tiers drawn big: MON (TRADE DAY) lit on 'trade', TUE (+1 BUSINESS DAY) lit on 'business'; the clock at TUE 3:30 PM",
      "ONE TIER = ONE DAY · T+1 · = · + · MON · TRADE DAY · TUE · +1 BUSINESS DAY · TUE 3:30 PM · SHARES IN YOUR DEMAT · IF NEITHER IS A HOLIDAY"),
 52: ("3E: on 1A's exact scale (2000 · ABOUT 7–14 DAYS: 7 + 7 pale tiers) one row shrinks on its words: T+5 (2001) -> T+3 (2002) -> T+2 (2003); dropped tiers left as ghosts; the year axis dots light",
      "INDIA'S SETTLEMENT CYCLE · ONE TIER = ONE DAY · NSE REVIEW 2000 · SEBI · BUSINESS STANDARD · 2000 · ABOUT 7–14 DAYS · CALENDAR DAYS · T+5 · T+3 · T+2 · 2001 · 2002 · 2003 · BUSINESS DAYS AFTER THE TRADE · 2000 · 2003 · 2023"),
 53: ("3E: the 2003-2023 span of the year axis bracketed on 'twenty': 20 YEARS ON T+2", "20 YEARS ON T+2 · COMPUTED · 2003–2023"),
 54: ("3E: PHASED IN FROM 25 FEB 2022 on 'Step'; the row shrinks to ONE tier, lit orange, on 'one': T+1; 27 JAN 2023 lands on 'January'",
      "PHASED IN FROM 25 FEB 2022 · T+1 · 27 JAN 2023"),
 55: ("3F: a cloth tape at true scale in days, 27 JAN 2023 -> 28 MAY 2024, bracketed: ≈ 16 MONTHS LATER on 'sixteen' (COMPUTED · 487 DAYS · SEC · 21 MAY 2024); Bloomberg's line as an attributed note",
      "T+1 · INDIA, THEN THE US · 1 JAN 2024 · INDIA · T+1 · 27 JAN 2023 · US · T+1 · 28 MAY 2024 · ≈ 16 MONTHS LATER · COMPUTED · 487 DAYS · SEC · 21 MAY 2024 · 'THE SECOND MARKET AFTER CHINA' · BLOOMBERG VIA BUSINESS STANDARD · 24 JAN 2023"),
 56: ("3F: WHERE DOES IT GO AT 3:30? on 'where'; 1D's clock at 3:30 (the minute hand orange on 'three'); the orange arrow out right; the turn (U3 painted, J4)",
      "WHERE DOES IT GO AT 3:30? · TUE"),
}
assert sorted(H) == list(range(26, 57))
data = json.loads(P.read_text())
fro = {ln["id"]: ln for tk in FROZEN["takes"] for ln in tk["lines"]}
before = json.loads(P.read_text())
old = {ln["id"]: ln for tk in before["takes"] for ln in tk["lines"]}
for tk in data["takes"]:
    for ln in tk["lines"]:
        f = fro[ln["id"]]
        for k in ("id", "text", "spoken", "gap_after"):
            assert ln[k] == f[k], (ln["id"], k)
        if ln["id"] in H:
            ln["hero"], ln["typed"] = H[ln["id"]]
after = {ln["id"]: ln for tk in data["takes"] for ln in tk["lines"]}
for i, ln in after.items():
    if i not in H:
        assert ln == old[i], i
assert data["fact_notes"] == before["fact_notes"] and data["title"] == before["title"]
P.write_text(json.dumps(data, indent=1, ensure_ascii=False))
print("hero / typed of lines 26-56 written; text / spoken / gap_after / id of all 106 lines unchanged")
