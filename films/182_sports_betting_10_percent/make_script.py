"""Writes script.json for 182 from facts.py (every on-screen string comes from there).

    python3 films/182_sports_betting_10_percent/make_script.py
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import facts as F  # noqa: E402

TITLE = "How Do Sportsbooks Make Money? $10.16 of Every $100"
assert len(TITLE) <= 60, len(TITLE)
J = " \u00b7 ".join

takes = [
    ("T01_hook", [
        dict(id=1, text="$10.16 of every $100 bet: what American sportsbooks kept in 2025.",
             spoken="Ten dollars and sixteen cents of every hundred bet: what American sportsbooks kept in twenty "
                    "twenty-five.",
             hero="frame 0, THE FIELD UNDER THE LIGHTS: a floodlit American-football field at night from straight "
                  "above; the end zone painted oxblood carries the question HOW DO SPORTSBOOKS MAKE MONEY?; from the "
                  "goal line a glowing broadcast-yellow band runs 10.16 yards (1 YARD = $1); $10.16 KEPT PER $100 "
                  "BET painted in white field paint",
             typed=J([F.A_Q1, F.A_Q2, F.A_HOUSE, F.A_LINE, F.A_BIG, F.A_SUB, F.A_NOTE, F.A_KEY]),
             gap_after=0.3)]),
    ("T02_field", [
        dict(id=2, text="Americans legally bet about $167 billion on sports.",
             spoken="Americans legally bet about a hundred sixty-seven billion on sports.",
             hero="TRUE SCALE: the camera rises until the whole 100-yard field is in frame; $166.94 BILLION BET lands "
                  "on 'hundred' at midfield (the whole field = all of it)",
             typed=J([F.B_BIG + " " + F.B_BIG2, F.B_NOTE, F.B_NOTE2, F.B_KEY]), gap_after=0.25),
        dict(id=3, text="They kept a record $16.96 billion.",
             spoken="They kept a record sixteen point nine six billion.",
             hero="the house's 10.16 yards light up broadcast yellow at the top of the field; $16.96 BILLION KEPT "
                  "lands on 'sixteen'; A RECORD tag; +22.8% VS 2024",
             typed=J([F.C_BIG + " " + F.C_BIG2, F.C_TAG, F.C_NOTE]), gap_after=0.25),
        dict(id=4, text="That cut, the hold, was 9.2% a year earlier.",
             spoken="That cut, the hold, was nine point two percent a year earlier.",
             hero="close on the yellow line: THE HOLD 10.16% (2025); on 'nine' a ghost line appears a yard higher, "
                  "2024: 9.18%; the gap between the two lines is the growth (up 98 basis points)",
             typed=J([F.D_HEAD, F.D_NEW_Y + " " + F.D_NEW, F.D_OLD_Y + " " + F.D_OLD, F.D_NOTE]), gap_after=0.4)]),
    ("T03_price", [
        dict(id=5, text="The trick is the price: on a typical spread, you risk $110 to win $100.",
             spoken="The trick is the price: on a typical spread, you risk a hundred ten to win a hundred.",
             hero="down to midfield: THE PRICE; \u2212110 painted huge; RISK $110 lands on 'hundred ten', PROFIT $100 "
                  "on the last 'hundred'",
             typed=J([F.E_HEAD, F.E_ODDS, F.E_NOTE, F.E_RISK, F.E_WIN]), gap_after=0.25),
        dict(id=6, text="Two bettors, opposite sides: $220 in.",
             spoken="Two bettors, opposite sides: two hundred twenty dollars in.",
             hero="two paper bet slips land on either side of the 50 (SIDE A $110, SIDE B $110); 22 clay chips of $10 "
                  "slide from both to a pile on the 50: $220 IN",
             typed=J([F.F_SIDE_A, F.F_STAKE, F.F_SIDE_B, F.F_STAKE, F.F_POT]), gap_after=0.25),
        dict(id=7, text="The winner gets $210 back.",
             spoken="The winner gets two hundred ten back.",
             hero="a coin spins on the 50; 21 chips slide back to the winning side: TO THE WINNER: $210",
             typed=F.G_WIN, gap_after=0.2),
        dict(id=8, text="The house keeps $10, whichever side wins.",
             spoken="The house keeps ten, whichever side wins.",
             hero="the last chip slides up the field toward the house: THE HOUSE: $10, IF A WINS OR IF B WINS; = 4.5% OF "
                  "THE $220",
             typed=J([F.H_KEEP, F.H_EITHER, F.H_NOTE]), gap_after=0.4)]),
    ("T04_twist", [
        dict(id=9, text="So you can win half your bets and still lose.",
             spoken="So you can win half your bets and still lose.",
             hero="50% WINS / STILL A LOSS painted in white and orange",
             typed=J([F.I_HEAD1, F.I_HEAD2]), gap_after=0.25),
        dict(id=10, text="100 bets, 50 wins: down $500.",
             spoken="A hundred bets, fifty wins: down five hundred dollars.",
             hero="a 10 x 10 grid of painted results fills (50 W, 50 L); 50 WINS +$5,000, 50 LOSSES \u2212$5,500; "
                  "\u2212$500 lands on 'five'; BREAK-EVEN: 52.38% WINS",
             typed=J([F.I_GRID, F.I_WON, F.I_LOST, F.I_NET, F.I_NET_SUB, F.I_BE]), gap_after=0.4)]),
    ("T05_lesson", [
        dict(id=11, text="The more you bet, the closer you drift toward the house's edge.",
             spoken="The more you bet, the closer you drift toward the house's edge.",
             hero="a painted chart: 40 simulated bettors' results (1 to 10,000 bets) narrow onto the dashed yellow "
                  "line \u22124.5% PER $ BET AT \u2212110; THE EDGE WORKS ON VOLUME; the hold is an industry average; "
                  "helpline",
             typed=J([F.J_HEAD, F.J_T1, F.J_T2, F.J_T3, F.J_EDGE, F.J_SIM, F.J_HOLD, F.J_HELP]), gap_after=0.25),
        dict(id=12, text="All told, the house kept...",
             spoken="All told, the house kept...",
             hero="the camera flies back up the whole field to the house's end zone: the frame-0 hook ($10.16): "
                  "the loop into line 1",
             typed="", gap_after=0.0)]),
]

AGA = f"{F.AGA_NAME} ({F.AGA_PUB}): {F.AGA_URL}"
AGAPR = f"{F.AGAPR_NAME} ({F.AGAPR_PUB}): {F.AGAPR_URL}"
AGA24 = f"{F.AGA24_NAME} ({F.AGA24_PUB}): {F.AGA24_URL}"
FOX = f"{F.FOX_NAME} ({F.FOX_PUB}): {F.FOX_URL}"
LSR = f"{F.LSR_NAME} ({F.LSR_PUB}): {F.LSR_URL}"
NCPG = f"{F.NCPG_NAME} ({F.NCPG_PUB}): {F.NCPG_URL}"
notes = [
    f"$10.16 of every $100 bet, kept by US (commercial, state-regulated) sportsbooks in 2025: {AGA} ('Nationally, hold "
    f"increased 98 basis points to 10.16% in 2025'). Check: $16.96B / $166.94B = 10.159% (asserted in facts.py). The "
    f"lead's '$10.20' rounds 10.16% up and is not used. On screen: 1 YARD = $1, the house's band 10.16 yards long.",
    f"Americans legally bet about $167 billion on sports ($166.94 billion, 2025, +11.0%): {AGA} ('Americans legally "
    f"wagered $166.94 billion on sports in 2025, up 11.0% from the previous year'); {AGAPR} ('on a total handle of "
    f"$166.94 billion'). The ESPN lead (Feb 2026) gives nothing to this machine; its headline matches.",
    f"They kept a record $16.96 billion: {AGA} ('Sports betting revenue rose 22.8% year-over-year to $16.96 "
    f"billion'); {AGAPR}. Record: {AGA24} (2024 $13.71 billion, '2023's record of 11.04 billion'); 16.96 > 13.71 > "
    f"11.04 (asserted). AGA's later State of the States 2026 (May 2026) gives $16.89 billion for commercial "
    f"sportsbooks only (no tribal, no Florida); the film uses the tracker, as the leads do.",
    f"That cut, the hold, was 9.2% a year earlier: {AGA} ('hold increased 98 basis points to 10.16% in 2025') -> "
    f"2024 = 10.16 - 0.98 = 9.18% (asserted; spoken 'nine point two percent', on screen 9.18%). The Covers lead (AGA "
    f"research VP, 10.2%) has no hold figure on its page; Legal Sports Report 263300 (14 May 2026) says 'roughly "
    f"10.2% in 2025, up from 9.2% in 2024' (agrees).",
    f"The trick is the price: on a typical spread you risk $110 to win $100: {FOX} ('the standard -110 pricing on "
    f"point spreads and totals'; 'you must risk $110 to win $100 on either side').",
    f"Two bettors, opposite sides: $220 in: {LSR} ('One bettor wagers $110 on Team A, and another wagers $110 on Team "
    f"B'); 2 x $110 = $220 (asserted). Shown as 22 chips of $10.",
    f"The winner gets $210 back: $110 stake + $100 win = $210 (asserted); {FOX}.",
    f"The house keeps $10, whichever side wins: {LSR} ('The sportsbook's cut, then, is $10'; the vig 'helps to make "
    f"sure that the book makes money regardless of how a game goes'); $220 - $210 = $10 = 4.5% of $220 (asserted).",
    f"So you can win half your bets and still lose: follows from the -110 price ({FOX}: 'you need to win approximately "
    f"52.38% of your bets just to break even'); 110 / 210 = 52.38% (asserted).",
    f"100 bets, 50 wins: down $500: 100 bets of $110 at -110; 50 wins x $100 = +$5,000; 50 losses x $110 = -$5,500; "
    f"net -$500 (asserted) = -4.5% of the $11,000 staked. An arithmetic example, not a real bettor. BREAK-EVEN: "
    f"52.38% WINS ({FOX}).",
    f"The more you bet, the closer you drift toward the house's edge: the law of large numbers on a negative-"
    f"expectation bet: at -110 a 50/50 bettor's expected result is -4.5% of each dollar staked (-5 / 110). The chart is "
    f"an ILLUSTRATION (labelled): 40 simulated bettors, seeded (facts.sim_paths), 1 to 10,000 bets. On screen: the "
    f"10.16% hold is an industry average, not a per-bettor rule (brief's fairness note). Help line: {NCPG} ('Call. "
    f"1-800-MY-RESET').",
    "All told, the house kept...: loops into line 1 ('Ten dollars and sixteen cents of every hundred bet'). No new "
    "figure.",
]

out = dict(title=TITLE, takes=[dict(take=k, lines=v) for k, v in takes], fact_notes=notes)
n = sum(len(l["spoken"].split()) for _, v in takes for l in v)
assert 90 <= n <= 125, n
assert len(notes) == sum(len(v) for _, v in takes)
(HERE / "script.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print("script.json:", n, "words,", sum(len(v) for _, v in takes), "lines;", TITLE, len(TITLE))
