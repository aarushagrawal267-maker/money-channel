"""Stage 3 (29 Dec 2026): sets hero / typed of lines 50-78 of films/L035_infosys/script.json to what chapters 4-5 build.
Asserts id / text / spoken / gap_after of ALL 99 lines unchanged against scratchpad/L035/script_voiced.json (the voice was
built from it) and that nothing outside lines 50-78 changes. Then run make_beats.py --project films/L035_infosys."""
import copy
import json
import pathlib

P = pathlib.Path("/home/user/money-channel/films/L035_infosys/script.json")
FROZEN = json.load(open("/tmp/claude-0/s/304593061043/scratchpad/L035/script_voiced.json"))
H = {
 50: ("4A: Infosys's 2004 sentence on a RECREATION page; 'Global Delivery Model' highlighted and INFOSYS'S TERM tagged on "
      "'Global'", "INFOSYS 20-F · FILED 7 MAY 2004 · INFOSYS'S TERM · (Infosys's words, RECREATION) · RECREATION · ONLY THE "
      "PUBLISHED WORDS · A PROJECT · CLIENT SITE · INDIA · ILLUSTRATION · NOT TO SCALE"),
 51: ("4A: a PROJECT card cut by a coral scissors line on 'Split'; its eight parts come apart on 'parts'; 'divide projects "
      "into components' highlighted", "(Infosys's words, RECREATION)"),
 52: ("4A: on 'client's' all eight parts slide AT ONCE: two to the CLIENT SITE card (lit), six to the INDIA card (lit on "
      "'India'); both ping on 'same'; 'at the client site', 'in India', 'simultaneously' highlighted", "(Infosys's words, "
      "RECREATION)"),
 53: ("4B: two paper discs (EACH DISC = 100%): IN INDIA · FY2004, the coral wedge lifts and ≈ 68% lands on 'two'",
      "EACH DISC = 100% · IN INDIA · FY2004 · ≈ 68% · OF BILLED PERSON-MONTHS · 68.1% · INFOSYS 20-F · 7 MAY 2004"),
 54: ("4B: NORTH AMERICA · FY1999: the wedge lifts and 82% lands on 'eighty-two'",
      "NORTH AMERICA · FY1999 · 82% · OF REVENUE · INFOSYS 20-F · 17 MAY 1999"),
 55: ("4C: REVENUE · US$ · ONE SCALE: the camera pushes in on the small FY1994 bar; $9.5M (UNAUDITED, RESTATED) lands on "
      "'nine'; the chain re-tagged 1994", "REVENUE · US$ · ONE SCALE · FY1994, FY1998: PROSPECTUS · 11 MAR 1999 · FY1999: "
      "20-F · 17 MAY 1999 · $9.5M · UNAUDITED, RESTATED · FY1994 · FY1998 · FY1999 · 1994"),
 56: ("4C: pull back as the FY1998 bar rises on one scale: $68M on 'sixty-eight'", "$68M"),
 57: ("4C: IT PROFESSIONALS (NOT ALL STAFF), ONE DOT = ONE PERSON: ≈ 480 (FY1994) printed on 'four hundred', ≈ 2,200 "
      "(FY1998) on 'two thousand'", "IT PROFESSIONALS · NOT ALL STAFF · ONE DOT = ONE PERSON · ≈ 480 · ≈ 2,200 · FY1994 · "
      "FY1998 · INFOSYS PROSPECTUS · 11 MAR 1999"),
 58: ("4C: the coral FY1999 bar rises: $121M on 'hundred'", "$121M"),
 59: ("4D: PART OF IT: TIMING; Y2K (coral) on 'Y two K'; FIXING OLD SYSTEMS / BEFORE 2000 on 'fixing'; a generic punched "
      "card punched hole by hole; a tear-off calendar flips 1999 -> 2000 on 'new century'",
      "PART OF IT: TIMING · Y2K · FIXING OLD SYSTEMS · BEFORE 2000 · 'YEAR 2000 CONVERSION PROJECTS' · AS INFOSYS'S FILINGS "
      "NAME THE WORK · A GENERIC PUNCHED CARD · ILLUSTRATION · 1999 · 2000"),
 60: ("4E: Y2K WORK · SHARE OF EACH YEAR'S REVENUE: the FY1998 coral slip set down, 23.3% on 'quarter', a pencilled 'a "
      "quarter' tick at 25%", "Y2K WORK · SHARE OF EACH YEAR'S REVENUE · EACH BAR = THAT YEAR'S REVENUE · FY1998 · 23.3% · "
      "a quarter · INFOSYS PROSPECTUS (NASDAQ) · 11 MAR 1999 · FY2000 · INFOSYS 20-F · FY2000 · FILED 3 MAY 2000"),
 61: ("4E: the FY2000 slip and 6.3% on 'six', a coral pencil line from one slip's end to the other; 'helped, then faded' "
      "pencilled on 'helped'", "6.3% · helped, then faded"),
 62: ("4F: a paper disc THE COMPANY cut into slices that move apart on 'owned'; WHO OWNED IT? on 'who'; NEXT: V · THE SHARE; "
      "the coral arrow out left; the turn (U4, J5)", "THE COMPANY · ALL ITS SHARES · A PICTURE · WHO OWNED IT? · NEXT: V · "
      "THE SHARE"),
 63: ("5A: 1994 (coral) on 'ninety-four'; the prospectus's sentence on a RECREATION clipping, 'one of the first employee "
      "stock option plans in India' lit on 'one'", "1994 · INFOSYS PROSPECTUS (NASDAQ) · 11 MAR 1999 · (the prospectus's "
      "words, RECREATION) · RECREATION · EXCERPT · STOCK OPTION · FOR EMPLOYEES · SEP 1994 · GENERIC · AN EXAMPLE · PRICE "
      "PER SHARE · YEAR 1 ... YEAR 5"),
 64: ("5A: a generic option certificate: ₹100 lands in its price box on 'hundred', SUBSTANTIALLY / BELOW MARKET on 'below', "
      "five vesting tabs tear away from 'vesting', FIVE-YEAR VESTING on 'five'", "₹100 · SUBSTANTIALLY · BELOW MARKET · "
      "FIVE-YEAR VESTING"),
 65: ("5A: seven paper-doll founders outside the certificate, lit; a coral dashed border round the plan and FOUNDERS NOT "
      "ELIGIBLE · 1999 PROSPECTUS on 'not'", "FOUNDERS NOT ELIGIBLE · 1999 PROSPECTUS · 11 MAR 1999"),
 66: ("5B: a ledger opens on 'also'; FROM FY1995 on 'ninety-five'; US GAAP stamped on 'accounting'; the prospectus's "
      "excerpt on a RECREATION page ('one of the first public Indian companies' on 'one')",
      "HOW IT REPORTED · FROM FY1995 · A LEDGER · ILLUSTRATION · LEDGER · US GAAP · PROSPECTUS · 11 MAR 1999 · (the "
      "prospectus's words, RECREATION) · RECREATION · EXCERPT"),
 67: ("5B: QUARTERLY AUDITS · FROM FY1998 on 'ninety-eight'; tabs Q1-Q4 slide out on 'every'; 'quarterly audited "
      "Indian financial statements in fiscal 1998' lit", "QUARTERLY AUDITS · FROM FY1998 · Q1 · Q2 · Q3 · Q4"),
 68: ("5C: P02 tipped in (A LATER PHOTO); a listing ticket punched on 'ninety-nine': NASDAQ · LISTED / 11 MAR 1999 / $34 PER "
      "ADS / 2 ADS = 1 SHARE (THEN); the chain re-tagged 1999", "NASDAQ MARKETSITE, NEW YORK · A LATER PHOTO · PHOTO: "
      "BFISHADOW · CC BY 2.0 · NASDAQ · LISTED · 11 MAR 1999 · $34 PER ADS · 2 ADS = 1 SHARE (THEN) · MARCH 1999 · ADS PRICE · "
      "OFFER $34 · $30 ... $50 · 1999"),
 69: ("5C: the FY1999 20-F letter's sentence on a RECREATION page; the 20-F's words lit as the voice reads them",
      "INFOSYS 20-F · 17 MAY 1999 · (the 20-F's words, RECREATION) · RECREATION · ITS LETTER"),
 70: ("5C: $70.38M (RAISED · 2.07M ADS) on 'seventy'; the March 1999 range slip set down on 'never' beside the coral OFFER "
      "$34 line: HIGH $50.00, LOW $37.375", "$70.38M · RAISED · 2.07M ADS · INFOSYS 20-F · 17 MAY 1999 · HIGH $50.00 · LOW "
      "$37.375"),
 71: ("5D: ≈ 270 coral dots light among ≈ 5,390 staff dots on 'two hundred' (ONE DOT = ONE PERSON); the camera pushes in "
      "among the dots; the letter's second sentence prints in; 1D's flap C laid out (lit after the line: OPEN QUESTION C · "
      "ANSWERED); the chain re-tagged 2000",
      "C · APRIL 2000 · THE STAFF · OPEN QUESTION C · ANSWERED · ≈ 270 IN CORAL · 11 APR 2000 · "
      "OF ≈ 5,390 STAFF · 31 MAR 2000 · ONE DOT = ONE PERSON · LETTER TO THE SHAREHOLDERS · 11 APR 2000 · (Infosys's words, "
      "RECREATION) · RECREATION · EXCERPT · 20-F · 3 MAY 2000 · 2000"),
 72: ("5D: pull back; flap C lit and ringed (≈ 270 DOLLAR MILLIONAIRES); 'a huge success' lit on 'huge' on the letter's "
      "RECREATION page; flap C opens on 'plan': THE STOCK OFFER PLAN",
      "≈ 270 DOLLAR MILLIONAIRES · THE STOCK OFFER PLAN · (Infosys's words, RECREATION)"),
 73: ("5D: ATTRITION · FY2000 · 9.2% on 'nine'", "9.2% · ATTRITION · FY2000 · THE SAME LETTER · 11 APR 2000"),
 74: ("5E: OPTIONS OFFERED · MAR 2001: 9,767 OF 9,831 on 'ninety-nine'; a 10 x 10 grid of paper squares, 99 turn coral; a "
      "coral border drawn round it on 'offered'; the chain re-tagged 2001", "OPTIONS OFFERED · MAR 2001 · 9,767 OF 9,831 · "
      "EMPLOYEES · ≈ 99.3% · COMPUTED · ANNUAL REPORT 2000-01 · FILED 4 MAY 2001 · ONE SQUARE = 1% OF EMPLOYEES · 2001"),
 75: ("5E: six paper-doll founders outside the grid, lit on 'founders'; FOUNDERS ON THE BOARD on 'board'; 'VOLUNTARILY "
      "EXCLUDED THEMSELVES' (their words) / FROM THE 1994, 1998 AND 1999 PLANS / ANNUAL REPORT 2001 on 'by'",
      "FOUNDERS ON THE BOARD · 'VOLUNTARILY EXCLUDED THEMSELVES' · FROM THE 1994, 1998 AND 1999 PLANS · ANNUAL REPORT 2001"),
 76: ("5F: REVENUE · US$ · ONE SCALE: FY1999 $121.0M; the coral FY2004 bar rises past a printed $1 BILLION line on 'passed': "
      "$1,062.6M and PAST $1 BILLION on 'billion'; 23 YEARS (COMPUTED) as 23 year tabs pull out on 'twenty-three'; the "
      "chain re-tagged 2004", "REVENUE · US$ · ONE SCALE · $121.0M · $1 BILLION · FY1999 · FY2004 · INFOSYS 20-F · FY2004 · "
      "FILED 7 MAY 2004 · $1,062.6M · PAST $1 BILLION · 23 YEARS · COMPUTED · 1981–2004 · ONE TAB = ONE YEAR · 2004"),
 77: ("5F: the 20-F's words on a RECREATION page, 'a one-time incentive payment to employees' lit on 'one-time'; ≈ $23 MILLION "
      "· PROVIDED FOR IT / IN FY2004 on 'twenty-three'", "INFOSYS 20-F · 7 MAY 2004 · (the 20-F's words, RECREATION) · "
      "RECREATION · ITS WORDS · ≈ $23 MILLION · PROVIDED FOR IT · IN FY2004"),
 78: ("5F: NEXT: VI · TODAY on 'More'; the coral arrow out right; the turn (U5, J6)", "NEXT: VI · TODAY"),
}
doc = json.load(open(P))
before = copy.deepcopy(doc)
fro = {l["id"]: l for t in FROZEN["takes"] for l in t["lines"]}
n = 0
for t in doc["takes"]:
    for l in t["lines"]:
        f = fro[l["id"]]
        assert (l["text"], l["spoken"], l["gap_after"]) == (f["text"], f["spoken"], f["gap_after"]), l["id"]
        if l["id"] in H:
            l["hero"], l["typed"] = H[l["id"]]
        n += 1
assert n == 99 and set(H) == set(range(50, 79))
old = {l["id"]: l for t in before["takes"] for l in t["lines"]}
for t in doc["takes"]:
    for l in t["lines"]:
        o = old[l["id"]]
        for k in l:
            if k in ("hero", "typed") and 50 <= l["id"] <= 78:
                continue
            assert l[k] == o[k], (l["id"], k)
assert {k: v for k, v in doc.items() if k != "takes"} == {k: v for k, v in before.items() if k != "takes"}
json.dump(doc, open(P, "w"), indent=1, ensure_ascii=False)
print("hero / typed of lines 50-78 set;", n, "lines checked")
