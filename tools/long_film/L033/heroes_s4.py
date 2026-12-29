"""Rewrites hero / typed of lines 70-93 of films/L029_debt_payoff/script.json to what chapters/ch06.py and finale.py build;
asserts that text / spoken / gap_after / id / fact_notes and every other line are unchanged."""
import json, copy, pathlib
P = pathlib.Path("/home/user/money-channel/films/L029_debt_payoff/script.json")
d = json.load(open(P))
before = copy.deepcopy(d)
H = {
 70: ("ch6 A (card 6A, answering 5F's ? at once): P07 (a Nike store, Canada) with the blue tag JUNE 2017 on 'announced'; the 10-K's own name for the push, 'CONSUMER DIRECT OFFENSE', lights in blue on 'push'; NIKE DIRECT on 'directly', ITS OWN SHOPS + ITS APP on 'stores'; three strips of 25 studs laid out in pencil (EACH STRIP = 100% OF THE NIKE BRAND'S REVENUE · ONE STUD = 4%)",
      "JUNE 2017 · PHOTO: A NIKE STORE, CANADA · 'CONSUMER DIRECT OFFENSE' · NIKE DIRECT · ITS OWN SHOPS + ITS APP · EACH STRIP = 100% OF THE NIKE BRAND'S REVENUE · FISCAL 2017 · FISCAL 2024 · FISCAL 2026 · BLUE = SOLD DIRECT · BLACK = THE REST · ONE STUD = 4% · SOURCES: NIKE 10-K, FISCAL 2017 (ITS WORDS, 28%) · NIKE 10-K, FISCAL 2024 (44%) · NIKE 10-K · FISCAL 2026 (39%)"),
 71: ("ch6 A: the FISCAL 2017 strip is set down, 7 of 25 studs blue, and 28% lands on 'twenty-eight'; FISCAL 2024: 10.9 studs blue and 44% on 'forty-four'",
      "28% · 44%"),
 72: ("ch6 A: FISCAL 2026: 9.8 studs blue and 39% on 'thirty-nine'; 2024's level stays in pencil and a dashed blue mark drops from it onto the 2026 strip on 'slipped'",
      "39%"),
 73: ("ch6 B (card 6B): a RECREATED 10-K page (serif, a blue FISCAL 2026 index tab, FORM 10-K; the only other words are the filing's own: 'Repositioning NIKE Brand Digital as a full-price platform and reinvesting in wholesale distribution'), a pencil bracket on 'report', highlighted line by line on 'online' / 'full-price' / 'reinvesting' / 'wholesale'",
      "FORM 10-K · FISCAL 2026 · RECREATION · THE FILING'S OWN WORDS · SOURCE: NIKE 10-K · FISCAL 2026 (FILED JUL 15, 2026): ITS WORDS (THE QUOTE) AND ITS FIGURES · THE PAGE: RECREATION"),
 74: ("ch6 B: FISCAL 2026 VS 2025 at ONE STUD = $1 BILLION (AS ON CARD 1A): WHOLESALE $27.5B, 27.5 black studs (the extra 1.6 over 2025 set down on 'rose'), +6% on 'six'; NIKE DIRECT $17.7B, 18.8 blue studs, the last 1.1 go back to pencil on 'fell', −6% on 'six'",
      "FISCAL 2026 VS 2025 · WHOLESALE · $27.5B · +6% · NIKE DIRECT · $17.7B · −6% · FISCAL 2025: WHOLESALE $25.9B · NIKE DIRECT $18.8B · PENCIL = THE CHANGE · ONE STUD = $1 BILLION · AS ON CARD 1A"),
 75: ("ch6 C (card 6C): 1A's sheet again, 46.4 black studs (ONE STUD = $1 BILLION · THE SHEET OF CARD 1A); $46.4B lands on 'forty-six'; REVENUE · YEAR ENDED MAY 31, 2026 lights on 'revenue'; FY2024 $51.4B · FY2025 $46.3B",
      "NIKE TODAY · FISCAL 2026 · ONE STUD = $1 BILLION · THE SHEET OF CARD 1A · $46.4B · REVENUE · YEAR ENDED MAY 31, 2026 · FY2024 $51.4B · FY2025 $46.3B · SOURCE: NIKE 10-K · FISCAL 2026 (REVENUE, PROFIT, JORDAN BRAND) · NOT ADJUSTED FOR INFLATION"),
 76: ("ch6 C: PROFIT on the same scale: FY2024 5.7 blue studs ($5.7B); FY2026 3.1 studs set in blue on 'three' ($3.1B), the rest of 2024's in pencil; −45% on 'forty-five' (IN TWO YEARS · PENCIL = FY2024'S PROFIT)",
      "PROFIT · FY2024 · $5.7B · FY2026 · $3.1B · −45% · IN TWO YEARS · PENCIL = FY2024'S PROFIT"),
 77: ("ch6 C: 5E's swing tag swings in on 'bet' (THE BET, 1984) and JORDAN BRAND lands on it on 'Brand'; on 'seven' the first 7.0 of the 46.4 studs turn blue (a blue loop round them) and $7.0B lands; ≈ 15% on 'fifteen' (OF ALL SALES)",
      "THE BET, 1984 · JORDAN BRAND · $7.0B · ≈ 15% · OF ALL SALES"),
 78: ("ch6 D (card 6D): P08 (the Nike World Campus sign) with the blue tag PHIL KNIGHT · 'OUR CHAIRMAN EMERITUS' (the 10-K's words) on 'chairman'; WHO CONTROLS NIKE: 5B's chips, CLASS A lit on 'Class'; CLASS A STOCK = 100% as a leather strip: a blue thread is sewn along 79% of it on 'seventy-nine', ≈ 79% lands; SWOOSH, LLC · FORMED BY KNIGHT on 'company' (OF CLASS A · JUN 30, 2026)",
      "PHIL KNIGHT · 'OUR CHAIRMAN EMERITUS' · PHOTO: THE NIKE WORLD CAMPUS SIGN, OREGON · WHO CONTROLS NIKE · CHIPS AS ON CARD 5B · CLASS A · CLASS B · CLASS A STOCK = 100% · ≈ 79% · SWOOSH, LLC · FORMED BY KNIGHT · OF CLASS A · JUN 30, 2026 · SOURCE: NIKE 10-K · FISCAL 2026 (SWOOSH, LLC'S STAKE AT JUN 30, 2026; THE BOARD; ITS WORDS)"),
 79: ("ch6 D: four seats (a picture, not the board's size), three lit blue one by one on 'three-quarters': 3/4 OF THE SEATS · ELECTED BY CLASS A",
      "3/4 · OF THE SEATS · ELECTED BY CLASS A · FOUR SEATS: A PICTURE, NOT THE BOARD'S SIZE"),
 80: ("ch6 E (card 6E): THREE LESSONS (SINCE 1964 · 60+ YEARS on 'sixty'; FOR EDUCATION ONLY · NOT INVESTMENT ADVICE); three leather lesson tags laid out: 1 · CASH FIRST · 2 · A NAME IS EARNED · 3 · NEVER ONE SOURCE; the lesson-one picture laid out in pencil",
      "THREE LESSONS · SINCE 1964 · 60+ YEARS · FOR EDUCATION ONLY · NOT INVESTMENT ADVICE · 1 · CASH FIRST · 2 · A NAME IS EARNED · 3 · NEVER ONE SOURCE"),
 81: ("ch6 E: the tag 1 · CASH FIRST lights on 'one'; card 4C again: CARD 4C, AGAIN and STILL PROFITABLE light on 'growth', a steel punch goes through the last five of its 20 studs on 'cash': $5,000 SHORT (THE EXAMPLE · ONE STUD = $1,000)",
      "CARD 4C, AGAIN · STILL PROFITABLE · $5,000 SHORT · THE EXAMPLE · ONE STUD = $1,000"),
 82: ("ch6 E: 13.4 GUM studs set down (ONE STUD = $1 BILLION · GUM = TIED UP) and = $13.4B lands on 'thirteen'; TIED UP · MAY 31, 2026 lights on 'tied'; INVENTORY $7.5B on 'unsold'; OWED BY STORES $5.9B on 'bills'",
      "TIED UP · MAY 31, 2026 · INVENTORY · $7.5B · OWED BY STORES · $5.9B · = $13.4B · ONE STUD = $1 BILLION · GUM = TIED UP · SOURCES: NIKE 10-K · FISCAL 2026 (INVENTORIES, RECEIVABLES AT MAY 31, 2026) · CARD 4C: AN ILLUSTRATIVE EXAMPLE · NOT NIKE'S NUMBERS"),
 83: ("ch6 E: chips SIDE BUSINESS (1F's) on 'side' and HOUSEHOLD on 'household'; CASH, THEN GROWTH lights in blue on 'before': a row of ten pencil studs, four set in blue on 'cash', six in black on 'growth'",
      "SIDE BUSINESS · HOUSEHOLD · CASH, THEN GROWTH"),
 84: ("ch6 F (card 6F), the RIGHT half close: the tag 2 · A NAME IS EARNED lights on 'two' (FOR EDUCATION ONLY / NOT INVESTMENT ADVICE); 2C's $35 invoice (INVOICE: RECREATION) and 5C's plain ring; on 'thirty-five' a blue ring circles the invoice's $35 and $35 lands big (THE LOGO'S FEE, lit on 'Swoosh')",
      "2 · A NAME IS EARNED · FOR EDUCATION ONLY · NOT INVESTMENT ADVICE · INVOICE: RECREATION · $35 · THE LOGO'S FEE"),
 85: ("ch6 F right half: a blue thread is drawn from 1971 to 2026 and 55 YEARS lands on 'fifty-five'; PRODUCTS · ATHLETES on 'products'",
      "1971 · 2026 · 55 YEARS · PRODUCTS · ATHLETES"),
 86: ("ch6 F right half: YOUR REPUTATION on 'reputation', CHEAP AT FIRST on 'cheap'; a leather strip is sewn in blue stitch by stitch from 'builds' to 'promise' (A STITCH PER PROMISE KEPT)",
      "YOUR REPUTATION · CHEAP AT FIRST · A STITCH PER PROMISE KEPT"),
 87: ("ch6 F, the LEFT half close: the tag 3 · NEVER ONE SOURCE lights on 'three'; 1971 · BLUE RIBBON on 'Blue': its studs tied by 1F's blue threads to the chip ONITSUKA · ONE SUPPLIER, cut by the round knife on 'turned' (2A's cut); the chip goes pale",
      "3 · NEVER ONE SOURCE · FOR EDUCATION ONLY · NOT INVESTMENT ADVICE · 1971 · BLUE RIBBON · ONITSUKA · ONE SUPPLIER"),
 88: ("ch6 F left half: YOUR INCOME on 'income' (six studs set in blue, threads to EMPLOYER / CLIENT, lit on 'employer'); a second, thinner thread to SOURCE NO. 2 on 'second'; SMALL IS FINE on 'small'",
      "YOUR INCOME · EMPLOYER / CLIENT · SOURCE NO. 2 · SMALL IS FINE"),
 89: ("ch6 F: the camera pulls back to the whole card (the band below is laid out as it starts; the two lessons sink back a little, their tags and disclaimers stay bright): HINDSIGHT stamped in brown ink on 'hindsight'; SIMILAR BETS SANK OTHERS on 'companies'; A SURVIVOR'S STORY, NOT A RECIPE on 'failed'",
      "HINDSIGHT · SIMILAR BETS SANK OTHERS · A SURVIVOR'S STORY, NOT A RECIPE · ≈ 73,000 PEOPLE WORK AT NIKE TODAY · NIKE 10-K · FISCAL 2026"),
 90: ("ch6 F: the people as leather chips, each lit on its word: LUCK, PATIENT LENDERS, KNIGHT (on 'people'), BOWERMAN, DAVIDSON, NISSHO IWAI (on 'Japanese'), THOUSANDS MORE (≈ 73,000 PEOPLE WORK AT NIKE TODAY)",
      "LUCK · PATIENT LENDERS · KNIGHT · BOWERMAN · DAVIDSON · NISSHO IWAI · THOUSANDS MORE"),
 91: ("ch6 F: NO LONE GENIUS on 'genius'; a blue stitched loop closes round all the chips and A TEAM lands in blue on 'team'; the blue arrow points out left along the seam (into the turn: U6 is stamped, then the lift-off)",
      "NO LONE GENIUS · A TEAM"),
 92: ("FINALE: the lift-off to the whole bench (the right 40 % stays plain walnut for the end screen; every card's small type faded); on 'fast' card 1A ($46.4 BILLION beside its 46.4-stud sheet) glows",
      ""),
 93: ("FINALE: on 'pays' a glow of blue light runs the whole seam end to end and leaves it stitched brighter; on 'gap' card 4A (THE CASH GAP) glows; on 'trap' 1B's tag THE GROWTH TRAP glows (1A pulses); after the last word the closing line under the hide: FOR EDUCATION ONLY · NOT INVESTMENT ADVICE / NOT AFFILIATED WITH NIKE",
      "FOR EDUCATION ONLY · NOT INVESTMENT ADVICE · NOT AFFILIATED WITH NIKE"),
}
for t in d["takes"]:
    for l in t["lines"]:
        if l["id"] in H:
            l["hero"], l["typed"] = H[l["id"]]
for tb, ta in zip(before["takes"], d["takes"]):
    for lb, la in zip(tb["lines"], ta["lines"]):
        for k in ("id", "text", "spoken"):
            assert lb[k] == la[k]
        assert lb.get("gap_after") == la.get("gap_after")
        if not 70 <= lb["id"] <= 93:
            assert lb == la
assert before["fact_notes"] == d["fact_notes"] and before["title"] == d["title"]
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False)
print("heroes 70-93 rewritten")
