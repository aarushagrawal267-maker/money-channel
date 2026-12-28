"""Writes script.json for 175 from facts.py (every on-screen string comes from there).

    python3 films/175_youtube_1_65_billion/make_script.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "Google Bought YouTube for $1.65B. Now It Makes $60B a Year"
assert len(TITLE) <= 60, len(TITLE)
J = " \u00b7 ".join

takes = [
    ("T01_hook", [
        dict(id=1, text="$1.65 billion: what Google paid for YouTube in 2006.",
             spoken="One point six five billion dollars: what Google paid for YouTube in two thousand six.",
             hero="frame 0, THE BOX OFFICE AFTER THE LAST SHOW: a backlit cinema letterboard over a black terrazzo "
                  "counter: GOOGLE PAID / $1.65B (red letters) / FOR YOUTUBE · OCT 2006 / 2025: $??B; below it, on a "
                  "brass ticket tray, the price at true scale (1 ticket = $1 billion): one yellow admission ticket "
                  "and 65% of a second, torn",
             typed=J([F.A_ROW1, F.A_NUM, F.A_ROW3, F.A_Q, F.A_KEY, F.A_DEAL, F.A_DEAL_SRC]), gap_after=0.35),
        dict(id=2, text="In 2025, YouTube brought in over $60 billion.",
             spoken="In twenty twenty-five, YouTube brought in over sixty billion dollars.",
             hero="the board's last row lands 2025: $60B+ on 'sixty'; a roll of red tickets unspools below the tray "
                  "into 6 strips of 10 = 60 tickets beside the 1.65 yellow ones; the camera pulls back to show both",
             typed=J([F.A_ANS, F.A_ANS_SUB, F.A_REV, F.A_SRC]), gap_after=0.7)]),
    ("T02_bet", [
        dict(id=3, text="Back then, it wasn't even two years old,",
             spoken="Back then, it wasn't even two years old,",
             hero="down the counter: two cream admission stubs, FOUNDED FEB 2005 and SOLD TO GOOGLE OCT 2006, a grease "
                  "pencil bracket between them: UNDER 2 YEARS OLD",
             typed=J([F.B_FOUNDED, F.B_FOUNDED_D, F.B_SOLD, F.B_SOLD_D, F.B_AGE]), gap_after=0.2),
        dict(id=4, text="with over 100 million video views a day,",
             spoken="with over a hundred million video views a day,",
             hero="a programme card: 100 MILLION+ / VIDEO VIEWS EVERY DAY (Google's release, Oct 9, 2006)",
             typed=J([F.C_NUM, F.C_TXT, F.C_SRC]), gap_after=0.25),
        dict(id=5, text="no profits, and plenty of copyright worries.",
             spoken="no profits, and plenty of copyright worries.",
             hero="two ticket-stock slips: NO PROFITS ('the never-profitable video site', Fortune) and COPYRIGHT "
                  "WORRIES ('countless lawsuits', the doubters in CBC News), each struck with a red rubber stamp",
             typed=J([F.D_PROFIT, F.D_PROFIT_Q, F.D_PROFIT_SRC, F.D_COPY, F.D_COPY_Q, F.D_COPY_SRC]), gap_after=0.45),
        dict(id=6, text="Google paid in stock. Its biggest deal yet.",
             spoken="Google paid in stock. Its biggest deal yet.",
             hero="whip right: a card $1.65B / IN GOOGLE STOCK, a red STOCK-FOR-STOCK stamp on 'stock'; GOOGLE'S "
                  "LARGEST DEAL SO FAR / IN ITS 8-YEAR HISTORY on 'biggest' (Betanews)",
             typed=J([F.E_NUM, F.E_TXT, F.E_STAMP, F.E_BIG, F.E_BIG_SUB, F.E_SRC]), gap_after=0.35),
        dict(id=7, text="Critics asked if Google had overpaid.",
             spoken="Critics asked if Google had overpaid.",
             hero="up to two quote cards (words really written, credited): Mark Cuban's 'Would Google be crazy to buy "
                  "YouTube. No doubt about it.' and CBC's 'Is $1.65-billion too much for the company?'",
             typed=J([F.F_HEAD] + F.F_Q1 + [F.F_Q1_SRC] + F.F_Q2 + [F.F_Q2_SRC]), gap_after=1.0)]),
    ("T03_now", [
        dict(id=8, text="Now, YouTube brings in that much about every ten days.",
             spoken="Now, YouTube brings in that much about every ten days.",
             hero="whip back to the 60 red tickets (= the 365 days of 2025): a grease pencil bracket over the first "
                  "1.65 tickets: \u2248 10 DAYS on 'ten'",
             typed=J([F.G_YEAR, F.G_DAYS, F.G_DAY]), gap_after=0.35),
        dict(id=9, text="That's over 36 times the price, in one year.",
             spoken="That's over thirty-six times the price, in one year.",
             hero="the strip is marked off in lots of 1.65 tickets: 36 alternating bands with a little left over; "
                  "OVER 36\u00d7 on 'thirty-six'",
             typed=J([F.H_NUM, F.H_TXT, F.H_CALC, F.H_NOTE]), gap_after=0.55),
        dict(id=10, text="And the Short you're watching is part of it.",
             spoken="And the Short you're watching is part of it.",
             hero="a cream admission ticket ADMIT ONE / THIS SHORT slides onto the red strip: YOU ARE PART OF IT",
             typed=J(F.I_TICKET + [F.I_TXT]), gap_after=0.8)]),
    ("T04_lesson", [
        dict(id=11, text="Google wasn't buying profits. It was buying a habit.",
             spoken="Google wasn't buying profits. It was buying a habit.",
             hero="up to the second letterboard: GOOGLE BOUGHT / A ?????, (red question marks) / NOT A BUSINESS on "
                  "'profits'; the question marks become A HABIT, on 'habit'",
             typed=J(F.J_ROWS + [F.J_ROWS_PH]), gap_after=0.4),
        dict(id=12, text="Count the habit, not just this year's profit.",
             spoken="Count the habit, not just this year's profit.",
             hero="a programme card under the board, YOUTUBE IN 2006: PROFIT / NONE (struck through on 'profit') beside "
                  "HABIT / 100M+ VIEWS A DAY (circled on 'habit'); A WAY OF THINKING, NOT FINANCIAL ADVICE",
             typed=J([F.J_WHEN] + list(F.J_PROFIT) + list(F.J_HABIT) + [F.J_NOTE]), gap_after=0.35),
        dict(id=13, text="Back then, that habit cost...",
             spoken="Back then, that habit cost",
             hero="the camera glides left along the counter back to the first letterboard and the 1.65 yellow tickets "
                  "(the loop into line 1: '$1.65 billion')",
             typed="", gap_after=0.0)]),
]

P = lambda n, p, u: f"{n} ({p}): {u}"  # noqa: E731
S1 = P(F.PR_NAME, F.PR_PUB, F.PR_URL)
S2 = P(F.BN_NAME, F.BN_PUB, F.BN_URL)
S3 = P(F.FO_NAME, F.FO_PUB, F.FO_URL)
S4 = P(F.CBC_NAME, F.CBC_PUB, F.CBC_URL)
S5 = P(F.AB_NAME, F.AB_PUB, F.AB_URL)
S6 = P(F.SP_NAME, F.SP_PUB, F.SP_URL)
notes = [
    f"$1.65 billion: what Google paid for YouTube in 2006: {S1}: 'Google To Acquire YouTube for $1.65 Billion in "
    f"Stock' ... 'for $1.65 billion in a stock-for-stock transaction' (announced Oct 9, 2006). On screen 1 ticket = "
    f"$1 billion: 1 whole yellow ticket + 65% of a second.",
    f"In 2025, YouTube brought in over $60 billion: {S5}: 'YouTube revenue across ads and subscriptions exceeded $60 "
    f"billion for the full year 2025.' Also {S6}: 'YouTube's annual revenues surpassed $60 billion across ads and "
    f"subscriptions.' Revenue, not profit (YouTube's profit is not disclosed). 60 red tickets (and more).",
    f"Back then, it wasn't even two years old: {S1}: 'Founded in February 2005'; deal announced Oct 9, 2006: at most "
    f"20 months (asserted < 24).",
    f"with over 100 million video views a day: {S1}: 'YouTube currently delivers more than 100 million video views "
    f"every day with 65,000 new videos uploaded daily'.",
    f"no profits, and plenty of copyright worries: {S3}: 'YouTube, the never-profitable video site'. {S4}: doubters "
    f"'say it has opened the door to countless lawsuits over materials owned by major entertainment companies.'",
    f"Google paid in stock. Its biggest deal yet: {S1}: 'stock-for-stock transaction'. {S2}: 'The deal marks the "
    f"largest acquisition for Google in the company's eight-year history.' (The lead's NPR transcript 6227759 says "
    f"the same but npr.org refused this machine.)",
    f"Critics asked if Google had overpaid: {S4}: Mark Cuban 'Would Google be crazy to buy YouTube. No doubt about "
    f"it.' (written the week before, as rumours circulated); CBC: 'So is $1.65-billion too much for the company?'. "
    f"{S3}: 'the question of whether YouTube ... is actually worth $1.65 billion'. Quotes shown word for word.",
    f"Now, YouTube brings in that much about every ten days: computed from {S5}: 365 x $1.65B / $60B = 10.04 days "
    f"(revenue was more than $60B, so slightly fewer); $60B / 365 = $164.4M a day (shown $164M+). 'Now' = the latest "
    f"full year, 2025, labelled on screen.",
    f"That's over 36 times the price, in one year: $60B / $1.65B = 36.36 (asserted; revenue exceeded $60B); "
    f"nominal dollars, not adjusted for inflation (said on screen).",
    f"And the Short you're watching is part of it: YouTube Shorts run on YouTube, whose ads and subscriptions make "
    f"up the revenue in (5). No figure.",
    f"Google wasn't buying profits. It was buying a habit: the lesson (opinion). Profits: {S3} 'never-profitable'. "
    f"Habit: 100 million views a day (1). The narrator speaks for no one.",
    f"Count the habit, not just this year's profit: the lesson, a way of thinking; not financial advice (on screen).",
    f"Back then, that habit cost...: loops into line 1 ('$1.65 billion: what Google paid for YouTube in 2006').",
]

out = dict(title=TITLE, takes=[dict(take=k, lines=v) for k, v in takes], fact_notes=notes)
n = sum(len(l["spoken"].split()) for _, v in takes for l in v)
assert 90 <= n <= 125, n
assert len(notes) == sum(len(v) for _, v in takes)
(HERE / "script.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("script.json:", n, "words,", sum(len(v) for _, v in takes), "lines;", TITLE, len(TITLE))
