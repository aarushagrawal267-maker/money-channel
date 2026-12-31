"""Stage 3: hero / typed of lines 48-74 (chapters IV-V) of films/L038_maruti_800/script.json, as chapters/ch04.py and
ch05.py build them (stage 1's PLAN notes replaced). Asserts id / text / spoken / gap_after of ALL lines unchanged against the
voiced copy (scratchpad/L038/script_voiced.json, or tools/long_film/L038/script_voiced.json). Lines outside 48-74 are not
touched. Quotes on typed RECREATION cards are described, not copied (make_beats flags a typed phrase that is also spoken).
Then run: python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L038_maruti_800"""
import json, pathlib, sys
P = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L038_maruti_800") / "script.json"
V = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L038/script_voiced.json")
if not V.exists():
    V = pathlib.Path(__file__).resolve().parent / "script_voiced.json"
H = {
 48: ("4A: two pine kit crates ride up off the belt; CKD KIT / FROM: JAPAN / TO: GURGAON stencilled on 'kits' / 'Japan' / 'Gurgaon'; the second crate's lid slides off on 'assembled' (generic parts)",
      "ASSEMBLED FROM KITS · CKD KIT · FROM: JAPAN · TO: GURGAON · CKD = COMPLETELY KNOCKED-DOWN · DEC 1983 ONWARD / AUTOCAR PROFESSIONAL / 15 AUG 2022 · PLAN PERIOD / 1983–88 · YEAR 1 ... YEAR 5"),
 49: ("4A: Bhargava's own words on the phased plan typed on a RECREATION card on 'phased', the '93 percent' line marked on 'year by year'; the plan's five year slats light",
      "R. C. BHARGAVA · RECREATION · [his words, Autocar Professional, 2022: the phased programme, about 93 percent within five years] · AUTOCAR PROFESSIONAL · 14 AUG 2022 · HIS WORDS / NOT A MEASURED SHARE"),
 50: ("4B: three supplier bays send roller feeder lanes down to the main belt one by one on 'parts makers', boxes riding them; Maruti Suzuki's 2008 words lit on 'helped'",
      "THE PARTS MAKERS · IN MARUTI SUZUKI'S WORDS · “SET UP AND NURTURED BY MARUTI SUZUKI” · MARUTI SUZUKI / PRESS RELEASE / 13 DEC 2008 · ILLUSTRATION · PARTS ON FEEDER LANES"),
 51: ("4B: BHARAT SEATS 14.81% on 'Bharat', SKH METALS 37.03% on 'Metals', JAY BHARAT MARUTI 29.28% on 'partners': Maruti's stakes as of 31 Mar 2026",
      "BHARAT SEATS / INCORPORATED 1986 / MARUTI'S STAKE / 14.81% · SKH METALS / INCORPORATED 1986 / 37.03% · JAY BHARAT MARUTI / INCORPORATED 1987 / 29.28% · AS OF 31 MAR 2026 · ANNUAL REPORT 2025-26 · YEAR: FROM THE CIN"),
 52: ("4C: arrives pushed in on a pegboard: 225 pegs hung on 'two hundred'; ≈ 225 lands; MANY: LISTED COMPANIES on 'listed'",
      "THE SUPPLIER BASE · ≈ 225 · VENDORS / DEC 2008 · MARUTI SUZUKI / 13 DEC 2008 · MANY: LISTED COMPANIES · DEC 2008 / 25 YEARS IN · MARUTI SUZUKI / PRESS RELEASE"),
 53: ("4C: pulls back as the second board, same scale, takes 450 pegs on 'four hundred': 450+ lands",
      "450+ · FY2025-26 · TIER-I (DIRECT) SUPPLIERS · SOURCE / FY2025-26 · ANNUAL REPORT 2025-26 · 1 PEG = 1 SUPPLIER · SAME SCALE ON BOTH BOARDS · COUNTS AS EACH SOURCE GIVES THEM"),
 54: ("4D: a tray of 100 ₹1 coins: 91 turn brass on 'ninety-one'; 91.06% lands",
      "BOUGHT IN INDIA · 91.06% · OF INPUTS BY VALUE, SOURCED / DIRECTLY FROM WITHIN INDIA · FY2025-26 / ANNUAL REPORT 2025-26 · FY2024-25: 94.36% · LOWER IN FY2025-26: / “LARGELY ON ACCOUNT OF EVs” · 1 COIN = ₹1 OF EVERY ₹100 OF INPUTS"),
 55: ("4D: the 2008 claim attributed to Maruti lit on 'global'; arrows from India's parts makers to Maruti and other carmakers (illustration)",
      "MARUTI SUZUKI / ON THE 1990s · “…BECAME THE FOUNDATION FOR / GLOBAL CAR COMPANIES AS WELL.” · PRESS RELEASE / 13 DEC 2008 · INDIA'S PARTS MAKERS · MARUTI · OTHER CARMAKERS · ILLUSTRATION / GENERIC SHAPES"),
 56: ("4E: a steel container rides in; EXPORT stamped on 'export'; OVER $20 BILLION lands on 'twenty' (each year; the whole industry)",
      "COMPONENT EXPORTS · AUTO COMPONENTS · EXPORT · OVER $20 BILLION · EACH YEAR · IN COMPONENT EXPORTS · INDIA'S WHOLE COMPONENT INDUSTRY · NOT MARUTI ALONE · BHARGAVA / AUTOCAR PROFESSIONAL / 15 DEC 2023"),
 57: ("4E: service pins pop up between big-city circles on 'service' (an illustration, not a map)",
      "SERVICE STATIONS · BEYOND THE CITIES / FOR 800 OWNERS · AUTOCAR PROFESSIONAL / 14 AUG 2022 · LARGE CITY · SERVICE STATION · ILLUSTRATION / NOT A MAP"),
 58: ("4F: a vertical 0-100% gauge; a firebrick dot lands at ≈ 83% on 'eighty-three' (one labelled dot)",
      "MARKET SHARE / PASSENGER CARS · ≈ 83% · ABOUT 1998 · “THREE YEARS AGO” · WARD'S / MAY 2001 · ONE DOT = ONE SOURCE, ONE MEASURE"),
 59: ("4F: three generic rival cars roll up on 'rivals'; a covered car, tag B lit on 'question'; NEXT and the firebrick arrow out LEFT; then the turn: U4, down the bend to J5",
      "NEW RIVALS · GENERIC SHAPES · QUESTION B · STATE-OWNED, THEN / SUZUKI-CONTROLLED: HOW? / ANSWERED IN V · NEXT: V / CONTROL · (U4) STOP IV / THE SUPPLIERS · 91 OF EVERY ₹100 OF INPUTS: BOUGHT IN INDIA · FY2025-26"),
 60: ("5A: 1F's share rack returns (same scale); the SIGNED stamp slams again on 'deal'; '?%' until the slider lands at 26% · 1982 on 'twenty-six'",
      "SUZUKI'S STAKE · SUZUKI'S SHARE OF MARUTI / THE RACK FROM CHAPTER I · SIGNED / SAT 2 OCT 1982 · AGREED 1982: TO 40% WITHIN 5 YEARS · 26% · 1982 · 1982: BHARGAVA / AUTOCAR PROFESSIONAL / 15 DEC 2023"),
 61: ("5A: the slider steps to 40% · 1987 on 'forty' (the 1982 plan block filled), then 50% · 1992 on 'fifty'; EQUAL PARTNERS lit on 'equal'",
      "40% · 1987 · 50% · 1992 · 1987, 1992: AUTOCAR PROFESSIONAL / 4 SEP 2007 · EQUAL PARTNERS · “A 50/50 JOINT VENTURE” · WARD'S / MAY 2001"),
 62: ("5B: a sealed envelope: SEP 1997 on 'ninety-seven', OVER AN APPOINTMENT on 'dispute', ARBITRATION on 'arbitration'; SETTLED / JUN 1998 stamped on 'settled' (no names, no blame)",
      "A DISPUTE, THEN RIVALS · ARBITRATION · SEP 1997 · OVER AN APPOINTMENT · SETTLED · JUN 1998 · SUZUKI / CORPORATE HISTORY"),
 63: ("5B: the share gauge: ≈ 83% (about 1998) and 56.8% lands on 'fifty-six' (2000): two labelled dots, never joined",
      "≈ 83% · ABOUT 1998 · 56.8% · 2000 · PASSENGER CARS / WARD'S / MAY 2001 / DOTS, NOT A TREND LINE"),
 64: ("5B: Bhargava's words typed on a RECREATION card on 'Bhargava'; 'low cost of ownership' marked on 'low', 'access to dealers' on 'access'",
      "R. C. BHARGAVA · RECREATION · [his words, Autocar Professional, 2022: the key differentiators] · AUTOCAR PROFESSIONAL · 14 AUG 2022"),
 65: ("5C: arrives pushed in on the rack at 50%; the 50% line turns firebrick on 'majority'; the slider crosses to 54.2% · MAY 2002 on 'fifty-four'; the rights-issue card lit on 'rights'",
      "CONTROL · MAJORITY: OVER 50% · 54.2% · MAY 2002 · RIGHTS ISSUE / MAY 2002 · ₹400 CRORE · THE GOVERNMENT RENOUNCED ITS RIGHTS · 54.2%, ₹400 CRORE, PREMIUM: SUZUKI GLOBAL NEWS / 16 MAY 2002 · RENOUNCED: ECONOMIC SURVEY 2002-03"),
 66: ("5C: pulls back; the tag CONTROL PREMIUM ₹1,000 CRORE swings, lit on 'one thousand'",
      "CONTROL PREMIUM · ₹1,000 CRORE · PAID TO THE GOVERNMENT"),
 67: ("5D: a share certificate drawn in code (RECREATION, source words only): JUNE 2003 on 'June', ₹125 A SHARE on 'one hundred'; 27.5% of the equity on 'sold'; the 2003 bundle leaves the government's tray on 'public'",
      "THE PUBLIC OFFER · MARUTI UDYOG LIMITED · OFFER FOR SALE · JUNE 2003 · FINAL OFFER PRICE · ₹125 A SHARE · RECREATION / WORDS FROM THE SOURCES · 27.5% OF THE EQUITY / ECONOMIC SURVEY 2003-04 · PRICE, DEMAND: BUSINESS TODAY / 30 NOV 2006 · THE GOVERNMENT'S SHARES / NOT TO SCALE · THE PUBLIC · 2003 · 2006 · 2007"),
 68: ("5D: OVERSUBSCRIBED 10.68× stamped on 'ten'",
      "OVERSUBSCRIBED · 10.68×"),
 69: ("5D: TWO TRANCHES lit and bracketed on 'two'; the 2006 bundle leaves on 'rest'",
      "TWO TRANCHES · BOUGHT BY FINANCIAL INSTITUTIONS / UNI / 10 MAY 2007"),
 70: ("5E: 10.27% · THU 10 MAY 2007 · ₹2,360 CRORE land on 'ten'; the 2007 bundle leaves the empty tray on 'went'; THE GOVERNMENT's plate slides off on 'left'",
      "THE LAST SHARES · THE GOVERNMENT'S SHARES · 10.27% · THU 10 MAY 2007 · ₹2,360 CRORE · TO 32 FINANCIAL INSTITUTIONS · UNI / 10 MAY 2007 / WARD'S / MAY 2007 · THE JOINT-VENTURE PARTNERS · SUZUKI · THE GOVERNMENT · GOVERNMENT EXITS"),
 71: ("5E: the plate MARUTI UDYOG LIMITED is rolled over and stencilled with the new name on 'renamed'",
      "MARUTI UDYOG / LIMITED → MARUTI SUZUKI / INDIA LIMITED (a two-line plate) · RENAMED · 2007 · SUZUKI / CORPORATE HISTORY · AUTOCAR PROFESSIONAL / 4 SEP 2007"),
 72: ("5F: the rack with every step: 58.53% · 31 MAR 2026 lands on 'fifty-eight'",
      "THE STAKE LADDER · 1982–2026 · 58.53% · 31 MAR 2026 · 1982 · 1987 · 1992 · 2002 · 2026 · 31 MAR 2026: MARUTI SUZUKI / ANNUAL REPORT 2025-26 · (tag B)"),
 73: ("5F: QUESTION B answered: a NEW covered car B uncovered on 'step', ringed on 'agreement'; the answer card lit; the 20-year bracket on 'twenty'",
      "QUESTION B · ANSWER: IN AGREED STEPS · 26% · 40% · 50% · 54.2% · ≈ 20 YEARS / OCT 1982 – MAY 2002 / COMPUTED"),
 74: ("5F: NEXT lit on 'little'; the firebrick arrow out RIGHT; then the turn: U5, down the bend to J6",
      "NEXT: VI / THE END OF THE CAR · (U5) STOP V / CONTROL · 26% · 40% · 50% · 54.2% · 58.53% · THE GOVERNMENT LEFT IN 2007"),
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
assert n == len(H) == 27 and len(rl) == 96
json.dump(doc, open(P, "w"), indent=1, ensure_ascii=False)
print("hero / typed written for lines 48-74:", n)
