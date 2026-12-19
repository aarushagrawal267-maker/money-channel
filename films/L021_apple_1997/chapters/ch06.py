"""Chapter 6  WHAT IT BOUGHT  (lines 59-72).  Entry 6 of the ledger (y = 15000), the last band; read LEFT -> RIGHT.

Stations (ctx.st(6, k), k = 0..5, left to right):
    A k=0  lines 59-60  what the NeXT software became: a strip of eleven year squares, 1997 -> 2007 (one square = one year),
                        the NeXT card (from chapter 5's last station) over 1997; on "base" a black arrow to Mac OS X (2001),
                        the squares 1997-2001 ink on "two thousand one", the iPod card under 2001 on "iPod"; line 60: the
                        squares to 2007 ink on "seven", the iPhone card over 2007 and P08 (Jobs presenting the iPhone, A
                        LATER PHOTO) on "iPhone"; on "built" a black arrow Mac OS X -> iPhone
    B k=1  lines 61-62  THE LOOP in ink (a dashed circle first, each leg drawn on its word, counter-clockwise): FOCUS ->
                        BETTER PRODUCTS -> PROFIT + CASH -> BIGGER BETS -> back to FOCUS; on "music player" the iPod card,
                        on "phone" P10 (an iPhone 5, a later model) hang off BIGGER BETS
    C k=2  lines 63-65  line 63 a closer shot of the left half: APPLE TODAY, one bar = all net sales of fiscal 2026 on one
                        scale ($478.8B), its iPhone part inks black ("$???.?B" until "two hundred": $254.1B), 53% on "half";
                        line 64 pulls back: a red pencil box round it and HINDSIGHT; NOT GUARANTEED (red); fiscal 1998's whole
                        net sales on the SAME scale, a sliver: $5.94B, STILL SHRINKING; nine year squares 1998 -> 2006 ink
                        on "nearly a decade" with the iPhone in 2007 at their end; line 65: A CHANCE (black, double-ruled like
                        a ledger total) and A RESULT, struck through in red
    D k=3  lines 66-68  LESSON 1 FOCUS (left half, a closer shot): Apple's ≈ 15 products -> 4 lines, and a hand list EACH
                        MONTH (an illustration) whose rows write on on "List everything", three struck in red on "cut";
                        LESSON 2 RUNWAY (right half, the station pulls back): CASH ÷ MONTHLY COSTS; line 68: a $9,000 SAVED
                        bar, a bracket of $3,000 A MONTH, then the bar ruled at every $3,000 and three month squares:
                        = 3 MONTHS (ILLUSTRATION); the same device as chapter 1's three DAY blocks
    E k=4  lines 69-70  LESSON 3 COMPLEXITY TIES UP CASH: the inventory bar again (chapter 5's scale, 4.4 px per $1M):
                        $437M shrinks to $78M on "fell", the dashed ghost of what went is labelled −82% on "eighty"; FEWER
                        PRODUCTS (the small grid) on "fewer products"; line 70: FOR YOU: plain cards, accounts and
                        subscriptions (an illustration) pop in on their words, five struck in red on "fewer": FEWER FEES,
                        FEWER SURPRISES
    F k=5  lines 71-72  THE TEAM: Gil Amelio and Steve Jobs on line 71 (two wide cards), Ive, Rubinstein, Tevanian, Anderson,
                        Cook on line 72 (five cards, each on its name); on "work" a black double rule under the team (a ledger
                        total) and a red pencil arrow runs from it out to the money column; THE CAMERA FOLLOWS IT INTO THE
                        MONEY COLUMN, where 132,175 FISCAL 2026 is inked as it lands (scene.py inks entry 6 at W(72, "work")),
                        so the film's last bottom line is written on screen; the finale's pull-back starts from there.
Every number comes from ctx.F (facts.py) and lands at once. The money-column shot at the end (x > 25300) is this
chapter's last camera key, E(72) + 0.1; it frames the column with the sheet's right edge at 55.5 % of the frame, so the
right 40 % (the end screen's area) is plain desk from then on (finale.py keeps it so).
"""
import kit
from kit import Tag, Txt
from engine import PenMark, Print

import math

from items import (INK, MUTE, PAPER, PENCIL, RED, Arc, Arrow, Block, Bracket, DayCells, Dot, Grid2x2, LabelCard, ListSlip,
                   LoopArrow, NameCard, PlainCards, Rule)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, cam, frame, head, note, Land = ctx.add, ctx.cam, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    M = lambda v: f"${abs(v) / 1e6:,.0f}M"                                              # noqa: E731
    B = lambda v: f"${v / 1e9:.1f}B"                                                    # noqa: E731
    slot = lambda x, y, w, h, t, t_out=None: add(Block(x - w / 2, y - h / 2, x + w / 2, y + h / 2, t, rgb=PENCIL,  # noqa: E731
                                                       dash=(30, 24), width=7, radius=8, z=5, t_out=t_out))
    D = lambda d: f"{d.strftime('%b').upper()} {d.day}, {d.year}"                      # noqa: E731
    assert D(F.IPOD_DATE) == "OCT 23, 2001" and D(F.IPHONE_DATE) == "JAN 9, 2007"

    # ================================================================ A  NeXT -> Mac OS X -> iPhone: lines 59-60
    ax, ay = ctx.st(6, 0)
    t_bec, t_mac, t_01, t_ipod = W(59, "became"), W(59, "Mac"), W(59, "thousand one"), W(59, "iPod")
    t_07, t_iph, t_blt = W(60, "seven"), W(60, "iPhone"), W(60, "built")
    y0, n_yrs = 1997, F.IPHONE_DATE.year - 1997 + 1                  # eleven squares, 1997 ... 2007
    pitch, cell = 300, 190
    sx0 = ax - 1500 - cell / 2                                       # square k is centred on ax - 1500 + 300 k
    yx = lambda yr: ax - 1500 + pitch * (yr - y0)                    # noqa: E731
    sq_y = ay + 20
    cy_ = ay - 400                                                   # the cards' row (software: NeXT -> OS X -> iPhone)
    add(DayCells(sx0, sq_y, n_yrs, n_yrs, cell, L(59) + 0.1, gap=pitch - cell, appear=0.5, state="dash", steps=[
        dict(t=t_01 - 0.45, a=0, b=F.OSX_YEAR - y0 + 1, state="ink", dur=0.5),
        dict(t=t_07 - 0.45, a=F.OSX_YEAR - y0 + 1, b=n_yrs, state="ink", dur=0.5)]))
    for yr, t_ in ((1997, L(59) + 0.3), (F.OSX_YEAR, t_01), (F.IPHONE_DATE.year, t_07)):
        add(Txt(str(yr), yx(yr), sq_y - 40, 110, t_ - 0.05, rgb=INK if yr != 1997 else MUTE, track=0.05))
    note("ONE SQUARE = ONE YEAR", sx0, sq_y + cell + 110, L(59) + 0.5, align="left")
    nxt = add(NameCard(ax - 1420, cy_, 760, 520, L(59) - 0.6, kicker="BOUGHT FEB 1997", name="NeXT", name_size=160,
                       lines=[("ITS SOFTWARE: NEXTSTEP", L(59) - 0.6)], line_size=92, rot=-0.8, bar=INK))
    slot(yx(F.OSX_YEAR), cy_, 760, 520, L(59) + 0.15, t_out=t_mac - 0.25)
    slot(ax + 1420, cy_, 760, 520, L(59) + 0.2, t_out=t_iph - 0.25)
    osx = add(NameCard(yx(F.OSX_YEAR), cy_, 760, 520, t_mac - 0.15, kicker=f"RELEASED {F.OSX_YEAR}", name="Mac OS X", t_name=t_mac,
                       name_size=160, lines=[("ITS BASE: NEXTSTEP", t_mac + 0.35)], line_size=92, rot=0.6, bar=INK))
    iph = add(NameCard(ax + 1420, cy_, 760, 520, t_iph - 0.15, kicker="INTRODUCED " + D(F.IPHONE_DATE), name="iPhone", t_name=t_iph,
                       name_size=160, lines=[("ITS SOFTWARE: FROM MAC OS X", t_blt + 0.05)], line_size=88, rot=-0.6, bar=INK))
    for c_ in (nxt, osx, iph):
        assert c_.spare(res) >= 0.06, c_.spare(res)
    add(Arrow((ax - 1020, cy_), (yx(F.OSX_YEAR) - 400, cy_), t_bec, dur=0.4, width=14, head=60, rgb=INK))
    add(Arrow((yx(F.OSX_YEAR) + 400, cy_), (ax + 1020, cy_), t_blt - 0.1, dur=0.55, width=14, head=60, rgb=INK))
    # under the strip: the iPod (2001, a product, not the software line) and P08 at 2007
    pod_y = ay + 470
    slot(yx(F.OSX_YEAR), pod_y, 620, 330, L(59) + 0.25, t_out=t_ipod - 0.2)
    add(LabelCard(yx(F.OSX_YEAR), pod_y, 620, 330, t_ipod - 0.1, "iPod", size=170, sub=D(F.IPOD_DATE), t_sub=t_ipod + 0.15, rot=0.7))
    add(Rule((yx(F.OSX_YEAR), sq_y + cell + 15), (yx(F.OSX_YEAR), pod_y - 175), t_ipod, dur=0.25, width=7, rgb=PENCIL, dash=(18, 14)))
    p8x = ax + 1300
    ph8 = add(Print("P08", p8x, ay + 470, 640, rot=1.0, t_in=t_iph - 0.05, pin=False, border=0.025))
    _, p8h = ph8.size_from(doc.meta)
    note("STEVE JOBS PRESENTING THE IPHONE  ·  A LATER PHOTO", p8x, ay + 470 + p8h / 2 + 100, t_iph + 0.2, max_w=900)
    note("MAC OS X: APPLE 10-K405, FISCAL 2001", ax - 1750, ay + 450, L(59) + 0.6, align="left", max_w=1100)
    note("IPOD, IPHONE: APPLE PRESS RELEASES", ax - 1750, ay + 560, L(59) + 0.7, align="left", max_w=1100)
    note("THE SOFTWARE LINE: COMPUTER HISTORY MUSEUM", ax - 1750, ay + 670, L(59) + 0.8, align="left", max_w=1100)
    frame(L(59) + 0.45, ax - 90, ay - 10, SW, SH, zoom=Z, rot=0.2, strength=0.2, light=(ax - 1400, cy_), radius=2600)
    frame(t_mac + 0.3, ax - 80, ay - 5, SW, SH, zoom=Z * 1.01, rot=0.1, strength=0.2, light=(yx(F.OSX_YEAR), cy_), radius=2500)
    frame(t_ipod + 0.2, ax - 60, ay, SW, SH, zoom=Z * 1.02, rot=0.0, strength=0.2, light=(yx(F.OSX_YEAR), ay + 200), radius=2500)
    frame(L(60) + 0.4, ax - 40, ay, SW, SH, zoom=Z * 1.025, rot=-0.1, strength=0.2, light=(ax + 900, ay), radius=2500)
    frame(t_iph + 0.3, ax - 20, ay + 5, SW, SH, zoom=Z * 1.035, rot=-0.2, strength=0.2, light=(ax + 1300, ay), radius=2400)
    frame(E(60) - 0.2, ax - 10, ay + 10, SW, SH, zoom=Z * 1.045, rot=-0.25, strength=0.2, light=(ax + 900, cy_ + 100), radius=2600)

    # ================================================================ B  the loop: lines 61-62
    bx, by = ctx.st(6, 1)
    t_ntc, t_foc, t_bp1, t_bp2, t_brt, t_prf = (W(61, "Notice"), W(61, "Focus"), W(61, "better"), W(61, "better", 1),
                                                W(61, "brought"), W(61, "profit"))
    t_paid, t_big, t_bets, t_mus, t_phn = W(62, "paid"), W(62, "bigger"), W(62, "bets"), W(62, "music"), W(62, "phone")
    lx_, ly_, lr = bx - 470, by - 40, 450                            # the loop: centre and radius
    head("THE LOOP", bx - 1750, by - 650, L(61) - 0.4, align="left", size=110)
    add(Arc(lx_, ly_, lr, -90, 360, L(61) - 0.35, dur=0.01, width=8, rgb=PENCIL, dash=(30, 24), z=8))   # the dashed skeleton
    gap = 13                                                         # degrees left open at each node
    legs = [(-90, t_foc + 0.15), (180, t_brt - 0.1), (90, t_paid - 0.1), (0, t_bets + 0.1)]   # start angle, time
    for a0, t_ in legs:
        add(LoopArrow(lx_, ly_, lr, a0 - gap, -(90 - 2 * gap), t_, dur=0.55, width=18, head=75, rgb=INK, sfx=(a0 != 0)))
    nodes = [(-90, t_foc - 0.05), (180, t_bp1 - 0.05), (90, t_prf - 0.05), (0, t_big - 0.05)]
    for a0, t_ in nodes:
        add(Dot(lx_ + lr * math.cos(math.radians(a0)), ly_ + lr * math.sin(math.radians(a0)), 30, t_))
    add(Txt("FOCUS", lx_, ly_ - lr - 85, 160, t_foc - 0.05, track=0.06))
    add(Txt("BETTER", lx_ - lr - 85, ly_ - 15, 125, t_bp1 - 0.05, align="right"))
    add(Txt("PRODUCTS", lx_ - lr - 85, ly_ + 120, 125, t_bp1 + 0.05, align="right"))
    add(Txt("PROFIT + CASH", lx_, ly_ + lr + 185, 145, t_prf - 0.05, track=0.05))
    add(Txt("BIGGER", lx_ + lr + 85, ly_ - 15, 145, t_big - 0.05, align="left"))
    add(Txt("BETS", lx_ + lr + 85, ly_ + 135, 145, t_bets - 0.05, align="left"))
    # what the bigger bets were: the iPod, and later the phone
    cx1 = bx + 1250
    slot(cx1, by - 330, 760, 400, L(62) - 0.3, t_out=t_mus - 0.2)
    slot(cx1, by + 300, 760, 560, L(62) - 0.25, t_out=t_phn - 0.2)
    add(LabelCard(cx1, by - 330, 760, 400, t_mus - 0.1, "iPod", size=190, sub="OCT 2001", t_sub=t_mus + 0.2, rot=-0.8))
    add(Arrow((lx_ + lr + 500, ly_ - 60), (cx1 - 420, by - 300), t_mus - 0.05, dur=0.3, width=12, head=50, rgb=INK))
    p10 = add(Print("P10", cx1, by + 280, 700, rot=1.0, t_in=t_phn - 0.1, pin=False, border=0.025))
    _, p10h = p10.size_from(doc.meta)
    add(Arrow((lx_ + lr + 500, ly_ + 120), (cx1 - 400, by + 230), t_phn - 0.05, dur=0.3, width=12, head=50, rgb=INK))
    note("AN IPHONE 5  ·  A LATER MODEL", cx1, by + 280 + p10h / 2 + 100, t_phn + 0.15, max_w=760)
    frame(L(61) + 0.45, bx - 120, by, SW, SH, zoom=Z, rot=-0.2, strength=0.2, light=(lx_, ly_), radius=2400)
    frame(t_brt + 0.2, bx - 100, by, SW, SH, zoom=Z * 1.015, rot=-0.1, strength=0.2, light=(lx_, ly_ + 150), radius=2400)
    frame(L(62) + 0.4, bx - 70, by + 5, SW, SH, zoom=Z * 1.025, rot=0.0, strength=0.2, light=(lx_ + 400, ly_ + 100), radius=2500)
    frame(t_phn + 0.25, bx - 50, by + 10, SW, SH, zoom=Z * 1.035, rot=0.1, strength=0.2, light=(cx1, by), radius=2500)
    frame(E(62) - 0.2, bx - 40, by + 10, SW, SH, zoom=Z * 1.04, rot=0.15, strength=0.2, light=(cx1 - 300, by), radius=2600)

    # ================================================================ C  today; hindsight; a chance: lines 63-65
    cx, cy = ctx.st(6, 2)
    t_tod, t_iph3, t_254, t_half, t_rev = W(63, "Today"), W(63, "iPhone"), W(63, "two hundred"), W(63, "half"), W(63, "revenue")
    t_hnd, t_gnt, t_sal, t_shr, t_iph4, t_dec = (W(64, "hindsight"), W(64, "guaranteed"), W(64, "Sales"), W(64, "shrinking"),
                                                 W(64, "iPhone"), W(64, "nearly"))
    t_chc, t_res = W(65, "chance"), W(65, "result")
    X0, X1 = cx - 1700, cx - 200
    k26 = (X1 - X0) / F.FY26["sales"]                                # one scale: px per $ (2026 and 1998 alike)
    r0, r1 = cy - 330, cy - 110
    xi = X0 + F.FY26["iphone"] * k26
    head("APPLE TODAY  ·  FISCAL 2026", cx - 1750, cy - 650, L(63) - 0.4, align="left", size=100)
    add(Block(X0, r0, X1, r1, L(63) - 0.35, rgb=PENCIL, dash=(34, 26), width=8, radius=6, z=5))
    add(Block(X0, r0, xi, r1, t_iph3 - 0.1, dur=0.5, rgb=INK, radius=6, sfx=True))
    add(Txt("IPHONE", X0 + 40, r1 - 70, 110, t_iph3 + 0.2, rgb=PAPER, align="left", track=0.08, z=72))
    add(Land(X0, r0 - 50, 170, F.FY26["iphone"], t_254, fmt=B, align="left", spin_from=L(63) - 0.3, hit=0.25))
    add(Land(xi - 40, r1 - 62, 130, F.iphone_share * 100, t_half, fmt=lambda v: f"{v:.0f}%", rgb=PAPER, align="right", z=72))
    add(Block(xi + 8, r0, X1, r1, t_rev - 0.35, dur=0.5, rgb=PENCIL, radius=6, alpha=0.35))
    add(Land(X1, r0 - 50, 130, F.FY26["sales"], t_rev - 0.05, fmt=B, align="right"))
    add(Txt("ALL OF APPLE  ·  " + F.FY26_LABEL, X1, r1 + 105, 88, t_rev + 0.1, rgb=MUTE, align="right", track=0.06, max_w=1450))
    # line 64: hindsight: the red pencil box round today, and fiscal 1998 on the same scale
    add(Block(cx - 1760, cy - 560, cx - 130, cy + 40, t_hnd + 0.05, rgb=RED, dash=(40, 28), width=14, radius=8))
    add(Tag("HINDSIGHT", cx - 130, cy - 645, 100, t_hnd - 0.05, rgb=RED, align="right"))
    s98 = max(14.0, F.SALES[1998] * k26)                             # 18.6 px: a sliver on the 2026 scale
    q0, q1 = cy + 90, cy + 200
    add(Block(X0, q0, X0 + s98, q1, t_sal - 0.1, dur=0.3, rgb=INK, radius=3))
    add(Txt("NET SALES, FISCAL 1998:", X0 + 70, q1 - 15, 95, t_sal, rgb=MUTE, align="left", track=0.06))
    add(Land(X0 + 1110, q1 - 12, 140, F.SALES[1998], t_sal + 0.1, fmt=lambda v: f"${v / 1e9:.2f}B", align="left"))
    add(Tag("STILL SHRINKING", X0, q1 + 70, 95, t_shr - 0.05, rgb=RED, align="left"))
    note("ONE SCALE: THE SLIVER IS ALL OF APPLE'S FISCAL 1998 SALES", cx - 1750, cy + 520, t_sal + 0.3, align="left", max_w=1600)
    note(F.SRC_K26 + "  ·  " + F.SRC_K98 + "  ·  " + F.NOT_INFLATION, cx - 1750, cy + 630, t_sal + 0.4, align="left", max_w=1600)
    # right half: not guaranteed; the iPhone still nine years away; a chance, not a result
    rx = cx + 170
    add(Txt("NOT GUARANTEED", rx, cy - 420, 190, t_gnt - 0.05, rgb=RED, align="left", track=0.05))
    n9 = F.IPHONE_DATE.year - 1998
    dcell, dgap = 118, 28
    dc = add(DayCells(rx, cy - 230, n9, n9, dcell, t_sal + 0.2, gap=dgap, appear=0.4, state="dash", steps=[
        dict(t=t_dec - 0.1, a=0, b=n9, state="ink", dur=0.55)]))
    xe = rx + n9 * (dcell + dgap)                                     # the tenth place: 2007, the iPhone
    add(Block(xe, cy - 230, xe + dcell, cy - 230 + dcell, t_iph4 - 0.1, rgb=RED, dash=(22, 14), width=10, radius=4))
    add(Txt("1998", rx, cy - 230 + dcell + 120, 105, t_sal + 0.3, rgb=MUTE, align="left", track=0.05))
    add(Txt(f"{F.IPHONE_DATE.year}: IPHONE", xe + dcell, cy - 230 + dcell + 120, 105, t_iph4, rgb=RED, align="right", track=0.05))
    add(Land(rx + (n9 * (dcell + dgap) - dgap) / 2, cy - 230 + dcell + 120, 105, n9, t_dec + 0.4,
             fmt=lambda v: f"{v:.0f} YEARS", track=0.05))
    note("ONE SQUARE = ONE YEAR", rx, cy + 150, t_dec + 0.5, align="left")
    add(Txt("A CHANCE", rx, cy + 500, 210, t_chc - 0.05, align="left", track=0.04))
    wch = kit.text_width(res, "A CHANCE", 210, "cond", 0.04)
    add(Rule((rx, cy + 545), (rx + wch, cy + 545), t_chc + 0.35, dur=0.35, width=12, rgb=INK))
    add(Rule((rx, cy + 580), (rx + wch, cy + 580), t_chc + 0.45, dur=0.35, width=12, rgb=INK))
    rx2 = rx + wch + 230
    add(Txt("A RESULT", rx2, cy + 500, 210, t_res - 0.05, rgb=MUTE, align="left", track=0.04))
    wrs = kit.text_width(res, "A RESULT", 210, "cond", 0.04)
    add(PenMark("strike", rx2 + wrs / 2, cy + 430, wrs + 80, 60, t_in=t_res + 0.2, dur=0.25, width=20, seed=65, rot=-4, rgb=RED))
    # line 63: a closer shot of the left half (the right half is still bare); line 64 pulls back to the whole station
    frame(L(63) + 0.45, cx - 930, cy - 150, 2000, 1100, zoom=1.06, rot=-0.2, strength=0.2, light=(cx - 950, cy - 250), radius=2100)
    frame(t_254 + 0.3, cx - 925, cy - 150, 2000, 1100, zoom=1.07, rot=-0.1, strength=0.2, light=(cx - 1100, cy - 250), radius=2100)
    frame(t_half + 0.2, cx - 920, cy - 148, 2000, 1100, zoom=1.075, rot=0.0, strength=0.2, light=(cx - 700, cy - 220), radius=2200)
    frame(E(63) - 0.15, cx - 915, cy - 146, 2000, 1100, zoom=1.08, rot=0.05, strength=0.2, light=(cx - 950, cy - 220), radius=2200)
    frame(L(64) + 0.4, cx - 40, cy, SW, SH, zoom=Z, rot=0.1, strength=0.2, light=(cx - 900, cy - 250), radius=2600)
    frame(t_shr + 0.2, cx - 30, cy + 5, SW, SH, zoom=Z * 1.015, rot=0.0, strength=0.2, light=(cx - 600, cy + 100), radius=2600)
    frame(t_dec + 0.4, cx - 20, cy + 10, SW, SH, zoom=Z * 1.025, rot=-0.1, strength=0.2, light=(cx + 900, cy - 150), radius=2500)
    frame(t_chc + 0.3, cx - 10, cy + 15, SW, SH, zoom=Z * 1.035, rot=-0.15, strength=0.2, light=(cx + 900, cy + 400), radius=2500)
    frame(E(65) - 0.2, cx + 0, cy + 20, SW, SH, zoom=Z * 1.045, rot=-0.2, strength=0.2, light=(cx + 900, cy + 400), radius=2500)

    # ================================================================ D  lesson 1 focus; lesson 2 runway: lines 66-68
    dx, dy = ctx.st(6, 3)
    t_l1, t_foc6, t_lst, t_cut = W(66, "Lesson"), W(66, "focus"), W(66, "List"), W(66, "cut")
    t_l2, t_rwy, t_csh, t_div = W(67, "Lesson"), W(67, "runway"), W(67, "cash"), W(67, "divided")
    t_9k, t_3k, t_mon, t_3m = W(68, "nine"), W(68, "three"), W(68, "month"), W(68, "three months")
    add(Tag("LESSON 1", dx - 1750, dy - 700, 105, t_l1 - 0.05, rgb=RED, align="left"))
    add(Txt("FOCUS", dx - 1750, dy - 360, 240, t_foc6 - 0.05, align="left", track=0.05))
    add(Txt("APPLE, 1997–1999:", dx - 1750, dy - 190, 95, t_foc6 + 0.3, rgb=MUTE, align="left", track=0.08))
    add(Txt(f"≈ {F.PRODUCTS_BEFORE} PRODUCTS", dx - 1750, dy - 45, 130, t_foc6 + 0.4, align="left"))
    add(Arrow((dx - 1640, dy + 10), (dx - 1640, dy + 170), t_foc6 + 0.6, dur=0.3, width=14, head=55, rgb=INK))
    add(Grid2x2(dx - 1750, dy + 220, 110, 75, t_foc6 + 0.7, t_foc6 + 0.75, dur=0.4, width=9, size=50, sfx=False))
    add(Txt(f"{F.LINES_1999} LINES", dx - 1490, dy + 335, 130, t_foc6 + 0.85, align="left"))
    note(F.SRC_K98, dx - 1750, dy + 470, t_foc6 + 0.9, align="left", max_w=760)
    note(F.SRC_K99, dx - 1750, dy + 575, t_foc6 + 0.95, align="left", max_w=760)
    rows = [("RENT", t_lst + 0.05), ("GROCERIES", t_lst + 0.2), ("PHONE PLAN", t_lst + 0.35), ("STREAMING SERVICE 1", t_lst + 0.5),
            ("STREAMING SERVICE 2", t_lst + 0.65, t_cut + 0.05), ("GYM, NEVER USED", t_lst + 0.8, t_cut + 0.25),
            ("FREE TRIAL, FORGOTTEN", t_lst + 0.95, t_cut + 0.45)]
    sl = add(ListSlip(dx - 560, dy - 20, 820, 1250, t_lst - 0.25, title="EACH MONTH", rows=rows, size=86, rot=0.7,
                      note="A LIST: AN ILLUSTRATION"))
    assert sl.bottom() >= 0.08, sl.bottom()
    slot(dx - 560, dy - 20, 820, 1250, L(66) - 0.3, t_out=t_lst - 0.3)
    # lesson 2 (appears with its line: the line-66 shot covers only the left half)
    rx_ = dx + 150
    add(Tag("LESSON 2", rx_, dy - 700, 105, t_l2 - 0.05, rgb=RED, align="left"))
    add(Txt("RUNWAY", rx_, dy - 400, 240, t_rwy - 0.05, align="left", track=0.05))
    add(Txt("= CASH ÷ MONTHLY COSTS", rx_ + 10, dy - 250, 120, t_csh - 0.05, align="left", type_on=1.0))
    R0, R1 = rx_, rx_ + 1500                                          # $9,000 = 1500 px (one scale for the example)
    kr = (R1 - R0) / F.RUNWAY_CASH
    b0, b1 = dy - 20, dy + 160
    add(Block(R0, b0, R1, b1, t_div - 0.1, rgb=PENCIL, dash=(34, 26), width=8, radius=6, z=5))   # waits from "divided"
    add(Block(R0, b0, R1, b1, t_9k - 0.15, dur=0.55, rgb=INK, radius=6, sfx=True))
    add(Land(R0, b0 - 50, 160, F.RUNWAY_CASH, t_9k, fmt=lambda v: f"${v:,.0f}", align="left", spin_from=t_div))
    add(Txt("SAVED", R0 + kit.text_width(res, "$9,000", 160, "cond", 0.04) + 40, b0 - 50, 110, t_9k + 0.6, rgb=MUTE, align="left",
            track=0.08))
    w3 = F.RUNWAY_BURN * kr
    add(Bracket(R0, R0 + w3, b1 + 45, t_3k - 0.1, tick=40, width=10, rgb=RED))
    add(Land(R0, b1 + 190, 130, F.RUNWAY_BURN, t_3k + 0.1, fmt=lambda v: f"${v:,.0f} A MONTH", align="left"))
    for k in (1, 2):                                                  # on "three months": the bar ruled at every $3,000 ...
        xk = R0 + k * w3
        add(Rule((xk, b0 + 14), (xk, b1 - 14), t_3m - 0.5 + 0.1 * k, dur=0.2, width=14, rgb=PAPER, dash=(22, 16)))
    mc = 160
    add(DayCells(R0 + w3 / 2 - mc / 2, b1 + 260, F.RUNWAY_MONTHS, F.RUNWAY_MONTHS, mc, t_3m - 0.6, gap=w3 - mc, appear=0.0,
                 state="dash", steps=[dict(t=t_3m - 0.3, a=0, b=F.RUNWAY_MONTHS, state="ink", dur=0.4)]))
    add(Land(R1, b1 + 580, 170, F.RUNWAY_MONTHS, t_3m - 0.02, fmt=lambda v: f"= {v:.0f} MONTHS", align="right", hit=0.2))
    note("ONE SQUARE = ONE MONTH  ·  AN EXAMPLE: " + F.RUNWAY_ILLUS, R0, b1 + 580, t_3m + 0.1, align="left", max_w=780)
    frame(L(66) + 0.45, dx - 930, dy - 30, 2000, 1450, zoom=1.04, rot=0.2, strength=0.2, light=(dx - 1300, dy - 350), radius=2200)
    frame(t_lst + 0.4, dx - 925, dy - 28, 2000, 1450, zoom=1.05, rot=0.1, strength=0.2, light=(dx - 560, dy - 100), radius=2200)
    frame(t_cut + 0.3, dx - 920, dy - 25, 2000, 1450, zoom=1.06, rot=0.0, strength=0.2, light=(dx - 560, dy + 250), radius=2200)
    frame(L(67) + 0.45, dx - 20, dy, SW, SH, zoom=Z, rot=-0.1, strength=0.2, light=(dx + 700, dy - 350), radius=2500)
    frame(t_div + 0.3, dx - 10, dy + 5, SW, SH, zoom=Z * 1.015, rot=-0.15, strength=0.2, light=(dx + 800, dy - 250), radius=2500)
    frame(t_9k + 0.4, dx + 0, dy + 10, SW, SH, zoom=Z * 1.025, rot=-0.2, strength=0.2, light=(dx + 900, dy + 50), radius=2400)
    frame(t_3m + 0.2, dx + 10, dy + 15, SW, SH, zoom=Z * 1.035, rot=-0.1, strength=0.2, light=(dx + 900, dy + 300), radius=2400)
    frame(E(68) + 0.15, dx + 15, dy + 20, SW, SH, zoom=Z * 1.04, rot=0.0, strength=0.2, light=(dx + 900, dy + 300), radius=2500)

    # ================================================================ E  lesson 3: complexity ties up cash; for you: lines 69-70
    ex, ey = ctx.st(6, 4)
    t_l3, t_cpx, t_csh3, t_few, t_inv, t_fell, t_80 = (W(69, "Lesson"), W(69, "complexity"), W(69, "cash"), W(69, "fewer"),
                                                       W(69, "inventory"), W(69, "fell"), W(69, "eighty"))
    t_you, t_crd, t_acc, t_sub = W(70, "For you"), W(70, "cards"), W(70, "accounts"), W(70, "subscriptions")
    t_fw2, t_fees, t_fw3, t_surp = W(70, "fewer", 1), W(70, "fees"), W(70, "fewer", 2), W(70, "surprises")
    add(Tag("LESSON 3", ex - 1750, ey - 700, 105, t_l3 - 0.05, rgb=RED, align="left"))
    add(Txt("COMPLEXITY", ex - 1750, ey - 400, 240, t_cpx - 0.05, align="left", track=0.05))
    add(Txt("TIES UP CASH", ex - 1740, ey - 250, 130, t_csh3 - 0.1, rgb=MUTE, align="left", track=0.08))
    add(Grid2x2(ex - 720, ey - 345, 100, 65, t_few - 0.25, t_few - 0.15, dur=0.4, width=9, size=50, sfx=False))
    add(Txt("FEWER PRODUCTS", ex - 470, ey - 245, 110, t_few + 0.05, align="left"))
    s = 4.4e-6                                                        # chapter 5's inventory scale (4.4 px per $1M)
    I0 = ex - 1750
    x437, x78 = I0 + F.INV[1997] * s, I0 + F.INV[1998] * s
    i0, i1 = ey - 20, ey + 180
    add(Txt("APPLE'S INVENTORY  ·  SEPT 1997", I0, i0 - 55, 95, t_few + 0.2, rgb=MUTE, align="left", track=0.08))
    add(Block(I0, i0, x437, i1, t_few + 0.15, rgb=PENCIL, dash=(34, 26), width=8, radius=6, z=5))
    add(Block(I0, i0, x437, i1, t_inv - 0.2, dur=0.45, rgb=INK, radius=6, sfx=True, t_out=t_fell + 0.05))
    add(Land(x437, i0 - 50, 150, F.INV[1997], t_inv, fmt=M, align="right"))
    add(Block(I0, i0, x78, i1, t_fell - 0.02, dur=0.01, rgb=INK, radius=6))
    add(Block(x78 + 10, i0, x437, i1, t_fell + 0.1, rgb=PENCIL, dash=(30, 22), width=9, radius=6, z=6))
    add(Land((x78 + x437) / 2, i1 - 45, 150, -(1 - F.inv_left) * 100, t_80, fmt=lambda v: f"−{-v:.0f}%", rgb=RED, hit=0.25))
    add(Land(I0, i1 + 170, 150, F.INV[1998], t_fell + 0.1, fmt=M, align="left"))
    add(Txt("SEPT 1998", I0 + 340, i1 + 165, 95, t_fell + 0.25, rgb=MUTE, align="left", track=0.08))
    note("SAME SCALE AS THE INVENTORY BARS OF ENTRY 5  ·  " + F.SRC_K98, I0, ey + 560, t_inv + 0.3, align="left", max_w=1950)
    # line 70: for you: fewer cards, accounts and subscriptions (plain cards: an illustration)
    fx0 = ex + 320
    head("FOR YOU", fx0, ey - 650, t_you - 0.05, align="left", size=110)
    grid = [(0, 0, "CARD", t_crd), (1, 0, "CARD", t_crd + 0.08), (2, 0, "CARD", t_crd + 0.16),
            (0, 1, "ACCOUNT", t_acc), (1, 1, "ACCOUNT", t_acc + 0.1),
            (0, 2, "SUBSCRIPTION", t_sub - 0.05), (1, 2, "SUBSCRIPTION", t_sub + 0.05), (2, 2, "SUBSCRIPTION", t_sub + 0.15)]
    keep = {(0, 0), (0, 1), (0, 2)}                                  # one of each stays; the rest are struck on "fewer"
    cards, kk = [], 0
    for c_, r_, lab, t_ in grid:
        strike = None if (c_, r_) in keep else t_fw2 - 0.05 + 0.07 * kk
        if strike is not None:
            kk += 1
        cards.append(dict(x=fx0 + 700 + c_ * 300, y=ey - 410 + r_ * 250, w=270, h=175, rot=(-2, 1.5, -1, 2, -1.5, 1, -2, 2)[len(cards)],
                          t=t_, strike=strike))
    add(PlainCards(cards))
    for r_, (lab, t_) in enumerate((("CARDS", t_crd), ("ACCOUNTS", t_acc), ("SUBSCRIPTIONS", t_sub))):
        add(Txt(lab, fx0, ey - 410 + r_ * 250 + 35, 100, t_ - 0.05, rgb=MUTE, align="left", track=0.06))
    add(Txt("FEWER FEES", fx0, ey + 420, 160, t_fees - 0.05, align="left", track=0.05))
    add(Txt("FEWER SURPRISES", fx0, ey + 600, 160, t_surp - 0.05, align="left", track=0.05))
    note("THE CARDS: AN ILLUSTRATION", fx0, ey + 710, t_crd + 0.4, align="left", max_w=1000)
    # line 69: a closer shot of the left two thirds (the cards' side is bare until line 70); line 70 pulls back
    frame(L(69) + 0.45, ex - 790, ey - 60, 2100, 1300, zoom=1.05, rot=0.2, strength=0.2, light=(ex - 1100, ey - 350), radius=2200)
    frame(t_inv + 0.2, ex - 785, ey - 58, 2100, 1300, zoom=1.06, rot=0.1, strength=0.2, light=(ex - 800, ey + 80), radius=2200)
    frame(t_80 + 0.2, ex - 780, ey - 55, 2100, 1300, zoom=1.07, rot=0.0, strength=0.2, light=(ex - 600, ey + 80), radius=2200)
    frame(L(70) + 0.4, ex - 30, ey + 5, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.2, light=(fx0 + 500, ey - 100), radius=2400)
    frame(t_fees + 0.2, ex - 20, ey + 10, SW, SH, zoom=Z * 1.04, rot=-0.2, strength=0.2, light=(fx0 + 500, ey + 200), radius=2400)
    frame(E(70) - 0.2, ex - 15, ey + 12, SW, SH, zoom=Z * 1.045, rot=-0.25, strength=0.2, light=(fx0 + 500, ey + 350), radius=2500)

    # ================================================================ F  the team; the last bottom line: lines 71-72
    fx, fy = ctx.st(6, 5)
    t_rem, t_ame, t_cts, t_bgt, t_jbs, t_fcs = (W(71, "remember"), W(71, "Ah-mellio"), W(71, "cuts"), W(71, "bought"),
                                                W(71, "Jobs"), W(71, "focus"))
    t_nm = {"Jony Ive": W(72, "Ive"), "Jon Rubinstein": W(72, "Rubinstein"), "Avie Tevanian": W(72, "Tevanian"),
            "Fred Anderson": W(72, "Anderson"), "Tim Cook": W(72, "Cook")}
    t_much, t_work = W(72, "much"), W(72, "work")
    assert [n for n, _ in F.TEAM] == ["Gil Amelio", "Steve Jobs"] + list(t_nm)
    head("THE TEAM", fx - 1750, fy - 660, t_rem - 0.1, align="left", size=110)
    note("APPLE 10-K FILINGS, FISCAL 1997–1998  ·  IVE: CNN, JUN 27, 2019", fx + 1750, fy - 660, t_rem + 0.2, align="right",
         max_w=2100)
    r1y, r1h, r1w = fy - 330, 480, 1700
    slot(fx - 875, r1y, r1w, r1h, L(71) - 0.4, t_out=t_ame - 0.2)
    slot(fx + 875, r1y, r1w, r1h, L(71) - 0.35, t_out=t_jbs - 0.2)
    ame = add(NameCard(fx - 875, r1y, r1w, r1h, t_ame - 0.15, kicker="APPLE'S CEO UNTIL JULY 1997", name="Gil Amelio", t_name=t_ame,
                       name_size=140, lines=[("began the cuts  ·  bought NeXT", t_cts - 0.05, INK, "serif")], line_size=92, rot=-0.5,
                       bar=INK))
    jbs = add(NameCard(fx + 875, r1y, r1w, r1h, t_jbs - 0.15, kicker="INTERIM CEO FROM SEPT 1997", name="Steve Jobs", t_name=t_jbs,
                       name_size=140, lines=[("THE FOUR BOXES", t_fcs - 0.1)], line_size=92, rot=0.5, bar=INK))
    roles = {"Jony Ive": ("INDUSTRIAL DESIGN", ("THE IMAC'S LOOK",)), "Jon Rubinstein": ("HARDWARE", ("ex-NeXT", INK, "serif")),
             "Avie Tevanian": ("SOFTWARE", ("from NeXT", INK, "serif")), "Fred Anderson": ("CFO", ("JOINED APRIL 1996",)),
             "Tim Cook": ("OPERATIONS", ("THE BORING FIX",))}
    r2y, r2h, r2w, r2p = fy + 300, 500, 660, 710
    team = [ame, jbs]
    for k, (nm, t_) in enumerate(t_nm.items()):
        x_ = fx - 2 * r2p + k * r2p
        kick, ln = roles[nm]
        slot(x_, r2y, r2w, r2h, L(71) + 0.3 + 0.05 * k, t_out=t_ - 0.2)
        team.append(add(NameCard(x_, r2y, r2w, r2h, t_ - 0.12, kicker=kick, name=nm, t_name=t_, name_size=120,
                                 lines=[(ln[0], t_ + 0.15) + tuple(ln[1:])], line_size=88, rot=(-0.8, 0.6, -0.4, 0.7, -0.6)[k])))
    for c_ in team:
        assert c_.spare(res) >= 0.06, (c_.name, c_.spare(res))
    # on "work": the team's total (a black double rule, as under a ledger total) and a red pencil arrow out to the column
    ty0 = r2y + r2h / 2 + 70
    for j in (0, 1):
        add(Rule((fx - 2 * r2p - r2w / 2, ty0 + 34 * j), (fx + 2 * r2p + r2w / 2, ty0 + 34 * j), t_much - 0.05 + 0.1 * j, dur=0.35,
                 width=12, rgb=INK, sfx=(j == 0)))
    add(Arrow((fx + 2 * r2p + r2w / 2 + 40, ty0 + 17), (fx + 2250, ty0 + 17), t_work - 0.25, dur=0.4, width=16, head=80, rgb=RED,
              sfx=True))
    frame(L(71) + 0.45, fx - 30, fy - 30, SW, SH, zoom=Z, rot=-0.2, strength=0.2, light=(fx - 875, r1y), radius=2500)
    frame(t_jbs + 0.2, fx - 20, fy - 25, SW, SH, zoom=Z * 1.01, rot=-0.1, strength=0.2, light=(fx + 875, r1y), radius=2500)
    frame(L(72) + 0.25, fx - 10, fy - 20, SW, SH, zoom=Z * 1.02, rot=0.0, strength=0.2, light=(fx - 700, r2y), radius=2500)
    frame(t_nm["Tim Cook"] + 0.15, fx + 0, fy - 15, SW, SH, zoom=Z * 1.025, rot=0.1, strength=0.2, light=(fx + 900, r2y), radius=2500)
    frame(t_much + 0.05, fx + 10, fy - 12, SW, SH, zoom=Z * 1.028, rot=0.15, strength=0.2, light=(fx + 600, r2y + 200), radius=2600)
    # ... then the camera follows the arrow into the money column: 132,175 is written as it lands (the chapter's last key)
    e6 = ctx.entries[6]
    z_mc, edge = 0.45, 0.53                                           # the sheet's right edge sits at 53 % of the frame
    fw_, fh_ = kit.FW / z_mc, 2160 / z_mc
    left_mc = ctx.SHEET[2] - edge * fw_
    top_mc = e6.y - 420 - 0.42 * fh_ + 420                           # the figure's baseline about half-way down
    ctx.mc_frame = (left_mc, top_mc, z_mc)
    film.cam(t_work + 0.25, left_mc + fw_ / 2 - 60, top_mc + fh_ / 2 - 30, z_mc * 0.985, 0.15)
    film.focus(t_work + 0.25, ctx.XMC + 300, e6.y, 3400, 0.12)
    film.cam(E(72) + 0.1, left_mc + fw_ / 2, top_mc + fh_ / 2, z_mc, 0.1)
    film.focus(E(72) + 0.1, ctx.XMC + 300, e6.y, 3400, 0.12)
