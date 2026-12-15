"""Chapter 1  THE $4.50 PROBLEM  (lines 1-16, 0:00-1:27).  Region 1, top-left of the board.

Stations (ctx.st(1, col, row)), in the order the camera visits them (a vertical snake, exit bottom-right):
    A (0,0)  lines 1-2    the hook: cabin photo, the question, $4.50; then the $229 bar with its 2-cent sliver (under A)
    B (0,1)  lines 3-5    SO WHAT PAYS?  wallet / suitcase / front cabin prints; the tease (question-mark bars)
    C (1,1)  lines 6-8    $1.17T revenue bar, the $23B sliver, 2.0 %, the 5 % ceiling
    D (1,0)  lines 9-10   cost ring (fuel, staff) and the 84 % seat gauge
    E (2,0)  lines 11-15  one flight seen from above: 151 of 180 seats, revenue, profit, three seats lost
    F (2,1)  line 16      3 SEATS between profit and loss; the route line leaves for chapter 2
Every number comes from ctx.F (facts.py). Nothing here may be added after E(16) + 0.4.
"""
import kit
from kit import Donut, HBars, Num, SplitBar, Tag, Txt, hook
from engine import PenMark, Print, Stamp

from items import Rule, SeatMap


def build(film, doc, ctx):
    L, E, W, S, F = ctx.L, ctx.E, ctx.W, ctx.S, ctx.F
    add, cam, frame, head, note = ctx.add, ctx.cam, ctx.frame, ctx.head, ctx.note
    GOLD, RED = ctx.GOLD, ctx.RED
    SW, SH = ctx.SW, ctx.SH
    usd = lambda v: f"${v:,.0f}"                                               # noqa: E731

    # ================================================================ A  the hook (frame 0), lines 1-2
    ax, ay = ctx.st(1, 0, 0)
    hk = hook(film, doc, "HOW DO AIRLINES|REALLY MAKE MONEY?", x=ax, y=ay - 800, w=3500, photo="P01", fmt="long",
              kicker="ALL AN AIRLINE KEEPS, PER PASSENGER", payoff=dict(value=F.PER_PAX_26, decimals=2, prefix="$"),
              source="NET PROFIT PER PASSENGER  ·  2026 FORECAST  ·  IATA, JUNE 2026")
    num = hk.payoff
    frame(0.0, ax, hk.cy, 3500, hk.h, rot=-0.4, strength=0.3, radius=3200)
    film.cue("impact", 0.42, 0.4)
    add(PenMark("ellipse", num.x, num.y - num.size * 0.36, 1500, 640, t_in=W(1, "fifty") + 0.25, dur=0.5, width=15, seed=7, rot=-2, rgb=RED))
    cam(W(1, "all") + 0.5, ax + 70, hk.cy + 20, 0.99, 0.3, radius=2700, strength=0.4, at=0.37, light=(num.x - 200, hk.cy))
    cam(E(1) + 0.1, ax + 100, hk.cy + 20, 1.02, 0.5, radius=2700, strength=0.4, at=0.37, light=(num.x - 200, hk.cy))
    # line 2: the bar under the hook: $229 comes in, about 2 cents of each dollar stays
    yb = hk.bottom + 520
    x0 = ax - 1700
    sb = add(SplitBar(ax, yb, 3400, 230, F.PER_PAX_26 / F.rev_per_pax, L(2) - 0.1, W(2, "two cents") - 0.1, W(2, "two hundred") - 0.5,
                      part_rgb=GOLD, rest_rgb=S.mute, rest_dur=1.3, lift=90))
    add(Num(ax + 1700, yb - 230, 300, round(F.rev_per_pax), W(2, "two hundred") + 0.2, dur=0.01, prefix="$", align="right"))
    add(Txt("REVENUE PER PASSENGER", ax + 1140, yb - 240, 130, W(2, "two hundred") + 0.45, rgb=S.mute, align="right", track=0.06))
    add(Txt("ABOUT 2¢ OF EVERY $1", x0 + 330, yb + 400, 240, W(2, "two cents"), rgb=GOLD, align="left"))
    add(PenMark("ellipse", sb.part_x(), yb - 40, 300, 520, t_in=W(2, "two cents") + 0.25, dur=0.45, width=14, seed=3, rot=4, rgb=RED))
    cam(L(2) + 0.6, ax, yb + 230, 0.98, 0.3, radius=2900, light=(ax, yb - 60))        # frame top sits just under the $4.50
    cam(W(2, "two cents") + 0.5, ax - 120, yb + 230, 1.0, -0.2, radius=2700, light=(x0 + 900, yb + 100))
    cam(E(2) - 0.3, ax - 150, yb + 230, 1.03, -0.3, radius=2700, light=(x0 + 900, yb + 100))

    # ================================================================ B  SO WHAT PAYS?  lines 3-5
    bx, by = ctx.st(1, 0, 1)
    add(Txt("SO WHAT PAYS?", bx, by - 420, 400, L(3) + 0.05, type_on=0.55))
    cam(L(3) + 0.6, bx, by - 390, 1.12, -0.3, radius=2400)
    cam(E(3) - 0.05, bx, by - 380, 1.16, -0.2, radius=2400)
    trio = [("P05", "WALLET", "wallet", -1180, -1.6), ("P06", "SUITCASE", "suitcase", 0, 1.1), ("P07", "FRONT CABIN", "front", 1180, -0.9)]
    t_tease = L(5) - 0.1
    for key, label, word, dx, rot in trio:
        keep = key == "P05"
        t = W(4, word) - 0.1
        pr = add(Print(key, bx + dx, by + 240, 1060, rot=rot, t_in=t, pin=False, border=0.02, t_out=None if keep else t_tease))
        add(Tag(label, bx + dx, by + 240 + pr.size_from(doc.meta)[1] / 2 + 70, 120, t + 0.25, rot=rot, rgb=GOLD, t_out=None if keep else t_tease))
    frame(L(4) + 0.4, bx, by, SW, SH, rot=0.2)
    frame(E(4) - 0.1, bx, by + 30, SW, SH, zoom=ctx.fit(SW, SH) * 1.04, rot=0.4)
    # line 5, the tease: one card deal against one airline's whole pre-tax profit (numbers held back until chapter 3)
    assert F.DAL_AMEX > F.DAL_PRETAX
    q = lambda v: "$?.?B"                                                      # noqa: E731
    add(Tag("COMING UP", bx - 60, by - 290, 105, W(5, "one credit") + 0.1, rgb=GOLD, align="left"))
    add(HBars(bx + 800, by - 100, 1720, [
        dict(label="ONE CARD COMPANY PAID", value=F.DAL_AMEX, t=W(5, "paid"), dur=0.9, highlight=True, fmt=q),
        dict(label="THAT AIRLINE'S WHOLE PRE-TAX PROFIT", value=F.DAL_PRETAX, t=W(5, "entire") - 0.1, dur=0.7, rgb=S.mute, fmt=q),
    ], t_in=W(5, "one credit"), bar_h=190, gap=110, label_size=112))
    frame(W(5, "paid") + 0.2, bx + 120, by, SW, SH, rot=-0.3, light=(bx + 500, by + 150), radius=2500)
    frame(E(5) - 0.35, bx + 180, by + 20, SW, SH, zoom=ctx.fit(SW, SH) * 1.05, rot=-0.5, light=(bx + 500, by + 150), radius=2500)

    # ================================================================ C  the brutal math: lines 6-8
    cx, cy = ctx.st(1, 1, 1)
    x0 = cx - 1700
    head("GLOBAL AIRLINES  ·  2026 FORECAST", cx, cy - 560, L(6) - 0.2)
    t_rev = W(6, "one point")
    t_fill = W(6, "Association")
    bar = add(SplitBar(cx, cy + 150, 3400, 380, F.margin_26, L(6) + 0.1, W(7, "twenty-three") - 0.1, t_fill,
                       part_rgb=GOLD, rest_rgb=S.mute, rest_dur=t_rev + 0.5 - t_fill, lift=80))
    add(Num(cx + 1640, cy + 265, 320, F.REV_26 / 1e12, t_rev + 0.45, dur=0.01, decimals=2, prefix="$", suffix="T", align="right", hit=0.3,
            rgb=kit.NAVY, shadow=False, pop=False))
    add(Txt("REVENUE", cx + 1700, cy - 95, 130, t_fill + 0.2, rgb=S.mute, align="right", track=0.06))
    frame(L(6) + 0.4, cx, cy, SW, SH, rot=0.3)
    frame(E(6) - 0.2, cx + 40, cy, SW, SH, zoom=ctx.fit(SW, SH) * 1.03, rot=0.2)
    # line 7: the sliver
    t23 = W(7, "twenty-three")
    add(Num(x0, cy + 650, 280, F.NET_26 / 1e9, t23, dur=0.01, prefix="$", suffix="B", rgb=GOLD, align="left", hit=0.3))
    add(Txt("NET PROFIT", x0 + 500, cy + 650, 120, t23 + 0.25, rgb=S.mute, align="left", track=0.06))
    t2 = W(7, "two percent")
    add(Num(x0 + 1130, cy + 650, 280, F.margin_26 * 100, t2, dur=0.01, decimals=1, suffix="%", align="left"))
    add(Txt("NET MARGIN", x0 + 1130 + 505, cy + 650, 120, t2 + 0.25, rgb=S.mute, align="left", track=0.06))
    add(PenMark("ellipse", bar.part_x(), cy + 110, 300, 700, t_in=t2 + 0.3, dur=0.45, width=14, seed=11, rot=3, rgb=RED))
    cam(t23 + 0.45, x0 + 600, cy + 210, 1.25, -0.3, radius=2100)
    # line 8: never above 5 %
    x5 = x0 + 3400 * F.MAX_NET_MARGIN_EVER
    t5 = W(8, "never")
    add(Rule((x5, cy - 140), (x5, cy + 420), t5, dur=0.5, width=12, rgb=RED, dash=(34, 26), sfx=True))
    add(Txt("5%", x5, cy - 185, 230, t5 + 0.2, rgb=RED, align="left"))
    add(Txt("NEVER HIGHER", x5 + 330, cy - 250, 135, W(8, "above"), align="left", track=0.06))
    note("IATA, CHART OF THE WEEK, 19 JUNE 2026", x5 + 330, cy - 140, W(8, "above") + 0.3, align="left", max_w=1150)
    cam(t5 + 0.1, x0 + 600, cy + 205, 1.25, 0.2, radius=2100)
    cam(E(8) - 0.35, x0 + 610, cy + 200, 1.27, 0.4, radius=2100)

    # ================================================================ D  where it goes, and full planes: lines 9-10
    dx, dy = ctx.st(1, 1, 0)
    rx = dx - 1180
    head("WHERE AIRLINE COSTS GO  ·  2026 FORECAST", dx - 760, dy - 690, L(9) - 0.7, max_w=2000)
    tf, ts = W(9, "thirty-one") - 0.15, W(9, "twenty-four") - 0.15
    add(Donut(rx, dy + 110, 500, [(F.FUEL_SHARE_26, RED, tf), (F.LABOR_SHARE_26, GOLD, ts)], L(9) - 0.7, dur=0.8))
    add(Num(rx, dy + 150, 230, F.EXP_26 / 1e12, L(9) + 0.3, dur=0.01, decimals=2, prefix="$", suffix="T"))
    add(Txt("TOTAL COSTS", rx, dy + 280, 92, L(9) + 0.45, rgb=S.mute, track=0.07))
    lx = dx - 520
    add(Num(lx, dy - 150, 260, F.FUEL_SHARE_26 * 100, tf + 0.15, dur=0.01, decimals=1, suffix="%", rgb=RED, align="left"))
    add(Txt("FUEL", lx + 660, dy - 150, 170, tf + 0.3, align="left"))
    add(Num(lx, dy + 210, 260, F.LABOR_SHARE_26 * 100, ts + 0.15, dur=0.01, decimals=1, suffix="%", rgb=GOLD, align="left"))
    add(Txt("STAFF", lx + 660, dy + 210, 170, ts + 0.3, align="left"))
    add(Txt(f"EVERYTHING ELSE {F.other_share * 100:.1f}%", lx, dy + 480, 112, W(9, "Together"), rgb=S.mute, align="left", track=0.05))
    frame(L(9) + 0.4, dx - 250, dy, SW, SH, rot=-0.3, light=(dx - 800, dy), radius=2500)
    frame(E(9) - 0.2, dx - 200, dy, SW, SH, zoom=ctx.fit(SW, SH) * 1.04, rot=-0.2, light=(dx - 800, dy), radius=2500)
    gx = dx + 1180
    t84 = W(10, "eighty-four")
    head("SEATS FILLED  ·  2026 FORECAST", gx, dy - 690, L(10) - 0.1, max_w=1250)
    add(SplitBar(gx, dy + 330, 1200, 130, F.LF_26, L(10), t84 - 0.5, None, part_rgb=S.ink, part_dur=1.0, lift=0, outline=True))
    add(Num(gx, dy + 100, 520, F.LF_26 * 100, t84, dur=0.01, suffix="%", hit=0.3))
    add(Stamp("RECORD", gx + 60, dy - 420, size=150, rot=-6, t_in=W(10, "seats"), rgb=RED))
    note("IATA, JUNE 2026", gx, dy + 560, t84 + 0.4)
    frame(L(10) + 0.45, dx + 250, dy, SW, SH, rot=0.3, light=(gx, dy), radius=2400)
    frame(E(10) - 0.3, dx + 300, dy, SW, SH, zoom=ctx.fit(SW, SH) * 1.04, rot=0.4, light=(gx, dy), radius=2400)

    # ================================================================ E  one flight: lines 11-15
    ex, ey = ctx.st(1, 2, 0)
    assert F.SEATS == 180 and F.pax == 151
    head("ONE FLIGHT  ·  ILLUSTRATION USING 2026 INDUSTRY AVERAGES", ex, ey - 720, L(11) - 0.2, size=110)
    lost = ((13, 0), (13, 1), (13, 2))
    t_lost = W(14, "three")
    seats = add(SeatMap(ex + 30, ey - 240, rows=F.SEATS // 6, filled=F.pax, t_in=L(11) - 0.3, t_fill=W(11, "eighty-four") - 0.2, fill_dur=2.6,
                        lost=lost, t_lost=t_lost, seat=62, pitch=84, row_pitch=82, aisle=104))
    cols = [(ex - 1280, F.pax, "", W(11, "a hundred and fifty"), S.ink, f"PASSENGERS  ·  {F.SEATS} SEATS × {F.LF_26 * 100:.0f}%"),
            (ex, round(F.flight_rev, -2), "$", W(12, "thirty-four"), S.ink, f"REVENUE  ≈  {F.pax} × ${F.rev_per_pax:.0f}"),
            (ex + 1280, round(F.flight_profit, -1), "$", W(13, "six hundred"), GOLD, f"PROFIT  ≈  {F.pax} × ${F.PER_PAX_26:.2f}")]
    assert cols[1][1] == 34600 and cols[2][1] == 680
    for x, v, pre, t, rgb, lab in cols:
        add(Num(x, ey + 500, 290, v, t, dur=0.01, prefix=pre, rgb=rgb, hit=0.25))
        add(Txt(lab, x, ey + 625, 100, t + 0.25, rgb=S.mute, track=0.05, max_w=1150))
    z_e = ctx.fit(4050, SH)
    frame(L(11) + 0.45, ex, ey, 4050, SH, rot=0.3, light=(ex, ey - 240), radius=3000)
    frame(E(11) - 0.2, ex - 20, ey, 4050, SH, zoom=z_e * 1.02, rot=0.2, light=(ex - 400, ey), radius=3000)
    frame(W(12, "thirty-four") + 0.5, ex, ey + 10, 4050, SH, zoom=z_e * 1.04, rot=-0.2, light=(ex, ey + 350), radius=2300, strength=0.5)
    frame(W(13, "six hundred") + 0.5, ex + 30, ey + 20, 4050, SH, zoom=z_e * 1.06, rot=0.1, light=(ex + 1000, ey + 350), radius=2300, strength=0.5)
    frame(E(13) - 0.1, ex + 40, ey + 20, 4050, SH, zoom=z_e * 1.07, rot=0.2, light=(ex + 1000, ey + 350), radius=2300, strength=0.5)
    # line 14: three passengers fewer
    lx, ly, lw, lh = seats.lost_box()
    add(PenMark("ellipse", lx, ly, 210, lh + 150, t_in=t_lost + 0.3, dur=0.45, width=11, seed=5, rot=2, rgb=RED))
    add(Txt("3 EMPTY SEATS", lx + 130, ly + lh / 2 + 82, 76, t_lost + 0.5, rgb=RED, align="left", track=0.06))    # in the aisle
    cam(W(14, "lose") + 0.35, lx + 60, ly + 225, 1.85, -0.4, radius=1300, strength=0.55)
    cam(E(14) - 0.2, lx + 80, ly + 225, 1.92, -0.2, radius=1300, strength=0.55)
    # line 15: the revenue goes, and the profit with it
    assert 685 < 3 * F.rev_per_pax < 690
    t690, tgone = W(15, "six hundred"), W(15, "profit")
    add(Num(ex, ey + 835, 180, -690, t690, dur=0.01, rgb=RED, fmt=lambda v: f"−${abs(v):,.0f} REVENUE", hit=0.25))
    add(PenMark("strike", ex + 1280, ey + 405, 760, 90, t_in=tgone, dur=0.3, width=16, seed=2, rgb=RED))
    add(Txt("PROFIT ≈ $0", ex + 1280, ey + 835, 180, tgone + 0.25, rgb=RED))
    frame(L(15) + 0.5, ex, ey + 90, 4050, SH + 120, rot=0.2, light=(ex + 640, ey + 560), radius=2400, strength=0.45)
    frame(E(15) - 0.35, ex + 40, ey + 95, 4050, SH + 120, zoom=ctx.fit(4050, SH + 120) * 1.02, rot=0.3, light=(ex + 640, ey + 560), radius=2400, strength=0.45)

    # ================================================================ F  three seats from a loss: line 16
    fx, fy = ctx.st(1, 2, 1)
    assert round(F.breakeven_pax) == 148 and round(148 / F.SEATS * 100) == 82
    t3 = W(16, "three")
    add(Num(fx - 880, fy + 230, 900, 3, t3, dur=0.01, rgb=RED, hit=0.45, spin_from=L(16) - 0.4))       # "?" until the word
    add(Txt("SEATS", fx - 530, fy - 40, 430, L(16) - 0.2, align="left"))
    add(Txt("BETWEEN PROFIT AND LOSS", fx - 530, fy + 230, 215, W(16, "loss") - 0.2, rgb=S.mute, align="left", track=0.05))
    note("BREAK-EVEN ≈ 148 PASSENGERS, 82% FULL  ·  ILLUSTRATION USING 2026 INDUSTRY AVERAGES", fx + 0, fy + 520, W(16, "loss") + 0.3, max_w=3000)
    frame(L(16) + 0.5, fx - 60, fy + 40, 3400, 1300, rot=-0.3, radius=2600)
    ctx.route_out(1, (fx + 1650, fy + 60), W(16, "why") - 0.1)
    frame(E(16) + 0.3, fx + 200, fy + 40, 3400, 1300, zoom=ctx.fit(3400, 1300) * 1.04, rot=0.2, radius=2600)
