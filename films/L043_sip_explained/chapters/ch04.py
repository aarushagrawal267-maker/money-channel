"""Chapter IV · REAL HISTORY (lines 54-66; row 4, aisle 4, running LEFT; stations 4A..4F at x = 27,000 ... 0, y = 9,000).

PAST (F.PAST_A / F.PAST_B: "PAST · INDEX, NOT A FUND / BEFORE COSTS AND TAX · COMPUTED") and F.SRC_TRI on every frame of the
chapter (every station shows real windows). No cause is given for any fall: dates and figures only.
4A (54-56) ALL TEN-YEAR WINDOWS: 211 wheat grains drop into a unit histogram in start order (1-point bins of XIRR from 0% to 24%,
           true scale: one grain = one window, F.S4A_TOKENS = HIST10); 211 on "eleven"; line 55: a vermilion chalk line at 0%,
           NONE LOST on "lost"; a dashed line at the median, MEDIAN 13.5% on "thirteen"; line 56: the 5 grains under 8% turn
           vermilion on "five", a dashed 8% line and 5 UNDER 8% on "eight"; a slate: 4 OF THE 5 END MAR–JUN 2020 and their dates
           as the voice reaches "the dates"; the best grain (23.2%, 1A's first saver) ringed as the camera leaves.
4B (57)    THE BEST OF 211: the index's month-end closes Jan 2000 - Sep 2010 (the fall before the start pale), the window's path
           chalked point by point from "October" (3 OCT 2000 first instalment, TRI_FIRST), a lit band; 23.2% A YEAR on
           "twenty-three" (with 1A's ₹12 LAKH IN → ₹40.8 LAKH).
4C (58-59) THE 2008 RIDE: 24 month-end bins (S2008_PATH: money put in = jute, the part lost = hatched, the value above it =
           wheat) fill month by month; CHAPTER IV's REVEALING MOVE: the camera arrives shifted onto 2008 and glides right into
           2009 on "After two years"; ₹1 LAKH PUT IN on "one", ≈ ₹62,000 on "sixty-two" (the Oct 2008 bin ringed; the index
           −59.5% peak to low on "peak"); +31% on "thirty-one" (the Dec 2009 bin ringed); TEN YEARS: 12.7% A YEAR on "twelve".
4D (60-63) THE WORST OF 211: the index's month-end closes Apr 2010 - Dec 2019 chalked on "April"; the crash (14 Jan, 31 Jan,
           28 Feb, 23 Mar, 31 Mar 2020) chalked vermilion from "fourteenth", the two days marked, −38% on "thirty-eight"; the
           saver's pot (a bin: jute ₹11.9-12 lakh, wheat to ₹19.7 lakh on 28 Feb 2020, COMPUTED) collapses to ₹15.2 lakh in the
           last month; line 62: 4.6% A YEAR vs ≈ 5.9% A YEAR (CPI, SRC_CPI, COMPUTED) as two bars on one scale; line 63: ANSWER A
           (a NEW slate with a vermilion tick on "nothing": NO: SAME ₹10,000 · SAME INDEX / MARCH 2020: ₹19.7 → ₹15.2 LAKH / THE
           DATES DECIDED).
4E (64)    12 MORE SACKS: twelve sacks drop into APR 2020 - MAR 2021 slots on "Twelve"; the pot lifts: PUT IN: ₹13.2 LAKH (the red
           line) on "thirteen", ₹27.8 LAKH on "twenty-seven", 12.9% A YEAR.
4F (65-66) ALL FIVE-YEAR WINDOWS: 271 thin bars by start month roll up; the one below 0% lit vermilion on "one" and ringed on
           "lose" (APR 2015 – MAR 2020 · −2.8% A YEAR, ₹6 LAKH IN → ₹5.58 LAKH); line 66: BEFORE COSTS AND TAX underlined on
           "costs"; NEXT: V · COSTS AND TAX and the arrow out LEFT; the station sinks back.
Facts from ctx.F only (the STAGE-3 BLOCK); every figure lands at once on its word ("?" before, or hidden); plotted points are
research values only (month-end closes, the listed days, the windows).
"""
import math
from datetime import date

import kit

from items import (ACC, FINK, FMUTE, GRAIN, JUTE, Arrow, ChalkLine, ChalkPath, Dot, FlatBar, GrainBin, GrainTokens, Inlay,
                   MonthBins, Ring, Rule, SackRow, Slate, StripBars, TickMark, Veil, Flash)

Q_RGB = (150, 150, 146)
GRID_RGB = (110, 110, 106)


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    Z = 0.9105
    res = doc.res()

    def hold(t_a, t_b, x, y, z=Z, dz=0.006, light=None, strength=0.22, radius=None):
        """two keys (a slow drift in; even rows drift LEFT) that hold a station from t_a to t_b"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light, radius=radius)
        if t_b - t_a > 0.15:
            ctx.frame(t_b, x - 6, y + 3, zoom=z + dz, strength=strength, light=light, radius=radius)

    def txt(text, x, y, size, t_in, rgb=FMUTE, font="condb", align="left", **k):
        return add(kit.Txt(text, x, y, size, t_in, rgb=rgb, font=font, align=align, track=k.pop("track", 0.03), **k))

    def chalk(text, x, y, size, t_in, lit_t=None, **k):
        return add(Inlay(text, x, y, size, t_in, lit_t=lit_t, **k))

    def land(x, y, size, text, t, q_from=None, rgb=FINK, align="left", font="fig", **k):
        """a fact that lands at once on its word ("?" for each digit from q_from)"""
        return add(ctx.Land(x, y, size, 1.0, t, fmt=lambda v, s=text: s, align=align, rgb=rgb, font=font,
                            spin_from=q_from, spin_rgb=k.pop("spin_rgb", Q_RGB), **k))

    def tw(s, size, font="condb"):
        return kit.text_width(res, s, size, font, 0.03)

    def past(x, y, t_in, align="right", y0=-700):
        """PAST (two lines) and the source, on every frame of the chapter; returns the x extent of 'BEFORE COSTS AND TAX'"""
        xr = x + 1830 if align == "right" else x - 1830
        txt(F.PAST_A, xr, y + y0, 72, t_in, rgb=ACC, align=align)
        txt(F.PAST_B, xr, y + y0 + 85, 72, t_in, rgb=FMUTE, align=align)
        txt(F.SRC_TRI, xr, y + y0 + 170, 72, t_in, rgb=FMUTE, align=align)
        wb = tw(F.PAST_B, 72)
        x0 = xr - wb if align == "right" else xr
        return x0, x0 + tw(F.PAST_B.split(" · ")[0], 72)

    def axis_y(x_ax, base, ticks, ppv, x1, t_in, fmt_rgb=FMUTE):
        """a vertical chalk axis from 0 with dashed grid lines behind the chart and tick labels left of it"""
        top = base - max(v for v, _s in ticks) * ppv - 60
        add(Rule((x_ax, base), (x_ax, top), t_in, dur=0.01, width=9, rgb=FMUTE))
        for v, s in ticks:
            yy = base - v * ppv
            add(Rule((x_ax - 18, yy), (x1, yy), t_in, dur=0.01, width=4, rgb=GRID_RGB, dash=(18, 26), z=25))
            txt(s, x_ax - 34, yy + 26, 72, t_in, rgb=fmt_rgb, align="right")

    # ======================================================================== 4A · ALL TEN-YEAR WINDOWS (lines 54-56)
    x, y = ctx.st(4, 0)
    tA = L(54) - 0.8
    chalk(F.S4A_HEAD, x - 1830, y - 700, 104, tA, lit_t=L(54) + 0.1, ghost=True, font="head", align="left")
    t54j, t54e = W(54, "July"), W(54, "eleven")
    txt(F.S4A_SUB, x - 1830, y - 615, 72, t54j, rgb=FMUTE)
    past(x, y, tA)
    X0, PB, YB = x - 1680, 140.0, y + 450                     # 0% at X0; 140 px per 1-point bin; the grains' floor
    nb = F.S4A_BINS[1]
    add(Rule((X0 - 20, YB + 14), (X0 + nb * PB + 20, YB + 14), tA, dur=0.01, width=9, rgb=FMUTE))
    for v, s in F.S4A_TICKS:
        xx = X0 + v * PB
        add(Rule((xx, YB + 14), (xx, YB + 40), tA, dur=0.01, width=7, rgb=FMUTE))
        txt(s, xx, YB + 105, 72, tA, rgb=FMUTE, align="center")
    txt(F.S4A_AXIS, X0, YB + 200, 72, tA, rgb=FMUTE)
    t_d0, t_d1 = L(54) + 0.40, t54e - 0.25                    # 211 grains drop in start order
    n = len(F.S4A_TOKENS)
    t56f, t56e, t56p, t56d, t56w = W(56, "five"), W(56, "eight"), W(56, "percent"), W(56, "dates"), W(56, "which")
    best_i = max(range(n), key=lambda i: F.S4A_TOKENS[i][0])
    toks = add(GrainTokens(X0, YB, PB, 3, 44.0, [(b, t_d0 + (t_d1 - t_d0) * i / (n - 1), lit) for i, (b, lit) in enumerate(F.S4A_TOKENS)],
                           tA, lit_t=t56f, ring=(best_i, E(56) - 0.35)))
    land(x - 1830, y - 380, 170, F.S4A_COUNT, t54e, q_from=L(54) + 0.3, rgb=ACC)
    txt(F.S4A_COUNT_SUB, x - 1830, y - 285, 72, t54e + 0.1, rgb=FMUTE)
    # line 55: none lost (a vermilion chalk line at 0%); the median
    t55l, t55t = W(55, "lost"), W(55, "thirteen")
    add(ChalkLine((X0, YB + 30), (X0, y + 120), t55l - 0.1, dur=0.3, width=14))
    chalk(F.S4A_NONE[0], X0 + 40, y + 250, 96, t55l, rgb=ACC, font="head", align="left")
    txt(F.S4A_NONE[1], X0 + 40, y + 335, 72, t55l + 0.15, rgb=FINK)
    xm = X0 + F.MEDIAN10 * 100 * PB
    add(Rule((xm, YB), (xm, y - 245), t55t - 0.15, dur=0.35, width=10, rgb=FINK, dash=(30, 22)))
    land(xm, y - 275, 90, F.S4A_MEDIAN, t55t, q_from=L(55) + 0.2, rgb=FINK, font="head", align="center")
    # line 56: the five under 8% (vermilion on "five"), the 8% line, and the dates they ended
    x8 = X0 + 8 * PB
    add(Rule((x8, YB), (x8, y + 30), t56e - 0.1, dur=0.3, width=10, rgb=ACC, dash=(26, 20)))
    land(x - 1830, y - 80, 100, F.S4A_LOW, t56e, q_from=L(56), rgb=ACC, font="head")
    SX, SY, SWd, SH_ = x + 1265, y - 125, 1130, 600
    add(Slate(SX, SY, SWd, SH_, tA, [(F.S4A_DATES_HEAD, 80, "condb", ACC, t56p)]
              + [(s_, 72, "condb", FINK, t56p + 0.30 + 0.20 * k) for k, s_ in enumerate(F.S4A_DATES)]
              + [(F.S4A_DATES_5TH, 72, "condb", FMUTE, t56w - 0.05)], pad=60, gap=1.30, qmark=True))
    hold(L(54) + 0.40, E(54) - 0.10, x + 20, y, light=(x + 200, y + 200))
    hold(L(55) + 0.30, E(55) - 0.10, x, y + 5, light=(x - 800, y + 200))
    hold(L(56) + 0.30, E(56) + 0.25, x - 20, y + 10, light=(x + 300, y))

    # ======================================================================== 4B · THE BEST OF 211 (line 57)
    x, y = ctx.st(4, 1)
    tB = L(57) - 0.8
    chalk(F.S4B_HEAD, x - 1830, y - 700, 104, tB, lit_t=L(57) + 0.1, ghost=True, font="head", align="left")
    t57o, t57a, t57b, t57t = W(57, "October"), W(57, "after"), W(57, "boom"), W(57, "twenty-three")
    txt(F.S4B_WIN, x - 1830, y - 615, 72, t57o, rgb=FINK)
    past(x, y, tB)
    X0, X1, YB, PPI = x - 1560, x + 760, y + 420, 0.105
    pts_raw = [(d, v) for _ym, d, v in F.S4B_PATH[:F.S4B_PRE]] + [F.TRI_FIRST[(2000, 10)]] + [(d, v) for _ym, d, v in F.S4B_PATH[F.S4B_PRE:]]
    assert pts_raw[F.S4B_PRE][0] == F.BEST10["start"] and [d for d, _v in pts_raw] == sorted(d for d, _v in pts_raw)
    D0, D1 = pts_raw[0][0], pts_raw[-1][0]
    X = lambda d: X0 + (d - D0).days / (D1 - D0).days * (X1 - X0)       # noqa: E731
    Y = lambda v: YB - v * PPI                                          # noqa: E731
    axis_y(X0 - 30, YB, F.S4B_TICKS, PPI, X1 + 20, tB)
    add(Rule((X0 - 30, YB), (X1 + 20, YB), tB, dur=0.01, width=9, rgb=FMUTE))
    txt("0", X0 - 64, YB + 26, 72, tB, rgb=FMUTE, align="right")
    for yr, s in F.S4B_YEARS:
        xx = X(date(yr, 1, 31)) if yr > 2000 else X(D0)
        add(Rule((xx, YB), (xx, YB + 24), tB, dur=0.01, width=6, rgb=FMUTE))
        txt(s, xx, YB + 95, 72, tB, rgb=FMUTE, align="center")
    txt(F.S4B_AXIS, X0 - 30, YB + 190, 72, tB, rgb=FMUTE)
    pts = [(X(d), Y(v)) for d, v in pts_raw]
    xs_, xe_ = pts[F.S4B_PRE][0], pts[-1][0]
    add(ChalkPath(pts, tB, (t57o - 0.05, t57b + 0.30), pre=F.S4B_PRE, width=10, dot=5.5, band=(xs_ - 10, xe_ + 10, t57o)))
    txt(F.S4B_PRE_NOTE, X0, Y(2600), 72, t57a, rgb=FMUTE)
    add(Dot(pts[F.S4B_PRE][0], pts[F.S4B_PRE][1], 14, t57o))
    txt(F.S4B_ENDS[0], xs_ - 40, pts[F.S4B_PRE][1] + 120, 72, t57o + 0.05, rgb=FINK)
    add(Dot(xe_, pts[-1][1], 14, t57b + 0.30))
    txt(F.S4B_ENDS[1], xe_ - 40, pts[-1][1] - 40, 72, t57b + 0.30, rgb=FINK, align="right")
    SBX, SBY = x + 1385, y - 80
    add(Slate(SBX, SBY, 860, 760, tB, [
        (F.S4B_WIN, 72, "condb", FMUTE, t57o),
        (F.S4B_XIRR, 100, "fig", ACC, t57t),
        (F.S4B_VAL[0], 80, "head", FINK, t57t + 0.15),
        (F.S4B_VAL[1], 100, "fig", FINK, t57t + 0.15)], pad=60, gap=1.40, qmark=True, align="center"))
    hold(L(57) + 0.35, E(57) + 0.10, x + 20, y, light=(x - 300, y - 100))

    # ======================================================================== 4C · THE 2008 RIDE (lines 58-59), the glide
    x, y = ctx.st(4, 2)
    tC = L(58) - 0.8
    t58j, t58p, t58o, t58s, t58t = W(58, "January"), W(58, "peak"), W(58, "one"), W(58, "sixty-two"), W(58, "ten")
    t59a, t59y, t59t, t59w = W(59, "After"), W(59, "years"), W(59, "thirty-one"), W(59, "twelve")
    chalk(F.S4C_HEAD, x - 1830, y - 700, 96, t58j, font="head", align="left")
    past(x, y, tC, align="left", y0=-615)
    BX0, PBC, BW, YBC, PPV = x - 1380, 122.0, 84.0, y + 450, 700.0 / F.S4C_TOP
    fills = []
    for k in range(24):                                       # Jan-Oct 2008 fill up to "sixty-two"; the rest up to "years"
        if k < 10:
            fills.append(t58j + 0.05 + (t58s - 0.35 - t58j - 0.05) * k / 9)
        else:
            fills.append(t58t + 0.15 + (t59y - 0.15 - t58t - 0.15) * (k - 10) / 13)
    mb = add(MonthBins(BX0, YBC, PBC, BW, PPV, F.S4C_TOP, [(p, v, tf) for (_d, p, v), tf in zip(F.S4C_PATH, fills)], tC))
    AXC = BX0 - 110
    axis_y(AXC, YBC, F.S4C_TICKS, PPV, mb.xc(23) + 70, tC)
    txt("₹0", AXC - 34, YBC + 26, 72, tC, rgb=FMUTE, align="right")
    t_glide = t59a - 0.05
    for k in range(24):
        txt(F.S4C_MON[k % 12], mb.xc(k), YBC + 100, 72, tC if k < 12 else t_glide + 0.3, rgb=FMUTE, align="center")
    txt(F.S4C_PATH[0][0].strftime("%Y"), (mb.xc(0) + mb.xc(11)) / 2, YBC + 195, 80, tC, rgb=FINK, font="head", align="center")
    txt(F.S4C_PATH[12][0].strftime("%Y"), (mb.xc(12) + mb.xc(23)) / 2, YBC + 195, 80, t_glide + 0.3, rgb=FINK, font="head",
        align="center")
    txt(F.S4C_NOTE, x + 1830, YBC + 290, 72, t_glide + 0.3, rgb=FMUTE, align="right")
    # line 58: the index's fall (dates and figure only), ₹1 lakh put in -> about ₹62,000 after ten instalments
    txt(F.S4C_FALL[0], BX0 - 20, y - 250, 72, t58p, rgb=FMUTE, font="head")
    txt(F.S4C_FALL[1], BX0 - 20, y - 165, 72, t58p, rgb=FMUTE)
    txt(F.S4C_TEN[0], BX0 - 20, y - 40, 84, t58o, rgb=FINK, font="head")
    land(BX0 - 20, y + 85, 120, F.S4C_TEN[1], t58s, q_from=t58o, rgb=ACC)
    txt(F.S4C_TEN[2], BX0 - 20, y + 165, 72, t58t, rgb=FMUTE)
    x10 = mb.xc(9)                                            # (the date line ends right above the ringed bin: no arrow)
    add(Ring(x10, (mb.top_y(F.S4C_PATH[9][1]) + YBC) / 2, 95, t58s - 0.05, width=12, rgb=ACC, ry=(YBC - mb.top_y(F.S4C_PATH[9][1])) / 2 + 60,
             dur=0.4))
    # line 59: after two years (the Dec 2009 bin), and ten years
    x24 = mb.xc(23)
    add(Ring(x24, (mb.top_y(F.S4C_PATH[23][2]) + YBC) / 2, 95, t59t - 0.05, width=12, rgb=ACC,
             ry=(YBC - mb.top_y(F.S4C_PATH[23][2])) / 2 + 60, dur=0.4))
    txt(F.S4C_24[2], x + 1830, y - 465, 72, t59t, rgb=FMUTE, align="right")
    txt(F.S4C_24[0], x + 1830, y - 380, 80, t59t, rgb=FINK, font="head", align="right")
    land(x + 1830, y - 250, 130, F.S4C_24[1], t59t, q_from=t59a, rgb=ACC, align="right")
    txt(F.S4C_10Y[0], x + 250, y - 690, 72, t59w - 0.1, rgb=FMUTE)
    land(x + 250, y - 580, 100, F.S4C_10Y[1], t59w, q_from=t_glide + 0.3, rgb=GRAIN)
    # the camera: arrives shifted LEFT onto 2008 (2009 and its labels beyond the frame), glides into the station on "After"
    SHIFT = 620
    ctx.frame(L(58) + 0.35, x - SHIFT, y, zoom=Z, strength=0.22, light=(x - 900, y + 100))
    ctx.frame(t59a - 0.10, x - SHIFT - 6, y + 3, zoom=Z + 0.004, strength=0.22, light=(x - 500, y + 150))
    ctx.frame(t59a + 1.05, x + 10, y + 4, zoom=Z + 0.002, strength=0.22, light=(x + 900, y - 100))
    ctx.frame(E(59) + 0.10, x + 2, y + 8, zoom=Z + 0.006, strength=0.22, light=(x + 500, y - 200))

    # ======================================================================== 4D · THE WORST OF 211 (lines 60-63), ANSWER A
    x, y = ctx.st(4, 3)
    tD = L(60) - 0.8
    chalk(F.S4D_HEAD, x - 1830, y - 700, 104, tD, lit_t=L(60) + 0.1, ghost=True, font="head", align="left")
    t60a, t60e, t60c = W(60, "April"), W(60, "ended"), W(60, "crash")
    t61f, t61t, t61x, t61e = W(61, "fourteenth"), W(61, "twenty-third"), W(61, "fell"), W(61, "thirty-eight")
    t62f, t62v = W(62, "four"), W(62, "five")
    t63n, t63l = W(63, "nothing"), W(63, "last")
    txt(F.S4D_WIN, x - 1830, y - 615, 72, t60a, rgb=FINK)
    past(x, y, tD)
    X0, X1, YB, PPI = x - 1560, x - 110, y + 60, 0.028
    D0, D1 = F.S4D_PATH[0][0], F.S4D_PATH[-1][0]
    X = lambda d: X0 + (d - D0).days / (D1 - D0).days * (X1 - X0)       # noqa: E731
    Y = lambda v: YB - v * PPI                                          # noqa: E731
    axis_y(X0 - 30, YB, F.S4D_TICKS, PPI, X1 + 20, tD)
    add(Rule((X0 - 30, YB), (X1 + 20, YB), tD, dur=0.01, width=9, rgb=FMUTE))
    txt("0", X0 - 64, YB + 26, 72, tD, rgb=FMUTE, align="right")
    for yr, s in F.S4D_YEARS:
        xx = X(date(yr, 1, 1))
        add(Rule((xx, YB), (xx, YB + 24), tD, dur=0.01, width=6, rgb=FMUTE))
        txt(s, xx, YB + 95, 72, tD, rgb=FMUTE, align="center")
    pts = [(X(d), Y(v)) for d, v in F.S4D_PATH]
    k19 = max(i for i, (d, _v) in enumerate(F.S4D_PATH) if d <= date(2019, 12, 31))
    add(ChalkPath(pts[:k19 + 1], tD, (t60a - 0.05, t60c + 0.05), width=9, dot=4.5))
    add(ChalkPath(pts[k19:], tD, (t61f - 0.05, t61t + 0.55), width=11, dot=6.5, rgb=ACC))
    ip = [d for d, _v in F.S4D_PATH].index(F.CRASH_2020["peak"])
    il = [d for d, _v in F.S4D_PATH].index(F.CRASH_2020["low"])
    add(Dot(pts[ip][0], pts[ip][1], 15, t61f))
    add(Dot(pts[il][0], pts[il][1], 15, t61t))
    CX = x - 40                                              # the crash column, right of the chart: the peak day above, the
    yP, yL = pts[ip][1], pts[il][1]                          # low day below, the fall between
    txt(F.S4D_DAYS[0][0], pts[ip][0] - 40, yP - 130, 72, t61f, rgb=FMUTE, align="right")
    txt(F.S4D_DAYS[0][1], pts[ip][0] - 40, yP - 45, 84, t61f, rgb=FINK, font="head", align="right")
    land(CX + 40, (yP + yL) / 2 + 45, 120, F.S4D_FALL, t61e, q_from=t61f, rgb=ACC, align="left")
    txt(F.S4D_DAYS[1][0], CX, yL + 80, 72, t61t, rgb=FMUTE)
    txt(F.S4D_DAYS[1][1], CX, yL + 170, 84, t61t, rgb=FINK, font="head")
    add(Arrow((CX - 10, yP + 25), (CX - 10, yL - 25), t61e - 0.1, dur=0.35, width=12, head=44, rgb=ACC))
    # the saver's pot: fills as the path is chalked (to its 28 Feb 2020 value), collapses in the last month
    PX, PBY, PPL = x + 720, y + 420, 34.0
    vF, vM = F.S4D_W119["value"] / F.LAKH, F.WORST10["value"] / F.LAKH
    pF, pM = F.S4D_W119["invested"] / F.LAKH, F.WORST10["invested"] / F.LAKH
    pot = add(GrainBin(PX, PBY, 240, PPL, F.S4D_POT_TOP, tD, bands=1.2, below=True,
                       put=[(tD, 0.0), (t60a, 0.0), (t60e, pF), (t61x - 0.25, pF), (t61e, pM)],
                       total=[(tD, 0.0), (t60a, 0.0), (t60e, pF), (t60c - 0.2, vF), (t61x - 0.25, vF), (t61e, vM)]))
    add(Rule((PX - 130, pot.top_y(vF)), (PX + 150, pot.top_y(vF)), t61e, dur=0.3, width=7, rgb=FMUTE, dash=(20, 16)))
    LX = x + 900
    txt(F.S4D_POT[0][0], LX, pot.top_y(vF) - 95, 72, t60c, rgb=FMUTE)
    txt(F.S4D_POT[0][1], LX, pot.top_y(vF) - 10, 80, t60c, rgb=FINK, font="head")
    txt(F.S4D_POT[0][2], LX + tw(F.S4D_POT[0][1], 80, "head") + 30, pot.top_y(vF) - 10, 72, t60c, rgb=GRAIN)
    txt(F.S4D_POT[1][0], LX, pot.top_y(vM) + 75, 72, t61e, rgb=FMUTE)
    txt(F.S4D_POT[1][1], LX, pot.top_y(vM) + 160, 80, t61e, rgb=ACC, font="head")
    txt(F.S4D_POT[1][2], LX + tw(F.S4D_POT[1][1], 80, "head") + 30, pot.top_y(vM) + 160, 72, t61e, rgb=GRAIN)
    y12 = pot.top_y(pM)
    add(ChalkLine((PX - 160, y12), (PX + 150, y12), t60e + 0.1, dur=0.3, width=14))
    txt(F.S4D_PUT, PX - 180, y12 + 30, 72, t60e + 0.2, rgb=ACC, align="right")
    txt(F.S4D_POT_HEAD, PX, PBY + 120, 80, tD, rgb=FINK, font="head", align="center")
    txt(F.S4D_POT_NOTE[0], PX + 120, PBY + 210, 72, t60c, rgb=FMUTE, align="center")
    txt(F.S4D_POT_NOTE[1], PX + 120, PBY + 295, 72, t60c, rgb=FMUTE, align="center")
    # line 62: 4.6% a year vs prices (CPI), two bars on one linear scale from 0; they give way to the answer on line 63
    t_off = L(63) - 0.65
    RB0, PPR = x - 1060, 150.0
    rows = ((y + 300, F.WORST10["xirr"] * 100, GRAIN, ("THE SAVER", "NOMINAL"), F.S4D_CPI[0].split(" · ")[0], t62f),
            (y + 440, F.infl_2011_2020 * 100, FINK, ("PRICES", "ALL-INDIA"), F.S4D_CPI[1].split(" · ")[0], t62v))
    for (ry, v, rgb, (l1, l2), val, tt) in rows:
        txt(l1, x - 1830, ry + 5, 76, t62f - 0.3, rgb=FINK, font="head", t_out=t_off)
        txt(l2, x - 1830, ry + 75, 72, t62f - 0.3, rgb=FMUTE, t_out=t_off)
        add(FlatBar(RB0, ry - 15, v * PPR, 60, tt - 0.05, rgb=rgb, t_out=t_off))
        txt(val, RB0 + v * PPR + 30, ry + 14, 78, tt, rgb=rgb, font="condb", t_out=t_off)
    add(Rule((RB0, y + 230), (RB0, y + 500), t62f - 0.3, dur=0.01, width=7, rgb=FMUTE, t_out=t_off))
    txt(F.S4D_CPI_SRC[0], x - 1830, y + 580, 72, t62v, rgb=FMUTE, t_out=t_off)
    txt(F.S4D_CPI_SRC[1], x - 1830, y + 665, 72, t62v, rgb=FMUTE, t_out=t_off)
    # line 63: ANSWER A, a NEW slate (the question from 1B), a vermilion tick on "nothing"
    SAX, SAY, SAW = x - 1075, y + 470, 1500
    sa = add(Slate(SAX, SAY, SAW, 520, L(63) - 0.15, [
        (F.S4D_A[0], 100, "fig", ACC, t63n),
        (F.S4D_A[1], 72, "condb", FMUTE, None),
        (F.S4D_A[2], 84, "head", FINK, t63n),
        (F.S4D_A[3], 80, "head", FINK, t63l),
        (F.S4D_A[4], 80, "head", ACC, t63l + 0.35)], pad=150, gap=1.15, qmark=True))
    add(TickMark(SAX - SAW / 2 + 80, sa.row_y(res, 2) - 4, 74, t63n + 0.05))
    add(Flash(SAX, SAY, SAW + 80, 640, t63n - 0.05, shake=False, flash=0.10, sfx=False))
    hold(L(60) + 0.35, E(60) - 0.10, x + 20, y, light=(x - 800, y - 200))
    hold(L(61) + 0.30, E(61) - 0.10, x + 10, y + 5, light=(x + 100, y - 250))
    hold(L(62) + 0.30, E(62) - 0.10, x, y + 8, light=(x - 700, y + 350))
    hold(L(63) + 0.20, E(63) + 0.05, x - 20, y + 10, light=(x - 1000, y + 450))

    # ======================================================================== 4E · 12 MORE SACKS (line 64)
    x, y = ctx.st(4, 4)
    tE = L(64) - 0.8
    t64w, t64m, t64k, t64s, t64h = W(64, "Twelve"), W(64, "March"), W(64, "worth"), W(64, "twenty-seven"), W(64, "thirteen")
    chalk(F.S4E_HEAD, x - 1830, y - 700, 104, t64w, font="head", align="left")
    txt(F.S4E_SUB, x - 1830, y - 615, 72, t64m, rgb=FINK)
    past(x, y, tE, align="left", y0=-530)
    txt(F.S4E_RANGE, x - 1590, y - 250, 80, t64m, rgb=FINK, font="head")
    times = [t64w + 0.08 + 0.11 * i for i in range(12)]
    add(SackRow(x - 1500, y - 80, 250, 6, 2, tE, times=times, w=170, h=200, labels=F.S4E_MONTHS, label_size=72, pitch_y=380,
                slots=True, label_dy=160))
    add(Arrow((x - 150, y + 110), (x + 470, y + 110), t64w + 0.5, dur=0.6, width=14, head=54, rgb=ACC))
    PX, PBY, PPL = x + 700, y + 450, 34.0
    v0, v1 = F.WORST10["value"] / F.LAKH, F.S2020_PLUS12["value"] / F.LAKH
    p0, p1 = F.WORST10["invested"] / F.LAKH, F.S2020_PLUS12["invested"] / F.LAKH
    pe = add(GrainBin(PX, PBY, 320, PPL, 30.0, tE, bands=1.2,
                      put=[(tE, p0), (t64w + 0.2, p0), (t64w + 1.5, p1)],
                      total=[(tE, v0), (t64k - 0.30, v0), (t64s - 0.05, v1)]))
    LX = x + 900
    y0 = pe.top_y(v0)
    add(Rule((PX - 170, y0), (PX + 180, y0), tE, dur=0.01, width=7, rgb=FMUTE, dash=(20, 16), z=57))
    txt(F.S4E_FROM, LX, y0 - 30, 72, tE, rgb=FMUTE)
    yv = pe.top_y(v1)
    txt(F.S4E_DATE, LX, yv - 20, 72, t64s, rgb=FMUTE)
    land(LX, yv + 100, 110, F.S4E_VAL, t64s, q_from=L(64) + 0.3, rgb=FINK)
    txt(F.S4E_XIRR, LX, yv + 185, 72, t64s + 0.1, rgb=GRAIN)
    y13 = pe.top_y(p1)
    add(ChalkLine((PX - 180, y13), (PX + 180, y13), t64h - 0.05, dur=0.3, width=14))
    txt(F.S4E_IN, LX, y13 + 95, 76, t64h, rgb=ACC, font="condb")
    txt(F.S4D_POT_HEAD, PX, PBY + 100, 80, tE, rgb=FINK, font="head", align="center")
    hold(L(64) + 0.35, E(64) + 0.10, x, y, light=(x - 400, y - 100))

    # ======================================================================== 4F · ALL FIVE-YEAR WINDOWS (lines 65-66)
    x, y = ctx.st(4, 5)
    tF = L(65) - 0.8
    chalk(F.S4F_HEAD, x - 1830, y - 700, 104, tF, lit_t=L(65) + 0.1, ghost=True, font="head", align="left")
    txt(F.S4F_SUB, x - 1830, y - 615, 72, tF, rgb=FMUTE)
    xb0, xb1 = past(x, y, tF)
    t65f, t65o, t65l, t65m, t65e = W(65, "five"), W(65, "one"), W(65, "lose"), W(65, "money"), W(65, "ending")
    t66i, t66c = W(66, "index"), W(66, "costs")
    SB0, PSB, YZ, PPVB = x - 1500, 11.5, y + 300, 1660.0
    sb = add(StripBars(SB0, YZ, PSB, 8.0, PPVB, F.S4F_BARS, tF, sweep=(L(65) - 0.2, t65f + 0.5), lit=(F.S4F_LOST[0], t65o)))
    AXF = SB0 - 40
    axis_y(AXF, YZ, [tk for tk in F.S4F_TICKS if tk[0] > 0], PPVB / 100, sb.xc(270) + 30, tF)
    add(ChalkLine((AXF, YZ), (sb.xc(270) + 40, YZ), tF, dur=0.01, width=12, sfx=False))
    txt(F.S4F_TICKS[0][1], AXF - 34, YZ + 26, 72, tF, rgb=ACC, align="right")
    for k, s in F.S4F_YEARS:
        txt(s, sb.xc(k), YZ + 120, 72, tF, rgb=FMUTE, align="center")
        add(Rule((sb.xc(k), YZ + 50), (sb.xc(k), YZ + 70), tF, dur=0.01, width=6, rgb=FMUTE))
    txt(F.S4F_AXIS, AXF, y - 470, 72, tF, rgb=FMUTE)
    xl = sb.xc(F.S4F_LOST[0])
    add(Ring(xl, YZ - 10, 70, t65l - 0.05, width=12, rgb=ACC, ry=70, dur=0.4))     # (review) clear of the "2015" label
    LXF = x + 330
    # (stage 4 review) the block sits under the year labels, 24 px (53 world px) clear of them and of the bars
    land(LXF, y + 535, 84, F.S4F_ONE[0], t65o, q_from=L(65) + 0.3, rgb=ACC, font="head")
    txt(F.S4F_ONE[1] + " · " + F.S4F_ONE[2], LXF, y + 622, 72, t65e, rgb=FINK)
    txt(F.S4F_ONE[3], LXF, y + 706, 72, t65m, rgb=FINK, font="head")
    assert (y + 535 - 84 * 0.705) - (YZ + 120) >= 53
    add(Rule((xb0 - 8, y - 597), (xb1 + 8, y - 595), t66c - 0.05, dur=0.4, width=10, rgb=ACC))
    txt(F.S4F_NEXT, x - 1400, y + 690, 80, t66i, rgb=ACC, font="head")
    add(Arrow((x - 1440, y + 662), (x - 1800, y + 662), E(66) - 0.55, dur=0.35, width=16, head=60, rgb=ACC))
    hold(L(65) + 0.35, E(65) - 0.10, x + 20, y, light=(x + 600, y + 200))
    hold(L(66) + 0.25, E(66) - 0.15, x - 10, y + 8, light=(x + 800, y - 500))
    add(Veil(ctx.board, x - 1900, y - 860, x + 1900, y + 840, E(66) + 0.1, strength=0.30))
