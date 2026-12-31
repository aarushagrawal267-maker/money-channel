"""Chapter VI · WHAT YOU CAN TAKE (lines 81-95; row 6, y = 15,000, running LEFT; stations 6A..6F at x = 27,000 ... 0).

6A (81-82) WHEN IT FALLS FAST: the two fast slides of the film on ONE coin size (D = 32, ₹0-₹100): 2013 (3C's row: 22 MAY
           ₹55.52 on "taper", ₹68.36 · 28 AUG 2013 on "tantrum", 98 DAYS, RBI reference rate) and 2026 (4A's row: 1 JAN
           ₹89.98 on "twenty", ₹96.84 on "twenty-six" under the exact LOW_2026_LABEL, FBIL); the RBI's own words typed on a
           RECREATION sheet on "says" (4 Dec 2026, para 17: "Exchange rate adjustments can be absorbers or amplifiers of
           macroeconomic shocks, depending on the scale of movement…"), marked on "absorbers" / "amplifiers"; P01 beside it.
6B (83-85) HABITS, NOT PREDICTIONS (on "four"); FOR EDUCATION ONLY · NOT FINANCIAL ADVICE · NOT A FORECAST printed on the
           cotton on "forecasts"; the rail of the four habits (6B-6E) laid out, habit 1 lit on "One" (BUDGET THE ₹ COST / PLUS
           A BUFFER); PAID IN DOLLARS: DEGREE · TRIP · LOAN ABROAD on their words; a generic suitcase, a $ weight on "dollars",
           a ₹ weight on "rupees", a tufted cushion slides in on "cushion" (BUFFER); line 85: the same $50,000 (ILLUSTRATION)
           in 2013: tag 1 (22 MAY 2013 · ₹55.52 · RBI) ≈ ₹27.8 LAKH on "twenty-seven", tag 2 (28 AUG 2013 · ₹68.36 · RBI)
           ≈ ₹34.2 LAKH on "thirty-four", the gap + ≈ ₹6.4 LAKH IN 98 DAYS (COMPUTED) on "ninety-eight".
6C (86-87) AFTER THE LOW: habit 2 lit on "Two"; one row on the ₹0-₹100 rule fills to 96.84 coins on "ninety-seven" (₹96.84 ·
           20 MAY 2026 and the exact LOW_2026_LABEL) and steps back to 92.91 on "ninety-two" (₹92.91 · 23 DEC 2026, the dated
           label replaced at once; LATEST_LABEL); the removed coins stay as ghosts. Both FBIL; never "record".
6D (88-90) THE DRIVERS, DATED: habit 3 lit on "Three"; five objects on one row: INFLATION · NOV 2026 (two dials 0-10 %: INDIA
           6.17% on "six" (CPI · MoSPI, PROVISIONAL), US ≈ 3.7% on "three" (BLS CPI-U via FRED, COMPUTED)), OIL (the drum glints
           on "oil", $93.3 A BARREL · INDIAN CRUDE BASKET · NOV 2026 AVERAGE, PPAC via RBI 4 Dec 2026), RATES · AS OF DEC 2026
           (US FED 4.00–4.25% on "quarter", RBI REPO 6.00% on "six"). Labels light on "inflation" / "oil" / "interest".
6E (91)    SPEED, NOT LEVEL: habit 4 lit on "Four"; 4F's chart recorder again: the damper engages on "smooths" and the trace
           calms; ledger B (4C) seen again, open, its pencil answer ringed on "says" (ITS OWN WORDS, IN IV · RBI · 5 JUN 2026).
6F (92-95) THE THREE LEDGERS, OPEN: three tied ledgers A, B, C (1C's) ping on their questions and are untied and opened on their
           answers ("Mostly", "slows", "Not"), each answer in pencil (re-worded); 1C's own ledgers open at the same moments
           (seen in the finale's whole room); line 95: WHERE THE RATE GOES NEXT: / NOT SHOWN HERE on "None" and a stamp FOR
           EDUCATION ONLY / NO ADVICE · NO FORECAST on "advice"; the peacock arrow out LEFT; Veil. The turn onto U6 is the
           finale's (line 95's 3.0 s gap).
Facts from ctx.F only (the FILM and STAGE-2/3/4 BLOCKS); every figure lands at once on its word ("?" until then).
"""
import kit
from engine import Print

from items import (ACC, ACC_DK, FINK, FMUTE, INK, AnswerLedger, Arrow, CoinRow, Cushion, CutNum, CutTxt, DashBox, Dial, HabitRail, Ink,
                   InkStamp, LitTxt, OilDrum, Ping, QuoteSheet, RateRule, Recorder, Ring, Rule, Slip, Suitcase, Tag, Veil,
                   Weight)


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    Z = 0.9105

    def hold(t_a, t_b, x, y, z=Z, dz=0.012, light=None, strength=0.22, radius=None):
        """two keys (a slow drift in) that hold a station from t_a to t_b (even rows drift LEFT)"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light, radius=radius)
        if t_b - t_a > 0.15:
            ctx.frame(t_b, x - 8, y + 4, zoom=z + dz, strength=strength, light=light, radius=radius)

    def slip(x, y, w, h, t_in, lit_t, title, subs=(), **k):
        return add(Slip(x, y, w, h, t_in, lit_t, title, subs, **k))

    def ink(text, x, y, size, t_in, lit_t=None, **k):
        return add(Ink(text, x, y, size, t_in, lit_t=lit_t, **k))

    def txt(text, x, y, size, t_in, rgb=FMUTE, font="condb", align="left", **k):
        return add(kit.Txt(text, x, y, size, t_in, rgb=rgb, font=font, align=align, track=k.pop("track", 0.03), **k))

    def lit(text, x, y, size, t_in, lit_t, rgb=INK, align="left", font="condb", **k):
        return add(LitTxt(text, x, y, size, t_in, lit_t, font=font, align=align, rgb=rgb, **k))

    def fig(x, y, size, value, t, s, rgb=FINK, align="left", spin=None, **k):
        return add(ctx.Land(x, y, size, value, t, fmt=lambda v, s=s: s, align=align, rgb=rgb, spin_from=spin, **k))

    res = doc.res()
    tw = lambda s, size, font="condb", tr=0.03: kit.text_width(res, s, size, font, tr)    # noqa: E731
    HAB = F.S6_HABITS
    t_one, t_two, t_three, t_four = W(84, "One"), W(86, "Two"), W(88, "Three"), W(91, "Four")
    HAB_LIT = [t_one, t_two, t_three, t_four]

    def rail(x, y, t_in, cur):
        """the four habits at the foot of the station (6B-6E): the earlier ones lit from arrival, the current on its word"""
        lt = [HAB_LIT[k] if k <= cur else None for k in range(4)]
        lt = [t_in if (v is not None and k < cur) else v for k, v in enumerate(lt)]
        return add(HabitRail(x - 1830, y + 625, 3660, 190, t_in, HAB, lt, cur, gap=30, size=70, sub_size=66))

    # ======================================================================== 6A · WHEN IT FALLS FAST (81-82)
    x, y = ctx.st(6, 0)
    tA = L(81) - 0.75
    t81f = W(81, "fast")
    t81p, t81t = W(81, "taper"), W(81, "tantrum")
    t81w, t81s, t81q = W(81, "twenty"), W(81, "twenty-six"), W(81, "quickly")
    t82s, t82a, t82m = W(82, "says"), W(82, "absorbers"), W(82, "amplifiers")
    ink(F.S6A_HEAD, x - 1830, y - 690, 118, tA, align="left")
    txt(F.S6A_UNIT, x + 1830, y - 700, 72, tA, align="right")
    D = 32.0                                                   # ONE COIN = ₹1, one size for both rows
    X0 = x - 1500
    add(RateRule(X0, y - 545, D, 100, tA, step=10, label_size=66, h=28))
    # 2013 (the taper tantrum; 3C's row, RBI reference rate)
    R13 = F.S6A_R13
    Y1 = y - 430
    ink("2013", x - 1830, Y1 + 32, 96, tA, lit_t=t81p, ghost=True, font="head", align="left", rgb=FINK)
    r13 = add(CoinRow(X0, Y1, D, [(t81p, R13["r0"][1]), (t81t, R13["r1"][1])], t81p - 0.3, groove=False, wave=0.45))
    xa = r13.x_of(R13["r0"][1])
    add(Rule((xa, Y1 + 22), (xa, Y1 + 62), t81p + 0.3, dur=0.15, width=6, rgb=FMUTE))
    fig(xa - 18, Y1 + 100, 72, R13["r0"][1], t81p + 0.3, R13["r0"][0] + " · " + F.SRC_RBI_REF, rgb=INK, align="right",
        font="condb", sfx=False)
    xe = r13.x_of(R13["r1"][1])
    fig(xe + 50, Y1 + 36, 100, R13["r1"][1], t81t, R13["r1"][0], rgb=FINK, spin=tA)
    txt(R13["r1_sub"], xe + 50, Y1 + 110, 72, t81t)
    fig(x + 1830, Y1 + 36, 100, 98, t81t + 0.25, R13["days"], rgb=ACC, align="right", spin=tA)
    # 2026 (4A's row, FBIL; the exact LOW_2026_LABEL)
    R26 = F.S6A_R26
    Y2 = y - 175
    ink("2026", x - 1830, Y2 + 32, 96, tA, lit_t=t81w, ghost=True, font="head", align="left", rgb=FINK)
    r26 = add(CoinRow(X0, Y2, D, [(t81w, R26["r0"][1]), (t81s, R26["r1"][1])], t81w - 0.3, groove=False, wave=0.45))
    xb = r26.x_of(R26["r0"][1])
    add(Rule((xb, Y2 + 22), (xb, Y2 + 62), t81w + 0.3, dur=0.15, width=6, rgb=FMUTE))
    fig(xb - 18, Y2 + 100, 72, R26["r0"][1], t81w + 0.3, R26["r0"][0] + " · " + F.SRC_FBIL, rgb=INK, align="right",
        font="condb", sfx=False)
    fig(x + 1830, Y2 - 52, 100, R26["r1"][1], t81s, R26["r1"][0], rgb=ACC, align="right", spin=tA)
    ink(R26["low_t"] + ":", X0, Y2 + 190, 72, tA, lit_t=t81s, ghost=True, font="condb", align="left", rgb=INK)
    fig(X0 + tw(R26["low_t"] + ":", 72) + 40, Y2 + 190, 76, R26["r1"][1], t81s, R26["low_f"], rgb=FINK, font="condb", spin=tA)
    # the RBI's own words (RECREATION), and its building (P01)
    add(QuoteSheet(x - 880, y + 440, 1900, 680, tA, F.S6A_Q, t82s - 0.1, type_dur=1.3,
                   header=F.S6A_Q_HEAD[0] + " · " + F.S6A_Q_HEAD[1], size=72, gap=1.30,
                   hi=[(0, t82a - 0.05), (1, t82m - 0.05)]))
    add(Print("P01", x + 560, y + 440, 760, rot=-0.8, t_in=tA, pin=False, sfx=False))
    txt(F.S4B_PHOTO[0], x + 1000, y + 320, 72, tA, rgb=INK)
    txt(F.S4B_PHOTO[1].split(" · ")[0], x + 1000, y + 395, 66, tA)
    txt(F.S4B_PHOTO[1].split(" · ")[1] + " · " + F.S4B_PHOTO[2], x + 1000, y + 465, 66, tA)
    hold(L(81) + 0.4, L(82) + 0.2, x, y)
    ctx.frame(E(82) - 0.2, x - 14, y + 26, zoom=Z + 0.016, strength=0.22, light=(x - 600, y + 420))

    # ======================================================================== 6B · HABITS, NOT PREDICTIONS; HABIT 1 (83-85)
    x, y = ctx.st(6, 1)
    tB = L(83) - 0.8
    t83f, t83n = W(83, "four"), W(83, "forecasts")
    t84d, t84g, t84t, t84l = W(84, "dollars"), W(84, "degree"), W(84, "trip"), W(84, "loan")
    t84p, t84r, t84c = W(84, "plan"), W(84, "rupees"), W(84, "cushion")
    t85p, t85f = W(85, "taper"), W(85, "fifty")
    t85a, t85b, t85n = W(85, "twenty-seven"), W(85, "thirty-four"), W(85, "ninety-eight")
    ink(F.S6B_HEAD, x - 1830, y - 690, 118, tB, lit_t=t83f, ghost=True, align="left")
    ink(F.NOT_ADVICE, x - 1830, y - 595, 72, tB, lit_t=t83n, ghost=True, font="condb", align="left", rgb=ACC_DK, worn=False)
    rail(x, y, tB, 0)
    # line 84: paid in dollars (degree, trip, loan abroad), planned in rupees, with a cushion
    PY = y - 480
    ink(F.S6B_PAID[0], x - 1830, PY, 84, tB, lit_t=t84d, ghost=True, font="condb", align="left", rgb=INK)
    px_ = x - 1830 + tw(F.S6B_PAID[0], 84) + 50
    for s, t_ in zip(F.S6B_PAID[1:], (t84g, t84t, t84l)):
        ink(s, px_, PY, 84, tB, lit_t=t_, ghost=True, font="condb", align="left", rgb=ACC)
        px_ += tw(s, 84) + 70
    SX, SY, SWc, SHc = x - 1080, y + 130, 1440, 680
    add(Suitcase(SX, SY, SWc, SHc, tB))
    # the $ and ₹ weights (right, top): laid out from arrival, lit on their words; the arrow on "plan"
    WX0, WX1, WY = x - 120, x + 520, y - 300
    add(Weight(WX0, WY, 110, tB, sym="$", lit_t=t84d))
    add(Weight(WX1, WY, 110, tB, sym="₹", lit_t=t84r))
    add(Arrow((WX0 + 150, WY), (WX1 - 150, WY), t84p, dur=0.6, width=12, head=56, rgb=ACC))
    # line 85: the same $50,000 in the taper tantrum (two price tags), the gap the buffer must cover
    for (hx, rot, rows, t_tag, lt) in ((SX - 370, 3.0, F.S6B_T1, t85p, t85a), (SX + 350, -3.0, F.S6B_T2, t85b - 0.25, t85b)):
        add(Tag(hx, SY - SHc / 2 - 100, 660, 400, t_tag, [(rows[0], 92, "fig", INK), (rows[1], 70, "condb", (104, 94, 86)),
                                                     (rows[2], 70, "condb", INK)], lit_t=lt, rot=rot, drop_len=110,
                rows_lit=[lt, None, None]))
    slip(x + 720, y - 300, 1110, 290, tB, t85f, "ONE SUM, TWO DATES",
         [F.S6B_USD[0].split(" · ")[0] + " · " + F.ILLUSTRATION, F.COMPUTED + " AT RBI RATES"],
         size=72, sub_size=76, sub_fonts=["condb", "condb"], sub_rgbs=[INK, ACC_DK])
    CX_, CY_ = x + 420, y + 200
    add(DashBox(CX_, CY_, 780, 490, tB))
    add(Cushion(CX_, CY_, 760, 470, tB, t84c - 0.1, off=(620.0, 0.0), slide=0.6))
    ink(F.S6B_BUF, CX_, CY_ + 330, 80, tB, lit_t=t84c, ghost=True, font="condb", align="center", rgb=ACC)
    fig(x + 1830, CY_ - 40, 110, F.S6B_GAP_N, t85n, F.S6B_GAP[0], rgb=ACC, align="right", spin=t85f)
    lit(F.S6B_GAP[1], x + 1830, CY_ + 45, 72, t85n, t85n, rgb=FMUTE, align="right")
    hold(L(83) + 0.35, E(85) - 0.2, x, y)

    # ======================================================================== 6C · AFTER THE LOW (86-87)
    x, y = ctx.st(6, 2)
    tC = L(86) - 0.8
    t86l = W(86, "low")
    t87w, t87n = W(87, "weakest"), W(87, "ninety-seven")
    t87d, t87t = W(87, "twenty-third"), W(87, "ninety-two")
    ink(F.S6C_HEAD, x - 1830, y - 690, 118, tC, align="left")
    txt(F.S6C_ROW_SRC, x + 1830, y - 700, 72, tC, align="right")
    rail(x, y, tC, 1)
    D = 28.0
    X0, YR = x - 1780, y - 260
    add(RateRule(X0, y - 390, D, 100, tC, step=10, label_size=68, h=30))
    row = add(CoinRow(X0, YR, D, [(tC, F.S4A_R0[1]), (t87n, F.RECORD_2026["rate"]), (t87t, F.LATEST["rate"])], tC,
                      groove=False, wave=0.5))
    x_low, x_now = row.x_of(F.RECORD_2026["rate"]), row.x_of(F.LATEST["rate"])
    xj = row.x_of(F.S4A_R0[1])                                 # 1 JAN 2026 · ₹89.98 (4A's start, FBIL) from arrival
    add(Rule((xj, YR + 18), (xj, YR + 70), tC, dur=0.01, width=6, rgb=FMUTE))
    txt(F.S4A_R0[0] + " · FBIL", xj - 18, YR + 108, 72, tC, align="right")
    add(DashBox((x_low + x_now) / 2, YR, x_low - x_now + 24, D + 30, t87t + 0.1, rgb=(0, 108, 118), width=6, dash=(14, 10)))
    # at the row's end: ₹96.84 · 20 MAY 2026 until "ninety-two", then ₹92.91 · 23 DEC 2026 (replaced at once)
    add(CutNum(x_low + 50, YR + 44, 120, F.RECORD_2026["rate"], t87n, dur=0.01, start=F.RECORD_2026["rate"], font="fig",
               fmt=lambda v: F.LOW_2026_S, align="left", rgb=FINK, spin_from=tC, t_cut=t87t))
    add(CutTxt("20 MAY 2026 · FBIL", x_low + 50, YR + 130, 72, t87n, t87t, rgb=FMUTE, font="condb", align="left", track=0.03))
    fig(x_low + 50, YR + 44, 120, F.LATEST["rate"], t87t, F.S6C_NOW[0], rgb=ACC)
    fig(x_low + 50, YR + 130, 72, F.LATEST["rate"], t87t, "23 DEC 2026 · FBIL", rgb=FMUTE, font="condb")
    # under the row: the exact two labels (the low from "weakest", the latest on "ninety-two")
    ink(F.S6C_LOW[0], X0, y - 20, 80, tC, lit_t=t87w, ghost=True, font="condb", align="left", rgb=INK)
    fig(X0, y + 75, 84, F.RECORD_2026["rate"], t87n, F.S6C_LOW[1], rgb=FINK, font="condb", spin=tC)
    ink("THE LATEST RATE IN THIS FILM:", X0, y + 215, 80, tC, lit_t=t87d, ghost=True, font="condb", align="left", rgb=INK)
    fig(X0, y + 310, 84, F.LATEST["rate"], t87t, F.LATEST_LABEL, rgb=ACC_DK, font="condb", spin=tC)
    lit("THE SAME ROW · " + F.S6C_BACK, x + 1830, y + 420, 72, t87t + 0.3, t87t + 0.3, rgb=FMUTE, align="right")
    hold(L(86) + 0.35, E(87) - 0.2, x, y)

    # ======================================================================== 6D · THE DRIVERS, DATED (88-90)
    x, y = ctx.st(6, 3)
    tD = L(88) - 0.8
    t88i, t88o, t88r = W(88, "inflation"), W(88, "oil"), W(88, "interest")
    t89s, t89t = W(89, "six", nth=1), W(89, "three")
    t90q, t90s = W(90, "quarter"), W(90, "six", nth=1)
    ink(F.S6D_HEAD, x - 1830, y - 690, 118, tD, lit_t=t_three, align="left")
    txt(F.S6D_SCALE, x + 1830, y - 700, 72, tD, align="right")
    rail(x, y, tD, 2)
    DY, DR = y - 300, 200
    pct = lambda v: f"{v:g}%"                                  # noqa: E731
    GX = (x - 1520, x - 860, x, x + 860, x + 1520)
    # the group headers
    ink(F.S6D_INFL[0], (GX[0] + GX[1]) / 2, y - 560, 80, tD, lit_t=t88i, ghost=True, font="condb", align="center", rgb=INK)
    ink("OIL · NOV 2026 AVERAGE", GX[2], y - 560, 80, tD, lit_t=t88o, ghost=True, font="condb", align="center", rgb=INK)
    ink("RATES · " + F.S6D_ASOF, (GX[3] + GX[4]) / 2, y - 560, 80, tD, lit_t=t88r, ghost=True, font="condb", align="center",
        rgb=INK)
    dials = ((GX[0], F.S6D_IN, F.CPI_INDIA_NOV_2026, t89s, t88i, (F.S6D_IN[2].split(" · ")[0] + " · MoSPI", "PROVISIONAL"), ()),
             (GX[1], F.S6D_US, F.us_cpi_nov_2026 * 100, t89t, t88i, (F.SRC_USCPI, F.COMPUTED), ()),
             (GX[3], F.S6D_FED, 4.25, t90q, t88r, ("TARGET RANGE", "FROM 10 DEC 2026"), [(4.0, t90q + 0.2)]),
             (GX[4], F.S6D_REPO, 6.0, t90s, t88r, ("FROM 4 DEC 2026", "RBI"), ()))
    for (DX, data, val, t_fig, t_name, srcs, ghost) in dials:
        add(Dial(DX, DY, DR, tD, 0, 10, [(tD, 0.0), (t_fig, val)], step=1, lab=5, fmt=pct, move=0.35, label_size=66,
                 ghost=ghost))
        ink(data[0], DX, y + 0, 88, tD, lit_t=t_name, ghost=True, font="condb", align="center", rgb=INK)
        fig(DX, y + 135, 110, val, t_fig, data[1], rgb=ACC, align="center", spin=tD)
        for k, s in enumerate(srcs):
            lit(s, DX, y + 215 + 70 * k, 66, t_fig, t_fig, rgb=FMUTE, align="center")
    lit(F.S6D_INFL[1], (GX[0] + GX[1]) / 2, y + 365, 66, t88i, t88i, rgb=FMUTE, align="center")
    add(OilDrum(GX[2], DY, 170, tD, lit_t=t88o))
    ink(F.S6D_OIL[0], GX[2], y + 0, 88, tD, lit_t=t88o, ghost=True, font="condb", align="center", rgb=INK)
    fig(GX[2], y + 135, 110, F.INDIAN_BASKET_2026["Nov"], t88o, F.S6D_OIL[1], rgb=ACC, align="center", spin=tD)
    for k, s in enumerate(("A BARREL", "INDIAN CRUDE BASKET", "PPAC VIA RBI", "4 DEC 2026")):
        lit(s, GX[2], y + 215 + 70 * k, 66, t88o, t88o, rgb=FMUTE if k else INK, align="center")
    hold(L(88) + 0.35, E(90) - 0.2, x, y)

    # ======================================================================== 6E · SPEED, NOT LEVEL (91)
    x, y = ctx.st(6, 4)
    tE = L(91) - 0.8
    t91s, t91p, t91l, t91y = W(91, "smooths"), W(91, "speed"), W(91, "level"), W(91, "says")
    ink(F.S6E_HEAD, x - 1830, y - 690, 118, tE, lit_t=t_four, align="left")
    txt(F.S6E_REC[3], x + 1830, y - 700, 72, tE, align="right")
    rail(x, y, tE, 3)
    add(Recorder(x - 1280, x + 120, y - 470, tE - 1.2, t91s, tape_h=620, speed=280.0, level_t=t91l, amp=240.0))
    ink(F.S6E_REC[1], x - 1830, y + 260, 84, tE, lit_t=t91s, ghost=True, font="condb", align="left", rgb=ACC)
    ink(F.S6E_REC[2], x - 1830, y + 355, 80, tE, lit_t=t91p, ghost=True, font="condb", align="left", rgb=FINK)
    ink(F.S6E_REC[0], x - 1830, y + 445, 76, tE, lit_t=t91l, ghost=True, font="condb", align="left", rgb=INK)
    # ledger B (4C) seen again: open from arrival, its pencil answer; ringed on "says"
    LX, LY, LW, LH = x + 640, y - 260, 760, 540
    add(AnswerLedger(LX, LY, LW, LH, tE, "B", lit_t=tE, open_t=tE - 1.0, sfx=False))
    for k, s in enumerate(F.S6E_PAGE):
        ink(s, LX - 300, LY - 150 + 100 * k, 70, tE, font="hand", align="left", worn=False, track=0.0,
            rgb=ACC if k == 2 else FINK)
    add(Ring(LX - 300 + tw(F.S6E_PAGE[1], 70, "hand", 0.0) / 2, LY - 150 + 100 - 24, tw(F.S6E_PAGE[1], 70, "hand", 0.0) / 2 + 70,
             t91y - 0.05, width=9, ry=70))
    slip(LX - LW / 2, y + 270, 1560, 300, tE, t91y, F.S6E_SEE[0], [F.SRC_GOV0626, F.SRC_GOV_DOC], size=84, sub_size=72,
         sub_fonts=["condb", "condb"], sub_rgbs=[INK, INK])
    hold(L(91) + 0.35, E(91) - 0.2, x, y)

    # ======================================================================== 6F · THE THREE LEDGERS, OPEN (92-95)
    x, y = ctx.st(6, 5)
    tF = L(92) - 0.8
    q_t = (W(92, "falling"), W(93, "stop"), W(94, "bad"))
    open_t = (W(92, "Mostly"), W(93, "slows"), W(94, "Not"))
    page_t = ((open_t[0] + 0.45, W(92, "prices"), W(92, "oil")),
              (open_t[1] + 0.40, open_t[1] + 0.40, W(93, "design")),
              (open_t[2] + 0.40, W(94, "itself"), W(94, "Speed")))
    page_t = tuple((a_, max(b_, a_ + 0.15), max(c_, b_ + 0.15)) for a_, b_, c_ in page_t)
    ink(F.S6F_HEAD, x - 1830, y - 690, 118, tF, align="left")
    LWf, LHf = 700, 460
    POS = ((x - 1480, y - 330), (x + 480, y - 330), (x - 1480, y + 230))     # A, B top; C below A; line 95 bottom right
    for k in range(3):
        lx, ly = POS[k]
        add(AnswerLedger(lx, ly, LWf, LHf, tF, "ABC"[k], lit_t=tF, open_t=open_t[k], rot=(-0.8, 0.6, -0.5)[k]))
        add(Ping(lx + LWf * 0.28, ly + LHf * 0.31, q_t[k], r=160))
        for j, (s_, tk) in enumerate(zip(F.S6F_PAGES[k], page_t[k])):
            ink(s_, lx - LWf / 2 + 50, ly - 120 + 105 * j, 72, tk, lit_t=tk, font="hand", align="left", worn=False, track=0.0,
                rgb=ACC if j == 1 else FINK)
        lit(F.S6F_SEE[k], lx + LWf, ly + 25, 72, open_t[k] + 0.45, open_t[k] + 0.45, rgb=(236, 226, 206), align="center")
        if k < len(ctx.loops):                                # 1C's own ledgers open at the same moment (the finale shows them)
            ctx.loops[k].open_t = open_t[k]
    t95n, t95x, t95a = W(95, "None"), W(95, "next"), W(95, "advice")
    ink(F.S6F_NEXT[0], x + 130, y + 150, 90, tF, lit_t=t95n, ghost=True, font="condb", align="left", rgb=INK)
    ink(F.S6F_NEXT[1], x + 130, y + 260, 110, tF, lit_t=t95x, ghost=True, font="head", align="left", rgb=ACC)
    add(InkStamp(x + 980, y + 470, list(F.S6F_STAMP), 92, t95a - 0.05, rot=-4))
    add(Arrow((x - 1320, y + 640), (x - 1820, y + 640), E(95) - 0.05, dur=0.4, width=14, head=64, rgb=ACC))
    hold(L(92) + 0.35, E(94) - 0.1, x, y)
    ctx.frame(E(95) - 0.15, x - 20, y + 18, zoom=Z + 0.018, strength=0.22, light=(x + 400, y + 300))
    add(Veil(ctx.board, x - 2000, y - 900, x + 2000, y + 840, E(95) + 0.1, strength=0.30))
    ctx.s6 = dict(open_t=open_t, q_t=q_t, t_one=t_one, t_two=t_two, t_three=t_three, t_four=t_four)
