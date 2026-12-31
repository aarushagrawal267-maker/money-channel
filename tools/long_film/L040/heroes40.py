"""Sets hero / typed of every line of films/L040_amul/script.json (lines 1-23 = what chapter 1 builds; 24-95 = stage 1's PLAN,
marked "PLAN": later stages refine them with their own heroes40_sN.py) and the fact_notes. Asserts that id / text / spoken /
gap_after are unchanged against script_voiced.json (the frozen voice). Then run make_beats.py (0 warnings)."""
import json, pathlib, sys
P = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/user/money-channel/films/L040_amul") / "script.json"
REF = pathlib.Path("/tmp/claude-0/s/304593061043/scratchpad/L040/script_voiced.json")
H = {
 1: ("1A at frame 0: the question; ONE generic can = the June 1948 day (1 CAN = 250 LITRES); the 1948 figure",
     "HOW DID 250 LITRES A DAY / BECOME 3.1 CRORE? · JUNE 1948 · ≈ 250 L · A DAY · 2 VILLAGE SOCIETIES · KAIRA UNION · AMUL DAIRY · HISTORY PAGE · 1 CAN = 250 LITRES · THE WHOLE DAY OF JUNE 1948"),
 2: ("1A: the camera inside the station pulls back at true scale: 10, 100, 1,000 cans, 10,000 = one pool, then 12.4 pools; 3.1 CRORE lands on 'three'",
     "×10 CANS · ×100 CANS · ×1,000 CANS · ×10,000 CANS = 1 POOL · TRUE SCALE · AREA AT A POOL'S 2 M DEPTH · FY2025-26 · 3.1 CRORE · LITRES EVERY DAY · 18 UNIONS · FY2025-26 · GCMMF · 5 APR 2026"),
 3: ("1A: ×1,24,000 lands on 'lakh'", "×1,24,000 · (1.24 LAKH TIMES)"),
 4: ("1A: 12.4 OLYMPIC POOLS lights on 'twelve'; the milk in the pools glows neel", "12.4 OLYMPIC POOLS · 1 POOL = 10,000 CANS · OLYMPIC POOL · 50 × 25 × 2 M · 25 LAKH LITRES"),
 5: ("1A: the 1948 day ringed as a speck on pool 1; the question underlined", "THE 1948 DAY · 1/10,000 OF ONE POOL"),
 6: ("1B: NOT ONE HERO · MANY HANDS; lime hand prints pressed one by one; a can, a fat-test bottle, a spanner, an aid crate and a buffalo light on their words (no labels)",
     "NOT ONE HERO · MANY HANDS"),
 7: ("1B: sealed can A (its question chit appears and lights on 'sink')", "A · SURPLUS MILK · WHY IT NEARLY SANK THE UNION · OPENED IN II"),
 8: ("1B: sealed can B and its chit on 'brand'; the brand figure with its date", "B · OWNERSHIP · WHOSE BRAND IS IT? · WHERE DO THE RUPEES GO? · OPENED IN III AND V · AMUL BRAND: OVER ₹1 LAKH CRORE · FY2025-26 · GCMMF · 5 APR 2026"),
 9: ("1B: sealed can C and its chit on 'everywhere'", "C · LIMITS · WHERE THE COPIES STRUGGLED · OPENED IN VI"),
 10: ("1C: BOMBAY'S MILK · 1945 lights on 'Bombay'; the Bombay pin", "BOMBAY'S MILK · 1945 · BOMBAY MILK SCHEME · AMUL DAIRY · HISTORY PAGE · BOMBAY (NOW MUMBAI)"),
 11: ("1C: the Anand pin lights; the milk route draws on to Bombay, milk drops flowing; 427 KM lands on 'four'", "ANAND · KAIRA DISTRICT (KHEDA) · 427 KM · NOT TO SCALE"),
 12: ("1C: village cans -> CONTRACTOR -> MIDDLEMAN -> Anand; the POLSON chit lights on 'Polson'", "VILLAGES · CONTRACTOR · MIDDLEMAN · POLSON · PRIVATE DAIRY · SINCE 1929"),
 13: ("1C: PRICE TO THE FARMER: NOT FIXED lights on 'fixed'; Amul Dairy's own line on a RECREATION card", "PRICE TO THE FARMER · NOT FIXED · (RECREATION card: Amul Dairy's words)"),
 14: ("1D: the Samarkha pin with FRI 4 JAN 1946; the meeting: hand prints pressed in a ring around a lime circle", "SAMARKHA VILLAGE · FRI 4 JAN 1946"),
 15: ("1D: THE DEMAND chit on 'demanded'; the milk route to Polson stops and a bamboo pole drops across it on 'strike'", "THE DEMAND · THEIR OWN CO-OPERATIVE · VILLAGES · POLSON · MILK STRIKE"),
 16: ("1D: 15 day chits appear and flip on 'fifteen'; 15 DAYS lands; the strike line on a RECREATION card", "15 DAYS · (RECREATION card: Amul Dairy's words)"),
 17: ("1E: the demand chit is stamped ACCEPTED on 'accepted'", "THEIR DEMAND · A CO-OPERATIVE OF THEIR OWN · ACCEPTED · BY THE MILK COMMISSIONER · AMUL DAIRY · HISTORY PAGE"),
 18: ("1E: THE KAIRA UNION lights; the registration chit and a second stamp on 'registered'", "THE KAIRA UNION · REGISTERED · SAT 14 DEC 1946 · UNDER BOMBAY ACT VII OF 1925"),
 19: ("1E: the founding chairman's name chit (role and dates only)", "TRIBHUVANDAS PATEL · FOUNDING CHAIRMAN · 1903–1994 · ROLE AND DATES ONLY · AMUL DAIRY · HISTORY PAGE"),
 20: ("1F: JUNE 1948: ONE can (the unit) fed by two village society signs", "JUNE 1948 · ≈ 250 L A DAY · 2 VILLAGE SOCIETIES · SOCIETY · 1 CAN = 250 LITRES · THE WHOLE DAY OF JUNE 1948"),
 21: ("1F: DEC 1948: 20 cans arrive in a wave on 'five'; 5,000 L A DAY and 432 FARMERS land on their words", "DEC 1948 · 5,000 L A DAY · 432 FARMERS · 20 CANS · AMUL DAIRY · HISTORY PAGE"),
 22: ("1F: ×20 lands on 'Twenty'", "×20 · IN ABOUT 6 MONTHS"),
 23: ("1F: one more can, and milk spills over it onto the clay; NEXT: II · TOO MUCH MILK; the neel arrow out RIGHT; the turn to U1 / J2",
      "NEXT: II · TOO MUCH MILK · (U1) CLOSED I · THE MIDDLEMAN PROBLEM / A STRIKE, A UNION, ×20 BY DEC 1948 / FARMERS SELL TO THEIR OWN UNION"),
}
PLAN = {
 24: "2A PLAN: a name chit VERGHESE KURIEN · ENGINEER · ANAND FROM 13 MAY 1949 (no portrait); the government creamery",
 25: "2A PLAN: MANAGER FROM APR 1950, LATER GENERAL MANAGER (roles and dates only)",
 26: "2B PLAN: a buffalo (items.Buffalo) beside the cans",
 27: "2B PLAN: summer vs winter cans on the unit: 1 row vs 2.5 rows (×2.5, Amul Dairy) - a seasonal curve of cans",
 28: "2B PLAN: BY 1953 · NO REGULAR MARKET FOR THE WINTER SURPLUS: cans pile up, milk spills (items.Spill)",
 29: "2C PLAN: a fresh can vs a sack of powder and a block of butter (generic): KEEPS",
 30: "2C PLAN: BUFFALO MILK · HIGH FAT · 'UNSUITABLE FOR SPRAY-DRYING' (Amul Dairy's Dalaya page) on a RECREATION card",
 31: "2C PLAN: a name chit H. M. DALAYA · DAIRY TECHNOLOGIST · 1921–2004 (no portrait); a drawn spray-dryer diagram (ILLUSTRATION)",
 32: "2D PLAN: three crates of help: UNICEF · NEW ZEALAND (COLOMBO PLAN) · FAO TECHNICAL AID; ₹50 LAKH PLANT",
 33: "2D PLAN: MON 31 OCT 1955 · POWDER AND BUTTER FROM BUFFALO MILK",
 34: "2D PLAN: 'AMUL SAYS' FIRST IN THE WORLD (attributed, Amul Dairy)",
 35: "2E PLAN: the winter surplus cans now go into the dryer: milk taken all year (the spill dries up)",
 36: "2E PLAN: AMUL · FROM SANSKRIT 'AMULYA' = PRICELESS (lime paint; never the logo)",
 37: "2F PLAN: Kurien's 2004 line on a RECREATION card ('The SNF surplus was created by the powder plant ...')",
 38: "2F PLAN: answer A: a NEW SealedCan A opened (wire cut, lid off: open_t); NEXT: III; the turn to U2 / J3",
 39: "3A PLAN: the three tiers as physical objects: a village society's collection counter -> a union's chilling tank -> a federation's depot",
 40: "3A PLAN: a member's passbook (a share) and the daily can",
 41: "3B PLAN: a fat-test bottle (items.TestBottle) and a payment chit: PAID ON FAT + SOLIDS OTHER THAN FAT (NDDB)",
 42: "3B PLAN: YEAR-END BONUS, BY MILK POURED (NDDB)",
 43: "3B PLAN: OPEN TO ALL · ONE MEMBER, ONE VOTE (Amul Dairy, Kurien 2004) as a ballot box of cans? (rule 5: not the spoken words)",
 44: "3C PLAN: the district union: processing, feed, vet care, breeding (NDDB)",
 45: "3C PLAN: the state federation: one brand",
 46: "3D PLAN: who runs it: elected boards -> hired professionals (NDDB)",
 47: "3D PLAN: answer B (part 1): Kurien's 1964 words on a RECREATION card ('They can hire me, they can fire me.')",
 48: "3D PLAN: 'first find a Bombay' on a RECREATION card (Kurien, May 2004)",
 49: "3E PLAN: the pyramid with real counts (numbers big, areas NOT to scale, said so): 36 LAKH FARMERS (FY2025-26 · GCMMF · 5 APR 2026) · ≈ 18,600 VILLAGE SOCIETIES (AMUL.COM · READ 31 DEC 2026) · 18 UNIONS · 1 FEDERATION",
 50: "3E PLAN: ≈ 194 FARMERS · ≈ 1,700 L A DAY PER SOCIETY (AVERAGES · COMPUTED) - 1,700 L = 6.8 cans on the unit",
 51: "3F PLAN: hand-off: NEXT: IV; the turn to U3 / J4",
 52: "4A PLAN: 1964: THE GOVERNMENT DECIDES TO COPY IT (no person named); 1965: NDDB AT ANAND",
 53: "4A PLAN: NDDB · SET UP 1965 · ANAND",
 54: "4B PLAN: India's milk bars in MILLION TONNES on a 0-260 axis spaced by real years: 21.2 (1968-69, PIB) lands first",
 55: "4B PLAN: glasses to scale: 124 g (1950-51) -> 107 g (1970) - 'consumption' in the sources (label)",
 56: "4C PLAN: OPERATION FLOOD · 1970-1996",
 57: "4C PLAN: sacks of skimmed milk powder and drums of butter oil GIFTED BY THE EEC VIA THE WFP (generic, labelled) sold in the cities",
 58: "4C PLAN: the money becomes dairies in 18 MILKSHEDS linked to DELHI · MUMBAI · KOLKATA · CHENNAI (NDDB) - a map of India (make_map.py)",
 59: "4C PLAN: Kurien's 'priming the pump' line on a RECREATION card (May 2004)",
 60: "4D PLAN: 1973: SIX UNIONS -> GCMMF · ₹121 CRORE FIRST-YEAR SALES (GCMMF, 2023 statement); 6 -> 12 (2006) -> 18 (2023-26) ladder",
 61: "4D PLAN: WORLD BANK LOANS (five projects from Mar 1974; $360 million in Phase III)",
 62: "4D PLAN: village co-operatives 13,300 -> 34,500 -> 72,500 (Kurien's table) ≈ 73,000 BY 1996; ≈ ₹1,700 CRORE OVER 26 YEARS",
 63: "4E PLAN: growth UNDER 1% A YEAR -> OVER 4% A YEAR (World Bank OED, 1998)",
 64: "4E PLAN: LARGEST PRODUCER SINCE 1998 (PIB)",
 65: "4E PLAN: the bar for 2025-26: 253.81 MILLION TONNES (BAHS 2026 · RELEASED 26 NOV 2026); ×12 SINCE 1968-69 (COMPUTED); Operation Flood shaded 1970-1996",
 66: "4E PLAN: ALL OF 1968-69's MILK IN ≈ 30 DAYS NOW (COMPUTED)",
 67: "4F PLAN: glasses: 492 G A DAY vs WORLD 333 G (DAHD, Dec 2026) · AVAILABILITY, NOT WHAT EACH PERSON DRINKS",
 68: "4F PLAN: hand-off: NEXT: V; the turn to U4 / J5",
 69: "5A PLAN: FY2025-26 · GCMMF · 5 APR 2026 (the date first)",
 70: "5A PLAN: GCMMF'S OWN SALES ₹73,450 CRORE (+11.4%) (dated label)",
 71: "5A PLAN: AMUL BRAND (GCMMF + UNIONS): OVER ₹1 LAKH CRORE · OVER $10 BILLION (two measures, labelled, never joined)",
 72: "5B PLAN: 36 LAKH FARMERS · 18 UNIONS · 3.1 CRORE L A DAY = 12.4 POOLS (callback to 1A's pools)",
 73: "5B PLAN: two bars in 2025 rupees: 1973 ≈ ₹4,780 CRORE vs FY2025-26 ₹73,450 CRORE: ≈ 15× AFTER INFLATION (COMPUTED · CPI, WORLD BANK)",
 74: "5C PLAN: answer B (part 2): one bar of 100 with 80 in the farmers' colour: GCMMF SAYS 80% OF CONSUMER REVENUE GOES BACK TO FARMERS (GCMMF STATEMENT · 11 NOV 2026); a NEW SealedCan B opened",
 75: "5C PLAN: ITS OWN FIGURE · NOT AN AUDIT",
 76: "5D PLAN: 20 milk drops (or 20 pools?) with ONE lit: ≈ 1 LITRE IN 20 OF INDIA'S MILK (COMPUTED · APPROXIMATE)",
 77: "5F PLAN: hand-off: NEXT: VI; the turn to U5 / J6",
 78: "6A PLAN: why it worked: the farmers own the route (the 1C chain redrawn without middlemen)",
 79: "6A PLAN: three reasons as objects: the dryer, one brand, an elected board",
 80: "6B PLAN: outside money at both moments: the 1955 crates and the Operation Flood sacks",
 81: "6B PLAN: SHELTERED FROM GLOBAL COMPETITION (Narayanan, 2 Dec 2019, her words on a RECREATION card)",
 82: "6C PLAN: where copies struggled: STATE INTERFERENCE (World Bank OED, 1998); POLITICS, CULTURE, CASTE (Narayanan, 2019); answer C: a NEW SealedCan C opened",
 83: "6C PLAN: THE BURDEN ON WOMEN (Narayanan, 2019)",
 84: "6C PLAN: 'BEHAVE LIKE MULTINATIONALS' (observers cited by Narayanan; 2015 Andhra Pradesh example) - attributed",
 85: "6D PLAN: 20 MAR 2006: A MAJORITY OF THE BOARD MOVED AGAINST HIM; HE RESIGNED (UNI) - dated facts only",
 86: "6D PLAN: KAIRA UNION · PRICE PER KG FAT ₹875 -> ₹895 (+2.3%) FROM 1 DEC 2026",
 87: "6D PLAN: A 70 KG BAG OF CATTLE FEED ₹1,720 -> ₹1,920 (+11.6%) · AS REPORTED · DESHGUJARAT · 2 DEC 2026 · ONE UNION, ONE MONTH",
 88: "6E PLAN: Kurien's 1987 caution on a RECREATION card ('Operation Flood is not an all purpose poverty removal program.')",
 89: "6F PLAN: FOR EDUCATION ONLY · AMUL IS A CO-OPERATIVE, NOT A LISTED COMPANY; four lesson objects",
 90: "6F PLAN: lesson 1 (rule 5: not the spoken words)",
 91: "6F PLAN: lesson 2",
 92: "6F PLAN: lesson 3",
 93: "6F PLAN: lesson 4; the turn to U6 and the lift-off",
 94: "FINALE PLAN: the whole yard; 1A's one can beside the 12.4 pools: 1948 · 2 VILLAGE SOCIETIES",
 95: "FINALE PLAN: TODAY · ≈ 18,600 VILLAGE SOCIETIES · AMUL.COM · READ 31 DEC 2026; end screen (right 40 % free)",
}
NOTES = [
 "No new research: every fact, figure, date and quote comes from pipeline/specs/L040_amul_research.py and L040_amul_sources.md (built 31 Dec 2026); the MODEL BLOCK is copied verbatim into facts.py, and every on-screen and spoken number is computed and asserted there.",
 "CARE: no politics (no minister, party, CM, President or PM; 'farmers' leaders called a meeting'; 'in 1964 the government decided to copy the model nationally'); Patel by role; Kurien as an engineer who became the union's manager and general manager; Dalaya as a dairy technologist; living people by role and their own published words; no honorifics; folklore out; drawn cans generic; no logo, mascot or ad; no portraits.",
 "Lines 1-5 (hook): about 250 litres a day, June 1948, two village societies [AMULDAIRY-HIST]; 31 million litres a day = 3.1 crore, FY2025-26 [GCMMF-FY26, 5 Apr 2026]; 31,000,000 / 250 = 1,24,000 (asserted); 31,000,000 / 2,500,000 (an Olympic pool, 50 x 25 x 2 m) = 12.4 pools (asserted); the 1948 day = 1/10,000 of a pool (asserted). True-scale drawing: area at a pool's 2 m depth, one can = 0.125 m2 (asserted).",
 "Line 6: many hands (CARE: farmers, society secretaries and milk testers, engineers, donors and lenders). Line 8: Amul brand turnover crossed Rs 1 lakh crore in FY2025-26 [GCMMF-FY26].",
 "Lines 10-13: Bombay Milk Scheme 1945, milk carried 427 km from Anand; agreement with Polsons Limited; marketing 'controlled by contractors and middlemen'; 'No one had taken the trouble to fix the price of milk to be paid to the producers.' [AMULDAIRY-HIST]; Polson 'a private dairy at Anand established in 1929' [KURIEN-WB-2004]; Polson's fixed contract and 1946 monopoly [NDDB-MOVEMENT].",
 "Lines 14-19: meeting at Samarkha on 4 Jan 1946 (a Friday, asserted; who called it: LEFT OUT); 'The farmers called a milk strike. It lasted 15 days. Not a drop of milk was sold to the milk merchants.'; the Bombay milk commissioner 'accepted the farmers' demand'; registered 14 Dec 1946 (a Saturday, asserted) [AMULDAIRY-HIST] under Bombay Act VII of 1925 [AMULDAIRY-FAQ]; Tribhuvandas K. Patel 1903-1994, founding chairman [AMULDAIRY-PEOPLE]. The demand for a co-operative of their own: the research file's STORY.",
 "Lines 20-23: pasteurising from June 1948 for the Bombay Milk Scheme, two village societies, about 250 litres a day; by the end of 1948, 432 farmers and 5,000 litres a day [AMULDAIRY-HIST]; 5,000 / 250 = 20 (asserted; 20 cans on the unit).",
 "Lines 24-38: Kurien arrived in Anand on Fri 13 May 1949 to the government creamery [AMULDAIRY-PEOPLE, KURIEN-WB-2004]; manager then general manager, Apr 1950 - Jul 1973 [TRIB-2005]; winter yield 2.5x summer; no regular market for winter milk by 1953; UNICEF, New Zealand (Colombo Plan), FAO technical aid; Rs 50 lakh plant completed 31 Oct 1955 (a Monday, asserted); first in the world = Amul's claim; Amul from Sanskrit 'amulya', priceless [AMULDAIRY-HIST]; buffalo milk thought unsuitable for spray-drying (high fat), H. M. Dalaya 1921-2004; year-round intake, steadier prices [AMULDAIRY-PEOPLE]; the SNF-surplus quote [KURIEN-WB-2004].",
 "Lines 39-51: the Anand pattern [NDDB-PATTERN]; open to all regardless of caste, one man one vote [AMULDAIRY-PEOPLE]; 'They can hire me, they can fire me.' (Kurien recalling 1964) and 'first find a Bombay' [KURIEN-WB-2004]; 36 lakh farmers, 18 unions [GCMMF-FY26]; 18,600 village societies [AMUL-WEB, read 31 Dec 2026; GCMMF-AGM50]; 3.6 million / 18,600 = 194, 31 million / 18,600 = 1,667 -> about 1,700 (COMPUTED, asserted).",
 "Lines 52-68: 'in 1964 the government decided to copy the model nationally' (CARE wording); NDDB 1965 at Anand; India short of milk in the 1950s-60s [PIB-2025]; 21.2 MT in 1968-69 and 107 g a day by 1970 [PIB-2022]; OF launched 1970; phase I financed by EEC-gifted skim milk powder and butter oil via the WFP; 18 milksheds to Delhi, Mumbai, Kolkata, Chennai [NDDB-OF]; proceeds built processing capacity [TIF-2019]; pump-priming quote [KURIEN-WB-2004]; GCMMF 1973 with six unions [GCMMF-AGM49]; World Bank loans [NDDB-GENESIS, WB-OED-1998]; about 73,000 co-operatives by 1996 [PIB-2022]; about Rs 1,700 crore (Kurien's table sums to 1,696.8, asserted); growth from under 1% to over 4% a year [WB-OED-1998]; largest producer since 1998 [PIB-2024]; 253.81 MT in 2025-26 [DD-BAHS-2026]; 253.81 / 21.2 = 12x; 21.2 / 253.81 x 365 = 30 days; 492 g vs world 333 g [DAHD-YER-2026] (availability).",
 "Lines 69-77: FY2025-26 [GCMMF-FY26, 5 Apr 2026]: GCMMF sales Rs 73,450 crore (+11.4%), Amul brand over Rs 1 lakh crore, over $10 billion at any 2025-26 rate (asserted), 36 lakh farmers, 18 unions, 31 million litres a day; Rs 121 crore (1973) x CPI 2025/1973 (39.5, World Bank) = Rs 4,780 crore -> 73,450 / 4,780 = 15x (COMPUTED, asserted); 80% [GCMMF-PRICE-NOV26, 11 Nov 2026], GCMMF's own figure; 31M x 365 x 1.03 kg / 253.81 MT = about 4.6% = about 1 litre in 20 (COMPUTED, approximate, asserted).",
 "Lines 78-95: sheltered from global competition, weak replication (political interference, cultural differences, caste), burden on women, 'behave like multinationals' [TIF-2019]; state interference [WB-OED-1998]; resignation 20 Mar 2006 after a majority of the board moved against him [UNI-2006]; Kaira union fat price Rs 875 -> 895 per kg (+2.3%) from 1 Dec 2026 and a 70 kg cattle feed bag Rs 1,720 -> 1,920 (+11.6%), as reported [DG-FAT-DEC26]; 'Operation Flood is not an all purpose poverty removal program.' (1987) [KURIEN-WB-2004]; 80 years since registration (asserted); 18,600 societies [AMUL-WEB].",
 "Chronology (make_beats reads any 4-digit year in `text`): take 1 (hook + chapter I) is exempt; after it years only move forward: take 2 1949-1955, take 3 1964, take 4 1964-2025, take 5 2025-2026, take 6 2026 only. Chapter VI's back-references (2019, 1998, 2006, 1987) are in words; their dates are ON SCREEN only.",
 "Pronunciation test (name_test40.py; small.en + medium.en, beam 5): Amul, Anand, Polson, Tribhuvandas Patel, pasteurising, UNICEF, Colombo Plan, F A O, milksheds, lakh, crore rupees, solids other than fat heard right; 'Samarkha' heard 'Samarka' (the aspirated kh softened: accepted); 'Kaira' heard 'Kyra' (medium) / 'Cairo' (small): accepted as KAI-ra ('Kayra' was heard 'Cairo' by both); 'Kurien' heard 'Kurian' (medium) / 'Korean' (small): accepted ('Koorien' garbled); 'Dalaya' heard 'DeLea' by both -> spoken 'Duh-laa-ya' (heard 'de la Aya': duh-LAA-ya, the right sounds); 'Milk Marketing' once heard 'Nook Marketing' by both (one seed): watch line 60.",
]


def main():
    doc = json.loads(P.read_text())
    ref = json.loads(REF.read_text())
    a = [(l["id"], l["text"], l["spoken"], l["gap_after"]) for t in doc["takes"] for l in t["lines"]]
    b = [(l["id"], l["text"], l["spoken"], l["gap_after"]) for t in ref["takes"] for l in t["lines"]]
    assert a == b, "the voiced fields changed: the voice is frozen"
    for t in doc["takes"]:
        for l in t["lines"]:
            i = l["id"]
            if i in H:
                l["hero"], l["typed"] = H[i]
            else:
                l["hero"], l["typed"] = PLAN[i], "PLAN"
    doc["fact_notes"] = NOTES
    P.write_text(json.dumps(doc, indent=1, ensure_ascii=False))
    print("hero / typed set for", len(a), "lines;", len(NOTES), "fact notes")


if __name__ == "__main__":
    main()
