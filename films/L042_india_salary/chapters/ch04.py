"""Chapter IV · WHAT MOVES EARNINGS (lines 55-67; row 4, y = 9,000, running LEFT; stations 4A..4F at x = 27,000 ... 0).

4A (55-56) PLACE: 1F's two grids come back (cities 48, villages 14 in 100 salaried; each lights as the voice names its place)
           beside two bars on ONE scale from ₹0 (regular wage/salaried, ₹ / month, 2025): the cities bar rolls on and ₹26,247
           lands on "twenty-six", the villages bar and ₹17,841 on "seventeen"; line 56: one copy of the villages bar laid along
           the cities bar (+ a dashed remainder) and ≈ 1.5× (₹26,247 ÷ ₹17,841 = 1.47 · COMPUTED) lands on "half".
4B (57)    JOB: 2B's nine job-group bars come back small (one scale from ₹0, group averages); four copies of the lowest bar
           laid along the highest and ≈ 4.1× (COMPUTED) on "four".
4C (58-61) GENDER, HONESTLY. Chapter IV's revealing move: the camera arrives CLOSE on the earnings (line 58): a woman and a man
           painted as station-sign figures (same colour, same size), two bars on one scale from ₹0: ₹18,353 on "eighteen",
           ₹24,217 on "twenty-four"; line 59: the men's bar beyond the women's hatched, ≈ ₹76 PER ₹100 (COMPUTED) on
           "seventy-six", GROUP AVERAGES on "group", three small pictures (job groups, places, a clock) on "jobs", "places",
           "hours" (DIFFERENT JOBS, PLACES, HOURS painted once the line ends: the voice says those words). Line 60: the camera
           pulls back to reveal the hours: two station clocks whose hands sweep and two rows of hour cells (1 cell = 1 hour)
           fill to 42.9 and 50.8 (PLFS 2025, Statement 14); +7.9 HOURS on "eight"; PER HOUR ≈ ₹90 PER ₹100 (COMPUTED, rough:
           separate questions) on "ten". Line 61: NOT "EQUAL WORK, LESS PAY" painted on "not".
4D (62-63) PAPERWORK (non-farm salaried employees, 2025, Statement 10): three 100-cell squares paint in: 58.2% NO WRITTEN
           CONTRACT on "fifty-eight", 47.3% NO PAID LEAVE on "forty-seven", 51.7% NO SOCIAL SECURITY on "fifty-one".
4E (64-66) THE LABOUR CODES: a generic appointment letter (ILLUSTRATION: grey rows) slides out of its envelope on
           "appointment"; three dated steel plates: 21 NOV 2025 (LABOUR CODES IN FORCE) on "twenty-first", 8 MAY 2026 (THE
           FLOOR WAGE: BASED ON MINIMUM LIVING STANDARDS · A METHOD, NOT AN AMOUNT) on "later", MAR 2021 (THE EARLIER FLOOR
           ₹176 A DAY · NON-STATUTORY · AS STATED MARCH 2021) on "seventy-six", boxed on "advisory". No floor-wage amount, no
           minister, no praise.
4F (67)    WHAT MOVES EARNINGS in four lines (the chapter's figures, already landed); the platform's convex mirror shows a
           generic tax return (ILLUSTRATION) on "mirror"; NEXT: V · THE TAX MIRROR and the yellow arrow out LEFT; the station
           sinks back.
Facts from ctx.F only (FILM, STAGE-2 and STAGE-3 BLOCKS); every figure lands at once on its word ("?" before, or hidden).
"""
import kit

from items import (ACC, FINK, GHOST, INK, ON_ACC, SAL, UNLIT_FILL, Arrow, BoxMark, CellBar, CellSquare, ClockFace, DatePlate,
                   FigureGrid, Hatch, Inlay, LetterOut, LitTxt, MiniGrid, PaintBlock, PBar, PersonFig, PlatformMirror, Rule,
                   TileMarks, VBracket, Veil)

NOTE = (222, 220, 210)             # small notes on the platform (as chapters II-III)
Q_ON_ACC = (44, 36, 8)             # the '?' on a yellow block breathes between two dark inks
AXIS = (210, 208, 198)


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    Z = 0.9105
    res = doc.res()

    def hold(t_a, t_b, x, y, z=Z, dz=0.012, light=None, strength=0.22, radius=None):
        """two keys (a slow drift in) that hold a station from t_a to t_b (even rows drift LEFT)"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light, radius=radius)
        if t_b - t_a > 0.15:
            ctx.frame(t_b, x - 8, y + 4, zoom=z + dz, strength=strength, light=light, radius=radius)

    def txt(text, x, y, size, t_in, rgb=NOTE, font="condb", align="left", **k):
        return add(kit.Txt(text, x, y, size, t_in, rgb=rgb, font=font, align=align, track=k.pop("track", 0.03), **k))

    def inlay(text, x, y, size, t_in, lit_t=None, **k):
        k.setdefault("worn", False)
        k.setdefault("align", "left")
        return add(Inlay(text, x, y, size, t_in, lit_t=lit_t, **k))

    def land(x, y, size, text, t, q_from=None, rgb=FINK, align="left", font="fig", **k):
        return add(ctx.Land(x, y, size, 1.0, t, fmt=lambda v, s=text: s, align=align, rgb=rgb, font=font,
                            spin_from=q_from, **k))

    def tw(s, size, font="fig"):
        return kit.text_width(res, s, size, font, 0.0)

    def block(x, y, text, t, q_from, size=110, pad=90, h=None, t_block=None):
        """a key figure on a yellow painted block (laid out from q_from: '?' until its word); returns its width"""
        w = tw(text, size) + pad
        add(PaintBlock(x, y, w, h or size * 1.45, t_block if t_block is not None else q_from, dur=0.3))
        land(x, y + size * 0.34, size, text, t, q_from=q_from, rgb=ON_ACC, align="center", spin_rgb=(110, 90, 20),
             accent=Q_ON_ACC)
        return w

    # ======================================================================== 4A · PLACE: CITIES VS VILLAGES (lines 55-56)
    x, y = ctx.st(4, 0)
    tA = L(55) - 0.8
    t55p, t55c, t55n = W(55, "place"), W(55, "cities"), W(55, "twenty-six")
    t55v, t55s = W(55, "villages"), W(55, "seventeen")
    t56a, t56h = W(56, "About"), W(56, "half")
    inlay(F.S4A_HEAD, x - 1830, y - 700, 100, tA, lit_t=t55p, ghost=True, font="head", worn=True)
    txt(F.S4A_SUB, x - 1830, y - 630, 64, tA)
    MP = 55.0
    GX = x - 1830
    GY = (y - 565, y + 25)                                        # the two grids' tops (cities, villages)
    ROWY = (GY[0] + 5 * MP, GY[1] + 5 * MP)                       # the bars' centres
    XB = x - 1180
    SA = 0.0830                                                   # world px per rupee (one scale, from ₹0)
    nk = (F.F_N["city"], F.F_N["vill"])
    t_grid = (t55c - 0.1, t55v - 0.1)
    t_bar = (t55n - 0.40, t55s - 0.40)
    t_val = (t55n, t55s)
    lens = []
    for k, (name, v, s) in enumerate(F.S4A_ROWS):
        add(MiniGrid(GX, GY[k], MP, tA, nk[k], t_grid[k], rgb=SAL, dur=0.45 if k == 0 else 0.25, fig=0.86,
                     unlit_fill=UNLIT_FILL, sfx=False))
        L_ = v * SA
        lens.append(L_)
        yy = ROWY[k]
        inlay(name, XB, yy - 112, 80, tA, lit_t=t_grid[k], ghost=True, font="head")
        txt(F.S4A_GRID[k], XB + kit.text_width(res, name, 80, "head", 0.03) + 70, yy - 112, 64, tA + 0.2)
        add(PBar(XB, yy, L_, 150, t_bar[k], rgb=SAL, dur=0.4, lane=27_000 * SA, lane_early=t_bar[k] - tA, lane_out=t56h + 0.6))
        wq = tw(s, 100) + 80
        block(XB + L_ + 30 + wq / 2, yy, s, t_val[k], tA + 0.2 + 0.1 * k, size=100, pad=80, h=140)
    # the axis from ₹0 under the villages bar
    AXY = ROWY[1] + 118
    add(Rule((XB, AXY), (XB + 22_000 * SA, AXY), tA, dur=0.01, width=6, rgb=AXIS))
    for v_, s_ in F.S4A_TICKS:
        add(Rule((XB + v_ * SA, AXY), (XB + v_ * SA, AXY + 24), tA, dur=0.01, width=6, rgb=AXIS))
        txt(s_, XB + v_ * SA, AXY + 86, 64, tA, align="center")
    # line 56: one copy of the villages bar along the cities bar (+ a dashed remainder); ≈ 1.5× (COMPUTED)
    add(TileMarks(XB, ROWY[0], lens[1], 150, F.S4A_TILES, lens[0] - F.S4A_TILES * lens[1], t56a - 0.05, step=0.22))
    RX = x + 1330
    block(RX, ROWY[1] - 20, F.S4A_RATIO, t56h, tA + 0.3, size=130, pad=90, h=190)
    inlay(F.S4A_RATIO_SUB[0], RX + 490, ROWY[1] + 130, 64, t56h - 0.1, lit_t=t56h + 0.1, font="condb", rgb=FINK, align="right")
    inlay(F.S4A_RATIO_SUB[1], RX + 490, ROWY[1] + 200, 64, t56h - 0.1, lit_t=t56h + 0.15, font="condb", rgb=NOTE, align="right")
    txt(F.S4A_GRID_NOTE, XB, y + 610, 64, tA + 0.2)
    txt(F.S4A_SRC, x - 1830, y + 706, 64, tA + 0.2)
    hold(L(55) + 0.45, E(55), x, y, light=(x - 700, y - 100))
    ctx.frame(L(56) + 0.20, x - 10, y + 6, zoom=Z + 0.008, light=(x + 300, y - 150))
    ctx.frame(E(56) - 0.15, x - 16, y + 10, zoom=Z + 0.012, light=(x + 800, y + 100))

    # ======================================================================== 4B · JOB: 2B'S BARS, SMALL (line 57)
    x, y = ctx.st(4, 1)
    tB = L(57) - 0.8
    t57s, t57f = W(57, "spanned"), W(57, "four")
    inlay(F.S4B_HEAD, x - 1830, y - 700, 96, tB, lit_t=tB + 0.1, font="head", worn=True)
    txt(F.S4B_SUB, x - 1830, y - 630, 64, tB)
    SB = 0.0300
    XBb = x - 640
    RB, BHB = 106.0, 78.0
    yb = lambda k: y - 470 + RB * k                              # noqa: E731
    n_rows = len(F.S2B_ROWS)
    for k, (name, v, s) in enumerate(F.S2B_ROWS):
        end = k in (0, n_rows - 1)
        tr = L(57) + 0.05 + 0.05 * (n_rows - 1 - k)              # roll on bottom-up as the camera arrives
        add(PBar(XBb, yb(k), v * SB, BHB, tr, rgb=SAL, dur=0.3, sfx=(k == 0)))
        add(LitTxt(name, XBb - 36, yb(k) + 23, 72 if end else 64, tB, tB + 0.1, rgb=FINK if end else NOTE,
                   dim_rgb=GHOST, font="head" if end else "condb", align="right", track=0.03))
        if end:
            txt(s, XBb + v * SB + 30, yb(k) + 25, 74, tr + 0.3, rgb=FINK, font="head")
    AXB = yb(n_rows - 1) + 70
    add(Rule((XBb, AXB), (XBb + 50_000 * SB + 30, AXB), tB, dur=0.01, width=6, rgb=AXIS))
    for v_, s_ in F.S2B_TICKS:
        add(Rule((XBb + v_ * SB, AXB), (XBb + v_ * SB, AXB + 24), tB, dur=0.01, width=6, rgb=AXIS))
        txt(s_, XBb + v_ * SB, AXB + 86, 64, tB, align="center")
    seg = F.S2B_ROWS[-1][1] * SB
    WMX = F.S2B_ROWS[0][1] * SB
    add(TileMarks(XBb, yb(0), seg, BHB, F.S2B_TILES, WMX - F.S2B_TILES * seg, t57s - 0.05, step=0.13))
    BXb = x + 1440
    block(BXb, y - 200, F.S4B_RATIO, t57f, tB + 0.2, size=150, pad=90, h=220)
    inlay(F.S4B_RATIO_SUB[0], BXb, y - 20, 70, t57f - 0.1, lit_t=t57f + 0.1, font="condb", rgb=FINK, align="center")
    inlay(F.S4B_RATIO_SUB[1], BXb, y + 56, 66, t57f - 0.1, lit_t=t57f + 0.15, font="condb", rgb=NOTE, align="center")
    txt(F.S4B_SRC, x - 1830, y + 706, 64, tB + 0.2)
    hold(L(57) + 0.40, E(57) - 0.10, x, y, light=(x - 200, y - 200))

    # ======================================================================== 4C · GENDER, HONESTLY (lines 58-61)
    x, y = ctx.st(4, 2)
    tC = L(58) - 0.8
    t58g, t58w, t58e = W(58, "gender"), W(58, "Women"), W(58, "eighteen")
    t58m, t58t = W(58, "men", nth=1), W(58, "twenty-four")
    t59s, t59g = W(59, "seventy-six"), W(59, "group")
    t59j, t59p, t59h = W(59, "jobs"), W(59, "places"), W(59, "hours")
    t60, t60e, t60r, t60t = L(60), W(60, "eight"), W(60, "roughly"), W(60, "ten")
    t61n = W(61, "not")
    inlay(F.S4C_HEAD, x - 1830, y - 700, 96, tC, lit_t=t58g, ghost=True, font="head", worn=True)
    txt(F.S4C_SUB, x - 1830, y - 630, 64, tC)
    # the earnings: two painted people (the station-sign figures, same colour, same size) and two bars on ONE scale from ₹0
    XG = x - 1600
    SG = 0.0537
    RY_ = (y - 400, y - 150)
    t_row = ((t58w, t58e), (t58m, t58t))
    glen = []
    for k, (name, v, s) in enumerate(F.S4C_ROWS):
        yy = RY_[k]
        add(PersonFig(x - 1745, yy + 5, 205, tC + 0.1 * k, rgb=SAL, skirt=(k == 0)))
        inlay(name, XG, yy - 74, 76, tC, lit_t=t_row[k][0] - 0.05, ghost=True, font="head")
        L_ = v * SG
        glen.append(L_)
        add(PBar(XG, yy, L_, 100, t_row[k][1] - 0.40, rgb=SAL, dur=0.4, lane=25_000 * SG, lane_early=t_row[k][1] - 0.40 - tC,
                 lane_out=t59s + 0.5))
        wq = tw(s, 96) + 80
        block(XG + L_ + 30 + wq / 2, yy, s, t_row[k][1], tC + 0.2 + 0.1 * k, size=96, pad=80, h=134)
    AXG = RY_[1] + 80
    add(Rule((XG, AXG), (XG + 25_000 * SG, AXG), tC, dur=0.01, width=6, rgb=AXIS))
    for v_, s_ in F.S4A_TICKS:
        add(Rule((XG + v_ * SG, AXG), (XG + v_ * SG, AXG + 24), tC, dur=0.01, width=6, rgb=AXIS))
        txt(s_, XG + v_ * SG, AXG + 86, 64, tC, align="center")
    # line 59: the men's bar beyond the women's hatched (the gap); ≈ ₹76 PER ₹100 (COMPUTED)
    add(Rule((XG + glen[0], RY_[0] + 60), (XG + glen[0], RY_[1] + 56), t59s - 0.25, dur=0.3, width=8, rgb=ACC, dash=(22, 14)))
    add(Hatch(XG + glen[0], RY_[1] - 50, XG + glen[1], RY_[1] + 50, t59s - 0.1, rgb=ON_ACC, alpha=0.55, step=30, width=8,
              outline=False, z=40))
    RXc = x - 1090
    block(RXc, y + 110, F.S4C_RATIO, t59s, tC + 0.3, size=100, pad=90, h=140)
    inlay(F.S4C_RATIO_SUB[0], RXc, y + 245, 64, t59s - 0.1, lit_t=t59s + 0.1, font="condb", rgb=FINK, align="center")
    inlay(F.S4C_RATIO_SUB[1], RXc, y + 315, 64, t59s - 0.1, lit_t=t59s + 0.15, font="condb", rgb=NOTE, align="center")
    # GROUP AVERAGES on "group"; three small pictures on "jobs", "places", "hours"; their words painted once line 59 ends
    GXa = x - 480
    inlay(F.S4C_GROUP, GXa, y + 140, 84, t59g - 0.3, lit_t=t59g, font="head", rgb=FINK)
    ix = GXa + tw(F.S4C_GROUP, 84, "head") + 90
    for j in range(3):                                            # job groups: three little bars
        add(PBar(ix + 30 + j * 46, y + 150, 40 + 35 * j, 32, t59j - 0.05 + 0.05 * j, rgb=SAL, dur=0.25, vertical=True,
                 sfx=(j == 0)))
    add(FigureGrid(ix + 190, y + 40, 38, 3, 3, t59p - 0.3, [dict(rgb=SAL if i in (0, 4, 8) else None, lit_t=t59p + 0.03 * i,
                                                                 dur=0.2) for i in range(9)], fig=0.9, unlit_fill=UNLIT_FILL,
                   squares=False, sfx=False))
    add(ClockFace(ix + 410, y + 96, 58, t59h - 0.3, spin_t=t59h - 0.05, turns=1.0, dur=0.8, sfx=False))
    inlay(F.S4C_DIFF, GXa, y + 235, 70, E(59) + 0.02, lit_t=E(59) + 0.05, font="condb", rgb=FINK)
    # line 60 (revealed by the pull-back): the hours, two clocks and two rows of hour cells (1 cell = 1 hour)
    HX = x + 420
    CWc = 18.0
    inlay(F.S4C_HOURS_HEAD, x + 180, y - 560, 76, t60 - 0.1, lit_t=t60 + 0.2, font="head", rgb=FINK)
    hours_t = (t60 + 0.35, t60 + 0.30)
    hdur = (0.85, 1.0)
    for k, (name, hv, hs) in enumerate(F.S4C_HOURS):
        yy = RY_[k]
        add(ClockFace(x + 260, yy, 84, tC, spin_t=hours_t[k], turns=hv / 12.0, dur=hdur[k] + 0.2))
        add(CellBar(HX, yy, F.S4C_CELLS * CWc, 92, tC, [dict(n=hv, rgb=SAL, lit_t=hours_t[k], dur=hdur[k])], n=F.S4C_CELLS,
                    gap=5.0))
        inlay(hs, HX + F.S4C_CELLS * CWc, yy - 66, 70, hours_t[k] + hdur[k] - 0.2, lit_t=hours_t[k] + hdur[k], font="head",
              rgb=FINK, align="right")
    we, me = HX + F.S4C_HOURS[0][1] * CWc, HX + F.S4C_HOURS[1][1] * CWc
    add(Rule((we, RY_[0] + 52), (we, RY_[1] + 80), t60e - 0.3, dur=0.3, width=8, rgb=ACC, dash=(22, 14)))
    add(Rule((we, RY_[1] + 80), (me, RY_[1] + 80), t60e - 0.1, dur=0.25, width=10, rgb=ACC))
    inlay(F.S4C_MORE, (we + me) / 2, RY_[1] + 170, 76, t60e - 0.2, lit_t=t60e, font="head", rgb=ACC, align="center")
    PX = x + 1330
    inlay(F.S4C_PERHOUR_HEAD, PX, y + 300, 80, t60 + 0.2, lit_t=W(60, "per") - 0.05, ghost=True, font="head", rgb=FINK,
          align="center")
    block(PX, y + 420, F.S4C_PERHOUR, t60t, t60 + 0.3, size=96, pad=90, h=136)
    inlay(F.S4C_PERHOUR_SUB[0], x + 1830, y + 560, 64, t60t - 0.1, lit_t=t60t + 0.1, font="condb", rgb=FINK, align="right")
    inlay(F.S4C_PERHOUR_SUB[1], x + 1830, y + 630, 64, t60r - 0.2, lit_t=t60t + 0.2, font="condb", rgb=NOTE, align="right")
    txt(F.S4C_CELL, x - 300, y + 706, 64, t60 + 0.2)
    # line 61: not a same-work comparison
    inlay(F.S4C_NOT, x - 1830, y + 600, 92, t61n - 0.3, lit_t=t61n, font="head", rgb=ACC)
    # the camera: arrives CLOSE on the earnings (the hours column waits off frame); pulls back on line 60 to reveal the hours
    ctx.frame(L(58) + 0.40, x - 430, y - 160, zoom=1.20, strength=0.20, light=(x - 900, y - 250))
    ctx.frame(E(58), x - 436, y - 160, zoom=1.202, strength=0.20, light=(x - 700, y - 300))
    ctx.frame(L(59) + 0.25, x - 440, y - 160, zoom=1.203, strength=0.20, light=(x - 1000, y + 100))
    ctx.frame(E(59) - 0.05, x - 446, y - 160, zoom=1.205, strength=0.20, light=(x - 300, y + 100))
    ctx.frame(t60 + 0.55, x - 6, y + 4, zoom=Z + 0.004, light=(x + 800, y - 300))
    ctx.frame(t60t + 0.3, x - 10, y + 6, zoom=Z + 0.008, light=(x + 900, y + 150))
    ctx.frame(L(61) + 0.25, x - 14, y + 8, zoom=Z + 0.010, light=(x - 1000, y + 400))
    ctx.frame(E(61) - 0.15, x - 18, y + 10, zoom=Z + 0.012, light=(x - 900, y + 300))

    # ======================================================================== 4D · PAPERWORK: THREE 100-CELL SQUARES (lines 62-63)
    x, y = ctx.st(4, 3)
    tD = L(62) - 0.7
    t62p, t62s, t62f = W(62, "paperwork"), W(62, "salaried"), W(62, "fifty-eight")
    t63f, t63o = W(63, "Forty-seven"), W(63, "fifty-one")
    inlay(F.S4D_HEAD, x - 1830, y - 700, 96, tD, lit_t=t62p, ghost=True, font="head", worn=True)
    txt(F.S4D_SUB, x - 1830, y - 630, 64, tD)
    CS = 82.0
    SQX = (x - 1240, x, x + 1240)
    SQY = y - 440
    t_sq = (t62f, t63f, t63o)
    t_name = (t62s, t63f - 0.25, t63o - 0.25)
    for k, ((name, v), val) in enumerate(zip(F.S4D_SQ, F.S4D_VAL)):
        cx = SQX[k]
        inlay(name, cx, SQY - 80, 76, tD, lit_t=t_name[k], ghost=True, font="head", align="center")
        add(CellSquare(cx - 5 * CS, SQY, CS, tD, v, t_sq[k] - 0.35, dur=0.85, rgb=SAL))
        block(cx, SQY + 10 * CS + 90, val, t_sq[k], tD + 0.2 + 0.1 * k, size=110, pad=90, h=150)
    txt(F.S4D_SS_NOTE, x - 1830, y + 632, 64, t63o - 0.2, rgb=NOTE)
    txt(F.S4D_SRC, x - 1830, y + 706, 64, tD + 0.2)
    hold(L(62) + 0.40, E(62), x, y, light=(x - 1240, y - 100))
    ctx.frame(L(63) + 0.20, x - 10, y + 6, zoom=Z + 0.006, light=(x, y - 100))
    ctx.frame(t63o + 0.3, x - 14, y + 8, zoom=Z + 0.009, light=(x + 1240, y - 100))
    ctx.frame(E(63) - 0.15, x - 18, y + 10, zoom=Z + 0.012, light=(x + 600, y))

    # ======================================================================== 4E · THE LABOUR CODES (lines 64-66)
    x, y = ctx.st(4, 4)
    tE = L(64) - 0.7
    t64l, t64t, t64a, t64le = W(64, "Labour"), W(64, "twenty-first"), W(64, "appointment"), W(64, "letters")
    t65f, t65l, t65m = W(65, "floor"), W(65, "later"), W(65, "method")
    t66o, t66s, t66a = W(66, "old"), W(66, "seventy-six"), W(66, "advisory")
    inlay(F.S4E_HEAD, x - 1830, y - 700, 100, tE, lit_t=t64l, ghost=True, font="head", worn=True)
    # the letter: a generic appointment letter slides out of its envelope (ILLUSTRATION)
    inlay(F.S4E_LETTER, x - 1830, y - 560, 76, t64le - 0.3, lit_t=t64le, font="head", rgb=FINK)
    txt(F.S4E_LETTER_NOTE, x - 1830, y + 660, 64, tE)
    add(LetterOut(x - 1130, y + 300, 860, 520, tE, t64a - 0.15, dist=470))
    # three dated steel plates, lit in the voice's order
    PXp = x - 30
    TXp = x + 330
    DPW = 600.0
    rows_y = (y - 440, y - 90, y + 250)
    add(DatePlate(PXp, rows_y[0], DPW, 130, tE, F.S4E_PLATES[0], t64t))
    inlay(F.S4E_ROW1[0], TXp, rows_y[0] - 8, 76, tE, lit_t=t64l, ghost=True, font="head")
    inlay(F.S4E_ROW1[1], TXp, rows_y[0] + 66, 64, t64le - 0.3, lit_t=t64le, font="condb", rgb=NOTE)
    add(DatePlate(PXp, rows_y[1], DPW, 130, tE, F.S4E_PLATES[1], t65l))
    inlay(F.S4E_FLOOR_HEAD, TXp, rows_y[1] - 8, 76, tE, lit_t=t65f - 0.05, ghost=True, font="head")
    inlay(F.S4E_FLOOR[1], TXp, rows_y[1] + 66, 64, t65l - 0.3, lit_t=t65l, font="condb", rgb=NOTE)
    inlay(F.S4E_FLOOR[2], TXp, rows_y[1] + 136, 64, t65m - 0.3, lit_t=t65m, font="condb", rgb=ACC)
    add(DatePlate(PXp, rows_y[2], DPW, 130, tE, F.S4E_PLATES[2], t66o))
    inlay(F.S4E_OLD_HEAD, TXp, rows_y[2] - 8, 76, tE, lit_t=t66o - 0.05, ghost=True, font="head")
    wq = tw(F.S4E_OLD[0], 100) + 80
    block(TXp + wq / 2, rows_y[2] + 130, F.S4E_OLD[0], t66s, tE + 0.2, size=100, pad=80, h=140)
    inlay(F.S4E_OLD[1], TXp + wq + 40, rows_y[2] + 160, 80, t66s - 0.2, lit_t=t66s, font="head", rgb=FINK)
    inlay(F.S4E_OLD_SUB, TXp, rows_y[2] + 270, 64, t66s - 0.2, lit_t=t66s + 0.1, font="condb", rgb=FINK)
    nsw = kit.text_width(res, F.S4E_OLD_SUB.split(" · ")[0], 64, "condb", 0.03)
    add(BoxMark(TXp - 18, rows_y[2] + 210, TXp + nsw + 18, rows_y[2] + 292, t66a - 0.05, width=10))
    inlay(F.S4E_FLOOR[0], x + 1730, y + 636, 64, t65l - 0.3, lit_t=t65l + 0.1, font="condb", rgb=NOTE, align="right")
    txt(F.S4E_CODES, x + 1730, y + 706, 64, E(65) + 0.02, align="right")
    hold(L(64) + 0.40, E(64), x, y, light=(x - 1100, y))
    ctx.frame(L(65) + 0.25, x - 10, y + 6, zoom=Z + 0.006, light=(x + 700, y - 100))
    ctx.frame(L(66) + 0.25, x - 14, y + 8, zoom=Z + 0.009, light=(x + 700, y + 300))
    ctx.frame(E(66) - 0.15, x - 18, y + 10, zoom=Z + 0.012, light=(x + 500, y + 300))

    # ======================================================================== 4F · WHAT MOVES EARNINGS; NEXT: V (line 67)
    x, y = ctx.st(4, 5)
    tF = L(67) - 0.6
    t67m = W(67, "mirror")
    inlay(F.S4F_HEAD, x - 1830, y - 700, 96, tF, lit_t=tF + 0.1, font="head", worn=True)
    for k, (name, val) in enumerate(F.S4F_RECAP):
        yy = y - 500 + 150 * k
        txt(name, x - 1830, yy, 76, tF, rgb=NOTE, font="head")
        txt(val, x - 1200, yy, 84, tF, rgb=FINK, font="head")
    txt(F.S4F_NOTE, x - 1830, y - 500 + 150 * 4 - 30, 64, tF)
    add(PlatformMirror(x + 1080, y - 190, 470, tF, show_t=t67m - 0.1, glint_t=t67m - 0.05, kind="form"))
    txt(F.S4F_MIRROR, x + 1080, y + 600, 64, tF + 0.2, align="center")
    inlay(F.S4F_NEXT, x - 1830, y + 560, 76, L(67) - 0.2, lit_t=L(67) + 0.1, font="condb", rgb=FINK)
    add(Arrow((x - 700, y + 650), (x - 1790, y + 650), L(67) + 0.35, dur=0.4, width=14, head=60, rgb=ACC))
    hold(L(67) + 0.35, E(67) - 0.15, x, y, light=(x + 300, y - 100))
    add(Veil(ctx.board, x - 2000, y - 900, x + 2000, y + 840, E(67) + 0.1, strength=0.30))
