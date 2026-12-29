"""Rewrites hero / typed of lines 42-69 of films/L029_debt_payoff/script.json to what chapters/ch04.py and ch05.py build;
asserts that text / spoken / gap_after / id / fact_notes and every other line are unchanged."""
import json, copy, pathlib
P = pathlib.Path("/home/user/money-channel/films/L029_debt_payoff/script.json")
d = json.load(open(P))
before = copy.deepcopy(d)
H = {
 42: ("ch4 A (card 4A, THE CASH GAP: a picture, no figures): 1B's blue tag THE GROWTH TRAP · CHAPTER IV comes back (a pulse after 'trap'); a pattern-maker's rule marked in MONTHS (no numerals), 3F's blue ? over it; on 'factories' the FACTORY chip lights and blue studs hang under the rule at month 0 (PAID UP FRONT); as the months pass a row of punched holes opens along the rule (CASH STILL OUT); on 'pay' a taller blue column stands over the rule months later (STORES · PAY MONTHS LATER; its top stud + PROFIT), the bracket closes and the ? becomes THE CASH GAP",
      "THE GROWTH TRAP · CHAPTER IV · ? · THE CASH GAP · FACTORY · PAID UP FRONT · STORES · PAY MONTHS LATER · MONTHS · + PROFIT · CASH · CASH STILL OUT · A PICTURE OF HOW IT WORKS · NO REAL DATES OR AMOUNTS"),
 43: ("ch4 A: on 'bigger' A BIGGER ORDER lights and both columns double in pencil; the studs out fill on 'cash', the punched gap deepens to twice the depth, the studs back fill on 'profit' (+ PROFIT: the top two): the bigger the order, the bigger the hole",
      "A BIGGER ORDER · + PROFIT"),
 44: ("ch4 B (card 4B): AN ILLUSTRATIVE EXAMPLE · NOT NIKE'S NUMBERS lights on 'example'; a generic shoe drawn as a pattern, inked on 'Each pair'; two pattern-maker's dimension lines: COST $10 on 'ten', PRICE $15 on 'fifteen' (the extra length in blue), A PAIR",
      "AN ILLUSTRATIVE EXAMPLE · NOT NIKE'S NUMBERS · COST $10 · PRICE $15 · A PAIR · THE PAIRS, COSTS AND PRICES ARE MADE UP TO SHOW HOW THE TRAP WORKS"),
 45: ("ch4 B: YEAR 1 · 1,000 PAIRS on 'thousand'; the CASH sheet (ONE STUD = $1,000) holds ten blue studs: on 'pay' they fly off to the FACTORY chip (−$10,000); on 'fifteen thousand back' fifteen fly in from the STORES chip and fill the sheet (+$15,000); on 'Five' its third row is looped: +$5,000 PROFIT",
      "YEAR 1 · 1,000 PAIRS · CASH · FACTORY · −$10,000 · STORES · +$15,000 · +$5,000 PROFIT · ONE STUD = $1,000 · IN THIS EXAMPLE"),
 46: ("ch4 C (card 4C): YEAR 2 · 2,000 PAIRS on 'two' · DEMAND ×2 on 'doubles'; left CASH FROM YEAR 1 (15 blue studs, $15,000); on 'factory' THE FACTORY'S BILL is laid out in pencil (20 studs), $20,000 on 'twenty'",
      "YEAR 2 · 2,000 PAIRS · DEMAND ×2 · CASH FROM YEAR 1 · $15,000 · THE FACTORY'S BILL · $20,000 · ONE STUD = $1,000 · IN THIS EXAMPLE · AN ILLUSTRATIVE EXAMPLE · NOT NIKE'S NUMBERS"),
 47: ("ch4 C: on 'fifteen' the 15 blue studs fly over and fill 15 of the 20; STILL PROFITABLE lights on 'profitable' (YEAR 1 MADE +$5,000); on 'short' a steel punch goes down the last five (punched through) and SHORT $5,000 lands in blue; the camera holds on it before the glide",
      "STILL PROFITABLE · YEAR 1 MADE +$5,000 · SHORT $5,000"),
 48: ("ch4 D (card 4D): P05 (shoeboxes in a Nike stockroom, today) with the blue tag KNIGHT'S ACCOUNT · SHOE DOG on 'Knight'; THE SQUEEZE on 'squeeze'; ≈ +83% A YEAR on 'doubled' (AVERAGE SALES GROWTH · 1972 TO FISCAL 1981); the bill sheet again as a picture (15 blue, 5 holes); EACH ORDER, PAID FOR FIRST on 'orders'; on 'bigger' a fifth row is punched through",
      "KNIGHT'S ACCOUNT · SHOE DOG · PHOTO: A NIKE STOCKROOM, TODAY · THE SQUEEZE · ≈ +83% A YEAR · AVERAGE SALES GROWTH · 1972 TO FISCAL 1981 · EACH ORDER, PAID FOR FIRST · A PICTURE, NOT DATA · SOURCES: KNIGHT'S ACCOUNT · SHOE DOG (THE SQUEEZE, THE LOANS) · INTERNATIONAL DIRECTORY OF COMPANY HISTORIES (1972) · AP · OCT 2, 1981"),
 49: ("ch4 D: the gum-leather tag BANK LOANS lights on 'borrowed' and ten gum studs fly from it into the ten holes up to 'lend'; BORROWED (gum) · GUM = BORROWED MONEY",
      "BANK LOANS · BORROWED · GUM = BORROWED MONEY"),
 50: ("ch4 E (card 4E): 1975 on 'nineteen'; the blue tag KNIGHT'S ACCOUNT · SHOE DOG on 'telling'; the gum tag HIS BANK lights on 'banks' and pulses on 'nervous'; the sheet with its ten gum studs; on 'dropped' a stamp THE BANK DROPS IT · 1975 lands and the gum studs fly back out to the bank (holes again)",
      "1975 · KNIGHT'S ACCOUNT · SHOE DOG · HIS BANK · THE BANK DROPS IT · 1975"),
 51: ("ch4 E: 2B's gum tag NISSHO IWAI / TRADING HOUSE · JAPAN lights on 'Nissho' (SINCE 1971: CREDIT FOR ORDERS); on 'paid off' ten gum studs fly from it into the holes; BANK PAID OFF with a tick on 'bank'; the KNIGHT'S ACCOUNT tag pulses on 'account'",
      "NISSHO IWAI · TRADING HOUSE · JAPAN · SINCE 1971: CREDIT FOR ORDERS · BANK PAID OFF · GUM = BORROWED MONEY · SOURCE: KNIGHT'S ACCOUNT · SHOE DOG (THE BANK, NISSHO IWAI) · INTERNATIONAL DIRECTORY OF COMPANY HISTORIES (CREDIT FROM 1971)"),
 52: ("ch4 F (card 4F, 1976 AND 1977 · SALES): 3F's scale continued (ONE STUD = $1 MILLION, pitch 170, five a row): 14 studs set down in black and $14M on 'fourteen', 28.7 studs and $28.7M on 'twenty-eight'",
      "1976 AND 1977 · SALES · 1976 · $14M · 1977 · $28.7M · ONE STUD = $1 MILLION · SOURCES: INTERNATIONAL DIRECTORY OF COMPANY HISTORIES (1976) · AP · OCT 2, 1981 (1977)"),
 53: ("ch4 F: four gum studs set on 'Borrowing' with a U-turn arrow (MUST BE REPAID); BORROWED · KEPT IT ALIVE lights on 'alive'; THE COMPANY (an ownership sheet, OWNERSHIP, AS A PICTURE) lights on 'company'",
      "BORROWED · KEPT IT ALIVE · MUST BE REPAID · THE COMPANY · OWNERSHIP, AS A PICTURE"),
 54: ("ch4 F: on 'piece' a piece of THE COMPANY is cut round in blue and lifted: FOR SALE; the blue arrow points out left along the seam (into the turn: U4 is stamped)",
      "FOR SALE"),
 55: ("ch5 A (card 5A): DEC 2, 1980 on 'December' · NIKE GOES PUBLIC on 'public' · 2,000,000 SHARES in blue on 'two' (no price per share: left out); 4F's cut piece of THE COMPANY flies to the INVESTORS chip on 'offering'; on 'shares' four blue studs come back from it along the SHARES lane",
      "DEC 2, 1980 · NIKE GOES PUBLIC · 2,000,000 SHARES · THE COMPANY · INVESTORS · SOURCES: MOTLEY FOOL · 2019 (THE DATE) · INTERNATIONAL DIRECTORY OF COMPANY HISTORIES (THE SHARES)"),
 56: ("ch5 A: two lanes compare: BORROWED (4F's gum studs; BANKS; an arrow in and a return arrow: MUST BE REPAID) lights on 'Money'; SHARES (blue studs, an arrow in from INVESTORS) on 'selling'; the pencil return arc is struck through on 'never': NO REPAYMENT",
      "BORROWED · BANKS · MUST BE REPAID · SHARES · NO REPAYMENT"),
 57: ("ch5 B (card 5B): the camera arrives close on the left half: two leather class chips, CLASS A (dark, lit on 'control') and CLASS B (lit on 'classes'); CONTROL STAYS WITH KNIGHT; 1977 · $28.7M as a small sheet of 28.7 black studs (ONE STUD = $1 MILLION)",
      "CLASS A · CLASS B · CONTROL STAYS WITH KNIGHT · 1977 · $28.7M · ONE STUD = $1 MILLION"),
 58: ("ch5 B: on 'fiscal' the camera pulls back to the whole card: a big sheet laid out in pencil is set down in black on 'four hundred': FISCAL 1981 · $457.7M (457.7 studs on the same scale: ONE SCALE FOR BOTH); a blue arrow from the small sheet to the big one and ×16 IN FOUR YEARS on 'sixteen'",
      "FISCAL 1981 · $457.7M · ONE STUD = $1 MILLION · ONE SCALE FOR BOTH · ×16 IN FOUR YEARS · SOURCE: AP · OCT 2, 1981 (1977, FISCAL 1981, THE PROFITS)"),
 59: ("ch5 B: PROFIT (same scale, blue): 1977 1.5 studs and $1.5M on 'one point five'; FISCAL 1981 25.9 studs and $25.9M on 'twenty-five'",
      "PROFIT · 1977 · $1.5M · FISCAL 1981 · $25.9M"),
 60: ("ch5 C (card 5C, 1980): two name plates in plain type, ADIDAS over NIKE beside a blue #1; on 'passed' NIKE slides up past it to the #1 place (lit); #1 IN U.S. ATHLETIC SHOES · 1980 on 'America's' (no logos)",
      "1980 · #1 · ADIDAS · NIKE · #1 IN U.S. ATHLETIC SHOES · 1980 · SOURCE: AP · OCT 2, 1981"),
 61: ("ch5 C: 1983 · A RING AND SHARES on 'nineteen'; CAROLYN DAVIDSON on 'Carolyn'; 2C's $35 invoice (a RECREATION; HER $35 INVOICE · 1971); a plain gold ring (no emblem; A PLAIN RING, DRAWN) on 'gold'; a SHARES chip on 'shares' (no share count: left out); REPORTED on 'according'",
      "1983 · A RING AND SHARES · CAROLYN DAVIDSON · INVOICE · TOTAL · $35 · RECREATION · HER $35 INVOICE · 1971 · RECREATION · A PLAIN RING, DRAWN · SHARES · REPORTED · SOURCE: CNBC · SEP 5, 2018"),
 62: ("ch5 D (card 5D, 1984 · THE SLUMP): FISCAL 1984 on 'eighty-four', YEAR ENDING MAY 1984 on 'May'; PROFIT as a picture (ten blue studs = the year before's profit): on 'fell' three break off and fall and the strip tips down; ≈ −30% on 'thirty'",
      "1984 · THE SLUMP · FISCAL 1984 · YEAR ENDING MAY 1984 · PROFIT · ≈ −30% · A PICTURE: 10 STUDS = THE YEAR BEFORE'S PROFIT"),
 63: ("ch5 D: SEP–NOV 1984 on 'November' · A QUARTERLY LOSS on 'lost': a steel punch goes through 2.2 of three cells (ONE STUD = $1 MILLION), −$2.2M on 'two'; ≈ 400 LAYOFFS on 'four hundred' (plain type, 1984)",
      "SEP–NOV 1984 · A QUARTERLY LOSS · −$2.2M · ONE STUD = $1 MILLION · ≈ 400 LAYOFFS · 1984 · SOURCE: INTERNATIONAL DIRECTORY OF COMPANY HISTORIES (FISCAL 1984, THE QUARTER TO NOV 1984, THE LAYOFFS)"),
 64: ("ch5 E (card 5E): P06 (an Air Jordan 1, A MODERN REISSUE SHOWN) laid out left; the chip 1984 · PROFIT ≈ −30% · THE SLUMP lights on 'slump'; a rookie's swing tag swings in on 'bet': THE BET",
      "PHOTO: AN AIR JORDAN 1 · A MODERN REISSUE SHOWN · 1984 · PROFIT ≈ −30% · THE SLUMP · THE BET"),
 65: ("ch5 E: OCT 1984 · SIGNED on 'October' with THE WIDELY DOCUMENTED DATE · ONE HISTORY SAYS 1985; ROOKIE on 'rookie'; MICHAEL JORDAN lands on the tag in plain type on 'Michael' (no contract value: left out)",
      "OCT 1984 · SIGNED · THE WIDELY DOCUMENTED DATE · ONE HISTORY SAYS 1985 · ROOKIE · MICHAEL JORDAN"),
 66: ("ch5 E: APR 1985 · ON SALE in blue on 'April'; the photo's blue tag AIR JORDAN 1 on 'Air' (no first-year sales: left out)",
      "APR 1985 · ON SALE · AIR JORDAN 1 · SOURCES: COMPLEX · 2017 AND THE SNEAKER PRESS (THE DATES) · INTERNATIONAL DIRECTORY OF COMPANY HISTORIES (SIGNED 1985)"),
 67: ("ch5 F (card 5F, MYTH CHECK, two columns): a stamp \"BANNED\" lands on 'banned'; THE AD SAID and WHAT NIKE'S AD CLAIMED light on 'famous'",
      "MYTH CHECK · \"BANNED\" · THE AD SAID · WHAT NIKE'S AD CLAIMED"),
 68: ("ch5 F: SNEAKER HISTORIANS on 'historians' · COMPLEX · 2017 on 'Complex' · MOST LIKELY: on 'most' · AN EARLIER MODEL on 'earlier' · AIR SHIP lands in blue on 'Air Ship'",
      "SNEAKER HISTORIANS · COMPLEX · 2017 · MOST LIKELY: · AN EARLIER MODEL · AIR SHIP · SOURCE: COMPLEX · 2017 · 'THE TRUE STORY BEHIND THE BANNED AIR JORDAN'"),
 69: ("ch5 F: the chip NEXT: NIKE TODAY · FISCAL 2017–2026 lights on 'now'; a blue ? on 'why' (a pulse on 'bets'); the blue arrow points out right along the seam (into the turn: U5 is stamped)",
      "NEXT: NIKE TODAY · FISCAL 2017–2026 · ?"),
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
        if not 42 <= lb["id"] <= 69:
            assert lb == la
assert before["fact_notes"] == d["fact_notes"] and before["title"] == d["title"]
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False)
print("heroes 42-69 rewritten")
