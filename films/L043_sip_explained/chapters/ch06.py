"""Chapter VI · STAYING POWER (lines 78-93; row 6, aisle 6, running LEFT; stations 6A..6F at x = 27,000 ... 0, y = 15,000).

6A (78-79) THE MOST RECENT TEN YEARS (PAST + SRC_TRI top right): the decade's bin (JAN 2017 – DEC 2026: jute to ₹12 lakh, wheat
           to ₹22.1 lakh, COMPUTED) and XIRR 11.8% A YEAR on "eleven"; beside it the index's month-end closes over the same ten
           years, chalked point by point, its two deep falls dotted and dated on "falls" (−38%: 14 JAN – 23 MAR 2020; −15%: 2 JAN –
           30 MAR 2026; high to low by day, COMPUTED; no cause given). Line 79: AMFI's SIP money in each financial year, FY 2016-17
           .. FY 2025-26, ten jute bars on one scale from ₹0; FY 2020-21 boxed vermilion on "fell", FY 2020-21: −4.0% on "once"
           (THE ONLY YEAR BELOW THE ONE BEFORE · COMPUTED), INDEX +72.5% on "seventy-two" (31 MAR 2020 – 31 MAR 2021). No cause.
6B (80-82) NEW SIPS · SIPS ENDED (EACH MONTH, APR – NOV 2026 · LAKH ACCOUNTS; AMFI's SIP page, read 31 Dec 2026): eight pairs of
           chalk bars on one scale from 0 (left: new SIPs registered; right: discontinued or tenure completed), no colour for the
           gap; the index's month-on-month change under them (COMPUTED), SEP 2026: INDEX −6.0% lit on "September" (the fall the
           voice dates); October boxed: ENDED: 59.12 LAKH on "fifty-nine", NEW SIPS: 50.68 LAKH on "fifty"; line 81: AMFI's column
           and footnote on a RECREATION card (R4), marked on "three" and "includes"; line 82: NO REASONS RECORDED on "reasons".
           No reason is given, nobody is blamed.
6C (83-84) STOP ≠ SALE: the saver's stack of sacks (5F's "?" sack among them); on "stopping" a vermilion chalk line and the
           empty slots beyond it (STOPPED: NO NEW SACKS); THE STACK STAYS on "stay"; line 84: on "only" four sacks are carried out
           of the stack (A SALE: SACKS GO OUT), THE RESULT IS FIXED ONLY AT A SALE on "locked".
6D (85-86) THE TIMING GAP · TWO US STUDIES: two rate bars on one scale from 0: Morningstar (MIND THE GAP 2026 · US FUNDS · DECADE
           TO DEC 2025) ≈ 1.2 POINTS on "two"; the FAJ study (12 MAY 2026 · SAME US DATA) 0.10 POINT on "zero"; DISPUTED stencilled
           in vermilion on "disputed". Both US; never India data.
6E (87-92) NOT ADVICE stencilled on "advice", HABITS, AS QUESTIONS on "habits"; five clerk's slates laid out pale, each lit on its
           line with a vermilion tick: 1 KNOWING / 2 READING / 3 ASKING / 4 DECIDING / 5 CHECKING, each with a question (never an
           order; no slate types three words of its line).
6F (93)    AND OF EVERY FIGURE: / WHICH DATES? stencilled on "which"; 1A's two windows on two sack tags lit on "dates";
           F.EDUCATION chalked in the world; the arrow out LEFT to U6; the station sinks back. Then the finale (finale.py).
Facts from ctx.F only (the STAGE-4 BLOCK); every figure lands at once on its word ("?" before); pictures move.
"""
import kit

from items import (ACC, FINK, FMUTE, GRAIN, Arrow, BoxMark, CarryOut, ChalkLine, ChalkPath, Dot, FlatBar, GrainBin, Inlay,
                   JuteBar, PairBars, RecCard, Ring, Rule, SackRow, Slate, Slip, Stencil, StripBars, TickMark, Veil)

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

    def past(x, y, t_in, y0=-700):
        """PAST (two lines) and the source, top right, on every frame of an index figure"""
        xr = x + 1830
        txt(F.PAST_A, xr, y + y0, 72, t_in, rgb=ACC, align="right")
        txt(F.PAST_B, xr, y + y0 + 85, 72, t_in, rgb=FMUTE, align="right")
        txt(F.SRC_TRI, xr, y + y0 + 170, 72, t_in, rgb=FMUTE, align="right")

    # ======================================================================== 6A · THE MOST RECENT TEN YEARS (lines 78-79)
    x, y = ctx.st(6, 0)
    tA = L(78) - 0.8
    t78d, t78m, t78e, t78f = W(78, "December"), W(78, "made"), W(78, "eleven"), W(78, "falls")
    t79t, t79f, t79o, t79s = W(79, "table"), W(79, "fell"), W(79, "once"), W(79, "seventy-two")
    chalk(F.S6A_HEAD, x - 1830, y - 700, 104, tA, lit_t=L(78) + 0.1, ghost=True, font="head", align="left")
    chalk(F.S6A_WIN, x - 1830, y - 600, 84, tA, lit_t=t78d, ghost=True, font="head", align="left")
    land(x - 1830, y - 470, 116, F.S6A_XIRR, t78e, q_from=L(78) + 0.3, rgb=ACC)
    past(x, y, tA)
    # the decade's bin (₹ scale from 0: 30 px per lakh): jute to ₹12 lakh as the voice names the decade, wheat to ₹22.1 lakh
    LK = F.LAKH
    BX, BY, PPL = x - 1590, y + 400, 30.0
    put, val = F.LATEST10["invested"] / LK, F.LATEST10["value"] / LK
    binA = add(GrainBin(BX, BY, 250, PPL, 24, tA, bands=1.2,
                        put=[(tA, 0.0), (L(78) + 0.2, 0.0), (t78d, put)],
                        total=[(tA, 0.0), (L(78) + 0.2, 0.0), (t78d, put), (t78e - 0.55, put), (t78e - 0.05, val)]))
    add(ChalkLine((BX - 160, binA.top_y(put)), (BX + 160, binA.top_y(put)), t78d + 0.05, dur=0.3, width=12, sfx=False))
    land(BX + 190, binA.top_y(val) + 30, 96, F.S6A_VAL, t78e, q_from=L(78) + 0.3, rgb=FINK, font="head")
    txt(F.S6A_IN, BX + 190, binA.top_y(put) + 26, 72, t78d + 0.1, rgb=FMUTE)
    v1, v2 = F.S6A_VALUED.split(" · ")
    txt(v1, BX + 190, binA.top_y(val) + 110, 72, t78e + 0.1, rgb=FMUTE)
    txt(v2, BX + 190, binA.top_y(val) + 190, 72, t78e + 0.1, rgb=FMUTE)
    # the index over the same ten years: month-end closes (and the four marked days), chalked from 0
    PX0, PX1, PB, PT = x - 650, x + 350, y + 300, 40_000.0
    ppv = 560.0 / PT
    d0, d1 = F.S6A_PATH[0][0], F.S6A_PATH[-1][0]
    span = (d1 - d0).days

    def px(d):
        return PX0 + (PX1 - PX0) * (d - d0).days / span

    pts = [(px(d), PB - v * ppv) for d, v in F.S6A_PATH]
    add(Rule((PX0 - 20, PB), (PX1 + 20, PB), tA, dur=0.01, width=8, rgb=FMUTE))
    add(Rule((PX0 - 20, PB), (PX0 - 20, PB - PT * ppv), tA, dur=0.01, width=8, rgb=FMUTE))
    for v in (10_000, 20_000, 30_000, 40_000):
        add(Rule((PX0 - 20, PB - v * ppv), (PX1 + 20, PB - v * ppv), tA, dur=0.01, width=4, rgb=GRID_RGB, dash=(18, 26), z=25))
    add(ChalkPath(pts, tA, (L(78) + 0.35, t78m - 0.1), width=9, dot=0))
    for yy, s in F.S6A_YEARS:
        from datetime import date as _d
        txt(s, px(_d(yy, 1, 1)) if yy < 2026 else PX1, PB + 80, 72, tA, rgb=FMUTE, align="center" if yy < 2026 else "right")
    # the two deep falls: a vermilion dot at each low, rings on "falls", dated under the chart
    lows = [F.CRASH_2020["low"], F.S6A_PATH[-1][0].replace(month=3, day=30)]
    for k, (dlow, (pc, dates)) in enumerate(zip(lows, F.S6A_FALLS)):
        lx, ly = px(dlow), PB - F.TRI_DAYS[dlow] * ppv
        add(Dot(lx, ly, 16, t78f + 0.1 * k))
        add(Ring(lx, ly, 70, t78f + 0.1 * k, width=9))
        yy = PB + 250 + 85 * k
        add(Dot(x - 1815, yy - 24, 16, t78f + 0.1 * k))
        chalk(pc + " · " + dates, x - 1780, yy, 72, tA, lit_t=t78f + 0.1 * k, font="condb", align="left", rgb=FINK)
    txt(F.S6A_FALL_NOTE, x - 1830, PB + 420, 72, t78f + 0.2, rgb=FMUTE)
    txt(F.S6A_AXIS, PX0 - 20, PB + 165, 72, tA, rgb=FMUTE)
    # line 79: SIP money in each financial year (AMFI's yearly table), ten jute bars on one scale from ₹0
    QX0, QB, QP, QW = x + 630, y + 440, 124.0, 86.0
    CX0 = x + 450                                             # the callouts' left edge (above the short early bars)
    qppv = 560.0 / 349_589
    txt(F.S6A_FY_HEAD, CX0, y - 420, 80, L(79) - 0.2, rgb=FINK)
    tq = [t79t - 0.55 + 0.06 * i for i in range(len(F.S6A_FY))]
    for i, (fy, v) in enumerate(F.S6A_FY):
        bx = QX0 + QP * i
        add(JuteBar(bx, QB, QW, v * qppv, tq[i], dur=0.35))
        if fy in F.S6A_FY_LAB:
            al = "right" if i == len(F.S6A_FY) - 1 else "center"
            xx = x + 1830 if al == "right" else bx
            txt(F.S6A_FY_LAB[fy], xx, QB + 80, 72, L(79) - 0.2, rgb=ACC if fy == "2020-21" else FMUTE, align=al)
    add(Rule((QX0 - 64, QB), (x + 1830, QB), L(79) - 0.2, dur=0.01, width=8, rgb=FMUTE))
    i5 = [fy for fy, _v in F.S6A_FY].index("2020-21")
    b5x, b5h = QX0 + QP * i5, F.S6A_FY[i5][1] * qppv
    add(BoxMark(b5x - QW / 2 - 22, QB - b5h - 22, b5x + QW / 2 + 22, QB + 10, t79f, width=10))
    f1, f2 = F.S6A_FY[0], F.S6A_FY[-1]
    txt(F.grp(f1[1]), QX0 + QW / 2, QB - f1[1] * qppv - 80, 64, L(79) - 0.2, rgb=FMUTE, align="right", font="head")
    txt(F.grp(f2[1]), x + 1830, QB - f2[1] * qppv - 30, 64, L(79) - 0.2, rgb=FMUTE, align="right", font="head")
    chalk("FY 2020-21: " + F.S6A_DIP, CX0, y - 300, 96, t79o - 0.2, lit_t=t79o, font="head", align="left", rgb=ACC)
    txt(F.S6A_DIP_SUB[0], CX0, y - 220, 72, t79o + 0.1, rgb=FINK)
    txt(F.S6A_DIP_SUB[1], CX0, y - 145, 72, t79o + 0.1, rgb=FMUTE)
    land(CX0, y - 30, 96, F.S6A_IDX, t79s, q_from=t79o + 0.2, rgb=GRAIN, font="head")
    txt(F.S6A_IDX_SUB[0], CX0, y + 50, 72, t79s + 0.1, rgb=FINK)
    txt(F.S6A_IDX_SUB[1], CX0, y + 125, 72, t79s + 0.1, rgb=FMUTE)
    # (stage 4 review) clear space between the callouts, the line chart's labels and the bars: at least 24 px at 1080p
    w_sub = max(tw(F.S6A_IDX_SUB[0], 72), tw(F.S6A_IDX_SUB[1], 72))
    for i, (fy, v) in enumerate(F.S6A_FY):
        bx0 = QX0 + QP * i - QW / 2
        if bx0 < CX0 + w_sub:
            assert QB - v * qppv - (y + 125) >= 53, (fy, QB - v * qppv - (y + 125))
    assert PX1 + 53 < QX0 + QW / 2 - tw(F.grp(F.S6A_FY[0][1]), 64, "head") and PX0 - 20 + tw(F.S6A_AXIS, 72) + 53 < QX0 - 64
    s1, s2 = F.S6A_FY_SUB.split(" · ", 1)
    txt(s1 + " · TEN FULL YEARS · ONE SCALE", CX0, QB + 170, 72, L(79) - 0.2, rgb=FMUTE)
    txt(s2, CX0, QB + 250, 72, L(79) - 0.2, rgb=FMUTE)
    hold(L(78) + 0.40, E(78) - 0.10, x + 10, y, light=(x - 900, y))
    hold(L(79) + 0.30, E(79) + 0.10, x - 10, y + 5, light=(x + 1000, y))

    # ======================================================================== 6B · NEW SIPS · SIPS ENDED (lines 80-82)
    x, y = ctx.st(6, 1)
    tB = L(80) - 0.8
    t80o, t80s, t80n, t80f = W(80, "October"), W(80, "September"), W(80, "fifty-nine"), W(80, "fifty", nth=1)
    t81t, t81s, t81i = W(81, "three"), W(81, "stop"), W(81, "includes")
    t82r = W(82, "reasons")
    chalk(F.S6B_HEAD, x - 1830, y - 700, 104, tB, lit_t=L(80) + 0.1, ghost=True, font="head", align="left")
    txt(F.S6B_SUB, x - 1830, y - 615, 72, tB, rgb=FMUTE)
    YB, PPV, P0, PP, BWD = y + 200, 7.0, x - 1480, 230.0, 80.0
    pairs = [(P0 + PP * i, n, d) for i, (_m, n, d) in enumerate(F.S6B_PAIRS)]
    add(PairBars(YB, PPV, BWD, pairs, tB, [t80o - 0.3 + 0.05 * i for i in range(8)], [t80o + 0.05 + 0.05 * i for i in range(8)],
                 1e9))
    top = YB - 70 * PPV
    add(Rule((P0 - 190, YB), (P0 - 190, top), tB, dur=0.01, width=8, rgb=FMUTE))
    add(Rule((P0 - 190, YB), (P0 + PP * 7 + 150, YB), tB, dur=0.01, width=8, rgb=FMUTE))
    for v, s in F.S6B_TICKS:
        yy = YB - v * PPV
        add(Rule((P0 - 208, yy), (P0 + PP * 7 + 150, yy), tB, dur=0.01, width=4, rgb=GRID_RGB, dash=(18, 26), z=25))
        txt(s, P0 - 224, yy + 26, 72, tB, rgb=FMUTE, align="right")
    i_oct = [p[0] for p in F.S6B_PAIRS].index("OCT")
    for i, (m, _n, _d) in enumerate(F.S6B_PAIRS):
        if i == i_oct:
            chalk(m, P0 + PP * i, YB + 80, 72, tB, lit_t=t80o, ghost=True, font="condb", align="center", rgb=ACC)
        else:
            txt(m, P0 + PP * i, YB + 80, 72, tB, rgb=FMUTE, align="center")
    ox = P0 + PP * i_oct
    add(BoxMark(ox - BWD - 30, YB - F.SIP_ACCOUNTS["Oct-26"][2] * PPV - 30, ox + BWD + 30, YB + 12, t80n - 0.15, width=10))
    XR_ = x + 180
    chalk(F.S6B_OCT[0], x - 1830, y - 455, 84, tB, lit_t=t80o, ghost=True, font="head", align="left")
    lab_e, lab_n = F.S6B_OCT_LAB[1], F.S6B_OCT_LAB[0]
    we = tw(F.S6B_OCT[2], 84, "head")
    wn = tw(F.S6B_OCT[1], 84, "head")
    land(XR_, y - 455, 84, F.S6B_OCT[1], t80f, q_from=L(80) + 0.2, rgb=FINK, font="head", align="right")
    chalk(lab_n, XR_ - wn - 30, y - 455, 84, tB, lit_t=t80f, ghost=True, font="head", align="right")
    land(XR_, y - 330, 84, F.S6B_OCT[2], t80n, q_from=L(80) + 0.2, rgb=ACC, font="head", align="right")
    chalk(lab_e, XR_ - we - 30, y - 330, 84, tB, lit_t=t80n, ghost=True, font="head", align="right", rgb=ACC)
    # the index's September 2026 (the fall the voice dates; COMPUTED from the month-end closes), under the month labels
    sp1, sp2 = F.S6B_SEP
    add(Arrow((P0 + PP * 5, YB + 120), (P0 + PP * 5, YB + 205), t80s, dur=0.3, width=12, head=44, rgb=ACC))
    chalk(sp1, x - 1830, YB + 300, 80, tB, lit_t=t80s, ghost=True, font="head", align="left", rgb=ACC)
    txt(F.S6B_IDX_NOTE.split(" · ")[0] + " · " + sp2, x - 1830, YB + 380, 72, t80s + 0.1, rgb=FMUTE)
    for k, s_ in enumerate(F.S6B_LEG):
        txt(s_, x - 1830, YB + 470 + 80 * k, 72, tB, rgb=FINK if k == 0 else FMUTE)
    # line 81: AMFI's column and footnote (R4, real words); line 82: no reasons in the data
    from items import wrap_words
    CX_, CW, CS = x + 1090, 1480, 68
    body = " ".join(F.S6B_CARD)
    lines_ = wrap_words(res, body, CS, CW - 200, font="serif")
    assert " ".join(lines_) == body
    ch = RecCard.need_h(len(lines_), CS, True, 72)
    k3 = next(i for i, l_ in enumerate(lines_) if "consecutive" in l_)
    kt = next(i for i, l_ in enumerate(lines_) if "tenure" in l_)
    add(RecCard(CX_, y - 780 + ch / 2, CW, ch, tB, lines_, header=F.S6B_CARD_HEAD, footer=F.RECREATION, size=CS,
                hi=[(k3, t81t), (kt, t81i)], align="left"))
    yl = y - 780 + ch + 150
    chalk(F.S6B_NONE, x + 350, yl, 100, tB, lit_t=t82r, ghost=True, font="head", align="left")
    txt(F.S6B_NONE_SUB, x + 350, yl + 90, 72, t82r + 0.15, rgb=FMUTE)
    txt(F.S6B_SRC, x + 350, yl + 180, 72, tB, rgb=FMUTE)
    assert yl + 180 < y + 759, yl
    hold(L(80) + 0.35, E(80) - 0.10, x + 10, y, light=(x - 700, y))
    hold(L(81) + 0.30, E(81) - 0.10, x, y + 5, light=(x + 1000, y - 200))
    hold(L(82) + 0.30, E(82) + 0.10, x - 10, y + 8, light=(x + 900, y + 300))

    # ======================================================================== 6C · STOP ≠ SALE (lines 83-84)
    x, y = ctx.st(6, 2)
    tC = L(83) - 0.8
    t83s, t83l, t83y = W(83, "stopping"), W(83, "selling"), W(83, "stay")
    t84l, t84o, t84s = W(84, "locked"), W(84, "only"), W(84, "sold")
    ws = tw("STOP ", 130, "head")
    wne = tw("≠ ", 130, "head")
    chalk("STOP", x - 1830, y - 660, 130, tC, lit_t=L(83) + 0.1, ghost=True, font="head", align="left")
    chalk("≠", x - 1830 + ws, y - 660, 130, tC, lit_t=t83l, ghost=True, font="head", align="left", rgb=ACC)
    chalk("SALE", x - 1830 + ws + wne, y - 660, 130, tC, lit_t=t83l, ghost=True, font="head", align="left")
    SP, SW_, SH_ = 250.0, 220.0, 260.0
    R1, R2 = y - 130, y + 220
    XS0 = x - 1430                                           # the stack: 2 rows x 7 sacks (the two left columns will be sold)
    stay = [(XS0 + SP * c, r) for r in (R1, R2) for c in range(2, 7)]
    sold = [(XS0 + SP * c, r) for r in (R1, R2) for c in range(0, 2)]
    add(SackRow(XS0 + 2 * SP, R1, SP, 5, 2, tC, w=SW_, h=SH_, pitch_y=R2 - R1, lit=(t83y, list(range(10))), sfx=False))
    add(CarryOut(sold, SW_, SH_, tC, t84o, dx=-980.0, dy=0.0, dur=0.9, gap=0.14))
    chalk("?", XS0 + 6 * SP, R1 + 70, 190, tC, rgb=ACC, font="head", align="center", t_out=t83y)
    XE0 = x + 520                                            # the slots beyond the stop: no new sacks arrive
    add(SackRow(XE0, R1, SP, 3, 2, tC, times=[1e9] * 6, w=SW_, h=SH_, pitch_y=R2 - R1, slots=True, sfx=False))
    add(ChalkLine((x + 330, R1 - 200), (x + 330, R2 + 200), t83s - 0.05, dur=0.3, width=16))
    chalk(F.S6C_STOP[0], XE0 - 140, y - 450, 84, tC, lit_t=t83s, ghost=True, font="head", align="left", rgb=ACC)
    chalk(F.S6C_STOP[1], XE0 - 140, y - 360, 84, tC, lit_t=t83s + 0.1, ghost=True, font="head", align="left")
    chalk(F.S6C_STAY[0], XS0 + 2 * SP - 130, y - 450, 84, tC, lit_t=t83y, ghost=True, font="head", align="left")
    txt(F.S6C_STAY[1], XS0 + 2 * SP - 130, y - 370, 72, t83y + 0.1, rgb=FMUTE)
    chalk(F.S6C_SALE[0], x - 1830, y + 500, 84, tC, lit_t=t84o, ghost=True, font="head", align="left", rgb=ACC)
    chalk(F.S6C_SALE[1], x - 1830 + tw(F.S6C_SALE[0] + " ", 84, "head"), y + 500, 84, tC, lit_t=t84o, ghost=True, font="head",
          align="left")
    chalk(F.S6C_FIX, x - 1830, y + 640, 84, tC, lit_t=t84l, ghost=True, font="head", align="left")
    txt(F.S6C_UNIT, x + 1830, y + 500, 72, tC, rgb=FMUTE, align="right")
    hold(L(83) + 0.30, E(83) - 0.10, x + 10, y, light=(x - 300, y))
    hold(L(84) + 0.30, E(84) + 0.10, x - 10, y + 5, light=(x - 900, y + 100))

    # ======================================================================== 6D · THE TIMING GAP (lines 85-86)
    x, y = ctx.st(6, 3)
    tD = L(85) - 0.8
    t85t, t85m, t85w = W(85, "timing"), W(85, "Morningstar"), W(85, "two")
    t86s, t86z, t86d, t86i = W(86, "study"), W(86, "zero"), W(86, "disputed"), W(86, "size")
    chalk(F.S6D_HEAD, x - 1830, y - 700, 104, tD, lit_t=L(85) + 0.1, ghost=True, font="head", align="left")
    txt(F.S6D_SUB, x - 1830, y - 615, 72, t85t, rgb=FMUTE)
    X0, UPP = x - 1400, 1500.0                              # 0 points at X0; 1,500 world px per percentage point
    YM, YF, BH = y - 250, y + 290, 110.0
    for v, s in F.S6D_TICKS:
        xx = X0 + v * UPP
        add(Rule((xx, y - 380), (xx, y + 440), tD, dur=0.01, width=4 if v else 8, rgb=GRID_RGB if v else FMUTE,
                 dash=(18, 26) if v else None, z=25))
        txt(s, xx, y + 520, 72, tD, rgb=FMUTE, align="center")
    txt(F.S6D_AXIS, X0 - 60, y + 620, 72, tD, rgb=FMUTE)
    chalk(F.S6D_MSTAR[0], X0 + 30, YM - 170, 80, tD, lit_t=t85m, ghost=True, font="head", align="left")
    txt(F.S6D_MSTAR[1], X0 + 30, YM - 95, 72, t85m, rgb=FMUTE)
    add(FlatBar(X0, YM, 1.2 * UPP, BH, t85w - 0.35, rgb=FMUTE, dur=0.35))
    land(X0 + 1.2 * UPP + 60, YM + 42, 116, F.S6D_M_VAL, t85w, q_from=t85m, rgb=FINK)
    txt(F.S6D_M_SUB, X0 + 1.2 * UPP + 60, YM + 130, 72, t85w + 0.15, rgb=FMUTE)
    chalk(F.S6D_FAJ[0], X0 + 30, YF - 170, 80, tD, lit_t=t86s, ghost=True, font="head", align="left")
    txt(F.S6D_FAJ[1], X0 + 30, YF - 95, 72, t86s, rgb=FMUTE)
    add(FlatBar(X0, YF, 0.10 * UPP, BH, t86z - 0.3, rgb=FMUTE, dur=0.3))
    land(X0 + 0.10 * UPP + 60, YF + 42, 116, F.S6D_F_VAL, t86z, q_from=t86s, rgb=FINK)
    txt(F.S6D_F_SUB, X0 + 0.10 * UPP + 60, YF + 130, 72, t86z + 0.15, rgb=FMUTE)
    add(Stencil(F.S6D_DISPUTED, x + 1380, YF + 60, 150, t86i, align="center"))   # sprayed on "size", clean by "disputed"
    hold(L(85) + 0.35, E(85) - 0.10, x + 10, y, light=(x - 500, y - 200))
    hold(L(86) + 0.30, E(86) + 0.30, x - 10, y + 5, light=(x + 100, y + 200))

    # ======================================================================== 6E · NOT ADVICE: FIVE HABITS (lines 87-92)
    x, y = ctx.st(6, 4)
    tE = L(87) - 0.8
    t87a, t87h = W(87, "advice"), W(87, "habits")
    add(Stencil(F.S6E_NOT, x - 1830, y - 610, 140, t87a - 0.05, align="left"))
    wnot = kit.text_width(res, F.S6E_NOT, 140, "head", 0.06)
    chalk(F.S6E_SUB, x - 1830 + wnot + 110, y - 610, 92, tE, lit_t=t87h, ghost=True, font="head", align="left")
    SW5, SG = 690.0, 52.5
    lit_w = [W(88, "Knowing"), W(89, "Reading"), W(90, "Asking"), W(91, "Deciding"), W(92, "Checking")]
    for k, (num, verb, parts) in enumerate(F.S6E_SLATES):
        sx = x - 1830 + SW5 / 2 + k * (SW5 + SG)
        lt = lit_w[k]
        lines = [(num, 150, "fig", ACC, lt), (verb, 92, "head", FINK, lt)]
        for part in parts:
            lines.append((part, 76, "condb", FINK, lt + 0.15))
        sl = add(Slate(sx, y + 140, SW5, 1060, tE, lines, align="center", pad=55, gap=1.38))
        add(TickMark(sx - SW5 / 2 + 70, y - 240, 80, lt + 0.05))
    # the light walks along the slates as each is lit
    hold(L(87) + 0.35, E(87) - 0.10, x, y, light=(x - 900, y - 300))
    for k in range(5):
        i = 88 + k
        sx = x - 1830 + SW5 / 2 + k * (SW5 + SG)
        hold(L(i) + 0.05, E(i) - 0.05 if k < 4 else E(i) + 0.10, x - 2 * k, y + k, light=(sx, y + 100), dz=0.002)

    # ======================================================================== 6F · WHICH DATES? (line 93)
    x, y = ctx.st(6, 5)
    tF = L(93) - 0.8
    t93a, t93n, t93w, t93d = W(93, "any"), W(93, "number"), W(93, "which"), W(93, "dates")
    chalk(F.S6F_ASK, x - 1830, y - 600, 96, tF, lit_t=L(93) + 0.1, ghost=True, font="head", align="left")
    add(Stencil(F.S6F_Q, x - 1830, y - 280, 250, t93n - 0.1, align="left"))    # clean by "which": pinned before the turn
    for k, s_ in enumerate(F.S6F_TAGS):
        add(Slip(x + 480, y - 470 + 360 * k, 1350, 300, tF, t93w, s_, size=110, title_font="head"))
    chalk(F.S6F_EDU, x - 1830, y + 200, 84, tF, lit_t=L(93) + 0.3, ghost=True, font="head", align="left")
    txt(F.UNIT, x - 1830, y + 300, 72, tF, rgb=FMUTE)
    add(Arrow((x - 1000, y + 560), (x - 1800, y + 560), E(93) - 0.45, dur=0.35, width=16, head=60, rgb=ACC))
    hold(L(93) + 0.05, E(93) - 0.15, x, y + 10, light=(x - 300, y))     # (arrives early: "which" lands after the whip)
    add(Veil(ctx.board, x - 1900, y - 860, x + 1900, y + 840, E(93) + 0.1, strength=0.30))
