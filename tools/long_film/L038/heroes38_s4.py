"""Stage 4: hero / typed of lines 75-96 (chapter VI and the finale) of films/L038_maruti_800/script.json, as chapters/ch06.py
and chapters/finale.py build them (stage 1's PLAN notes replaced). Asserts id / text / spoken / gap_after of ALL lines unchanged
against the voiced copy (scratchpad/L038/script_voiced.json, or tools/long_film/L038/script_voiced.json). Lines outside 75-96
are not touched. Quotes on typed RECREATION cards are described, not copied (make_beats flags a typed phrase that is also
spoken). Then run: python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L038_maruti_800"""
import json, pathlib, sys
P = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L038_maruti_800") / "script.json"
V = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L038/script_voiced.json")
if not V.exists():
    V = pathlib.Path(__file__).resolve().parent / "script_voiced.json"
H = {
 75: ("6A: Autocar India's own sentence (13 Feb 2010) typed on a RECREATION card on 'Autocar', its aspirations line marked on 'aspirations' and its Alto line on 'Alto'; the 800 parked, the Alto rolls up off the belt on 'sibling'; a firebrick arrow BUYERS on 'pulling'",
      "2010 · LOSING POPULARITY · AUTOCAR INDIA STAFF · RECREATION · [Autocar India's words, 13 Feb 2010: the 800 lost popularity; buyer aspirations; its sibling] · AUTOCAR INDIA · 13 FEB 2010 · MARUTI 800 · ALTO · ITS SIBLING · BUYERS · DRAWN CARS ARE GENERIC SHAPES, NOT THE REAL DESIGN"),
 76: ("6A: the tag THE 800 / NOT UPGRADED / FOR BS IV NORMS lit on 'upgrade'; BS IV EMISSION NORMS / APRIL 2010 ONWARD on 'April'; 13 city tiles (an illustration): their little cars drive out on 'left'; 13 BIG CITIES lands on 'thirteen'",
      "THE 800 · NOT UPGRADED · FOR BS IV NORMS · BS IV EMISSION NORMS / APRIL 2010 ONWARD · 13 BIG CITIES · 800 SALES STOPPED THERE · ILLUSTRATION · 1 TILE = 1 CITY · NOT A MAP · NOT UPGRADED: AUTOCAR INDIA / 13 FEB 2010 · 13 CITIES FROM APRIL 2010: PTI / 14 DEC 2023"),
 77: ("6B (pushed in low on the line): the tag THE LAST 800 / SAT 18 JAN 2014 on 'eighteenth' / GURGAON PLANT on 'Gurgaon' / 'FIREBRICK RED' on 'Firebrick' / TO SHILLONG on 'Shillong'; C. V. Raman's words typed on a RECREATION card on 'last'; on 'Firebrick' the courier turns firebrick and the line winds down to a stop",
      "THE LAST 800 · SAT 18 JAN 2014 · GURGAON PLANT · ‘FIREBRICK RED’ · TO SHILLONG · PTI 2023 / DRIVESPARK 2014 · C. V. RAMAN · EXECUTIVE DIRECTOR · RECREATION · [Raman's words, Feb 2014: production stopped completely on 18 January] · JUST-AUTO (PTI) / 10 FEB 2014"),
 78: ("6B (pulled back): the 800's whole run on 1A's scale: 73 trays (2,920 shapes) lit and 29.2 LAKH on 'twenty-nine'; ≈ 2.4 LAKH EXPORTED on 'two point four'",
      "THE WHOLE RUN · 1983–2014 · ONE CAR SHAPE = 1,000 CARS · ONE TRAY = 40,000 CARS · MARUTI 800s MADE, IN ALL · 29.2 LAKH · = 73 TRAYS · DEC 1983 – JAN 2014 · ≈ 2.4 LAKH EXPORTED · 26.8 LAKH SOLD IN INDIA / PTI / 14 DEC 2023"),
 79: ("6B: one year of FY2025-26 sales beside it, 60.6 trays lit with 24,22,713 on 'sales'; = LESS THAN 15 MONTHS on 'fifteen' (computed: about 14.5)",
      "FY2025-26 · ONE YEAR'S SALES · 24,22,713 · = 60.6 TRAYS · FY2025-26 RESULTS / 28 APR 2026 · = LESS THAN 15 MONTHS · OF FY2025-26 SALES / ≈ 14.5 MONTHS / COMPUTED"),
 80: ("6C: question C's covered car, tag lit on 'Why'; Puneet Dhawan's words to AFP typed on 'Buyers' (marked on 'modern'); just-auto's words typed on 'rules' (marked on 're-engineering')",
      "WHY STOP MAKING IT? · PUNEET DHAWAN · DGM (2014) · RECREATION · [his words to AFP, 2014: buyers' wish for a newer car; sales slowing] · TO AFP / DAWN / 9 FEB 2014 · JUST-AUTO, ON THE ENGINE AND THE NORMS · [just-auto's words, 2014: considerable investment] · JUST-AUTO (REPORTING PTI) / 10 FEB 2014"),
 81: ("6C: QUESTION C answered: the new covered car C is uncovered as the line begins and ringed on 'outgrown'; the card lit there",
      "QUESTION C · ANSWER: THE COMPANY OUTGREW IT · BUYERS · NEW NORMS · COST"),
 82: ("6D: 1A's 60.6 trays again, lit with 24,22,713 on 'twenty-four' (FY2025-26, results 28 Apr 2026); the frame-fixed honesty line shows (6D-6E)",
      "MARUTI SUZUKI NOW · DATED · FY2025-26 · APR 2025 – MAR 2026 · 24,22,713 · CARS SOLD · = 60.6 TRAYS · FY2025-26 RESULTS / 28 APR 2026 · ONE CAR SHAPE = 1,000 CARS · ONE TRAY = 40,000 CARS · FOR EDUCATION ONLY · NOT INVESTMENT ADVICE · NOT AFFILIATED WITH MARUTI SUZUKI OR SUZUKI"),
 83: ("6D: NET SALES ≈ ₹1.74 LAKH CRORE on 'one', NET PROFIT ≈ ₹14,445 CRORE on 'fourteen' (FY2025-26)",
      "FY2025-26 · NET SALES · ≈ ₹1.74 LAKH CRORE · FY2025-26 · NET PROFIT · ≈ ₹14,445 CRORE"),
 84: ("6D: QUARTER TO SEP 2026: A RECORD on 'record', 6,96,654 and 17.4 trays on 'six lakh'; two steel bars (net profit, quarter to Sep 2025 / 2026): the 2026 bar fills on 'profit', the gap hatched and −26.9% on 'twenty-six point nine', with the company's own reason",
      "QUARTER TO SEP 2026 · RESULTS / 27 OCT 2026 · 6,96,654 · A RECORD · CARS SOLD · = 17.4 TRAYS · NET PROFIT · JUL–SEP QUARTER · ONE SCALE · 2025 · 2026 · −26.9% · THE COMPANY'S REASON: [its own words: mark-to-market losses on invested surplus]"),
 85: ("6E: the market value ONCE: a split-flap board shows '?' until 'four', then ≈ ₹4.08 LAKH CRORE; dated and computed (₹12,963 × 31,44,02,574 shares), sources",
      "ONE DAY'S MARKET VALUE · ≈ ₹4.08 LAKH CRORE · AS OF 29 DEC 2026 · COMPUTED FROM THE NSE CLOSE · NSE CLOSE, TUE 29 DEC 2026: ₹12,963 A SHARE · × 31,44,02,574 SHARES (31 MAR 2026) · PRICE: YAHOO FINANCE (NSE DATA) / SHARES: ANNUAL REPORT 2025-26 · FOR EDUCATION ONLY · NOT INVESTMENT ADVICE"),
 86: ("6E: the warning painted in the world, re-worded, lit on 'Past'",
      "PAST RESULTS DON'T GUARANTEE FUTURE RETURNS"),
 87: ("6F: WHAT TO TAKE AWAY: four lesson strips laid out (an object from the film beside each card) and THE LIMITS (four caution panels, ghosts until their words)",
      "WHAT TO TAKE AWAY · LESSON 1 OF 4 ... LESSON 4 OF 4 · GENERAL LESSONS · NOT ADVICE · THE LIMITS · SURVIVORSHIP (a ghost until line 94)"),
 88: ("6F: lesson 1 lit on 'Size' beside 2A's car, its four seats lit firebrick", "SIZE IT TO THE NEED"),
 89: ("6F: lesson 2 lit on 'Borrow' beside 2B's engine crate, its three bores lit", "BORROW KNOW-HOW"),
 90: ("6F: lesson 3 lit on 'Build' beside 4D's coin tray (91 of 100 coins turn brass)", "BUILD LOCAL SUPPLIERS"),
 91: ("6F: lesson 4 lit on 'running' beside a tray holding a price tag, a fuel can and a spanner (brightened in turn)", "RUNNING COST COUNTS"),
 92: ("6F: Bhargava's line is spoken, not typed: a bracket under the four lessons and his source on 'Bhargava's'; lesson 1 ringed on 'needs'",
      "BHARGAVA · AUTOCAR PROFESSIONAL · 14 AUG 2022"),
 93: ("6F: THE LIMITS: four caution panels lit on 'protected' / 'government' / 'reported' / 'timing'; Sorabjee's words, his view (2013), under the tax panel",
      "PROTECTED MARKET · GOVERNMENT OWNER · TAX CONCESSIONS, REPORTED · [Sorabjee's words, Autocar India, 2013: the tax concessions that favoured Maruti cars] · H. SORABJEE / AUTOCAR INDIA / 14 DEC 2013 / HIS VIEW · TIMING"),
 94: ("6F: SURVIVORSHIP lit on 'survivor's', its two rows on 'later' beside a small car under a dust cover that stays covered (no name, no numbers); the firebrick arrow out LEFT; then the turn onto U6 and the lift-off to the whole hall",
      "SURVIVORSHIP · ANOTHER “PEOPLE'S CAR”, LATER: · BIG BOOKINGS, THEN IT FAILED · (U6) STOP VI / THE LESSON · THE NEED · A PARTNER · LOCAL SUPPLIERS · AND HONEST LIMITS"),
 95: ("FINALE: the whole hall, the end screen (right 40 % plain dark); 1A's one tray glows firebrick on 'Forty' with 1983 · ALL OF INDIA above the hall; the closing rows appear",
      "1983 · ALL OF INDIA · FOR EDUCATION ONLY · NOT INVESTMENT ADVICE · PAST RESULTS DON'T GUARANTEE FUTURE RETURNS"),
 96: ("FINALE: 1A's 60.6-tray yard glows on 'six' (≈ 6 DAYS above the hall); on 'many' the whole line glows softly and the supplier lanes of IV glint",
      "≈ 6 DAYS"),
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
assert n == len(H) == 22 and len(rl) == 96
json.dump(doc, open(P, "w"), indent=1, ensure_ascii=False)
print("hero / typed written for lines 75-96:", n)
