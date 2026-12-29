"""hero / typed of every line of films/L036_scam_1992/script.json (stage 1: lines 1-27 = what chapter 1 builds; lines
28-109 = stage 1's PLAN, marked PLAN: later stages refine theirs with their own heroes36_sN.py). Asserts id / text /
spoken / gap_after of all lines unchanged against the voiced copy (scratchpad/L036/script_voiced.json). Then run
make_beats.py."""
import json, pathlib, sys
P = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L036_scam_1992") / "script.json"
V = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L036/script_voiced.json")
H = {
 1: ("1A, frame 0: the clear tube on painted axes, full of blue water from Jan 1991 to the Apr 1992 peak; the 956 tag pinged on 'fifty-six'",
     "WHERE DID THE MONEY COME FROM? · THE SENSEX, 1991–93 · 956 · CLOSE · 25 JAN 1991 · 4,467 · CLOSE · 22 APR 1992 · × 4.67 · IN 453 DAYS · LINE: MONTHLY AVERAGES (RBI) · TAGS: DAILY CLOSES (RBI COMMITTEE)"),
 2: ("1A: the 4,467 tag at the peak, pinged on 'four thousand'", "(1A holds)"),
 3: ("1A: × 4.67 IN 453 DAYS, pinged on 'five'", "(1A holds)"),
 4: ("1A: the dated plain card tied to the tube at the peak, lit on 'Times'", "A TIMES OF INDIA REPORT · 23 APR 1992 · ON SBI'S BOOKS OF GOVERNMENT PAPER"),
 5: ("1A: the water runs down the tube to Mar 1993; −42% lands on 'forty'", "−42% · BSE MARKET VALUE · END-MAR 1992 TO END-MAR 1993"),
 6: ("1B: three capped pipe stubs A / B / C with tags; A lit on 'never'", "THREE OPEN QUESTIONS · A · THE OTHER MARKET"),
 7: ("1B: tag A's lines lit on 'fifteen'", "EACH DAY: 15–80× THE SHARE TRADE · ANSWERED AT STOP 1D"),
 8: ("1B: stub B lit on 'paper'", "B · WHICH DOCUMENT?"),
 9: ("1B: tag B's lines lit on 'What'", "THE COMMITTEE'S OWN PHRASE · ANSWERED AT STOP II"),
 10: ("1B: stub C lit on 'powers'", "C · SEBI'S LEGAL POWERS"),
 11: ("1B: tag C's lines lit and stub C ringed on 'fixed'", "DATED BEFORE THE NEWS · 30 JAN 1992 · SO WHAT FIXED IT? · STOP VI"),
 12: ("1C: an open concrete cistern in three empty compartments", "A BANK'S DEPOSITS · 1991 · THE REST · SOURCE: RBI COMMITTEE · FINAL REPORT · 29 APR 1993"),
 13: ("1C: the 38.5% compartment fills on 'thirty-eight'", "38.5% · GOVERNMENT SECURITIES · SLR · OF DEPOSITS"),
 14: ("1C: the 25% compartment fills on 'quarter'", "25% · CASH WITH THE RBI · CRR · OF NEW DEPOSITS"),
 15: ("1C: both hatched; the 63.5% bracket on 'sixty-three'", "63.5% · LITTLE OR NO RETURN · THE COMMITTEE'S SUM"),
 16: ("1C: an arrow out of THE REST on 'higher'; the PSU tag on 'public'", "WANTED: A HIGHER RETURN · ₹20,700 CRORE · PSU BONDS ISSUED, APR 1986 – MAR 1992"),
 17: ("1D: the wide channel of government securities pours into 30 buckets on 'three thousand' (+10 pale on 'four thousand')",
      "GOVERNMENT SECURITIES · ₹3,000–4,000 CRORE · A DAY · ≈ 12 RBI-APPROVED BROKERS · ONE BUCKET = ₹100 CRORE · WIDTH = MONEY TRADED A DAY · ONE SCALE · IIM AHMEDABAD WORKING PAPER · 1 SEP 1992"),
 18: ("1D: the hair-thin channel of shares into half a bucket on 'fifty' (+ a pale one on 'two hundred')", "SHARES · ₹50–200 CRORE · A DAY · ≈ 500 BSE BROKERS"),
 19: ("1D: the tag 18–20% lit on 'eighteen'", "18–20% · MONEY · A YEAR"),
 20: ("1D: the tag 35–40% lit on 'thirty-five'", "35–40% · BADLA"),
 21: ("1D: ≈ 2× on 'double'", "≈ 2×"),
 22: ("1E: two painted bays BANK A / BANK B, a strongbox and five buckets of cash", "READY FORWARD (REPO) · BANK A · BANK B · GOVT SECURITIES · CASH"),
 23: ("1E: the tag lit on 'Ahmedabad'", "A PAWNBROKER'S LOAN · IIM AHMEDABAD WORKING PAPER · 1 SEP 1992"),
 24: ("1E: the cash slides to bank A on 'lends', the strongbox to bank B on 'securities'", "(1E holds)"),
 25: ("1E: 14 day ticks fill on 'fortnight'; the padlock ringed on 'safety'", "≈ 14 DAYS, THEN BOUGHT BACK · AT A FIXED, AGREED PRICE"),
 26: ("1F: the typed RECREATION page (final report), its first line highlighted on 'stage'", "JANAKIRAMAN COMMITTEE · FINAL REPORT · RECREATION · FINAL REPORT · 29 APR 1993"),
 27: ("1F: the rest of the sentence highlighted on 'irregular' / 'disguised'; NEXT: II · THE PAPER; the arrow out right into the turn", "NEXT: II · THE PAPER"),
}
PLAN = {
 28: "PLAN 2A: 1E's strongbox and cash again: the pawn loan's arrow starts to bend toward a broker's bucket",
 29: "PLAN 2A: three numbered pipe joints (1 2 3) laid out pale; IIM AHMEDABAD · 1 SEP 1992",
 30: "PLAN 2A: joint 1 lit: the bank-to-bank pipe re-routed through a BROKER box (settlement through a broker)",
 31: "PLAN 2A: joint 2 lit: a cheque made out to BANK B drops into the BROKER's own bucket",
 32: "PLAN 2A: joint 3 lit: the strongbox lifts away, the bay left empty",
 33: "PLAN 2B: a GENERIC bank-receipt form (ILLUSTRATION, no bank name) laid in the empty bay: the BR",
 34: "PLAN 2B: the form's line 'I OWE YOU SECURITIES' style note as IIMA's words on a tag (attributed)",
 35: "PLAN 2B: buckets of receipts: a little more than half of them marked EMPTY BEHIND (IIMA's estimate)",
 36: "PLAN 2C: a typed RECREATION page of the final report (29 Apr 1993); stub B uncapped (open question B answered)",
 37: "PLAN 2C: 'a kind of paper money' highlighted on the page",
 38: "PLAN 2C: receipts circulate in a loop of pipe bank to bank (a stage army): the same few slips go round",
 39: "PLAN 2C: the same receipts counted again and again on a tally (no number)",
 40: "PLAN 2D: a tiny co-operative bank's tank: < ₹10 CRORE OF ASSETS (one tenth of a bucket)",
 41: "PLAN 2D: beside it 5.76 buckets of its receipts held by one large bank (₹576 CRORE), one scale",
 42: "PLAN 2D: > 57× painted between them",
 43: "PLAN 2E: two 100-square grids: 3 lit (deposits) vs 68 lit (deals) · FOUR FOREIGN BANKS · JC-2 · JUL 1992",
 44: "PLAN 2F: the water in the gutter speeds toward the next roof (the money looking for somewhere to go)",
 45: "PLAN 3A: a cistern of market value: ₹90,836 CRORE (end-Mar 1991) in buckets (≈ 908 buckets as a field)",
 46: "PLAN 3B: 1A's tube again (callback), the water climbing month by month",
 47: "PLAN 3B: the Jan 1992 average 2,074 tagged",
 48: "PLAN 3B: Mar 1992 3,487 and Apr 1992 4,131 tagged (monthly averages, no roll)",
 49: "PLAN 3C: market value end-Mar 1992 ₹3,23,363 CRORE beside 1991's, one scale: × 3.56; P01 BSE TOWER (A LATER PHOTO)",
 50: "PLAN 3C: every bucket in the field glints (everyone holding shares felt richer)",
 51: "PLAN 3D: a RECREATION page / tag of the committee's tracing (final report)",
 52: "PLAN 3D: OVER ₹433 CRORE · INTO SHARES, DEBENTURES, UNITS · BROKERS' ACCOUNTS AT SIX BANKS",
 53: "PLAN 3E: SBI's monthly securities deals: a thin pipe Apr 1991 vs a pipe ≈ 8.7× wider Mar 1992",
 54: "PLAN 3E: 35.6% of SBI's 1991-92 G-sec deals through ONE BROKER (unnamed): a slice of a disc",
 55: "PLAN 3F: a letter / tag from the RBI to SBI: INVESTMENT STATEMENT? (the question)",
 56: "PLAN 4A: RBI ENQUIRIES SINCE JAN 1992 (a dated tag)",
 57: "PLAN 4A: 2 APR 1992: the request for SBI's investment statement",
 58: "PLAN 4A: only January's statement given",
 59: "PLAN 4B: SBI's tank with a hole: ₹649 CRORE SHORT (6.49 buckets missing)",
 60: "PLAN 4B: ₹622.72 CRORE poured back 13-24 APR 1992",
 61: "PLAN 4B: of it ₹489.75 CRORE traced to SEVEN NHB CHEQUES: a pipe from the NATIONAL HOUSING BANK's tank",
 62: "PLAN 4C: NHB's tank now has the hole (one hole filled by opening another)",
 63: "PLAN 4C: musical chairs: tanks in a ring, the hole moving round",
 64: "PLAN 4C: the music stops: the hole caught at one tank",
 65: "PLAN 4D: the dated plain card A TIMES OF INDIA REPORT · 23 APR 1992 again; COMMITTEE SET UP · 30 APR 1992",
 66: "PLAN 4E: 1A's tube (callback): the water drains",
 67: "PLAN 4E: the tube fills its last months to Jul 1993: −47% (monthly averages)",
 68: "PLAN 4F: AREA / BUCKETS: the exposure (≈ 35 buckets) beside market value (≈ 3,234 buckets): ≈ 1%",
 69: "PLAN 4F: IIM AHMEDABAD · 1 SEP 1992: their view, attributed",
 70: "PLAN 4F: 'TAINTED' SHARES · SPECIAL COURT ORDINANCE (6 JUN 1992)",
 71: "PLAN 4F: ordinary investors did nothing wrong (no figure; a plain painted line)",
 72: "PLAN 4F: NEXT: V · WHAT WAS FOUND",
 73: "PLAN 5A: a RECREATION page of the first report (31 May 1992) with the sentence highlighted",
 74: "PLAN 5B: PROBLEM EXPOSURE ₹3,542.79 CRORE · JUL 1992: a ledger of its three parts (₹1,967.84 + ₹1,470.12 + ₹104.83)",
 75: "PLAN 5B: buckets paid out, an EMPTY strongbox in return",
 76: "PLAN 5B: NOT A PROFIT · NOT THE FALL IN PRICES (struck-through words)",
 77: "PLAN 5B: ≈ $1.2 BILLION · AT ₹28.56 PER $ · JUL 1992 · COMPUTED",
 78: "PLAN 5C: SPECIAL COURT ACT · 18 AUG 1992 (deemed 6 Jun 1992) · OFFENCES 1 APR 1991 – 6 JUN 1992",
 79: "PLAN 5C: 32 CBI CASES",
 80: "PLAN 5D: the RBI's ledger kept by hand (a ledger, a pen); gross ₹4,024.45 CRORE (29 APR 1993) on a tag",
 81: "PLAN 5D: a painted NO PARKING bay on the roof (the committee's picture), labelled as its words",
 82: "PLAN 5D: a fine slip on the bay",
 83: "PLAN 5D: 'had no inkling' (the committee's words) on a tag",
 84: "PLAN 5E: COURT OUTCOMES ONLY: SEP 1999 · SPECIAL COURT: CONVICTED (MARUTI UDYOG FUNDS, ≈ ₹39 CRORE)",
 85: "PLAN 5E: 31 DEC 2001 · DIED, APPEAL PENDING",
 86: "PLAN 5E: 14 JAN 2003 · SUPREME COURT, 2–1: CONVICTION CONFIRMED (no photo, no adjectives)",
 87: "PLAN 5F: a slow calendar vs a fast valve (punishment slow, plumbing fast)",
 88: "PLAN 6A: stub C uncapped: SEBI ACT · 4 APR 1992 · IN FORCE FROM 30 JAN 1992",
 89: "PLAN 6A: 19 DAYS BEFORE the 23 Apr 1992 report, on a day strip",
 90: "PLAN 6B: valves fitted to the bank pipes",
 91: "PLAN 6B: a valve closed: NO BANK-TO-BANK READY FORWARDS IN DATED SECURITIES · FROM 22 JUN 1992 · RBI",
 92: "PLAN 6B: every deal through the RBI's SGL ledger",
 93: "PLAN 6B: PAY ONLY AFTER THE TRANSFER FORM · BROKER ONLY BRINGS THE PARTIES TOGETHER",
 94: "PLAN 6B: the ledger becomes a meter (computerised SGL, Bombay PDO, 1992)",
 95: "PLAN 6B: A CENTRAL DEPOSITORY (the committee's recommendation, 29 Apr 1993)",
 96: "PLAN 6C: IN THE YEARS AFTER: NSE SCREEN TRADING · NOV 1994",
 97: "PLAN 6C: DELIVERY VERSUS PAYMENT · JUL 1995: a coupled valve where box and water move together",
 98: "PLAN 6C: CLEARING CORPORATION · DEPOSITORIES · DEMAT (1996) · NO NEW CARRY-FORWARD POSITIONS (2 JUL 2001)",
 99: "PLAN 6C: a tag pointing to the share-buying film (L034)",
 100: "PLAN 6D: three lesson tags laid out pale",
 101: "PLAN 6D: lesson 1 lit (ASK WHERE THE MONEY COMES FROM: re-word if it repeats the voice)",
 102: "PLAN 6D: lesson 2 lit",
 103: "PLAN 6D: lesson 2's sub lit",
 104: "PLAN 6D: lesson 3 lit (CAS)",
 105: "PLAN 6E: limits: hindsight",
 106: "PLAN 6E: reforms reduce risk",
 107: "PLAN 6E: PAST RESULTS DO NOT PREDICT FUTURE RETURNS · FOR EDUCATION ONLY · NOT FINANCIAL ADVICE",
 108: "PLAN finale: the lift-off to the whole world; 1A's tube glints",
 109: "PLAN finale: the whole roofscape, the stream in every gutter",
}
doc = json.load(open(P))
ref = json.load(open(V))
rl = {l["id"]: l for t in ref["takes"] for l in t["lines"]}
n = 0
for t in doc["takes"]:
    for l in t["lines"]:
        r = rl[l["id"]]
        assert (l["text"], l["spoken"], l["gap_after"]) == (r["text"], r["spoken"], r["gap_after"]), l["id"]
        if l["id"] in H:
            l["hero"], l["typed"] = H[l["id"]]
        else:
            l["hero"], l["typed"] = PLAN[l["id"]], ""
        n += 1
assert n == len(rl) == 109
json.dump(doc, open(P, "w"), indent=1, ensure_ascii=False)
print("hero / typed written for", n, "lines")
