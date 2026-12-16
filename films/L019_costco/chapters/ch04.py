"""Chapter 4  THE MEMBERSHIP MACHINE  (lines 39-53, 2:49-3:58).  Aisle 4; the cart travels UP it (k = 0 is the bottom station).

The card chapter: people are counted in MINI CARDS (items.Cards), red is the fee wherever it is earned.
Stations (ctx.st(4, k), k in visiting order, bottom to top):
    A k=0  lines 39-40  84.1M paid members; three rows of cards on one scale (one card = 4 million): 2024, 2025, 2026;
                        the cards added since 2024 are red: +7.9M
    B k=1  lines 41-43  the two big cards (GOLD STAR, EXECUTIVE) and their fee signs $65 / $130; what a fee has to pay
                        for: an empty pallet, an empty shelf; then PAID FIRST and an empty cart
    C k=2  lines 44-45  100 cards: 92.3 turn red (US & Canada renew), the rest go back to outlines; a small grid: 89.8 % worldwide
    D k=3  lines 46-47  the member row again: half the cards go dark (Executive, 42.3M); a funnel from that half to
                        three quarters of a sales bar: 75.2 %
    E k=4  lines 48-50  the fee is raised: $60 struck, $65 over it; $120 struck, $130; SEPT 1, 2024; stamped PAID
    F k=5  lines 51-53  fee income as cartons (one = $1 billion): $5.3B -> $5.9B, +11 %; the half ring of chapter 1 on a
                        12-month rail (known on day 1); then card -> LOW PRICES -> a small wheel that starts to turn
Every number comes from ctx.F (facts.py). Nothing here may be added after E(53) + 0.4; scene.py adds the U-turn.
"""
import kit
from kit import Donut, Num, Tag, Txt
from engine import PenMark, Stamp

from items import PAPER_INK, Arrow, Block, Boxes, Cards, Cart, MemberCard, Panel, PriceTag, Quad, Rule, Wheel


def build(film, doc, ctx):
    L, E, W, S, F = ctx.L, ctx.E, ctx.W, ctx.S, ctx.F
    add, cam, frame, head, note = ctx.add, ctx.cam, ctx.frame, ctx.head, ctx.note
    RED, WHITE = ctx.RED, ctx.WHITE
    SW, SH = ctx.SW, ctx.SH
    GREY = S.mute
    G1, G2, G3 = (196, 194, 190), (150, 150, 156), (104, 104, 110)              # neutral greys (LAYOUT.md)
    Z = ctx.fit(SW, SH)
    res = doc.res()
    X = ctx.ax(4)
    UNIT = 4e6                                                                  # one mini card = 4 million paid members
    CW, CG = 142, 18                                                            # a mini card in the member rows, the gap
    m26, m25, m24 = (F.PAID[y] / UNIT for y in (2026, 2025, 2024))
    assert (round(F.PAID[2026] / 1e6, 1), round(F.new_members / 1e6, 1)) == (84.1, 7.9)

    def row(x0, y, n, t_in, steps, **k):
        """A single row of mini cards starting at x0 (left edge)."""
        cols = int(-(-n // 1))
        return add(Cards(x0 + (cols * (CW + CG) - CG) / 2, y, n, cols, t_in, steps=steps, w=CW, gap=CG, **k))

    # ================================================================ A  84.1 million members: lines 39-40
    ax, ay = ctx.st(4, 0)
    x0 = X - 1750
    t84, t_two, t8 = W(39, "eighty-four"), W(40, "two"), W(40, "eight")
    head(f"PAID MEMBERS AT FISCAL YEAR END  ·  {F.SRC_K}", x0, ay - 700, L(39) - 0.6, align="left")
    n84 = add(Num(x0, ay - 300, 450, F.PAID[2026] / 1e6, t84, dur=0.01, decimals=1, suffix="M", align="left", hit=0.3, spin_from=L(39) - 0.6))
    add(Txt("PAID MEMBERS", x0 + n84.width(res) + 80, ay - 440, 150, W(39, "paid") - 0.05, align="left", track=0.06))
    add(Txt(f"END OF {F.FY}", x0 + n84.width(res) + 80, ay - 300, 112, t84 + 0.2, rgb=GREY, align="left", track=0.06))
    ys = {2026: ay - 5, 2025: ay + 295, 2024: ay + 595}                         # the newest year on top, under the number
    r26 = row(x0, ys[2026], m26, L(39) - 0.6, [dict(a=0, b=m26, state="member", t=L(39) - 0.1, dur=1.3),
                                                dict(a=m24, b=m26, state="paid", t=t8 - 0.15, dur=0.3)])
    row(x0, ys[2025], m25, t_two - 0.05, [dict(a=0, b=m25, state="member", t=t_two + 0.1, dur=0.45, sfx=False),
                                          dict(a=m24, b=m25, state="paid", t=t8 - 0.2, dur=0.2, sfx=False)])
    row(x0, ys[2024], m24, t_two - 0.15, [dict(a=0, b=m24, state="member", t=t_two, dur=0.45)])
    for yr, tt in ((2026, L(39) + 0.3), (2025, t_two), (2024, t_two - 0.1)):
        lab = add(Txt(str(yr), x0, ys[yr] - 85, 135, tt, align="left", track=0.05))
        add(Txt(f"{F.PAID[yr] / 1e6:.1f}M", x0 + lab.width(res) + 50, ys[yr] - 85, 135, tt + 0.1, rgb=GREY, align="left", track=0.05))
    xe, xn = r26.edge_x(m24), r26.edge_x(m26)
    add(Rule((xe - CG / 2, ys[2026] - 75), (xe - CG / 2, ys[2024] + 75), W(40, "added") - 0.15, dur=0.4, width=8, rgb=GREY, dash=(26, 20)))
    n79 = add(Num(X + 1750, ay - 330, 330, F.new_members / 1e6, t8, dur=0.01, decimals=1, prefix="+", suffix="M", rgb=RED, align="right", hit=0.3,
                  spin_from=t_two))
    add(Txt(f"SINCE THE END OF FISCAL 2024", X + 1750, ay - 195, 105, t8 + 0.2, rgb=GREY, align="right", track=0.06))
    add(PenMark("ellipse", (xe + xn) / 2, ys[2026], (xn - xe) + 210, 270, t_in=t8 + 0.3, dur=0.45, width=13, seed=4, rot=-2, rgb=RED))
    note("ONE CARD = 4 MILLION PAID MEMBERS  ·  CARDS: ILLUSTRATION", x0, ay + 765, L(39) + 0.5, align="left")
    frame(L(39) + 0.5, X - 40, ay, SW, SH, rot=0.2, light=(X - 900, ay - 100), radius=2600)
    frame(t84 + 0.45, X - 80, ay, SW, SH, zoom=Z * 1.03, rot=0.1, light=(X - 1000, ay - 250), radius=2300)
    frame(t_two + 0.5, X + 20, ay + 10, SW, SH, zoom=Z * 1.02, rot=-0.1, light=(X - 200, ay + 300), radius=2700)
    frame(t8 + 0.35, X + 90, ay + 10, SW, SH, zoom=Z * 1.05, rot=-0.2, light=(xe + 100, ay + 100), radius=2100, strength=0.45)
    frame(E(40), X + 110, ay + 10, SW, SH, zoom=Z * 1.06, rot=-0.3, light=(xe + 100, ay + 100), radius=2100, strength=0.45)

    # ================================================================ B  what the card costs: lines 41-43
    bx, by = ctx.st(4, 1)
    t_g, t65, t_e, t130 = W(41, "Gold"), W(41, "sixty-five"), W(41, "Executive"), W(41, "one hundred")
    assert (F.GOLD, F.EXEC) == (65, 130)
    head(f"US MEMBERSHIP FEES  ·  PER YEAR  ·  SINCE {F.FEE_DATE}", X - 1750, by - 665, L(41) - 0.1, align="left")
    gx, ex_, cy_, cw = X - 1180, X + 60, by - 235, 1100
    ch_ = cw / 1.586
    for xx, tt in ((gx, t_g), (ex_, t_e)):
        add(Panel(xx, cy_, cw, ch_, L(41) - 0.4, rgb=GREY, dash=(46, 34), fill=False, stroke=10, radius=50, t_out=tt - 0.15, sfx=False))
    add(MemberCard(gx, cy_, cw, t_g - 0.1, rot=-2.0, tier="GOLD STAR"))
    add(MemberCard(ex_, cy_, cw, t_e - 0.1, rot=1.5, tier="EXECUTIVE", dark=True))
    tgy = by + 385
    add(PriceTag(gx + 250, tgy, 620, 470, t65 - 0.1, big=f"${F.GOLD}", top="PER YEAR  ·  US", rot=3))
    add(PriceTag(ex_ + 250, tgy, 620, 470, t130 - 0.1, big=f"${F.EXEC}", top="PER YEAR  ·  US", rot=-2.5))
    note("ILLUSTRATION", gx - cw / 2 + 10, by + 250, t_g + 0.3, align="left")
    # line 42: what a fee has to pay for: nothing on a pallet, nothing on a shelf
    t_pure, t_prod, t_shelf = W(42, "pure"), W(42, "product"), W(42, "shelf")
    t_go = L(43) - 0.15                                                         # the right column is re-dressed for line 43
    rc = X + 1280
    hd = add(Txt("WHAT A FEE HAS TO PAY FOR", rc, by - 560, 108, t_pure - 0.15, rgb=GREY, track=0.07, max_w=1020, t_out=t_go))
    for j in range(4):                                                          # an empty pallet: four dashed cartons
        bl = rc - 240 + (j % 2) * 250
        bt = by - 470 + (j // 2) * 185
        add(Block(bl, bt, bl + 230, bt + 165, t_pure + 0.05 * j, rgb=GREY, dash=(26, 20), width=8, radius=12, t_out=t_go))
    add(Rule((rc - 300, by - 78), (rc + 300, by - 78), t_pure, dur=0.3, width=18, rgb=G3, t_out=t_go))
    add(Txt("NO PRODUCT", rc, by + 75, 150, t_prod - 0.05, track=0.06, t_out=t_go))
    add(Block(rc - 330, by + 180, rc + 330, by + 520, t_pure + 0.25, rgb=GREY, dash=(26, 20), width=8, radius=6, t_out=t_go))     # an empty shelf
    add(Rule((rc - 330, by + 350), (rc + 330, by + 350), t_pure + 0.35, dur=0.3, width=8, rgb=GREY, dash=(26, 20), t_out=t_go))
    add(Txt("NO SHELF", rc, by + 690, 150, t_shelf - 0.05, track=0.06, t_out=t_go))
    # line 43: paid first; the cart is still empty
    t_up, t_bef, t_single = W(43, "up front"), W(43, "before"), W(43, "single")
    add(Tag("PAID FIRST", rc, by - 640, 135, t_up - 0.05, rgb=RED))
    add(Arrow((ex_ + cw / 2 + 40, by - 250), (rc - 440, by - 250), t_up + 0.15, dur=0.4, width=18, head=90, rgb=RED))
    add(Cart(rc + 30, by - 130, 760, t_bef - 0.2, dur=0.6, rgb=WHITE, width=17))
    add(Txt("THE CART: STILL EMPTY", rc, by + 420, 125, t_single - 0.05, rgb=GREY, track=0.06, max_w=1020))
    frame(L(41) + 0.75, X - 500, by - 10, SW, SH, zoom=Z * 1.08, rot=-0.2, light=(gx, cy_), radius=2100)
    frame(t65 + 0.4, X - 520, by, SW, SH, zoom=Z * 1.1, rot=-0.3, light=(gx + 150, by + 150), radius=1800, strength=0.45)
    frame(t_e + 0.35, X - 440, by, SW, SH, zoom=Z * 1.1, rot=0.0, light=(ex_, cy_), radius=1900, strength=0.45)
    frame(t130 + 0.45, X - 400, by, SW, SH, zoom=Z * 1.1, rot=0.2, light=(ex_ + 150, by + 150), radius=1800, strength=0.45)
    frame(t_pure + 0.35, X + 60, by, SW, SH, zoom=Z * 1.0, rot=0.1, light=(rc - 250, by - 150), radius=2300)
    frame(t_prod + 0.4, X + 90, by, SW, SH, zoom=Z * 1.03, rot=0.0, light=(rc, by - 250), radius=1600, strength=0.45)
    frame(t_shelf + 0.4, X + 100, by + 20, SW, SH, zoom=Z * 1.04, rot=-0.1, light=(rc, by + 380), radius=1600, strength=0.45)
    frame(t_up + 0.45, X + 60, by, SW, SH, zoom=Z * 1.02, rot=0.1, light=(X + 500, by - 250), radius=2300)
    frame(E(43) - 0.3, X + 110, by, SW, SH, zoom=Z * 1.05, rot=0.2, light=(rc, by - 50), radius=1800, strength=0.45)

    # ================================================================ C  they renew: lines 44-45
    cx, cy = ctx.st(4, 2)
    t_in_, t92, t_pay, t90 = W(44, "In"), W(44, "ninety-two"), W(44, "pay"), W(45, "ninety")
    us, world = F.RENEW_US_CA * 100, F.RENEW_WORLD * 100
    assert (round(us, 1), round(world, 1)) == (92.3, 89.8)
    gcx, gcy = X - 880, cy + 45
    head("MEMBERSHIP RENEWAL  ·  100 CARDS = 100 MEMBERS", gcx - 849, cy - 700, L(44) - 0.1, align="left")
    grid = add(Cards(gcx, gcy, 100, 10, L(44) - 0.6, w=150, gap=22, steps=[
        dict(a=0, b=100, state="member", t=L(44) - 0.5, dur=0.6, sfx=False),
        dict(a=0, b=us, state="paid", t=t92 - 0.55, dur=1.5),
        dict(a=us, b=100, state="out", t=t_pay + 0.1, dur=0.4)]))
    nx = X + 170
    add(Txt("US & CANADA", nx, cy - 480, 175, t_in_ - 0.05, align="left", track=0.06))
    n92 = add(Num(nx, cy - 70, 500, us, t92, dur=0.01, decimals=1, suffix="%", align="left", hit=0.35, spin_from=t_in_ - 0.05))
    add(PenMark("underline", nx + n92.width(res) / 2, cy - 10, n92.width(res), 30, t_in=t92 + 0.35, dur=0.4, width=15, seed=5, rgb=RED))
    add(Txt("RENEWAL RATE", nx, cy + 135, 140, t_pay - 0.1, rgb=GREY, align="left", track=0.07))
    note(f"{F.SRC_K}  ·  CARDS: ILLUSTRATION", gcx - 849, cy + 760, t92 + 0.5, align="left")
    # line 45: worldwide
    scx, scy = nx + 340, cy + 480
    add(Cards(scx, scy, 100, 10, L(45) - 0.25, w=60, gap=9, steps=[
        dict(a=0, b=100, state="member", t=L(45) - 0.15, dur=0.3, sfx=False),
        dict(a=0, b=world, state="paid", t=t90 - 0.45, dur=0.6),
        dict(a=world, b=100, state="out", t=t90 + 0.2, dur=0.2, sfx=False)]))
    add(Txt("WORLDWIDE", nx + 790, cy + 400, 150, L(45) + 0.05, align="left", track=0.06))
    add(Num(nx + 790, cy + 690, 300, world, t90, dur=0.01, decimals=1, suffix="%", align="left", hit=0.25, spin_from=L(45) + 0.05))
    frame(L(44) + 0.5, X - 40, cy, SW, SH, rot=-0.2, light=(gcx, gcy), radius=2400)
    frame(t_in_ + 0.5, X, cy, SW, SH, zoom=Z * 1.02, rot=-0.1, light=(gcx + 300, gcy - 100), radius=2500)
    frame(t92 + 0.45, X + 70, cy, SW, SH, zoom=Z * 1.04, rot=0.1, light=(nx + 500, cy - 200), radius=2100, strength=0.45)
    frame(E(44) - 0.1, X + 80, cy + 10, SW, SH, zoom=Z * 1.05, rot=0.2, light=(nx + 400, cy - 100), radius=2200, strength=0.45)
    frame(t90 + 0.3, X + 120, cy + 30, SW, SH, zoom=Z * 1.04, rot=0.0, light=(nx + 700, cy + 480), radius=1700, strength=0.45)
    frame(E(45) - 0.25, X + 130, cy + 30, SW, SH, zoom=Z * 1.05, rot=-0.1, light=(nx + 700, cy + 480), radius=1700, strength=0.45)

    # ================================================================ D  the upgrade: lines 46-47
    dx, dy = ctx.st(4, 3)
    t_upg, t_half, t_exec = W(46, "upgrade"), W(46, "half"), W(46, "Executive")
    t_those, t34, t_sales = W(47, "those"), W(47, "three quarters"), W(47, "sales")
    mex = F.EXEC_MEMBERS / UNIT
    assert round(F.exec_member_share * 100) == 50 and f"{F.EXEC_SALES_SHARE * 100:.1f}" == "75.2"
    cols = int(-(-m26 // 1))
    roww = cols * (CW + CG) - CG
    rx0 = X - (m26 * (CW + CG) - CG) / 2                                        # the row, centred on the aisle
    ry = dy - 545
    mrow = row(rx0, ry, m26, L(46) - 0.6, [dict(a=0, b=m26, state="member", t=L(46) - 0.5, dur=0.5, sfx=False),
                                           dict(a=0, b=mex, state="exec", t=t_half - 0.35, dur=0.7)])
    rx1, rxh = mrow.edge_x(m26), mrow.edge_x(mex)
    add(Txt(f"{F.PAID[2026] / 1e6:.1f}M PAID MEMBERS  ·  END OF {F.FY}  ·  ONE CARD = 4 MILLION", rx0, dy - 690, 110, L(46) - 0.1, rgb=GREY, align="left",
            track=0.07))
    for xx, tt in ((rx0, t_half - 0.3), (rxh, t_half + 0.3)):                    # a bracket under the half that goes dark
        add(Rule((xx, ry + 75), (xx, ry + 135), tt, dur=0.15, width=9, rgb=WHITE))
    add(Rule((rx0, ry + 135), (rxh, ry + 135), t_half - 0.3, dur=0.6, width=9, rgb=WHITE))
    n42 = add(Num(rx0 + 70, dy - 60, 300, F.EXEC_MEMBERS / 1e6, t_half + 0.25, dur=0.01, decimals=1, suffix="M", align="left", hit=0.25, spin_from=t_upg))
    tg = add(Tag("EXECUTIVE", rx0 + n42.width(res) + 130, dy - 228, 122, t_exec - 0.05, rgb=RED, align="left"))
    add(Txt("MEMBERS", rx0 + n42.width(res) + 130 + tg.width(res) + 40, dy - 96, 122, t_exec + 0.1, align="left", track=0.06))
    add(MemberCard(X + 1310, dy - 160, 720, t_upg - 0.1, rot=3, tier="EXECUTIVE", dark=True))
    # line 47: half the members, three quarters of the sales
    by0, by1 = dy + 260, dy + 480
    BW = rx1 - rx0
    x34 = rx0 + BW * F.EXEC_SALES_SHARE
    add(Block(rx0, by0, rx1, by1, L(47) - 0.3, rgb=GREY, dash=(34, 26), width=8, radius=10, t_out=t_sales + 0.4))
    add(Quad([(rx0, ry + 150), (rxh, ry + 150), (x34 - 8, by0 - 14), (rx0, by0 - 14)], t_those + 0.1, dur=0.9, rgb=WHITE, alpha=0.11, edge=8, sfx=True))
    add(Block(rx0, by0, x34 - 8, by1, t34 - 0.4, dur=0.7, rgb=WHITE, radius=10))
    add(Block(x34 + 8, by0, rx1, by1, t_sales, dur=0.4, rgb=G3, radius=10, glow=False))
    add(Txt("SALES TO EXECUTIVE MEMBERS", rx0 + 70, by1 - 68, 150, t34 + 0.1, rgb=PAPER_INK, align="left", shadow=False, track=0.06))
    add(Txt("THE REST", (x34 + rx1) / 2, by1 - 72, 125, t_sales + 0.2, track=0.06))
    n75 = add(Num(rx0, dy + 765, 330, F.EXEC_SALES_SHARE * 100, t34, dur=0.01, decimals=1, suffix="%", align="left", hit=0.35, spin_from=t_those + 0.1))
    add(Txt("OF COSTCO'S SALES", rx0 + n75.width(res) + 70, dy + 650, 140, t_sales - 0.05, align="left", track=0.06))
    note(f"{F.FY}  ·  {F.SRC_K}  ·  CARDS: ILLUSTRATION", rx0 + n75.width(res) + 70, dy + 765, t_sales + 0.2, size=96, align="left")
    frame(L(46) + 0.5, X + 30, dy - 20, SW, SH, rot=0.2, light=(X + 700, dy - 250), radius=2600)
    frame(t_half + 0.45, X - 70, dy - 30, SW, SH, zoom=Z * 1.04, rot=0.0, light=(rx0 + 850, dy - 350), radius=2000, strength=0.45)
    frame(E(46) - 0.2, X - 60, dy - 30, SW, SH, zoom=Z * 1.05, rot=-0.1, light=(rx0 + 950, dy - 300), radius=2100, strength=0.45)
    frame(t_those + 0.7, X - 20, dy, SW, SH, zoom=Z * 1.01, rot=0.0, light=(X - 500, dy - 20), radius=2500)
    frame(t34 + 0.45, X - 70, dy + 10, SW, SH, zoom=Z * 1.03, rot=0.2, light=(rx0 + 1100, dy + 420), radius=2100, strength=0.45)
    frame(E(47) - 0.3, X - 80, dy + 10, SW, SH, zoom=Z * 1.04, rot=0.3, light=(rx0 + 1100, dy + 420), radius=2100, strength=0.45)

    # ================================================================ E  the fee goes up: lines 48-50
    ex, ey = ctx.st(4, 4)
    t_ren, t_raise = W(48, "renew"), W(48, "raise")
    t_sep, t_gold, t60, t65b = W(49, "September"), W(49, "Gold"), W(49, "sixty dollars"), W(49, "sixty-five")
    t120, t130b, t_paid = W(50, "one twenty"), W(50, "one thirty"), W(50, "paid")
    assert (F.GOLD_OLD, F.GOLD, F.EXEC_OLD, F.EXEC) == (60, 65, 120, 130)
    # line 48: why it can: the renewals of station C, as ten cards
    sx0, sy = X - 1750, ey - 545
    add(Txt(f"RENEWAL RATE {us:.1f}%  ·  US & CANADA", sx0, sy - 95, 112, t_ren - 0.1, rgb=GREY, align="left", track=0.07))
    cols10 = 10
    add(Cards(sx0 + (cols10 * (CW + CG) - CG) / 2, sy, 10, cols10, L(48) - 0.6, w=CW, gap=CG, steps=[
        dict(a=0, b=10, state="member", t=L(48) - 0.5, dur=0.3, sfx=False),
        dict(a=0, b=us / 10, state="paid", t=t_ren - 0.2, dur=0.7),
        dict(a=us / 10, b=10, state="out", t=t_ren + 0.6, dur=0.1, sfx=False)]))
    gxc, exc = X - 960, X + 860
    oy, ny_ = ey + 265, ey - 140
    olds, news = {}, {}
    for key, c0, name, old, new_, t_old, t_strike, t_new in (("g", gxc, "GOLD STAR", F.GOLD_OLD, F.GOLD, t_raise - 0.45, t60 + 0.25, t65b),
                                                           ("e", exc, "EXECUTIVE", F.EXEC_OLD, F.EXEC, t_raise - 0.3, t120 + 0.25, t130b)):
        add(PriceTag(c0 - 280, oy, 600, 480, t_old, big=f"${old}", top=name, rot=-3, band=G3, big_rgb=(96, 92, 88)))
        add(PenMark("strike", c0 - 280, oy + 50, 470, 70, t_in=t_strike, dur=0.3, width=20, seed=3 + len(key), rot=-8, rgb=RED))
        add(PriceTag(c0 + 290, ny_, 720, 540, t_new - 0.1, big=f"${new_}", top=name, rot=3))
        add(PenMark("arrow", c0 - 215, ey - 105, 330, 80, t_in=t_strike + 0.1, dur=0.4, width=14, seed=7, rot=-40, rgb=RED))
    add(Arrow((X - 20, ey + 520), (X - 20, ey - 330), t_raise - 0.15, dur=0.6, width=28, head=140, rgb=RED))
    add(Txt("THE FEE", X - 20, ey + 690, 160, t_raise + 0.1, track=0.08))
    add(Tag(f"FEE INCREASE  ·  {F.FEE_DATE}", X + 1620, ey - 730, 125, t_sep + 0.05, rgb=WHITE, align="right"))
    add(Stamp("PAID", gxc + 610, ny_ + 290, 130, rot=-9, t_in=t_paid, rgb=RED))
    add(Stamp("PAID", exc + 610, ny_ + 290, 130, rot=-6, t_in=t_paid + 0.18, rgb=RED, shake=False))
    note("US FEES PER YEAR  ·  PRICE SIGNS: ILLUSTRATION", X - 1750, ey + 760, t_raise + 0.4, align="left")
    frame(L(48) + 0.5, X - 120, ey - 30, SW, SH, rot=-0.2, light=(X - 900, ey - 520), radius=2200)
    frame(t_raise + 0.35, X, ey, SW, SH, zoom=Z * 1.02, rot=0.0, light=(X - 20, ey + 100), radius=2700)
    frame(t_gold + 0.35, X - 180, ey + 10, SW, SH, zoom=Z * 1.04, rot=0.2, light=(gxc, ey + 100), radius=1900, strength=0.45)
    frame(t65b + 0.4, X - 190, ey, SW, SH, zoom=Z * 1.06, rot=0.3, light=(gxc + 250, ny_), radius=1800, strength=0.45)
    frame(L(50) + 0.65, X + 180, ey + 10, SW, SH, zoom=Z * 1.04, rot=-0.1, light=(exc, ey + 100), radius=1900, strength=0.45)
    frame(t130b + 0.4, X + 190, ey, SW, SH, zoom=Z * 1.06, rot=-0.2, light=(exc + 250, ny_), radius=1800, strength=0.45)
    frame(t_paid + 0.45, X + 40, ey, SW, SH, zoom=Z * 1.02, rot=0.1, light=(X, ey - 100), radius=2700)

    # ================================================================ F  income known a year ahead: lines 51-53
    fx, fy = ctx.st(4, 5)
    t_fee, t11, t59 = W(51, "fee"), W(51, "eleven"), W(51, "five point")
    t_knows, t_year, t_hf = W(52, "knows"), W(52, "year"), W(52, "half")
    t_card, t_prices, t_fly = W(53, "card"), W(53, "prices"), W(53, "flywheel")
    t_sw = E(52)                                                                # the station is re-dressed for line 53
    assert round(F.fee_growth * 100) == 11 and (f"{F.FEES_25 / 1e9:.1f}", f"{F.FEES / 1e9:.1f}") == ("5.3", "5.9")
    hd = head(f"MEMBERSHIP FEE INCOME  ·  ONE BOX = $1 BILLION  ·  {F.SRC_R}", X - 1750, fy - 715, L(51) - 0.2, align="left")
    hd.t_out = t_sw
    base = fy + 470
    xa, xb = X - 1390, X - 520
    pa = add(Boxes(xa, base, F.FEES_25 / 1e9, cols=2, box_w=300, box_h=215, gap=22, t_in=L(51) - 0.5, dur=0.5, rgb=G1, t_out=t_sw, sfx=False))
    pb = add(Boxes(xb, base, F.FEES / 1e9, cols=2, box_w=300, box_h=215, gap=22, t_in=t_fee - 0.2, dur=0.9, rgb=RED, t_out=t_sw, sfx=False))
    for dt in (-0.2, 0.25, 0.7):                                                # final stage: three pops instead of six in one second
        film.cue("pop", t_fee + dt, 0.4)
    add(Txt("FISCAL 2025", xa, pa.top_y - 300, 118, L(51) - 0.3, rgb=GREY, track=0.06, t_out=t_sw))
    add(Num(xa, pa.top_y - 60, 230, F.FEES_25 / 1e9, L(51) - 0.2, dur=0.01, decimals=1, prefix="$", suffix="B", rgb=G1, t_out=t_sw, sfx=False))
    add(Txt(F.FY, xb, pa.top_y - 300, 118, t_fee - 0.1, rgb=GREY, track=0.06, t_out=t_sw))
    add(Num(xb, pa.top_y - 60, 260, F.FEES / 1e9, t59, dur=0.01, decimals=1, prefix="$", suffix="B", rgb=RED, hit=0.3, spin_from=t_fee - 0.1, t_out=t_sw))
    gx11 = X - 80
    add(Num(gx11, fy + 290, 340, F.fee_growth * 100, t11, dur=0.01, prefix="+", suffix="%", align="left", hit=0.3, t_out=t_sw))
    add(Txt("IN ONE YEAR", gx11 + 10, fy + 430, 110, t11 + 0.25, rgb=GREY, align="left", track=0.07, t_out=t_sw))
    # line 52: half of the operating profit, known on day one
    rx, ry_, rr = X + 1180, fy - 190, 390
    assert round(F.fee_share_op * 100) == 51
    add(Donut(rx, ry_, rr, F.fee_share_op, t_knows - 0.3, t_hf - 0.3, dur=0.8, rgb=RED, t_out=t_sw))
    add(Num(rx + 10, ry_ + 90, 270, F.fee_share_op * 100, t_hf + 0.2, dur=0.01, prefix="≈ ", suffix="%", hit=0.3, spin_from=t_knows - 0.3, t_out=t_sw))
    add(Txt(f"OF OPERATING PROFIT  ·  {F.FY}", rx, ry_ + rr + 205, 110, W(52, "operating"), track=0.06, max_w=1280, t_out=t_sw))
    add(Arrow((xb + 420, ry_), (rx - rr - 170, ry_), t_knows - 0.1, dur=0.5, width=18, head=90, rgb=RED, t_out=t_sw))
    lx0, lx1, ly = X + 560, X + 1780, fy + 560
    add(Rule((lx0, ly), (lx1, ly), t_year - 0.4, dur=0.9, width=12, rgb=GREY, t_out=t_sw))
    for m in range(13):
        xx = lx0 + (lx1 - lx0) * m / 12
        add(Rule((xx, ly - (46 if m in (0, 12) else 28)), (xx, ly + (46 if m in (0, 12) else 28)), t_year - 0.4 + 0.07 * m, dur=0.1, width=9, rgb=GREY, t_out=t_sw))
    add(Block(lx0 - 34, ly - 34, lx0 + 34, ly + 34, t_year - 0.4, dur=0.15, rgb=RED, radius=34, t_out=t_sw))
    add(Txt("DAY 1: FEE PAID", lx0 - 30, ly + 175, 112, t_year - 0.2, align="left", track=0.06, t_out=t_sw))
    add(Txt("12 MONTHS", lx1, ly + 175, 112, t_year + 0.5, rgb=GREY, align="right", track=0.06, t_out=t_sw))
    # line 53: the card only sells while prices are low; that takes a wheel
    kx, pxx, wx, oy3 = X - 1200, X - 60, X + 1180, fy - 40
    add(MemberCard(kx, oy3, 960, t_card - 0.1, rot=-2.0))
    note("ILLUSTRATION OF A CARD", kx, oy3 + 960 / 1.586 / 2 + 140, t_card + 0.3)
    add(Arrow((kx + 560, oy3), (pxx - 400, oy3), t_prices - 0.45, dur=0.4, width=18, head=90, rgb=WHITE))
    add(Txt("NEEDS", (kx + 560 + pxx - 400) / 2, oy3 - 60, 100, t_prices - 0.3, rgb=GREY, track=0.08))
    add(PriceTag(pxx, oy3, 640, 540, t_prices - 0.15, big="LOW", small="PRICES", top="ON THE SHELF", rot=2))
    add(Arrow((pxx + 400, oy3), (wx - 560, oy3), t_fly - 0.6, dur=0.4, width=18, head=90, rgb=WHITE))
    add(Txt("NEEDS", (pxx + 400 + wx - 560) / 2, oy3 - 60, 100, t_fly - 0.45, rgb=GREY, track=0.08))
    add(Wheel(wx, oy3, 400, stages=[dict(t=t_fly + 9, t_arc=t_fly + 9) for _ in range(4)], t_in=t_fly - 0.3, labels=False,
              spin=[(t_fly - 0.3, 0), (t_fly + 0.1, 150), (t_fly + 0.8, 260)]))
    frame(L(51) + 0.5, X - 260, fy, SW, SH, rot=0.2, light=(xa + 200, fy), radius=2400)
    frame(t11 + 0.4, X - 300, fy + 10, SW, SH, zoom=Z * 1.04, rot=0.1, light=(X - 300, fy + 100), radius=2300)
    frame(t59 + 0.4, X - 320, fy, SW, SH, zoom=Z * 1.06, rot=-0.1, light=(xb, fy - 100), radius=1900, strength=0.45)
    frame(E(51) - 0.2, X - 310, fy, SW, SH, zoom=Z * 1.07, rot=-0.2, light=(xb, fy - 100), radius=1900, strength=0.45)
    frame(t_knows + 0.7, X + 160, fy, SW, SH, zoom=Z * 1.0, rot=0.0, light=(rx - 400, fy - 100), radius=2400)
    frame(t_hf + 0.4, X + 190, fy + 10, SW, SH, zoom=Z * 1.02, rot=0.2, light=(rx, ry_ + 100), radius=1800, strength=0.45)
    frame(E(52) - 0.3, X + 200, fy + 10, SW, SH, zoom=Z * 1.03, rot=0.3, light=(rx, ry_ + 200), radius=1900, strength=0.45)
    frame(L(53) + 0.5, X - 200, fy, SW, SH, zoom=Z * 1.02, rot=0.0, light=(kx, oy3), radius=2200)
    frame(t_prices + 0.7, X - 40, fy, SW, SH, zoom=Z * 1.03, rot=-0.1, light=(pxx, oy3), radius=2100)
    frame(t_fly + 0.3, X + 150, fy, SW, SH, zoom=Z * 1.04, rot=-0.2, light=(wx - 200, oy3), radius=2100, strength=0.45)
    frame(E(53) + 0.1, X + 190, fy, SW, SH, zoom=Z * 1.05, rot=-0.3, light=(wx - 100, oy3), radius=2100, strength=0.45)
