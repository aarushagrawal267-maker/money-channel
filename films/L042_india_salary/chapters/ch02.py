"""Chapter II · AVERAGE VS TYPICAL (lines 26-40; row 2, y = 3,000, running LEFT; stations 2A..2F at x = 27,000 ... 0).

2A (26)    HOW AN AVERAGE WORKS (an ILLUSTRATION, no rupee values): ten painted earners, a painted bar above each; the camera
           arrives close on the first eight; the bars brighten in turn on "adds", the dashed yellow average line draws on at
           the mean of the bars on "divides"; on "big earners" the two bars at the right grow tall and the line rises with
           them (it is computed from the bars' heights as they grow) while the camera pulls back and reveals them; 8 OF 10 NOW
           UNDER IT.
2B (27-30) AVERAGE PAY BY JOB GROUP (PLFS 2025, Table 51): nine painted bars on ONE scale from ₹0 (group averages, not head
           counts), rolled on from "twelve" (₹12,270, elementary occupations, at the bottom) to "fifty" (₹50,408, managers,
           at the top); the yellow dashed line at ₹22,699 (all salaried). Line 28: the two ends marked; four copies of the
           lowest bar laid along the highest and ≈ 4.1× (COMPUTED) on "four". Line 29: the five bars under the line pulse, a
           bracket and 5 OF 9 on "Five". Line 30: MoSPI's note under the table on a RECREATION card (its own words), stamped
           SELF-REPORTED on "self-reported", marked on "high" / "fluctuations".
2C (31-33) AVERAGE OR MEDIAN?: a small indicator board: the AVERAGE plate slides in on "averages", the MEDIAN slot stays empty
           (NOT PUBLISHED; marked on "medians"); nine made-up earners in order, the middle one ringed on "middle" (MEDIAN =
           MIDDLE OF THE LINE · ILLUSTRATION). Line 32: a manila slip RESEARCH ESTIMATE · NOT AN OFFICIAL STATISTIC · 2022-23 ·
           PUBLISHED MAR 2024 on "research" (the lab's name is painted after the voice says it). Line 33: 1D's month page
           (SALARY · ₹ / MONTH) ≠ a dial with its own unit (1 YEAR: PER ADULT (20+) · PRE-TAX · NATIONAL INCOME), the needle
           swings on "income", NOT SALARY stamped on "not salary".
2D (34-36) 100 ADULTS · SORTED BY INCOME (WIL 2022-23; the research tag on every frame): two rows of 50 painted adults (no. 1
           to 50, no. 51 to 100); the average ringed ONLY NEAR NO. 90 on "average"; bars on one scale from ₹0: the AVERAGE
           ≈ ₹2.35 LAKH lands on "two point three five"; no. 50 ringed THE MEDIAN on "middle" and ≈ ₹1.05 LAKH on "one point
           zero five"; line 36: two copies of the median bar laid along the average bar and MORE THAN 2× (2.2×, COMPUTED).
2E (37-38) WIL's sentence on a RECREATION card (exact words, MAR 2024), marked on "nearly"; two 100-cell bars, ADULTS and
           NATIONAL INCOME: the top 10 cells light on "top", 57.7 cells fill yellow and 57.7% lands on "fifty-seven", the
           middle 40 / 27.3% follows, the bottom 50 / 15% on "bottom" / "fifteen"; bands join who to what; WIR 2026: 58% in
           2024.
2F (39-40) ANSWER B: 2B's bars small (5 OF 9 under the ₹22,699 average); a NEW ticket B punched on "not" (B · ANSWERED /
           AVERAGE ≠ TYPICAL); the four bars above the line pulse on "lift"; ticket C printed pale, lit on "prices"; NEXT: III
           · NOMINAL VS REAL and the yellow arrow out LEFT; the station sinks back.
Facts from ctx.F only (the FILM BLOCK and the STAGE-2 BLOCK); every figure lands at once on its word ("?" before, or hidden).
"""
import kit
from engine import Stamp

from items import (ACC, CARD, FINK, FMUTE, GHOST, INK, ON_ACC, SAL, UNLIT_FILL, Arrow, AvgDemo, BoxMark, CellBar, Dial,
                   FanBand, FigureGrid, Inlay, LitTxt, LitTxt2, MiniBoard, MonthPage, PaintBlock, PBar, RecCard, Ring, Rule, Slip,
                   Ticket, TileMarks, VBracket, Veil, _mix)

NOTE = (222, 220, 210)             # small notes on the platform (a little brighter than FMUTE: they must read)
Q_ON_ACC = (44, 36, 8)             # the '?' on a yellow block breathes between two dark inks
ADULT = (226, 222, 210)            # an adult (WIL): pale paint, not a world's colour
MIDG = (150, 152, 150)             # the middle 40 %: grey paint
STAMP_INK = (60, 40, 150)          # violet stamp ink (as 1A's RELEASED stamp)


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

    def lit(text, x, y, size, t_in, lit_t, rgb=FINK, align="left", font="condb", dim=GHOST, **k):
        return add(LitTxt(text, x, y, size, t_in, lit_t, font=font, align=align, rgb=rgb, dim_rgb=dim,
                          track=k.pop("track", 0.03), **k))

    def land(x, y, size, text, t, q_from=None, rgb=FINK, align="left", font="fig", **k):
        """a fact that lands at once on its word ("?" for each digit from q_from)"""
        return add(ctx.Land(x, y, size, 1.0, t, fmt=lambda v, s=text: s, align=align, rgb=rgb, font=font,
                            spin_from=q_from, **k))

    def tw(s, size, font="condb"):
        return kit.text_width(res, s, size, font, 0.03)

    # ======================================================================== 2A · HOW AN AVERAGE WORKS (line 26)
    x, y = ctx.st(2, 0)
    tA = L(26) - 0.8
    t_add, t_div, t_big, t_pull = W(26, "adds"), W(26, "divides"), W(26, "big"), W(26, "pull")
    BY, PA, BWA = y + 330, 330.0, 190.0
    XA0 = x - 1650
    grow = {i: (h, t_big - 0.12 + 0.08 * k, 0.9) for k, (i, h) in enumerate(sorted(F.S2A_GROW.items()))}
    demo = add(AvgDemo(XA0, BY, PA, BWA, F.S2A_BARS, tA, rgb=SAL, fig_h=150, grow=grow, sweep_t=t_add, line_t=t_div - 0.05,
                       line_x=(x - 1770, x + 1740), label=F.S2A_LINE, label_size=74))
    t_back = t_big + 0.05                                        # the pull-back starts as the two bars begin to grow
    inlay(F.S2A_HEAD, x - 1830, y - 690, 100, t_back, lit_t=t_back + 0.2, font="head", worn=True)
    txt(F.S2A_NOTE, x - 1830, y - 612, 64, t_back + 0.2)
    inlay(F.S2A_SUM, x - 1830, y - 500, 84, t_back + 0.2, lit_t=t_back + 0.3, font="head", rgb=FINK)
    inlay(F.S2A_AFTER, x - 1830, y - 410, 76, t_pull - 0.2, lit_t=t_pull, font="condb", rgb=ACC)
    # the camera: arrives CLOSE on the first eight earners (the two at the right are out of frame), then pulls back as the
    # two bars grow up into view: the reveal
    ctx.frame(L(26) + 0.40, x - 330, y + 250, zoom=1.15, strength=0.20, light=(x - 600, y + 100))
    ctx.frame(t_back, x - 300, y + 236, zoom=1.14, strength=0.20, light=(x - 300, y + 100))
    ctx.frame(t_pull + 0.15, x - 6, y + 6, zoom=Z + 0.004, strength=0.22, light=(x + 700, y - 200))
    ctx.frame(E(26) + 0.10, x - 12, y + 8, zoom=Z + 0.008, strength=0.22, light=(x + 500, y - 200))

    # ======================================================================== 2B · AVERAGE PAY BY JOB GROUP (lines 27-30)
    x, y = ctx.st(2, 1)
    tB = L(27) - 0.8
    SC = 0.0270                                                   # world px per rupee (one scale, from ₹0)
    XB = x - 610
    WMAX = F.S2B_ROWS[0][1] * SC
    RP, BH = 125.0, 84.0
    ry = lambda k: y - 520 + RP * k                               # noqa: E731
    t_job = W(27, "job")
    t_lo, t_hi = W(27, "twelve"), W(27, "fifty")
    t28e, t28m, t28f = W(28, "Elementary"), W(28, "managers"), W(28, "four")
    t29 = W(29, "Five")
    t29b = W(29, "below")
    t30s, t30h, t30f = W(30, "self"), W(30, "high"), W(30, "fluctuations")
    inlay(F.S2B_HEAD, x - 1830, y - 700, 100, tB, lit_t=L(27) + 0.1, ghost=True, font="head", worn=True)
    lit(F.S2B_SUB, x - 1830, y - 622, 64, tB, t_job, rgb=NOTE)
    XL = XB + F.S2B_AVG * SC                                      # the ₹22,699 line
    n_rows = len(F.S2B_ROWS)
    mids = list(range(n_rows - 2, 0, -1))                         # rows 7 .. 1 roll on in between, bottom up
    t_mid = {k: W(27, "seventy") - 0.3 + 0.27 * j for j, k in enumerate(mids)}
    for k, (name, v, s) in enumerate(F.S2B_ROWS):
        L_ = v * SC
        if k == n_rows - 1:
            tr, tl = t_lo - 0.35, t_lo
        elif k == 0:
            tr, tl = t_hi - 0.35, t_hi
        else:
            tr = t_mid[k]; tl = tr + 0.35
        below = v < F.S2B_AVG
        inside = L_ - 24 - tw(s, 66) > F.S2B_AVG * SC + 30 or below
        if k == 0:
            inside = False                                        # the tiles go along the managers' bar (line 28)
        add(PBar(XB, ry(k), L_, BH, tr, rgb=SAL, dur=0.35, inner=(s, 66, "condb", ON_ACC, tl) if inside else None, lane=WMAX,
                 lane_early=tr - tB, pulse=(t29 - 0.05, 0.6) if below else None, lane_out=t_hi + 0.8))
        if not inside:
            inlay(s, XB + L_ + 26, ry(k) + 23, 66, tl - 0.2, lit_t=tl, font="condb", rgb=FINK)
        lit2 = t28e if k == n_rows - 1 else t28m if k == 0 else 1e9     # the two ends turn yellow when named (line 28)
        add(LitTxt2(name, XB - 40, ry(k) + 25, 70, tB, t_job + 0.03 * k, lit2, rgb=FINK, rgb2=ACC, font="head", align="right",
                    track=0.03, dim_rgb=(168, 170, 166)))
    add(BoxMark(XB - 16, ry(n_rows - 1) - 56, XB + F.S2B_ROWS[-1][1] * SC + 16, ry(n_rows - 1) + 56, t28e + 0.05,
                t_out=t29 + 0.6))
    add(BoxMark(XB - 16, ry(0) - 56, XB + WMAX + 16, ry(0) + 56, t28m + 0.05, t_out=t28f - 0.9))
    # the ₹22,699 line (all salaried), laid out on arrival: a known figure (lines 1, 17)
    add(Rule((XL, y - 730), (XL, ry(n_rows - 1) + 70), tB + 0.3, dur=0.6, width=12, rgb=ACC, dash=(40, 26)))
    txt(F.S2B_LINE, XL + 34, y - 700, 64, tB + 0.5, rgb=ACC)
    # the axis from ₹0 and its ticks
    AX_Y = ry(n_rows - 1) + 78
    add(Rule((XB, AX_Y), (XB + WMAX + 40, AX_Y), tB, dur=0.01, width=6, rgb=(210, 208, 198)))
    for v_ in range(0, 50_001, 10_000):
        add(Rule((XB + v_ * SC, AX_Y), (XB + v_ * SC, AX_Y + 26), tB, dur=0.01, width=6, rgb=(210, 208, 198)))
    for v_, s_ in F.S2B_TICKS:
        txt(s_, XB + v_ * SC, AX_Y + 92, 64, tB, align="center")
    txt(F.S2B_SRC, x - 1830, y + 706, 64, tB + 0.2)
    txt(F.S2B_NOTE, x - 1830, AX_Y + 92, 64, tB + 0.2, rgb=NOTE)
    # line 28: four copies of the lowest bar along the highest; ≈ 4.1× (COMPUTED) on a yellow block (laid out on arrival)
    seg = F.S2B_ROWS[-1][1] * SC
    add(TileMarks(XB, ry(0), seg, BH, F.S2B_TILES, WMAX - F.S2B_TILES * seg, t28f - 0.42, step=0.11))
    RX = x + 1320                                                 # the right column's centre
    BX_ = x + 1440
    add(PaintBlock(BX_, y - 450, 600, 220, tB + 0.2, dur=0.3))
    land(BX_, y - 396, 150, F.S2B_RATIO, t28f, q_from=tB + 0.2, rgb=ON_ACC, align="center", spin_rgb=(110, 90, 20),
         accent=Q_ON_ACC)
    inlay(F.S2B_RATIO_SUB[0], BX_, y - 268, 70, t28f - 0.1, lit_t=t28f + 0.1, font="condb", rgb=FINK, align="center")
    inlay(F.S2B_RATIO_SUB[1], BX_, y - 190, 66, t28f - 0.1, lit_t=t28f + 0.15, font="condb", rgb=NOTE, align="center")
    # line 29: the five under the line pulse; a bracket; 5 OF 9
    add(VBracket(XL + 70, ry(n_rows - 5) - 50, ry(n_rows - 1) + 50, t29 - 0.05, tick=-34))
    land(XL + 130, ry(6) + 40, 150, F.S2B_BELOW, t29, rgb=FINK)
    inlay(F.S2B_BELOW_SUB, XL + 134, ry(6) + 130, 70, t29b - 0.3, lit_t=t29b, font="condb", rgb=ACC)
    # line 30: MoSPI's note under Table 51 on a RECREATION card; stamped SELF-REPORTED
    hc = RecCard.need_h(len(F.S2B_CARD), 70, header=True, hs=64) + 130
    top_c = y - 110
    add(RecCard(RX - 5, top_c + hc / 2, 1060, hc, tB + 0.3, F.S2B_CARD, header=F.S2B_CARD_HEAD, footer=F.RECREATION, size=70,
                header_size=64, hi=[(1, t30h - 0.05), (2, t30f - 0.05)]))
    add(Stamp(F.S2B_STAMP, RX + 10, top_c + hc - 190, size=76, rot=-5.0, t_in=t30s - 0.05, rgb=STAMP_INK))
    hold(L(27) + 0.55, E(27), x, y, light=(x - 400, y - 200))
    ctx.frame(L(28) + 0.30, x - 8, y + 4, zoom=Z + 0.004, light=(x - 300, y - 250))
    ctx.frame(t28f + 0.2, x - 12, y + 6, zoom=Z + 0.006, light=(x + 500, y - 350))
    ctx.frame(L(29) + 0.30, x - 16, y + 8, zoom=Z + 0.008, light=(x - 200, y + 250))
    ctx.frame(L(30) + 0.30, x - 20, y + 10, zoom=Z + 0.010, light=(x + 1100, y + 150))
    ctx.frame(E(30) - 0.15, x - 26, y + 12, zoom=Z + 0.012, light=(x + 900, y + 100))

    # ======================================================================== 2C · AVERAGE OR MEDIAN? (lines 31-33)
    x, y = ctx.st(2, 2)
    tC = L(31) - 0.6
    t31a, t31m, t31mid = W(31, "averages"), W(31, "medians"), W(31, "middle")
    t32r = W(32, "research")
    t33i, t33n, t33s = W(33, "income"), W(33, "not"), W(33, "salary")
    inlay(F.S2C_HEAD, x - 1830, y - 700, 100, tC, lit_t=L(31) + 0.1, ghost=True, font="head", worn=True)
    rows = [dict(text=F.S2C_PLATES[0][0], sub=F.S2C_PLATES[0][1], t=t31a - 0.1),
            dict(text=F.S2C_PLATES[1][0], sub=F.S2C_PLATES[1][1], empty=True, mark_t=t31m - 0.05)]
    add(MiniBoard(x - 1830 + 800, y - 345, 1600, 440, tC, rows, size=84, sub_size=66))
    lit(F.S2C_BOARD, x - 1830, y - 60, 64, tC, t31a, rgb=NOTE)
    # nine made-up earners in order; the middle one ringed (what a median is)
    hs = [h_ * 0.55 for h_ in F.S2C_BARS]
    PC = 172.0
    XC0 = x - 1830 + 20
    add(AvgDemo(XC0, y + 420, PC, 96, hs, tC, rgb=ADULT, fig_h=112, bar_rgb=MIDG, line_t=None))
    mx = XC0 + (F.S2C_MID + 0.5) * PC
    add(Ring(mx, y + 488, 92, t31mid - 0.05, width=12, rgb=ACC))
    inlay(F.S2C_MEDIAN, x - 1830, y + 632, 66, t31mid - 0.3, lit_t=t31mid, font="condb", rgb=ACC)
    # line 32: the research estimate (the lab's name painted after the voice has said it)
    sl_title, sl_sub = F.S2C_SLIP[0].split(" · ")
    add(Slip(x + 40, y - 470, 1760, 330, tC, t32r + 0.05, sl_title, [sl_sub, F.S2C_SLIP[1]], size=96, sub_size=70,
             title_rgb=INK, sub_fonts=["condb", "condb"]))
    inlay(F.S2C_LAB, x + 110, y - 222, 92, E(32) + 0.02, lit_t=E(32) + 0.05, font="head", rgb=FINK)
    # line 33: two measures, never one: 1D's month page (salary) and a dial with its own unit (a year, per adult)
    add(MonthPage(x + 420, y + 150, 560, 380, tC, lit_t=tC, rgb=SAL, sfx=False))
    inlay(F.S2C_MONTH[0], x + 420, y + 430, 84, tC, lit_t=t33s - 0.1, ghost=True, font="head", rgb=SAL, align="center")
    inlay(F.S2C_MONTH[1], x + 420, y + 510, 66, tC, lit_t=t33s - 0.1, ghost=True, font="condb", rgb=FINK, align="center")
    inlay("≠", x + 900, y + 210, 190, tC, lit_t=t33n, ghost=True, font="head", rgb=ACC, align="center")
    add(Dial(x + 1360, y + 140, 230, tC, unit=F.S2C_YEAR_UNIT, rgb=(170, 170, 164), swing_t=t33i - 0.05, to=0.70, unit_size=70))
    inlay(F.S2C_YEAR[0], x + 1360, y + 470, 66, tC, lit_t=t33i, ghost=True, font="condb", rgb=FINK, align="center")
    inlay(F.S2C_YEAR[1], x + 1360, y + 546, 66, tC, lit_t=t33i + 0.1, ghost=True, font="condb", rgb=FINK, align="center")
    add(Stamp(F.S2C_STAMP, x + 1340, y + 110, size=92, rot=-8.0, t_in=t33n - 0.05, rgb=STAMP_INK))
    lit(F.S2C_NOTE, x - 1830, y + 712, 64, tC, t31m, rgb=NOTE)
    hold(L(31) + 0.45, E(31), x, y, light=(x - 900, y - 200))
    ctx.frame(L(32) + 0.30, x - 8, y + 4, zoom=Z + 0.006, light=(x + 900, y - 400))
    ctx.frame(L(33) + 0.30, x - 14, y + 8, zoom=Z + 0.010, light=(x + 900, y + 250))
    ctx.frame(E(33) - 0.15, x - 20, y + 10, zoom=Z + 0.012, light=(x + 800, y + 200))

    # ======================================================================== 2D · THE QUEUE OF 100 ADULTS (lines 34-36)
    x, y = ctx.st(2, 3)
    tD = L(34) - 0.35
    t34a, t34f = W(34, "average"), W(34, "two point")
    t35m, t35d, t35f = W(35, "middle"), W(35, "median"), W(35, "one point")
    t36 = W(36, "twice")
    inlay(F.S2D_HEAD, x - 1830, y - 700, 96, tD, lit_t=tD + 0.1, font="head", worn=True)
    txt(F.WIL_TAG, x - 1830, y - 622, 64, tD)
    QP = 70.0
    QX = x - 1750
    # (stage-2 review) the adults painted larger than the grid's squares (no squares: a painted queue line at their feet),
    # so they read as people at phone size
    add(FigureGrid(QX, y - 510, QP, 50, 1, tD, None, fig=1.15, unlit_fill=ADULT, sfx=False, squares=False))
    add(FigureGrid(QX, y - 300, QP, 50, 1, tD, None, fig=1.15, unlit_fill=ADULT, sfx=False, squares=False))
    for yq in (y - 475 + 48, y - 265 + 48):
        add(Rule((QX, yq), (QX + 50 * QP, yq), tD, dur=0.01, width=6, rgb=(196, 194, 186)))
    txt(F.S2D_ENDS[0], QX, y - 545, 64, tD)
    inlay(F.S2D_MEDIAN_TAG, QX + 50 * QP, y - 545, 66, tD, lit_t=t35m, ghost=True, font="condb", rgb=ACC, align="right")
    txt(F.S2D_ENDS[2], QX, y - 160, 64, tD)
    txt(F.S2D_ENDS[3], QX + 50 * QP, y - 160, 64, tD, align="right")
    cx50 = QX + (F.S2D_MEDIAN_AT - 0.5) * QP
    add(Ring(cx50, y - 475, 58, t35m - 0.05, width=11, rgb=ACC))
    k90 = F.S2D_AVG_AT - 50                                        # no. 90 is the 40th of the second row
    cx90 = QX + (k90 - 0.5) * QP
    add(Ring(cx90, y - 265, 58, t34a + 0.1, width=11, rgb=ACC))
    add(Rule((QX + (k90 - 5) * QP + 8, y - 200), (QX + k90 * QP - 8, y - 200), t34a + 0.15, dur=0.3, width=10, rgb=ACC))
    inlay(F.S2D_AVG_TAG, cx90, y - 96, 66, t34a - 0.1, lit_t=t34a + 0.2, font="condb", rgb=ACC, align="center")
    # one scale from ₹0 (₹ a year, per adult): the median and the average as bars
    SD = 2250.0 / F.S2D_BARS[1][1]
    XD = x - 1100
    MY, AY = y + 120, y + 350
    inlay(F.S2D_BARS[0][0], XD - 40, MY + 32, 90, tD, lit_t=t35d, ghost=True, font="head", rgb=FINK, align="right")
    inlay(F.S2D_BARS[1][0], XD - 40, AY + 32, 90, tD, lit_t=t34a, ghost=True, font="head", rgb=FINK, align="right")
    mlen, alen = F.S2D_BARS[0][1] * SD, F.S2D_BARS[1][1] * SD
    add(PBar(XD, MY, mlen, 110, t35f - 0.4, rgb=ADULT, dur=0.35, lane=alen, lane_early=t35f - 0.4 - tD))
    add(PBar(XD, AY, alen, 110, t34f - 0.45, rgb=ADULT, dur=0.4, lane=alen, lane_early=t34f - 0.45 - tD))
    bw_m = tw(F.S2D_BARS[0][2], 84, "fig") + 90
    add(PaintBlock(XD + mlen + 30 + bw_m / 2, MY, bw_m, 150, tD + 0.1, dur=0.3))
    land(XD + mlen + 30 + bw_m / 2, MY + 30, 84, F.S2D_BARS[0][2], t35f, q_from=tD + 0.1, rgb=ON_ACC, align="center",
         spin_rgb=(110, 90, 20), accent=Q_ON_ACC)
    bw_a = tw(F.S2D_BARS[1][2], 84, "fig") + 90
    add(PaintBlock(XD + alen + 30 + bw_a / 2, AY, bw_a, 150, tD + 0.2, dur=0.3))
    land(XD + alen + 30 + bw_a / 2, AY + 30, 84, F.S2D_BARS[1][2], t34f, q_from=tD + 0.2, rgb=ON_ACC, align="center",
         spin_rgb=(110, 90, 20), accent=Q_ON_ACC)
    AXD = AY + 80
    add(Rule((XD, AXD), (XD + alen + 20, AXD), tD, dur=0.01, width=6, rgb=(210, 208, 198)))
    for v_, s_ in F.S2D_TICKS:
        add(Rule((XD + v_ * SD, AXD), (XD + v_ * SD, AXD + 26), tD, dur=0.01, width=6, rgb=(210, 208, 198)))
        txt(s_, XD + v_ * SD, AXD + 92, 64, tD, align="center")
    txt(F.S2D_AXIS, x - 1830, y + 630, 64, tD)
    txt(F.S2D_SRC, x - 1830, y + 706, 64, tD)
    # line 36: two copies of the median bar along the average bar; MORE THAN 2× (2.2×, COMPUTED)
    add(TileMarks(XD, AY, mlen, 110, F.S2D_TILES, alen - F.S2D_TILES * mlen, t36 - 0.32, step=0.14))
    x2 = XD + mlen + 30 + bw_m + 60
    land(x2, MY + 36, 100, F.S2D_TWICE, t36, rgb=ACC, font="head")
    inlay(F.S2D_TWICE_SUB, x + 1800, MY + 122, 64, t36 - 0.1, lit_t=t36 + 0.2, font="condb", rgb=NOTE, align="right")
    hold(L(34) + 0.40, E(34), x, y, light=(x + 700, y))
    ctx.frame(L(35) + 0.30, x - 8, y + 4, zoom=Z + 0.006, light=(x + 1200, y - 300))
    ctx.frame(t35f + 0.2, x - 12, y + 6, zoom=Z + 0.008, light=(x - 200, y + 200))
    ctx.frame(L(36) + 0.25, x - 16, y + 8, zoom=Z + 0.010, light=(x + 200, y + 250))
    ctx.frame(E(36) - 0.15, x - 20, y + 10, zoom=Z + 0.012, light=(x + 200, y + 250))

    # ======================================================================== 2E · THE QUOTE; WHO GETS THE INCOME (lines 37-38)
    x, y = ctx.st(2, 4)
    tE = L(37) - 0.6
    t37n = W(37, "nearly")
    t38t, t38f, t38i = W(38, "top"), W(38, "fifty-seven"), W(38, "national")
    t38b, t38ff = W(38, "bottom"), W(38, "fifteen")
    hc = RecCard.need_h(len(F.S2E_CARD), 84, header=True, hs=66)
    add(RecCard(x, y - 790 + hc / 2, 3200, hc, tE, F.S2E_CARD, header=F.S2E_CARD_HEAD, footer=F.RECREATION, size=84,
                header_size=66, hi=[(1, t37n - 0.05)]))
    CX0, CW = x - 1180, 3000.0
    YA, YI = y - 20, y + 330
    groups_a = [dict(n=50, rgb=ADULT, lit_t=t38b - 0.05, dur=0.5), dict(n=40, rgb=MIDG, lit_t=t38i - 0.1, dur=0.5),
                dict(n=10, rgb=ACC, lit_t=t38t - 0.05, dur=0.3)]
    sh = [g[2] for g in F.S2E_GROUPS]
    groups_i = [dict(n=sh[0], rgb=ADULT, lit_t=t38b + 0.15, dur=0.5), dict(n=sh[1], rgb=MIDG, lit_t=t38i + 0.1, dur=0.5),
                dict(n=sh[2], rgb=ACC, lit_t=t38f - 0.35, dur=0.6)]
    ca = add(CellBar(CX0, YA, CW, 120, tE, groups_a))
    ci = add(CellBar(CX0, YI, CW, 120, tE, groups_i))
    inlay(F.S2E_ROWS[0], CX0 - 50, YA + 30, 80, tE, lit_t=t38t - 0.2, ghost=True, font="head", rgb=FINK, align="right")
    nat, inc = F.S2E_ROWS[1].split(" ")
    inlay(nat, CX0 - 50, YI - 6, 76, tE, lit_t=t38i - 0.2, ghost=True, font="head", rgb=FINK, align="right")
    inlay(inc, CX0 - 50, YI + 70, 76, tE, lit_t=t38i - 0.2, ghost=True, font="head", rgb=FINK, align="right")
    lit_g = (t38b - 0.1, t38i - 0.2, t38t - 0.1)
    for g, (name, _n, _s) in enumerate(F.S2E_GROUPS):
        a0, a1 = ca.group_x(g)
        inlay(name, (a0 + a1) / 2, YA - 92, 74, tE, lit_t=lit_g[g], ghost=True, font="head",
              rgb=ACC if g == 2 else FINK, align="center")
    band_t = (t38b + 0.25, t38i + 0.15, t38f - 0.2)
    band_rgb = (ADULT, MIDG, ACC)
    for g in range(3):
        a0, a1 = ca.group_x(g); b0, b1 = ci.group_x(g)
        add(FanBand(a0 + 3, a1 - 3, YA + 64, b0 + 3, b1 - 3, YI - 64, band_t[g], rgb=band_rgb[g],
                    alpha=0.34 if g == 2 else 0.18))
    share_t = (t38ff, t38i + 0.2, t38f)
    for g in range(3):
        b0, b1 = ci.group_x(g)
        if g == 1:
            inlay(F.S2E_SHARES[g], (b0 + b1) / 2, YI + 170, 84, share_t[g] - 0.2, lit_t=share_t[g], font="head", rgb=FINK,
                  align="center")
        else:
            land((b0 + b1) / 2, YI + 190, 120, F.S2E_SHARES[g], share_t[g], rgb=ACC if g == 2 else FINK, align="center")
    txt(F.S2E_CELL + " · " + F.S2E_WIR, x - 1830, y + 630, 64, tE + 0.2)
    txt(F.WIL_TAG, x - 1830, y + 706, 64, tE)
    hold(L(37) + 0.45, E(37), x, y, light=(x, y - 500))
    ctx.frame(L(38) + 0.30, x - 8, y + 4, zoom=Z + 0.006, light=(x + 900, y + 150))
    ctx.frame(t38f + 0.5, x - 12, y + 6, zoom=Z + 0.009, light=(x + 700, y + 200))
    ctx.frame(E(38) - 0.15, x - 18, y + 8, zoom=Z + 0.012, light=(x - 400, y + 200))

    # ======================================================================== 2F · ANSWER B (lines 39-40)
    x, y = ctx.st(2, 5)
    tF = L(39) - 0.7
    t39n, t39t, t39l = W(39, "not"), W(39, "typical"), W(39, "lift")
    t40p = W(40, "prices")
    inlay(F.S2F_HEAD, x - 1830, y - 700, 96, tF, lit_t=tF + 0.1, font="head", worn=True)
    SF = 0.0300
    XF = x - 1830
    RF, BHF = 104.0, 74.0
    yf = lambda k: y - 540 + RF * k                               # noqa: E731
    for k, (name, v, s) in enumerate(F.S2B_ROWS):
        below = v < F.S2B_AVG
        add(PBar(XF, yf(k), v * SF, BHF, tF, rgb=SAL, dur=0.01, sfx=False,
                 pulse=(t39t - 0.05, 0.6) if below else (t39l - 0.1, 0.7),
                 tint=((96, 130, 170), t39t) if below else None))
    XLF = XF + F.S2B_AVG * SF
    add(Rule((XLF, yf(0) - 60), (XLF, yf(8) + 60), tF, dur=0.01, width=10, rgb=ACC, dash=(34, 22)))
    add(Arrow((XLF + 60, yf(3) + 10), (XLF + 60, yf(0) - 40), t39l - 0.05, dur=0.4, width=12, head=50, rgb=ACC))
    txt(F.S2F_SUB, x - 1830, y + 430, 64, tF)
    fb = add(Ticket(x + 1050, y - 330, 1500, 390, tF, "B", list(F.LOOPS["B"][:2]), punch_t=t39n - 0.2, size=74))
    inlay(F.ANSWER_B[0], x + 1050, y + 0, 84, t39n + 0.1, lit_t=t39n + 0.3, font="condb", rgb=ACC, align="center")
    inlay(F.ANSWER_B[1], x + 1050, y + 140, 104, t39n + 0.2, lit_t=t39n + 0.4, font="head", rgb=FINK, align="center")
    add(Ticket(x + 1050, y + 390, 1500, 300, tF, "C", list(F.LOOPS["C"][:2]), lit_t=t40p - 0.1, size=76))
    t40 = L(40)
    inlay(F.S2F_NEXT, x - 1830, y + 560, 76, t40 - 0.2, lit_t=t40 + 0.1, font="condb", rgb=FINK)
    add(Arrow((x - 700, y + 650), (x - 1790, y + 650), t40 + 0.25, dur=0.4, width=14, head=60, rgb=ACC))
    hold(L(39) + 0.40, E(39), x, y, light=(x + 800, y - 250))
    ctx.frame(L(40) + 0.25, x - 10, y + 6, zoom=Z + 0.008, light=(x + 300, y + 300))
    ctx.frame(E(40) - 0.15, x - 16, y + 10, zoom=Z + 0.012, light=(x - 300, y + 300))
    add(Veil(ctx.board, x - 2000, y - 900, x + 2000, y + 840, E(40) + 0.1, strength=0.30))
