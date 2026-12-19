"""Chapter 1  THE RACE  (lines 1-15).  Lane 1, the top lane; the camera runs LEFT -> RIGHT along it.

Stations (ctx.st(1, k), k in visiting order = left to right):
    A k=0  lines 1-3    the hook (frame 0): the question; a field of 100 runner dots (one dot = one fund in 100) leaves
                        the start line and races a green pacer (the S&P 500): 93 end behind it; 92.6% (20 years) and,
                        on line 3, 79% (2025 alone)
    B k=1  lines 4-6    WHO SHOULD WIN?  the experts (trading-floor photo) vs the index fund (autopilot: a green dot that
                        just runs); line 6: a big ?, LUCK? struck out, a white stamp ARITHMETIC
    C k=2  lines 7-8    COMING UP: Buffett and the $1,000,000 bet; 164 dots that all drop out (-> 0); the pacer with a crack
    D k=3  lines 9-11   an index = a list: a sheet of paper prints its rows (THE S&P 500, ~500 large US companies), the
                        stock-exchange photo, three rule tags of the committee (SIZE, PROFITS, EASY TO TRADE)
    E k=4  lines 12-13  the index fund buys the whole list (a green tick sweeps every row: BUY ALL, then HOLD); one bar
                        cut into slices by company size (an illustration), the biggest slice lifts in green
    F k=5  lines 14-15  a short two-lane track: the green pacer runs at an even pace (NO GUESSING); in the lane under it a
                        white runner weaves (trading) and a hatched bill drops onto it: the hand-off to chapter 2 (fees)
Every number comes from ctx.F (facts.py). Nothing here may be added after E(15) + 0.4; scene.py adds the turn.
"""
import kit
from kit import Num, Tag, Txt
from engine import PenMark, Print, Stamp

from items import Block, Dots, ListSheet, Panel, Race, Runner, Rule, SliceBar


def build(film, doc, ctx):
    L, E, W, S, F = ctx.L, ctx.E, ctx.W, ctx.S, ctx.F
    add, cam, frame, head, note = ctx.add, ctx.cam, ctx.frame, ctx.head, ctx.note
    GREEN, WHITE = ctx.GREEN, ctx.WHITE
    SW, SH = ctx.SW, ctx.SH
    GREY = S.mute
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731

    # ================================================================ A  the hook (frame 0): lines 1-3
    ax, ay = ctx.st(1, 0)
    qs = 280
    q1, q2 = "WHY DO THE PROS LOSE", "TO A SIMPLE INDEX FUND?"
    qs = min(qs, kit.fit(res, q2, 3500, "cond", 0.04))
    add(Txt(q1, ax, ay - 820 + qs * 0.80, qs, -2.0))
    add(Txt(q2, ax, ay - 820 + qs * 1.80, qs, -2.0, rgb=GREEN))
    add(PenMark("underline", ax, ay - 820 + qs * 1.95, tw(q2, qs) * 1.02, qs * 0.05, t_in=0.08, dur=0.55, width=14, seed=2, rgb=GREEN, sfx=False))
    # the race: 100 dots (one per fund in 100) against the green pacer; 93 end behind it
    assert round(F.under20 * 100) == 93
    t_run0, t_behind = 0.55, W(1, "behind")
    rx0, rx1, ry0, ry1 = ax - 1600, ax + 420, ay - 60, ay + 520
    race = add(Race(rx0, rx1, ry0, ry1, t_run0, t_behind - 0.05, n=100, lanes=10, behind=93, pace=0.66, seed=11,
                    t_dim=t_behind + 0.1, t_in=-1.0))
    px_end = race.pacer_x(1e9)
    add(Tag("THE PACER: S&P 500", px_end, ry1 + 30, 100, W(2, "five") - 0.25, rgb=GREEN))
    add(Txt("BEHIND", px_end - 90, race.pacer_y + 30, 84, t_behind + 0.1, rgb=GREY, align="right", track=0.12))
    add(Txt("AHEAD", px_end + 90, race.pacer_y + 30, 84, t_behind + 0.3, rgb=WHITE, align="left", track=0.12))
    # the payoff column: 92.6% over 20 years (on screen at frame 0); 79% in 2025 alone (line 3)
    cx = ax + 1250
    add(Num(cx, ay + 130, 430, F.LC_UNDER["20 yrs"], -1.0, dur=0.01, decimals=1, suffix="%", max_w=1100, t_out=None))
    add(Txt("TRAILED THE S&P 500", cx, ay + 260, 96, -1.0, max_w=1100))
    add(Txt("OVER 20 YEARS", cx, ay + 365, 92, -1.0, rgb=GREY, track=0.08))
    t79 = W(3, "seventy")
    assert round(F.LC_UNDER_2025 * 100) == 79
    add(Rule((cx - 520, ay + 425), (cx + 520, ay + 425), L(3) + 0.1, dur=0.4, width=6, rgb=GREY))
    add(Num(cx - 230, ay + 650, 250, F.LC_UNDER_2025 * 100, t79, dur=0.01, suffix="%", hit=0.3, spin_from=L(3) + 0.2))
    add(Txt("IN 2025", cx + 50, ay + 560, 92, W(3, "twenty") - 0.1, align="left", track=0.06))
    add(Txt("ALONE", cx + 50, ay + 655, 92, W(3, "twenty") + 0.1, align="left", rgb=GREY, track=0.06))
    note(f"LARGE-CAP US STOCK FUNDS VS THE S&P 500  ·  {F.L20Y} AND 2025  ·  S&P DJI SPIVA SCORECARDS  ·  ONE DOT = ONE FUND IN 100 (ILLUSTRATION)",
         ax, ay + 765, -1.0, max_w=3550, size=80)
    # camera: frame 0 holds the whole hook block; then lean to the race, to the pacer's tag, to the 79%
    z0 = frame(0.0, ax, ay - 40, 3600, 1640, rot=-0.3, strength=0.25, radius=3200)
    cam(t_run0 + 2.4, ax - 40, ay - 40, z0 * 1.005, -0.1, radius=2800, strength=0.3, at=0.40, light=(ax - 500, ay + 150))
    cam(t_behind + 0.35, ax - 70, ay - 40, z0 * 1.01, 0.1, radius=2600, strength=0.35, at=0.40, light=(px_end - 300, ay + 250))
    cam(W(2, "five") + 0.3, ax - 30, ay - 40, z0 * 1.015, 0.2, radius=2700, strength=0.35, at=0.40, light=(px_end, ay + 200))
    cam(t79 + 0.25, ax + 60, ay - 40, z0 * 1.02, 0.25, radius=2600, strength=0.35, at=0.40, light=(cx, ay + 450))
    cam(E(3) - 0.3, ax + 80, ay - 40, z0 * 1.025, 0.3, radius=2600, strength=0.35, at=0.40, light=(cx, ay + 450))

    # ================================================================ B  experts vs autopilot: lines 4-6
    bx, by = ctx.st(1, 1)
    head("WHO SHOULD WIN?", bx, by - 700, L(4) - 0.3)
    lx, rx = bx - 1080, bx + 1100
    t_pro, t_auto = L(4) + 0.15, W(5, "fund") - 0.2
    ph = add(Print("P07", lx, by - 130, 1400, rot=-1.0, t_in=t_pro, pin=False, border=0.02))
    add(Tag("ACTIVE FUNDS", lx, by - 130 - ph.size_from(doc.meta)[1] / 2 - 60, 100, t_pro + 0.3, rot=-1.0, rgb=WHITE))
    add(Txt("EXPERTS", lx, by + 610, 220, W(4, "professionals") - 0.1))
    note("ANALYSTS  ·  RESEARCH  ·  TRADING", lx, by + 735, W(4, "research"))
    note("NYSE TRADING FLOOR  ·  UNDATED PHOTO", lx, by + 440, t_pro + 0.5, max_w=1350)
    pw, phh = 1300, 1060
    add(Panel(rx, by - 130, pw, phh, t_auto - 0.25, rgb=GREEN, stroke=12))
    add(Tag("INDEX FUND", rx, by - 130 - phh / 2 - 60, 100, t_auto, rgb=GREEN))
    for k in range(3):                                                         # a little lane inside the card
        yy = by - 330 + k * 300
        add(Rule((rx - pw / 2 + 90, yy), (rx + pw / 2 - 90, yy), t_auto - 0.1, dur=0.4, width=7, rgb=GREY))
    add(Runner((rx - pw / 2 + 150, by - 180), (rx + pw / 2 - 150, by - 180), t_auto + 0.1, E(6) + 0.3, r=70, t_in=t_auto - 0.05))
    add(Txt("BUYS THE LIST  ·  HOLDS IT", rx, by + 220, 84, t_auto + 0.4, rgb=GREY, track=0.06))
    add(Txt("AUTOPILOT", rx, by + 610, 220, W(5, "research") - 0.1, rgb=GREEN))
    note("NO STOCK PICKING", rx, by + 735, W(5, "research") + 0.2)
    vs = add(Txt("VS", bx + 10, by - 40, 170, L(4) + 0.6, rgb=GREY, t_out=L(6) - 0.1))
    # line 6: a big question; LUCK? struck out; the stamp
    t_luck, t_ar = W(6, "luck"), W(6, "arithmetic")
    add(Txt("?", bx + 10, by + 120, 520, L(6) + 0.05))
    add(Txt("LUCK?", bx + 10, by + 330, 120, t_luck - 0.15, rgb=GREY))
    add(PenMark("strike", bx + 10, by + 290, 420, 40, t_in=t_luck + 0.25, dur=0.3, width=14, seed=4, rgb=WHITE))
    add(Stamp("ARITHMETIC", bx + 10, by + 520, size=120, rot=-5, t_in=t_ar - 0.05, rgb=WHITE))
    assert vs is not None
    frame(L(4) + 0.5, bx, by, SW, SH, rot=0.2, light=(lx, by), radius=2400)
    frame(E(4) - 0.2, bx - 50, by, SW, SH, zoom=ctx.fit(SW, SH) * 1.03, rot=0.1, light=(lx, by), radius=2400)
    frame(t_auto + 0.4, bx + 60, by, SW, SH, zoom=ctx.fit(SW, SH) * 1.04, rot=-0.1, light=(rx, by), radius=2300)
    frame(L(6) + 0.4, bx, by + 30, SW, SH, zoom=ctx.fit(SW, SH) * 1.02, rot=0.0, light=(bx, by + 200), radius=2700, strength=0.3)
    frame(t_ar + 0.25, bx, by + 50, SW, SH, zoom=ctx.fit(SW, SH) * 1.06, rot=0.2, light=(bx, by + 350), radius=2200, strength=0.4)
    frame(E(6) - 0.2, bx + 20, by + 50, SW, SH, zoom=ctx.fit(SW, SH) * 1.07, rot=0.3, light=(bx, by + 350), radius=2200, strength=0.4)

    # ================================================================ C  coming up: lines 7-8
    cx_, cy_ = ctx.st(1, 2)
    add(Tag("COMING UP", cx_ - 1700, cy_ - 745, 100, L(7) - 0.5, rgb=WHITE, align="left", sfx=False))
    xs = (cx_ - 1180, cx_, cx_ + 1180)
    tw_, th_ = 1060, 1240
    t_bet, t_zero, t_weak = W(7, "bet") - 0.2, W(7, "zero"), W(8, "weak") - 0.3
    for x, t in zip(xs, (L(7) - 0.3, W(7, "test") - 0.3, t_weak)):
        add(Panel(x, cy_ - 30, tw_, th_, t, rgb=GREY, stroke=8, sfx=False))
    # tile 1: the bet
    add(Print("P05", xs[0], cy_ - 200, 860, rot=-1.2, t_in=L(7) - 0.2, pin=False, border=0.02, z=15))
    add(Num(xs[0], cy_ + 360, 170, F.BET_PRIZE, t_bet, dur=0.01, prefix="$", hit=0.25, max_w=940))
    add(Txt("THE BET", xs[0], cy_ + 470, 90, t_bet + 0.25, rgb=GREY, track=0.1))
    # tile 2: 164 dots that all drop out
    add(Dots(xs[1], cy_ - 250, F.PERSIST_TOPQ_START, 14, 62, W(7, "test") - 0.2, r=21, appear=0.5,
             steps=[dict(t=t_zero - 0.55, a=0, b=F.PERSIST_TOPQ_START, state="out", dur=0.55, order="random", seed=8)]))
    add(Txt(f"{F.PERSIST_TOPQ_START} PAST WINNERS", xs[1], cy_ + 250, 84, W(7, "winners") - 0.1, rgb=GREY, track=0.06, max_w=940))
    add(Num(xs[1], cy_ + 420, 200, F.PERSIST_TOPQ_STAYED, t_zero, dur=0.01, hit=0.3, spin_from=W(7, "winners")))
    add(Txt("STAYED ON TOP", xs[1], cy_ + 520, 84, t_zero + 0.2, rgb=GREY, track=0.08))
    # tile 3: the catch: the pacer, cracked
    gx, gy = xs[2], cy_ - 250
    add(Runner((gx - 300, gy), (gx, gy), t_weak, t_weak + 0.35, r=150, t_in=t_weak, trail=True))
    t_crack = W(8, "weak") + 0.05
    for k, (p0, p1) in enumerate((((gx - 70, gy - 175), (gx + 45, gy - 50)), ((gx + 45, gy - 50), (gx - 40, gy + 45)),
                                  ((gx - 40, gy + 45), (gx + 60, gy + 178)))):
        add(Rule(p0, p1, t_crack + 0.1 * k, dur=0.12, width=26, rgb=kit.NAVY, z=40, sfx=(k == 0)))
    add(Txt("THE CATCH", xs[2], cy_ + 440, 130, W(8, "honest"), track=0.06))
    note("INDEX FUNDS HAVE WEAK SPOTS", xs[2], cy_ + 250, W(8, "weak"), max_w=940, size=80)
    frame(L(7) + 0.5, cx_ - 250, cy_, SW, SH, rot=-0.2, light=(xs[0], cy_), radius=2300)
    frame(t_bet + 0.4, cx_ - 150, cy_, SW, SH, zoom=ctx.fit(SW, SH) * 1.02, rot=-0.1, light=(xs[0] + 300, cy_), radius=2500)
    frame(t_zero + 0.3, cx_ + 60, cy_, SW, SH, zoom=ctx.fit(SW, SH) * 1.03, rot=0.1, light=(xs[1], cy_), radius=2300)
    frame(L(8) + 0.4, cx_ + 150, cy_, SW, SH, zoom=ctx.fit(SW, SH) * 1.04, rot=0.2, light=(xs[2], cy_), radius=2300)
    frame(E(8) - 0.2, cx_ + 180, cy_ + 10, SW, SH, zoom=ctx.fit(SW, SH) * 1.05, rot=0.3, light=(xs[2], cy_), radius=2300)

    # ================================================================ D  an index is a list: lines 9-11
    dx, dy = ctx.st(1, 3)
    sx, sw_, sh_ = dx - 1130, 1300, 1520
    t_sp, t_500 = W(10, "five") - 0.1, W(10, "five", nth=1)
    add(ListSheet(sx, dy, sw_, sh_, L(9) + 0.05, header="THE S&P 500", t_header=t_sp, rows=60, cols=2, t_rows=t_sp + 0.1, rows_dur=1.4,
                  footer="~500 LARGE US COMPANIES", t_footer=t_500 + 0.1, rot=-1.0))
    add(Txt("AN INDEX = A LIST", dx + 760, dy - 560, 200, W(9, "list") - 0.15))
    p1 = add(Print("P01", dx + 470, dy + 90, 1150, rot=1.0, t_in=W(10, "lists") - 0.1, pin=False, border=0.02))
    note("NEW YORK STOCK EXCHANGE", dx + 470, dy + 90 + p1.size_from(doc.meta)[1] / 2 + 120, W(10, "largest"), size=80)
    rgx = dx + 1420
    head("THE COMMITTEE", rgx, dy - 330, W(11, "committee") - 0.1, size=100)
    note("S&P DOW JONES INDICES", rgx, dy - 235, W(11, "committee") + 0.2, size=70, max_w=760)
    for k, (lab, wd) in enumerate((("SIZE", "size"), ("PROFITS", "profits"), ("EASY TO TRADE", "trading"))):
        add(Tag(lab, rgx, dy - 120 + k * 230, 100, W(11, wd) - 0.1, rot=(-2, 1.5, -1)[k], rgb=WHITE))
    frame(L(9) + 0.45, dx - 150, dy, SW, SH, rot=-0.2, light=(sx, dy), radius=2400)
    frame(t_sp + 0.3, dx - 80, dy, SW, SH, zoom=ctx.fit(SW, SH) * 1.02, rot=-0.1, light=(sx + 400, dy), radius=2600)
    frame(L(11) + 0.4, dx + 60, dy, SW, SH, zoom=ctx.fit(SW, SH) * 1.03, rot=0.1, light=(dx + 800, dy), radius=2500)
    frame(E(11) - 0.2, dx + 100, dy + 10, SW, SH, zoom=ctx.fit(SW, SH) * 1.05, rot=0.2, light=(rgx - 200, dy), radius=2300)

    # ================================================================ E  buy the whole list, hold; slices: lines 12-13
    ex, ey = ctx.st(1, 4)
    lsx = ex - 1150
    t_buy, t_hold = W(12, "buys"), W(12, "holds")
    add(ListSheet(lsx, ey - 90, 1100, 1300, L(12) - 0.6, header="THE LIST", rows=40, cols=2, rows_dur=0.6, tick_t=t_buy, tick_dur=0.9,
                  rot=1.0))
    add(Tag("BUY ALL", lsx - 230, ey + 640, 110, W(12, "every"), rgb=GREEN, rot=-1.5))
    add(Tag("HOLD", lsx + 330, ey + 640, 110, t_hold - 0.05, rgb=WHITE, rot=1.5))
    bx0, bw = ex - 300, 2050
    weights = [26, 13, 9, 7, 6, 5, 4.5, 4] + [3] * 4 + [2] * 6 + [1] * 10
    t_big = W(13, "bigger", nth=1)
    add(Block(bx0, ey - 270, bx0 + bw, ey + 30, L(12) + 0.6, rgb=GREY, dash=(40, 30), width=8, radius=12, t_out=L(13) + 0.3))
    sb = add(SliceBar(bx0, ey - 120, bw, 300, weights, L(13) - 0.1, dur=0.8, t_hi=t_big - 0.05, k_hi=1))
    add(Txt("BIGGEST COMPANY", sb.slice_x(0), ey - 420, 90, t_big + 0.2, rgb=GREEN, max_w=sb.slice_w(0) + 300))
    add(Txt("SMALLER", bx0 + bw - 40, ey - 340, 84, t_big + 0.4, rgb=GREY, align="right"))
    add(Rule((bx0, ey + 90), (bx0 + bw, ey + 90), L(13) + 0.3, dur=0.6, width=6, rgb=GREY))
    add(Txt("ONE INDEX FUND", ex + 725, ey + 230, 110, L(13) + 0.4, rgb=WHITE, track=0.06))
    add(Txt("WEIGHTED BY SIZE", ex + 725, ey + 420, 150, W(13, "weighting") - 0.3, rgb=GREEN))
    note("ILLUSTRATION, NOT REAL WEIGHTS", ex + 725, ey + 540, W(13, "weighting"))
    frame(L(12) + 0.45, ex - 150, ey, SW, SH, rot=0.2, light=(lsx, ey), radius=2400)
    frame(t_hold + 0.2, ex - 100, ey, SW, SH, zoom=ctx.fit(SW, SH) * 1.02, rot=0.1, light=(lsx, ey + 300), radius=2400)
    frame(L(13) + 0.4, ex + 120, ey, SW, SH, zoom=ctx.fit(SW, SH) * 1.03, rot=-0.1, light=(ex + 700, ey), radius=2400)
    frame(E(13) - 0.2, ex + 150, ey + 10, SW, SH, zoom=ctx.fit(SW, SH) * 1.05, rot=-0.2, light=(ex + 700, ey + 100), radius=2300)

    # ================================================================ F  the pacer alone; the active runner with a bill: lines 14-15
    fx, fy = ctx.st(1, 5)
    x0, x1 = fx - 1750, fx + 1750
    lane_ys = (fy - 600, fy - 100, fy + 400)
    for k, yy in enumerate(lane_ys):
        add(Rule((x0, yy), (x1, yy), L(14) - 0.6 + 0.1 * k, dur=0.7, width=10, rgb=GREY))
    add(Rule((x0 + 120, lane_ys[0]), (x0 + 120, lane_ys[2]), L(14) - 0.4, dur=0.4, width=18, rgb=WHITE))
    add(Tag("THE INDEX FUND", x0 + 260, fy - 770, 95, L(14) - 0.3, rgb=GREEN, align="left", sfx=False))
    t_go = L(14) + 0.35
    add(Runner((x0 + 260, fy - 350), (x1 - 250, fy - 350), t_go, E(15) - 0.1, r=80, t_in=L(14) - 0.3))
    add(Txt("NO GUESSING", x1 - 60, fy - 690, 120, W(14, "guess"), rgb=GREEN, align="right", track=0.06))
    add(Txt("AN EVEN PACE", x1 - 60, fy - 180, 84, W(14, "pace"), rgb=GREY, align="right", track=0.08))
    t_pro2, t_bill = L(15) + 0.2, W(15, "theirs") - 0.05                  # the bill drops on "theirs comes with a bill" (the word is last)
    add(Tag("AN ACTIVE FUND", x0, fy + 470, 95, t_pro2, rgb=WHITE, align="left"))
    add(Runner((x0 + 260, fy + 150), (fx + 700, fy + 150), t_pro2 + 0.2, E(15) - 0.1, r=80, rgb=WHITE, weave=110, weave_n=4,
               weight=(230, 170), t_weight=t_bill, t_in=t_pro2))
    add(Txt("TRADES  ·  PICKS  ·  SWITCHES", fx + 250, fy + 560, 84, W(15, "different"), rgb=GREY, track=0.06))
    add(Txt("+ A BILL", x1 - 60, fy + 250, 150, W(15, "bill") - 0.2, align="right"))
    frame(L(14) + 0.45, fx - 120, fy, SW, SH, rot=-0.2, light=(fx - 600, fy - 350), radius=2600)
    frame(W(14, "pace") + 0.2, fx + 60, fy, SW, SH, zoom=ctx.fit(SW, SH) * 1.02, rot=0.0, light=(fx + 400, fy - 350), radius=2500)
    frame(L(15) + 0.45, fx - 20, fy + 40, SW, SH, zoom=ctx.fit(SW, SH) * 1.03, rot=0.2, light=(fx, fy + 150), radius=2600)
    frame(E(15) + 0.1, fx + 120, fy + 60, SW, SH, zoom=ctx.fit(SW, SH) * 1.06, rot=0.3, light=(fx + 500, fy + 150), radius=2400)
