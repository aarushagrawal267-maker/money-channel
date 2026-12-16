"""Chapter 2  A FEE TO GET IN  (lines 18-27, 1:13-1:55).  Aisle 2; the cart travels UP it (k = 0 is the bottom station).

The aisle is the timeline: a red line painted up the floor on the left, one year per station in huge type.
Stations (ctx.st(2, k), k in visiting order, bottom to top):
    A k=0  lines 18-19  1976: a paper card PRICE CLUB / SAN DIEGO / SOL PRICE; a warehouse in white line, MEMBERS ONLY
                        over its entrance, a membership card at the door
    B k=1  lines 20-21  SOL PRICE'S IDEA: a fee tag for the door + a price that is almost all cost; a small loop that turns
    C k=2  line 22      1983, SEATTLE; the undated archive photo (tagged ARCHIVE PHOTO, noted NOT THE 1983 BUILDING)
    D k=3  line 23      1985: the hot dog photo and the $1.50 sign
    E k=4  lines 24-25  1993: two name cards, MERGED; then 939 warehouses as dots in three groups (end of fiscal 2026)
    F k=5  lines 26-27  the price sign of 1985 and the same sign today, a flat line between them; a rising price is
                        struck out; the price ringed in red pen
Every number comes from ctx.F (facts.py). Nothing here may be added after E(27) + 0.4; scene.py adds the U-turn.
"""
import kit
from kit import Num, Tag, Txt
from engine import DotField, PenMark, Print, Stamp

from items import PAPER_INK, Arrow, Block, Loop, MemberCard, Panel, PriceTag, Rule, Sketch, Slip, warehouse


def build(film, doc, ctx):
    L, E, W, S, F = ctx.L, ctx.E, ctx.W, ctx.S, ctx.F
    add, frame, head, note = ctx.add, ctx.frame, ctx.head, ctx.note
    RED, WHITE = ctx.RED, ctx.WHITE
    SW, SH = ctx.SW, ctx.SH
    GREY = S.mute
    Z = ctx.fit(SW, SH)
    res = doc.res()
    X = ctx.ax(2)
    RX = X - 1850                                                               # the painted timeline
    YX = RX + 150                                                               # left edge of the years
    price = f"${F.HOT_DOG_PRICE:.2f}"
    assert price == "$1.50"

    def year(text, y, t, size=600):
        """A year on the timeline: the tick, a dot, the year in huge type. Returns the tick's y."""
        ty = y - 330
        add(Block(RX - 56, ty - 56, RX + 56, ty + 56, t, dur=0.15, rgb=RED, radius=56))
        add(Rule((RX, ty), (RX + 110, ty), t, dur=0.2, width=22, rgb=RED))
        add(Txt(text, YX, ty + size * 0.36, size, t, align="left", track=0.01))
        return ty

    def leg(y0, y1, t, dur=1.15):
        add(Rule((RX, y0), (RX, y1), t, dur=dur, width=22, rgb=RED))

    # ================================================================ A  1976: lines 18-19
    ax, ay = ctx.st(2, 0)
    leg(ay + 1500, ay - 330, L(18) - 0.8, 0.6)
    ta = year(str(F.PRICE_CLUB_YEAR), ay, L(18) - 0.55)
    add(Slip(X - 1060, ay + 350, 1300, 610, W(18, "Sol") - 0.2, title="PRICE CLUB", title_size=195, t_title=W(18, "Price Club") - 0.05, rot=-1.4, bar=RED,
             line_size=102, lines=[(f"FOUNDER: {F.FOUNDER}", W(18, "Sol") + 0.05), (F.PRICE_CLUB_CITY, W(18, "San") - 0.05)]))
    wx, wbase, ww = X + 820, ay + 430, 2000
    strokes, (ex, etop, ew, eh) = warehouse(wx, wbase, ww)
    add(Sketch(strokes, W(18, "opened") - 0.15, dur=1.9, width=13, rgb=WHITE))
    t_mem = W(19, "membership")
    add(Tag("MEMBERS ONLY", ex, etop - 300, 125, t_mem - 0.1, rgb=RED))
    add(Rule((ex - ew / 2, wbase - eh * 0.5), (ex + ew / 2, wbase - eh * 0.5), t_mem + 0.1, dur=0.25, width=22, rgb=RED))        # the gate
    add(MemberCard(ex + 470, wbase - 130, 520, t_mem + 0.3, rot=5))
    note("PICTOGRAMS, NOT THE REAL BUILDING OR CARD", wx, wbase + 170, W(19, "first"))
    frame(L(18) + 0.5, X - 100, ay, SW, SH, rot=-0.3, light=(X - 1100, ay - 100), radius=2400)
    frame(W(18, "San") + 0.4, X - 60, ay, SW, SH, zoom=Z * 1.03, rot=-0.1, light=(X - 1000, ay + 250), radius=2400)
    frame(t_mem + 0.3, X + 80, ay, SW, SH, zoom=Z * 1.05, rot=0.2, light=(ex - 200, ay + 50), radius=2200, strength=0.45)
    frame(E(19) - 0.3, X + 100, ay, SW, SH, zoom=Z * 1.06, rot=0.3, light=(ex - 200, ay + 50), radius=2200, strength=0.45)

    # ================================================================ B  the idea: lines 20-21
    bx, by = ctx.st(2, 1)
    leg(ta, by, E(19) - 0.35)
    head(f"{F.FOUNDER}'S IDEA  ·  {F.PRICE_CLUB_YEAR}", YX, by - 640, L(20) - 0.1, align="left")
    t_fee, t_pr, t_cost = W(20, "fee"), W(20, "prices"), W(20, "barely")
    fx_, px_ = X - 1230, X + 30
    ty_ = by - 50
    pw, ph = 1380, 600
    add(Txt("1", fx_ - 350, ty_ - 400, 190, L(20) - 0.35, rgb=RED, align="left"))
    add(Panel(fx_, ty_, 700, 600, L(20) - 0.45, rgb=GREY, dash=(46, 34), fill=False, stroke=10, radius=8, t_out=t_fee - 0.3, sfx=False))
    add(Panel(px_, ty_, pw, ph, L(20) - 0.4, rgb=GREY, dash=(46, 34), fill=False, stroke=10, radius=8, t_out=t_pr - 0.3, sfx=False))
    add(PriceTag(fx_, ty_, 700, 600, t_fee - 0.2, big="A FEE", small="TO GET IN", top="AT THE DOOR", rot=-2.5))
    add(Txt("+", (fx_ + 350 + px_ - 690) / 2, ty_ + 90, 300, t_pr - 0.3, rgb=GREY))
    add(Txt("2", px_ - 690, ty_ - 400, 190, L(20) - 0.3, rgb=RED, align="left"))
    add(PriceTag(px_, ty_, pw, ph, t_pr - 0.2, top="ON THE SHELF", rot=0.0))
    c0, c1 = px_ - pw / 2 + 80, px_ + pw / 2 - 210                             # the price as one bar: nearly all of it is cost
    yb0, yb1 = ty_ - 130, ty_ + 120
    add(Block(c0, yb0, c1, yb1, t_cost - 0.45, dur=0.7, rgb=(104, 104, 110), radius=8, glow=False))
    add(Txt("COST", (c0 + c1) / 2, yb1 - 65, 170, t_cost - 0.1, track=0.08))
    add(Block(c1 + 14, yb0, c1 + 130, yb1, W(20, "above") - 0.1, dur=0.25, rgb=PAPER_INK, radius=8, glow=False))
    add(Txt("+ A LITTLE", px_ + pw / 2 - 70, yb1 + 125, 105, W(20, "above") + 0.1, rgb=PAPER_INK, align="right", shadow=False, track=0.05))
    note("ILLUSTRATION, NOT TO SCALE", px_, ty_ + ph / 2 + 150, t_cost + 0.3)
    lx_, ly_ = X + 1340, by - 60
    add(Loop(lx_, ly_, 310, [dict(label="PAY TO JOIN", t=W(21, "pay")), dict(label="SHOP OFTEN", t=W(21, "come")),
                             dict(label="RENEW", t=W(21, "again", 1))], L(21) - 0.3, t_turn=W(21, "money") - 0.1, size=105, width=17))
    frame(L(20) + 0.5, X - 80, by, SW, SH, rot=0.2, light=(X - 900, by - 100), radius=2500)
    frame(t_fee + 0.35, X - 60, by, SW, SH, zoom=Z * 1.03, rot=0.1, light=(fx_, ty_), radius=1900, strength=0.45)
    frame(t_cost + 0.35, X - 20, by, SW, SH, zoom=Z * 1.05, rot=-0.1, light=(px_, ty_), radius=2000, strength=0.45)
    frame(E(20) - 0.1, X, by, SW, SH, zoom=Z * 1.06, rot=-0.2, light=(px_, ty_), radius=2000, strength=0.45)
    frame(W(21, "come") + 0.2, X + 90, by, SW, SH, zoom=Z * 1.05, rot=0.1, light=(lx_, ly_), radius=1900, strength=0.45)
    frame(E(21) - 0.3, X + 110, by, SW, SH, zoom=Z * 1.07, rot=0.2, light=(lx_, ly_), radius=1900, strength=0.45)

    # ================================================================ C  1983: line 22
    cx, cy = ctx.st(2, 2)
    leg(by, cy - 330, E(21) - 0.35)
    year(str(F.COSTCO_YEAR), cy, L(22) - 0.3)
    add(Txt(F.COSTCO_CITY, YX, cy + 150, 230, W(22, "Seattle") - 0.05, align="left", track=0.06))
    add(Txt("COSTCO'S FIRST WAREHOUSE", YX, cy + 300, 108, W(22, "first") - 0.05, rgb=GREY, align="left", track=0.06, max_w=1180))
    t_copy = W(22, "copying")
    for k, (lab, tt) in enumerate((("A FEE AT THE DOOR", t_copy), ("PRICES NEAR COST", W(22, "model")))):
        yy = cy + 520 + k * 160
        add(Block(YX, yy - 78, YX + 56, yy - 22, tt, dur=0.15, rgb=RED, radius=6, glow=False))
        add(Txt(lab, YX + 110, yy, 118, tt + 0.05, align="left", track=0.05))
    pcx, pcy, pw6 = X + 760, cy - 70, 1960
    p6 = add(Print("P06", pcx, pcy, pw6, rot=0.7, t_in=L(22) - 0.45, pin=False, border=0.02))
    ph6 = p6.size_from(doc.meta)[1]
    add(Tag("ARCHIVE PHOTO", pcx - pw6 / 2 + 20, pcy + ph6 / 2 + 45, 108, L(22) + 0.2, rot=0.7, rgb=WHITE, align="left"))
    note("NOT THE 1983 BUILDING", pcx + pw6 / 2, pcy + ph6 / 2 + 150, L(22) + 0.5, align="right")       # read with the tag: ARCHIVE PHOTO · NOT THE 1983 BUILDING
    frame(L(22) + 0.5, X - 40, cy, SW, SH, rot=-0.2, light=(X - 900, cy - 200), radius=2600)
    frame(W(22, "Seattle") + 0.4, X + 50, cy, SW, SH, zoom=Z * 1.03, rot=0.1, light=(pcx - 200, pcy), radius=2400)
    frame(t_copy + 0.45, X - 30, cy + 10, SW, SH, zoom=Z * 1.05, rot=-0.1, light=(X - 1150, cy + 400), radius=2000, strength=0.45)
    frame(E(22) - 0.3, X - 40, cy + 10, SW, SH, zoom=Z * 1.06, rot=-0.2, light=(X - 1150, cy + 400), radius=2000, strength=0.45)

    # ================================================================ D  1985: line 23
    dx, dy = ctx.st(2, 3)
    leg(cy - 330, dy - 330, E(22) - 0.35)
    year(str(F.HOT_DOG_YEAR), dy, L(23) - 0.3)
    t_hot, t_150 = W(23, "hot"), W(23, "dollar")
    hx_, hy_, hw = X + 330, dy - 30, 1560
    p4 = add(Print("P04", hx_, hy_, hw, rot=-1.0, t_in=t_hot - 0.3, pin=False, border=0.02))
    ph4 = p4.size_from(doc.meta)[1]
    note("PHOTO: A COSTCO HOT DOG AND SODA, UNDATED  ·  PRICE SIGN: ILLUSTRATION", hx_ + 150, hy_ + ph4 / 2 + 140, t_hot + 0.2, max_w=2300)
    tgx, tgy = hx_ + hw / 2 + 300, dy - 170
    add(PriceTag(tgx, tgy, 820, 690, t_150 - 0.1, big=price, small="HOT DOG + SODA", top="FOOD COURT", rot=4))
    add(Txt("THE COMBO", YX, dy + 150, 170, t_hot + 0.1, rgb=GREY, align="left", track=0.07))
    frame(L(23) + 0.5, X - 20, dy, SW, SH, rot=0.2, light=(X - 1000, dy - 200), radius=2600)
    frame(t_hot + 0.4, X + 40, dy, SW, SH, zoom=Z * 1.03, rot=0.0, light=(hx_, hy_), radius=2200)
    frame(t_150 + 0.4, X + 80, dy - 10, SW, SH, zoom=Z * 1.07, rot=-0.3, light=(tgx - 150, tgy), radius=1900, strength=0.45)
    frame(E(23) - 0.3, X + 95, dy - 10, SW, SH, zoom=Z * 1.08, rot=-0.4, light=(tgx - 150, tgy), radius=1900, strength=0.45)

    # ================================================================ E  1993, then today: lines 24-25
    ex_, ey = ctx.st(2, 4)
    leg(dy - 330, ey - 330, E(23) - 0.35)
    year(str(F.MERGER_YEAR), ey, L(24) - 0.3)
    t_mg = W(24, "merged")
    add(Slip(X - 1480, ey + 240, 560, 330, W(24, "Costco") - 0.15, title="COSTCO", title_size=165, rot=-3, line_size=50, pin=False))
    add(Slip(X - 965, ey + 255, 690, 330, W(24, "Price") - 0.15, title="PRICE CLUB", title_size=165, rot=2.5, line_size=50, pin=False))
    add(Stamp("MERGED", X - 1200, ey + 560, 150, rot=-5, t_in=t_mg, rgb=RED))
    # line 25: the warehouses today, one dot each
    assert sum(F.WAREHOUSES_BY.values()) == F.WAREHOUSES == 939
    t939, t_wh = W(25, "nine hundred"), W(25, "warehouses")
    gx, pitch, nrow = X - 520, 36, 18
    gtop = ey - 215
    note(f"END OF {F.FY}  ·  {F.SRC_K}", gx, ey - 700, L(25) - 0.2, size=100, align="left")
    nn = add(Num(gx, ey - 320, 370, F.WAREHOUSES, t939 + 0.1, dur=0.01, align="left", hit=0.3, spin_from=L(25) - 0.2))
    add(Txt("WAREHOUSES", gx + nn.width(res) + 70, ey - 320, 150, t_wh - 0.05, rgb=GREY, align="left", track=0.06))
    x0 = gx + 12
    for k, (name, n) in enumerate(F.WAREHOUSES_BY.items()):
        ncol = -(-n // nrow)
        pts = [(x0 + (i // nrow) * pitch, gtop + (i % nrow) * pitch) for i in range(n)]
        add(DotField(pts, t939 + 0.25 * k, E(25) - 0.3 + 0.2 * k, seed=11 + k, rgb=WHITE, r=10, sfx=k == 0))
        tl = t939 + 0.7 + 0.3 * k
        add(Num(x0 - 12, gtop + nrow * pitch + 150, 150, n, tl, dur=0.01, align="left", sfx=False))
        add(Txt(name, x0 - 12, gtop + nrow * pitch + 255, 84, tl + 0.05, rgb=GREY, align="left", track=0.05))
        x0 += ncol * pitch + 130
    frame(L(24) + 0.5, X - 80, ey, SW, SH, rot=-0.2, light=(X - 1100, ey), radius=2500)
    frame(t_mg + 0.35, X - 100, ey + 20, SW, SH, zoom=Z * 1.05, rot=-0.3, light=(X - 1120, ey + 350), radius=1900, strength=0.45)
    frame(L(25) + 0.55, X + 30, ey, SW, SH, zoom=Z * 1.02, rot=0.1, light=(X + 450, ey), radius=2500)
    frame(E(25) - 0.3, X + 60, ey, SW, SH, zoom=Z * 1.05, rot=0.3, light=(X + 500, ey + 50), radius=2500)

    # ================================================================ F  still $1.50: lines 26-27
    fx, fy = ctx.st(2, 5)
    leg(ey - 330, fy + 300, E(25) - 0.35)
    add(Arrow((RX, fy + 300), (RX, fy - 560), L(26) - 0.2, dur=0.7, width=22, head=110, rgb=RED))
    head("THE FOOD-COURT COMBO", X, fy - 690, L(26) - 0.3)
    t_still, t_d = W(26, "Still"), W(26, "dollar")
    xl, xr, ty2 = X - 1130, X + 1130, fy + 60
    tw_, th_ = 760, 640
    add(PriceTag(xl, ty2, tw_, th_, L(26) - 0.35, big=price, small="HOT DOG + SODA", top=str(F.HOT_DOG_YEAR), rot=-2))
    add(PriceTag(xr, ty2, tw_, th_, t_still - 0.1, big=price, small="HOT DOG + SODA", top="TODAY", rot=2, big_t=t_d - 0.05))
    l0, l1, yl = xl + tw_ / 2 + 60, xr - tw_ / 2 - 60, ty2 + 40
    add(Arrow((l0, yl), (l1, yl), t_still - 0.35, dur=0.8, width=20, head=95, rgb=WHITE))
    add(Txt("SAME PRICE", X, yl + 190, 165, t_d + 0.25, track=0.07))
    note("PRICE SIGNS: ILLUSTRATION", X, ty2 + th_ / 2 + 190, t_d + 0.5)
    # line 27: why never raise it? a rising price, struck out
    t_why, t_nev, t_pt = W(27, "Why"), W(27, "never"), W(27, "point")
    g0, g1 = (l0, yl - 70), (l1 - 40, fy - 520)
    add(Arrow(g0, g1, t_why - 0.05, dur=0.6, width=12, head=70, rgb=GREY, dash=(38, 28)))
    add(Txt("?", g1[0] - 230, g1[1] + 250, 330, t_why + 0.3, rgb=GREY))
    mx, my = (g0[0] + g1[0]) / 2, (g0[1] + g1[1]) / 2
    add(PenMark("strike", mx, my, 760, 90, t_in=t_nev + 0.1, dur=0.3, width=18, seed=4, rot=22, rgb=RED))
    add(PenMark("ellipse", xr, ty2 + 50, 720, 400, t_in=t_pt - 0.25, dur=0.5, width=16, seed=7, rot=1, rgb=RED))
    add(PenMark("underline", X, yl + 245, 760, 30, t_in=W(27, "Because") + 0.1, dur=0.4, width=14, seed=5, rgb=RED))
    frame(L(26) + 0.5, X - 60, fy, SW, SH, rot=0.2, light=(xl, ty2), radius=2400)
    frame(t_d + 0.4, X + 50, fy, SW, SH, zoom=Z * 1.03, rot=0.0, light=(xr, ty2), radius=2200, strength=0.45)
    frame(t_why + 0.5, X + 10, fy - 10, SW, SH, zoom=Z * 1.02, rot=-0.2, light=(X + 100, fy - 250), radius=2300)
    frame(t_nev + 0.5, X + 20, fy - 10, SW, SH, zoom=Z * 1.03, rot=-0.2, light=(X + 100, fy - 200), radius=2300)
    frame(t_pt + 0.3, X + 130, fy + 10, SW, SH, zoom=Z * 1.09, rot=0.2, light=(xr - 100, ty2), radius=1900, strength=0.45)
    frame(E(27) + 0.1, X + 150, fy + 10, SW, SH, zoom=Z * 1.11, rot=0.3, light=(xr - 100, ty2), radius=1900, strength=0.45)
