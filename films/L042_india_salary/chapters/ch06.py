"""Chapter VI · QUESTIONS TO ASK (lines 80-92; row 6, y = 15,000, running LEFT; stations 6A..6F at x = 27,000 ... 0).
Questions and habits only: no order, no employer, course, app or platform; every figure is one that landed in chapters I-V,
shown again with its date, source and COMPUTED label. The spine: 5F's teak rack of five numbered slots stands at the right of
every question station and fills one ticket at a time, on the question's ordinal word; the habits are a blue enamel board
(gerunds: habits, never orders) at the right of the two habit stations.

6A (80-82) 5 QUESTIONS · 3 HABITS (NOT ADVICE); ticket 1 WHOSE? slides into the rack on "First". 1C's three lanes come back
           (empty on arrival, the figures step in on "Salaried", "self-employed", "casual": 24 / 56 / 20, 1 figure = 1 in 100
           workers); P01 (a market in India, CC BY 2.0, credit beside it) as the self-employed world. Line 82: the salaried lane
           boxed on "salaried", 23.6% OF WORKERS on "four".
6B (83)    EACH WORLD, ITS OWN UNIT: ticket 2 WHICH MEASURE? on "Second"; 1D's three objects (month page, 30-day strip and cash
           tin, day sheet) fill in their world's colour on "month's", "thirty", "single", each with its unit; "≠" between them.
6C (84)    2D's queue of 100 adults (WIL 2022-23, RESEARCH ESTIMATE): ticket 3 AVERAGE OR MEDIAN? on "Third"; no. 90 ringed and
           the AVERAGE bar on "average", no. 50 ringed and the MEDIAN bar on "median" (one scale from ₹0, their values as in
           2D); two copies of the median bar along the average bar and MORE THAN 2× on "twice" (2.2× · COMPUTED).
6D (85-86) THREE SOURCES: ticket 4 WHOSE NUMBERS? on "Fourth"; three manila labels lit on "official", "research", "tax"
           (OFFICIAL SURVEY · PLFS 2025 · households, self-reported / RESEARCH ESTIMATE · World Inequality Lab · 2022-23 / TAX
           RETURNS · filers only · AY 2021-22) and the platform mirror (returns, glint on "tax"); ticket 5 WHICH YEAR? on
           "Fifth": 3B's two lines small (pay blue, prices white, 2025 dashed), AS PAID +11.1% on "before", AFTER PRICES: REAL
           +0.2% on "after" (2022-24 · COMPUTED).
6E (87-89) THREE HABITS (the enamel board: 1 on "Comparing", 2 on "Counting"): SAME JOB · SAME PLACE with IV's two ratios
           (PLACE ≈ 1.5×, JOB ≈ 4.1×) and a generic newspaper struck on "not" (ONE HEADLINE AVERAGE MIXES BOTH); PAY = ₹ +
           PAPERWORK: 4D's three 100-cell squares (CONTRACT, PAID LEAVE, SOCIAL SECURITY: share without, non-farm salaried,
           2025), named on their words; line 89: the contract square paints in and 58.2% lands on "half"; NO WRITTEN CONTRACT
           painted as line 89 ends.
6F (90-92) PAY VS PRICES, YEARLY (board: 3 on "checking"): 3C's three bars (2022 as paid, 2022 pay at 2025 prices, 2025 as
           paid; the price part hatched on "consumer"); line 91: the 2022-pay-at-2025-prices guide drawn on "raise", a dashed
           A SMALLER RAISE (ILLUSTRATION) short of it, SHORT OF THIS LINE: REAL PAY FALLS on "fall"; line 92: F.EDUCATION in
           the world on "learning", HOW THE SURVEY COUNTS: HOUSEHOLDS' OWN ANSWERS / A SAMPLE, NOT A COUNT / DATED: JAN-DEC
           2025 ticked on "self-reported", "sampled", "dated"; the yellow arrow out LEFT; Veil at E(92) + 0.1.
Facts from ctx.F only (the FILM, STAGE-2, STAGE-3 and STAGE-4 BLOCKS); every figure lands at once ("?" before, or hidden).
"""
import json
import pathlib

import kit
from engine import Print

from items import (ACC, CAS, FINK, INK, ON_ACC, SAL, SE, UNLIT_FILL, Arrow, BoxMark, CashTin, CellSquare, DaySheet, DayStrip,
                   FigureGrid, FigureLane, Hatch, HabitBoard, Inlay, MonthPage, Newspaper, PaintBlock, PBar, PlatformMirror,
                   RackTicket, Ring, Rule, Slip, TickLine, TicketRack, TileMarks, Veil, _mix)

NOTE = (222, 220, 210)
Q_ON_ACC = (44, 36, 8)
AXIS = (210, 208, 198)
ADULT = (226, 222, 210)            # pale paint (as 2D's adults): WIL's adults are not a world
PRICE = (240, 238, 230)            # the price line: white paint (as 3B)
SE_HELP_RGB = _mix(SE, (250, 236, 224), 0.45)


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    Z = 0.9105
    res = doc.res()
    photo = json.loads((pathlib.Path(__file__).resolve().parents[1] / "photos.json").read_text())["photos"][0]
    assert photo["id"] == "P01" and photo["license"] == "CC BY 2.0"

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

    # ---------------------------------------------------------------- the rack (5F's, five numbered slots) at every question station
    t_q = [W(81, "First"), W(83, "Second"), W(84, "Third"), W(85, "Fourth"), W(86, "Fifth")]
    q_end = [E(82), E(83) + 0.2, E(84) + 0.2, E(85) + 0.2, E(86)]

    def rack(x, y, t_in, upto, first_new=None):
        """the teak rack at the station's right: tickets 1..upto (the ones asked at earlier stations already in; ticket
        first_new.. slide in on their ordinal word); empty slots show a '?'"""
        RKX, RKY, RKW, RKH = x + 1330, y - 260, 1000, 1060
        rk = add(TicketRack(RKX, RKY, RKW, RKH, t_in, n=5))
        for k in range(5):
            sy = rk.slot_y(k)
            new = first_new is not None and k >= first_new and k < upto
            if k < upto:
                add(RackTicket(RKX + 4, sy, 930, 172, t_in, str(k + 1), F.S6_QS[k], slide_t=t_q[k] - 0.05 if new else None,
                               now=(t_q[k], q_end[k]) if new else None, key="ABC"[k % 3]))
                if new:
                    inlay("?", RKX, sy + 34, 96, t_in, lit_t=t_in + 0.05, t_out=t_q[k] - 0.35, font="head", rgb=ACC,
                          align="center")
            else:
                inlay("?", RKX, sy + 34, 96, t_in, lit_t=t_in + 0.05, font="head", rgb=ACC, align="center")
        return rk

    # ======================================================================== 6A · 5 QUESTIONS · 3 HABITS; Q1 WHOSE? (lines 80-82)
    x, y = ctx.st(6, 0)
    tA = L(80) - 0.8
    t80a, t80f = W(80, "advice"), W(80, "five")
    t81s, t81e, t81c = W(81, "Salaried"), W(81, "self"), W(81, "casual")
    t82s, t82f = W(82, "salaried"), W(82, "four")
    inlay(F.S6A_HEAD, x - 1830, y - 700, 100, tA, lit_t=t80f, ghost=True, font="head", worn=True)
    inlay(F.S6A_NOT, x - 1830 + tw(F.S6A_HEAD, 100, "head") + 110, y - 700, 90, t80a - 0.3, lit_t=t80a, font="head", rgb=ACC)
    txt(F.UNIT, x - 1830, y - 622, 64, tA)
    rack(x, y, tA, 1, first_new=0)
    LP = 62.0
    R1, R2 = y - 380, y + 160
    sal = add(FigureLane(x - 1830, R1, F.PER100["sal"], LP, tA, t81s - 0.1, 0.35, SAL, rows=2))
    inlay(F.S6A_LANES[0], x - 1830, R1 - 118, 70, tA, lit_t=t81s - 0.05, ghost=True, font="condb", rgb=SAL)
    land(sal.end_x() + 50, R1 + 48, 130, str(F.PER100["sal"]), t81s, q_from=tA, rgb=SAL)
    XC2 = x - 420
    cas = add(FigureLane(XC2, R1, F.PER100["cas"], LP, tA, t81c - 0.1, 0.35, CAS, rows=2))
    inlay(F.S6A_LANES[2], XC2, R1 - 118, 70, tA, lit_t=t81c - 0.05, ghost=True, font="condb", rgb=CAS)
    land(cas.end_x() + 50, R1 + 48, 130, str(F.PER100["cas"]), t81c, q_from=tA, rgb=CAS)
    se = add(FigureLane(x - 1830, R2, F.PER100["se"], LP, tA, t81e - 0.1, 0.5, SE, rows=2,
                        tint=(F.SE_HELP, SE_HELP_RGB)))
    inlay(F.S6A_LANES[1], x - 1830, R2 - 118, 70, tA, lit_t=t81e - 0.05, ghost=True, font="condb", rgb=SE)
    land(se.end_x() + 50, R2 + 48, 130, str(F.PER100["se"]), t81e, q_from=tA, rgb=SE)
    # P01: a market in India, as the self-employed world (credit beside it)
    PW = 520
    add(Print("P01", x + 530, y + 60, PW, rot=1.2, t_in=tA + 0.1, pin=False, sfx=False))
    add(Rule((x + 530 - PW / 2 - 20, y + 60 + 305), (x + 530 + PW / 2 + 20, y + 60 + 305), tA + 0.1, dur=0.01, width=12, rgb=SE))
    inlay(photo["label"], x + 250, y + 470, 70, tA + 0.1, lit_t=tA + 0.2, font="head", rgb=FINK)
    txt(f"PHOTO: {photo['credit'].upper()} · {photo['license']}", x + 250, y + 545, 64, tA + 0.1)
    # line 82: the salaried lane boxed; 23.6% OF WORKERS
    add(BoxMark(x - 1860, R1 - 90, sal.end_x() + 250, R1 + 90, t82s - 0.05, width=10))
    land(x - 1830, R1 + 250, 104, F.S6A_SAL, t82f, rgb=SAL)
    inlay(F.S6A_SAL_SUB, x - 1830 + tw(F.S6A_SAL, 104) + 70, R1 + 245, 66, t82f - 0.1, lit_t=t82f + 0.15, font="condb", rgb=FINK)
    txt(F.S6A_SRC, x - 1830, y + 706, 64, tA + 0.2)
    hold(L(80) + 0.45, E(80), x, y, light=(x + 700, y - 300))
    ctx.frame(L(81) + 0.25, x - 8, y + 4, zoom=Z + 0.004, light=(x - 600, y - 100))
    ctx.frame(L(82) + 0.25, x - 12, y + 6, zoom=Z + 0.008, light=(x - 1000, y - 300))
    ctx.frame(E(82) - 0.05, x - 16, y + 8, zoom=Z + 0.012, light=(x - 900, y - 200))

    # ======================================================================== 6B · Q2 WHICH MEASURE? (line 83)
    x, y = ctx.st(6, 1)
    tB = L(83) - 0.45
    t83m, t83t, t83s = W(83, "month's"), W(83, "thirty"), W(83, "single")
    inlay(F.S6B_HEAD, x - 1830, y - 700, 100, tB, lit_t=tB + 0.1, font="head", worn=True)
    rack(x, y, tB, 2, first_new=1)
    PX = [x - 1380, x - 430, x + 430]
    keys, rgbs = ("sal", "se", "cas"), (SAL, SE, CAS)
    lit = {"sal": t83m, "se": t83t, "cas": t83s}
    for px, kk, rgb in zip(PX, keys, rgbs):
        inlay(F.WORLDS[kk], px, y - 560, 70, tB, lit_t=lit[kk] - 0.2, ghost=True, font="head", rgb=rgb, align="center")
    add(MonthPage(PX[0], y - 250, 700, 480, tB, lit_t=t83m, rgb=SAL))
    add(DayStrip(PX[1], y - 370, 860, 220, tB, lit_t=t83t - 0.1, dur=0.6, rgb=SE))
    add(CashTin(PX[1], y - 130, 540, 230, tB))
    add(DaySheet(PX[2], y - 250, 390, 480, tB, lit_t=t83s, rgb=CAS))
    for px, kk, rgb in zip(PX, keys, rgbs):
        inlay(F.MEASURE[kk], px, y + 110, 84, lit[kk] - 0.3, lit_t=lit[kk], font="head", rgb=FINK, align="center")
        inlay(F.FIG[kk], px, y + 260, 104, lit[kk] - 0.2, lit_t=lit[kk] + 0.1, font="fig", rgb=_mix(rgb, FINK, 0.25),
              align="center")
    for k in range(2):
        inlay("≠", (PX[k] + PX[k + 1]) / 2, y - 180, 150, tB, lit_t=t83s + 0.1 + 0.1 * k, ghost=True, font="head", rgb=ACC,
              align="center")
    inlay(F.S6B_NOTE, x - 1830, y + 470, 80, t83s - 0.1, lit_t=t83s + 0.25, font="head", rgb=ACC)
    txt(F.D_AVG + " · " + F.S6B_SRC, x - 1830, y + 706, 64, tB + 0.2)
    hold(L(83) + 0.35, E(83) - 0.05, x, y, light=(x - 500, y - 250))

    # ======================================================================== 6C · Q3 AVERAGE OR MEDIAN? (line 84)
    x, y = ctx.st(6, 2)
    tC = L(84) - 0.40
    t84a, t84m = W(84, "average"), W(84, "median")
    t84d, t84t = W(84, "adult"), W(84, "twice")
    inlay(F.S6C_HEAD, x - 1830, y - 700, 96, tC, lit_t=tC + 0.1, font="head", worn=True)
    rack(x, y, tC, 3, first_new=2)
    QP = 50.0
    QX = x - 1790
    QY1, QY2 = y - 500, y - 330
    add(FigureGrid(QX, QY1 - QP / 2, QP, 50, 1, tC, None, fig=1.20, unlit_fill=ADULT, sfx=False, squares=False))
    add(FigureGrid(QX, QY2 - QP / 2, QP, 50, 1, tC, None, fig=1.20, unlit_fill=ADULT, sfx=False, squares=False))
    for yq in (QY1 + 36, QY2 + 36):
        add(Rule((QX, yq), (QX + 50 * QP, yq), tC, dur=0.01, width=6, rgb=(196, 194, 186)))
    txt(F.S2D_ENDS[0], QX, QY1 - 60, 64, tC)
    inlay(F.S2D_MEDIAN_TAG, QX + 50 * QP, QY1 - 60, 66, tC, lit_t=t84m, ghost=True, font="condb", rgb=ACC, align="right")
    txt(F.S2D_ENDS[3], QX + 50 * QP, QY2 - 62, 64, tC, align="right")
    cx50 = QX + (F.S2D_MEDIAN_AT - 0.5) * QP
    add(Ring(cx50, QY1, 46, t84m - 0.05, width=10, rgb=ACC))
    k90 = F.S2D_AVG_AT - 50
    cx90 = QX + (k90 - 0.5) * QP
    add(Ring(cx90, QY2, 46, t84a - 0.05, width=10, rgb=ACC))
    inlay(F.S2D_AVG_TAG, cx90, QY2 + 110, 66, t84a - 0.1, lit_t=t84a + 0.1, font="condb", rgb=ACC, align="center")
    SD = 1450.0 / F.S2D_BARS[1][1]
    XD = x - 1250
    MY, AY = y + 20, y + 220
    inlay(F.S2D_BARS[0][0], XD - 40, MY + 30, 84, tC, lit_t=t84m, ghost=True, font="head", rgb=FINK, align="right")
    inlay(F.S2D_BARS[1][0], XD - 40, AY + 30, 84, tC, lit_t=t84a, ghost=True, font="head", rgb=FINK, align="right")
    mlen, alen = F.S2D_BARS[0][1] * SD, F.S2D_BARS[1][1] * SD
    add(PBar(XD, MY, mlen, 100, t84m - 0.25, rgb=ADULT, dur=0.3, lane=alen, lane_early=t84m - 0.25 - tC))
    add(PBar(XD, AY, alen, 100, t84a - 0.25, rgb=ADULT, dur=0.35, lane=alen, lane_early=t84a - 0.25 - tC))
    bw_m = tw(F.S2D_BARS[0][2], 78) + 80
    add(PaintBlock(XD + mlen + 30 + bw_m / 2, MY, bw_m, 134, tC + 0.1, dur=0.3))
    land(XD + mlen + 30 + bw_m / 2, MY + 27, 78, F.S2D_BARS[0][2], t84m, q_from=tC + 0.1, rgb=ON_ACC, align="center",
         spin_rgb=(110, 90, 20), accent=Q_ON_ACC)
    bw_a = tw(F.S2D_BARS[1][2], 78) + 80
    add(PaintBlock(XD + alen + 30 + bw_a / 2, AY, bw_a, 134, tC + 0.2, dur=0.3))
    land(XD + alen + 30 + bw_a / 2, AY + 27, 78, F.S2D_BARS[1][2], t84a, q_from=tC + 0.2, rgb=ON_ACC, align="center",
         spin_rgb=(110, 90, 20), accent=Q_ON_ACC)
    AXD = AY + 75
    add(Rule((XD, AXD), (XD + alen + 20, AXD), tC, dur=0.01, width=6, rgb=AXIS))
    for v_, s_ in F.S2D_TICKS:
        add(Rule((XD + v_ * SD, AXD), (XD + v_ * SD, AXD + 24), tC, dur=0.01, width=6, rgb=AXIS))
        txt(s_, XD + v_ * SD, AXD + 88, 64, tC, align="center")
    add(TileMarks(XD, AY, mlen, 100, F.S2D_TILES, alen - F.S2D_TILES * mlen, t84t - 0.32, step=0.12))
    x2 = XD + mlen + 30 + bw_m + 60
    land(x2, MY + 34, 96, F.S6C_TWICE, t84t, rgb=ACC, font="head")
    inlay(F.S6C_TWICE_SUB, x - 1830, y + 480, 64, t84t - 0.1, lit_t=t84t + 0.2, font="condb", rgb=NOTE)
    inlay(F.WIL_TAG, x - 1830, y + 560, 64, t84d - 0.2, lit_t=t84d, font="condb", rgb=FINK)
    txt(F.S2D_AXIS, x - 1830, y + 636, 64, tC + 0.2)
    txt(F.S2D_SRC, x - 1830, y + 706, 64, tC + 0.2)
    hold(L(84) + 0.35, E(84) - 0.05, x, y, light=(x - 500, y - 100))

    # ======================================================================== 6D · Q4 WHOSE NUMBERS? Q5 WHICH YEAR? (lines 85-86)
    x, y = ctx.st(6, 3)
    tD = L(85) - 0.40
    t85o, t85r, t85t, t85n = W(85, "official"), W(85, "research"), W(85, "tax"), W(85, "never")
    t86y, t86b, t86a = W(86, "year"), W(86, "before"), W(86, "after")
    inlay(F.S6D_HEAD, x - 1830, y - 700, 96, tD, lit_t=tD + 0.1, font="head", worn=True)
    rack(x, y, tD, 5, first_new=3)
    SLX = x - 1830
    for k, ((title, s1, s2), tt) in enumerate(zip(F.S6D_SRCS, (t85o, t85r, t85t))):
        add(Slip(SLX, y - 490 + 280 * k, 1290, 262, tD, tt, title, (s1, s2), size=74, sub_size=64, title_rgb=INK,
                 title_early=True))
    add(PlatformMirror(x - 405, y + 60, 110, tD, show_t=tD + 0.1, glint_t=t85t - 0.05, kind="form"))
    inlay(F.S5A_MOST, SLX, y + 318, 76, t85n - 0.3, lit_t=t85n, font="head", rgb=ACC)
    for k, s_ in enumerate(F.S6D_NOTE):
        inlay(s_, SLX, y + 410 + 70 * k, 64, E(85) - 0.1, lit_t=E(85) + 0.1 + 0.1 * k, font="condb", rgb=FINK)
    # Q5: 3B's two lines, small (index 2022 = 100; 2025 dashed: a new survey design)
    YRS = F.YEARS
    MX = {yr: x - 280 + 290 * k for k, yr in enumerate(YRS)}
    MYv = lambda v: y + 280 - (v - 100) * 36                        # noqa: E731
    inlay(F.S6D_Q5, x - 380, y - 560, 70, tD, lit_t=t86y, ghost=True, font="head", rgb=FINK)
    add(Hatch(MX[2024] + 20, MYv(120), MX[2025] + 40, MYv(100) + 20, tD, rgb=FINK, alpha=0.14))
    for yr in YRS:
        inlay(str(yr), MX[yr], y + 380, 70, tD, lit_t=t86y, ghost=True, font="head", rgb=FINK, align="center")
    for k in range(3):
        a_, b_ = YRS[k], YRS[k + 1]
        dash = (30, 18) if b_ == 2025 else None
        add(Rule((MX[a_], MYv(F.PAY_IDX[a_])), (MX[b_], MYv(F.PAY_IDX[b_])), tD, dur=0.01, width=18, rgb=SAL, dash=dash, z=50))
        add(Rule((MX[a_], MYv(F.CPI_IDX[a_])), (MX[b_], MYv(F.CPI_IDX[b_])), tD, dur=0.01, width=8, rgb=PRICE, dash=dash, z=51))
    txt(F.S3B_PAY, MX[2025], MYv(F.PAY_IDX[2025]) - 50, 70, tD, rgb=SAL, font="head", align="center")
    txt(F.S3B_CPI, MX[2025] + 110, MYv(F.CPI_IDX[2025]) + 84, 70, tD, rgb=PRICE, font="head", align="center")
    add(Ring(MX[2024], MYv(F.PAY_IDX[2024]), 60, t86a - 0.05, width=10))
    inlay(F.S6D_BEFORE, x - 380, y + 470, 70, t86b - 0.2, lit_t=t86b, font="head", rgb=SAL)
    inlay(F.S6D_AFTER, x - 380, y + 548, 70, t86a - 0.2, lit_t=t86a, font="head", rgb=ACC)
    inlay(F.S6D_SPAN + " · " + F.S6D_NEW, x - 380, y + 622, 64, t86a - 0.1, lit_t=t86a + 0.15, font="condb", rgb=NOTE)
    txt(F.S6D_SRC, x - 1830, y + 706, 64, tD + 0.2)
    hold(L(85) + 0.35, E(85), x, y, light=(x - 900, y - 150))
    ctx.frame(L(86) + 0.25, x - 10, y + 6, zoom=Z + 0.008, light=(x + 300, y + 100))
    ctx.frame(E(86) - 0.05, x - 14, y + 8, zoom=Z + 0.012, light=(x + 200, y + 150))

    # ======================================================================== 6E · THREE HABITS: 1 AND 2; MORE THAN HALF (lines 87-89)
    x, y = ctx.st(6, 4)
    tE = L(87) - 0.50
    t87h, t87c, t87s, t87n, t87l = W(87, "habits"), W(87, "Comparing"), W(87, "same"), W(87, "not"), W(87, "headline")
    t88c, t88p, t88w, t88l, t88n = W(88, "Counting"), W(88, "paperwork"), W(88, "written"), W(88, "paid"), W(88, "pension")
    t89h = W(89, "half")
    hb_lines = [(h.rsplit(" ", 2)[0], " ".join(h.rsplit(" ", 2)[1:])) if len(h) > 16 else (h,) for h in F.S6_HABITS]
    add(HabitBoard(x + 1330, y - 360, 1000, 860, tE, F.S6_BOARD, hb_lines, [t87c, t88c, W(90, "checking")],
                   now=[(t87c, t88c - 0.2), (t88c, E(89)), None], size=66))
    # habit 1: like with like (IV's two ratios), not a headline
    inlay(F.S6E_LIKE, x - 1830, y - 700, 100, tE, lit_t=t87s, ghost=True, font="head", worn=True)
    for k, (name, ratio) in enumerate(F.S6E_MOVES):
        yy = y - 520 + 150 * k
        txt(name, x - 1830, yy + 24, 70, tE + 0.1, rgb=FINK, font="head")
        pair = (F.S4A_ROWS[0][1], F.S4A_ROWS[1][1]) if k == 0 else (F.S2B_ROWS[0][1], F.S2B_ROWS[-1][1])
        sc = 700.0 / max(pair)
        add(PBar(x - 1450, yy - 20, pair[0] * sc, 36, tE + 0.1, rgb=SAL, dur=0.01, sfx=False))
        add(PBar(x - 1450, yy + 26, pair[1] * sc, 36, tE + 0.1, rgb=SAL, dur=0.01, sfx=False))
        txt(ratio, x - 1450 + 730, yy + 28, 76, tE + 0.1, rgb=ACC, font="head")
    txt(F.S4F_NOTE, x - 1830, y - 170, 64, tE + 0.2)
    add(Newspaper(x + 330, y - 440, 560, 400, tE, rot=-4.0, strike_t=t87n))
    hl = F.S6E_HEADLINE.rsplit(" ", 2)
    inlay(hl[0], x + 330, y - 150, 66, t87l - 0.3, lit_t=t87l, font="condb", rgb=ACC, align="center")
    inlay(" ".join(hl[1:]), x + 330, y - 75, 66, t87l - 0.3, lit_t=t87l + 0.05, font="condb", rgb=ACC, align="center")
    # habit 2: the paperwork as pay: 4D's three squares (share WITHOUT, non-farm salaried, 2025)
    inlay(F.S6E_PAY, x - 1830, y + 40, 84, t88p - 0.2, lit_t=t88p, font="head", rgb=FINK)
    txt(F.S6E_SQ_HEAD, x - 1830, y + 112, 64, t88p)
    CS = 34.0
    SQX = (x - 1830, x - 1330, x - 830)
    SQY = y + 150
    t_nm = (t88w, t88l, t88n)
    t_fill = (t89h - 0.35, t88l, t88n)
    for k in range(3):
        add(CellSquare(SQX[k], SQY, CS, tE, F.S4D_SQ[k][1], t_fill[k], dur=0.8 if k == 0 else 0.5, rgb=SAL))
        inlay(F.S6E_SQ[k], SQX[k], SQY + 10 * CS + 78, 70, tE, lit_t=t_nm[k] - 0.05, ghost=True, font="head", rgb=FINK)
        if k:
            inlay(F.S6E_SQ_VAL[k], SQX[k] + 5 * CS, SQY + 2.5 * CS + 30, 84, t_fill[k] + 0.3, lit_t=t_fill[k] + 0.5, font="fig",
                  rgb=INK, align="center")
    inlay(F.S6E_SQ_SUB, SQX[2], SQY + 10 * CS + 144, 64, t88n - 0.1, lit_t=t88n + 0.1, font="condb", rgb=NOTE)
    add(BoxMark(SQX[0] - 14, SQY - 14, SQX[0] + 10 * CS + 14, SQY + 10 * CS + 14, t89h - 0.05, width=10))
    BX = x + 250
    block(BX, y + 330, F.S6E_FIG, t89h, t88n + 0.5, size=120, pad=90, h=170)
    inlay(F.S6E_SQ_HEAD.split(" · ", 1)[1], BX - 300, y + 470, 64, t89h - 0.1,
          lit_t=t89h + 0.15, font="condb", rgb=FINK)
    inlay(F.S6E_FIG_LAB, BX - 300, y + 550, 76, E(89) + 0.02, lit_t=E(89) + 0.05, font="head", rgb=ACC)
    txt(F.S6E_SRC, x - 1830, y + 706, 64, tE + 0.2)
    hold(L(87) + 0.40, E(87), x, y, light=(x - 700, y - 350))
    ctx.frame(L(88) + 0.25, x - 10, y + 6, zoom=Z + 0.006, light=(x - 900, y + 300))
    ctx.frame(L(89) + 0.25, x - 14, y + 8, zoom=Z + 0.009, light=(x - 300, y + 350))
    ctx.frame(E(89) - 0.05, x - 18, y + 10, zoom=Z + 0.012, light=(x - 200, y + 300))

    # ======================================================================== 6F · HABIT 3; A SMALLER RAISE; THE DATA (lines 90-92)
    x, y = ctx.st(6, 5)
    tF = L(90) - 0.45
    t90o, t90k, t90c, t90i = W(90, "once"), W(90, "checking"), W(90, "consumer"), W(90, "index")
    t91r, t91f = W(91, "raise"), W(91, "fall")
    t92l, t92s, t92m, t92d = W(92, "learning"), W(92, "self"), W(92, "sampled"), W(92, "dated")
    inlay(F.S6F_HEAD, x - 1830, y - 700, 100, tF, lit_t=t90o, ghost=True, font="head", worn=True)
    add(HabitBoard(x + 1330, y - 360, 1000, 860, tF, F.S6_BOARD, hb_lines, [tF, tF, t90k],
                   now=[None, None, (t90k, E(92))], size=66))
    SCc = 1900.0 / F.r25["p"]
    XC = x - 1690
    RYc = [y - 520, y - 300, y - 80]
    vals = [F.r22["p"], F.salary_2022_in_2025_rupees, F.r25["p"]]
    l22, l25p, l25 = (v_ * SCc for v_ in vals)
    for k in range(3):
        txt(F.S6F_ROWS[k][0], XC, RYc[k] - 82, 70, tF, rgb=FINK, font="head")
    add(PBar(XC, RYc[0], l22, 110, tF, rgb=SAL, dur=0.3))
    add(PBar(XC, RYc[1], l22, 110, tF + 0.1, rgb=SAL, dur=0.3, ext=(l25p - l22, t90c - 0.1, 0.45), rgb2=FINK))
    add(PBar(XC, RYc[2], l25, 110, tF + 0.2, rgb=SAL, dur=0.3))
    txt(F.S6F_ROWS[0][1], XC + l22 + 40, RYc[0] + 30, 84, tF + 0.3, rgb=FINK, font="fig")
    txt(F.S6F_ROWS[2][1], XC + l25 + 40, RYc[2] + 30, 84, tF + 0.5, rgb=FINK, font="fig")
    wq = tw(F.S6F_ROWS[1][1], 88) + 80
    block(XC + l25p + 40 + wq / 2, RYc[1], F.S6F_ROWS[1][1], t90i, tF + 0.3, size=88, pad=80, h=130)
    add(Hatch(XC + l22, RYc[2] - 55, XC + l25p, RYc[2] + 55, t90c - 0.1, rgb=FINK, alpha=0.55, step=30, width=8, outline=False,
              z=40))
    add(PBar(XC + l25p, RYc[2], l25 - l25p, 110, t90i + 0.1, rgb=ACC, dur=0.3, z=41))
    inlay(F.S6F_PARTS[0], XC + (l22 + l25p) / 2 - 60, RYc[2] + 134, 70, t90c, lit_t=t90c + 0.1, font="head", rgb=FINK,
          align="center")
    inlay(F.S6F_PARTS[1], XC + l25p + 30, RYc[2] + 134, 70, t90i + 0.1, lit_t=t90i + 0.3, font="head", rgb=ACC)
    # line 91: the guide at 2022's pay in 2025 prices; a smaller raise (ILLUSTRATION) falls short of it
    GX = XC + l25p
    RG = y + 250
    add(Rule((GX, RYc[1] + 60), (GX, y + 580), t91r - 0.1, dur=0.5, width=8, rgb=ACC, dash=(20, 14)))
    inlay(F.S6F_GHOST[0], XC, RG - 80, 70, t91r - 0.2, lit_t=t91r, font="head", rgb=FINK)
    inlay(F.S6F_GHOST[1], XC + tw(F.S6F_GHOST[0], 70, "head") + 50, RG - 80, 64, t91r - 0.2, lit_t=t91r + 0.1, font="condb",
          rgb=NOTE)
    short = l22 + (l25p - l22) * 0.45
    add(PBar(XC, RG, short, 100, t91r, rgb=_mix(SAL, (40, 44, 50), 0.45), dur=0.45))
    add(Hatch(XC + short, RG - 50, GX, RG + 50, t91f - 0.1, rgb=ACC, alpha=0.8, step=26, width=7, outline=True, z=40))
    inlay(F.S6F_LINE, GX + 40, y + 560, 70, t91f - 0.2, lit_t=t91f, font="head", rgb=ACC)
    txt(F.S6F_NOTE, x - 1830, y + 636, 64, tF + 0.2)
    inlay(F.EDUCATION, x - 1830, y + 706, 64, t92l - 0.2, lit_t=t92l, font="condb", rgb=FINK)
    # line 92: how the survey counts (right, under the board)
    DX = x + 620
    inlay(F.S6F_DATA_HEAD, DX, y + 190, 70, t92s - 0.6, lit_t=t92s - 0.4, font="head", rgb=FINK)
    for k, (s_, tt) in enumerate(zip(F.S6F_DATA, (t92s, t92m, t92d))):
        inlay(s_, DX + 90, y + 285 + 82 * k, 66, tt - 0.2, lit_t=tt, font="condb", rgb=FINK)
        add(TickLine(DX + 30, y + 273 + 82 * k, 30, tt + 0.05, width=11))
    add(Arrow((x - 900, y + 400), (x - 1790, y + 400), t92d + 0.1, dur=0.4, width=14, head=60, rgb=ACC))
    hold(L(90) + 0.35, E(90), x, y, light=(x - 700, y - 250))
    ctx.frame(L(91) + 0.25, x - 10, y + 6, zoom=Z + 0.006, light=(x - 700, y + 150))
    ctx.frame(L(92) + 0.25, x - 14, y + 8, zoom=Z + 0.009, light=(x + 700, y + 300))
    ctx.frame(E(92) - 0.15, x - 18, y + 10, zoom=Z + 0.012, light=(x + 300, y + 200))
    add(Veil(ctx.board, x - 2000, y - 900, x + 2000, y + 840, E(92) + 0.1, strength=0.30))
