"""Stage 2: set hero / typed of lines 18-48 to what chapters 2-3 build. Asserts text / spoken / gap_after / id unchanged."""
import json, pathlib, copy
P = pathlib.Path("/home/user/money-channel/films/L030_upi/script.json")
d = json.loads(P.read_text())
before = [(l["id"], l["text"], l["spoken"], l.get("gap_after")) for t in d["takes"] for l in t["lines"]]
H = {
18: ("position 2A: THE DIRECTORY CARD (RECREATION, generic) hangs over a chrome holder and drops in on 'address'; a cord runs to a jack, A BANK ACCOUNT, which lights",
     "THE IDEA · ONE ADDRESS PER ACCOUNT · VIRTUAL ADDRESS · RECREATION · A BANK ACCOUNT · VIRTUAL ADDRESSES: · PIB · 24 MAR 2025 · AN EXAMPLE ADDRESS, NOT A REAL ONE"),
19: ("2A: name@bank types on the card as it is spoken; '@bank' turns green and UPI ID lights on 'I-D'",
     "name@bank · UPI ID · \"A UNIQUE VIRTUAL ID\" · IMF · 25 JUN 2025"),
20: ("position 2B: the patchboard: 1F's NPCI switch, five APP plugs corded in, six BANK jacks; three calls put through, app to bank, on 'pay' / 'any address' / 'any bank'",
     "ANY TO ANY · THE SHARED SWITCH · NPCI · APP · BANK · GENERIC APPS AND BANKS · IMF FINTECH NOTE 2025/004 · 25 JUN 2025"),
21: ("2B: PAY · PUSH: payer -> payee on 'push'; REQUEST · APPROVE · PULL: a request back on 'request', a tick and the money on 'approve'",
     "PAY · PUSH · PAYER · PAYEE · REQUEST · APPROVE · PULL · \"PUSH (PAY) AND PULL (RECEIVE)\""),
22: ("2B: the plate INTEROPERABLE lights on 'interoperability'", "INTEROPERABLE"),
23: ("position 2C: one APP plate corded to a BANK jack whose ivory lamps are the money; THE APP HOLDS NO MONEY on 'app'; THE MONEY STAYS HERE, ringed, on 'stays'",
     "WHERE THE MONEY SITS · APP · BANK · THE APP HOLDS NO MONEY · THE MONEY STAYS HERE · \"FUNDS REMAIN IN USERS' BANK ACCOUNTS\" · IMF · 25 JUN 2025 · PIB · 24 MAR 2025"),
24: ("2C: two more cords run from the app to two more bank jacks on 'several'", "ONE APP, MANY ACCOUNTS"),
25: ("2C: TWO FACTORS: a generic phone outline lights on 'phone', PIN dots fill on 'PIN' (RECREATIONS)",
     "TWO FACTORS · 1 · THE PHONE · 2 · THE PIN · RECREATION · A GENERIC PHONE AND PIN PAD · PIB RESEARCH · 24 AUG 2026"),
26: ("position 2D (four quarters, each lit on its word): a QR sticker (EXAMPLE, not scannable) is scanned on 'scan'",
     "EXAMPLE · SCAN TO PAY · EXAMPLE · NOT A REAL CODE · RECREATION · QR PAYMENTS: PIB, MAR 2025"),
27: ("2D: 1E's 24-hour clock returns small; the layers UPI over IMPS; BUILT OVER IMPS lights on 'I-M-P-S'",
     "IMPS · UPI · BUILT OVER IMPS · IMF FINTECH NOTE · 25 JUN 2025"),
28: ("2D: INDIA STACK: three stacked strips; PAYMENTS · UPI on 'layer' (ringed), IDENTITY · AADHAAR on 'identity', DATA · DIGILOCKER on 'data'",
     "INDIA STACK · IMF WP 23/78 · 31 MAR 2023 · DATA · DIGILOCKER · PAYMENTS · UPI · IDENTITY · AADHAAR"),
29: ("2D: a face outline (no person) locks on on 'face', an arrow, PIN dots fill on 'PIN'",
     "FACE AUTHENTICATION · 2025 · SETTING THE PIN · PIB · 24 AUG 2026 · AN OUTLINE, NOT A PERSON"),
30: ("position 2E: PILOT · 11 APR 2016 lights on 'eleventh'; 21 bank jacks light and 21 lands on 'twenty-one'",
     "THE LAUNCH · 2016 · PILOT · 11 APR 2016 · 21 · BANKS · ONE JACK = ONE BANK · PILOT: PIB · 24 AUG 2026 · NEWS ON AIR · 1 MAY 2026"),
31: ("2E: PUBLIC · 25 AUG 2016 lights on 'twenty-fifth'", "PUBLIC · 25 AUG 2016 · PUBLIC: NPCI, AS REPORTED BY PTI · 25 AUG 2016"),
32: ("2E: the debut month: 9 lamps (one lamp = 10,000 payments) and ≈ 90,000 on 'ninety'; ≈ 9 SECONDS OF UPI TODAY on 'payments'; the board barely glows",
     "THE DEBUT MONTH · AUG 2016 · ONE LAMP = 10,000 PAYMENTS · ≈ 90,000 · PAYMENTS · REPORTED, APPROXIMATE · MINISTRY OF FINANCE, AS REPORTED · BUSINESS TODAY · 24 AUG 2026 · ≈ 9 SECONDS OF UPI TODAY · AT NOV 2026'S AVERAGE RATE"),
33: ("position 2F: a calendar strip 25 AUG -> 5 SEP 2016: day lamps run on 'Eleven days', 11 DAYS lands; 5 SEP turns green on 'fifth'; JIO SERVICES BEGIN on 'Jio'",
     "AUG 2016 · SEP 2016 · 11 DAYS · UPI LIVE · NPCI · 25 AUG 2016 · JIO SERVICES BEGIN · RIL MEDIA RELEASE · 2 SEP 2016"),
34: ("2F: MOBILE DATA COST: ten ivory lamps, nine go dark on 'ninety'; −90% lands",
     "MOBILE DATA COST · −90% · IMF: AFTER A NEW OPERATOR ARRIVED, 2016 · ONE LAMP = A TENTH OF THE EARLIER COST · IMF WORKING PAPER 23/78 · 31 MAR 2023"),
35: ("2F: the plate ? -> 8 NOV 2016 on 'eighth' (the open loop); the green arrow out left (the turn: U2, J3)", "8 NOV 2016"),
36: ("position 3A: a breaker trips and 86 of 100 ivory lamps (the value of all notes) go dark on 'eighty-six'; ≈ 86% lands; the board's glow steps up",
     "THE SHOCK · ALL NOTES, BY VALUE · ON · OFF · 8 NOV 2016 · ≈ 86% · OF ALL NOTES, BY VALUE · NO LONGER LEGAL TENDER · RBI ANNUAL REPORT 2016-17 · 30 AUG 2017 · ONE LAMP = 1% OF ALL NOTES, BY VALUE"),
37: ("3A: DEMONETISATION as a plain label on its word", "DEMONETISATION"),
38: ("position 3B: 1B's field, the same scale: 15.9 lamps light in its corner on 'fifteen', ringed; the whole field = 88.6 crore QR codes (Sep 2026); P02 a card at a terminal",
     "ONE LAMP = 1 LAKH · THE SAME SCALE · 15.9 LAKH · CARD MACHINES · NOV 2016 · RBI BULLETIN · 10 JAN 2017 · A CARD AT A TERMINAL · PHOTO: RAWPIXEL.COM · CC0 · THE WHOLE FIELD: 88.6 CRORE QR CODES · SEP 2026"),
39: ("position 3C: two typed cards (RECREATIONS of the IMF note's own words): its sentence on the shock highlighted line by line from 'shock'",
     "IN THE IMF'S OWN WORDS · IMF FINTECH NOTE 2025/004 · \"THE NOVEMBER 2016 DEMONETIZATION SHOCK SHARPLY INCREASED DEMAND FOR NON-CASH PAYMENT FORMS\" · RECREATION · 25 JUN 2025"),
40: ("3C: the research's summary in plain type on 'chose'; the note's title, 'The Value of Interoperability' highlighted on 'worked'",
     "THE NOTE'S TITLE · \"GROWING RETAIL DIGITAL PAYMENTS: THE VALUE OF INTEROPERABILITY\" · IMF, IN SUMMARY: SAMPLED USERS INCREASINGLY CHOSE INTEROPERABLE UPI"),
41: ("position 3D: THE JUMP: three lamp columns of one scale (ONE LAMP = 1 LAKH PAYMENTS A MONTH): ≈ 3 LAKH (NOV 2016) on 'three', ≈ 20 LAKH (DEC) on 'twenty'; REPORTED · APPROXIMATE",
     "≈ 3 LAKH · NOV 2016 · ≈ 20 LAKH · DEC 2016 · THE JUMP · UPI PAYMENTS A MONTH · REPORTED · APPROXIMATE · PRESS REPORTS OF JAN-FEB 2017 · CITING NPCI AND RBI DATA · OUTLETS DIFFER · ONE LAMP = 1 LAKH PAYMENTS A MONTH · ONE SCALE · REPORTED, APPROXIMATE"),
42: ("3D: BHIM APP · LAUNCHED DEC 2016 (plain strip, no logo) lights on 'Bheem'", "BHIM APP · LAUNCHED DEC 2016 · PIB RESEARCH · 24 AUG 2026 · PLAIN TYPE, NO LOGO"),
43: ("3D: ≈ 42 LAKH (JAN 2017) column on 'forty-two'; the board's glow rises", "≈ 42 LAKH · JAN 2017"),
44: ("position 3E: THE SPARK: three strips light on their words: CHEAP DATA (2F's lamps), A PHONE (2C's phone), ONE ADDRESS (2A's card)",
     "THE SPARK · 2016 · CHEAP DATA · −90% (IMF) · A PHONE · TWO FACTORS · ONE ADDRESS · ANY APP, ANY BANK · name@bank · FROM CHAPTER II · IMF WORKING PAPER 23/78 · 31 MAR 2023"),
45: ("position 3F: THE RULE: the shop fee's plates laid out with ? (before 2020 / from 1 Jan 2020); the header lights on 'rule'",
     "THE RULE · THE FEE A SHOP PAYS (MDR) · BEFORE 2020 · FROM 1 JAN 2020 · UPI ≤ ?% · DEBIT CARDS ≤ ?% · UPI · ? · RUPAY DEBIT · ?"),
46: ("3F: FROM 1 JAN 2020 lights on 'January', the law on 'law'; UPI · ZERO and RUPAY DEBIT · ZERO land on 'zero'",
     "UPI · ZERO · RUPAY DEBIT · ZERO · BY LAW: PAYMENT AND SETTLEMENT SYSTEMS ACT S.10A · INCOME-TAX ACT S.269SU · PIB / MINISTRY OF FINANCE · 24 MAR 2025"),
47: ("3F: the old caps land: UPI ≤ 0.3% on 'point three' (struck through), DEBIT CARDS ≤ 0.9% on 'point nine'; other debit cards keep their cap",
     "UPI ≤ 0.3% · DEBIT CARDS ≤ 0.9% · OTHER DEBIT CARDS: STILL UP TO 0.9% · NPCI, 2026"),
48: ("3F: PAYER ₹0 and SHOP ₹0 with green ticks on 'pay' / 'accept'; IV · THE CURVE on 'fast'; a green ? on 'grow'; the arrow out right (the turn: U3, J4)",
     "PAYER · ₹0 · SHOP · ₹0 · PAYER: PAYMENTS COUNCIL OF INDIA · 7 AUG 2026 · IV · THE CURVE · ?"),
}
for t in d["takes"]:
    for l in t["lines"]:
        if l["id"] in H:
            l["hero"], l["typed"] = H[l["id"]]
after = [(l["id"], l["text"], l["spoken"], l.get("gap_after")) for t in d["takes"] for l in t["lines"]]
assert before == after
P.write_text(json.dumps(d, indent=1, ensure_ascii=False))
print("hero/typed set for", len(H), "lines; text/spoken/gap unchanged")
