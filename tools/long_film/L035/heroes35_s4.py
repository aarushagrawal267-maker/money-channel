"""Stage 4 (29 Dec 2026): sets hero / typed of line 75 (the 5E fix) and lines 79-99 of films/L035_infosys/script.json to
what the 5E fix, chapter 6 and the finale build. Asserts id / text / spoken / gap_after of ALL 99 lines unchanged against
scratchpad/L035/script_voiced.json (the voice was built from it) and that nothing outside those lines changes.
    python3 heroes35_s4.py [PROJECT]      then make_beats.py --project PROJECT"""
import copy
import json
import pathlib
import sys

P = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L035_infosys") / "script.json"
FROZEN = json.load(open("/tmp/claude-0/s/304593061043/scratchpad/L035/script_voiced.json"))
H = {
 75: ("5E: outside the grid, FOUNDERS ON THE BOARD on 'board'; the Annual Report 2001's sentence on a short RECREATION slip "
      "(no headcount drawn), its lines printing in on 'founders', 'voluntarily excluded themselves' lit on 'their'; FROM THE "
      "1994, 1998 AND 1999 PLANS on 'three'", "FOUNDERS ON THE BOARD · ANNUAL REPORT 2001 · (the report's words, "
      "RECREATION) · RECREATION · EXCERPT · FROM THE 1994, 1998 AND 1999 PLANS"),
 79: ("6A: P01 tipped in (INFOSYS, BENGALURU · 2013); MARKET VALUE · 24 AUG 2021: $100 BILLION lands on 'hundred'; four "
      "paper pennants, the fourth turning coral on 'fourth': THE 4TH INDIAN COMPANY; the chain re-tagged 2021",
      "INFOSYS, BENGALURU · 2013 · PHOTO: RAJEEV RAJAGOPALAN · CC BY 2.0 · MARKET VALUE · 24 AUG 2021 · $100 BILLION · 1 · "
      "2 · 3 · 4 · THE 4TH INDIAN COMPANY · BUSINESS TODAY · 24 AUG 2021 · 2021"),
 80: ("6A: FY2025-26 · YEAR TO 31 MAR 2026: ₹1,78,650 CRORE lands on 'one', $20,158M on 'twenty point'; a paper strip "
      "(= revenue); the chain re-tagged 2026", "FY2025-26 · YEAR TO 31 MAR 2026 · ₹1,78,650 CRORE · $20,158M · REVENUE · "
      "THE STRIP = REVENUE · THE CORAL SLIP = PROFIT · 2026"),
 81: ("6A: the coral slip (= profit, to scale) set down on the strip on 'Profit'; PROFIT ₹29,474 CRORE on 'twenty-nine'",
      "PROFIT · ₹29,474 CRORE · INFOSYS RESULTS FOR FY2025-26 · 23 APR 2026"),
 82: ("6B: REVENUE GROWTH · CONSTANT CURRENCY: FY2025-26: 3.1% marked on 'slowed'; a paper slider pulled along the slot "
      "to 1%-2% on 'one': GUIDANCE FOR FY2026-27 / FORECAST OF 23 OCT 2026", "REVENUE GROWTH · CONSTANT CURRENCY · "
      "INFOSYS · 23 APR 2026 · FY2025-26: 3.1% · 0% · 1% · 2% · 3% · 4% · 1%–2% · GUIDANCE FOR FY2026-27 · FORECAST OF 23 "
      "OCT 2026 · INFOSYS"),
 83: ("6B: MARKET VALUE · AS OF 28 DEC 2026 (on 'twenty-eighth'): ≈ ₹4.43 LAKH CRORE lands on 'four'",
      "MARKET VALUE · AS OF 28 DEC 2026 · ≈ ₹4.43 LAKH CRORE · COMPUTED FROM THE NSE CLOSE AND THE SHARE COUNT"),
 84: ("6B: IN US$ · ONE SCALE: AREA = VALUE: the 2021 square printed on 'dollars', the coral 2026 square dropped onto its "
      "corner on 'less'", "IN US$ · ONE SCALE: AREA = VALUE · $100B · 24 AUG 2021 · ≈ $47.4B · 28 DEC 2026 · AT ₹93.50 "
      "PER $ · ECB · COMPUTED"),
 85: ("6C: PAST RETURNS ≠ FUTURE RETURNS (a coral tag); flap B (1993 · THE FIRST PUBLIC ISSUE / 100 SHARES: ₹ ?) lit and "
      "ringed on 'hundred'; 3D's bundle returns: 100 SHARES / ₹9,500 · 1993", "PAST RETURNS ≠ FUTURE RETURNS · B · 1993 · "
      "THE FIRST PUBLIC ISSUE · 100 SHARES: ₹ ? · OPEN QUESTION B · ANSWERED · SHARE CERTIFICATE · EXAMPLE · ₹10 SHARES · "
      "100 SHARES · ₹9,500 · 1993"),
 86: ("6C: a paper staircase, one step per bonus or the split, built step by step from 'bonus' to 'became'; 1,02,400 "
      "SHARES on 'one lakh'", "FY94* · '97 · '99 · '00 · '04 · '06 · '14 · '15 · '18 · 1,02,400 · SHARES · EACH STEP: A "
      "BONUS OR THE SPLIT · ×2 ('04: ×4) · *FY1994 BONUS: SECOND-HAND · INFOSYS FAQ"),
 87: ("6C: the flap opens on 'eleven': ≈ ₹11.2 CRORE; PRICE ONLY · COMPUTED · NOMINAL ₹ / AT THE 28 DEC 2026 CLOSE: "
      "₹1,093.30", "≈ ₹11.2 CRORE · PRICE ONLY · COMPUTED · NOMINAL ₹ · AT THE 28 DEC 2026 CLOSE: ₹1,093.30"),
 88: ("6C: A SURVIVOR: ONE OF THE FEW on 'survivor's', MOST 1993 ISSUES DID NOT on 'most'",
      "A SURVIVOR: ONE OF THE FEW · MOST 1993 ISSUES DID NOT"),
 89: ("6C: MARKET VALUE: $100B · AUG 2021 / → ≈ $47.4B · 28 DEC 2026 on 'fell'; ≈ 35% FALL on 'thirty-five'",
      "MARKET VALUE: $100B · AUG 2021 · → ≈ $47.4B · 28 DEC 2026 · ≈ 35% FALL · 16 JAN → 28 DEC 2026 · NSE CLOSES · "
      "COMPUTED"),
 90: ("6D: 1C's YOU CAN COPY flap returns and opens on 'take'; four lesson cards are pulled out from under it",
      "? · YOU CAN COPY · OPENED AT STOP VI · FOUR LESSONS · FOR EDUCATION ONLY · NOT FINANCIAL ADVICE"),
 91: ("6D: card 1 lit on 'One': OWNERSHIP, SHARED; 5E's grid in small, 99 squares turning coral on 'ownership'",
      "1 · OWNERSHIP, · SHARED · STAFF OPTIONS FROM 1994 · OFFERED TO 99 OF 100 · 2001"),
 92: ("6D: card 2 lit on 'Two': PATIENCE; 12 YEARS on 'Twelve', 23 YEARS on 'Twenty-three', year tabs pulled out",
      "2 · PATIENCE · ONE TAB = ONE YEAR · 12 YEARS · TO THE 1993 ISSUE · 23 YEARS · TO $1 BILLION · FY2004"),
 93: ("6D: card 3 lit on 'Three': OPEN BOOKS; 5B's ledger in small opening on 'open'",
      "3 · OPEN BOOKS · US GAAP · FROM FY1995 · QUARTERLY AUDITS · FY1998"),
 94: ("6D: card 4 lit on 'Four': A SKILL, SOLD ABROAD; 4B's disc in small, its wedge lifting on 'bigger'",
      "4 · A SKILL, · SOLD ABROAD · 82% OF REVENUE FROM · NORTH AMERICA · FY1999"),
 95: ("6E: 1C's YOU CAN'T COPY flap opens on 'copy'; TIMING on 'timing': a lifebuoy dropped on 'reforms', a punched card "
      "punched on 'Y', a paper globe on 'internet'", "? · YOU CAN'T COPY · OPENED AT STOP VI · THE LIMITS · ALL ₹ FIGURES "
      "NOMINAL · TIMING · THE 1991 REFORMS · Y2K · INTERNET BOOM"),
 96: ("6E: SURVIVORSHIP on 'most': fifty small cards turn face down, one left lit on 'this' (FEW GET THIS FAR)",
      "SURVIVORSHIP · FEW GET THIS FAR · ILLUSTRATION · NOT A COUNT"),
 97: ("6F: THE PAST IS NO FORECAST; a card printed with the fold-out beside the next card face down, which turns over on "
      "'future': '?'; NOT A RECOMMENDATION stamped on 'not'; F.DISCLAIMER; the arrow out left; then the turn onto U6 and "
      "the lift-off", "THE PAST IS NO FORECAST · 1981–2026 · PRINTED · NEXT · ? · NOT A RECOMMENDATION · FOR EDUCATION "
      "ONLY · NOT FINANCIAL ADVICE · NOT AFFILIATED WITH INFOSYS · ALL ₹ FIGURES NOMINAL · STOP VI · TODAY · SHARE IT · BE "
      "PATIENT · OPEN THE BOOKS · THE TIMING CAN'T BE COPIED"),
 98: ("FINALE: the whole fold-out, 6-54 % across (the end screen); 1A's stopwatch and ₹10,000 glow on 'Ten', 1F's forty "
      "squares on 'savings'; above it 1981 · ₹10,000 and HER SAVINGS · HER ACCOUNT, 2024; the closing rows",
      "1981 · ₹10,000 · HER SAVINGS · HER ACCOUNT, 2024 · FOR EDUCATION ONLY · NOT FINANCIAL ADVICE · NOT AFFILIATED WITH "
      "INFOSYS"),
 99: ("FINALE: 5D's staff dots and 5E's grid glow on 'shared'; 1B's dots on 'people', where THE CHAIN, at the end of the "
      "strip, is joined by seven more figures; the right 40 % empty (end screen)", "≈ 270 STAFF DOLLAR MILLIONAIRES · APR "
      "2000"),
}
IDS = set(H)
doc = json.load(open(P))
before = copy.deepcopy(doc)
fro = {l["id"]: l for t in FROZEN["takes"] for l in t["lines"]}
n = 0
for t in doc["takes"]:
    for l in t["lines"]:
        f = fro[l["id"]]
        assert (l["id"], l["text"], l["spoken"], l["gap_after"]) == (f["id"], f["text"], f["spoken"], f["gap_after"]), l["id"]
        if l["id"] in H:
            l["hero"], l["typed"] = H[l["id"]]
        n += 1
assert n == 99 and IDS == {75} | set(range(79, 100))
old = {l["id"]: l for t in before["takes"] for l in t["lines"]}
for t in doc["takes"]:
    for l in t["lines"]:
        o = old[l["id"]]
        for k in l:
            if k in ("hero", "typed") and l["id"] in IDS:
                continue
            assert l[k] == o[k], (l["id"], k)
assert {k: v for k, v in doc.items() if k != "takes"} == {k: v for k, v in before.items() if k != "takes"}
json.dump(doc, open(P, "w"), indent=1, ensure_ascii=False)
print("hero / typed of lines 75 and 79-99 set;", n, "lines checked")
