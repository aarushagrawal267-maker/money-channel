"""Stage 3: hero / typed of lines 52-77 (chapters IV-V) of films/L040_amul/script.json, as chapters/ch04.py and ch05.py
build them (stage 1's PLAN notes replaced). Asserts id / text / spoken / gap_after of ALL lines unchanged against the voiced
copy (scratchpad/L040/script_voiced.json, or tools/long_film/L040/script_voiced.json). Lines outside 52-77 are not touched.
Quotes on RECREATION cards are described, not copied (make_beats flags a typed phrase that is also spoken).
Then run: python3 .claude/skills/cinematic-film/scripts/make_beats.py --project films/L040_amul"""
import json, pathlib, sys
P = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L040_amul") / "script.json"
V = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L040/script_voiced.json")
if not V.exists():
    V = pathlib.Path(__file__).resolve().parent / "script_voiced.json"
H = {
 52: ("4A: 3F's stamp (the Anand pattern) on the clay; 1964 lands on 'sixty-four'; THE DECISION lights on 'nationally' (nobody named) as copies of the stamp are pressed from 'copy'",
      "A NATIONAL COPY · 1964 · THE DECISION · COPY IT ACROSS INDIA · V. KURIEN · WORLD BANK CASE STUDY · MAY 2004 · THE ANAND PATTERN · ILLUSTRATION · COPIES"),
 53: ("4A: a generic office (ILLUSTRATION) with its tin sign NDDB lights on 'Board', a dashed arrow from the copies; 1965 on 'sixty-five'",
      "ILLUSTRATION · NDDB · 1965 · FOUNDED AT ANAND · AMUL DAIRY · HISTORY PAGE · PIB · 7 SEP 2022"),
 54: ("4B: the national milk chart (one axis from 0 to 260, bars spaced by real years): 17 (1950-51) on 'short', then 21.2 (1968-69) on 'twenty-one'",
      "INDIA'S MILK · MILLION TONNES A YEAR · 0 50 100 150 200 250 · 1950 1970 1990 2010 · 17 · 21.2 · 1968-69 · PIB · 7 SEP 2022"),
 55: ("4B: two glasses drawn to one scale fill: 124 G (1950-51) on 'milk', 107 G (1970) on 'hundred' (CONSUMPTION, the source's word)",
      "CONSUMPTION, PER PERSON · G A DAY · PIB · 7 SEP 2022 · 1 GLASS = 500 G · TO SCALE · 1950-51 · 124 G · 1970 · 107 G"),
 56: ("4C: OPERATION FLOOD lights on 'Operation'; PHASE I on 'first'; the gift laid out: powder sacks and butter-oil drums; four cities on a schematic map",
      "OPERATION FLOOD · PHASE I · 1970–1980 · PAID FOR BY A GIFT · DELHI · MUMBAI · KOLKATA · CHENNAI · SCHEMATIC · NOT TO SCALE · PLACES ILLUSTRATIVE"),
 57: ("4C: the sacks and drums ping on 'powder' / 'butter'; THE GIFT chit lights on 'gifted'; on 'sold' they fly to the four cities",
      "THE GIFT · SKIMMED MILK POWDER · BUTTER OIL · FROM THE EEC, THROUGH THE WFP · NDDB · OPERATION FLOOD · SOLD IN THE CITIES · S. NARAYANAN · THE INDIA FORUM · 2 DEC 2019"),
 58: ("4C: on 'money' coins fly out to the milksheds where 18 dairies (tanks) appear; 18 MILKSHEDS on 'eighteen'; milk routes flow to the cities from 'linked' (1D's stopped route, flowing now)",
      "THE PROCEEDS BUILT DAIRIES · 18 MILKSHEDS · TIED TO THE 4 BIG CITIES · NDDB · OPERATION FLOOD"),
 59: ("4C: Kurien's words on a RECREATION card laid over the gift's place on 'Kurien's', marked on 'prime' and 'disabling'",
      "V. KURIEN · MAY 2004 · [his words on outside help and dependence] · RECREATION · REAL WORDS · V. KURIEN · WORLD BANK CASE STUDY · MAY 2004"),
 60: ("4D: 1973 on 'seventy-three'; six blank union plaques on 'six'; a federation depot (ILLUSTRATION) on 'formed'; ₹121 CRORE FIRST-YEAR TURNOVER; the union ladder steps 6 -> 12 -> 18 (label, year and source together)",
      "1973 · 6 UNIONS · 1973 · GCMMF STATEMENT · 19 AUG 2023 · 12 UNIONS · 2006 · UNI · 20 MAR 2006 · 18 UNIONS · 2023–26 · FY2025-26 · GCMMF · 5 APR 2026 · GCMMF · TO MARKET JOINTLY · ₹121 CRORE · FIRST-YEAR TURNOVER · ILLUSTRATION"),
 61: ("4D: THE WORLD BANK chit lights on 'World'; the first bar of village societies (13,300 by Mar 1981) rises",
      "THE WORLD BANK · LOANS FROM MAR 1974 · 5 PROJECTS · $360 MILLION IN PHASE III · WORLD BANK OED · 1998 · V. KURIEN · MAY 2004 · 13,300 · MAR 1981"),
 62: ("4D: the bars step 34,500 (Mar 1985) -> 72,500 (Mar 1996, on 'ninety-six'); ≈ 73,000 on 'seventy-three'; ≈ ₹1,700 CRORE on 'seventeen'",
      "VILLAGE SOCIETIES IN THE SCHEME · 34,500 · MAR 1985 · 72,500 · MAR 1996 · V. KURIEN · MAY 2004 · TABLE 2 · ≈ 73,000 · BY 1996 · PIB · 7 SEP 2022 · ≈ ₹1,700 CRORE · 3 PHASES · 1970–1996 · NOMINAL · TABLE 2 · AMUL DAIRY"),
 63: ("4E: the camera arrives pushed in on the low bars, Operation Flood shaded; bars rise through the scheme; UNDER 1% on 'under', OVER 4% on 'over' (World Bank OED, 1998)",
      "OPERATION FLOOD · 1970–1996 · 17 · 21.2 · 30.4 · 51.4 · 66.2 · UNDER 1% · A YEAR · 1951–69 · OVER 4% · A YEAR · 1971–94 · WORLD BANK OED · 1998"),
 64: ("4E: a neel line at 1998; LARGEST PRODUCER on 'largest', SINCE 1998 on 'ninety-eight' (PIB); the 2010-11 and 2020-21 bars rise",
      "LARGEST PRODUCER · SINCE 1998 · PIB · 25 NOV 2024 · 121.8 · 210"),
 65: ("4E: the 2025-26 bar shoots up to 253.81 on 'two hundred' and the camera pulls back (the reveal); ×12 on 'twelve' as twelve 1968-69 bars are marked on it",
      "253.81 · MILLION TONNES · 2025-26 · BAHS 2026 · RELEASED 26 NOV 2026 · ×12 · SINCE 1968-69 · COMPUTED · INDIA'S MILK · MILLION TONNES A YEAR · BARS: PIB · 7 SEP 2022 · NDDB · BAHS 2026"),
 66: ("4E: the bar's bottom twelfth lights; ≈ 30 DAYS on 'month' (COMPUTED)",
      "≈ 30 DAYS · FOR ALL OF 1968-69's MILK, NOW · COMPUTED · 21.2 ÷ 253.81 × 365"),
 67: ("4F: the same glasses: 492 G A DAY on 'four' (India, 2025-26), 333 G on 'three' (world average), level lines to their labels; AVAILABILITY lights on 'available'",
      "INDIA VS THE WORLD · 492 G A DAY · INDIA · 2025-26 · BAHS 2026 · RELEASED 26 NOV 2026 · 333 G · WORLD AVERAGE · DAHD YEAR-END REVIEW · DD NEWS · 16 DEC 2026 · 1 GLASS = 500 G · TO SCALE · AVAILABILITY · NOT WHAT EACH PERSON DRINKS · = PRODUCTION ÷ POPULATION"),
 68: ("4F: NEXT and the neel arrow out LEFT; then the turn: U4, across the cart track to J5",
      "NEXT: V · AMUL TODAY · (U4) CLOSED IV · OPERATION FLOOD / 21.2 TO 253.81 MILLION TONNES / GIFTED POWDER BUILT DAIRIES"),
 69: ("5A: the date first: FY2025-26 on 'twenty', RELEASED 5 APR 2026 on 'fifth'; two closed ledgers (GCMMF / AMUL BRAND)",
      "ITS OWN BOOKS · FY2025-26 · RELEASED 5 APR 2026 · GCMMF · AMUL BRAND"),
 70: ("5A: the first ledger opens on 'own': ₹73,450 CRORE on 'seventy-three', +11.4% on 'eleven'",
      "GCMMF'S OWN SALES · THE FEDERATION ALONE · ₹73,450 CRORE · +11.4% · ON ₹65,911 CRORE · FY2024-25 · FY2025-26 · GCMMF · 5 APR 2026"),
 71: ("5A: the second ledger opens on 'Everything': OVER ₹1 LAKH CRORE on 'over', OVER $10 BILLION on the second 'Over' (a second measure, its own label, never added)",
      "AMUL BRAND · GCMMF + MEMBER UNIONS · OVER ₹1 LAKH CRORE · OVER $10 BILLION · FY2025-26 · GCMMF · 5 APR 2026 · TWO MEASURES · NEVER ADDED TOGETHER"),
 72: ("5B: 36 LAKH on 'thirty-six', 18 on 'eighteen' and one pool of milk; on 'three' 3.1 CRORE L A DAY and the other pools pop in to 12.4 (1A's pools return); the 1948 can ringed",
      "36 LAKH · FARMERS · 18 · UNIONS · FY2025-26 · GCMMF · 5 APR 2026 · 3.1 CRORE L A DAY · = 12.4 POOLS · 1 POOL = 10,000 CANS · OLYMPIC POOL · 50 × 25 × 2 M · 25 LAKH LITRES · THE 1948 DAY · ONE CAN"),
 73: ("5C: one brass coin = 1973 in 2025 rupees; 15.4 coins for FY2025-26 arrive on 'federation'; ≈ 15× on 'fifteen' (COMPUTED); the 1973 coin ringed on 'first'",
      "IN REAL TERMS · 1973 · FIRST YEAR · ₹121 CRORE THEN · ≈ ₹4,780 CRORE IN 2025 RUPEES · FY2025-26 · ₹73,450 CRORE · 1 COIN = ≈ ₹4,780 CRORE (2025 ₹) · ≈ 15× · AFTER INFLATION · COMPUTED · CPI, WORLD BANK"),
 74: ("5D: a bar of 100 squares, 80 light and 80% lands on 'eighty' with its attribution; GCMMF's words on a RECREATION card; ANSWER B, PART 2: a NEW sealed can B cut open on 'farmers' and ringed",
      "WHERE THE RUPEES GO · 100 SQUARES = ₹100 PAID BY CONSUMERS · 80% · TO FARMERS, GCMMF SAYS · GCMMF STATEMENT · 11 NOV 2026 · GCMMF'S OWN FIGURE · NOT AN AUDIT · GCMMF · 11 NOV 2026 · VIA DESHGUJARAT · [GCMMF's own words] · RECREATION · REAL WORDS · B · PART 2 OF 2 · THE RUPEES: 80% TO FARMERS · BY GCMMF'S OWN ACCOUNT"),
 75: ("5D: NOT AN AUDIT underlined on 'audit'",
      "(the 80% labels hold)"),
 76: ("5E: arrives pushed in on ONE big milk drop (India's milk); on 'one' it splits into 20 drops, one lit neel, and the camera pulls back (the reveal): ≈ 1 LITRE IN 20 (COMPUTED · APPROXIMATE)",
      "INDIA: 253.81 MILLION TONNES · INDIA'S MILK · 2025-26 · BAHS 2026 · RELEASED 26 NOV 2026 · GCMMF: 3.1 CRORE L A DAY · FY2025-26 · GCMMF · 5 APR 2026 · EACH DROP = 1/20 OF THE TOTAL · ≈ 1 LITRE IN 20 · OF ALL MILK MADE IN INDIA · COMPUTED · APPROXIMATE · 3.1 CRORE L × 365 × 1.03 KG ÷ 253.81 MILLION TONNES"),
 77: ("5F: the pattern's stamp pings on 'work'; a still-sealed can C lights on 'short'; NEXT and the neel arrow out RIGHT; then the turn: U5, across the cart track to J6",
      "THE ANAND PATTERN · LIMITS · WHERE THE COPIES STRUGGLED · OPENED IN VI · NEXT: VI · WHY IT WORKED · (U5) CLOSED V · AMUL TODAY / ITS OWN FIGURES, EACH DATED / ≈ 1 LITRE IN 20 OF INDIA'S MILK · COMPUTED"),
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
assert n == len(H) == 26 and len(rl) == 95
json.dump(doc, open(P, "w"), indent=1, ensure_ascii=False)
print("hero / typed written for lines 52-77:", n)
