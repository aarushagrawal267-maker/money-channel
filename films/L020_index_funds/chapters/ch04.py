"""Chapter 4  THE BET  (lines 46-59).  Lane 4; the camera runs RIGHT -> LEFT along it (in from the FINISH side).

Stations (ctx.st(4, k), k in visiting order = right to left; inside a station the camera drifts left too):
    A k=0  lines 46-47  Buffett's photo (2010) and the bet as a wager ticket typeset for this film: 2007 lands in the stub,
                        $1,000,000 on "million", FOR CHARITY; on line 47 the terms print: INDEX FUND (S&P 500) vs HEDGE
                        FUNDS, 10 YEARS, 2008-2017
    B k=1  lines 48-50  THE OPPONENT: PROTÉGÉ PARTNERS, five white cards A-E fan out; on line 49 200 dots fly out of the
                        cards into one field (200+, one dot = one hedge fund); line 50: dots are switched (a dot shrinks
                        away, a new one flies in: FREE TO SWITCH), a hatched bill grows under the cards: STEEP FEES
    C k=2  line 51      the opponent's assets as a pie; a 2.5 % wedge (to scale) is cut out, hatched, pulled away: ~2.5%
                        FIXED FEES, OF ASSETS EVERY YEAR, BUFFETT'S ESTIMATE; a dashed wedge (no figure): + A CUT OF ANY GAINS
    D k=3  lines 52-54  the race: the green runner (the index fund) on a 10-year course (2008 ... 2017) drops to -37% in
                        the first year, then a dashed climb (years between not shown) to the finish: WON, +125.8% TOTAL GAIN
    E k=4  lines 55-56  the finish as six lanes on one scale: INDEX FUND +125.8% (green) and picks A-E (white, +21.7 / +42.3 /
                        +87.7 / +2.8 / +27.0%), D ringed LOWEST, C ringed HIGHEST; AVERAGE PER YEAR 8.5% vs BEST PICK 6.5%
    F k=5  lines 57-59  the ticket again; the prize grows on one scale from $1,000,000 to $2,222,279, GIRLS INC. OF OMAHA;
                        Buffett's quote on a slip typeset for this film, highlighted line by line (FEES NEVER FALTER stays
                        lit); one race of two runners, then a whole field of dots: EVERY FUND?
Every number comes from ctx.F (facts.py). Keys stay in [L(46) - 0.3, E(59) + 0.4]; scene.py adds the turns.
"""
import kit
from kit import Num, Tag, Txt
from engine import PenMark, Print, Stamp, ease_out_cubic

from items import (BAR_BLUE, GREEN_INK, PAPER_MUTE, Arrow, Block, Chequer, Dots, Hatch, LaneBar, Marker, NoteCard, PathRunner,
                   PieCut, Ping, QuoteSlip, Rule, Runner, Shift, Swarm, Ticket)


def build(film, doc, ctx):
    L, E, W, S, F = ctx.L, ctx.E, ctx.W, ctx.S, ctx.F
    add, cam, frame, head, note = ctx.add, ctx.cam, ctx.frame, ctx.head, ctx.note
    GREEN, WHITE = ctx.GREEN, ctx.WHITE
    SW, SH = ctx.SW, ctx.SH
    GREY = S.mute
    res = doc.res()
    Z = ctx.fit(SW, SH)

    def Land(x, y, size, value, t, **k):
        """A figure that lands at once on its word: no roll (start = value), so no frame ever shows a passing number."""
        return Num(x, y, size, value, t, dur=0.01, start=value, **k)

    # ================================================================ A  Buffett's bet, as a ticket: lines 46-47
    ax, ay = ctx.st(4, 0)
    phx, phy, phw = ax + 1080, ay - 200, 1150
    ph = add(Print("P05", phx, phy, phw, rot=1.0, t_in=L(46) - 0.7, pin=False, border=0.02))
    phh = ph.size_from(doc.meta)[1]
    add(Tag("WARREN BUFFETT", phx - phw / 2 + 20, phy + phh / 2 + 70, 100, L(46) + 0.05, rgb=WHITE, align="left", rot=1.0))
    note("PHOTO FROM 2010", phx - phw / 2 + 25, phy + phh / 2 + 300, L(46) + 0.4, align="left")
    t7, tmil, tchar = W(46, "seven"), W(46, "million"), W(46, "charity")
    tix_, tbeat, thedge, tten = W(47, "index"), W(47, "beat"), W(47, "hedge"), W(47, "ten")
    assert F.BET_YEAR == 2007 and F.BET_PRIZE == 1e6
    tk_x, tk_y, tk_w, tk_h = ax - 700, ay - 90, 2000, 1150
    t_tk = L(46) - 0.6
    tk = add(Ticket(tk_x, tk_y, tk_w, tk_h, t_tk, stub=0.22, rot=-0.8, texts=[
        dict(text="YEAR", t=t_tk + 0.2, fx=0.11, fy=0.29, size=70, rgb=PAPER_MUTE, align="center", track=0.14),
        dict(text=str(F.BET_YEAR), t=t7, fx=0.11, fy=0.45, size=175, align="center", pop=True),
        dict(text="TERM", t=tten - 0.25, fx=0.11, fy=0.66, size=70, rgb=PAPER_MUTE, align="center", track=0.14),
        dict(text="10 YEARS", t=tten, fx=0.11, fy=0.78, size=100, align="center", pop=True),
        dict(text=f"{F.BET_START}–{F.BET_END}", t=tten + 0.2, fx=0.11, fy=0.88, size=80, align="center", rgb=PAPER_MUTE),
        dict(text="THE BET", t=t_tk + 0.2, fx=0.27, fy=0.17, size=80, rgb=PAPER_MUTE, track=0.14),
        dict(text=f"${F.BET_PRIZE:,.0f}", t=tmil, fx=0.27, fy=0.42, size=260, pop=True),
        dict(text="FOR CHARITY", t=tchar - 0.05, fx=0.27, fy=0.55, size=110),
        dict(text="INDEX FUND (S&P 500)", t=tix_ - 0.1, fx=0.27, fy=0.76, size=110, rgb=GREEN_INK),
        dict(text="VS", t=tbeat - 0.05, fx=0.27, fy=0.89, size=90, rgb=PAPER_MUTE, track=0.1),
        dict(text="HEDGE FUNDS", t=thedge - 0.1, fx=0.33, fy=0.89, size=110),
    ], rules=[dict(fy=0.63, t=L(47) - 0.2)]))
    ux, uy = tk.at(0.505, 0.795)
    add(PenMark("underline", ux, uy, 0.47 * tk_w, 22, t_in=tbeat + 0.05, dur=0.35, width=12, seed=4, rot=-0.8, rgb=GREEN_INK))
    note("TICKET TYPESET FOR THIS FILM", tk_x, ay + 650, t_tk + 0.3)
    note(F.SRC_BET, ax, ay + 755, L(46) + 0.4, max_w=3400)
    frame(L(46) + 0.5, ax + 150, ay, SW, SH, rot=0.2, light=(phx, phy), radius=2400)
    frame(t7 + 0.2, ax + 60, ay, SW, SH, zoom=Z * 1.02, rot=0.1, light=(tk_x - 750, ay - 50), radius=2400)
    frame(tmil + 0.25, ax - 20, ay + 10, SW, SH, zoom=Z * 1.04, rot=0.0, light=(tk_x, ay - 250), radius=2400)
    frame(L(47) + 0.4, ax - 110, ay + 20, SW, SH, zoom=Z * 1.06, rot=-0.1, light=(tk_x, ay + 250), radius=2300)
    frame(E(47) - 0.2, ax - 170, ay + 30, SW, SH, zoom=Z * 1.08, rot=-0.2, light=(tk_x - 300, ay + 250), radius=2300)

    # ================================================================ B  the opponent: 5 funds of funds -> 200+ hedge funds: lines 48-50
    bx, by = ctx.st(4, 1)
    t_opp, t_pro, t_five = W(48, "opponent"), W(48, "Protege"), W(48, "five")
    t_slide = L(49) - 0.1                                            # the opponent moves aside; its money pours out to the left

    def slide(item):
        return add(Shift(item, a=(-1000, 0), b=(0, 0), t0=t_slide, dur=0.55))
    slide(Tag("THE OPPONENT", bx + 300, by - 700, 100, L(48) - 0.2, rgb=WHITE, align="left"))
    slide(Txt("PROTÉGÉ PARTNERS", bx + 1000, by - 410, 190, t_pro - 0.1, max_w=1450))
    cards = []
    for k, ltr in enumerate("ABCDE"):
        cxk, cyk = bx + 420 + k * 290, by - 100 + abs(k - 2) * 28
        t = t_five - 0.25 + 0.13 * k
        slide(Block(cxk - 100, cyk - 140, cxk + 100, cyk + 140, L(48) - 0.5 + 0.06 * k, dur=0.3, dash=(24, 18), width=7, rgb=GREY,
                    radius=8, t_out=t + 0.3))                        # five empty slots wait for the five picks
        slide(NoteCard(cxk, cyk, 250, 330, t, title=ltr, title_size=210, rot=(k - 2) * 4.0, sfx=(k % 2 == 0)))
        cards.append((cxk, cyk))
    slide(Txt("EACH: A FUND THAT BUYS HEDGE FUNDS", bx + 1000, by + 240, 95, W(48, "funds", nth=1) + 0.05, rgb=GREY, track=0.05,
              max_w=1450))
    t_own, t_200 = W(49, "owned"), W(49, "two")
    t_sw, t_fees, t_steep = W(50, "switch"), W(50, "fees"), W(50, "steep")
    fcx, fcy = bx - 930, by + 10
    sw = add(Swarm(fcx, fcy, F.BET_HEDGE_FUNDS, 20, 68, cards, t_own - 0.1, spread=1.0, fly=0.55, r=21, seed=12,
                   switches=[dict(t=t_sw - 0.05, k=16, dur=1.1)]))
    assert F.BET_HEDGE_FUNDS == 200
    add(Land(fcx, by - 440, 300, F.BET_HEDGE_FUNDS, t_200, suffix="+", hit=0.25, spin_from=L(49) + 0.2))
    add(Txt("ONE DOT = ONE HEDGE FUND  ·  ILLUSTRATION", fcx, sw.rect[3] + 150, 95, W(49, "hedge"), rgb=GREY, track=0.06, max_w=1500))
    add(Tag("FREE TO SWITCH", fcx, sw.rect[3] + 230, 100, t_sw + 0.05, rgb=WHITE))
    add(Hatch(bx + 330, by + 330, bx + 1670, by + 440, t_fees - 0.1, dur=0.6, spacing=36, width=8))
    add(Txt("STEEP FEES", bx + 1000, by + 610, 140, t_steep - 0.05, track=0.06))
    note(F.SRC_BET, bx + 1000, by + 745, L(49) + 0.3, max_w=1600)            # after the push-in (it would sit on the caption line)
    frame(L(48) + 0.45, bx + 40, by - 160, 2600, 1350, zoom=1.20, rot=0.3, light=(bx, by - 400), radius=2000)
    frame(t_five + 0.35, bx + 20, by - 150, 2600, 1350, zoom=1.24, rot=0.2, light=(bx, by - 100), radius=1900)
    frame(t_own + 0.35, bx + 40, by + 10, SW, SH, zoom=Z * 1.02, rot=0.1, light=(bx - 400, by - 50), radius=2600)
    frame(t_200 + 0.3, bx - 60, by, SW, SH, zoom=Z * 1.04, rot=0.0, light=(fcx, by - 200), radius=2300)
    frame(L(50) + 0.4, bx - 120, by + 10, SW, SH, zoom=Z * 1.05, rot=-0.1, light=(fcx, by + 150), radius=2300)
    frame(t_fees + 0.2, bx - 60, by + 20, SW, SH, zoom=Z * 1.05, rot=-0.2, light=(bx + 900, by + 400), radius=2400)
    frame(E(50) - 0.2, bx - 100, by + 30, SW, SH, zoom=Z * 1.06, rot=-0.3, light=(bx + 700, by + 450), radius=2400)

    # ================================================================ C  the fee: a 2.5 % wedge of the assets, every year: line 51
    cx, cy = ctx.st(4, 2)
    t_est, t_25, t_ass, t_share = W(51, "estimated"), W(51, "two"), W(51, "assets"), W(51, "share")
    fee = F.BET_FIXED_FEE * 360.0                                    # the wedge, to scale: 2.5 % of the circle = 9 degrees
    pcx, pcy, pr = cx - 780, cy - 40, 640
    pie = add(PieCut(pcx, pcy, pr, L(51) - 0.7, cuts=[
        dict(a0=-fee / 2, sweep=fee, t=t_25 - 0.2, kind="hatch", pull=230, spacing=22, width=6),
        dict(a0=fee / 2 + 5, sweep=16.0, t=t_share - 0.15, kind="dash", pull=170)]))
    add(Txt("THE ASSETS", pcx - 300, pcy + 40, 120, L(51) - 0.4, track=0.08))
    head("THE OPPONENT'S FEES", cx + 1000, cy - 690, L(51) - 0.6, size=105)
    nx = cx + 330
    add(Txt("FIXED FEES", nx, cy - 520, 115, L(51) - 0.3, rgb=GREY, align="left", track=0.08))
    add(Land(nx, cy - 170, 400, F.BET_FIXED_FEE * 100, t_25, decimals=1, prefix="~", suffix="%", align="left", hit=0.25,
             spin_from=L(51)))
    add(Txt("OF ASSETS, EVERY YEAR", nx, cy - 25, 115, t_ass - 0.1, align="left", track=0.05))
    add(Tag("BUFFETT'S ESTIMATE", nx, cy + 70, 95, t_est, rgb=WHITE, align="left"))
    hx, hy = pie.tip(0, 1.08)
    add(Arrow((nx - 40, cy - 260), (hx + 40, hy - 20), t_25 + 0.15, dur=0.35, width=10, head=50, rgb=WHITE))
    dx_, dy_ = pie.tip(1, 1.05)
    add(Txt("+ A CUT OF ANY GAINS", nx, cy + 400, 130, t_share - 0.1, align="left", track=0.05))
    add(Txt("DASHED: NO FIGURE", nx, cy + 510, 88, t_share + 0.3, rgb=GREY, align="left", track=0.06))
    add(Arrow((nx - 40, cy + 330), (dx_ + 50, dy_ + 30), t_share + 0.1, dur=0.35, width=10, head=50, rgb=WHITE))
    note(f"WEDGE TO SCALE: {F.BET_FIXED_FEE * 100:.1f}% OF THE PIE  ·  {F.SRC_BET}", cx, cy + 755, L(51) - 0.4, max_w=3500)
    frame(L(51) + 0.45, cx - 60, cy, SW, SH, rot=-0.2, light=(pcx + 300, cy - 50), radius=2400)
    frame(t_25 + 0.3, cx - 20, cy - 10, SW, SH, zoom=Z * 1.03, rot=-0.1, light=(nx + 300, cy - 250), radius=2300)
    frame(t_share + 0.2, cx - 110, cy + 10, SW, SH, zoom=Z * 1.05, rot=0.0, light=(nx + 200, cy + 300), radius=2400)
    frame(E(51) - 0.15, cx - 140, cy + 20, SW, SH, zoom=Z * 1.05, rot=0.1, light=(cx, cy + 200), radius=2600)

    # ================================================================ D  the race: -37% in 2008, still won, +125.8%: lines 52-54
    dx, dy = ctx.st(4, 3)
    xs0, xs1 = dx - 1550, dx + 900                                  # start of 2008 ... end of 2017: 245 px a year
    yr = (xs1 - xs0) / 10.0
    y0, kp = dy + 60, 4.2                                           # 0 % line; world px per percentage point
    x1, y1 = xs0 + yr, y0 - F.BET_INDEX_2008 * kp                   # end of 2008: -37 %
    xe, ye = xs1, y0 - F.BET_INDEX_FINAL * kp                       # end of 2017: +125.8 %
    t_race, t_began, t08, t_first = W(52, "race"), W(52, "began"), W(52, "eight"), W(52, "first")
    t_lost, t37 = W(52, "lost"), W(52, "thirty")
    t_ix3, t_won = W(53, "index"), W(53, "won")
    t_ten, t_up, t126 = W(54, "ten"), W(54, "up"), W(54, "one")
    note(F.SRC_BET, xs0 - 100, dy - 600, L(52) - 0.6, align="left")
    add(Rule((xs0 - 60, y0), (xs1 + 60, y0), L(52) - 0.7, dur=0.6, width=8, rgb=GREY, dash=(30, 22)))
    add(Txt("0%", xs0 - 110, y0 + 32, 90, L(52) - 0.6, rgb=GREY, align="right"))
    yrl = dy + 545                                                   # the course (ten years) runs along the bottom
    y100 = y0 - 100 * kp                                             # a faint +100 % line: the scale of the climb
    add(Rule((xs0 - 60, y100), (xs1 - 60, y100), L(52) - 0.5, dur=0.6, width=5, rgb=GREY, dash=(14, 22)))
    add(Txt("+100%", xs0 - 110, y100 + 30, 84, L(52) - 0.4, rgb=GREY, align="right"))
    add(Block(xs0 + 6, y100 + 40, xs0 + yr - 6, yrl - 30, t08 - 0.1, dur=0.4, grow="up", rgb=WHITE, glow=False, radius=6, alpha=0.10,
              t_out=t_won))                                         # the first year, lit on "two thousand eight"
    # the course: ten years along the bottom
    add(Rule((xs0, yrl), (xs1, yrl), L(52) - 0.6, dur=0.6, width=8, rgb=GREY))
    for k in range(11):
        add(Rule((xs0 + k * yr, yrl - 26), (xs0 + k * yr, yrl + 26), L(52) - 0.6 + 0.04 * k, dur=0.15, width=8, rgb=GREY))
    add(Txt(str(F.BET_START), xs0 + yr / 2, yrl + 95, 88, L(52) - 0.5, rgb=GREY, track=0.06))
    add(Txt(str(F.BET_END), xs1 - yr / 2, yrl + 95, 88, L(52) - 0.5, rgb=GREY, track=0.06))
    add(Txt(str(F.BET_START), xs0 + yr / 2, yrl + 95, 88, t08 - 0.05, track=0.06))                 # lights on "eight"
    add(Rule((xs0, yrl), (xs0 + yr, yrl), t08 - 0.05, dur=0.3, width=14, rgb=WHITE))
    add(Txt("YEAR 1", xs0 + yr / 2, yrl - 60, 84, t_first - 0.05, track=0.06))
    add(Rule((xs0, yrl), (xs1, yrl), t_ten - 0.1, dur=0.6, width=14, rgb=WHITE))
    add(Txt("10 YEARS", (xs0 + xs1) / 2, yrl + 95, 105, t_ten, track=0.08))
    add(Chequer(xe, dy - 600, yrl - 40, L(52) - 0.5, w=56, dur=0.6))
    add(Txt("FINISH", xe - 70, dy - 470, 95, L(52) - 0.3, rgb=GREY, align="right", track=0.1, t_out=t_won - 0.3))
    # the runner: the index fund
    add(Tag("INDEX FUND (S&P 500)", xs0 - 40, y0 - 260, 95, L(52) - 0.4, rgb=GREEN, align="left"))
    add(Ping(xs0, y0, 170, t_began - 0.05, n=2, rgb=GREEN, sfx=False))
    t_d0, t_d1 = t_lost - 0.05, t37
    t_c0, t_c1 = t_ix3 - 0.05, t_won
    add(Rule((xs0, y0), (x1, y1), t_d0, dur=t_d1 - t_d0, width=18, rgb=GREEN))
    add(Rule((x1, y1), (xe, ye), t_c0, dur=t_c1 - t_c0, width=14, rgb=GREEN, dash=(40, 26)))
    pts, ts = [(xs0, y0)], [t_d0]
    for (pa, pb, ta, tb) in (((xs0, y0), (x1, y1), t_d0, t_d1), ((x1, y1), (xe, ye), t_c0, t_c1)):
        for j in range(1, 13):
            u = ease_out_cubic(j / 12)                               # the dot rides the tip of the line (Rule eases the same way)
            pts.append((pa[0] + (pb[0] - pa[0]) * u, pa[1] + (pb[1] - pa[1]) * u)); ts.append(ta + (tb - ta) * j / 12)
    add(PathRunner(pts, ts, r=58, trail=False, t_in=L(52) - 0.5))
    assert F.BET_INDEX_2008 == -37.0
    add(Land(x1 - 90, dy + 400, 230, F.BET_INDEX_2008, t37, suffix="%", fmt=lambda v: f"−{abs(v):.0f}%", align="right", hit=0.3,
             spin_from=t_first))
    add(Txt("DASHED: YEARS BETWEEN NOT SHOWN", (x1 + xe) / 2 + 150, y0 + 150, 84, t_won + 0.3, rgb=GREY, track=0.06))
    add(Stamp("WON", dx + 330, dy - 540, size=150, rot=-6, t_in=t_won - 0.04, rgb=WHITE))
    add(Txt("TOTAL GAIN", xe + 90, dy - 640, 95, t_up - 0.1, rgb=GREY, align="left", track=0.08))
    add(Land(xe + 90, ye + 75, 230, F.BET_INDEX_FINAL, t126, decimals=1, prefix="+", suffix="%", align="left", rgb=GREEN, hit=0.3,
             spin_from=L(54) + 0.3, max_w=780))
    add(Txt(f"{F.BET_START}–{F.BET_END}", xe + 90, ye + 185, 95, t126 + 0.2, align="left", track=0.06))
    add(PenMark("ellipse", xe, ye, 210, 210, t_in=t126 + 0.25, dur=0.4, width=12, seed=5, rgb=WHITE))
    note(F.DISCLAIMER, dx, dy + 755, L(52) - 0.5, max_w=3500)
    frame(L(52) + 0.45, dx + 100, dy, SW, SH, rot=0.3, light=(xs0 + 300, y0 - 100), radius=2500)
    frame(t08 + 0.25, dx - 40, dy + 10, SW, SH, zoom=Z * 1.02, rot=0.2, light=(xs0 + 200, yrl - 100), radius=2300)
    frame(t37 + 0.3, dx - 160, dy + 30, SW, SH, zoom=Z * 1.05, rot=0.1, light=(x1, y1 + 80), radius=2100)
    frame(L(53) + 0.25, dx - 100, dy + 10, SW, SH, zoom=Z * 1.03, rot=0.0, light=(dx - 200, dy - 100), radius=2800)
    frame(t_won + 0.3, dx - 40, dy, SW, SH, zoom=Z * 1.03, rot=-0.1, light=(dx + 300, dy - 350), radius=2700)
    frame(t126 + 0.3, dx - 20, dy - 10, SW, SH, zoom=Z * 1.05, rot=-0.2, light=(xe + 300, ye), radius=2300)
    frame(E(54) - 0.2, dx - 60, dy, SW, SH, zoom=Z * 1.06, rot=-0.3, light=(xe + 200, ye + 100), radius=2400)

    # ================================================================ E  the finish, six lanes on one scale: lines 55-56
    ex, ey = ctx.st(4, 4)
    lx0, kk = ex - 1280, 1750.0 / F.BET_INDEX_FINAL                 # bar start; world px per percentage point
    lane_y = [ey - 430 + k * 175 for k in range(6)]
    t_gain, t28, t877 = W(55, "gained"), W(55, "two"), W(55, "eighty")
    t28e, t877e = W(55, "eight"), W(55, "seven", nth=1)
    head(f"TOTAL GAIN, {F.BET_START}–{F.BET_END}", ex - 1760, ey - 600, L(55) - 0.6, size=100, align="left")
    for k in range(7):
        yy = lane_y[0] - 87 + k * 175
        add(Rule((lx0 - 40, yy), (ex + 1000, yy), L(55) - 0.8 + 0.04 * k, dur=0.5, width=5, rgb=GREY))
    add(Rule((lx0, lane_y[0] - 87), (lx0, lane_y[5] + 87), L(55) - 0.7, dur=0.4, width=12, rgb=WHITE))
    rows = [("INDEX FUND", GREEN, F.BET_INDEX_FINAL, L(55) - 0.75, 0.5)]
    when = {"A": (t_gain - 0.1, 0.6), "B": (t_gain - 0.05, 0.6), "C": (t877 - 0.35, 0.45), "D": (t28 - 0.15, 0.3), "E": (t_gain, 0.6)}
    rows += [(f"PICK {ltr}", WHITE, F.BET_FINAL[ltr]) + when[ltr] for ltr in "ABCDE"]
    heads = {}
    for k, (lab, rgb, v, t, dur) in enumerate(rows):
        add(Txt(lab, ex - 1760, lane_y[k] + 34, 95, L(55) - 0.6 + 0.05 * k, rgb=rgb, align="left", track=0.06))
        lb = add(LaneBar(lx0, lane_y[k], v * kk, t, dur=dur, h=56, r=46, rgb=rgb, text=f"+{v:.1f}%", text_size=115,
                         t_in=L(55) - 0.7 + 0.05 * k, sfx=(k in (0, 3, 4))))
        heads[lab] = (lb.head_x(), lane_y[k])
    for lab, t, txt, seed in (("PICK D", t28e + 0.1, "LOWEST", 2), ("PICK C", t877e + 0.1, "HIGHEST", 6)):
        hx_, hy_ = heads[lab]
        w_ = 46 + 40 + kit.text_width(res, "+00.0%", 115, "cond", 0.03) + 60
        add(PenMark("ellipse", hx_ + w_ / 2 - 30, hy_, w_ + 120, 150, t_in=t, dur=0.4, width=10, seed=seed, rgb=WHITE))
        add(Txt(txt, hx_ + w_ + 70, hy_ + 30, 84, t + 0.2, rgb=GREY, align="left", track=0.08))
    # per year (line 56): one scale again
    t_py, t85, t_best, t65 = W(56, "Per"), W(56, "eight"), W(56, "best"), W(56, "six")
    px0, pk = ex + 1090, 560.0 / F.BET_INDEX_ANNUAL
    add(Rule((px0 - 60, ey - 700), (px0 - 60, ey + 470), L(56) - 0.4, dur=0.5, width=6, rgb=GREY))
    add(Txt("AVERAGE PER YEAR", px0, ey - 600, 100, t_py - 0.1, rgb=GREY, align="left", track=0.06))
    add(Land(px0, ey - 300, 280, F.BET_INDEX_ANNUAL, t85, decimals=1, suffix="%", rgb=GREEN, align="left", hit=0.25,
             spin_from=L(56)))
    add(Txt("INDEX FUND", px0, ey - 185, 95, W(56, "index") - 0.1, rgb=GREEN, align="left", track=0.06))
    add(Block(px0, ey - 140, px0 + F.BET_INDEX_ANNUAL * pk, ey - 100, t85 - 0.1, dur=0.35, rgb=GREEN, radius=8))
    assert max(F.BET_ANNUAL.values()) == F.BET_ANNUAL["C"] == 6.5
    add(Land(px0, ey + 170, 280, F.BET_ANNUAL["C"], t65, decimals=1, suffix="%", align="left", hit=0.2, spin_from=t_best - 0.2))
    add(Txt("BEST PICK: C", px0, ey + 285, 95, t_best - 0.1, align="left", track=0.06))
    add(Block(px0, ey + 330, px0 + F.BET_ANNUAL["C"] * pk, ey + 370, t65 - 0.1, dur=0.35, rgb=WHITE, radius=8))
    note(f"{F.SRC_BET}  ·  ONE SCALE PER CHART", ex, ey + 650, L(55) - 0.5, max_w=3500)
    note(F.DISCLAIMER, ex, ey + 755, L(55) - 0.5, max_w=3500)
    frame(L(55) + 0.45, ex - 150, ey, SW, SH, rot=-0.3, light=(ex - 600, ey - 150), radius=2600)
    frame(t28 + 0.3, ex - 190, ey + 10, SW, SH, zoom=Z * 1.03, rot=-0.2, light=(lx0 + 200, lane_y[4]), radius=2300)
    frame(t877 + 0.3, ex - 130, ey + 10, SW, SH, zoom=Z * 1.04, rot=-0.1, light=(heads["PICK C"][0], lane_y[3]), radius=2300)
    frame(L(56) + 0.4, ex + 40, ey, SW, SH, zoom=Z * 1.04, rot=0.0, light=(px0 + 300, ey - 300), radius=2300)
    frame(t65 + 0.3, ex - 10, ey + 10, SW, SH, zoom=Z * 1.05, rot=0.1, light=(px0 + 300, ey + 180), radius=2300)
    frame(E(56) - 0.2, ex - 60, ey + 10, SW, SH, zoom=Z * 1.06, rot=0.2, light=(ex + 400, ey), radius=2600)

    # ================================================================ F  the prize; the quote; every fund? lines 57-59
    fx, fy = ctx.st(4, 5)
    t_grew, t222, t_went, t_girls = W(57, "grew"), W(57, "two"), W(57, "went"), W(57, "Girls")
    t_let = W(58, "letter")
    t_q1, t_q2, t_q3 = W(58, "performance"), W(58, "performance", nth=1), W(58, "Fees")
    t_one, t_race, t_tests, t_every = W(59, "one"), W(59, "race"), W(59, "tests"), W(59, "every")
    t_off = E(57) - 0.15                                             # the prize block clears for the quote
    # left: the ticket again (the bet), until the quote slip drops over it
    tk2x, tk2y, tk2w, tk2h = fx - 830, fy - 120, 1650, 950
    add(Ticket(tk2x, tk2y, tk2w, tk2h, L(57) - 0.7, stub=0.24, rot=1.0, z=11, t_out=L(58) + 0.1, sfx=False, texts=[
        dict(text="YEAR", t=-9, fx=0.12, fy=0.36, size=60, rgb=PAPER_MUTE, align="center", track=0.14),
        dict(text=str(F.BET_YEAR), t=-9, fx=0.12, fy=0.52, size=150, align="center"),
        dict(text="THE BET", t=-9, fx=0.29, fy=0.22, size=70, rgb=PAPER_MUTE, track=0.14),
        dict(text=f"${F.BET_PRIZE:,.0f}", t=-9, fx=0.29, fy=0.52, size=230),
        dict(text="FOR CHARITY", t=-9, fx=0.29, fy=0.70, size=105),
    ], rules=[dict(fy=0.80, t=-9)]))
    # right: the prize on one scale ($1,000,000 -> $2,222,279)
    fb, kpz = fy + 330, 900.0 / F.BET_DONATED
    bxp, bw = fx + 760, 190
    h1, h2 = F.BET_PRIZE * kpz, F.BET_DONATED * kpz
    lab = bxp + bw + 90
    add(Rule((bxp - bw - 80, fb), (bxp + bw + 80, fb), L(57) - 0.7, dur=0.4, width=10, rgb=GREY, t_out=t_off))
    add(Block(bxp - bw, fb - h1, bxp + bw, fb, L(57) - 0.6, dur=0.4, grow="up", rgb=BAR_BLUE, glow=False, radius=8, t_out=t_off))
    add(Block(bxp - bw, fb - h2, bxp + bw, fb, t_grew - 0.1, dur=0.8, dash=(30, 22), width=8, rgb=GREY, radius=8, t_out=t_off))
    add(Block(bxp - bw, fb - h2, bxp + bw, fb - h1, t_grew - 0.05, dur=0.75, grow="up", rgb=WHITE, radius=8, t_out=t_off))
    add(Rule((bxp + bw + 10, fb - h1), (lab + 650, fb - h1), L(57) - 0.5, dur=0.4, width=6, rgb=GREY, dash=(20, 14), t_out=t_off))
    add(Txt(f"${F.BET_PRIZE:,.0f}  ·  {F.BET_YEAR}", lab, fb - h1 - 40, 100, L(57) - 0.5, rgb=GREY, align="left", track=0.05,
            t_out=t_off))
    add(Arrow((tk2x + tk2w / 2 + 40, tk2y + 30), (bxp - bw - 40, fb - h1 + 40), L(57) - 0.3, dur=0.45, width=10, head=50, rgb=GREY,
              t_out=t_off))
    add(Land(lab, fb - h2 + 120, 190, F.BET_DONATED, t222, prefix="$", align="left", hit=0.3, spin_from=t_grew - 0.2, max_w=760,
             t_out=t_off))
    add(Txt("PAID OUT", lab, fb - h2 + 230, 95, t222 + 0.2, rgb=GREY, align="left", track=0.08, t_out=t_off))
    add(Tag("GIRLS INC. OF OMAHA", lab - 30, fb + 60, 100, t_girls - 0.05, rgb=WHITE, align="left", t_out=t_off))
    add(Arrow((bxp, fb + 40), (lab - 60, fb + 120), t_went, dur=0.35, width=10, head=46, rgb=WHITE, t_out=t_off))
    # line 58: the quote, typeset (Buffett's words), highlighted with the voice
    qx, qy, qw, qh = fx - 650, fy - 70, 2100, 1250
    assert F.QUOTE_SRC.startswith("WARREN BUFFETT") and F.SRC_BET in F.QUOTE_SRC
    slip = add(QuoteSlip(qx, qy, qw, qh, L(58) - 0.05, lines=list(F.QUOTE), source="WARREN BUFFETT  ·  TYPESET FOR THIS FILM", size=230,
                         rot=-0.8, z=13))
    spans = slip.spans(res)
    for (cxy, wd), t, t_o in zip(spans, (t_q1 - 0.1, t_q2 - 0.1, t_q3 - 0.1), (L(59) + 0.3, L(59) + 0.3, None)):
        add(Marker(cxy[0], cxy[1], wd + 50, 175, t, dur=0.42, rot=-0.8, t_out=t_o))
    note(F.QUOTE_SRC.split("·", 1)[1].strip(), qx, fy + 640, t_let, max_w=2150)
    # line 59: one race (two runners), then every fund
    rx0, rx1 = fx + 620, fx + 1700
    ly1, ly2 = fy - 140, fy + 60
    t_r0 = t_race - 0.35
    for yy in (ly1 - 100, ly1 + 100, ly2 + 100):
        add(Rule((rx0, yy), (rx1, yy), t_r0, dur=0.4, width=6, rgb=GREY, t_out=t_tests - 0.2))
    add(Runner((rx0 + 80, ly1), (rx1 - 120, ly1), t_r0 + 0.2, t_r0 + 1.4, r=50, t_in=t_r0, t_out=t_tests - 0.2))
    add(Runner((rx0 + 80, ly2 + 15), (rx1 - 300, ly2 + 15), t_r0 + 0.2, t_r0 + 1.4, r=50, rgb=WHITE, t_in=t_r0, t_out=t_tests - 0.2))
    add(Txt("1 RACE", (rx0 + rx1) / 2, ly1 - 200, 140, t_race - 0.1, track=0.08, t_out=t_tests - 0.2))
    dots = add(Dots((rx0 + rx1) / 2, fy - 20, 240, 20, 54, t_tests - 0.1, r=18, appear=0.55))
    add(Txt("EVERY FUND?", (rx0 + rx1) / 2, dots.rect[1] - 90, 190, t_every - 0.1, max_w=1150))
    note(F.SRC_BET, fx + 950, fy + 640, L(57) - 0.4, t_out=t_off)
    note(F.DISCLAIMER, fx, fy + 750, L(57) - 0.4, t_out=t_off, max_w=3500)
    frame(L(57) + 0.45, fx + 250, fy, SW, SH, rot=0.3, light=(bxp + 300, fy - 150), radius=2400)
    frame(t222 + 0.3, fx + 300, fy - 10, SW, SH, zoom=Z * 1.03, rot=0.2, light=(lab + 200, fb - h2 + 100), radius=2200)
    frame(t_girls + 0.25, fx + 240, fy + 10, SW, SH, zoom=Z * 1.04, rot=0.1, light=(lab + 200, fb + 150), radius=2300)
    frame(E(57) - 0.2, fx + 220, fy + 10, SW, SH, zoom=Z * 1.045, rot=0.1, light=(fx - 300, fy), radius=2600)
    zq = ctx.fit(2250, 1360)
    frame(t_let + 0.2, qx + 170, qy + 20, 2250, 1360, zoom=zq, rot=0.0, light=(qx, qy - 200), radius=2000)        # START line stays out
    frame(t_q2 + 0.2, qx + 190, qy + 30, 2250, 1360, zoom=zq * 1.03, rot=-0.1, light=(qx, qy), radius=2000)
    frame(t_q3 + 0.25, qx + 200, qy + 50, 2250, 1360, zoom=zq * 1.05, rot=-0.2, light=(qx, qy + 250), radius=1900)
    frame(L(59) + 0.45, fx + 60, fy, SW, SH, rot=-0.1, light=(fx + 1150, fy - 100), radius=2600)
    frame(t_every + 0.1, fx + 110, fy + 10, SW, SH, zoom=Z * 1.02, rot=0.0, light=(fx + 1150, fy - 150), radius=2400)
    frame(E(59) + 0.1, fx + 90, fy + 20, SW, SH, zoom=Z * 1.04, rot=0.1, light=(fx + 900, fy - 100), radius=2600)
