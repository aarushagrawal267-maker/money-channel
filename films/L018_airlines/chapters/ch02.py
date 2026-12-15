"""Chapter 2  WHY IT'S SO HARD  (lines 17-29, 1:28-2:34).  Region 2, top middle of the board.

Stations (ctx.st(2, col, row)), in the order the camera visits them (a vertical snake, exit bottom-right):
    A (0,0)  lines 17-19  the Delta jets at the gate; four numbered reasons slap on, the fourth in red (shake)
    B (0,1)  lines 20-21  the fuel bill: 2025 against the 2026 forecast, +39 %
    C (1,1)  line 22      net profit cut in half: the second bar loses its right half (dashed ghost)
    D (1,0)  lines 23-25  2020 in huge type; a red bar plunges below the zero line; -$77 a passenger against +$4.50
    E (2,0)  line 26      the three loss years on one scale, hanging below the line
    F (2,1)  lines 27-29  LOST against EARNED: two stacked bars built year by year, the gap stamped NOT YET; route out
Every number comes from ctx.F (facts.py). Nothing here may be added after E(29) + 0.4.
"""
import kit
from kit import Bars, Num, Tag, Txt, Versus
from engine import PenMark, Print, Stamp

from items import Block, Rule, StackBar


def build(film, doc, ctx):
    L, E, W, S, F = ctx.L, ctx.E, ctx.W, ctx.S, ctx.F
    add, cam, frame, head, note = ctx.add, ctx.cam, ctx.frame, ctx.head, ctx.note
    GOLD, RED = ctx.GOLD, ctx.RED
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    bn = lambda v, d=0: f"${abs(v) / 1e9:,.{d}f}B"                              # noqa: E731
    neg = lambda v, d=1: f"−${abs(v) / 1e9:,.{d}f}B"                            # noqa: E731

    # ================================================================ A  four reasons: lines 17-19
    ax, ay = ctx.st(2, 0, 0)
    px = ax - 930
    add(Print("P02", px, ay - 20, 1600, rot=-0.8, t_in=L(17) - 0.75, pin=False, border=0.02))
    head("WHY FLYING BARELY PAYS", ax + 110, ay - 660, L(17) - 0.6, align="left")
    rows = [("EMPTY SEATS EXPIRE", L(17) + 0.15, GOLD), ("FIXED COSTS", W(18, "fixed") - 0.25, GOLD),
            ("RIVALS ADD SEATS", W(18, "rivals") - 0.05, GOLD), ("SHOCKS HIT EVERYONE", W(19, "shocks") - 0.1, RED)]
    x0, y0, pitch = ax + 110, ay - 500, 290
    for k, (label, t, rgb) in enumerate(rows):
        y = y0 + k * pitch
        add(Txt(str(k + 1), x0 + 60, y + 168, 220, t - 0.05, rgb=rgb if rgb == RED else S.mute))
        add(Tag(label, x0 + 190, y, 150, t, rgb=rgb, align="left"))
    # "once the door closes, it is worth nothing"
    add(Tag("UNSOLD AT DEPARTURE = $0", px, ay + 350, 120, W(17, "worth") - 0.05, rot=-0.8, rgb=RED))
    film.shake(W(19, "shocks") + 0.02, 18, 0.45)
    film.cue("impact", W(19, "shocks"), 0.35)
    frame(L(17) + 0.45, ax - 40, ay, SW, SH, rot=0.3, light=(ax - 300, ay - 100), radius=2700)
    frame(W(17, "Once") + 0.5, ax - 110, ay + 10, SW, SH, zoom=Z * 1.07, rot=-0.2, light=(px, ay + 80), radius=2000, strength=0.45)
    frame(E(17) - 0.1, ax - 120, ay + 10, SW, SH, zoom=Z * 1.09, rot=-0.3, light=(px, ay + 120), radius=2000, strength=0.45)
    frame(W(18, "fixed") + 0.15, ax + 40, ay, SW, SH, zoom=Z * 1.04, rot=0.1, light=(ax + 760, ay - 180), radius=2000, strength=0.45)
    frame(W(18, "rivals") + 0.6, ax + 40, ay, SW, SH, zoom=Z * 1.05, rot=0.3, light=(ax + 760, ay + 130), radius=2000, strength=0.45)
    frame(W(19, "shocks") + 0.35, ax + 30, ay + 20, SW, SH, zoom=Z * 1.05, rot=-0.2, light=(ax + 800, ay + 440), radius=1800, strength=0.5)
    frame(E(19) - 0.3, ax + 40, ay + 25, SW, SH, zoom=Z * 1.07, rot=-0.4, light=(ax + 800, ay + 440), radius=1800, strength=0.5)

    # ================================================================ B  the fuel bill: lines 20-21
    bx, by = ctx.st(2, 0, 1)
    assert round(F.fuel_jump * 100) == 39
    base = by + 440
    fuel = add(Bars(bx - 780, base, [
        dict(label="2025", value=F.FUEL_25, t=L(20) + 0.2, dur=0.6, rgb=S.mute),
        dict(label="2026 FORECAST", value=F.FUEL_26, t=W(20, "pushed") - 0.1, dur=1.2, rgb=RED),
    ], height=900, bar_w=520, pitch=900, t_in=L(20) - 0.7, fmt=lambda v: "", label_size=135))
    y25 = fuel.bar_top(0)
    add(Rule((fuel.bar_x(0) + 290, y25), (fuel.bar_x(1) + 290, y25), W(20, "up") - 0.15, dur=0.4, width=10, rgb=S.ink, dash=(30, 24), z=40))
    nx = bx + 760
    head("GLOBAL AIRLINE FUEL BILL", nx, by - 520, L(20) - 0.7)
    add(Num(nx, by + 80, 660, round(F.fuel_jump * 100), W(20, "forty") - 0.05, dur=0.01, prefix="+", suffix="%", rgb=RED, hit=0.3,
            spin_from=L(20) - 0.4))
    add(Txt("2026 FORECAST VS 2025", nx, by + 270, 135, W(20, "forty") + 0.25, rgb=S.mute, track=0.06))
    add(Num(fuel.bar_x(0), y25 - 50, 215, F.FUEL_25 / 1e9, W(21, "two"), dur=0.01, prefix="$", suffix="B", hit=0.2))
    add(Num(fuel.bar_x(1), fuel.bar_top(1) - 50, 235, F.FUEL_26 / 1e9, W(21, "three"), dur=0.01, prefix="$", suffix="B", rgb=RED, hit=0.25))
    note("IATA, JUNE 2026", nx, by + 430, W(21, "last"), size=92)
    frame(L(20) + 0.45, bx, by, SW, SH, rot=-0.3, light=(bx - 780, by), radius=2400)
    frame(W(20, "forty") + 0.3, bx + 60, by, SW, SH, zoom=Z * 1.03, rot=0.1, light=(nx - 100, by - 100), radius=2300)
    frame(E(20) - 0.05, bx + 70, by, SW, SH, zoom=Z * 1.04, rot=0.2, light=(nx - 100, by - 100), radius=2300)
    frame(W(21, "two") + 0.45, bx - 130, by + 10, SW, SH, zoom=Z * 1.07, rot=-0.2, light=(fuel.bar_x(0), by - 50), radius=1900, strength=0.45)
    frame(W(21, "three") + 0.4, bx - 100, by, SW, SH, zoom=Z * 1.09, rot=-0.3, light=(fuel.bar_x(1) + 100, by - 250), radius=1900, strength=0.45)
    frame(E(21) - 0.2, bx - 80, by, SW, SH, zoom=Z * 1.10, rot=-0.4, light=(fuel.bar_x(1) + 100, by - 250), radius=1900, strength=0.45)

    # ================================================================ C  profit cut in half: line 22
    cx, cy = ctx.st(2, 1, 1)
    assert 0.5 < F.NET_26 / F.NET_25 < 0.52
    x0, full, bh = cx - 1700, 3300.0, 270
    half = full * F.NET_26 / F.NET_25
    y1, y2 = cy - 160, cy + 420                                              # centre lines of the two rows
    head("GLOBAL AIRLINE NET PROFIT", x0, cy - 590, L(22) - 0.7, align="left")
    add(Txt("2025 ESTIMATE", x0, y1 - bh / 2 - 45, 135, L(22) - 0.5, align="left", track=0.05))
    add(Block(x0, y1 - bh / 2, x0 + full, y1 + bh / 2, L(22) + 0.1, dur=0.8, rgb=S.mute, radius=22, sfx=True))
    t_cut, t_half = W(22, "cut") - 0.1, W(22, "half") - 0.1
    add(Txt("2026 FORECAST", x0, y2 - bh / 2 - 45, 135, t_cut - 0.15, align="left", track=0.05))
    add(Block(x0, y2 - bh / 2, x0 + half, y2 + bh / 2, t_cut, dur=0.7, rgb=GOLD, radius=22, sfx=True))
    add(Block(x0 + half + 14, y2 - bh / 2, x0 + full, y2 + bh / 2, t_cut + 0.25, dur=0.5, rgb=GOLD, radius=22, t_out=t_half - 0.1))  # the half that goes
    add(Block(x0 + half + 20, y2 - bh / 2 + 6, x0 + full, y2 + bh / 2 - 6, t_half + 0.1, dur=0.4, rgb=RED, dash=(44, 30), width=12, radius=22))
    add(Txt("HALF GONE", x0 + (half + full) / 2, y2 + 62, 175, t_half + 0.3, rgb=RED, track=0.06))
    film.cue("snip", t_half, 0.6)
    ink = dict(rgb=kit.NAVY, shadow=False, pop=False)
    add(Num(x0 + full - 70, y1 + 72, 205, F.NET_25 / 1e9, W(22, "forty-five"), dur=0.01, prefix="$", suffix="B", align="right", hit=0.2, **ink))
    add(Num(x0 + half - 70, y2 + 72, 205, F.NET_26 / 1e9, W(22, "twenty-three"), dur=0.01, prefix="$", suffix="B", align="right", hit=0.25, **ink))
    note("IATA, JUNE 2026", x0 + full, cy - 590, L(22) + 0.4, size=92, align="right")
    frame(L(22) + 0.45, cx - 40, cy, SW, SH, rot=0.3, light=(cx - 300, cy - 200), radius=2600)
    frame(t_half + 0.5, cx + 90, cy + 20, SW, SH, zoom=Z * 1.05, rot=-0.1, light=(x0 + (half + full) / 2, y2), radius=1900, strength=0.45)
    frame(W(22, "forty-five") + 0.35, cx + 60, cy, SW, SH, zoom=Z * 1.04, rot=0.2, light=(x0 + full - 500, y1), radius=1900, strength=0.45)
    frame(W(22, "twenty-three") + 0.35, cx - 30, cy + 20, SW, SH, zoom=Z * 1.06, rot=0.3, light=(x0 + half - 300, y2), radius=1900, strength=0.45)
    frame(E(22) - 0.3, cx - 40, cy + 20, SW, SH, zoom=Z * 1.07, rot=0.4, light=(x0 + half - 300, y2), radius=1900, strength=0.45)

    # ================================================================ D  2020: lines 23-25
    dx, dy = ctx.st(2, 1, 0)
    yx = dx - 1130                                                           # the year, left
    head("THE BIGGEST SHOCK", yx, dy - 520, L(23) - 0.6)
    t20 = W(23, "twenty")
    add(Num(yx, dy + 250, 760, 2020, t20 - 0.05, dur=0.01, fmt=lambda v: "2020", spin_from=L(23) - 0.6, track=0.04))   # "????" until the word
    film.cue("impact", t20, 0.35)
    add(Stamp("GROUNDED", yx + 40, dy + 520, size=150, rot=-5, t_in=W(23, "grounded"), rgb=RED))
    cam(L(23) + 0.5, yx + 150, dy - 60, 1.12, 0.3, radius=2200, strength=0.45)
    cam(E(23) - 0.1, yx + 190, dy - 50, 1.16, 0.1, radius=2200, strength=0.45)
    # line 24: the loss hangs below the zero line
    zy = dy - 520
    loss = add(Bars(dx, zy, [dict(label="", value=F.NET_PROFIT[2020], t=W(24, "lost") - 0.1, dur=1.3, rgb=RED)],
                    height=1000, bar_w=540, pitch=1240, t_in=L(24) - 0.4, fmt=lambda v: ""))
    add(Txt("$0", dx + 660, zy + 34, 120, L(24) - 0.2, rgb=S.mute, align="left", track=0.05))
    kx = dx + 430
    t138 = W(24, "one")
    add(Num(kx, dy - 30, 370, F.NET_PROFIT[2020], t138, dur=0.01, rgb=RED, align="left", hit=0.4, fmt=lambda v: neg(F.NET_PROFIT[2020])))
    add(Txt("GLOBAL AIRLINE NET LOSS, 2020  ·  IATA", kx + 10, dy + 115, 100, t138 + 0.3, rgb=S.mute, align="left", track=0.05, max_w=1330))
    frame(L(24) + 0.55, dx, dy, SW, SH, rot=-0.2, light=(dx + 100, dy - 100), radius=2500)
    frame(t138 + 0.4, dx + 60, dy, SW, SH, zoom=Z * 1.03, rot=0.1, light=(kx + 500, dy - 150), radius=2100, strength=0.45)
    frame(E(24) - 0.05, dx + 80, dy, SW, SH, zoom=Z * 1.04, rot=0.2, light=(kx + 500, dy - 150), radius=2100, strength=0.45)
    # line 25: per passenger, against this year's $4.50
    t77 = W(25, "seventy-seven")
    assert round(F.PER_PAX_2020) == -77
    add(Num(kx, dy + 500, 330, F.PER_PAX_2020, t77, dur=0.01, align="left", hit=0.3, fmt=lambda v: f"−${abs(F.PER_PAX_2020):.0f}"))
    add(Txt("PER PASSENGER, 2020", kx + 650, dy + 500, 135, t77 + 0.25, rgb=S.mute, align="left", track=0.05))
    add(Txt(f"2026 FORECAST: +${F.PER_PAX_26:.2f}", kx + 10, dy + 690, 135, W(25, "every") - 0.1, rgb=GOLD, align="left", track=0.05))
    frame(t77 + 0.45, dx + 150, dy + 40, SW, SH, zoom=Z * 1.06, rot=-0.2, light=(kx + 550, dy + 480), radius=1800, strength=0.5)
    frame(E(25) - 0.2, dx + 170, dy + 50, SW, SH, zoom=Z * 1.08, rot=-0.3, light=(kx + 550, dy + 520), radius=1800, strength=0.5)

    # ================================================================ E  the losses kept coming: line 26
    ex, ey = ctx.st(2, 2, 0)
    zy = ey - 370
    head("GLOBAL AIRLINE NET RESULT, BY YEAR  ·  IATA", ex, ey - 655, L(26) - 0.7)
    dim = kit.shade_of(RED, 0.62)
    yrs = [(2020, L(26) - 0.7, 0.5, dim), (2021, W(26, "Forty") - 0.15, 0.8, RED), (2022, W(26, "three") - 0.15, 0.5, RED)]
    run = add(Bars(ex, zy, [dict(label="", value=F.NET_PROFIT[y], t=t, dur=d, rgb=rgb, fmt=(lambda v, y=y: neg(F.NET_PROFIT[y])))
                            for y, t, d, rgb in yrs], height=800, bar_w=520, pitch=1150, t_in=L(26) - 0.7, value_size=215))
    for k, (y, t, d, rgb) in enumerate(yrs):
        add(Txt(str(y), run.bar_x(k), zy - 55, 180, L(26) - 0.6 if k == 0 else t - 0.1, rgb=S.mute if k == 0 else S.ink))
    frame(L(26) + 0.45, ex - 60, ey, SW, SH, rot=0.3, light=(run.bar_x(0), ey), radius=2500)
    frame(W(26, "Forty") + 0.5, ex + 20, ey, SW, SH, zoom=Z * 1.03, rot=0.1, light=(run.bar_x(1), ey - 150), radius=1800, strength=0.5)
    frame(W(26, "three") + 0.5, ex + 110, ey - 10, SW, SH, zoom=Z * 1.06, rot=-0.2, light=(run.bar_x(2) - 250, ey - 200), radius=2100, strength=0.45)
    frame(E(26) - 0.2, ex + 130, ey - 10, SW, SH, zoom=Z * 1.07, rot=-0.3, light=(run.bar_x(2) - 250, ey - 200), radius=2100, strength=0.45)

    # ================================================================ F  lost against earned: lines 27-29
    fx, fy = ctx.st(2, 2, 1)
    assert round(F.lost_20_22 / 1e9) == 182 and round(F.made_23_26 / 1e9) == 146
    x0, full, bh = fx - 1700, 3050.0, 165
    sc = full / (F.lost_20_22 / 1e9)                                          # world px per $1B: both bars on one scale
    t182, t146 = W(27, "a hundred"), W(28, "a hundred")
    vs = add(Versus(fx - 175, fy - 110, full,
                    dict(value=F.lost_20_22, t=t182, label="LOST, 2020–22", rgb=RED, dur=0.01, hit=0.45, spin_from=L(27) - 0.5,
                         fmt=lambda v: neg(F.lost_20_22, 0)),
                    dict(value=F.made_23_26, t=t146, label="EARNED, 2023–26", rgb=GOLD, dur=0.01, hit=0.35, t_label=L(28) + 0.05,
                         spin_from=L(28) + 0.15, fmt=lambda v: bn(F.made_23_26)),
                    t_in=L(27) - 0.6, size=520, label_size=130))
    add(Txt("INCL. 2025 ESTIMATE AND 2026 FORECAST", vs.right.x, fy + 40, 92, W(28, "forecast") + 0.15, rgb=S.mute, track=0.06, max_w=1400))
    t3 = L(27) + 0.3                                                        # "Add it up": the three years stack
    yr, yg = fy + 250, fy + 465
    add(StackBar(x0, yr, bh, sc, [
        dict(value=F.NET_PROFIT[2020] / 1e9, t=t3, label="2020"),
        dict(value=F.NET_PROFIT[2021] / 1e9, t=t3 + 0.22, label="2021"),
        dict(value=F.NET_PROFIT[2022] / 1e9, t=t3 + 0.44, label="2022", where="after"),
    ], t_in=L(27) - 0.6, rgb=RED, label_size=105))
    made = add(StackBar(x0, yg, bh, sc, [
        dict(value=F.NET_PROFIT[2023] / 1e9, t=W(28, "Every") + 0.15, label="2023"),
        dict(value=F.NET_PROFIT[2024] / 1e9, t=W(28, "since"), label="2024"),
        dict(value=F.NET_PROFIT[2025] / 1e9, t=W(28, "then") + 0.15, label="2025 ESTIMATE"),
        dict(value=F.NET_PROFIT[2026] / 1e9, t=W(28, "forecast") - 0.05, label="2026 FORECAST", where="below"),
    ], t_in=L(28), rgb=GOLD, label_size=92))
    gx0, gx1 = made.end_x + 18, x0 + full
    t_not = W(29, "not")
    add(Block(gx0, yg - bh / 2 + 6, gx1, yg + bh / 2 - 6, t_not - 0.1, dur=0.35, rgb=RED, dash=(40, 28), width=12, radius=16))
    add(Stamp("NOT YET", (gx0 + gx1) / 2 + 30, yg - 20, size=150, rot=-7, t_in=W(29, "enough"), rgb=RED))
    note("NET PROFIT / LOSS BY YEAR  ·  IATA, JUNE 2026", x0, fy + 690, L(27) + 0.5, align="left")
    frame(L(27) + 0.45, fx - 40, fy, SW, SH, rot=-0.3, light=(vs.left.x, fy - 100), radius=2400)
    frame(E(27) - 0.1, fx - 20, fy, SW, SH, zoom=Z * 1.03, rot=-0.1, light=(vs.left.x, fy), radius=2400)
    frame(W(28, "forecast") + 0.3, fx + 40, fy + 10, SW, SH, zoom=Z * 1.04, rot=0.2, light=(vs.right.x - 100, fy + 250), radius=2200, strength=0.45)
    frame(t146 + 0.45, fx + 70, fy, SW, SH, zoom=Z * 1.07, rot=0.3, light=(vs.right.x, fy - 150), radius=2100, strength=0.45)
    frame(E(28) - 0.1, fx + 80, fy, SW, SH, zoom=Z * 1.08, rot=0.4, light=(vs.right.x, fy - 150), radius=2100, strength=0.45)
    frame(W(29, "enough") + 0.45, fx + 130, fy + 20, SW, SH, zoom=Z * 1.1, rot=-0.2, light=((gx0 + gx1) / 2 - 300, yg - 60), radius=1700, strength=0.5)
    frame(W(29, "So") + 0.6, fx + 110, fy + 10, SW, SH, zoom=Z * 1.06, rot=0.0, light=(fx + 300, fy + 100), radius=2400)
    ctx.route_out(2, (fx + 1560, fy - 330), W(29, "Follow") - 0.15)
    frame(E(29) + 0.3, fx + 260, fy - 40, SW, SH, zoom=Z * 1.02, rot=0.3, light=(fx + 1200, fy - 250), radius=2600)
