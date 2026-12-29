"""Rewrites hero / typed of lines 1-16 of films/L029_debt_payoff/script.json to what chapters/ch01.py builds; asserts that
text / spoken / gap_after / id / fact_notes and lines 17-98 are unchanged."""
import copy
import json
import pathlib

P = pathlib.Path("/home/user/money-channel/films/L029_debt_payoff/script.json")
d = json.load(open(P))
before = copy.deepcopy(d)
H = {
 1: ("FRAME 0 (panel 1A): $25,000 (huge) / OWED ON FOUR DEBTS / ONE HOUSEHOLD · OUR EXAMPLE over four glass tanks of debt ink "
     "on one scale (Card A 9 marks, Card B 1.5, the loan 4.5, the car 10; the taps dripping); right DEBT-FREE IN: two empty "
     "glass pipes on one time scale, 30 MONTHS (vermilion) and 21+ YEARS (debt ink); all on screen at t = 0; the tanks' "
     "names and balances light on 'four'",
     "$25,000 · OWED ON FOUR DEBTS · ONE HOUSEHOLD · OUR EXAMPLE · CARD A $9,000 · CARD B $1,500 · LOAN $4,500 · CAR $10,000 · "
     "DEBT-FREE IN · 30 MONTHS · 21+ YEARS · ONE TICK = ONE YEAR · ONE MARK = $1,000 · RATES FIXED · NO NEW SPENDING · NOT "
     "FINANCIAL ADVICE"),
 2: ("1A: the short pipe fills vermilion on 'thirty'; the long one fills with debt ink on 'twenty-one' (it takes longer), "
     "259 MONTHS lights", "259 MONTHS"),
 3: ("1A: a dashed vermilion loop round the four tanks on 'debts'; A FIXED $1,000 A MONTH and MINIMUM PAYMENTS ONLY light "
     "on 'plan'", "A FIXED $1,000 A MONTH · MINIMUM PAYMENTS ONLY"),
 4: ("1B (THE RACE, paused): two rigs of four tanks on a manifold, a MONTH dial between them; AVALANCHE / HIGHEST RATE FIRST "
     "lights and its Card A lever turns vermilion on 'avalanche'; SNOWBALL / SMALLEST BALANCE FIRST and Card B's lever on "
     "'snowball'; on 'race' both drain from the real simulated balances (the dial runs from month 0)",
     "AN EXAMPLE HOUSEHOLD · OUR SIMULATION · BOTH PAY $1,000 A MONTH · ONE MARK = $1,000 · AVALANCHE · HIGHEST RATE "
     "FIRST · SNOWBALL · SMALLEST BALANCE FIRST · MONTH"),
 5: ("1B: PAYS LESS INTEREST lights under the avalanche on 'saves'; the snowball's Card B runs dry at MONTH 5 on 'first debt' "
     "(the glass rings clean, FIRST EMPTY: MONTH 5) and the dial stops; a dashed ring round the avalanche's Card A and FIRST "
     "EMPTY: MONTH 21 on 'sixteen'", "PAYS LESS INTEREST · FIRST EMPTY: MONTH 5 · FIRST EMPTY: MONTH 21"),
 6: ("1B: a vermilion ? between the rigs on 'wins'; the tags THE RACE · CHAPTER III on 'math' and WHAT RESEARCH SAYS · "
     "CHAPTER IV on 'twist'", "? · THE RACE · CHAPTER III · WHAT RESEARCH SAYS · CHAPTER IV"),
 7: ("1C (THE BIG PICTURE): P01, the New York Fed's cornerstone, in a brass bezel; a tall tank (ONE MARK = $1 TRILLION), "
     "$??.? TRILLION waiting", "THE BIG PICTURE · PHOTO: THE FEDERAL RESERVE BANK OF NEW YORK · ONE MARK = $1 TRILLION"),
 8: ("1C: $19.1 TRILLION lands on 'nineteen' (US HOUSEHOLD DEBT · Q3 2026); the cards' 1.29 marks fill vermilion at the "
     "tank's foot and CARDS: $1.29 TRILLION lands on 'Credit'",
     "$19.1 TRILLION · US HOUSEHOLD DEBT · Q3 2026 · CARDS: $1.29 TRILLION · SOURCE: FEDERAL RESERVE BANK OF NEW YORK · "
     "HOUSEHOLD DEBT AND CREDIT · Q3 2026 · NOV 10, 2026"),
 9: ("1C: the plates +$334 BILLION IN THREE MONTHS (+1.8%) on 'three hundred' and +$22 BILLION ON CARDS, SAME QUARTER on "
     "'twenty-two'", "+$334 BILLION · +1.8% · +$22 BILLION ON CARDS, SAME QUARTER"),
 10: ("1D (THE CARD RATE · CARD ACCOUNTS PAYING INTEREST): P02, a fan of credit cards, in a bezel; a chart recorder's pen "
      "draws the G.19 card rate 2021 -> Q3 2026 from 'expensive'; 22.36% lands on 'twenty-two'",
      "THE CARD RATE · PHOTO: A FAN OF CREDIT CARDS · 2021 … Q3 2026 · 22.36% · SOURCE: FEDERAL RESERVE G.19 · COMMERCIAL "
      "BANKS · NOV 6, 2026 · 2026: THIRD QUARTER, PRELIMINARY"),
 11: ("1D: 16.45% (2021) lands with a vermilion ring on the first point on 'sixteen'", "16.45%"),
 12: ("1E (ONE CARD, AT THE AVERAGE RATE): a big brass tap over a $5,000 tank (five marks); 22.36% ÷ 12 and ≈ 1.86% A MONTH "
      "land on 'one point'", "22.36% ÷ 12 · ≈ 1.86% A MONTH · THE YEAR'S RATE, SPREAD OVER 12 MONTHS · $5,000 ON A CARD"),
 13: ("1E: one drop falls on 'ninety' and lands as a thin vermilion band on top of the ink; ≈ $93 lands (INTEREST IN MONTH "
      "ONE, ON $5,000)", "≈ $93 · INTEREST IN MONTH ONE, ON $5,000"),
 14: ("1E: the plate EVERY MONTH, THE TAP DRIPS AGAIN lights on 'tank'; the tap drips on from 'dripping'",
      "EVERY MONTH, THE TAP DRIPS AGAIN · AT THE G.19 AVERAGE CARD RATE · Q3 2026, PRELIMINARY · ROUNDED"),
 15: ("1F (SEVERAL DEBTS): the example's four tanks, their taps dripping at four speeds from 'different'; the rate plates "
      "24% / 18% / 12% / 7.5% light on 'several' / 'different'; FOUR RATES, FOUR SPEEDS OF DRIP; a blank clipboard waits",
      "24% · 18% · 12% · 7.5% · FOUR RATES, FOUR SPEEDS OF DRIP"),
 16: ("1F: a vermilion ? on 'start'; the clipboard's DEBT LIST form prints on at 'list' (a RECREATION: DEBT · BALANCE · "
      "RATE · MINIMUM, empty rows), the three columns light in turn; the vermilion arrow points out right along the main "
      "pipe, into the turn (U1)", "? · DEBT LIST · DEBT · BALANCE · RATE · MINIMUM · RECREATION: AN EXAMPLE FORM"),
}
for t in d["takes"]:
    for l in t["lines"]:
        if l["id"] in H:
            l["hero"], l["typed"] = H[l["id"]]
for a, b in zip([l for t in before["takes"] for l in t["lines"]], [l for t in d["takes"] for l in t["lines"]]):
    for k in ("id", "text", "spoken", "gap_after"):
        assert a.get(k) == b.get(k), (a["id"], k)
    if a["id"] > 16:
        assert a == b
assert before["fact_notes"] == d["fact_notes"]
json.dump(d, open(P, "w"), indent=1, ensure_ascii=False)
print("hero / typed of lines 1-16 rewritten")
