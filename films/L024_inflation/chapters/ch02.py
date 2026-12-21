"""Chapter 2  II · A CENTURY OF PRICES  (lines 23-37).  The outer turn runs on down the right side of the coin and along
the bottom, right -> left (stations 2A..2F = slots 8-13); the moves run down-left, then left.

Stations (ctx.st(2, k), k = 0..5 in visiting order):
    A k=0  lines 23-24  A CENTURY TIMELINE: the price of $1 of 1913 goods in each listed year (CPI-U annual averages ÷ the
                        1913 average). Line 23 is a CLOSE-UP on the left end: 1913 lands big on "nineteen", the $1 point on
                        "one dollar"; on "then" the camera pulls back as the line draws on across the century to ≈ $32.50
                        (verdigris) on "thirty-two"; 112 YEARS on "hundred"
    B k=1  lines 25-27  THE 1913 DOLLAR AS 100 CENTS (a cent drawer, kind 'cent': small copper coins): ≈ 3.2% PER YEAR on
                        "three"; the cents light up on "nineteen thirteen dollar"; on "three cents" all but 3.1 go hollow
                        (a sweep from the last row up), ≈ 3¢ lands and the kept cents are ringed; −97% (verdigris) on
                        "Ninety-seven"
    C k=2  lines 28-29  THE FED'S GOAL: a copper medallion (items.Disc), blank on arrival, struck 2% on "two"; the goal's
                        dashed verdigris line draws out across the chart on "goal"; the bars 2015-2020 rise in turn on
                        "twenty fifteen to twenty twenty" (one scale: 360 px a point); 5 OF 6 YEARS: 2.1% OR LESS on "less"
    D k=3  lines 30-31  THE JUMP: the same goal line and the 2015-2020 bars, small (one new scale: 125 px a point); 2021's bar
                        jumps on "jumped" (an overshoot, a burst where it breaks the goal line), 4.7% on "Four"; 2022's
                        bar (verdigris) on "eight", 8.0%
    E k=4  lines 32-33  THE PEAK: two index plates (JUNE 2021 271.7, JUNE 2022 296.3: the arithmetic behind it) and a
                        struck plate: +9.1% struck on "nine"; LARGEST 12-MONTH RISE SINCE NOV 1981 on "biggest"; a ruler
                        NOV 1981 ... JUNE 2022 with 40+ YEARS on "forty"
    F k=5  lines 34-37  PAY VS PRICES as three paper price tags on one scale from the June 2021 level: PAY rises 5.1 on
                        "rose" (+5.1% on "five"), PRICES 9.0 on "Prices" (+9.0% on "nine"), a hollow REAL PAY tag appears
                        on "real" and sinks 3.6 on "fell" (−3.6% on "three"); "?" and the arrow out on "fast"
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or are static. Nothing here is added after
E(37) + 0.4; scene.py adds the turn (hallmark II, medallion III).
"""
import kit
from kit import Txt
from engine import PenMark, Print  # noqa: F401

from items import (ACCENT, ACCENT_FILL, GHOST, INK, MUTE, PAPER_INK, PAPER_MUTE, Arrow, BigBill, Block, Bracket, Burst, Disc, JumpBar,
                   MiniPlate, PaperTag, Rule, Series, Shift, Strike_, Units)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note, Land = ctx.add, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731

    # ================================================================ A  a century timeline: lines 23-24
    ax, ay = ctx.st(2, 0)
    t_a0 = L(23) - 0.8
    t_19, t_1 = W(23, "nineteen"), W(24, "one")
    t_then, t_32, t_112 = W(24, "then"), W(24, "thirty-two"), W(24, "hundred")
    head("$1 OF 1913 GOODS  ·  ITS PRICE IN LATER YEARS", ax - 1740, ay - 620, t_then + 0.3, align="left", max_w=2600)
    px0, px1, yb = ax - 1300, ax + 900, ay + 400                   # 1913 .. 2025 on the x axis; $0 on the base line
    ky = 760.0 / F.dollar_1913                                     # px per dollar: $32.52 -> 760 px up

    def pt(year, v):
        return px0 + (year - 1913) * (px1 - px0) / F.YEARS_1913, yb - v * ky

    add(Rule((px0 - 80, yb), (px1 + 80, yb), t_a0, dur=0.01, width=8, rgb=MUTE))
    for yr in (1913, 2025):
        add(Rule((pt(yr, 0)[0], yb - 20), (pt(yr, 0)[0], yb + 30), t_a0, dur=0.01, width=8, rgb=MUTE))
        add(Txt(str(yr), pt(yr, 0)[0], yb + 130, 100, t_a0, rgb=MUTE, track=0.06))
    add(Txt("1913", ax - 1740, ay - 90, 300, W(23, "go") - 0.05, align="left", track=0.03))    # the bridge: on "go back"
    add(BigBill(ax - 860, ay - 180, 560, t_19 - 0.05, label="$1", rot=-3.0))
    x1913, y1913 = pt(1913, 1.0)
    add(Txt("$1", x1913, y1913 - 90, 200, t_1 - 0.05, track=0.02))
    line = add(Series([pt(y, v) for y, v in F.PATH_1913], t_then - 0.05, dur=t_32 - t_then + 0.03, width=16, rgb=INK, dot=18,
                      last_rgb=ACCENT))
    xe, ye = pt(2025, F.dollar_1913)
    add(Land(xe + 90, ye + 20, 220, F.dollar_1913, t_32 - 0.02, fmt=lambda v: "≈ " + F.X1913_SAY, rgb=ACCENT, align="left",
             spin_from=t_a0 + 0.3))
    add(Txt("THE SAME GOODS", xe + 95, ye + 140, 92, t_32 + 0.2, rgb=MUTE, align="left", track=0.07))
    xm = (px0 + px1) / 2
    add(Land(xm, yb + 130, 110, F.YEARS_1913, t_112 - 0.02, fmt=lambda v: F.YEARS_S, align="center", spin_from=t_a0 + 0.3))
    hw = tw(F.YEARS_S, 110) / 2 + 60
    add(Arrow((xm - hw, yb + 95), (px0 + 140, yb + 95), t_112, dur=0.4, width=10, head=40, rgb=MUTE))
    add(Arrow((xm + hw, yb + 95), (px1 - 140, yb + 95), t_112, dur=0.4, width=10, head=40, rgb=MUTE))
    note(f"CPI-U ANNUAL AVERAGES  ·  1913: {F.IDX1913_S}  ·  2025: {F.IDX2025_S}  ·  {F.IDX2025_S} ÷ {F.IDX1913_S} ≈ 32.5  ·  "
         "SELECTED YEARS", ax - 1740, ay + 660, t_then + 0.4, align="left", max_w=3400)
    note(F.SRC_MPLS, ax - 1740, ay + 760, t_then + 0.5, align="left", max_w=3400)
    # camera: line 23 CLOSE on the 1913 end (the century has not been drawn yet); pull back on "then" as it draws
    frame(L(23) + 0.55, ax - 900, ay + 20, 1800, 1100, zoom=1.32, rot=0.15, strength=0.18, light=(ax - 1250, ay - 150), radius=1500)
    frame(W(23, "thirteen") + 0.3, ax - 895, ay + 22, 1800, 1100, zoom=1.335, rot=0.1, strength=0.18, light=(ax - 1150, ay - 200),
          radius=1500)
    frame(t_1 + 0.15, ax - 890, ay + 24, 1800, 1100, zoom=1.345, rot=0.05, strength=0.18, light=(ax - 1250, ay + 150), radius=1500)
    frame(t_32 - 0.25, ax + 0, ay + 0, SW, SH, zoom=Z, rot=-0.05, strength=0.2, light=(ax + 400, ay - 100), radius=2600)
    frame(t_32 + 0.6, ax + 10, ay + 5, SW, SH, zoom=Z * 1.015, rot=-0.1, strength=0.2, light=(xe + 200, ye + 50), radius=2300)
    frame(t_112 + 0.3, ax + 20, ay + 5, SW, SH, zoom=Z * 1.025, rot=-0.15, strength=0.2, light=(xm, yb), radius=2500)
    frame(E(24) - 0.1, ax + 30, ay + 10, SW, SH, zoom=Z * 1.035, rot=-0.2, strength=0.2, light=(ax, ay), radius=2800)

    # ================================================================ B  the 1913 dollar as 100 cents: lines 25-27
    bx, by = ctx.st(2, 1)
    t_b0 = L(25) - 0.8
    x0 = bx - 1740
    head("THE 1913 DOLLAR, MEASURED IN 2025", x0, by - 620, t_b0, align="left", max_w=1900)
    t_3p, t_yr = W(25, "three"), W(25, "year")
    t_dol, t_3c, t_97, t_gone = W(26, "nineteen"), W(26, "three"), W(27, "Ninety"), W(27, "gone")
    add(Land(x0, by - 250, 300, F.cagr * 100, t_3p - 0.02, fmt=lambda v: F.CAGR_SAY, align="left", spin_from=t_b0 + 0.3))
    add(Txt("PER YEAR  ·  1913–2025 AVERAGE", x0, by - 120, 100, t_yr - 0.05, rgb=MUTE, align="left", track=0.07, max_w=1900))
    add(Land(x0, by + 300, 280, F.cents_left, t_3c - 0.02, fmt=lambda v: F.CENTS_SAY, align="left", spin_from=t_b0 + 0.3))
    add(Txt("$1 OF 1913 AT 2025 PRICES", x0, by + 420, 88, t_3c + 0.15, rgb=MUTE, align="left", track=0.06, max_w=780))
    add(Land(x0 + 900, by + 300, 280, (1 - 1 / F.dollar_1913) * 100, t_97 - 0.02, fmt=lambda v: F.GONE_S, rgb=ACCENT,
             align="left", spin_from=t_b0 + 0.3))
    add(Txt("SINCE 1913", x0 + 905, by + 420, 88, t_gone - 0.1, rgb=ACCENT, align="left", track=0.07))
    note(f"CPI-U ANNUAL AVERAGES: {F.IDX1913_S} IN 1913, {F.IDX2025_S} IN 2025", x0, by + 660, t_3p + 0.4, align="left",
         max_w=1900)
    note("MINNEAPOLIS FED, CPI 1913– (BLS DATA)", x0, by + 760, t_3p + 0.5, align="left", max_w=1900)
    # the drawer: 100 cents, dim on arrival; they light up on "1913 dollar"; on "three cents" all but 3.1 go hollow
    cw, cg = 110, 20
    gx, gy = bx + 440, by - 520
    paints = [(0, 100, t_b0, "dim")]
    for r_ in range(10):
        paints.append((r_ * 10, r_ * 10 + 10, t_dol - 0.05 + 0.05 * r_, "ink"))
    for r_ in range(9, -1, -1):
        paints.append((max(F.CENTS_KEPT, r_ * 10), r_ * 10 + 10, t_3c - 0.1 + 0.06 * (9 - r_), "lost"))
    grid = add(Units(gx, gy, "cent", 10, cw, t_b0, gap=cg, counts=[(t_b0, 100, 0.01)], paint=paints, sfx=False))
    add(Txt("$1 OF 1913 = 100 CENTS", gx + grid.width(), gy - 100, 100, t_b0, align="right", track=0.06))
    (k0x, k0y), (k3x, _) = grid.cell_xy(0), grid.cell_xy(3)
    add(PenMark("ellipse", (k0x + k3x) / 2, k0y, (k3x - k0x) + cw + 160, cw + 80, t_in=t_3c + 0.3, dur=0.45, width=12, seed=5,
                rgb=INK))
    frame(L(25) + 0.45, bx + 10, by, SW, SH, rot=0.1, strength=0.2, light=(x0 + 600, by - 250), radius=2600)
    frame(t_3p + 0.45, bx + 15, by + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(x0 + 500, by - 250), radius=2300)
    frame(L(26) + 0.4, bx + 20, by + 5, SW, SH, zoom=Z * 1.02, rot=-0.05, strength=0.2, light=(gx + 640, gy + 640), radius=2300)
    frame(t_3c + 0.35, bx + 30, by + 10, SW, SH, zoom=Z * 1.035, rot=-0.12, strength=0.2, light=(gx + 400, gy + 300), radius=2200)
    frame(L(27) + 0.3, bx + 35, by + 10, SW, SH, zoom=Z * 1.04, rot=-0.15, strength=0.2, light=(x0 + 1000, by + 250), radius=2400)
    frame(E(27) - 0.1, bx + 40, by + 15, SW, SH, zoom=Z * 1.045, rot=-0.2, strength=0.2, light=(bx, by + 100), radius=2800)

    # ================================================================ C  the goal; 2015-2020: lines 28-29
    cx, cy = ctx.st(2, 2)
    t_c0 = L(28) - 0.8
    head("THE GOAL, AND YEARLY INFLATION BEFORE 2021", cx - 1740, cy - 620, t_c0, align="left", max_w=1900)
    t_2, t_goal = W(28, "two"), W(28, "goal")
    dxc, dyc, dr = cx - 1150, cy - 50, 500
    add(Disc(dxc, dyc, dr, t_c0, strike_t=t_2 - 0.03, big=F.GOAL_S, kicker="THE GOAL", sub="PER YEAR", big_size=400))
    add(Txt("FEDERAL RESERVE", dxc, dyc + dr + 120, 110, W(28, "Federal") - 0.05, track=0.06))
    add(Txt("ADOPTED " + F.GOAL_SINCE, dxc, dyc + dr + 230, 92, W(28, "Federal") + 0.1, rgb=MUTE, track=0.07))
    ybc, kc = cy + 400, 360.0                                      # base line; px per percentage point
    yg = ybc - 2.0 * kc
    years = list(range(2015, 2021))
    xs = [cx - 100 + 300 * j for j in range(6)]
    add(Rule((xs[0] - 160, ybc), (xs[-1] + 160, ybc), t_c0, dur=0.01, width=8, rgb=MUTE))
    t_y0, t_y1 = W(29, "twenty"), W(29, "twenty", nth=2)
    for j, (yr, x) in enumerate(zip(years, xs)):
        add(Block(x - 100, ybc - 2.5 * kc, x + 100, ybc, t_c0, dur=0.01, rgb=GHOST, dash=(30, 22), width=6, radius=8,
                  t_out=t_y0 + 0.6))
        add(Txt(str(yr), x, ybc + 110, 92, t_c0, rgb=MUTE, track=0.05))
        tj = t_y0 - 0.05 + (t_y1 + 0.3 - t_y0) * j / 5
        v = F.ANNUAL_INF[yr]
        add(JumpBar(x - 100, x + 100, ybc, ybc - v * kc, tj, dur=0.4, rgb=INK, back=1.3))
        add(Txt(F.ANNUAL_S[yr], x, ybc - v * kc - 40, 100, tj + 0.25, track=0.03))
    add(Rule((dxc + dr + 50, yg), (cx + 1740, yg), t_goal - 0.15, dur=0.6, width=10, rgb=ACCENT, dash=(40, 26)))
    add(Txt(F.GOAL_S, cx + 1740, yg - 30, 100, t_goal + 0.3, rgb=ACCENT, align="right", track=0.04))
    add(Txt(F.LOW_S, (xs[0] + xs[-1]) / 2, cy + 650, 110, W(29, "less") - 0.25, track=0.06, max_w=1900))
    note("ANNUAL AVERAGE CPI-U, % CHANGE  ·  MINNEAPOLIS FED (BLS DATA)", cx + 1740, cy + 760, L(29) + 0.5, align="right",
         max_w=1900)
    frame(L(28) + 0.45, cx + 10, cy, SW, SH, rot=0.1, strength=0.2, light=(dxc, dyc), radius=2400)
    frame(t_2 + 0.3, cx + 15, cy + 5, SW, SH, zoom=Z * 1.02, rot=0.05, strength=0.2, light=(dxc + 150, dyc), radius=2300)
    frame(t_goal + 0.3, cx + 20, cy + 5, SW, SH, zoom=Z * 1.025, rot=-0.05, strength=0.2, light=(cx + 300, yg), radius=2500)
    frame(L(29) + 0.4, cx + 25, cy + 5, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.2, light=(xs[2], cy), radius=2300)
    frame(W(29, "less") + 0.1, cx + 30, cy + 10, SW, SH, zoom=Z * 1.04, rot=-0.15, strength=0.2, light=(xs[3], cy + 300), radius=2400)
    frame(E(29) - 0.1, cx + 35, cy + 10, SW, SH, zoom=Z * 1.042, rot=-0.18, strength=0.2, light=(cx, cy), radius=2800)

    # ================================================================ D  the jump: lines 30-31
    dx_, dy_ = ctx.st(2, 3)
    t_d0 = L(30) - 0.8
    head("YEARLY INFLATION, 2015–2022", dx_ - 1740, dy_ - 620, t_d0, align="left", max_w=1900)
    ybd, kd = dy_ + 430, 125.0                                     # one new scale: 125 px a percentage point
    ygd = ybd - 2.0 * kd
    add(Rule((dx_ - 1740, ybd), (dx_ + 1300, ybd), t_d0, dur=0.01, width=8, rgb=MUTE))
    for j, yr in enumerate(years):
        x = dx_ - 1640 + 150 * j
        add(JumpBar(x - 50, x + 50, ybd, ybd - F.ANNUAL_INF[yr] * kd, t_d0, dur=0.01, rgb=MUTE, back=1.0, sfx=False))
    add(Txt("2015–2020", dx_ - 1640 + 375, ybd + 120, 100, t_d0, rgb=MUTE, track=0.06))
    add(Rule((dx_ - 1740, ygd), (dx_ + 1740, ygd), t_d0, dur=0.01, width=10, rgb=ACCENT, dash=(40, 26)))
    add(Txt("GOAL " + F.GOAL_S, dx_ + 1740, ygd - 35, 100, t_d0, rgb=ACCENT, align="right", track=0.06))
    t_j, t_47, t_8 = W(30, "jumped"), W(30, "Four"), W(31, "eight")
    x21, x22 = dx_ - 250, dx_ + 450
    add(JumpBar(x21 - 200, x21 + 200, ybd, ybd - 4.7 * kd, t_j - 0.08, dur=0.5, rgb=INK, back=1.9))
    add(Burst(x21, ygd, t_j + 0.04, r=300, n=10, width=12))
    add(Land(x21, ybd - 4.7 * kd - 50, 200, F.ANNUAL_INF[2021], t_47 - 0.02, fmt=lambda v: F.ANNUAL_S[2021],
             spin_from=t_d0 + 0.3))
    add(Txt("2021", x21, ybd + 120, 110, t_d0, track=0.05))
    add(JumpBar(x22 - 200, x22 + 200, ybd, ybd - 8.0 * kd, t_8 - 0.08, dur=0.55, rgb=ACCENT_FILL, back=1.7))
    add(Burst(x22, ygd, t_8 + 0.05, r=300, n=10, width=12))
    add(Land(x22 + 270, ybd - 8.0 * kd + 210, 300, F.ANNUAL_INF[2022], t_8 - 0.02, fmt=lambda v: F.ANNUAL_S[2022], rgb=ACCENT,
             align="left", spin_from=t_d0 + 0.3))
    add(Txt("THE YEAR'S AVERAGE", x22 + 275, ybd - 8.0 * kd + 330, 92, W(31, "whole") - 0.2, rgb=MUTE, align="left", track=0.06))
    add(Txt("2022", x22, ybd + 120, 110, t_d0, track=0.05))
    film.shake(t_j + 0.05, 8, 0.3)
    note("ANNUAL AVERAGE CPI-U, % CHANGE  ·  MINNEAPOLIS FED (BLS DATA)", dx_ - 1740, dy_ + 700, t_d0 + 0.5, align="left",
         max_w=3400)
    frame(L(30) + 0.45, dx_ + 10, dy_, SW, SH, rot=0.1, strength=0.2, light=(x21, dy_ - 50), radius=2400)
    frame(t_47 + 0.4, dx_ + 15, dy_ + 5, SW, SH, zoom=Z * 1.02, rot=0.05, strength=0.2, light=(x21 + 100, dy_ - 100), radius=2300)
    frame(L(31) + 0.3, dx_ + 25, dy_ + 5, SW, SH, zoom=Z * 1.03, rot=-0.05, strength=0.2, light=(x22, dy_ - 150), radius=2300)
    frame(E(31) - 0.1, dx_ + 35, dy_ + 10, SW, SH, zoom=Z * 1.045, rot=-0.15, strength=0.2, light=(x22 + 200, dy_ - 100), radius=2400)

    # ================================================================ E  the peak: lines 32-33
    ex, ey = ctx.st(2, 4)
    t_e0 = L(32) - 0.8
    head("THE PEAK  ·  CPI-U, ALL ITEMS", ex - 1740, ey - 620, t_e0, align="left", max_w=1900)
    t_jun, t_up, t_91 = W(32, "June"), W(32, "prices"), W(32, "nine")
    t_big, t_40 = W(33, "biggest"), W(33, "forty")
    px_ = ex - 1220
    for (lab, val, yy, tt) in (("JUNE 2021", F.IDX_JUN21_S, ey - 300, t_e0), ("JUNE 2022", F.IDX_JUN22_S, ey + 190, t_e0)):
        add(MiniPlate(px_, yy, 1000, 300, t_e0))
        add(Txt(lab, px_ - 440, yy + 30, 100, tt, rgb=MUTE, align="left", track=0.07))
        add(Txt(val, px_ + 440, yy + 70, 200, tt, align="right", track=0.03))
    add(Arrow((px_, ey - 125), (px_, ey + 15), t_jun, dur=0.35, width=12, head=46, rgb=MUTE))
    add(Bracket(px_ - 500, px_ + 500, ey + 365, t_jun + 0.05, tick=-40, dur=0.35, width=10, rgb=ACCENT, sfx=False))   # "June 2022"
    spx, spy, spw, sph = ex + 650, ey - 60, 2000, 860
    add(MiniPlate(spx, spy, spw, sph, t_e0, radius=80))
    add(Arrow((px_ + 520, ey + 40), (spx - spw / 2 - 40, ey + 40), t_up - 0.05, dur=0.35, width=12, head=46, rgb=MUTE))
    add(Txt("12 MONTHS TO JUNE 2022", spx, spy - sph / 2 + 150, 100, t_e0, rgb=MUTE, track=0.08))
    add(Land(spx, spy + 190, 480, F.YOY_JUN22 * 100, t_91 - 0.02, fmt=lambda v: F.PEAK_PLUS, rgb=ACCENT, spin_from=t_e0 + 0.3))
    add(Strike_(spx, spy, spw, sph, t_91 - 0.02, oval=False))
    add(Txt("LARGEST 12-MONTH RISE SINCE " + F.PEAK_SINCE, spx, spy + sph / 2 - 80, 110, t_big - 0.05, track=0.05, max_w=1850))
    yr_ = ey + 600
    add(Bracket(ex - 1740, ex + 1740, yr_, t_40 - 0.35, tick=-45, dur=0.5, width=10, rgb=MUTE, sfx=False))
    add(Txt(F.PEAK_SINCE, ex - 1740, yr_ - 50, 100, t_big + 0.1, rgb=MUTE, align="left", track=0.07))
    add(Txt("JUNE 2022", ex + 1740, yr_ - 50, 100, t_big + 0.1, rgb=MUTE, align="right", track=0.07))
    add(Land(ex, yr_ - 45, 150, F.PEAK_GAP, t_40 - 0.02, fmt=lambda v: F.PEAK_GAP_S, rgb=ACCENT, spin_from=t_big + 0.1))
    note(F.SRC_CPI22 + "  ·  INDEX 1982–84 = 100", ex - 1740, ey + 760, t_e0 + 0.5, align="left", max_w=3400)
    frame(L(32) + 0.45, ex + 10, ey, SW, SH, rot=0.1, strength=0.2, light=(px_, ey - 50), radius=2400)
    frame(t_jun + 0.3, ex + 15, ey + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(px_, ey + 150), radius=2200)
    frame(t_91 + 0.3, ex + 25, ey + 5, SW, SH, zoom=Z * 1.035, rot=-0.05, strength=0.2, light=(spx, spy), radius=2300)
    frame(L(33) + 0.3, ex + 30, ey + 10, SW, SH, zoom=Z * 1.04, rot=-0.1, strength=0.2, light=(spx, spy + 300), radius=2400)
    frame(E(33) - 0.1, ex + 35, ey + 10, SW, SH, zoom=Z * 1.045, rot=-0.15, strength=0.2, light=(ex, yr_ - 100), radius=2800)

    # ================================================================ F  pay vs prices as price tags: lines 34-37
    fx, fy = ctx.st(2, 5)
    t_f0 = L(34) - 0.8
    head("PAY VS PRICES  ·  12 MONTHS TO JUNE 2022", fx - 1740, fy - 620, t_f0, align="left", max_w=1900)
    ybf, kf = fy + 110, 62.0                                       # the June 2021 level; px per percentage point
    tag_w, tag_h = 480, 310
    v_pay, v_pri, v_real = F.WAGE22_V
    t_rose, t_5, t_pr, t_9 = W(35, "rose"), W(35, "five"), W(35, "Prices"), W(35, "nine")
    t_real, t_fell, t_36 = W(36, "real"), W(36, "fell"), W(36, "three")
    add(Rule((fx - 1700, ybf), (fx + 470, ybf), t_f0, dur=0.01, width=6, rgb=MUTE, dash=(30, 20)))
    add(Txt("JUNE 2021", fx + 480, ybf + 100, 92, t_f0, rgb=MUTE, align="left", track=0.07))
    cols = [(fx - 1400, "PAY", v_pay, t_rose - 0.05, 0.6, t_5, F.WAGE22[0], False, t_f0),
            (fx - 600, "PRICES", v_pri, t_pr - 0.05, 0.7, t_9, F.WAGE22[1], False, t_f0),
            (fx + 200, "REAL PAY", v_real, t_fell - 0.05, 0.6, t_36, F.WAGE22[2], True, t_real - 0.1)]
    for (x, lab, v, t_mv, dur, t_val, txt, hollow, t_in) in cols:
        sz = 104 if hollow else 116
        tag = PaperTag(x, ybf, tag_w, tag_h, t_in, lines=[(lab, sz, 152)], hollow=hollow)
        num = Land(x, ybf + 285, 160, v, t_val - 0.02, fmt=(lambda s_: (lambda v_: s_))(txt),
                   rgb=ACCENT if hollow else PAPER_INK, spin_rgb=ACCENT if hollow else PAPER_MUTE, spin_from=t_in + 0.1, shadow=False)
        add(Shift(kit.Group([tag, num]), a=(0, 0), b=(0, -v * kf), t0=t_mv, dur=dur))
        # where it started: a dashed guide from the June 2021 level to the tag
        y_end = ybf - v * kf + (tag_h if v > 0 else 0)
        add(Rule((x, ybf), (x, y_end), t_mv + dur * 0.8, dur=0.3, width=6, rgb=ACCENT if hollow else MUTE, dash=(20, 16)))
    rx = fx + 640
    legend = [("PAY", "AVERAGE HOURLY EARNINGS", fy - 470, t_f0, INK),
              ("PRICES", "CPI-U, SEASONALLY ADJUSTED", fy - 240, t_f0, INK),
              ("REAL PAY", "PAY ADJUSTED FOR PRICES", fy - 10, W(36, "meaning") - 0.05, ACCENT)]
    for lab, sub, yy, tt, rgb in legend:
        add(Txt(lab, rx, yy, 120, tt, rgb=rgb, align="left", track=0.06))
        add(Txt(sub, rx, yy + 100, 88, tt + 0.1, rgb=MUTE, align="left", track=0.06, max_w=1100))
    t_fast = W(37, "fast")
    add(Txt("?", fx - 150, fy - 190, 330, W(37, "what") - 0.05, rgb=ACCENT))
    note(F.SRC_RE22, fx - 1740, fy + 760, L(35) + 0.5, align="left", max_w=2200)
    vx, vy = ctx.along(2, 5)
    add(Arrow((fx - 1150, fy + 560), (fx - 1150 + vx * 1700, fy + 560 + vy * 1700), t_fast - 0.1, dur=0.5, width=20, head=85,
              rgb=ACCENT, sfx=True))
    frame(L(34) + 0.45, fx + 10, fy, SW, SH, rot=0.1, strength=0.2, light=(fx - 1000, ybf), radius=2500)
    frame(W(35, "average") + 0.3, fx + 15, fy + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(fx - 1100, fy - 150),
          radius=2400)
    frame(t_pr + 0.4, fx + 20, fy + 5, SW, SH, zoom=Z * 1.025, rot=-0.05, strength=0.2, light=(fx - 600, fy - 250), radius=2300)
    frame(t_real + 0.3, fx + 25, fy + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.2, light=(fx + 300, fy + 100), radius=2400)
    frame(t_36 + 0.3, fx + 30, fy + 10, SW, SH, zoom=Z * 1.04, rot=-0.15, strength=0.2, light=(fx + 200, fy + 400), radius=2300)
    frame(L(37) + 0.2, fx + 25, fy + 10, SW, SH, zoom=Z * 1.035, rot=-0.1, strength=0.2, light=(fx - 400, fy - 200), radius=2600)
    frame(E(37) - 0.15, fx + 15 + vx * 60, fy + 5 + vy * 60, SW, SH, zoom=Z * 1.035, rot=0.0, strength=0.2,
          light=(fx - 1300, fy + 400), radius=2900)
