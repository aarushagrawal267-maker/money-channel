"""Chapter 6  WHAT IT MEANS FOR YOU  (lines 67-78, 5:41-6:41).  Region 6, bottom left of the board, under chapter 1.
Lines 79-80 (the pull-back over the whole board) belong to chapters/finale.py.

Stations (ctx.st(6, col, row)), in the order the camera visits them (in from the right, a snake leftwards):
    A (2,0)  lines 67-68  lesson 1: one mile coin "= ?¢"; a boarding pass priced $250 OR 25,000 MILES; the answer 1¢ lands
    B (2,1)  lines 69-71  the same pass repriced (25,000 struck, 35,000 in red); the coin loses a 29 % wedge: 0.71¢, −29%
    C (1,1)  lines 72-73  the airline prints mile coins, and they shrink; a hoard struck out; EARN -> SPEND -> a pass
    D (1,0)  lines 74-75  lesson 2: a drawn card, $95 annual fee, $1 -> 1 mile; $9,500 and a spending bar whose 1 % sliver
                          (9,500 miles x 1¢) is the fee
    E (0,0)  lines 76-77  $2,000 x 20 %: twenty red blocks of $20 ($400 interest) over one gold block ($20 of miles)
    F (0,1)  line 78      P09 (card tap) -> YOUR BANK -> THE AIRLINE (the gold stream); everything in the LEFT two thirds
                          of the frame: from here to the end the right third stays calm for YouTube's end-screen cards
Every worked example carries an EXAMPLE tag (top right of its station). Every number comes from ctx.F (facts.py,
"traveller maths"). Nothing here may be added after E(78) + 0.4.
"""
import kit
from kit import Coins, Flow, Node, Num, Tag, Txt
from engine import PenMark, Print

from items import Arrow, Block, PayCard, PieCoin, Rule, Ticket, Units


def build(film, doc, ctx):
    L, E, W, S, F = ctx.L, ctx.E, ctx.W, ctx.S, ctx.F
    add, frame, head, note = ctx.add, ctx.frame, ctx.head, ctx.note
    GOLD, RED = ctx.GOLD, ctx.RED
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    DIM = kit.shade_of(GOLD, 0.7)

    def lesson(n, title, x, y, t):
        """LESSON n tag + the station's header line, left-aligned at x (y = the station centre)."""
        tg = add(Tag(f"LESSON {n}", x, y - 775, 112, t, rgb=GOLD, align="left"))
        head(title, x + tg.width(res) + 70, y - 668, t + 0.1, align="left")

    def example(x, y, t, rot=0.0):
        add(Tag("EXAMPLE", x + 1560, y - 775, 112, t, rot=rot, rgb=S.ink, text_rgb=kit.NAVY, sfx=False))

    assert F.cpm == 1.0 and round(F.cpm_new, 2) == 0.71 and round(F.loss * 100) == 29
    fare, miles, miles_new = f"${F.FARE}", f"{F.MILES:,} MILES", f"{F.MILES_NEW:,} MILES"

    # ================================================================ A  what is one mile worth: lines 67-68
    ax, ay = ctx.st(6, 2, 0)
    lesson(1, "THE VALUE OF ONE MILE", ax - 1750, ay, L(67) - 0.7)
    cnx, cny, cr = ax - 1410, ay - 10, 340
    add(PieCoin(cnx, cny, cr, L(67) - 0.7))
    add(Txt("1 MILE", cnx, cny + cr + 165, 140, L(67) - 0.5, rgb=S.mute, track=0.07))
    add(Txt("=", ax - 900, ay + 180, 380, W(67, "mile") - 0.1, rgb=S.mute))
    t1c = W(68, "one")
    add(Num(ax - 740, ay + 250, 700, F.cpm, t1c, dur=0.01, suffix="¢", rgb=GOLD, align="left", hit=0.4, spin_from=W(67, "mile")))
    t_say, t250, t25k = W(67, "Say"), W(67, "two"), W(67, "twenty-five")
    example(ax, ay, t_say, rot=1.2)
    TW, TH = 1460, 800                                                        # the boarding pass (stations A and B)
    f_or = -0.455 + (kit.text_width(res, fare, 330, "cond", 0.03) + 55) / TW
    tk = add(Ticket(ax + 1060, ay + 10, TW, TH, t_say - 0.05, rot=1.2, lines=[
        dict(text="ONE FLIGHT", fx=-0.455, fy=-0.2, size=115, rgb=S.mute, t=t_say + 0.15, track=0.08),
        dict(text=fare, fx=-0.455, fy=0.105, size=330, t=t250),
        dict(text="OR", fx=f_or, fy=0.1, size=135, rgb=S.mute, t=W(67, "or")),
        dict(text=miles, fx=-0.455, fy=0.385, size=235, rgb=GOLD, t=t25k, max_w=930)]))
    add(Txt(f"{fare} ÷ {miles}", ax - 740, ay + 600, 165, L(68) + 0.05, rgb=S.mute, align="left", track=0.06))
    frame(L(67) + 0.45, ax + 50, ay, SW, SH, rot=0.3, light=(cnx + 500, cny), radius=2300)
    frame(W(67, "worth") + 0.4, ax + 20, ay, SW, SH, zoom=Z * 1.02, rot=0.2, light=(cnx + 500, cny), radius=2100)
    frame(t250 + 0.25, ax + 40, ay, SW, SH, zoom=Z * 1.03, rot=0.0, light=(tk.x - 150, tk.y), radius=2000, strength=0.45)
    frame(E(67) - 0.1, ax + 45, ay + 5, SW, SH, zoom=Z * 1.04, rot=-0.1, light=(tk.x - 150, tk.y), radius=2000, strength=0.45)
    frame(t1c + 0.3, ax - 30, ay + 10, SW, SH, zoom=Z * 1.06, rot=-0.2, light=(ax - 250, ay + 60), radius=1900, strength=0.5)
    frame(E(68) + 0.0, ax - 35, ay + 15, SW, SH, zoom=Z * 1.07, rot=-0.2, light=(ax - 250, ay + 60), radius=1900, strength=0.5)

    # ================================================================ B  the price moves: lines 69-71
    bx, by = ctx.st(6, 2, 1)
    head("THE AIRLINE REPRICES THE SEAT", bx - 1750, by - 668, L(69) - 0.75, align="left")
    example(bx, by, L(69) - 0.6, rot=-1.0)
    t_raise, t35, t_same = W(69, "raises"), W(69, "thirty-five"), W(69, "Same")
    tb = add(Ticket(bx + 1060, by + 10, TW, TH, L(69) - 0.7, rot=-1.0, lines=[
        dict(text="ONE FLIGHT", fx=-0.455, fy=-0.2, size=115, rgb=S.mute, t=L(69) - 0.6, track=0.08),
        dict(text=fare, fx=-0.455, fy=0.03, size=270, t=L(69) - 0.6),
        dict(text=miles, fx=-0.455, fy=0.205, size=165, rgb=S.mute, t=L(69) - 0.6),
        dict(text=miles_new, fx=-0.455, fy=0.415, size=235, rgb=RED, t=t35, max_w=930)]))
    ow = kit.text_width(res, miles, 165, "cond", 0.03)
    sx, sy = tb.at(-0.455 + ow / 2 / TW, 0.205 - 60 / TH)
    add(PenMark("strike", sx, sy, ow + 70, 40, t_in=t_raise + 0.1, dur=0.3, width=16, seed=5, rot=tb.rot - 2, rgb=RED))
    film.cue("impact", t35, 0.3)
    add(Tag("SAME SEAT", *tb.at(0.2, -0.64), 125, t_same, rot=tb.rot, rgb=GOLD))
    cbx, cby = bx - 1410, by - 10
    t_now, t07, t30 = W(70, "now"), W(70, "seven"), W(71, "thirty")
    coin = add(PieCoin(cbx, cby, cr, L(69) - 0.7, cut=F.loss, t_cut=t07 - 0.1))
    add(Txt("1 MILE", cbx, cby + cr + 165, 140, L(69) - 0.6, rgb=S.mute, track=0.07))
    add(Txt("=", bx - 900, by + 180, 380, L(69) - 0.6, rgb=S.mute))
    add(Txt("1¢", bx - 740, by + 250, 700, L(69) - 0.6, rgb=GOLD, align="left", track=0.03, t_out=L(70) - 0.05))
    add(Num(bx - 740, by + 235, 480, F.cpm_new, t07, dur=0.01, decimals=2, suffix="¢", rgb=RED, align="left", hit=0.4, spin_from=t_now + 0.15,
            spin_rgb=S.mute))
    add(Txt(f"{fare} ÷ {miles_new}", bx - 740, by + 600, 165, t07 + 0.35, rgb=S.mute, align="left", track=0.06))
    wx, wy = coin.wedge_xy(0.7)
    lx, ly = bx - 700, by - 300                                               # the −29% label, up and right of the wedge
    add(Rule((wx + 60, wy - 50), (lx - 60, ly - 110), t30 - 0.15, dur=0.3, width=10, rgb=RED))
    add(Num(lx, ly, 320, -round(F.loss * 100), t30, dur=0.01, rgb=RED, align="left", hit=0.35, fmt=lambda v: f"−{round(F.loss * 100)}%"))
    frame(L(69) + 0.5, bx + 50, by, SW, SH, rot=-0.3, light=(tb.x - 150, tb.y), radius=2200)
    frame(t35 + 0.35, bx + 60, by + 5, SW, SH, zoom=Z * 1.03, rot=-0.1, light=(tb.x - 250, tb.y + 200), radius=1800, strength=0.5)
    frame(E(69) - 0.05, bx + 60, by + 5, SW, SH, zoom=Z * 1.04, rot=0.0, light=(tb.x - 250, tb.y + 100), radius=1900, strength=0.5)
    frame(t07 + 0.3, bx - 20, by + 10, SW, SH, zoom=Z * 1.05, rot=0.2, light=(bx - 500, by + 60), radius=1900, strength=0.5)
    frame(E(70) - 0.05, bx - 30, by + 10, SW, SH, zoom=Z * 1.06, rot=0.2, light=(bx - 500, by + 60), radius=1900, strength=0.5)
    frame(t30 + 0.35, bx - 40, by, SW, SH, zoom=Z * 1.07, rot=0.3, light=(bx - 800, by - 200), radius=1700, strength=0.5)
    frame(W(71, "nobody") + 0.3, bx - 20, by, SW, SH, zoom=Z * 1.05, rot=0.1, light=(bx + 100, by - 50), radius=2600, strength=0.4)
    frame(E(71) - 0.2, bx - 30, by, SW, SH, zoom=Z * 1.05, rot=0.0, light=(bx + 100, by - 50), radius=2600, strength=0.4)

    # ================================================================ C  a currency the airline prints: lines 72-73
    cx, cy = ctx.st(6, 1, 1)
    head("THE AIRLINE'S OWN CURRENCY", cx - 1750, cy - 668, L(72) - 0.75, align="left")
    ny = cy - 270
    mint = add(Node(cx - 1330, ny, 880, 540, L(72) - 0.7, title="AIRLINE", kind="tint", rgb=GOLD))
    t_cur, t_chg = W(72, "currency") - 0.1, W(72, "change")
    rowx, gap, nc = cx + 360, 440, 5
    add(Arrow((mint.x + 460, ny), (rowx - (nc - 1) / 2 * gap - 240, ny), t_cur - 0.1, dur=0.3, width=16, head=70, rgb=GOLD))
    add(Coins(rowx, ny, nc, t_cur, r=175, gap=gap, symbol="M", stagger=0.13, t_out=t_chg))
    add(Coins(rowx, ny, nc, t_chg + 0.2, r=122, gap=gap, symbol="M", rgb=DIM, stagger=0.05, sfx=False))
    add(Arrow((rowx + 2 * gap + 330, ny - 190), (rowx + 2 * gap + 330, ny + 170), W(72, "value") - 0.1, dur=0.35, width=18, head=80, rgb=RED))
    frame(L(72) + 0.5, cx + 40, cy, SW, SH, rot=0.3, light=(mint.x + 300, ny), radius=2300)
    frame(W(72, "prints") + 0.4, cx + 20, cy - 10, SW, SH, zoom=Z * 1.03, rot=0.1, light=(rowx - 200, ny), radius=2300, strength=0.45)
    frame(t_chg + 0.55, cx + 40, cy - 10, SW, SH, zoom=Z * 1.05, rot=0.0, light=(rowx + 300, ny), radius=2100, strength=0.5)
    frame(E(72) - 0.05, cx + 45, cy - 10, SW, SH, zoom=Z * 1.06, rot=-0.1, light=(rowx + 300, ny), radius=2100, strength=0.5)
    # line 73: do not hoard; earn, then spend
    ry = cy + 440
    t_h, t_e, t_s, t_w = W(73, "hoard"), W(73, "Earn"), W(73, "spend"), W(73, "something")
    hx = cx - 1400
    add(Coins(hx, ry + 135, 3, L(73) - 0.2, r=105, gap=228, symbol="M", rgb=DIM, sfx=False))
    add(Coins(hx, ry - 50, 2, L(73) - 0.1, r=105, gap=228, symbol="M", rgb=DIM, sfx=False))
    add(Coins(hx, ry - 235, 1, L(73), r=105, symbol="M", rgb=DIM, sfx=False))
    add(PenMark("strike", hx, ry - 40, 820, 460, t_in=t_h, dur=0.3, width=24, seed=3, rot=-30, rgb=RED))
    add(PenMark("strike", hx, ry - 40, 820, 460, t_in=t_h + 0.18, dur=0.3, width=24, seed=8, rot=30, rgb=RED, sfx=False))
    size = 400
    add(Txt("EARN", cx - 600, ry + 145, size, t_e))
    add(Arrow((cx - 205, ry), (cx + 40, ry), W(73, "then") - 0.05, dur=0.3, width=22, head=95, rgb=S.mute))
    add(Txt("SPEND", cx + 520, ry + 145, size, t_s, rgb=GOLD))
    add(Arrow((cx + 985, ry), (cx + 1130, ry), t_w - 0.25, dur=0.3, width=22, head=95, rgb=S.mute))
    add(Ticket(cx + 1475, ry, 620, 400, t_w - 0.05, rot=2.0, title="BOARDING PASS", lines=[
        dict(text="YOUR", fx=-0.43, fy=0.12, size=112, t=t_w + 0.1), dict(text="TRIP", fx=-0.43, fy=0.38, size=112, t=t_w + 0.1)]))
    film.cue("impact", t_s, 0.3)
    frame(t_h + 0.3, cx - 50, cy + 30, SW, SH, zoom=Z * 1.04, rot=-0.2, light=(hx + 250, ry), radius=1800, strength=0.5)
    frame(t_e + 0.4, cx - 20, cy + 35, SW, SH, zoom=Z * 1.05, rot=-0.1, light=(cx - 500, ry), radius=1800, strength=0.5)
    frame(t_s + 0.4, cx + 40, cy + 35, SW, SH, zoom=Z * 1.06, rot=0.1, light=(cx + 500, ry), radius=1900, strength=0.5)
    frame(E(73) - 0.3, cx + 60, cy + 35, SW, SH, zoom=Z * 1.07, rot=0.2, light=(cx + 900, ry), radius=2000, strength=0.5)

    # ================================================================ D  card rewards are not free: lines 74-75
    dx, dy = ctx.st(6, 1, 0)
    assert round(F.CARD_FEE / (F.cpm / 100)) == 9500
    spend = round(F.CARD_FEE / (F.cpm / 100))
    lesson(2, "REWARDS HAVE A PRICE", dx - 1750, dy, L(74) - 0.75)
    t_say, t95, t_earn = W(74, "Say"), W(74, "ninety-five"), W(74, "earning")
    example(dx, dy, t_say)
    uy = dy - 335                                                             # upper row: the card, its fee, its earn rate
    add(PayCard(dx - 1340, uy, 740, L(74) - 0.7, rot=-4.0))
    add(Txt("ANNUAL FEE", dx - 800, uy - 150, 135, t_say + 0.2, rgb=S.mute, align="left", track=0.07))
    add(Num(dx - 800, uy + 185, 400, F.CARD_FEE, t95, dur=0.01, prefix="$", align="left", hit=0.3, spin_from=t_say + 0.2))
    add(Txt("EARN RATE", dx + 420, uy - 150, 135, t_earn - 0.1, rgb=S.mute, align="left", track=0.07))
    add(Coins(dx + 560, uy + 60, 1, t_earn, r=140, symbol="$", rgb=S.ink))
    add(Arrow((dx + 760, uy + 60), (dx + 1010, uy + 60), W(74, "mile") - 0.15, dur=0.3, width=18, head=80, rgb=S.mute))
    add(Coins(dx + 1220, uy + 60, 1, W(74, "mile"), r=140, symbol="M"))
    frame(L(74) + 0.5, dx - 40, dy - 20, SW, SH, rot=-0.3, light=(dx - 1100, uy), radius=2300)
    frame(t95 + 0.3, dx - 20, dy - 20, SW, SH, zoom=Z * 1.03, rot=-0.1, light=(dx - 700, uy + 50), radius=1900, strength=0.5)
    frame(W(74, "mile") + 0.4, dx + 40, dy - 20, SW, SH, zoom=Z * 1.04, rot=0.1, light=(dx + 880, uy + 50), radius=1900, strength=0.5)
    frame(E(74) - 0.05, dx + 45, dy - 15, SW, SH, zoom=Z * 1.05, rot=0.1, light=(dx + 880, uy + 50), radius=1900, strength=0.5)
    # line 75: the break-even spend, and the 1 % of it that comes back
    t95h, t_cov = W(75, "nine"), W(75, "cover")
    x0, x1, yb = dx - 1700, dx + 1700, dy + 540
    hero = add(Num(x0, dy + 410, 520, spend, t95h, dur=0.01, prefix="$", rgb=GOLD, align="left", hit=0.45, spin_from=L(75) + 0.1))
    hw = kit.text_width(res, f"${spend:,}", 520, "cond", 0.03)
    add(Txt("OF YEARLY SPENDING TO BREAK EVEN", x0 + hw + 90, dy + 410, 150, W(75, "spending") - 0.1, align="left", track=0.05,
            max_w=x1 - x0 - hw - 90))
    add(Block(x0, yb - 55, x1, yb + 55, t_earn + 0.3, rgb=S.mute, dash=(46, 34), width=8, alpha=0.7, t_out=W(75, "takes") + 0.9))
    add(Txt("A YEAR OF SPENDING ON THE CARD", x0, yb - 110, 125, t_earn + 0.4, rgb=S.mute, align="left", track=0.07, t_out=L(75) - 0.85))
    add(Block(x0, yb - 55, x1, yb + 55, W(75, "takes"), dur=1.5, rgb=S.mute, glow=False))
    sl = (x1 - x0) * F.cpm / 100                                              # one cent back per dollar: 1 % of the bar
    add(Block(x0, yb - 95, x0 + sl, yb + 95, t_cov - 0.1, dur=0.3, rgb=GOLD, grow="up", radius=8))
    add(Txt(f"{spend:,} MILES × 1¢ = ${F.CARD_FEE}: THE FEE", x0, yb + 235, 140, t_cov + 0.1, rgb=GOLD, align="left", track=0.05))
    add(PenMark("ellipse", x0 + sl / 2, yb, 300, 330, t_in=t_cov + 0.25, dur=0.4, width=13, seed=7, rot=-4, rgb=RED))
    frame(t95h + 0.35, dx - 20, dy + 20, SW, SH, zoom=Z * 1.04, rot=0.2, light=(x0 + 900, dy + 250), radius=2100, strength=0.5)
    frame(W(75, "spending") + 0.5, dx + 30, dy + 25, SW, SH, zoom=Z * 1.05, rot=0.1, light=(dx + 300, dy + 350), radius=2400, strength=0.45)
    frame(t_cov + 0.4, dx - 60, dy + 35, SW, SH, zoom=Z * 1.06, rot=-0.1, light=(x0 + 500, yb + 60), radius=1700, strength=0.5)
    frame(E(75) - 0.2, dx - 70, dy + 35, SW, SH, zoom=Z * 1.07, rot=-0.2, light=(x0 + 500, yb + 60), radius=1700, strength=0.5)

    # ================================================================ E  carry a balance: lines 76-77
    ex, ey = ctx.st(6, 0, 0)
    assert F.BAL * F.APR == 400 and F.BAL * F.cpm / 100 == 20
    interest, back = round(F.BAL * F.APR), round(F.BAL * F.cpm / 100)
    head("DEBT VS MILES, ONE YEAR", ex - 1750, ey - 668, L(76) - 0.75, align="left")
    example(ex, ey, L(76) - 0.5)
    add(PayCard(ex + 1200, ey - 430, 560, L(76) - 0.65, rot=4.0))
    add(Tag("UNPAID BALANCE", ex + 1200, ey - 335, 100, W(76, "balance"), rot=4.0, rgb=RED))
    x0 = ex - 1700
    t2k, t20p, t400, t20 = W(76, "Two"), W(76, "twenty"), W(76, "four"), W(77, "twenty")
    sz, yl = 300, ey - 300
    parts = [(f"${F.BAL:,}", sz, S.ink, t2k), ("OF DEBT", 150, S.mute, W(76, "debt") - 0.1), ("×", sz, S.mute, t20p - 0.15),
             (f"{F.APR:.0%}", sz, RED, t20p), ("INTEREST", 150, S.mute, W(76, "interest") - 0.1)]
    x = x0
    for k, (txt, s_, rgb, t) in enumerate(parts):
        if k == 0:
            add(Num(x, yl, s_, F.BAL, t, dur=0.01, prefix="$", align="left", hit=0.3, spin_from=L(76) + 0.2))
        else:
            add(Txt(txt, x, yl, s_, t, rgb=rgb, align="left", track=0.04))
        x += kit.text_width(res, txt, s_, "cond", 0.04) + 70
    us, ug = 118, 22
    r1, r2 = ey + 70, ey + 510
    add(Txt("INTEREST FOR THE YEAR", x0, r1 - us / 2 - 45, 125, W(76, "costs") - 0.2, rgb=S.mute, align="left", track=0.07))
    row = add(Units(x0, r1, interest / back, W(76, "costs") - 0.1, s=us, gap=ug, step=0.055, rgb=RED, glyph="block"))
    add(Num(row.right + 110, r1 + 125, 380, interest, t400, dur=0.01, prefix="$", rgb=RED, align="left", hit=0.45, spin_from=W(76, "costs")))
    add(Txt("MILES EARNED ON THAT SPENDING", x0, r2 - 190, 125, L(77) + 0.05, rgb=S.mute, align="left", track=0.07))
    add(Units(x0, r2, 1, t20 - 0.2, s=us, gap=ug, rgb=GOLD, glyph="block"))
    add(Num(x0 + us + 110, r2 + 125, 380, back, t20, dur=0.01, prefix="$", rgb=GOLD, align="left", hit=0.4, spin_from=L(77) + 0.3))
    add(Txt(f"{F.BAL:,} MILES × 1¢", x0 + us + 110 + 620, r2 + 125, 140, t20 + 0.3, rgb=S.mute, align="left", track=0.06))
    note(f"ONE BLOCK = ${back}", ex + 1700, ey + 745, W(76, "costs") + 0.3, size=100, align="right")
    frame(L(76) + 0.5, ex + 40, ey, SW, SH, rot=0.3, light=(x0 + 900, yl - 100), radius=2400)
    frame(t20p + 0.35, ex + 20, ey, SW, SH, zoom=Z * 1.03, rot=0.1, light=(x0 + 1300, yl - 100), radius=2100, strength=0.45)
    frame(t400 + 0.35, ex + 60, ey + 10, SW, SH, zoom=Z * 1.05, rot=-0.1, light=(row.right - 300, r1), radius=2000, strength=0.5)
    frame(E(76) - 0.05, ex + 65, ey + 10, SW, SH, zoom=Z * 1.06, rot=-0.2, light=(row.right - 300, r1), radius=2000, strength=0.5)
    frame(t20 + 0.35, ex - 40, ey + 30, SW, SH, zoom=Z * 1.06, rot=0.1, light=(x0 + 600, r2), radius=1700, strength=0.5)
    frame(E(77) - 0.1, ex - 45, ey + 30, SW, SH, zoom=Z * 1.07, rot=0.2, light=(x0 + 600, r2), radius=1700, strength=0.5)

    # ================================================================ F  who really pays: line 78
    # Everything sits in the LEFT two thirds of the frame (the frame is centred 400 px right of the station): the last
    # 16 s of the film keep the right third calm for the end-screen cards.
    fx, fy = ctx.st(6, 0, 1)
    fcx = fx + 400
    my, nw, nh = fy + 10, 600, 450
    head("FOLLOW THE SWIPE", fx - 1560, fy - 668, L(78) - 0.75, align="left")
    t_best, t_ev, t_sw, t_bank, t_pay = W(78, "best"), W(78, "Every"), W(78, "swipe"), W(78, "bank"), W(78, "pays")
    airline = add(Node(fx + 720, my, nw, nh, L(78) - 0.7, title="THE AIRLINE", kind="tint", rgb=GOLD, title_size=120))
    add(Txt("ITS BEST CUSTOMER", fx - 210, my - nh / 2 - 90, 125, t_best - 0.1, rgb=GOLD, track=0.07))
    add(Node(fx - 210, my, nw, nh, L(78) - 0.5, title="?", kind="dashed", rgb=S.mute, t_out=t_bank - 0.45, sfx=False))
    bank = add(Node(fx - 210, my, nw, nh, t_bank - 0.1, title="YOUR BANK", rgb=GOLD, title_size=120))
    px = fx - 1200
    photo = add(Print("P09", px, my - 30, 720, rot=-1.5, t_in=t_ev - 0.2, pin=False, border=0.02))
    ph = photo.size_from(doc.meta)[1]
    add(Tag("YOU", px, my - 30 + ph / 2 + 45, 125, W(78, "you"), rot=-1.5, rgb=GOLD))
    add(Arrow((px + 400, my), (bank.x - nw / 2 - 45, my), t_sw, dur=0.35, width=20, head=85, rgb=S.ink))
    add(Flow.link(bank, airline, t_pay - 0.1, width=105, rgb=GOLD, coin_rgb=kit.NAVY, dur=0.5))
    add(Coins(airline.x, my - nh / 2 - 150, 3, t_pay + 0.35, r=84))
    frame(L(78) + 0.5, fcx + 30, fy, SW, SH, rot=0.3, light=(airline.x - 300, my), radius=2100)
    frame(t_best + 0.5, fcx + 10, fy, SW, SH, zoom=Z * 1.02, rot=0.2, light=(bank.x, my - 60), radius=1700, strength=0.5)
    frame(t_ev - 0.1, fcx, fy, SW, SH, zoom=Z * 1.02, rot=0.1, light=(bank.x, my - 60), radius=1700, strength=0.5)
    frame(t_sw + 0.3, fcx - 10, fy, SW, SH, zoom=Z * 1.02, rot=0.0, light=(fx - 850, my), radius=2000, strength=0.45)
    frame(t_pay + 0.45, fcx - 10, fy, SW, SH, zoom=Z * 1.03, rot=-0.1, light=(fx + 350, my - 40), radius=2000, strength=0.45)
    frame(E(78) + 0.3, fcx, fy, SW, SH, zoom=Z * 1.03, rot=-0.2, light=(fx + 350, my - 40), radius=2000, strength=0.45)
