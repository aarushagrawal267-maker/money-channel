"""Writes script.json for 173 from facts.py (every on-screen string comes from there).

    python3 films/173_flipkart_walmart_1_lakh_crore/make_script.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Why Walmart Paid \u20b91.05 Lakh Crore for Flipkart"
assert len(TITLE) <= 60, len(TITLE)
J = " \u00b7 ".join

takes = [
    ("T01_hook", [
        dict(id=1, text="\u20b91.05 lakh crore.",
             spoken="One point zero five lakh crore rupees.",
             hero="frame 0, THE BINDERY: a binder's bench at night, the ground one huge sheet of indigo marbled paper; "
                  "a saffron book-cloth board with WHY DID WALMART PAY / \u20b91.05 LAKH CRORE / FOR FLIPKART? stamped in "
                  "gold foil (a foil flare on 'One'); a cream slip under it with the crore figure and PTI",
             typed=J([F.Q_TOP, F.HOOK_NUM, F.HOOK_UNIT, F.Q_BOT, F.HOOK_SUB]), gap_after=0.12),
        dict(id=2, text="That's what Walmart paid in 2018 for 77% of Flipkart.",
             spoken="That's what Walmart paid in twenty eighteen for seventy-seven percent of Flipkart.",
             hero="a brass die presses 77% into a teal cloth label beside the board (hot-foil stamp on 'seventy-seven'); "
                  "OF THE COMPANY and the Walmart release date",
             typed=J([F.HOOK_STAMP, F.HOOK_STAMP_TXT, F.HOOK_STAMP_SUB]), gap_after=0.12),
        dict(id=3, text="A company that started out selling books online.",
             spoken="A company that started out selling books online.",
             hero="down the bench to one small worn cloth book: BOOKS in gold foil, ONLINE BOOKSTORE on its spine label",
             typed=J([F.B_BOOK, F.B_BOOK_SUB]), gap_after=0.4)]),
    ("T02_start", [
        dict(id=4, text="Two former Amazon employees, Sachin and Binny Bansal, founded it in 2007.",
             spoken="Two former Amazon employees, Sachin and Binny Bansal, founded it in two thousand seven.",
             hero="two cream name slips tucked into the book: SACHIN BANSAL, BINNY BANSAL (EX-AMAZON, NOT RELATED); "
                  "2007 FLIPKART FOUNDED stamped in foil on 'two thousand seven'",
             typed=J(list(F.B_NAMES) + [F.B_NAME_SUB, F.B_NOTE, F.B_YEAR, F.B_YEAR_TXT, F.B_SRC]), gap_after=0.12),
        dict(id=5, text="In 2016, Flipkart bought a payments start-up called PhonePe.",
             spoken="In twenty sixteen, Flipkart bought a payments start-up called Phone Pay.",
             hero="a thin plum pamphlet slides in next to the book: PHONEPE in foil, PAYMENTS START-UP, BOUGHT APR 2016",
             typed=J([F.C_NAME, F.C_SUB, F.C_YEAR, F.C_SRC]), gap_after=0.12),
        dict(id=6, text="By 2018, it listed over 80 million products.",
             spoken="By twenty eighteen, it listed over eighty million products.",
             hero="a fat catalogue with tabbed category spines (MOBILES, ELECTRONICS, FASHION ...): 80 MILLION+ PRODUCTS "
                  "in foil on 'eighty'",
             typed=J([F.D_HEAD, F.D_NUM_A, F.D_NUM_B, F.D_NUM_TXT] + F.D_CATS + [F.D_SUB]), gap_after=0.35)]),
    ("T03_price", [
        dict(id=7, text="Walmart's deal valued all of Flipkart at $20.8 billion.",
             spoken="Walmart's deal valued all of Flipkart at twenty point eight billion dollars.",
             hero="TRUE SCALE: a stack of cloth books, 1 BOOK = $1 BILLION: 20.8 books (the top one a 0.8 sliver); the "
                  "bottom 16 get gold-foil spines = WALMART'S 77% \u2248 $16B; $20.8B lands on 'twenty'",
             typed=J([F.E_KEY, F.E_18_YEAR, F.E_18_NUM, F.E_18_TXT, F.E_WMT, F.E_WMT_NUM, F.E_18_SRC]), gap_after=0.12),
        dict(id=8, text="In 2023, a stake sale valued it at $35 billion.",
             spoken="In twenty twenty-three, a stake sale valued it at thirty-five billion dollars.",
             hero="a second stack beside it, at the same scale, drops book by book to 35: $35B lands on 'thirty-five'",
             typed=J([F.E_23_YEAR, F.E_23_NUM, F.E_23_TXT, F.E_23_SRC, F.E_23_SRC2]), gap_after=0.25),
        dict(id=9, text="And that start-up? PhonePe now handles about 45% of India's UPI payments.",
             spoken="And that start-up? Phone Pay now handles about forty-five percent of India's UPI payments.",
             hero="back to the plum pamphlet, now opened on a binder's cloth swatch card, 10 x 10: 45 swatches turn "
                  "saffron = ABOUT 45% OF ALL UPI TRANSACTIONS (Nov 2026)",
             typed=J([F.F_NAME, F.F_PRE, F.F_NUM, F.F_TXT, F.F_KEY, F.F_SRC]), gap_after=0.4)]),
    ("T04_lesson", [
        dict(id=10, text="The lesson: buyers pay for customers and habits,",
             spoken="The lesson: buyers pay for customers and habits,",
             hero="a bottle-green cloth board: WHAT BUYERS PAY FOR / CUSTOMERS / & HABITS in gold foil",
             typed=J([F.G_HEAD] + F.G_BIG), gap_after=0.05),
        dict(id=11, text="not for what a company sells today.",
             spoken="not for what a company sells today.",
             hero="under it TODAY'S PRODUCTS, blind-stamped, gets a red pencil strike on 'sells'",
             typed=J([F.G_STRIKE, F.G_NOTE]), gap_after=0.25),
        dict(id=12, text="Remember that when a price sounds crazy, like...",
             spoken="Remember that when a price sounds crazy, like",
             hero="pull back over the whole bench, then glide back up into the frame-0 board (the loop into line 1: "
                  "'\u20b91.05 lakh crore')",
             typed="", gap_after=0.0)]),
]

W = F.WMT_NAME + f" ({F.WMT_PUB})"
P = F.PTI_NAME + f" ({F.PTI_PUB})"
A = F.AFP_NAME + f" ({F.AFP_PUB})"
notes = [
    f"\u20b91.05 lakh crore: {P}: 'buying 77 per cent stake in Flipkart for about USD 16 billion (Rs 1.05 lakh crore)'. "
    f"{F.PTI_URL} (lead's copy: {F.PTI_URL_BS}). 1.05 lakh crore = 1,05,000 crore (asserted). Other outlets converted "
    f"at another rate (IANS Rs 1,07,662 crore; Scroll Rs 1.07 lakh crore): the screen says PTI.",
    f"That's what Walmart paid in 2018 for 77% of Flipkart: {W}: 'Walmart will pay approximately $16 billion for an "
    f"initial stake of approximately 77 percent' (subject to approval; completed later in 2018). {F.WMT_URL}",
    f"A company that started out selling books online: {A}: 'Like Amazon, it started as an online bookstore.' "
    f"{F.AFP_URL}",
    f"Two former Amazon employees, Sachin and Binny Bansal, founded it in 2007: {A}: 'Flipkart was founded in 2007 by "
    f"former Amazon employees Sachin Bansal and Binny Bansal, who are not related.' Founding year also in {W}. "
    f"{F.AFP_URL}",
    f"In 2016, Flipkart bought a payments start-up called PhonePe: {F.TNM_NAME} ({F.TNM_PUB}): Flipkart acquired 'PhonePe, a "
    f"Bangalore based mobile payments company', co-founded by Sameer Nigam and Rahul Chari. {F.TNM_URL}. PTI's copy "
    f"(Business Standard, 1 Apr 2016, 'payments start-up PhonePe'): https://www.business-standard.com/article/"
    f"pti-stories/flipkart-acquires-payment-firm-phonepe-116040100419_1.html",
    f"By 2018, it listed over 80 million products: {W}: 'offering over 80 million products across 80+ categories'; "
    f"'a leader in electronics, large appliances, mobile and fashion and apparel'. {F.WMT_URL}",
    f"Walmart's deal valued all of Flipkart at $20.8 billion: {P}: '... values Flipkart at USD 20.8 billion.' "
    f"On screen 1 book = $1 billion: 20.8 books, the bottom 16 gold (Walmart's ~$16 billion; 16 / 20.8 = 76.9% ~ 77%, "
    f"asserted). {F.PTI_URL}",
    f"In 2023, a stake sale valued it at $35 billion: {F.BBG_NAME} ({F.BBG_PUB}; Yahoo copy dated 30 Jul 2023): "
    f"'Walmart Inc. paid $1.4 billion to buy Tiger Global Management's remaining stake in Flipkart'; 'The transaction "
    f"... valued the Indian e-commerce giant at $35 billion' (per a Tiger Global letter to investors). {F.BBG_URL} "
    f"{F.BBG_URL_YAHOO}",
    f"And that start-up? PhonePe now handles about 45% of India's UPI payments: {F.INC42_NAME} ({F.INC42_PUB}): "
    f"'PhonePe's market share remained broadly unchanged at 45.30% in November' (NPCI data); 'PhonePe processed 11.1 "
    f"Bn transactions'; 'UPI processed 24.72 Bn transactions in November' (11.1 / 24.72 = 44.9%; productgrowth.in's "
    f"NPCI table: 44.93%): 'about 45%' (asserted), 45 of 100 swatches. {F.INC42_URL}",
    "The lesson: buyers pay for customers and habits,: the film's lesson drawn from the figures above (no figure; "
    "not Walmart's stated reason; no stock tip).",
    "not for what a company sells today.: lesson (no figure).",
    "Remember that when a price sounds crazy, like...: loops into line 1 (Rs 1.05 lakh crore, PTI, 9 May 2018).",
]

out = dict(title=TITLE, takes=[dict(take=k, lines=v) for k, v in takes], fact_notes=notes)
n = sum(len(l["spoken"].split()) for _, v in takes for l in v)
assert 90 <= n <= 125, n
assert len(notes) == sum(len(v) for _, v in takes)
(HERE / "script.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("script.json:", n, "words,", sum(len(v) for _, v in takes), "lines;", TITLE, len(TITLE))
