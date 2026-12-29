"""Stage 3: hero / typed of lines 57-85 of films/L034_buy_a_stock/script.json = what chapters 4-5 build (and line 54's
hero: the 3E year placeholder). Asserts id / text / spoken / gap_after of EVERY line unchanged against
scratchpad/L034/script_frozen.json (the voice was built from it) and that no line outside 54 and 57-85 changes at all.
Then run make_beats.py."""
import json, pathlib
P = pathlib.Path("/home/user/money-channel/films/L034_buy_a_stock/script.json")
FROZEN = json.load(open("/tmp/claude-0/s/304593061043/scratchpad/L034/script_frozen.json"))
H = {
 54: ("3E: PHASED IN FROM 25 FEB 2022 on 'Step'; the row shrinks to ONE tier, lit orange, on 'one': T+1 (its year waits as a dim ????); 27 JAN 2023 lands on 'January'",
      "PHASED IN FROM 25 FEB 2022 · T+1 · 27 JAN 2023"),
 57: ("4A: 1B's card 4 (DEPOSITORY · NSDL / CDSL) lit on 'depository'; two generic steel locker cabinets: NSDL (SINCE NOV 1996) and CDSL (SET UP 1999), each plate and cabinet lit on its spoken letters",
      "4 · DEPOSITORY · NSDL / CDSL · NSDL · SINCE NOV 1996 · CDSL · SET UP 1999 · NSDL · OUR STORY · UPDATED 29 DEC 2026 · CDSL · BUSINESS STANDARD · 9 JUL 2015 · T+1 (the carrier's code)"),
 58: ("4A: AS TOLD BY NSDL; the painted word DEMAT and COINED BY NSDL light on 'coined'; SHARES IN ELECTRONIC FORM (SEBI FAQ) on 'demat'",
      "AS TOLD BY NSDL · DEMAT · COINED BY NSDL · SHARES IN ELECTRONIC FORM"),
 59: ("4B: a generic paper share certificate (ILLUSTRATION · NO REAL COMPANY OR DESIGN) on the tray",
      "SHARE CERTIFICATE · ILLUSTRATION · NO REAL COMPANY OR DESIGN · A PAPER TRANSFER · ? MONTHS · LIMIT IN THE STATUTES"),
 60: ("4B: a paper transfer as an orange arrow from 'much' running on past the statutes' limit: 2 MONTHS lands on 'two months'; BAD DELIVERY stamped on the certificate on 'bad'",
      "2 MONTHS · LIMIT IN THE STATUTES · BAD DELIVERY"),
 61: ("4B: NSE's sentence on a RECREATION page (NSE MARKET REVIEW · 2000), each line highlighted as the voice reads it; the certificate's corner tears off on 'mutilation'",
      "NSE MARKET REVIEW · 2000 · RECREATION · ONLY THE PUBLISHED WORDS · (the page)"),
 62: ("4B: TRANSFERS: DEMAT ONLY · SINCE 1 APR 2019 · SEBI lights on 'only'", "TRANSFERS: DEMAT ONLY · SINCE 1 APR 2019 · SEBI"),
 63: ("4C: WHO HOLDS IT? lights on 'holds'; 1C's ring A and OPEN QUESTION A: DOES THE APP HOLD IT?; the depository's locker cabinet",
      "WHO HOLDS IT? · A · OPEN QUESTION A · DOES THE APP HOLD IT? · THE DEPOSITORY · NSDL / CDSL · YOUR NAME · HOLDINGS · A GENERIC APP · NO REAL BROKER"),
 64: ("4C: on 'in your name' the compartment's name card (YOUR NAME) lights, its door swings open and the carrier slides inside, re-coded YOURS",
      "YOUR NAME · YOURS (the carrier's code)"),
 65: ("4C: BENEFICIAL OWNER: YOU on 'beneficial'; REGISTERED OWNER: THE DEPOSITORY / IN THE COMPANY'S BOOKS / 'IN A FIDUCIARY CAPACITY' (SEBI FAQ) on 'owner'; on 'window' the phone's window frame lights, sight lines run to the locker and OPEN QUESTION A is stamped ANSWERED",
      "BENEFICIAL OWNER: YOU · REGISTERED OWNER: THE DEPOSITORY · IN THE COMPANY'S BOOKS · 'IN A FIDUCIARY CAPACITY' · SEBI · FAQ ON THE DEPOSITORY SYSTEM · ANSWERED"),
 66: ("4C: DIVIDENDS · WHEN DECLARED ticked on 'dividends', A VOTE · AGM / EGM · E-VOTING on 'vote' (SEBI investor charter)",
      "DIVIDENDS · WHEN DECLARED · A VOTE · AGM / EGM · E-VOTING · SEBI · INVESTOR CHARTER (RTAs) · 26 NOV 2021"),
 67: ("4D: a paper window envelope; on 'statement' a generic CAS page (RECREATION / EXAMPLE, XXXX for numbers) slides out and lands on 'C A S'; the camera pushes in on the page",
      "CAS · NSDL / CDSL · HOLDER · YOUR NAME · PAN · XXXXXXXXXX · DEMAT A/C · XXXX XXXX XXXX XXXX · HOLDINGS · EXAMPLE SHARE · QTY 100 · RECREATION / EXAMPLE · NO REAL PERSON · 'REFLECTS TRUE STATUS OF YOUR INVESTMENTS' · NSDL · KNOW YOUR CAS"),
 68: ("4D: SENT BY NSDL / CDSL stamped on the page on 'directly'; pull back: NSDL's 'REFLECTS TRUE STATUS OF YOUR INVESTMENTS' lights on 'shows'; the holding row highlighted on 'really'",
      "SENT BY NSDL / CDSL · 'REFLECTS TRUE STATUS OF YOUR INVESTMENTS'"),
 69: ("4E: DEMAT ACCOUNTS · NSDL + CDSL on ONE TIER = 1 CRORE ACCOUNTS (a dark tag, a smaller tier than ONE TIER = ONE DAY); 4.09 CRORE (MAR 2020) lands on 'four', its tiers set down",
      "DEMAT ACCOUNTS · NSDL + CDSL · BUSINESS STANDARD · 5 SEP 2022; 7 DEC 2026 · ONE TIER = 1 CRORE ACCOUNTS · 4.09 CRORE · ACCOUNTS · MAR 2020"),
 70: ("4E: 24.65 CRORE (30 NOV 2026) on 'twenty-four', its row of tiers filling (the last cut to .65); six brackets of the first row under it and ≈ 6× (COMPUTED · 24.65 ÷ 4.09) on 'six times'",
      "24.65 CRORE · ACCOUNTS · 30 NOV 2026 · ≈ 6× · COMPUTED · 24.65 ÷ 4.09"),
 71: ("4E: ACCOUNTS ≠ PEOPLE on 'not'; 14 pale tiers: 14 CRORE · UNIQUE NSE INVESTORS · 17 DEC 2026 on 'fourteen' (PALE TIER = 1 CRORE PEOPLE)",
      "ACCOUNTS ≠ PEOPLE · BUSINESS TODAY · 19 DEC 2026 · 14 CRORE · UNIQUE NSE INVESTORS · 17 DEC 2026 · PALE TIER = 1 CRORE PEOPLE"),
 72: ("4F: a generic receipt printer prints a CONTRACT NOTE strip; NEXT STOP: THE BILL lights on 'Now', 1C's card B on 'bill'; the orange arrow out left; the turn (U4 painted, J5)",
      "CONTRACT NOTE · NEXT STOP: THE BILL · B · ZERO BROKERAGE · YET ≈ ₹38 · OVER HALF IS A SINGLE TAX · ANSWERED AT STOP V"),
 73: ("5A: CONTRACT NOTE · AN EXAMPLE (rates as of 29 Dec 2026, no broker named, scenario A) unrolls on 'contract'; 2A's slip BUY · YOURS clipped to it; BUY / SELL 100 × ₹100.00 = ₹10,000.00 ink in on 'ten' / 'sold' (SAME PRICE), BROKERAGE ₹0.00 on 'zero'",
      "CONTRACT NOTE · AN EXAMPLE · RATES AS OF 29 DEC 2026 · NO BROKER NAMED · SCENARIO A · ZERO DELIVERY BROKERAGE · BUY · YOURS · ₹100.00 · #0417 · 09:16 · BUY · 100 × ₹100.00 · TRADE VALUE · ₹10,000.00 · SELL · 100 × ₹100.00 · SAME PRICE · BROKERAGE · SCENARIO A · AS PUBLISHED BY LARGE BROKERS · ₹0.00 · NSE CIRCULARS 27 FEB & 31 MAR 2026 · NSE LEVIES PAGE"),
 74: ("5A: STT · BUY ₹10.00 on 'ten' and STT · SELL ₹10.00 on the second 'ten', each with its rate (0.1% ON DELIVERY · UNCHANGED FROM 1 APR 2026)",
      "STT · BUY · 0.1% ON DELIVERY · UNCHANGED FROM 1 APR 2026 · ₹10.00 · STT · SELL · 0.1% ON DELIVERY · EACH SIDE · ₹10.00"),
 75: ("5A: STAMP DUTY · BUY ONLY ₹1.50 (0.015% · FROM 1 JUL 2020) on 'one'", "STAMP DUTY · BUY ONLY · 0.015% · FROM 1 JUL 2020 · ₹1.50"),
 76: ("5A: EXCHANGE + SEBI ₹0.63 (NSE ₹307/CR FROM 1 MAR 2026 + SEBI ₹10/CR · EACH SIDE) on 'sixty-three'; GST ₹0.11 (18% ON EXCHANGE + SEBI CHARGES) on 'eleven'",
      "EXCHANGE + SEBI · NSE ₹307/CR FROM 1 MAR 2026 + SEBI ₹10/CR · EACH SIDE · ₹0.63 · GST · 18% ON EXCHANGE + SEBI CHARGES · ₹0.11"),
 77: ("5A: DP CHARGE · SELL ₹15.34 (PER SCRIP SOLD · INCL. GST · SCENARIO A) on 'fifteen'", "DP CHARGE · SELL · PER SCRIP SOLD · INCL. GST · SCENARIO A · ₹15.34"),
 78: ("5B: TOTAL · SCENARIO A ₹37.59 on 'thirty-eight', UNDER 0.4% (COMPUTED) on 'under'; the ₹10,000 trade at TRUE SCALE with the bill a sliver at its end: push-in on the sliver, pull back as a magnifier is set on it and the bill is drawn MAGNIFIED",
      "OPEN QUESTION B · OVER HALF IS A SINGLE TAX · TOTAL · SCENARIO A · ₹37.59 · UNDER 0.4% · COMPUTED · ₹37.59 ÷ ₹10,000 · THE TRADE · ₹10,000 · TRUE SCALE · MAGNIFIED · STT ₹20.00 · DP ₹15.34 · STAMP 1.50 · EXCH. + SEBI 0.63 · GST 0.11"),
 79: ("5B: ₹20 = STT on 'twenty' (OVER HALF · ≈ 53% · COMPUTED), the STT block lit; 1C's open question B stamped ANSWERED on 'S T T'",
      "₹20 = STT · OVER HALF · ≈ 53% · COMPUTED · ANSWERED"),
 80: ("5C: SCENARIO A · ZERO DELIVERY BROKERAGE (₹37.59) and SCENARIO B · BROKERAGE ₹20 OR 0.1% PER ORDER, THE LOWER · MIN ₹5 as stacked bars on one scale, B drawn on 'whichever', ≈ ₹69 on 'sixty-nine'; the two identical STT blocks lit and looped on 'same'",
      "ONE ROUND TRIP · TWO TARIFFS · SCENARIOS AS PUBLISHED BY LARGE BROKERS · 29 DEC 2026 · BOTH BARS ON ONE SCALE · SCENARIO A · ZERO DELIVERY BROKERAGE · STT ₹20 · DP ₹15.34 · ₹37.59 · UNDER 0.4% · SCENARIO B · BROKERAGE ₹20 OR 0.1% PER ORDER · THE LOWER · MIN ₹5 · BROKERAGE ₹20 · DP ₹23.60 · ≈ ₹69 · (₹69.45 · ≈ 0.7%) · THE SAME ₹20 OF STT IN BOTH · PALE: STAMP · EXCHANGE + SEBI · GST"),
 81: ("5C: SMALL · FOR ONE ROUND TRIP lights on 'small'", "SMALL · FOR ONE ROUND TRIP"),
 82: ("5D: DP CHARGE: FLAT · ₹15.34 PER SCRIP SOLD on 'flat'; 1 SQUARE = 1% OF THE SALE: a ₹10,000 sale (≈ 0.15%, a sliver of a square, on 'flat') beside a ₹1,000 sale (≈ 1.5%: one and a half squares, on 'one and a half'), both COMPUTED",
      "DP CHARGE: FLAT · ₹15.34 PER SCRIP SOLD · 1 SQUARE = 1% OF THE SALE · SALE · ₹10,000 · ≈ 0.15% · COMPUTED · ₹15.34 ÷ ₹10,000 · SALE · ₹1,000 · ≈ 1.5% · COMPUTED · ₹15.34 ÷ ₹1,000"),
 83: ("5E: a year planner that 48 small receipts fly into (4 A MONTH, × 12 = 48 ROUND TRIPS); ≈ ₹1,800 A YEAR on 'eighteen' (COMPUTED · 48 × ₹37.59 = ₹1,804; ARITHMETIC ILLUSTRATION · NOT A STRATEGY)",
      "A YEAR OF ROUND TRIPS · ILLUSTRATION · ARITHMETIC ILLUSTRATION · NOT A STRATEGY · JAN ... DEC · 4 A MONTH · × 12 = 48 ROUND TRIPS · SAME ₹10,000 EACH TIME · SCENARIO A · ≈ ₹1,800 · A YEAR · COMPUTED · 48 × ₹37.59 = ₹1,804"),
 84: ("5F: CAPITAL-GAINS TAX, one dated line (RATES AS ANNOUNCED 23 JUL 2024 · NOT TAX ADVICE); a holding-period ruler (0-24 months): SHORT-TERM 20% on 'twenty', LONG-TERM 12.5% on 'twelve', FIRST ₹1.25 LAKH A YEAR OF LONG-TERM GAINS: EXEMPT on 'one point two five'",
      "CAPITAL-GAINS TAX · LISTED SHARES · RATES AS ANNOUNCED 23 JUL 2024 · NOT TAX ADVICE · UNION BUDGET · UNCHANGED IN BUDGET 2026 · 0 · 6 · 12 · 18 · 24 MONTHS · SHORT-TERM · HELD UP TO 12 MONTHS · 20% · LONG-TERM · HELD OVER 12 MONTHS · 12.5% · FIRST ₹1.25 LAKH A YEAR · OF LONG-TERM GAINS: EXEMPT"),
 85: ("5F: FAST ticked on 'fast', CHEAP ticked on 'cheap', SAFE? ('?') from 'But is it safe?'; the orange arrow out right; the turn (U5 painted, J6)",
      "FAST · CHEAP · SAFE?"),
}
IDS = set(range(57, 86)) | {54}
assert set(H) == IDS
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
print("hero / typed of lines 54, 57-85 written; text / spoken / gap_after / id of all 106 lines unchanged")
