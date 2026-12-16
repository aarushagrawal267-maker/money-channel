"""Chapter 5  THE FLYWHEEL  (lines 54-69, 3:59-5:07).  Aisle 5; the cart travels DOWN it.  Lines 64-69 are the risks.

Stations (ctx.st(5, k), k in visiting order, top to bottom):
    A k=0  lines 54-57  the FLYWHEEL (items.Wheel): a heavy wheel that turns; LOW PRICES, MORE MEMBERS, HUGE VOLUME,
                        LOWER COSTS light on their words, each joined to the next along the rim; it spins up on
                        "the loop starts again"
    B k=1  lines 58-60  two racks: Costco (a few big cartons, < 4,000 items per warehouse) and a typical supermarket
                        (crowded with tiny ones, NO number); then one carton becomes a whole pallet: bigger orders
    C k=2  lines 61-62  the photo of a bare warehouse with three tags; a shelf-price sign whose line steps down;
                        the small wheel takes another push
    D k=3  line 63      the Kirkland Signature photo; one more turn round the small wheel; QUALITY up, PRICE down
    E k=4  lines 64-65  WHAT COULD GO WRONG (cooler: white line, grey, little red): 100 cards drop out one by one, the
                        half ring goes dashed (at stake); then two rival cards close in on one cart
    F k=5  lines 66-69  the fee on a gauge: pushed up past a dashed limit (TOO FAR?); the two increases on a rail of
                        years (JUNE 2017, SEPT 2024, +$5); then the card alone and a question mark
Every number comes from ctx.F (facts.py); the supermarket has NO number. Nothing may be added after E(69) + 0.4.
"""
import math

import numpy as np

import kit
from kit import Num, Tag, Txt
from engine import PenMark, Print, ease_in_out, text_width

from items import (Arc, Arrow, Block, Boxes, Cards, Cart, MemberCard, Panel, PriceTag, Rule, Shelf, Shift, Sketch, Wheel)


def build(film, doc, ctx):
    L, E, W, S, F = ctx.L, ctx.E, ctx.W, ctx.S, ctx.F
    add, cam, frame, head, note = ctx.add, ctx.cam, ctx.frame, ctx.head, ctx.note
    RED, WHITE = ctx.RED, ctx.WHITE
    SW, SH = ctx.SW, ctx.SH
    GREY = S.mute
    G1, G2, G3 = (196, 194, 190), (150, 150, 156), (104, 104, 110)              # neutral greys (LAYOUT.md)
    Z = ctx.fit(SW, SH)
    res = doc.res()
    X = ctx.ax(5)

    # ================================================================ A  the flywheel: lines 54-57
    ax, ay = ctx.st(5, 0)
    wy, wr = ay + 60, 480
    t_more, t_vol, t_low = W(54, "more"), W(55, "enormous"), W(56, "lower")
    t_even, t_pr, t_loop = W(57, "even"), W(57, "prices"), W(57, "loop")
    wheel = add(Wheel(X, wy, wr, t_in=L(54) - 0.9, width=92, size=165, stages=[
        dict(label="LOW PRICES", t=L(54) - 0.25, t_arc=W(54, "attract") - 0.2),
        dict(label="MORE MEMBERS", t=t_more, t_arc=W(55, "buys") - 0.15),
        dict(label="HUGE VOLUME", t=t_vol, t_arc=W(56, "negotiate") - 0.2),
        dict(label="LOWER COSTS", t=t_low, t_arc=t_even - 0.35)],
        spin=[(L(54) - 0.9, 5), (t_more, 5), (t_more + 0.7, 24), (t_vol, 24), (t_vol + 0.7, 48), (t_low, 48), (t_low + 0.7, 80),
              (t_pr, 80), (t_pr + 0.6, 115), (t_loop - 0.1, 115), (t_loop + 0.55, 400), (t_loop + 6, 400)]))
    lw = text_width(res, "LOW PRICES", 165, "cond", 0.05)
    add(Tag("EVEN LOWER", X + lw / 2 + 70, wheel.label_y(0) - 128, 112, t_even - 0.05, rgb=WHITE, align="left"))
    add(PenMark("underline", X, wheel.label_y(0) + 48, lw + 30, 26, t_in=t_pr + 0.05, dur=0.35, width=14, seed=4, rgb=RED))
    frame(L(54) + 0.5, X, ay, SW, SH, rot=-0.3, light=(X, wy - 250), radius=2400)
    frame(t_more + 0.45, X + 70, ay, SW, SH, zoom=Z * 1.02, rot=-0.1, light=(X + 550, wy), radius=2200, strength=0.45)
    frame(t_vol + 0.45, X + 20, ay + 20, SW, SH, zoom=Z * 1.03, rot=0.2, light=(X, wy + 380), radius=2100, strength=0.45)
    frame(t_low + 0.45, X - 70, ay + 10, SW, SH, zoom=Z * 1.04, rot=0.4, light=(X - 550, wy), radius=2200, strength=0.45)
    frame(t_pr + 0.35, X, ay, SW, SH, zoom=Z * 1.05, rot=0.2, light=(X, wy - 380), radius=2000, strength=0.45)
    frame(t_loop + 0.45, X, ay + 10, SW, SH, zoom=Z * 0.99, rot=-0.3, light=(X, wy), radius=2600, strength=0.42)

    # ================================================================ B  a tiny range: lines 58-60
    bx, by = ctx.st(5, 1)
    t_tiny, t4k, t_items = W(58, "tiny"), W(58, "four thousand"), W(58, "items")
    t_typ, t_tens = W(59, "typical"), W(59, "tens")
    t_big, t_barg = W(60, "bigger"), W(60, "bargaining")
    t_go = L(60) - 0.1                                                          # the supermarket rack makes room for the pallet
    assert F.SKUS == 4000
    cxa, cxb, sy, sw, sh = X - 1050, X + 560, by + 110, 1300, 900
    rack = add(Shelf(cxa, sy, sw, sh, L(58) - 0.5, levels=3, per=3, rows=1, dur=0.7, rgb=G1))
    n4 = add(Num(X - 1700, by - 560, 300, F.SKUS, t4k, dur=0.01, prefix="< ", align="left", hit=0.3, spin_from=t_tiny - 0.1))
    add(Txt("COSTCO", X - 1700 + n4.width(res) + 80, by - 560, 150, L(58) - 0.2, rgb=GREY, align="left", track=0.07))
    add(Txt("ITEMS IN ONE WAREHOUSE", X - 1700, by - 410, 122, t_items - 0.05, align="left", track=0.06))
    note(f"ACTIVE ITEMS (SKUs)  ·  {F.SRC_K}", X - 1700, by + 715, t4k + 0.4, align="left")
    add(Shelf(cxb, sy, sw, sh, t_typ - 0.1, levels=3, per=16, rows=3, dur=1.3, rgb=G2, mix=[G1, G2, G2, G3, G3, WHITE, (128, 126, 124)], seed=9, t_out=t_go))
    add(Txt("TYPICAL SUPERMARKET", cxb, by - 410, 135, t_typ + 0.1, track=0.06, t_out=t_go))
    nb = note("PICTOGRAM  ·  NOT A COUNT", cxb, by + 715, t_tens)
    nb.t_out = t_go
    # line 60: fewer items, so one item is a whole pallet
    bl, bt, br, bb = rack.box(1, 2)
    add(PenMark("ellipse", (bl + br) / 2, (bt + bb) / 2, (br - bl) + 190, (bb - bt) + 170, t_in=L(60) + 0.25, dur=0.45, width=14, seed=6, rot=-2, rgb=RED))
    px_, pbase = X + 780, by + 520
    pal = add(Boxes(px_, pbase, 20, cols=5, box_w=210, box_h=150, gap=16, t_in=t_big - 0.3, dur=1.2, rgb=G1))
    add(Arrow((br + 130, (bt + bb) / 2), (px_ - pal.width / 2 - 110, (bt + bb) / 2), t_big - 0.5, dur=0.45, width=18, head=90, rgb=WHITE))
    add(Txt("BIGGER ORDERS", px_, pal.top_y - 90, 165, t_big, track=0.06))
    add(Tag("BARGAINING POWER", px_, by - 600, 135, t_barg - 0.05, rgb=WHITE))
    note("ILLUSTRATION", px_, by + 715, t_big + 0.5)
    frame(L(58) + 0.5, X - 250, by, SW, SH, rot=0.2, light=(cxa, by), radius=2300)
    frame(t4k + 0.4, X - 330, by - 20, SW, SH, zoom=Z * 1.05, rot=0.1, light=(X - 1100, by - 350), radius=1900, strength=0.45)
    frame(E(58) - 0.25, X - 320, by - 20, SW, SH, zoom=Z * 1.06, rot=0.0, light=(X - 1100, by - 350), radius=1900, strength=0.45)
    frame(t_typ + 0.8, X - 40, by, SW, SH, zoom=Z * 1.0, rot=-0.2, light=(cxb, by), radius=2300)
    frame(t_tens + 0.4, X + 60, by + 10, SW, SH, zoom=Z * 1.03, rot=-0.3, light=(cxb, by + 100), radius=1900, strength=0.45)
    frame(E(59) - 0.25, X + 70, by + 10, SW, SH, zoom=Z * 1.04, rot=-0.3, light=(cxb, by + 100), radius=1900, strength=0.45)
    frame(t_big + 0.45, X - 60, by, SW, SH, zoom=Z * 1.02, rot=0.0, light=(X + 300, by + 100), radius=2400)
    frame(E(60) - 0.35, X + 40, by - 10, SW, SH, zoom=Z * 1.05, rot=0.2, light=(px_, by - 150), radius=2000, strength=0.45)

    # ================================================================ C  bare warehouses: lines 61-62
    cx, cy = ctx.st(5, 2)
    t_conc, t_pal, t_nof = W(61, "Concrete"), W(61, "pallets"), W(61, "no fancy")
    t_sav, t_lower, t_feeds, t_fly = W(62, "saving"), W(62, "lower"), W(62, "feeds"), W(62, "flywheel")
    p7x, p7y, p7w = X - 900, cy + 20, 1660
    p7 = add(Print("P07", p7x, p7y, p7w, rot=-0.6, t_in=L(61) - 0.5, pin=False, border=0.02))
    p7h = p7.size_from(doc.meta)[1]
    note("INSIDE A COSTCO WAREHOUSE  ·  UNDATED PHOTO", p7x - p7w / 2, p7y - p7h / 2 - 60, L(61) - 0.2, align="left")
    tx_ = p7x + p7w / 2 - 330
    for lab, tt, yy, rr_ in (("CONCRETE FLOORS", t_conc, cy - 400, -1.5), ("ON PALLETS", t_pal, cy - 160, 1.0), ("NO DISPLAYS", t_nof, cy + 80, -1.0)):
        add(Tag(lab, tx_, yy, 125, tt - 0.05, rot=rr_, rgb=WHITE, align="left"))
    sx, sy2 = X + 1290, cy - 170
    add(Txt("CHEAPER TO RUN", sx, sy2 - 370, 128, t_sav + 0.15, track=0.06))
    add(Arrow((X + 640, sy2), (sx - 380, sy2), t_sav + 0.35, dur=0.4, width=18, head=90, rgb=WHITE))
    add(PriceTag(sx, sy2, 660, 600, t_lower - 0.35, small="ILLUSTRATION", top="SHELF PRICE", rot=1.5))
    steps = [([(sx - 230, sy2 - 95), (sx - 90, sy2 - 95), (sx - 90, sy2 + 15), (sx + 50, sy2 + 15), (sx + 50, sy2 + 150)], 1.0),
             ([(sx - 10, sy2 + 95), (sx + 50, sy2 + 165), (sx + 110, sy2 + 95)], 1.0)]
    add(Sketch(steps, t_lower - 0.1, dur=0.75, width=24, rgb=RED, z=40))
    wx, wy3, wr3 = sx, cy + 490, 195
    add(Arrow((sx, sy2 + 330), (sx, wy3 - wr3 - 60), t_feeds - 0.25, dur=0.3, width=18, head=80, rgb=WHITE))
    add(Wheel(wx, wy3, wr3, t_in=t_feeds - 0.45, labels=False, width=40,
              stages=[dict(t=t_feeds - 0.3 + 0.08 * k, t_arc=t_feeds - 0.25 + 0.08 * k) for k in range(4)],
              spin=[(t_feeds - 0.45, 30), (t_fly - 0.05, 30), (t_fly + 0.4, 340), (t_fly + 1.8, 120)]))
    frame(L(61) + 0.5, X - 520, cy, SW, SH, zoom=Z * 1.07, rot=-0.2, light=(p7x, p7y), radius=2100)
    frame(t_conc + 0.4, X - 480, cy - 10, SW, SH, zoom=Z * 1.1, rot=-0.3, light=(p7x + 300, cy - 250), radius=2000)
    frame(t_pal + 0.3, X - 460, cy, SW, SH, zoom=Z * 1.11, rot=-0.2, light=(p7x + 300, cy - 50), radius=2000)
    frame(E(61) - 0.3, X - 430, cy + 10, SW, SH, zoom=Z * 1.12, rot=-0.1, light=(p7x + 350, cy + 100), radius=2000)
    frame(t_sav + 0.7, X + 60, cy, SW, SH, zoom=Z * 1.0, rot=0.1, light=(X + 500, cy - 150), radius=2500)
    frame(t_lower + 0.5, X + 130, cy, SW, SH, zoom=Z * 1.04, rot=0.2, light=(sx, sy2), radius=1700, strength=0.45)
    frame(E(62) - 0.35, X + 170, cy + 30, SW, SH, zoom=Z * 1.06, rot=0.3, light=(sx, cy + 250), radius=1700, strength=0.45)

    # ================================================================ D  Kirkland Signature: line 63
    dx, dy = ctx.st(5, 3)
    t_ano, t_ctl, t_high, t_less = W(63, "another"), W(63, "controls"), W(63, "high"), W(63, "less")
    p5x, p5y, p5w = X - 930, dy - 150, 1400
    p5 = add(Print("P05", p5x, p5y, p5w, rot=0.8, t_in=L(63) - 0.5, pin=False, border=0.02))
    p5h = p5.size_from(doc.meta)[1]
    note("UNDATED PHOTO", p5x - p5w / 2, p5y - p5h / 2 - 60, L(63) - 0.2, align="left")
    kt = add(Tag("KIRKLAND SIGNATURE", p5x - p5w / 2 + 10, p5y + p5h / 2 + 55, 128, L(63) + 0.1, rot=0.8, rgb=WHITE, align="left"))
    ob = add(Txt("COSTCO'S OWN BRAND", p5x - p5w / 2 + 20, p5y + p5h / 2 + 385, 135, t_ctl - 0.05, align="left", track=0.06))
    add(PenMark("underline", p5x - p5w / 2 + 20 + ob.width(res) / 2, p5y + p5h / 2 + 430, ob.width(res), 26, t_in=t_ctl + 0.3, dur=0.4, width=14, seed=3, rgb=RED))
    kx, ky, kr = X + 1080, dy - 250, 300
    add(Wheel(kx, ky, kr, t_in=L(63) - 0.5, labels=False, width=56,
              stages=[dict(t=L(63) - 0.4 + 0.06 * k, t_arc=L(63) - 0.35 + 0.06 * k) for k in range(4)],
              spin=[(L(63) - 0.5, 60), (t_ano - 0.2, 60), (t_ano + 0.3, 380), (t_ano + 1.6, 110), (t_ano + 8, 110)]))
    orr = kr + 120
    add(Arc(kx, ky, orr, -90, 300, t_ano - 0.2, dur=0.9, width=22, rgb=RED, sfx=True))
    th = math.radians(-90 + 300)
    ex_, ey_ = kx + math.cos(th) * orr, ky + math.sin(th) * orr
    tx2, ty2 = -math.sin(th), math.cos(th)                                       # clockwise tangent
    add(Arrow((ex_ - tx2 * 40, ey_ - ty2 * 40), (ex_ + tx2 * 50, ey_ + ty2 * 50), t_ano + 0.6, dur=0.15, width=22, head=95, rgb=RED))
    add(Txt("ONE MORE TURN", kx, ky + orr + 165, 135, t_ano + 0.35, track=0.06))
    qy = dy + 690
    q1 = add(Txt("QUALITY", X + 420, qy, 180, t_high - 0.05, align="left", track=0.06))
    a1x = X + 420 + q1.width(res) + 80
    add(Arrow((a1x, qy), (a1x, qy - 170), t_high + 0.1, dur=0.3, width=22, head=95, rgb=WHITE))
    q2 = add(Txt("PRICE", a1x + 190, qy, 180, t_less - 0.05, align="left", track=0.06))
    a2x = a1x + 190 + q2.width(res) + 80
    add(Arrow((a2x, qy - 170), (a2x, qy), t_less + 0.1, dur=0.3, width=22, head=95, rgb=RED))
    frame(L(63) + 0.5, X - 150, dy, SW, SH, zoom=Z * 1.02, rot=0.2, light=(p5x, p5y), radius=2200)
    frame(t_ano + 0.55, X + 90, dy - 10, SW, SH, zoom=Z * 1.02, rot=0.0, light=(kx - 100, ky + 50), radius=1900, strength=0.45)
    frame(t_ctl + 0.45, X - 90, dy + 10, SW, SH, zoom=Z * 1.04, rot=0.2, light=(p5x, dy + 350), radius=2000, strength=0.45)
    frame(t_high + 0.4, X + 110, dy + 20, SW, SH, zoom=Z * 1.04, rot=0.0, light=(X + 1000, dy + 450), radius=1900, strength=0.45)
    frame(E(63), X + 130, dy + 20, SW, SH, zoom=Z * 1.05, rot=-0.1, light=(X + 1000, dy + 450), radius=1900, strength=0.45)

    # ================================================================ E  what could go wrong: lines 64-65 (cooler, little red)
    ex, ey = ctx.st(5, 4)
    t_if, t_stop, t_half, t_stake = W(64, "If"), W(64, "stop"), W(64, "half"), W(64, "stake")
    t_riv, t_onl, t_fight, t_same = W(65, "Rival"), W(65, "online"), W(65, "fight"), W(65, "same")
    t_sw = E(64) - 0.05                                                         # the station is re-dressed for line 65
    add(Tag("WHAT COULD GO WRONG", X - 1750, ey - 765, 118, L(64) - 0.4, rgb=WHITE, align="left"))
    add(Block(X - 1790, ey - 585, X + 1790, ey + 660, L(64) - 0.4, rgb=GREY, dash=(60, 44), width=7, radius=30, alpha=0.55))      # a cordon on the floor
    gcx, gcy = X - 950, ey + 80
    order = [int(v) for v in np.random.default_rng(7).permutation(100)]
    grid = add(Cards(gcx, gcy, 100, 10, L(64) - 0.5, w=120, gap=18, order=order, t_out=t_sw, steps=[
        dict(a=0, b=100, state="member", t=L(64) - 0.4, dur=0.4, sfx=False),
        dict(a=0, b=100, state="out", t=t_stop - 0.1, dur=E(64) - t_stop + 0.9)]))
    add(Txt("IF RENEWALS STOP", gcx - grid.w / 2, gcy - grid.h / 2 - 70, 150, t_if - 0.05, align="left", track=0.06, t_out=t_sw))
    rx, ry, rr = X + 950, ey - 10, 390
    assert round(F.fee_share_op * 100) == 51
    add(Arc(rx, ry, rr, -90, 360, L(64) - 0.5, dur=0.5, width=108, rgb=(64, 64, 70), t_out=t_sw))
    add(Arc(rx, ry, rr, -90, 360 * F.fee_share_op, L(64) - 0.35, dur=0.6, width=108, rgb=RED, t_out=t_half - 0.2))
    add(Arc(rx, ry, rr, -90, 360 * F.fee_share_op, t_half - 0.2, dur=0.01, width=108, rgb=RED, dash=(40, 34), pulse=True, t_out=t_sw, sfx=True))
    add(Num(rx + 10, ry + 88, 260, F.fee_share_op * 100, L(64) - 0.2, dur=0.01, prefix="≈ ", suffix="%", t_out=t_sw, sfx=False))
    add(Txt(f"OF OPERATING PROFIT  ·  {F.FY}", rx, ry + rr + 195, 108, L(64) + 0.1, rgb=GREY, track=0.06, max_w=1300, t_out=t_sw))
    add(Tag("AT STAKE", rx + 330, ry - rr - 150, 135, t_stake - 0.05, rot=-4, rgb=WHITE, t_out=t_sw))
    # line 65: rivals close in on the same cart
    add(Cart(X, ey - 40, 880, t_sw + 0.6, dur=0.5, rgb=WHITE, width=18))
    cwd = 800
    add(Shift(MemberCard(X - 1230, ey - 40, cwd, t_riv - 0.1, rot=-3, tier="RIVAL CLUB", band=G2), a=(-1500, 0), b=(0, 0), t0=t_riv - 0.1, dur=1.0))
    add(Shift(MemberCard(X + 1230, ey - 40, cwd, t_onl - 0.1, rot=3, tier="ONLINE  ·  BULK DELIVERY", band=G3), a=(1500, 0), b=(0, 0), t0=t_onl - 0.1, dur=1.0))
    add(Arrow((X - 800, ey - 40), (X - 600, ey - 40), t_fight - 0.1, dur=0.3, width=22, head=100, rgb=WHITE))
    add(Arrow((X + 800, ey - 40), (X + 520, ey - 40), t_fight, dur=0.3, width=22, head=100, rgb=WHITE))
    add(Txt("SAME SHOPPERS", X, ey + 590, 160, t_same - 0.05, track=0.07))
    note("ILLUSTRATION  ·  NO REAL CARDS OR COMPANIES", X + 1620, ey + 740, t_riv + 0.6, align="right")
    frame(L(64) + 0.5, X, ey, SW, SH, rot=0.2, light=(X - 500, ey - 100), radius=2300, strength=0.5)
    frame(t_stop + 0.5, X - 70, ey + 10, SW, SH, zoom=Z * 1.03, rot=0.1, light=(gcx, gcy), radius=1700, strength=0.55)
    frame(t_half + 0.4, X + 90, ey + 10, SW, SH, zoom=Z * 1.05, rot=-0.1, light=(rx, ry), radius=1600, strength=0.55)
    frame(E(64) - 0.2, X + 100, ey + 10, SW, SH, zoom=Z * 1.06, rot=-0.2, light=(rx, ry - 100), radius=1700, strength=0.55)
    frame(t_riv + 0.9, X - 70, ey, SW, SH, zoom=Z * 1.01, rot=0.0, light=(X - 800, ey - 40), radius=2000, strength=0.5)
    frame(t_onl + 0.7, X + 70, ey, SW, SH, zoom=Z * 1.02, rot=0.1, light=(X + 800, ey - 40), radius=2000, strength=0.5)
    frame(t_fight + 0.5, X, ey + 10, SW, SH, zoom=Z * 1.06, rot=0.0, light=(X, ey - 40), radius=1600, strength=0.55)
    frame(E(65) - 0.3, X, ey + 10, SW, SH, zoom=Z * 1.07, rot=-0.1, light=(X, ey + 100), radius=1700, strength=0.55)

    # ================================================================ F  how far can the fee go: lines 66-69
    fx, fy = ctx.st(5, 5)
    t_push, t_far = W(66, "push"), W(66, "far")
    t_raise, t_too, t_deal = W(67, "Raise"), W(67, "too"), W(67, "deal")
    t_inc, t_small, t_years = W(68, "increases"), W(68, "small"), W(68, "years")
    t_q, t_card, t_you = W(69, "one question"), W(69, "card"), W(69, "you")
    t_end = L(69) - 0.25                                                        # everything leaves; the card is left alone
    add(Tag("WHAT COULD GO WRONG", X - 1750, fy - 790, 118, L(66) - 0.4, rgb=WHITE, align="left", t_out=t_end, sfx=False))
    gx_ = X - 1640                                                              # the gauge
    add(Arrow((gx_, fy + 620), (gx_, fy - 560), L(66) - 0.4, dur=0.7, width=12, head=80, rgb=GREY, t_out=t_end))
    for k in range(8):
        yy = fy + 580 - k * 150
        add(Rule((gx_ - 34, yy), (gx_ + 34, yy), L(66) - 0.4 + 0.05 * k, dur=0.1, width=9, rgb=GREY, t_out=t_end))
    tgx, tgy = X - 1130, fy + 270
    add(PriceTag(tgx, tgy, 620, 520, L(66) - 0.3, big=f"${F.GOLD}", small=f"SINCE {F.FEE_DATE}", top="GOLD STAR  ·  US", rot=-1.5, t_out=t_end))
    add(Rule((gx_, tgy), (tgx - 330, tgy), L(66) - 0.2, dur=0.3, width=10, rgb=WHITE, t_out=t_end))
    lane = X - 500
    add(Arrow((lane, fy + 500), (lane, fy - 170), t_push - 0.15, dur=0.5, width=30, head=150, rgb=WHITE, t_out=t_raise))
    ylim = fy - 250
    add(Rule((gx_ - 60, ylim), (X - 190, ylim), t_far - 0.3, dur=0.5, width=10, rgb=WHITE, dash=(40, 30), t_out=t_end))
    add(Txt("THE LIMIT?", gx_ + 60, ylim - 40, 112, t_far - 0.05, rgb=GREY, align="left", track=0.07, t_out=t_end))
    ghost = PriceTag(lane, fy - 445, 520, 340, t_raise - 0.05, big="$??", top="A BIGGER RISE", band=G3, big_rgb=(96, 92, 88), rot=2, t_out=t_end)
    add(Shift(ghost, a=(0, 760), b=(0, 0), t0=t_raise, dur=1.15, ease=ease_in_out))
    add(Tag("TOO FAR?", lane + 300, fy - 560, 132, t_deal - 0.05, rot=-3, rgb=RED, align="left", t_out=t_end))
    note("PRICE SIGNS: ILLUSTRATION", tgx, tgy + 375, L(66) + 0.2, t_out=t_end)
    # line 68: small, and years apart
    tx0, tx1, ty = X + 150, X + 1750, fy + 140
    y_lo, y_hi = 2016.6, 2025.4

    def xt(v):
        return tx0 + (v - y_lo) / (y_hi - y_lo) * (tx1 - tx0)

    e1, e2 = xt(2017 + 5.5 / 12), xt(2024 + 8.0 / 12)                           # June 2017, Sept 1, 2024
    add(Txt("GOLD STAR FEE INCREASES  ·  US", tx0, ty - 430, 110, L(68) - 0.1, rgb=GREY, align="left", track=0.07, t_out=t_end))
    add(Rule((tx0, ty), (tx1, ty), L(68) - 0.25, dur=0.6, width=12, rgb=GREY, t_out=t_end))
    for k, yr in enumerate(range(2017, 2026)):
        add(Rule((xt(yr), ty - 26), (xt(yr), ty + 26), L(68) - 0.2 + 0.05 * k, dur=0.1, width=8, rgb=GREY, t_out=t_end))
    for xx, tt in ((e1, t_inc), (e2, t_inc + 0.25)):
        add(Block(xx - 40, ty - 40, xx + 40, ty + 40, tt, dur=0.15, rgb=WHITE, radius=40, t_out=t_end))
        add(Rule((xx, ty - 40), (xx, ty - 150), tt, dur=0.15, width=9, rgb=WHITE, t_out=t_end))
    add(Txt(F.FEE_PREV, e1 - 60, ty - 190, 150, t_inc + 0.05, align="left", track=0.05, t_out=t_end))
    add(Txt("SEPT 2024", e2 + 130, ty - 190, 150, t_inc + 0.3, align="right", track=0.05, t_out=t_end))
    assert F.GOLD - F.GOLD_OLD == 5 and F.FEE_DATE.startswith("SEPT") and F.FEE_DATE.endswith("2024")
    add(Txt(f"+${F.GOLD - F.GOLD_OLD}", e2 + 130, ty + 430, 250, t_small, align="right", track=0.03, t_out=t_end))
    add(Txt("GOLD STAR", e2 + 130, ty + 560, 112, t_small + 0.2, rgb=GREY, align="right", track=0.07, t_out=t_end))
    yb = ty + 90
    add(Rule((e1, yb), (e2, yb), t_years - 0.2, dur=0.5, width=9, rgb=WHITE, t_out=t_end))
    for xx in (e1, e2):
        add(Rule((xx, yb), (xx, yb - 36), t_years - 0.2, dur=0.15, width=9, rgb=WHITE, t_out=t_end))
    add(Txt("NO INCREASE IN BETWEEN", (e1 + e2) / 2 - 150, yb + 135, 108, t_years, rgb=GREY, track=0.07, t_out=t_end))
    # line 69: the card alone, and one question
    kx2, ky2, kw = X - 470, fy - 50, 1480
    add(Panel(kx2, ky2, kw, kw / 1.586, t_end + 0.3, rgb=GREY, dash=(46, 34), fill=False, stroke=10, radius=60, t_out=t_card - 0.3, sfx=False))
    qm = add(Txt("?", X + 1180, fy + 300, 1000, t_q - 0.05))
    add(MemberCard(kx2, ky2, kw, t_card - 0.25, rot=-2.0))
    note("ILLUSTRATION OF A CARD", kx2, ky2 + kw / 1.586 / 2 + 150, t_card + 0.2)
    add(PenMark("ellipse", X + 1180, fy - 40, 720, 980, t_in=t_you - 0.15, dur=0.5, width=18, seed=5, rot=3, rgb=RED))
    frame(L(66) + 0.5, X - 540, fy, SW, SH, zoom=Z * 1.09, rot=0.2, light=(tgx, fy + 250), radius=1900, strength=0.5)
    frame(t_far + 0.25, X - 560, fy - 10, SW, SH, zoom=Z * 1.11, rot=0.3, light=(X - 800, fy - 50), radius=1900, strength=0.5)
    frame(t_too + 0.75, X - 570, fy - 20, SW, SH, zoom=Z * 1.12, rot=0.2, light=(lane - 100, fy - 380), radius=1600, strength=0.55)
    frame(E(67) - 0.3, X - 560, fy - 20, SW, SH, zoom=Z * 1.13, rot=0.1, light=(lane, fy - 420), radius=1600, strength=0.55)
    frame(L(68) + 0.65, X + 240, fy, SW, SH, zoom=Z * 1.02, rot=-0.1, light=(X + 900, fy), radius=2200, strength=0.5)
    frame(t_years + 0.3, X + 300, fy + 10, SW, SH, zoom=Z * 1.04, rot=-0.2, light=(X + 1000, fy + 150), radius=2100, strength=0.5)
    frame(L(69) + 0.6, X + 60, fy, SW, SH, zoom=Z * 1.0, rot=0.0, light=(X + 1000, fy), radius=2200, strength=0.5)
    frame(t_card + 0.4, X - 60, fy, SW, SH, zoom=Z * 1.03, rot=0.2, light=(kx2, ky2), radius=2100, strength=0.45)
    frame(E(69) + 0.1, X - 30, fy, SW, SH, zoom=Z * 1.06, rot=0.3, light=(X, fy), radius=2500, strength=0.4)
