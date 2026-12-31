"""Chapter IV · WHAT THE RBI DOES (lines 52-67; row 4, y = 9,000, running LEFT; stations 4A..4F at x = 27,000 ... 0).

4A (52-55) 2026 · THE SLIDE: the RBI's words (5 Jun 2026) typed on a RECREATION sheet on "Energy", marked on "sharply"; the
           2026 coin row (1 JAN · ₹89.98, FBIL) steps to ₹96.84 on "ninety-seven" under the exact LOW_2026_LABEL (never
           "record"); the broad dollar index dial: its needle barely moves (2 JAN 119.61 -> 20 MAY 119.16, FRED; −0.4%
           COMPUTED) on "stronger"; the oil drum glints on "oil" ($114.5, Indian crude basket, Apr 2026); 16.4 brass tokens
           fly out of the INDIA tray on "money" ($16.4 BN OUT, FPI net outflows FY2025-26, RBI).
4B (56-57) FOREIGN EXCHANGE RESERVES (chapter IV's revealing move): the camera ARRIVES PUSHED IN on a closed brass-bound
           strongbox; its lid swings open on "reserves" and the camera pulls back: 700.9 tokens in four compartments, lit on
           "dollars" (foreign currency assets $584.6 BN: dollars and other currencies), "gold" ($93.3 BN), SDR and IMF;
           RESERVES $700.9 BILLION · AS ON 18 DEC 2026 · RBI; P01 (the RBI, Mumbai, credited); a brass $ weight slides out to
           THE MARKET on "sells" and one comes back on "buys" (ILLUSTRATION · NO AMOUNTS).
4C (58-59) QUESTION B, ANSWERED: a NEW ledger "B" (1C's stay tied) untied and opened on "target"; in the munim's pencil: B ·
           can it hold the line? / 1 · no line: no level, no band / 2 · it damps fast swings; ringed; the RBI's words (5 Jun
           2026) typed on two RECREATION sheets: "We do not target any specific level or band ..." (marked on "target") and
           "... we will curb excessive volatility ..." (marked on "excessive"); the slip QUESTION B / ANSWER.
4D (60-62) RESERVES IN 2026 (I): one axis from $0 (RBI WSS, as-on dates), stacked bands (foreign currency assets, gold, SDR +
           IMF): 27 FEB $728.5 BN on "February", the bands draw to 26 JUN $666.9 BN on "June"; −$61.6 BN on "sixty-one" as
           61.6 tokens in two piles: GOLD −$29.1 BN (gold tokens) VALUED AT A LOWER PRICE, ≈ 47% OF THE FALL (COMPUTED) on
           "half" / "gold"; FOREIGN CURRENCY −$32.1 BN on "currency", PART OF IT USED TO STEADY THE RUPEE (no sale amount).
4E (63-65) 8 JUN 2026 · SWAP WINDOW: a two-leg arrow (now: the bank sells $ to the RBI at the FBIL reference rate; at maturity,
           3 to 5 years, it buys them back at the same rate; HISTORY: open to 16 Oct 2026, not a recommendation); 122.8 NRI
           tokens pour in on "brought" ($122.8 BN, net NRI deposits Jul-Sep 2026, RBI); the reserves chart continues on the
           same scale: 26 JUN $666.9 BN -> 4 SEP $785.7 BN (2026 HIGH) on "eighty-six" -> 18 DEC $700.9 BN.
4F (66-67) LEVEL AND SPEED (ILLUSTRATION): a chart recorder: a brass slider whose pen zigzags on a paper tape; WHERE IT SITS:
           MARKET FORCES on "level"; a brass damper engages on "slow" and the trace calms (HOW FAST IT MOVES: RBI SMOOTHING ·
           A BRAKE, NOT A WALL); a ₹ weight slides from PAYS to GAINS on "pays" / "gains"; NEXT: V; the arrow out LEFT.
Facts from ctx.F only (FILM, STAGE-2 and STAGE-3 BLOCKS); every figure lands at once on its word.
"""
import kit
from engine import Print

from items import (ACC, ACC_DK, ACC_LT, BRASS, FINK, FMUTE, GHOST, GOLD_BAR, INK, AnswerLedger, ArcArrow, Arrow, BrassTray,
                   CoinRow, CutTxt, DashBox, Dial, Ink, LitTxt, MoveWeight, OilDrum, QuoteSheet, RateRule, Recorder,
                   ReserveChart, Ring, Rule, Sheen, Slip, Strongbox, StrongLid, TokenFlight, TokenPile, Veil)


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
        """a figure that lands at once on its word (spin: question marks from then until the word)"""
        return add(ctx.Land(x, y, size, value, t, fmt=lambda v, s=s: s, align=align, rgb=rgb, spin_from=spin, **k))

    # ======================================================================== 4A · 2026 · THE SLIDE (52-55)
    x, y = ctx.st(4, 0)
    tA = L(52) - 0.8
    t52y, t52e, t52s = W(52, "twenty-six"), W(52, "Energy"), W(52, "sharply")
    t53w, t53n = W(53, "weakest"), W(53, "ninety-seven")
    t54s = W(54, "stronger")
    t55o, t55m = W(55, "oil"), W(55, "money")
    ink(F.S4A_HEAD, x - 1830, y - 690, 118, t52y, lit_t=t52y, align="left")
    txt(F.S4A_UNITS, x + 1830, y - 700, 72, tA, align="right")
    add(QuoteSheet(x - 1000, y - 330, 1660, 580, tA, F.S4A_Q, t52e - 0.1, type_dur=1.2,
                   header=F.S4A_Q_HEAD[0] + " · " + F.S4A_Q_HEAD[1], size=68, gap=1.45, hi=[(0, t52s), (1, t52s + 0.25)]))
    # oil (top right): the drum glints on "oil", $114.5 lands
    add(OilDrum(x + 120, y - 500, 115, tA, lit_t=t55o))
    fig(x + 290, y - 450, 120, F.INDIAN_BASKET_2026["Apr"], t55o, F.S4A_OIL[0], spin=tA)
    for k, s in enumerate(F.S4A_OIL[1:]):
        txt(s, x + 290, y - 380 + 72 * k, 72 if k == 0 else 66, tA, rgb=INK if k == 0 else FMUTE)
    # money leaving (right): 16.4 tokens fly out of the INDIA tray on "money", off the station
    add(DashBox(x + 1625, y - 110, 380, 150, tA))
    txt(F.S4A_INDIA, x + 1625, y + 0, 66, tA, align="center")
    add(TokenFlight((x + 1465, y - 170), (x + 2700, y - 420), F.S4A_FPI_N, tA, t55m - 0.1, s=34, g=6, n_per=8, dur=0.9,
                    stagger=0.45, arc=-120))
    fig(x + 1390, y - 105, 100, F.S4A_FPI_N, t55m, F.S4A_FPI, rgb=ACC, spin=tA, font="head", align="right")
    txt(F.S4A_FPI_SUB[0], x + 1390, y - 30, 72, tA, rgb=INK, align="right")
    txt(F.S4A_FPI_SUB[1], x + 1390, y + 45, 66, tA, align="right")
    # the 2026 row (bottom left): 1 JAN ₹89.98 from arrival, ₹96.84 on "ninety-seven" (LOW_2026_LABEL, never "record")
    D = 24.0
    X0, YR = x - 1780, y + 265
    add(RateRule(X0, y + 175, D, 100, tA, step=10, label_size=68, h=28))
    row = add(CoinRow(X0, YR, D, [(tA, F.S4A_R0[1]), (t53n, F.S4A_LOW_N)], tA, groove=False, wave=0.5))
    xr0 = row.x_of(F.S4A_R0[1])
    add(Rule((xr0, YR + 18), (xr0, y + 320), tA, dur=0.01, width=6, rgb=FMUTE))
    txt(F.S4A_R0[0], xr0 - 18, y + 360, 72, tA, align="right")
    fig(row.x_of(F.S4A_LOW_N) + 30, YR + 42, 110, F.S4A_LOW_N, t53n, F.LOW_2026_S, rgb=ACC, spin=tA)
    ink(F.S4A_LOW_T + ":", X0, y + 445, 72, t53w, lit_t=t53w, font="condb", align="left", rgb=INK)
    fig(X0, y + 525, 76, F.S4A_LOW_N, t53n, F.S4A_LOW_F, rgb=FINK, font="condb", spin=t53w)
    txt(F.S4A_ROW_SRC.split(" · " + F.UNIT_COIN)[0], X0, y + 605, 72, tA)
    # the broad dollar index (bottom right): the needle barely moves on "stronger"
    DX, DY = x + 1390, y + 420
    add(Dial(DX, DY, 230, tA, 100, 140, [(tA, F.S4A_DXY0[1]), (t54s, F.S4A_DXY1[1])], step=5, lab=4,
             ghost=[(F.S4A_DXY0[1], t54s)], move=0.6))
    txt(F.S4A_DXY[0], x + 1830, y + 135, 72, tA, rgb=INK, align="right")
    add(CutTxt(F.S4A_DXY0[0], DX, y + 735, 76, tA, t54s, rgb=FINK, font="condb", align="center", track=0.03))
    fig(DX, y + 735, 76, F.S4A_DXY1[1], t54s, F.S4A_DXY1[0], rgb=FINK, align="center", font="condb")
    lit(F.S4A_DXY_CH, X0, y + 685, 72, t54s + 0.3, t54s + 0.3, rgb=ACC, align="left")
    hold(L(52) + 0.35, E(55) + 0.1, x, y)

    # ======================================================================== 4B · FOREIGN EXCHANGE RESERVES (56-57)
    x, y = ctx.st(4, 1)
    tB = L(56) - 0.8
    t56r, t56d, t56c, t56g = W(56, "reserves"), W(56, "dollars"), W(56, "currencies"), W(56, "gold")
    t57s, t57m, t57b = W(57, "sells"), W(57, "floods"), W(57, "buys")
    t_open = t56r
    ink(F.S4B_HEAD, x - 1830, y - 690, 118, t_open + 0.4, lit_t=t_open + 0.4, align="left")
    # the strongbox: four compartments of tokens (ONE BRASS TOKEN = $1 BILLION, 3D's size), columns of 20
    TS, TG, NP = 34.0, 6.0, 20
    PT = TS + TG
    BXc, BYc, BW, BH = x - 924, y - 70, 1812, 972
    box = add(Strongbox(BXc, BYc, BW, BH, tB))
    In = box.inner()
    cx0, cy0 = In.left() + 30, In.top() + 30
    cols = [("fca", 30), ("gold", 5), ("sdr", 1), ("imf", 1)]
    xs, xk = {}, cx0
    for (key, nc) in cols:
        xs[key] = xk
        xk += nc * PT + 60
    divs = [xs[k] - 30 for k in ("gold", "sdr", "imf")]
    box.divs = divs
    segs = {"fca": BRASS, "gold": GOLD_BAR, "sdr": (214, 200, 170), "imf": (214, 200, 170)}
    for key, _nc in cols:
        add(TokenPile(xs[key], cy0, [(tB, F.S4B_N[key])], tB, s=TS, g=TG, n_per=NP, order="col", sfx=False,
                      segs=[(1e9, segs[key])]))
    add(StrongLid(box, tB, t_open, dur=0.7))
    # compartment labels, lit on their words (after the pull-back)
    ly = BYc + BH / 2 + 85
    ink(F.S4B_FCA[0], xs["fca"], ly, 76, t56d, lit_t=t56d, font="condb", align="left", rgb=INK)
    ink(F.S4B_FCA[1], xs["fca"], ly + 78, 72, t56c, lit_t=t56c, font="condb", align="left", rgb=FMUTE)
    fig(xs["fca"], ly + 175, 110, F.S4B_N["fca"], t56d, F.S4B_FCA[2], rgb=FINK)
    ink(F.S4B_GOLD[0], xs["gold"], ly, 76, t56g, lit_t=t56g, font="condb", align="left", rgb=INK)
    fig(xs["gold"], ly + 175, 110, F.S4B_N["gold"], t56g, F.S4B_GOLD[1], rgb=FINK)
    lit(F.S4B_SDR[0] + " " + F.S4B_SDR[1], x + 60, y - 330, 72, t56g + 0.3, t56g + 0.3, rgb=FMUTE)
    lit(F.S4B_IMF[0] + " " + F.S4B_IMF[1], x + 60, y - 255, 72, t56g + 0.3, t56g + 0.3, rgb=FMUTE)
    # the total (dated) and the RBI building
    fig(x + 60, y - 560, 150, F.RES_BN, t_open + 0.5, F.S4B_TOT[0], rgb=ACC)
    txt(F.S4B_TOT[1], x + 60, y - 480, 76, t_open + 0.5, rgb=INK)
    add(Print("P01", x + 1370, y - 170, 760, rot=0.8, t_in=tB, pin=False, sfx=False))
    for k, s in enumerate(F.S4B_PHOTO):
        txt(s, x + 1750, y + 190 + 72 * k, 66, tB, rgb=INK if k == 0 else FMUTE, align="right")
    # sells / buys: a brass $ weight slides out to THE MARKET on "sells", another comes back on "buys"
    MX, MY = x + 400, y + 570
    add(DashBox(MX, MY, 440, 200, tB))
    txt(F.S4B_MKT, MX, MY + 25, 66, tB, align="center", rgb=FMUTE)
    out_xy = (x - 570, y + 300)
    add(MoveWeight(48, tB, [(tB, *out_xy), (t57s, MX - 90, MY)], sym="$", slide=0.7))
    add(MoveWeight(48, t57m - 0.2, [(t57m - 0.2, MX + 90, MY), (t57b, out_xy[0] + 10, out_xy[1] + 40)], sym="$", slide=0.7))
    add(Arrow((x - 10, y + 330), (MX - 230, MY - 70), t57s, dur=0.4, width=10, head=46, rgb=ACC))
    add(Arrow((MX - 230, MY + 40), (x - 10, y + 400), t57b, dur=0.4, width=10, head=46, rgb=ACC, dash=(24, 16)))
    ink(F.S4B_SELL[0], x + 700, y + 480, 80, tB, lit_t=t57s, ghost=True, font="condb", align="left", rgb=ACC)
    lit(F.S4B_SELL[1], x + 700, y + 555, 72, tB, t57s)
    ink(F.S4B_BUY[0], x + 700, y + 640, 80, tB, lit_t=t57b, ghost=True, font="condb", align="left", rgb=ACC)
    lit(F.S4B_BUY[1], x + 700, y + 715, 72, tB, t57b)
    txt(F.S4B_ILL, x + 1750, y + 410, 66, tB, align="right")
    # the camera ARRIVES PUSHED IN on the closed lid, which swings open on "reserves"; it pulls back as the compartments light
    ctx.frame(L(56) + 0.55, BXc, BYc - 20, zoom=1.55, strength=0.18)
    ctx.frame(t_open + 0.05, BXc - 6, BYc - 18, zoom=1.58, strength=0.18)
    hold(t_open + 1.0, E(57) - 0.2, x, y)

    # ======================================================================== 4C · QUESTION B, ANSWERED (58-59)
    x, y = ctx.st(4, 2)
    tC = L(58) - 0.8
    t58j, t58s, t58t, t58b = W(58, "June"), W(58, "said"), W(58, "target"), W(58, "band")
    t59a, t59e = W(59, "aim"), W(59, "excessive")
    t_openB = t58t + 0.2
    ink(F.S4C_HEAD, x - 1830, y - 690, 118, tC, align="left")
    LX, LY = x - 1380, y - 250
    add(AnswerLedger(LX, LY, 900, 620, tC, "B", lit_t=tC, open_t=t_openB))
    for k, s in enumerate(F.S4C_PAGE):
        t_k = t_openB + 0.55 + 0.45 * k
        ink(s, LX - 335, LY - 175 + 110 * k, 72, t_k, lit_t=t_k, font="hand", align="left", worn=False, track=0.0,
            rgb=ACC if k == 2 else FINK)
    add(Ring(LX, LY, 520, t_openB + 1.0, width=10, ry=375))
    slip(x - 1830, y + 430, 1560, 330, tC, t_openB + 0.8, F.S4C_SLIP[0], [F.S4C_SLIP[1], F.S4C_SLIP[2]], size=96,
         sub_size=80, sub_fonts=["condb", "condb"], sub_rgbs=[INK, ACC_DK])
    add(QuoteSheet(x + 950, y - 320, 1760, 720, tC, F.S4C_Q1, t58s - 0.15, type_dur=1.3,
                   header=F.S4C_Q_HEAD[0] + " · " + F.S4C_Q_HEAD[1], size=70, gap=1.45, hi=[(0, t58t), (1, t58b - 0.1)]))
    add(QuoteSheet(x + 950, y + 420, 1760, 620, tC, F.S4C_Q2, t59a - 0.1, type_dur=0.9,
                   header=F.S4C_Q2_HEAD[0] + " · " + F.S4C_Q2_HEAD[1], size=70, gap=1.45, hi=[(0, t59e)]))
    hold(L(58) + 0.35, E(59) - 0.2, x, y)

    # ======================================================================== 4D · RESERVES IN 2026 (I): FEB TO JUN (60-62)
    x, y = ctx.st(4, 3)
    tD = L(60) - 0.8
    t60f, t60j, t60s = W(60, "February"), W(60, "June"), W(60, "sixty-one")
    t61h, t61g = W(61, "half"), W(61, "gold")
    t62c, t62u = W(62, "currency"), W(62, "used")
    RK = 0.75                                                 # world px per $1 bn (4D and 4E: one scale, from $0)
    ink(F.S4D_HEAD, x - 1830, y - 690, 118, t60f, lit_t=t60f, align="left")
    txt(F.S4_RES_AXIS, x + 1830, y - 700, 72, tD, align="right")
    AX, Y0 = x - 1560, y + 380

    def axis(AX, Y0, t_in, x_end):
        add(Rule((AX, Y0), (AX, Y0 - 800 * RK - 20), t_in, dur=0.01, width=6, rgb=FMUTE))
        add(Rule((AX, Y0), (x_end, Y0), t_in, dur=0.01, width=6, rgb=FMUTE))
        for v in (200, 400, 600, 800):
            add(Rule((AX, Y0 - v * RK), (x_end, Y0 - v * RK), t_in, dur=0.01, width=4, rgb=GHOST, dash=(18, 14)))
        for v in (0, 200, 400, 600, 800):
            txt(f"${v}", AX - 30, Y0 - v * RK + 25, 66, t_in, align="right")

    P1 = [F.S4_RES[0], F.S4_RES[1]]
    PX1 = [x - 1250, x - 170]
    axis(AX, Y0, tD, x - 60)
    add(ReserveChart([(px, p["fca"], p["gold"], p["other"]) for px, p in zip(PX1, P1)], Y0, RK,
                     [(t60f, 0), (t60j - 0.35, 1)], tD, dur=0.7))
    for k, (px, p) in enumerate(zip(PX1, P1)):
        txt(p["lab"], px, Y0 + 80, 72, tD, align="center", rgb=INK)
        fig(px, Y0 - p["tot"] * RK - 45, 76, p["tot"], (t60f, t60j)[k], f"${p['tot']:.1f} BN", align="center",
            font="condb", spin=tD)
    for k, (s, rgb) in enumerate(zip(F.S4_RES_KEY, (BRASS, GOLD_BAR, (236, 228, 206)))):
        add(Rule((AX + 10, Y0 + 165 + 72 * k - 20), (AX + 70, Y0 + 165 + 72 * k - 20), tD, dur=0.01, width=36, rgb=rgb))
        txt(s, AX + 100, Y0 + 165 + 72 * k, 66, tD, rgb=INK if k == 0 else FMUTE)
    txt(F.S4_RES_JOIN, x - 900, Y0 + 309, 66, tD)
    # the fall, as tokens (right): gold (a lower price) and foreign currency
    RX = x + 60
    fig(RX, y - 500, 140, F.total_fall_feb_jun_mn / 1000, t60s, F.S4D_FALL, rgb=ACC, spin=tD)
    txt(F.S4D_FALL_SUB, RX, y - 425, 66, tD)
    txt(F.UNIT_TOKEN, x + 1830, y - 630, 66, tD, align="right")
    g_pile = add(TokenPile(RX, y - 330, [(t60s, F.S4D_FALL_N[1])], tD, s=TS, g=TG, n_per=10, order="row", wave=0.5,
                           segs=[(1e9, GOLD_BAR)]))
    gl, gt, gr, gb = g_pile.span()
    add(Sheen(gl - 10, gt - 10, gr + 10, gb + 10, t61g, dur=0.8))
    add(Ring((gl + gr) / 2, (gt + gb) / 2, 270, t61g + 0.2, width=8, ry=110))
    gname, gfig = F.S4D_GOLD[0].split(": ")
    ink(gname + ":", RX + 470, y - 285, 80, tD, lit_t=t61g, ghost=True, font="condb", align="left", rgb=INK)
    fig(RX + 765, y - 285, 80, F.S4D_FALL_N[1], t61g, gfig, rgb=INK, font="condb", spin=tD)
    lit(F.S4D_GOLD[1], RX + 470, y - 210, 72, t61g, t61g)
    ink(F.S4D_GOLD[2], RX + 470, y - 135, 72, t61h, lit_t=t61h, font="condb", align="left", rgb=ACC)
    f_pile = add(TokenPile(RX, y - 40, [(t60s, F.S4D_FALL_N[0])], tD, s=TS, g=TG, n_per=10, order="row", wave=0.5))
    fl, ft, fr, fb = f_pile.span()
    add(Sheen(fl - 10, ft - 10, fr + 10, fb + 10, t62c, dur=0.8))
    fname, ffig = F.S4D_FCA[0].split(": ")
    ink(fname + ":", RX + 470, y + 15, 76, tD, lit_t=t62c, ghost=True, font="condb", align="left", rgb=INK)
    fig(RX + 1345, y + 15, 76, F.S4D_FALL_N[0], t62c, ffig, rgb=INK, font="condb", spin=tD)
    lit(F.S4D_OTHER, RX + 470, y + 90, 66, t60s + 0.4, t60s + 0.4, rgb=FMUTE)
    lit(F.S4D_FCA[1], RX, y + 250, 72, t62u, t62u, rgb=ACC)
    lit(F.S4D_FCA[2], RX, y + 325, 72, t62u, t62u, rgb=FMUTE)
    lit(F.S4D_FCA[3], RX, y + 400, 72, t62u, t62u, rgb=FMUTE)
    hold(L(60) + 0.35, E(62) - 0.2, x, y)

    # ======================================================================== 4E · 8 JUN 2026 · SWAP WINDOW; THE HIGH (63-65)
    x, y = ctx.st(4, 4)
    tE = L(63) - 0.8
    t63e, t63s, t63t = W(63, "eighth"), W(63, "swap"), W(63, "three")
    t64b, t64t = W(64, "brought"), W(64, "twenty-two")
    t65f, t65e, t65d = W(65, "fourth"), W(65, "eighty-six"), W(65, "dollars")
    ink(F.S4E_HEAD, x - 1830, y - 690, 118, t63e, lit_t=t63e, align="left")
    txt(F.UNIT_TOKEN, x + 1830, y - 700, 72, tE, align="right")
    # the two legs: now (solid), at maturity (dashed, the same rate)
    BKX, RBX, SY = x - 1830, x - 520, y - 230
    slip(BKX, SY, 460, 200, tE, t63s, "A BANK", [], size=84)
    slip(RBX, SY, 460, 200, tE, t63s, "THE RBI", [], size=84)
    add(ArcArrow((BKX + 480, SY - 60), (RBX - 20, SY - 60), t63s, bend=-230, dur=0.5, width=12, head=56))
    add(ArcArrow((RBX - 20, SY + 60), (BKX + 480, SY + 60), t63t, bend=-230, dur=0.5, width=12, head=56, dash=(30, 20)))
    MXa = (BKX + 480 + RBX - 20) / 2
    add(MoveWeight(44, tE, [(tE, BKX + 360, SY), (t63s, RBX + 90, SY - 10)], sym="$", slide=0.6))
    ink(F.S4E_LEG1[0] + ": " + F.S4E_LEG1[1], MXa, SY - 330, 72, tE, lit_t=t63s, ghost=True, font="condb", align="center",
        rgb=INK)
    lit(F.S4E_LEG1[2], MXa, SY - 255, 66, tE, t63s, align="center", rgb=FMUTE)
    ink(F.S4E_LEG2[0], MXa, SY + 290, 72, t63t, lit_t=t63t, font="condb", align="center", rgb=INK)
    lit(F.S4E_LEG2[1] + " " + F.S4E_LEG2[2], MXa, SY + 365, 66, tE, t63t, align="center", rgb=FMUTE)
    txt(F.S4E_WHO[0] + " · " + F.S4E_WHO[1], x - 1830, y + 230, 66, tE)
    txt(F.S4E_WHO[2], x - 1830, y + 300, 66, tE, rgb=ACC_DK)
    txt(F.S4E_WHO[3], x - 680, y + 300, 66, tE)
    # net NRI deposits: 122.8 tokens pour in on "brought"
    NX, NY = x - 1830, y + 380
    add(DashBox(NX + 505, NY + 98, 1070, 256, tE))                # where the NRI tokens land (an empty place until "brought")
    add(TokenFlight((x - 3500, NY - 400), (NX + 10, NY), F.S4E_NRI_N, t64b - 0.4, t64b - 0.2, s=TS, g=TG, n_per=25,
                    dur=0.8, stagger=1.1, arc=-120))
    fig(NX + 1060, NY + 150, 130, F.S4E_NRI_N, t64t, F.S4E_NRI, rgb=ACC, spin=tE)
    txt(F.S4E_NRI_SUB[0], NX + 1060, NY + 235, 66, tE, rgb=INK)
    txt(F.S4E_NRI_SUB[1], NX + 1060, NY + 305, 66, tE)
    # the reserves, continued on the same scale: 26 Jun -> 4 Sep (the 2026 high) -> 18 Dec
    AX2, Y02 = x + 470, y + 300
    axis(AX2, Y02, tE, x + 1830)
    P2 = [F.S4_RES[1], F.S4_RES[2], F.S4_RES[3]]
    PX2 = [x + 720, x + 1160, x + 1700]
    add(ReserveChart([(px, p["fca"], p["gold"], p["other"]) for px, p in zip(PX2, P2)], Y02, RK,
                     [(tE, 0), (t65f, 1), (t65e + 0.1, 2)], tE, dur=0.6))
    t2 = [tE, t65e, t65e + 0.6]
    for k, (px, p) in enumerate(zip(PX2, P2)):
        txt(p["lab"], px, Y02 + 80, 72, tE, align="center" if k < 2 else "right", rgb=INK)
        fig(px if k < 2 else x + 1830, Y02 - p["tot"] * RK - 45, 76, p["tot"], t2[k], f"${p['tot']:.1f} BN",
            align="center" if k < 2 else "right", font="condb", spin=tE if k else None,
            rgb=ACC if k == 1 else FINK)
    lit(F.S4E_HIGH, PX2[1], Y02 - P2[1]["tot"] * RK - 140, 66, t65e + 0.2, t65e + 0.2, align="center", rgb=ACC)
    txt(F.S4E_RES2, x + 1830, y - 610, 66, tE, rgb=FMUTE, align="right")
    txt(F.S4E_2013[0], x + 470, y + 500, 66, tE)
    txt(F.S4E_2013[1], x + 470, y + 570, 66, tE)
    txt(F.S4_RES_JOIN, x + 470, y + 660, 66, tE)
    hold(L(63) + 0.35, E(65) + 0.15, x, y)

    # ======================================================================== 4F · LEVEL AND SPEED; NEXT: V (66-67)
    x, y = ctx.st(4, 5)
    tF = L(66) - 0.8
    t66m, t66l, t66s, t66p = W(66, "market"), W(66, "level"), W(66, "slow"), W(66, "speed")
    t67p, t67g = W(67, "pays"), W(67, "gains")
    ink(F.S4F_HEAD, x - 1830, y - 690, 118, tF, align="left")
    txt(F.S4F_NOTE, x + 1830, y - 700, 72, tF, align="right")
    rec = add(Recorder(x - 560, x + 940, y - 420, tF, t66s, tape_h=720, speed=280.0, level_t=t66l, amp=260.0))
    ink(F.S4F_LEVEL[0], x + 1830, y - 580, 80, tF, lit_t=t66l, ghost=True, font="condb", align="right", rgb=INK)
    ink(F.S4F_LEVEL[1], x + 1830, y - 500, 96, tF, lit_t=t66l, ghost=True, font="condb", align="right", rgb=ACC)
    ink(F.S4F_SPEED[0], x - 1830, y - 200, 80, tF, lit_t=t66s, ghost=True, font="condb", align="left", rgb=INK)
    ink(F.S4F_SPEED[1], x - 1830, y - 110, 96, tF, lit_t=t66s, ghost=True, font="condb", align="left", rgb=ACC)
    ink(F.S4F_BRAKE, x - 1830, y + 20, 84, tF, lit_t=t66p, ghost=True, font="condb", align="left", rgb=FINK)
    # someone pays, someone gains: a ₹ weight moves from one tray to the other
    PXa, PXb, PY = x + 1000, x + 1560, y + 420
    add(BrassTray(PXa - 190, PY - 130, 380, 260, tF))
    add(BrassTray(PXb - 190, PY - 130, 380, 260, tF))
    add(MoveWeight(70, tF, [(tF, PXa, PY), (t67p, PXb, PY)], sym="₹", slide=0.8))
    ink("PAYS", PXa, PY + 220, 84, tF, lit_t=t67p, ghost=True, font="condb", align="center", rgb=INK)
    ink("GAINS", PXb, PY + 220, 84, tF, lit_t=t67g, ghost=True, font="condb", align="center", rgb=ACC)
    ink(F.S4F_NEXT, x - 1830, y + 645, 100, tF, lit_t=t67p + 0.2, align="left", font="head", rgb=INK)
    add(Arrow((x - 1320, y + 705), (x - 1820, y + 705), E(67) - 0.05, dur=0.4, width=14, head=64, rgb=ACC))
    hold(L(66) + 0.45, E(67) - 0.15, x, y)
    add(Veil(ctx.board, x - 2000, y - 900, x + 2000, y + 840, E(67) + 0.1, strength=0.30))
