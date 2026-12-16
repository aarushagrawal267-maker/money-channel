"""Chapter 6  IS THE CARD WORTH IT?  (lines 70-83, 5:08-6:15).  Aisle 6, the right-hand aisle; the cart travels UP it.

Stations (ctx.st(6, k), k in visiting order, bottom to top):
    A k=0  lines 70-73  the basic card and its $65 sign; a receipt prints the break-even: an assumed 5 % saving (EXAMPLE),
                        the fee, $1,300 a year; then twelve carts, one per month: about $108
    B k=1  lines 74-76  BULK TRAP: a pallet of one product under a PER UNIT: LOWER sign that gets a USED tag; then
                        (re-dressed) 36 rolls, all used, against a big tub whose filling is mostly thrown away
    C k=2  lines 77-78  the Executive card: 2 % reward, +$65 extra fee; a year of spending as one bar whose 2 % sliver
                        is the extra fee: $3,250 to break even
    D k=3  lines 79-80  a spending ruler with the break-even line: $2,000 (reward $40 under the $65 fee: -$25) and
                        $6,000 (reward $120 over it: +$55)
    E k=4  line 81      THE LESSON: a product whose profit is a sliver; a dashed card and a "?" beside it
    F k=5  lines 82-83  the checkout, laid out in the LEFT two thirds of the frame (YouTube's end screen takes the right
                        third from 6:12): the card and three plain cards (delivery club, gym, software); a LOW PRICE
                        sign with "?" and the answer: ACCESS
Every number comes from ctx.F (facts.py); every sum is a worked EXAMPLE, not advice. Nothing may be added after
E(83) + 0.4; chapters/finale.py takes over from this chapter's last camera key.
"""
import kit
from kit import Num, Tag, Txt
from engine import PenMark, text_width

from items import PAPER_INK, Arrow, Block, Boxes, Cart, MemberCard, Panel, PriceTag, Receipt, Rolls, Rule, Tub


def build(film, doc, ctx):
    L, E, W, S, F = ctx.L, ctx.E, ctx.W, ctx.S, ctx.F
    add, cam, frame, head, note = ctx.add, ctx.cam, ctx.frame, ctx.head, ctx.note
    RED, WHITE = ctx.RED, ctx.WHITE
    SW, SH = ctx.SW, ctx.SH
    GREY = S.mute
    G1, G2, G3 = (196, 194, 190), (150, 150, 156), (104, 104, 110)              # neutral greys (LAYOUT.md)
    Z = ctx.fit(SW, SH)
    res = doc.res()
    X = ctx.ax(6)
    tw = lambda s_, size, track=0.03: text_width(res, s_, size, "cond", track)     # noqa: E731
    usd = lambda v: f"${v:,.0f}"                                                # noqa: E731
    extra = F.EXEC - F.GOLD                                                     # what the upgrade costs: $65
    assert extra == 65 and F.gold_breakeven == 1300 and F.breakeven == 3250

    # ================================================================ A  the basic card: lines 70-73
    ax, ay = ctx.st(6, 0)
    t_basic, t_dep = W(70, "basic"), W(70, "depends")
    t5, t_ex = W(71, "five"), W(71, "example")
    t13, t65 = W(72, "thirteen"), W(72, "sixty-five")
    t_mo = W(73, "hundred")
    kx, ky, kw = X - 1100, ay - 400, 1160
    card = add(MemberCard(kx, ky, kw, L(70) - 0.7, rot=-2.0, tier="GOLD STAR"))
    note("ILLUSTRATION OF A CARD", kx - 60, ky + card.h / 2 + 105, L(70) - 0.3)
    sgx, sgy = X - 330, ay - 330
    add(PriceTag(sgx, sgy, 560, 480, t_basic - 0.1, big=f"${F.GOLD}", small="A YEAR", top="GOLD STAR  ·  US", rot=4))
    rcx, rw = X + 960, 1480
    rc = add(Receipt(rcx, ay - 740, rw, t_dep - 0.3, header=("GOLD STAR  ·  BREAK-EVEN", "ILLUSTRATION OF A RECEIPT"), size=104, rot=0.7, rows=[
        dict(label="SAVING VS USUAL STORE", value=f"{F.EX_SAVING * 100:.0f}%", t=t5),
        dict(label="AN ASSUMPTION, NOT A COSTCO FIGURE", t=t_ex - 0.35, kind="note"),
        dict(label="THE FEE", value=f"${F.GOLD}", t=L(72) + 0.15),
        dict(kind="rule", t=t13 - 0.3),
        dict(label="SPEND PER YEAR", value=usd(F.gold_breakeven), t=t13, kind="total"),
        dict(label=f"{usd(F.GOLD)} ÷ {F.EX_SAVING * 100:.0f}% = {usd(F.gold_breakeven)}", t=t13 + 0.45, kind="note"),
    ]))
    add(Tag("EXAMPLE", rcx + rw / 2 - 250, ay - 810, 140, t_ex - 0.05, rot=7, rgb=RED))
    add(PenMark("ellipse", rc.value_x - 205, rc.row_y(4) - 58, 540, 260, t_in=t13 + 0.3, dur=0.45, width=13, seed=4, rot=-1, rgb=RED))
    add(Arrow((sgx + 330, sgy + 60), (rc.label_x - 150, rc.row_y(2) - 30), t65 - 0.3, dur=0.35, width=18, head=90, rgb=RED))
    add(PenMark("underline", rc.value_x - 95, rc.row_y(2) + 30, 230, 22, t_in=t65, dur=0.3, width=12, seed=6, rgb=RED))
    # line 73: one cart per month
    per_month = F.gold_breakeven / 12
    assert round(per_month) == 108
    nx, ny = X - 1750, ay + 520
    add(Num(nx, ny, 310, per_month, t_mo, dur=0.01, prefix="≈ $", align="left", hit=0.3, spin_from=L(73) - 0.15))
    add(Txt("A MONTH", nx, ny + 150, 135, t_mo + 0.25, align="left", track=0.07))
    note(f"{usd(F.gold_breakeven)} ÷ 12  ·  EXAMPLE", nx, ny + 260, t_mo + 0.45, align="left")
    for k in range(12):
        add(Cart(X - 790 + (k % 4) * 218, ay + 215 + (k // 4) * 205, 165, L(73) + 0.05 + 0.07 * k, dur=0.3, rgb=WHITE, width=11, sfx=(k == 0)))
    ya = ay - 90                                                               # lines 70-72 are framed closer: card, sign and receipt
    frame(L(70) + 0.5, X - 120, ya, SW, SH, zoom=Z * 1.11, rot=-0.2, light=(kx + 250, ky), radius=2200)
    frame(t_dep + 0.6, X - 20, ya, SW, SH, zoom=Z * 1.10, rot=0.0, light=(X + 200, ay - 300), radius=2600)
    frame(t5 + 0.4, X + 20, ya, SW, SH, zoom=Z * 1.11, rot=0.2, light=(rcx, ay - 350), radius=2000, strength=0.45)
    frame(t_ex + 0.5, X + 30, ya, SW, SH, zoom=Z * 1.115, rot=0.3, light=(rcx, ay - 450), radius=2000, strength=0.45)
    frame(t13 + 0.4, X + 30, ya + 20, SW, SH, zoom=Z * 1.12, rot=0.2, light=(rcx, rc.row_y(4)), radius=1900, strength=0.45)
    frame(E(72) - 0.25, X + 20, ya + 20, SW, SH, zoom=Z * 1.125, rot=0.1, light=(rcx - 300, rc.row_y(3)), radius=2000, strength=0.45)
    frame(L(73) + 0.6, X - 100, ay + 20, SW, SH, zoom=Z * 1.03, rot=-0.2, light=(X - 950, ay + 420), radius=1900, strength=0.45)
    frame(E(73) - 0.25, X - 120, ay + 20, SW, SH, zoom=Z * 1.05, rot=-0.3, light=(X - 950, ay + 420), radius=1900, strength=0.45)

    # ================================================================ B  the bulk trap: lines 74-76
    bx, by = ctx.st(6, 1)
    t_bulk, t_cheap, t_unit, t_use = W(74, "bulk"), W(75, "cheaper"), W(75, "unit"), W(75, "use")
    t_need, t_deal, t_giant, t_throw, t_not = W(76, "need"), W(76, "deal"), W(76, "giant"), W(76, "throw"), W(76, "not")
    t_sw = E(75) - 0.15                                                         # the station is re-dressed for line 76
    add(Tag("BULK TRAP", X - 1750, by - 800, 150, t_bulk - 0.05, rgb=RED, align="left"))
    px_, pbase = X - 780, by + 600
    pal = add(Boxes(px_, pbase, 20, cols=4, box_w=250, box_h=165, gap=18, t_in=L(74) - 0.55, dur=0.8, rgb=G1, t_out=t_sw, sfx=False))
    film.cue("pop", L(74) - 0.5, 0.4)
    add(Txt("ONE PRODUCT, BY THE PALLET", px_, pal.top_y - 75, 110, L(74) - 0.2, rgb=GREY, track=0.07, t_out=t_sw))
    sx, sy = X + 760, by + 40
    add(Arrow((px_ + pal.width / 2 + 130, sy), (sx - 560, sy), t_cheap - 0.45, dur=0.4, width=18, head=90, rgb=WHITE, t_out=t_sw))
    add(PriceTag(sx, sy, 860, 740, t_cheap - 0.15, big="LOWER", small="PRICE SIGN: ILLUSTRATION", top="PER UNIT", rot=1.5, t_out=t_sw))
    add(Tag("USED", sx + 590, sy - 500, 185, t_use - 0.05, rot=-6, rgb=RED, t_out=t_sw))
    add(PenMark("underline", sx + 590, sy - 240, 430, 24, t_in=t_use + 0.3, dur=0.3, width=14, seed=5, rot=-6, rgb=WHITE, t_out=t_sw))
    frame(L(74) + 0.5, X - 60, by, SW, SH, zoom=Z * 1.02, rot=0.2, light=(px_, by + 100), radius=2300)
    frame(t_cheap + 0.55, X + 110, by, SW, SH, zoom=Z * 1.03, rot=0.0, light=(sx - 100, sy), radius=2200, strength=0.45)
    frame(t_use + 0.4, X + 190, by - 20, SW, SH, zoom=Z * 1.07, rot=-0.2, light=(sx + 100, sy - 250), radius=1800, strength=0.45)
    # line 76: what gets used, and what does not
    t2 = t_sw + 0.3
    assert F.EX_ROLLS == 36
    gx, gy = X - 1180, by + 130
    rolls = add(Rolls(gx, gy, F.EX_ROLLS, 6, t2, r=70, gap=22, dur=0.35, t_use=t_need - 0.25, use_dur=0.7))
    lx_ = gx + rolls.w / 2 + 110
    n36 = add(Num(lx_, by + 60, 420, F.EX_ROLLS, t2 + 0.05, dur=0.01, align="left", sfx=False))
    add(Txt("ROLLS", lx_ + n36.width(res) + 50, by + 60, 170, t2 + 0.15, align="left", track=0.07))
    add(Tag("ALL USED", lx_, by + 150, 130, t_need + 0.25, rot=-2, rgb=WHITE, align="left"))
    add(PenMark("ellipse", lx_ + 300, by + 40, 860, 640, t_in=t_deal - 0.05, dur=0.4, width=15, seed=8, rot=-2, rgb=RED))
    ux, uy, uw, uh = X + 1060, by + 150, 880, 760
    add(Tub(ux, uy, uw, uh, t_giant - 0.2, level=0.86, waste=0.72, t_waste=t_throw - 0.15, dur=0.7))
    add(Txt("ONE HUGE TUB", ux, uy - uh / 2 - 150, 160, t_giant, track=0.07))
    add(PenMark("strike", ux, uy + 110, 1120, 260, t_in=t_not - 0.1, dur=0.35, width=22, seed=3, rot=-18, rgb=RED))
    add(Tag("THROWN AWAY", ux, uy + uh / 2 + 45, 125, t_throw + 0.2, rot=2, rgb=WHITE))
    note("ILLUSTRATION", X + 10, by + 740, t2 + 0.6)
    frame(L(76) + 0.5, X - 130, by, SW, SH, zoom=Z * 1.02, rot=0.1, light=(gx + 100, gy - 100), radius=2200)
    frame(t_deal + 0.3, X - 100, by, SW, SH, zoom=Z * 1.04, rot=0.2, light=(gx + 100, gy - 200), radius=2000, strength=0.45)
    frame(t_giant + 0.6, X + 110, by, SW, SH, zoom=Z * 1.03, rot=0.0, light=(ux - 100, uy - 50), radius=2100, strength=0.45)
    frame(E(76) - 0.2, X + 140, by + 10, SW, SH, zoom=Z * 1.06, rot=-0.2, light=(ux - 100, uy), radius=1900, strength=0.45)

    # ================================================================ C  the upgrade: lines 77-78
    cx, cy = ctx.st(6, 2)
    t_up, t_exec, t_2p, t_65 = W(77, "upgrade"), W(77, "Executive"), W(77, "two percent"), W(77, "sixty-five")
    t_pay, t_3k, t_yr = W(78, "pays"), W(78, "three thousand"), W(78, "year")
    assert F.EXEC_REWARD == 0.02 and F.EXEC_CAP == 1250
    add(Tag("THE UPGRADE", X - 1750, cy - 830, 140, t_up - 0.05, rgb=RED, align="left"))
    ecx, ecy, ecw = X - 1130, cy - 250, 1120
    add(Panel(ecx, ecy, ecw, ecw / 1.586, L(77) - 0.5, rgb=GREY, dash=(46, 34), fill=False, stroke=10, radius=56, t_out=t_exec, sfx=False))
    ecard = add(MemberCard(ecx, ecy, ecw, t_exec - 0.2, rot=-1.5, tier="EXECUTIVE", dark=True))
    note("ILLUSTRATION OF A CARD", ecx - ecw / 2 + 30, ecy + ecard.h / 2 + 88, t_exec + 0.2, align="left")
    rx_ = X + 80
    n2 = add(Num(rx_, cy - 400, 400, F.EXEC_REWARD * 100, t_2p, dur=0.01, suffix="%", align="left", hit=0.3, spin_from=t_exec - 0.1))
    add(Txt("REWARD", rx_ + n2.width(res) + 70, cy - 400, 180, t_2p + 0.2, align="left", track=0.07))
    note(f"MOST PURCHASES  ·  CAPPED AT {usd(F.EXEC_CAP)} A YEAR", rx_, cy - 280, t_2p + 0.45, align="left")
    n65 = add(Num(rx_, cy + 30, 300, extra, t_65, dur=0.01, prefix="+$", rgb=RED, align="left", hit=0.25))
    add(Txt("EXTRA FEE, PER YEAR", rx_ + n65.width(res) + 70, cy + 30, 140, t_65 + 0.2, align="left", track=0.07))
    note(f"{usd(F.EXEC)} − {usd(F.GOLD)}  ·  US FEES SINCE {F.FEE_DATE}", rx_, cy + 130, t_65 + 0.4, align="left")
    # line 78: a year of spending as one bar; its 2 % is the extra fee
    x0, x1 = X - 1700, X + 1700
    yb0, yb1 = cy + 570, cy + 700
    sl = (x1 - x0) * F.EXEC_REWARD                                               # the reward on the bar's scale
    t_bar = t_pay - 0.3
    add(Block(x0, yb0, x1, yb1, L(78) - 0.3, rgb=GREY, dash=(40, 30), width=8, radius=10))
    add(Block(x0, yb0, x1 - sl - 10, yb1, t_bar, dur=t_3k - t_bar, rgb=G2, radius=10, glow=False))
    add(Block(x1 - sl, yb0 - 40, x1, yb1, t_yr - 0.15, dur=0.25, rgb=WHITE, grow="up", radius=5))
    nb = add(Num(x0, cy + 490, 350, F.breakeven, t_3k, dur=0.01, prefix="$", align="left", hit=0.35, spin_from=L(78) + 0.2))
    add(Txt("A YEAR TO BREAK EVEN", x0 + tw(usd(F.breakeven), 350) + 80, cy + 490, 150, t_3k + 0.3, align="left", track=0.06))
    add(Txt(f"{usd(extra)} ÷ {F.EXEC_REWARD * 100:.0f}%", x0 + tw(usd(F.breakeven), 350) + 80, cy + 335, 120, t_3k + 0.45, rgb=GREY, align="left", track=0.06))
    add(Txt("SPENT AT COSTCO", x0 + 50, yb1 - 38, 100, t_bar + 0.5, rgb=PAPER_INK, align="left", track=0.07, shadow=False))
    add(PenMark("ellipse", x1 - sl / 2, (yb0 + yb1) / 2 - 20, 330, 330, t_in=t_yr + 0.2, dur=0.4, width=13, seed=2, rot=3, rgb=RED))
    add(Txt(f"{F.EXEC_REWARD * 100:.0f}% BACK = {usd(extra)}", x1 - 230, yb0 - 60, 135, t_yr + 0.1, align="right", track=0.06))
    add(Tag("EXAMPLE", X + 1280, cy + 255, 120, t_pay, rot=5, rgb=RED, align="left"))
    frame(L(77) + 0.5, X - 130, cy - 40, SW, SH, zoom=Z * 1.02, rot=0.2, light=(ecx, ecy), radius=2300)
    frame(t_2p + 0.4, X + 90, cy - 50, SW, SH, zoom=Z * 1.05, rot=0.0, light=(rx_ + 500, cy - 450), radius=1900, strength=0.45)
    frame(t_65 + 0.4, X + 110, cy - 40, SW, SH, zoom=Z * 1.06, rot=-0.1, light=(rx_ + 500, cy - 60), radius=1900, strength=0.45)
    frame(L(78) + 0.6, X + 20, cy + 20, SW, SH, zoom=Z * 1.0, rot=0.0, light=(X - 500, cy + 400), radius=2500)
    frame(t_3k + 0.5, X - 70, cy + 40, SW, SH, zoom=Z * 1.04, rot=0.2, light=(X - 900, cy + 400), radius=2000, strength=0.45)
    frame(t_yr + 0.5, X + 90, cy + 40, SW, SH, zoom=Z * 1.05, rot=0.1, light=(X + 1200, cy + 480), radius=1900, strength=0.45)
    frame(E(78) - 0.2, X + 100, cy + 40, SW, SH, zoom=Z * 1.06, rot=0.0, light=(X + 1200, cy + 480), radius=1900, strength=0.45)

    # ================================================================ D  two shoppers on one ruler: lines 79-80
    dx, dy = ctx.st(6, 3)
    t_2k, t_40, t_nw = W(79, "two thousand"), W(79, "forty"), W(79, "Not")
    t_6k, t_120, t_55 = W(80, "six thousand"), W(80, "one hundred"), W(80, "fifty-five")
    r0, r1, top_v = X - 1650, X + 1650, 7000.0
    yr = dy - 250                                                                # the rail

    def xt(v):
        return r0 + v / top_v * (r1 - r0)

    xb, xa, xc = xt(F.breakeven), xt(F.EX_SPEND_LOW), xt(F.EX_SPEND_HIGH)
    head("EXECUTIVE UPGRADE  ·  SPENT AT COSTCO IN ONE YEAR", r0 - 50, dy - 770, L(79) - 0.5, align="left", size=110)
    add(Tag("EXAMPLE", X + 820, dy - 870, 120, L(79) - 0.3, rot=3, rgb=RED, align="left", sfx=False))
    add(Rule((r0, yr), (r1 + 60, yr), L(79) - 0.5, dur=0.6, width=14, rgb=GREY))
    for k in range(8):
        add(Rule((xt(k * 1000), yr - 30), (xt(k * 1000), yr + 30), L(79) - 0.45 + 0.04 * k, dur=0.1, width=9, rgb=GREY))
    note("$0", r0, yr + 130, L(79) - 0.3)
    add(Rule((xb, yr + 60), (xb, yr - 300), L(79) - 0.3, dur=0.4, width=10, rgb=WHITE, dash=(36, 26)))
    add(Txt(f"BREAK-EVEN  {usd(F.breakeven)}", xb, yr - 345, 130, L(79) - 0.15, track=0.06))
    by0 = dy + 350                                                               # the floor the little bars stand on
    sc = 2.7                                                                     # px per dollar: reward against fee

    def shopper(xm, spend, back, net, t_s, t_b, t_n, good):
        add(Block(xm - 34, yr - 34, xm + 34, yr + 34, t_s, dur=0.15, rgb=WHITE, radius=34))
        add(Rule((xm, yr - 34), (xm, yr - 110), t_s, dur=0.15, width=9, rgb=WHITE))
        add(Txt(usd(spend), xm, yr - 140, 230, t_s, track=0.03))
        add(Block(xm - 330, by0 - back * sc, xm - 200, by0, t_b - 0.15, dur=0.35, rgb=WHITE, grow="up", radius=8))
        add(Block(xm - 170, by0 - extra * sc, xm - 40, by0, t_s + 0.35, dur=0.35, rgb=RED, grow="up", radius=8))
        add(Rule((xm - 370, by0 + 8), (xm, by0 + 8), t_s + 0.25, dur=0.25, width=8, rgb=GREY))
        add(Txt(f"{usd(back)} BACK", xm + 40, by0 - 190, 150, t_b, align="left", track=0.05))
        add(Txt(f"{usd(extra)} EXTRA FEE", xm + 40, by0 - 30, 118, t_s + 0.45, rgb=RED, align="left", track=0.05))
        sign = "+$" if net > 0 else "−$"
        n = add(Num(xm - 330, by0 + 340, 330 if good else 290, abs(net), t_n, dur=0.01, prefix=sign, rgb=WHITE if good else G2, align="left",
                    hit=0.3 if good else None))
        add(Txt("AHEAD" if good else "BEHIND", xm - 330 + n.width(res) + 60, by0 + 340, 130, t_n + 0.2, rgb=WHITE if good else G2, align="left",
                track=0.07))
        return n

    assert (F.ex_low_back, F.ex_low_net, F.ex_high_back, F.ex_high_net) == (40, -25, 120, 55)
    shopper(xa, F.EX_SPEND_LOW, F.ex_low_back, F.ex_low_net, t_2k, t_40, t_nw, False)
    nh = shopper(xc, F.EX_SPEND_HIGH, F.ex_high_back, F.ex_high_net, t_6k, t_120, t_55, True)
    add(PenMark("ellipse", xc - 330 + nh.width(res) / 2, by0 + 230, nh.width(res) + 230, 400, t_in=t_55 + 0.3, dur=0.45, width=15, seed=7, rot=-2, rgb=RED))
    frame(L(79) + 0.5, X - 180, dy, SW, SH, zoom=Z * 1.02, rot=-0.2, light=(xa, dy - 250), radius=2200)
    frame(t_40 + 0.45, X - 250, dy + 20, SW, SH, zoom=Z * 1.06, rot=-0.3, light=(xa, dy + 200), radius=1800, strength=0.45)
    frame(E(79) - 0.25, X - 250, dy + 30, SW, SH, zoom=Z * 1.07, rot=-0.2, light=(xa, dy + 450), radius=1800, strength=0.45)
    frame(t_6k + 0.6, X + 200, dy, SW, SH, zoom=Z * 1.02, rot=0.1, light=(xc, dy - 250), radius=2200)
    frame(t_120 + 0.5, X + 260, dy + 20, SW, SH, zoom=Z * 1.06, rot=0.3, light=(xc, dy + 200), radius=1800, strength=0.45)
    frame(E(80) - 0.15, X + 270, dy + 30, SW, SH, zoom=Z * 1.07, rot=0.2, light=(xc, dy + 500), radius=1800, strength=0.45)

    # ================================================================ E  the lesson: line 81
    ex, ey = ctx.st(6, 4)
    t_les, t_best, t_prof, t_sell = W(81, "lesson"), W(81, "best"), W(81, "profit"), W(81, "sell")
    add(Tag("THE LESSON", X - 1750, ey - 800, 150, t_les - 0.05, rgb=RED, align="left"))
    pl, pt, pr, pb = X - 1560, ey - 400, X + 160, ey + 420                       # the product: one big carton
    slw = 42
    add(Block(pl, pt, pr - slw - 8, pb, L(81) - 0.5, dur=0.6, rgb=G2, radius=18, glow=False))
    add(Block((pl + pr) / 2 - 70, pt, (pl + pr) / 2 + 70, pb, L(81) - 0.3, dur=0.4, rgb=G3, grow="down", radius=0, glow=False, alpha=0.6))
    add(Txt("THE PRODUCT", pl + 90, pb - 90, 190, t_best - 0.1, rgb=PAPER_INK, align="left", track=0.06, shadow=False))
    add(Block(pr - slw, pt, pr, pb, t_prof - 0.2, dur=0.3, rgb=WHITE, grow="up", radius=4))
    add(PenMark("ellipse", pr - slw / 2, ey + 10, 300, 1010, t_in=t_prof + 0.15, dur=0.45, width=14, seed=9, rot=1, rgb=RED))
    add(Txt("PROFIT", pr + 250, ey - 430, 200, t_prof, align="left", track=0.07))
    add(Txt("A SLIVER", pr + 250, ey - 280, 125, t_prof + 0.25, rgb=GREY, align="left", track=0.07))
    qx, qy, qw = X + 1160, ey + 250, 900
    add(Panel(qx, qy, qw, qw / 1.586, t_sell - 0.5, rgb=GREY, dash=(46, 34), fill=False, stroke=10, radius=50, sfx=False))
    add(Txt("?", qx, qy + 150, 430, t_sell - 0.4, rgb=GREY))
    add(Arrow((pr + 230, qy), (qx - qw / 2 - 70, qy), t_sell - 0.15, dur=0.35, width=18, head=90, rgb=WHITE))
    note("ILLUSTRATION  ·  NOT TO SCALE", (pl + pr) / 2, pb + 130, t_best + 0.3)
    frame(L(81) + 0.5, X - 120, ey, SW, SH, zoom=Z * 1.02, rot=0.2, light=((pl + pr) / 2, ey), radius=2300)
    frame(t_prof + 0.5, X + 60, ey, SW, SH, zoom=Z * 1.05, rot=0.0, light=(pr + 150, ey - 150), radius=1900, strength=0.45)
    frame(E(81) - 0.25, X + 120, ey + 10, SW, SH, zoom=Z * 1.06, rot=-0.2, light=(qx - 300, qy - 100), radius=2000, strength=0.45)

    # ================================================================ F  the checkout: lines 82-83  (right third of the frame: end screen)
    fx, fy = ctx.st(6, 5)
    t_rel, t_am, t_gym, t_soft = W(82, "relationship"), W(82, "Amazon"), W(82, "gyms"), W(82, "software")
    t_low, t_ask, t_selg, t_acc = W(83, "low"), W(83, "ask"), W(83, "selling"), W(83, "access")
    FX = X + 330                                                                 # frame centre: the block fills the LEFT two thirds
    mw = 820
    cb = fy - 150                                                                # the cards' bottom edge
    mcx, mcy = X - 1240, cb - mw / 1.586 / 2
    add(Panel(mcx, mcy, mw, mw / 1.586, L(82) - 0.6, rgb=GREY, dash=(46, 34), fill=False, stroke=10, radius=50, t_out=t_rel - 0.1, sfx=False))
    add(Txt("?", mcx, mcy + 140, 400, L(82) - 0.6, rgb=GREY, t_out=t_rel - 0.25))
    add(MemberCard(mcx, mcy, mw, t_rel - 0.15, rot=-2.5))
    add(Txt("WAREHOUSE CLUB", mcx, cb + 130, 108, t_rel + 0.2, rgb=RED, track=0.07))
    pw_ = 540
    for k, (lab, tt, rr, bd) in enumerate((("DELIVERY CLUB", t_am, 2.0, G2), ("GYM", t_gym, -2.0, G3), ("SOFTWARE", t_soft, 2.5, G2))):
        px = X - 470 + k * 580
        add(MemberCard(px, cb - pw_ / 1.586 / 2, pw_, tt - 0.1, rot=rr, tier="", band=bd))
        add(Txt(lab, px, cb + 130, 108, tt + 0.15, track=0.07))
    note("ILLUSTRATION  ·  NO REAL CARDS OR COMPANIES", X - 1640, cb + 245, t_am + 0.5, align="left")
    # line 83: what is really for sale
    lx, ly = X - 1330, fy + 490
    add(PriceTag(lx, ly, 580, 480, t_low - 0.25, big="?", small="ILLUSTRATION", top="LOW PRICE", rot=-3))
    add(Arrow((lx + 390, ly), (lx + 700, ly), t_ask - 0.1, dur=0.35, width=20, head=100, rgb=WHITE))
    wx_ = X - 540
    add(Panel(wx_ + 640, ly, 1360, 470, t_ask + 0.1, rgb=GREY, dash=(46, 34), fill=False, stroke=10, radius=40, t_out=t_acc - 0.15, sfx=False))
    add(Txt("?", wx_ + 640, ly + 140, 400, t_selg - 0.2, rgb=GREY, t_out=t_acc - 0.25))
    acc = add(Txt("ACCESS", wx_, ly + 160, 450, t_acc - 0.05, align="left", track=0.06))
    aw = acc.width(res)
    add(PenMark("underline", wx_ + aw / 2, ly + 230, aw + 40, 30, t_in=t_acc + 0.3, dur=0.4, width=20, seed=4, rgb=RED))
    film.cue("impact", t_acc - 0.05, 0.35)
    yc = fy - 300                                                                # line 82 is framed closer, on the cards (before the end screen starts)
    frame(L(82) + 0.55, X - 260, yc, SW, SH, zoom=Z * 1.2, rot=0.2, light=(mcx, mcy), radius=2000)
    frame(t_am + 0.5, X - 200, yc, SW, SH, zoom=Z * 1.21, rot=0.1, light=(X - 470, cb - 150), radius=1900, strength=0.45)
    frame(t_gym + 0.4, X - 160, yc, SW, SH, zoom=Z * 1.22, rot=0.0, light=(X + 110, cb - 150), radius=1900, strength=0.45)
    frame(t_soft + 0.5, X - 130, yc, SW, SH, zoom=Z * 1.23, rot=-0.1, light=(X + 690, cb - 150), radius=1900, strength=0.45)
    frame(L(83) + 0.65, FX - 20, fy + 20, SW, SH, zoom=Z * 1.0, rot=-0.1, light=(lx, ly), radius=2100, strength=0.45)
    frame(t_selg + 0.4, FX, fy + 20, SW, SH, zoom=Z * 1.01, rot=-0.1, light=(X - 300, ly), radius=2100, strength=0.45)
    frame(t_acc + 0.45, FX + 10, fy + 25, SW, SH, zoom=Z * 1.02, rot=0.0, light=(X + 50, ly), radius=2000, strength=0.45)
    frame(E(83) + 0.1, FX + 20, fy + 25, SW, SH, zoom=Z * 1.03, rot=0.1, light=(X + 50, ly - 100), radius=2200, strength=0.42)
