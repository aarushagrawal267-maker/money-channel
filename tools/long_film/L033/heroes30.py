"""Writes hero / typed of every line of films/L030_upi/script.json (stage 1: lines 1-17 = what chapter 1 builds; lines
18-102 = stage 1's plan from LAYOUT.md). Asserts that text / spoken / gap_after are unchanged (the voice is frozen)."""
import hashlib
import json
import pathlib

P = pathlib.Path("/home/user/money-channel/films/L030_upi/script.json")
doc = json.loads(P.read_text())


def sig(d):
    return hashlib.md5(json.dumps([(l["id"], l["text"], l["spoken"], l["gap_after"]) for t in d["takes"] for l in t["lines"]]).encode()).hexdigest()


before = sig(doc)
H = {
    1: ("FRAME 0 (position 1A): 9,500 (huge) / PAYMENTS EVERY SECOND / ON AVERAGE · NOVEMBER 2026 over the call meter "
        "counting payments since frame 0 at that average (a clock), the whole switchboard's lamps blazing; right a dark 10 x 10 "
        "lamp square, ??%, the unlit ₹0 row; all on screen at t = 0",
        "UPI IN INDIA · NOVEMBER 2026 · 9,500 · PAYMENTS EVERY SECOND · ON AVERAGE · NOVEMBER 2026 · SINCE THIS FILM BEGAN, "
        "AT THAT RATE · NPCI DATA FOR NOV 2026, AS REPORTED · BUSINESS TODAY, INC42 · 1 DEC 2026"),
    2: ("1A: 87 of the 100 lamps light green from the bottom on 'one system'; 87% lands on 'U-P-I'",
        "87% · OF ALL DIGITAL · PAYMENTS, BY COUNT · RBI · SEPTEMBER 2026 · ONE LAMP = 1% OF THEM"),
    3: ("1A: ₹0 / FEE FOR CONSUMERS lights on 'free'", "₹0 · FEE FOR CONSUMERS · PAYMENTS COUNCIL OF INDIA · "
        "7 AUG 2026 · NPCI MDR FAQ · 15 SEP 2026"),
    4: ("position 1B: ONE LAMP = 1 LAKH, one field of 115 x 77 lamp caps; the camera pushes in on its corner, where the first "
        "13.86 lamps light on 'thirteen' (ringed, an arrow), 13.9 LAKH / CARD MACHINES · MARCH 2016 beside them; P01 a card machine",
        "ONE LAMP = 1 LAKH · ONE SCALE · 13.9 LAKH · CARD MACHINES · MARCH 2016 · A CARD MACHINE · PHOTO: JEEPERSMEDIA, CC BY 2.0"),
    5: ("1B: the camera pulls back as the whole field sweeps on (8,855 lamps) on 'eighty-eight'; 88.6 CRORE lands",
        "88.6 CRORE · QR CODES FOR UPI · SEP 2026 · RBI: STATIC QR CODES ONLY · CARD MACHINES, MARCH 2016"),
    6: ("1B: ×639 on an ivory plate in the middle of the lit field on 'six hundred'",
        "×639 · QR CODES FOR EACH 2016 CARD MACHINE"),
    7: ("position 1C: a rail of eleven year-lamps 2016 -> 2026 fills on 'ten years'; A CASH COUNTRY / 9,500 A SECOND light; "
        "right, five dark designation strips (the film's chapters)",
        "IN THIS FILM · 2016 · 2026 · A CASH COUNTRY · 9,500 A SECOND"),
    8: ("1C: the strips' lamps light as the voice names them: II THE IDEA on 'works', III THE SHOCK and IV THE CURVE on 'took', "
        "VI THE CRACKS on 'crack'", "II · THE IDEA · III · THE SHOCK · IV · THE CURVE · V · THE BILL · VI · THE CRACKS · THE CHAPTERS AHEAD"),
    9: ("1C: THE BILL · CHAPTER V (a green tag) and the plate ₹ ? CRORE A YEAR light on 'bill'; strip V lights (the open loop)",
        "THE BILL · CHAPTER V · ₹ ? CRORE A YEAR"),
    10: ("position 1D: the switchboard's lamps go nearly dark on 'Ten' (ten years ago); P05 an Indian vegetable market; dark "
         "lamp blocks and rows laid out", "2015-16 · DEBIT CARDS · AN INDIAN VEGETABLE MARKET · PHOTO: SHANKAR S., CC BY 2.0"),
    11: ("1D: ONE LAMP = 10 CRORE: 80.7 ivory lamps (ATM withdrawals) and 11.7 green lamps (shop payments) light on 'nine'; "
         "87% and 13% land", "87% · AT ATMS: 807 CRORE · 13% · AT SHOPS: · 117 CRORE · ONE LAMP = 10 CRORE · DEBIT CARDS · "
         "RBI BULLETIN · 10 JAN 2017 · YEAR 2015-16"),
    12: ("1D: INDIA 6.7 lamps on 'six point', CHINA 14.4 on 'fourteen' (one lamp = one)",
         "INDIA · 6.7 · CHINA · 14.4 · CARD TRANSACTIONS A PERSON · ONE LAMP = ONE · RBI · CONCEPT PAPER ON CARD ACCEPTANCE · 8 MAR 2016"),
    13: ("position 1E: two 24-hour exchange clocks; NEFT's batch dots inside bank hours appear on 'batches' (an illustration)",
         "BEFORE UPI · TWO RAILS BETWEEN BANKS · NEFT · IN BATCHES · BEFORE 16 DEC 2019 · ILLUSTRATION: TIMES NOT TO SCALE · RBI, 6 DEC 2019"),
    14: ("1E: IMPS 22 CRORE lands on 'twenty-two'", "IMPS · 22 CRORE · TRANSFERS, ALL OF 2015-16 · RBI BULLETIN · 10 JAN 2017 · YEAR 2015-16"),
    15: ("1E: an arrow to the right clock; a green sector of 6.4 hours sweeps on 'six and a half'; ≈ 6.4 HOURS lands",
         "ONE UPI DAY, NOV 2026 · ≈ 6.4 HOURS"),
    16: ("position 1F: the banks' shared switch: NPCI in a chrome ring (lit green on 'N-P-C-I'), five generic APP plugs left, "
         "six generic BANK jacks right", "THE BANKS' SHARED SWITCH · NPCI · NON-PROFIT · SINCE DEC 2008 · BACKED BY BANKS, WITH "
         "RBI AND INDIAN BANKS' ASSOCIATION GUIDANCE · RBI · POLICY PAPER · 21 JAN 2019 · APP · BANK · APPS AND BANKS: GENERIC, NO NAMES"),
    17: ("1F: patch cords run from the five APP plugs into the switch on 'connect', the six BANK lamps light on 'every bank'; on "
         "'trickle' they go dark but one faint flickering lamp; the green arrow out right along the trunk line (the turn: U1, J2)",
         "THE FIRST MONTHS: A TRICKLE"),
    # ---- II (stage 2 plan)
    18: ("2A: an exchange directory card (RECREATION, generic) slides into a chrome holder on 'address'", "AN EXAMPLE ADDRESS · RECREATION"),
    19: ("2A: name@bank typed on the card; '@bank' lights green on 'I-D'", "name@bank"),
    20: ("2B: the patchboard: generic APP plugs left, BANK jacks right, 1F's NPCI switch between; cords patch any app to any bank", "APP · BANK"),
    21: ("2B: PAY (push) and REQUEST -> APPROVE (pull) as two green arrows", "PAY · REQUEST · APPROVE"),
    22: ("2B: a plate INTEROPERABLE · IMF FINTECH NOTE 2025/004 (25 JUN 2025)", "INTEROPERABLE · IMF FINTECH NOTE 2025/004 · 25 JUN 2025"),
    23: ("2C: a bank jack whose balance lamps stay in the bank; the app is only a cord", "THE MONEY STAYS HERE"),
    24: ("2C: one app plug, three cords to three bank jacks", "THREE ACCOUNTS"),
    25: ("2C: TWO FACTORS: a generic phone outline + a PIN pad (RECREATION), each lighting", "TWO FACTORS · RECREATION"),
    26: ("2D: a QR sticker (RECREATION / EXAMPLE, generic pattern, not scannable)", "QR · EXAMPLE · RECREATION"),
    27: ("2D: 1E's IMPS rail returns as a small dial: BUILT OVER IMPS (IMF 2025)", "BUILT OVER IMPS · IMF · 25 JUN 2025"),
    28: ("2D: INDIA STACK as three stacked strips IDENTITY (AADHAAR) · PAYMENTS (UPI) · DATA (IMF WP 23/78)",
         "INDIA STACK · IDENTITY (AADHAAR) · PAYMENTS (UPI) · DATA · IMF WORKING PAPER 23/78"),
    29: ("2D: a face outline (no person) -> PIN (PIB 24 AUG 2026: 2025)", "FACE CHECK · PIN · PIB · 24 AUG 2026"),
    30: ("2E: the launch strips: PILOT · 11 APR 2016 · 21 BANKS; 21 bank jacks light on 'twenty-one'", "PILOT · 11 APR 2016 · 21 BANKS"),
    31: ("2E: PUBLIC · 25 AUG 2016", "PUBLIC · 25 AUG 2016"),
    32: ("2E: FIRST MONTH ≈ 90,000 (REPORTED, APPROXIMATE) as a short lamp row (one lamp = 10,000); the board barely glows",
         "FIRST MONTH · ≈ 90,000 · REPORTED · APPROXIMATE"),
    33: ("2F: a calendar strip 25 AUG -> 5 SEP 2016 = 11 DAYS; JIO SERVICES FROM 5 SEP 2016 (RIL, 2 SEP 2016)", "11 DAYS · 5 SEP 2016 · RIL MEDIA RELEASE · 2 SEP 2016"),
    34: ("2F: mobile data cost −90% as a lamp bar 10 -> 1 (IMF WP 23/78)", "MOBILE DATA COST −90% · IMF WORKING PAPER 23/78 · 31 MAR 2023"),
    35: ("2F: the date plate 8 NOV 2016 lights on 'eighth' (the open loop); arrow out left", "8 NOV 2016"),
    # ---- III
    36: ("3A: a 10 x 10 block of ivory lamps (the value of notes in circulation): 86 go dark at once on 'eighty-six'; a breaker trips",
         "≈ 86% · 8 NOV 2016 · RBI ANNUAL REPORT 2016-17 · 30 AUG 2017"),
    37: ("3A: the block holds dark; the word as a plain label at most", ""),
    38: ("3B: 15.9 LAKH CARD MACHINES · NOV 2016 on 1B's scale (15.9 lamps, tiny)", "15.9 LAKH · CARD MACHINES · NOV 2016 · ONE LAMP = 1 LAKH"),
    39: ("3C: the IMF's own words on a typed card (RECREATION of a quote), highlighted", "\"SHARPLY INCREASED DEMAND FOR NON-CASH PAYMENT FORMS\" · IMF · 25 JUN 2025"),
    40: ("3C: the second quote highlighted", "\"INCREASINGLY CHOSE INTEROPERABLE UPI\""),
    41: ("3D: THE JUMP (ONE LAMP = 1 LAKH, REPORTED, APPROXIMATE): lamp columns ≈ 3 LAKH (NOV 2016), ≈ 20 LAKH (DEC)",
         "≈ 3 LAKH · NOV 2016 · ≈ 20 LAKH · DEC 2016 · REPORTED · APPROXIMATE"),
    42: ("3D: BHIM APP · DEC 2016 (PIB) as a plain strip (no logo)", "BHIM APP · DEC 2016 · PIB"),
    43: ("3D: ≈ 42 LAKH (JAN 2017) column; the board's glow rises", "≈ 42 LAKH · JAN 2017"),
    44: ("3E: three strips light: CHEAP DATA −90% · A PHONE · ONE ADDRESS", "CHEAP DATA −90% · A PHONE · ONE ADDRESS"),
    45: ("3F: the fee plates UPI ≤ 0.3% and DEBIT CARDS ≤ 0.9% laid out", "MDR"),
    46: ("3F: both struck to ZERO · FROM 1 JAN 2020 · PSS ACT S.10A, IT ACT S.269SU (PIB 24 MAR 2025)",
         "ZERO · FROM 1 JAN 2020 · PSS ACT S.10A · IT ACT S.269SU · PIB · 24 MAR 2025"),
    47: ("3F: the old caps light: 0.3% (UPI) and 0.9% (debit cards)", "UPI ≤ 0.3% · DEBIT CARDS ≤ 0.9%"),
    48: ("3F: PAYER ₹0 and SHOP ₹0 with green ticks; a green ? on 'grow'; arrow out right", "PAYER ₹0 · SHOP ₹0"),
    # ---- IV
    49: ("4A: THE CURVE: lamp columns for every month (ONE LAMP = 10 CRORE PAYMENTS A MONTH, x by date); 1 BN · OCT 2019 · 38 MONTHS IN",
         "ONE LAMP = 10 CRORE PAYMENTS A MONTH · 1 BN · OCT 2019 · 38 MONTHS IN"),
    50: ("4A: the columns light to MAR 2022; 5 BN tag", "5 BN · MAR 2022"),
    51: ("4A: a small plate at 2022: ACI: 46% OF THE WORLD'S REAL-TIME PAYMENTS", "ACI WORLDWIDE · 46% · 2022"),
    52: ("4A: a plate at Feb 2023: PAYNOW LINK · 21 FEB 2023 (MAS)", "PAYNOW · 21 FEB 2023 · MAS"),
    53: ("4A: 10 BN · AUG 2023; ACI: 49% (2023)", "10 BN · AUG 2023 · ACI · 49% · 2023"),
    54: ("4A: 20 BN · AUG 2025, ×1.89 in two years; the camera rides the curve, the board's glow rising", "20 BN · AUG 2025 · ×1.89"),
    55: ("4B: OCT 2026 25.47 BILLION (REPORTED)", "25.47 BILLION · OCT 2026 · REPORTED"),
    56: ("4B: NOV 2026 24.72 BILLION · ₹31.13 LAKH CRORE", "24.72 BILLION · ₹31.13 LAKH CRORE · NOV 2026 · REPORTED"),
    57: ("4B: ≈ 824 MILLION A DAY; 1A's call meter returns", "≈ 824 MILLION A DAY"),
    58: ("4C: ONE LAMP = 1 CRORE: FY 2016-17 = 1.79 lamps vs FY 2025-26 = 24,162 lamps (a field), OVER 13,000×", "FY 2016-17 · FY 2025-26 · OVER 13,000×"),
    59: ("4C: value OVER 4,000×", "VALUE · OVER 4,000×"),
    60: ("4C: bank jacks 21 -> 741", "21 · 741 · BANKS LIVE"),
    61: ("4C: 55.49 CRORE USERS SIGNED UP (JUN 2026), ≈ 40 A MONTH EACH", "55.49 CRORE · JUN 2026 · ≈ 40 A MONTH"),
    62: ("4D: two lamp bars on one scale laid out (one lamp = ₹100)", "AVERAGE PAYMENT"),
    63: ("4D: ≈ ₹3,900 (FY17) vs ≈ ₹1,260 (NOV 2026)", "≈ ₹3,900 · FY 2016-17 · ≈ ₹1,260 · NOV 2026"),
    64: ("4D: 86% OF SHOP PAYMENTS UNDER ₹500 (FY26) as a 100-lamp square; P05 / P03", "86% · UNDER ₹500 · FY 2025-26"),
    65: ("4E: two 100-lamp squares: ≈ 86% by count vs 9.7% by value (FY26); RTGS in plain type", "BY COUNT · BY VALUE · 9.7%"),
    66: ("4F: eleven jacks with the countries' names, lit", "11 COUNTRIES · PIB · 24 AUG 2026"),
    67: ("4F: 1C's ₹ ? CRORE A YEAR plate returns (the open loop); arrow out left", "₹ ? CRORE A YEAR"),
    # ---- V
    68: ("5A: three strips SERVERS · FRAUD CHECKS · BANK SUPPORT", "SERVERS · FRAUD CHECKS · BANK SUPPORT"),
    69: ("5A: ₹20,000 CRORE A YEAR = 200 lamps (ONE LAMP = ₹100 CRORE), INDUSTRY ESTIMATE, CITED BY NPCI",
         "₹20,000 CRORE · EACH YEAR · INDUSTRY ESTIMATE · NPCI MDR FAQ · 15 SEP 2026 · ONE LAMP = ₹100 CRORE"),
    70: ("5A: ≈ ₹55 CRORE A DAY", "≈ ₹55 CRORE A DAY"),
    71: ("5B: the incentive's lamp columns laid out", "INCENTIVE"),
    72: ("5B: ₹1,389 / ₹2,210 / ₹3,631 CRORE (FY22-FY24, REPORTED) on the same scale", "₹1,389 · ₹2,210 · ₹3,631 CRORE · REPORTED"),
    73: ("5B: the 2024-25 scheme's split 80% · 10% · 10% (UPTIME > 99.5%)", "2024-25 · 80% · 10% · 10% · UPTIME > 99.5%"),
    74: ("5C: 200 lamps vs 20 lamps (₹2,000 CRORE, 2026-27): ABOUT A TENTH (the bill, paid off)", "₹2,000 CRORE · 2026-27"),
    75: ("5C: the other 180 lamps labelled BANKS AND PAYMENT COMPANIES", "BANKS · PAYMENT FIRMS"),
    76: ("5D: wallet (PPI) shop payments above ₹2,000: up to 1.1% since 1 APR 2023", "WALLETS · ≤ 1.1% · SINCE 1 APR 2023"),
    77: ("5D: CUSTOMER ₹0", "CUSTOMER ₹0"),
    78: ("5E: the announced fee as a designation card (15 SEP 2026, NPCI MDR FAQ)", "15 SEP 2026 · NPCI MDR FAQ"),
    79: ("5E: 0.4% ABOVE ₹2,000 · CAP ₹300 · SMALL SHOPS EXEMPT; example ₹5,000 -> ₹20", "0.4% · ₹2,000 · CAP ₹300 · ₹5,000 -> ₹20"),
    80: ("5E: STATUS plate from facts.FEE_STATUS_S (screen only)", "STATUS: ON HOLD · AS OF 27 DEC 2026"),
    81: ("5F: a 100-lamp square, 95 green: MORE THAN 95% ARE UP TO ₹2,000", "95% · ≤ ₹2,000"),
    82: ("5F: arrow out right", ""),
    # ---- VI
    83: ("6A: a calendar strip 26 MAR · 2 APR · 12 APR 2025 (17 DAYS); the board's lamps dip dark on 'disrupted'", "26 MAR · 2 APR · 12 APR 2025 · 17 DAYS"),
    84: ("6A: source plate NEWS ON AIR / GREATER KASHMIR · 12 APR 2025 (the spoken words are not typed)", "NPCI · 12 APR 2025"),
    85: ("6A: the board's lamps return", ""),
    86: ("6B: FRAUD laid out calm (no red)", "FRAUD"),
    87: ("6B: 17.25 LAKH CASES (FY 2025-26; LOK SABHA WRITTEN REPLY, 21 DEC 2026, AS REPORTED)", "17.25 LAKH CASES · FY 2025-26 · REPORTED"),
    88: ("6B: ₹1,300 CRORE; ≈ ₹4 PER ₹1 LAKH PAID as a long lamp rail with a ₹4 sliver", "₹1,300 CRORE · ≈ ₹4 PER ₹1 LAKH PAID"),
    89: ("6B: the sliver ringed", ""),
    90: ("6B: four safeguard strips DEVICE BINDING · PIN · DAILY LIMITS · NPCI FRAUD MONITORING", "DEVICE BINDING · PIN · DAILY LIMITS"),
    91: ("6C: a 100-lamp square laid out", "CONCENTRATION"),
    92: ("6C: PhonePe 45 lamps, Google Pay 32 lamps (plain type, REPORTED, NOV 2026)", "PHONEPE 45.30% · GOOGLE PAY 31.68% · REPORTED"),
    93: ("6C: the 30% CAP line across; ANNOUNCED NOV 2020", "30% CAP · ANNOUNCED NOV 2020"),
    94: ("6C: DEADLINES 31 DEC 2022 -> 31 DEC 2024 -> 31 DEC 2026; facts.CAP_STATUS_S (screen only)",
         "31 DEC 2022 · 31 DEC 2024 · 31 DEC 2026 · STATUS: DEADLINE 31 DEC 2026 · AS OF 27 DEC 2026"),
    95: ("6D: NOV 2025 20.47 BN vs NOV 2026 24.72 BN on 4A's scale: +21%", "+21% · NOV 2025 · NOV 2026"),
    96: ("6E: three lever keys laid out", "THREE LESSONS"),
    97: ("6E: key one thrown: WHO PAYS?", "WHO PAYS?"),
    98: ("6E: key two thrown: ₹1,260 A TIME; P04", "₹1,260 A TIME"),
    99: ("6F: a generic phone (RECREATION): PAYING: A NAME? and a PIN pad", "NAME FIRST · RECREATION"),
    100: ("6F: RECEIVING: NO PIN; arrow out left; the turn onto U6 and the lift-off", "RECEIVING: NO PIN"),
    101: ("FINALE: the whole switchboard, the lamps ablaze on 'Now'; the call meter glows on 'nine thousand'", "FOR EDUCATION ONLY · NOT FINANCIAL ADVICE"),
    102: ("FINALE: the board settles; the closing line under it, left of 56 % (end screen)", "NOT AFFILIATED WITH NPCI OR ANY APP OR BANK"),
}
for t in doc["takes"]:
    for l in t["lines"]:
        h, ty = H[l["id"]]
        l["hero"], l["typed"] = h, ty
assert sig(doc) == before
P.write_text(json.dumps(doc, indent=1, ensure_ascii=False))
print("hero/typed written for", sum(len(t["lines"]) for t in doc["takes"]), "lines; text/spoken/gap unchanged")
