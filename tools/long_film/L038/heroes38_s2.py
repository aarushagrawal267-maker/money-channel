"""Stage 2: hero / typed of lines 23-47 (chapters II-III) of films/L038_maruti_800/script.json, as chapters/ch02.py and
ch03.py build them (stage 1's PLAN notes replaced). Asserts id / text / spoken / gap_after of ALL lines unchanged against the
voiced copy (scratchpad/L038/script_voiced.json, or tools/long_film/L038/script_voiced.json). Lines outside 23-47 are not
touched. Quotes on typed RECREATION cards are described, not copied (make_beats flags a typed phrase that is also spoken).
Then run: python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L038_maruti_800"""
import json, pathlib, sys
P = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L038_maruti_800") / "script.json"
V = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L038/script_voiced.json")
if not V.exists():
    V = pathlib.Path(__file__).resolve().parent / "script_voiced.json"
H = {
 23: ("2A: a generic car rides up off the belt, roof cut away; MORE THAN 90% lands on 'nine', its four seats light on 'four'",
      "THE MARKET SURVEY · MORE THAN 90% · OF THE TIME · 4 OR FEWER ON BOARD · BHARGAVA RECALLS · MARUTI'S MARKET SURVEY · AUTOCAR PROFESSIONAL · 14 AUG 2022 · DASHED: A BIGGER CAR · DRAWN CARS ARE GENERIC SHAPES, NOT THE REAL DESIGN"),
 24: ("2A: the dashed larger car shrinks onto the small one on 'small' (an illustration, no sizes)",
      "SIZED TO THE NEED · SMALL / LIGHT · LOWER RUNNING COST"),
 25: ("2B: an open crate with a generic three-cylinder block: 796 CC on 'seven', the bores and 3 CYLINDERS on 'three', ≈ 39 BHP on 'thirty'",
      "SUZUKI'S ENGINE · 796 CC · 3 CYLINDERS · ≈ 39 BHP · CC / CYLINDERS: AUTOCAR PROFESSIONAL · 15 AUG 2022 · BHP: AUTOCAR INDIA · 16 DEC 2009"),
 26: ("2B: a chalk X-ray of a car: the front wheels light and turn on 'front-wheel', discs appear on 'disc'",
      "DRIVE · TO THE FRONT WHEELS · BRAKES · DISCS AT THE FRONT · ON AUTOCAR PROFESSIONAL'S LIST OF FIRSTS · AUTOCAR PROFESSIONAL · 15 AUG 2022"),
 27: ("2C: 15 month slats tick OCT 1982 .. DEC 1983; ≈ 14 MONTHS lands on 'fourteen'; the first car rolls up off the belt on 'ready'; GURGAON on 'Gurgaon'",
      "FROM AGREEMENT TO FIRST CAR · OCT ... DEC · 1982 · 1983 · ≈ 14 MONTHS · 2 OCT 1982 – 14 DEC 1983 · COMPUTED · GURGAON · HARYANA / TODAY: GURUGRAM"),
 28: ("2C: THE FIRST BUYER card lights on 'Harpal' (name, job, lucky draw only; no picture of a person)",
      "THE FIRST BUYER · HARPAL SINGH · INDIAN AIRLINES STAFF / LUCKY-DRAW WINNER · AUTOCAR PROFESSIONAL · 15 AUG 2022 / PTI · 14 DEC 2023"),
 29: ("2C: on 'restored' the car is polished and roped off for display; the card FIRST CAR, TODAY lights",
      "FIRST CAR, TODAY · RESTORED / DISPLAYED AT THE COMPANY'S HEADQUARTERS"),
 30: ("2D: arrives pushed in on the price tag (1983 on 'nineteen', ≈ ₹47,500 on 'forty'), pulls back as 15.6 calendars drop; ≈ 15.6 YEARS on 'fifteen'",
      "THE PRICE IN YEARS OF INCOME · PRICE PAID · 1983 · ≈ ₹47,500 · (AUTOCAR) · ≈ 15.6 YEARS · ₹47,500 ÷ ₹3,040 A YEAR / COMPUTED · WORLD BANK / GNI PER PERSON / 1983 AND 2025 · 1 CALENDAR = 1 YEAR'S AVERAGE INCOME PER PERSON"),
 31: ("2D: the card HOW TO READ IT lights on 'better-off'",
      "HOW TO READ IT · EARLY BUYERS: BETTER-OFF · AVERAGE PER PERSON / NOT A HOUSEHOLD"),
 32: ("2E: the Alto K10 price tag lights on 'cheapest'; on the SAME scale as the 1983 row, 1.6 calendars drop: ≈ 1.6 YEARS on 'year'",
      "THE CHEAPEST MARUTI · ALTO K10 · FROM ₹3.70 LAKH · EX-SHOWROOM · 22 SEP 2025 · AUTOCAR INDIA · 22 SEP 2025 / DEALER PRICE LIST · SAME SCALE / 1 CALENDAR = 1 YEAR OF INCOME PER PERSON · DIFFERENT CARS / DIFFERENT TAXES · 1983 / ≈ ₹47,500 · ≈ 15.6 YEARS · 2025 / ALTO K10 · ≈ 1.6 YEARS · ₹3.70 LAKH ÷ ₹2,32,986 A YEAR / COMPUTED"),
 33: ("2F: a car under a dust cover (question A, unseen), an empty roped queue lane; BOOKINGS lit on 'book'; NEXT and the firebrick arrow out LEFT; then the turn: U2, down the bend to J3",
      "THE TEST · WOULD BUYERS BOOK · AN UNSEEN CAR? · BOOKINGS · QUESTION A · 1,20,000 BOOKED / 20,000 PLANNED / WHY? · ANSWERED IN III · NEXT: III / THE QUEUE · (U2) STOP II / THE CAR · SMALL / LIGHT / ≈ ₹47,500 · BUILT FOR FOUR OR FEWER"),
 34: ("3A: pushed in on a typed card: Suzuki's words, as Bhargava recalls them, typed on 'warning' (a RECREATION)",
      "SUZUKI / AS BHARGAVA RECALLS · RECREATION · [his words, quoted from Autocar Professional] · AUTOCAR PROFESSIONAL · 15 DEC 2023"),
 35: ("3A: the pull-back; 120 car shapes pour up off the belt into three trays; 1,20,000 lands on 'one lakh'",
      "BOOKINGS / YEAR ONE · 1,20,000 · ONE SHAPE = 1,000 BOOKINGS"),
 36: ("3B: year one's tray lights its left half (20 shapes) on 'twenty', year two's dashed tray on 'forty'",
      "BOOKINGS AND THE PLAN · 1,20,000 BOOKED · THE PLAN · 20,000 · YEAR ONE · 40,000 · YEAR TWO · ONE SHAPE = 1,000 BOOKINGS OR CARS · ONE TRAY = 40 SHAPES = 40,000 CARS"),
 37: ("3B: chalk splits the booked trays into six halves, numbered 1-6; 6× lands on 'six'",
      "1 2 3 4 5 6 · 6× · BOOKINGS ÷ YEAR-ONE PLAN / COMPUTED"),
 38: ("3B: Bhargava's words typed on 'shocked' (a RECREATION)",
      "BHARGAVA RECALLS · RECREATION · [his words: they were ... (Autocar Professional)] · AUTOCAR PROFESSIONAL · 15 DEC 2023"),
 39: ("3C: Toshihiro Suzuki's own words typed on a card, marked on 'no idea' (a RECREATION)",
      "TOSHIHIRO SUZUKI / PRESIDENT · RECREATION · [his words, quoted from the Maruti Suzuki release] · MARUTI SUZUKI RELEASE · 16 NOV 2026"),
 40: ("3C: QUESTION A answered: a NEW covered car A has its cover pulled off on 'why' and is ringed on 'rush'",
      "QUESTION A · (the tag A)"),
 41: ("3C: the answer lights on 'Two', the credited photo of the two incumbents pings (P01)",
      "ANSWER: TWO MAKERS / FOR DECADES · “DECADES-OLD DUOPOLY” / WARD'S · 2001 · A LATER PHOTO: GOA / OCTOBER 1994 · PHOTO: ANDREW BONE / CC BY 2.0"),
 42: ("3D: Autocar Professional's words on a card, lit on 'cheap'; 1E's trays come back",
      "WHAT BUYERS GOT · IN AUTOCAR PROFESSIONAL'S WORDS · “RELIABILITY AND FRUGALITY” · “LOW COST OF MAINTENANCE” · AUTOCAR PROFESSIONAL · 15 AUG 2022 · 1981 MARKET: 1 TRAY · GOAL: 1,00,000 A YEAR · ONE CAR SHAPE = 1,000 CARS · ONE TRAY = 40,000 CARS"),
 43: ("3D: the 2.5 dashed goal trays FILL on 'one lakh'; MORE THAN 1,00,000 A YEAR lands",
      "MORE THAN 1,00,000 A YEAR · AFTER ABOUT 5–6 YEARS · BHARGAVA · AUTOCAR PROFESSIONAL · 14 AUG 2022 · = 2.5 TRAYS"),
 44: ("3E: a queue of generic cars rolls up and stalls (illustration); 1992–93 lands on 'nineties'; a boom barrier drops on 'foreign'; Bhargava's words typed (RECREATION)",
      "THE WAITING LISTS · CAPACITY NOT RAISED UNTIL 1992–93 · FOREIGN EXCHANGE · ILLUSTRATION / NOT TO SCALE · R. C. BHARGAVA · RECREATION · [his words, Autocar Professional] · AUTOCAR PROFESSIONAL · 15 DEC 2023"),
 45: ("3E: Autocar India's words typed on 'willing', marked on 'one lakh' (attributed: willing to pay; a RECREATION)",
      "AUTOCAR INDIA STAFF · RECREATION · [their words: customers were ... more than Rs 1 lakh] · AUTOCAR INDIA · 14 DEC 2013"),
 46: ("3F: a crate rides up off the belt: 1987 on 'nineteen', 500 CARS on 'five', a HUNGARY stamp slams on 'Hungary'; the 800s made, in trays",
      "FIRST EXPORTS · 1987 · 500 CARS · FIRST LOT · HUNGARY · MARUTI SUZUKI · ANNUAL REPORT 2025-26 · MARUTI 800s MADE / IN ALL · 1 LAKH / BY 1986-87 · 5 LAKH / BY 1992-93 · PTI · 14 DEC 2023 / ONE TRAY = 40,000 CARS"),
 47: ("3F: NEXT: IV lit on 'parts'; the firebrick arrow out RIGHT; then the turn: U3, down the bend to J4",
      "NEXT: IV / THE SUPPLIERS · (U3) STOP III / THE QUEUE · 1,20,000 BOOKED / 20,000 PLANNED · SIX TIMES THE PLAN"),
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
assert n == len(H) == 25 and len(rl) == 96
json.dump(doc, open(P, "w"), indent=1, ensure_ascii=False)
print("hero / typed written for lines 23-47:", n)
