"""Chapter II · TWO WEEKS OF DOLLARS (lines 25-37; row 2, y = 3,000, running LEFT; stations 2A..2F at x = 27,000 ... 0).

2A (25-26) 1990 · GULF WAR: the Economic Survey's words typed on a RECREATION sheet (the Gulf War and oil prices), a steel
           oil drum glints on "oil"; foreign currency assets in Aug 1990 drop onto the cotton as 3.1 brass tokens on "three"
           ($3.1 BILLION, RBI; ONE BRASS TOKEN = $1 BILLION); DRAINING on "drain".
2B (27-28) MAY 1991: a crate of generic gold glints on "gold" and slides off the gaddi on "abroad" (20 TONNES · LEASED TO SBI
           · FOR SALE ABROAD, no buyer named; Economic Survey 1991-92); P02 gold bars (illustrative, credited); the Survey's
           "a default ... had become a serious possibility" typed on a RECREATION sheet, marked on "serious".
2C (29-30) 1 & 3 JULY 1991: 1F's ladder continues on its scale (1990 ₹17.50 pale); the 1991 row (28 Jun ₹21.13, New York)
           steps on "first" (1 Jul ₹23.09) and on "third" (3 Jul ₹26.28), each date flag landing with its step; ≈ 18% on
           "eighteen" (RBI chronology / Economic Survey; New York 28 Jun to 8 Jul = 18.3%, COMPUTED); the RBI's reason typed
           on a RECREATION sheet ("in line with the inflation differential ...") on "reason", marked on "inflation";
           FORCE 1 · PRICES · SEE III.
2D (31-32) 12 JUL 1991 (chapter II's revealing move): the camera ARRIVES PUSHED IN on 1990's 3.1 tokens; on "seventy-five"
           they drain to 0.975 of ONE token ($975 MILLION, RBI; dashed outlines where the rest stood; −69% COMPUTED); the
           camera pulls back as 584.6 tokens pour in beside it ($584.6 BILLION · 18 DEC 2026 · SAME MEASURE · RBI): ≈ 600×
           COMPUTED; 47 TONNES · SHIPPED BY THE RBI: the second crate rides a dashed route TO LONDON on "England" (ROUTE:
           ILLUSTRATION, NOT A MAP; the voice names the Bank of England).
2E (33-34) 24 JUL 1991: the budget speech's words typed on a RECREATION sheet ("the government told Parliament"; no speaker
           named), "a mere fortnight" marked; 1B's two week slips light on "fortnight" (≈ 2 WEEKS); two dashed crate spots
           (MAY · 20 T leased for sale / JULY · 47 T pledged); ≈ $600 MILLION on "six"; the pledged crate slides BACK into
           its spot on "back" (PLEDGED 47 T · BROUGHT BACK · BY FEB 1992); the 20 T spot stays empty.
2F (35-37) MARCH 1992 · LERMS: ten cream dockets split on "sixty": 6 slide apart with a peacock band (60% · AT MARKET RATES),
           4 with a brass band (40% · AT THE OFFICIAL RATE); 1 MAR 1993 · ONE RATE: 1F's snapped thread lies loose by a cut
           brass weight (NO PEG · NO BAND); the row (New York: 26 Feb ₹30.27) fills on "first" and steps to ₹33.50 on "one";
           UNIFIED · MARKET-DETERMINED · RBI and MAR 1993 TO AUG 1995: ≈ ₹31.37 · RBI on "market"; a dashed climbing arrow
           and "?" on "climbing"; NEXT: III · THE THREE FORCES; the peacock arrow out LEFT; the station sinks back.
Facts from ctx.F only (the FILM BLOCK and the STAGE-2 BLOCK); every figure lands at once on its word.
"""
import kit
from engine import Print

from items import (ACC, ACC_DK, FINK, FMUTE, INK, MUTE, Arrow, CoinRow, CrateBack, DashBox, Dockets, GoldCrate, Ink,
                   LitTxt, LooseThread, OilDrum, Ping, QuoteSheet, RateRule, Ring, Rule, Slip, TokenPile, Veil, WeekSlips,
                   Weight)


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    Z = 0.9105                                               # the station zoom (a 3660 x 1580 box in the safe area)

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

    # ======================================================================== 2A · 1990 · GULF WAR (lines 25-26)
    x, y = ctx.st(2, 0)
    tA = L(25) - 0.8
    t25y, t25g, t25o, t25s = W(25, "ninety"), W(25, "Gulf"), W(25, "oil"), W(25, "sharply")
    t26t, t26d = W(26, "three"), W(26, "drain")
    ink(F.S2A_HEAD, x - 1830, y - 690, 118, tA, lit_t=t25y, align="left")
    txt(F.UNIT_TOKEN, x + 1830, y - 700, 76, tA, rgb=FMUTE, align="right")
    add(QuoteSheet(x - 890, y + 20, 1880, 1080, tA, F.S2A_Q, t25y - 0.1, type_dur=1.3, header=F.S2_ES_HEAD[0],
                   sub=F.S2_ES_HEAD[1], size=78, gap=1.6, hi=[(2, t25o - 0.1), (3, t25o + 0.15)]))
    # the oil drum (glints on "oil") and the oil-price note (UP SHARPLY on "sharply")
    add(OilDrum(x + 450, y - 400, 200, tA, lit_t=t25o))
    ink(F.S2A_OIL[0], x + 740, y - 420, 100, tA, lit_t=t25o, ghost=True, align="left", font="condb", rgb=INK)
    ink(F.S2A_OIL[1], x + 740, y - 310, 100, tA, lit_t=t25s, ghost=True, align="left", font="condb", rgb=ACC)
    add(Arrow((x + 1560, y - 290), (x + 1560, y - 520), t25s, dur=0.4, width=14, head=60, rgb=ACC))
    # foreign currency assets, Aug 1990: 3.1 tokens drop in on "three"; DRAINING on "drain"
    TS = 230.0
    ink(F.S2A_FCA_SUB[0], x + 250, y - 110, 80, tA, lit_t=t26t, ghost=True, align="left", font="condb", rgb=INK)
    add(TokenPile(x + 250, y - 60, [(t26t, F.S2A_FCA_N)], tA, s=TS, g=30, n_per=4, wave=0.45))
    add(ctx.Land(x + 250, y + 400, 180, F.S2A_FCA_N, t26t, fmt=lambda v: F.S2A_FCA, align="left", rgb=FINK, spin_from=tA))
    txt(F.S2A_FCA_SUB[1], x + 250, y + 490, 76, t26t, rgb=FMUTE)
    ink(F.S2A_DRAIN, x + 1150, y + 40, 96, tA, lit_t=t26d, ghost=True, align="left", font="condb", rgb=ACC)
    add(Arrow((x + 1150, y + 110), (x + 1800, y + 110), t26d, dur=0.4, width=14, head=60, rgb=ACC))
    hold(L(25) + 0.35, E(26) - 0.2, x, y)

    # ======================================================================== 2B · MAY 1991 · 20 TONNES; A DEFAULT (lines 27-28)
    x, y = ctx.st(2, 1)
    tB = L(27) - 0.8
    t27m, t27l, t27t, t27g, t27s, t27a = W(27, "May"), W(27, "leased"), W(27, "twenty"), W(27, "gold"), W(27, "State"), W(27, "abroad")
    t28e, t28d, t28s = W(28, "Economic"), W(28, "default"), W(28, "serious")
    ink(F.S2B_HEAD, x - 1830, y - 690, 118, tB, lit_t=t27m, align="left")
    CX_, CY_, CW_, CH_ = x - 1460, y - 330, 740, 440
    add(GoldCrate(CX_, CY_, CW_, CH_, tB, lit_t=t27g, leave_t=t27a, leave=(-2500.0, 0.0), t_out=t27a + 0.55))
    add(DashBox(CX_, CY_, CW_, CH_, t27a + 0.5))
    ink(F.S2B_GONE, CX_, CY_ + 25, 80, tB, lit_t=t27a + 0.8, ghost=False, align="center", font="condb", rgb=FMUTE)
    add(ctx.Land(x - 1010, y - 430, 170, 20, t27t, fmt=lambda v: F.S2B_T, align="left", rgb=FINK, spin_from=tB))
    ink(F.S2B_HOW[0], x - 1010, y - 330, 88, tB, lit_t=t27l, ghost=True, align="left", font="condb", rgb=INK)
    ink(F.S2B_HOW[1], x - 1010, y - 235, 88, tB, lit_t=t27s, ghost=True, align="left", font="condb", rgb=INK)
    txt(F.S2B_HOW[2], x - 1830, y - 25, 72, tB)
    txt(F.SRC_ES9192, x - 1830, y + 50, 72, tB)
    add(Print("P02", x - 1450, y + 435, 760, rot=-1.0, t_in=tB, pin=False, sfx=False))
    for k, s in enumerate(F.S2B_PHOTO):
        txt(s, x - 1000, y + 330 + 78 * k, 72, tB, rgb=FMUTE if k else INK)
    add(QuoteSheet(x + 990, y + 0, 1680, 1040, tB, F.S2B_Q, t28e - 0.1, type_dur=1.6, header=F.S2_ES_HEAD[0],
                   sub=F.S2_ES_HEAD[1], size=80, gap=1.6, hi=[(1, t28d), (2, t28s - 0.05)]))
    hold(L(27) + 0.35, E(28) - 0.3, x, y)

    # ======================================================================== 2C · 1 & 3 JULY 1991 (lines 29-30)
    x, y = ctx.st(2, 2)
    tC = L(29) - 0.8
    t29f, t29t, t29e = W(29, "first"), W(29, "third"), W(29, "eighteen")
    t30r, t30i = W(30, "reason"), W(30, "inflation")
    ink(F.S2C_HEAD, x - 1830, y - 690, 118, tC, lit_t=t29f - 0.1, align="left")
    txt(F.UNIT_COIN, x + 1830, y - 700, 76, tC, rgb=FMUTE, align="right")
    DF = 150.0 * 0.65                                         # 1F's coin scale (ONE COIN = ₹1)
    X0 = x - 1750
    add(RateRule(X0, y - 570, DF, 30, tC, step=5, label_size=68, h=34))
    add(CoinRow(X0, y - 460, DF, [(tC, F.RATE_WB[1990])], tC, groove=False, sfx=False, rgb=(222, 200, 150)))
    txt(F.S2C_ROW[1], X0 + F.RATE_WB[1990] * DF + 50, y - 435, 72, tC, rgb=FMUTE)
    steps = F.S2C_STEPS                                       # (date, rate): 28 Jun, 1 Jul, 3 Jul, 8 Jul (New York)
    times = [tC, t29f, t29t]
    YR = y - 280
    add(CoinRow(X0, YR, DF, [(times[0], steps[0][1]), (times[1], steps[1][1]), (times[2], steps[2][1])], tC,
                groove=False, wave=0.32))
    for k in range(3):
        xr = X0 + steps[k][1] * DF
        yb = y - 150 + 82 * k
        add(Rule((xr, YR + 55), (xr, yb - 8), times[k], dur=0.15 if k else 0.01, width=6, rgb=FMUTE if k == 0 else ACC))
        add(ctx.Land(xr - 18, yb, 76, steps[k][1], times[k], fmt=lambda v, s=F.S2C_LAB[k]: s, align="right",
                     rgb=FMUTE if k == 0 else INK, font="condb", sfx=False))
    txt(F.S2C_ROW[0], X0, y + 100, 72, tC, rgb=FMUTE)
    add(ctx.Land(x + 1830, y - 120, 230, 18, t29e, fmt=lambda v: F.S2C_CUT, align="right", rgb=ACC, spin_from=tC))
    lit("OFF THE RUPEE'S", x + 1830, y - 20, 76, tC, t29e, align="right")
    lit("DOLLAR VALUE", x + 1830, y + 62, 76, tC, t29e, align="right")
    txt("RBI CHRONOLOGY", x + 1830, y + 142, 72, t29e, align="right")
    add(QuoteSheet(x - 830, y + 480, 2000, 600, tC, F.S2C_Q[:2], t30r - 0.1, type_dur=1.3, header=F.S2C_Q_HEAD[0],
                   size=76, hi=[(0, t30i - 0.05)]))
    txt(F.S2C_NY.split(" = ")[0], x + 1830, y + 270, 72, t29e + 0.4, align="right")
    txt("= " + F.S2C_NY.split(" = ")[1], x + 1830, y + 345, 72, t29e + 0.4, align="right")
    slip(x + 330, y + 580, 1500, 230, tC, t30i, F.S2C_FORCE.split(" · ")[0] + " · " + F.S2C_FORCE.split(" · ")[1],
         [F.S2C_FORCE.split(" · ")[2]], size=100, sub_size=80, title_rgb=ACC_DK, sub_fonts=["condb"], sub_rgbs=[INK])
    ctx.frame(L(29) + 0.02, x, y, zoom=Z, strength=0.22)
    ctx.frame(E(30) - 0.2, x - 8, y + 4, zoom=Z + 0.012, strength=0.22)

    # ======================================================================== 2D · 12 JUL 1991: THE LOW, AND 600 × (lines 31-32)
    x, y = ctx.st(2, 3)
    tD = L(31) - 0.8
    t31d, t31s = W(31, "twelfth"), W(31, "seventy-five")
    t32s, t32f, t32g, t32e = W(32, "shipped"), W(32, "forty-seven"), W(32, "gold"), W(32, "England")
    t_pour = t31s + 0.45
    ink(F.S2D_HEAD, x - 1830, y - 690, 118, tD, lit_t=t31d, align="left")
    txt(F.UNIT_TOKEN, x + 1830, y - 700, 76, tD, rgb=FMUTE, align="right")
    TS, TG = 38.0, 6.0                                        # ONE BRASS TOKEN = $1 BILLION at this size, both sides
    # 1991 (left): 3.1 tokens (Aug 1990) drain to 0.975 of one token on "seventy-five" (the camera is pushed in: small
    # labels sized for that view fade before the hold; the hold's own labels come in once they are gone)
    X1, Y1 = x - 1700, y - 150
    add(TokenPile(X1, Y1, [(tD, F.S2D_TOK[0]), (t31s, F.S2D_TOK[1])], tD, s=TS, g=TG, n_per=4, wave=0.35,
                  out=(0.0, -260.0), out_dur=0.7, ghost_lost=True))
    add(Ring(X1 + TS / 2, Y1 + TS / 2, 36, t31s + 0.3, width=5))
    txt(F.S2D_975_SUB[1], X1, Y1 - 24, 26, tD, rgb=FMUTE, t_out=t_pour)
    add(ctx.Land(X1, Y1 + 108, 50, 975, t31s, fmt=lambda v: F.S2D_975, align="left", rgb=FINK, spin_from=tD, t_out=t_pour))
    txt(F.S2D_PUSH[0], X1, Y1 + 150, 24, tD, rgb=INK, t_out=t_pour)
    txt(F.S2D_PUSH[1], X1, Y1 + 186, 24, t31s + 0.3, rgb=FMUTE, t_out=t_pour)
    th = t_pour + 0.62
    txt(F.S2D_975_SUB[1], X1, Y1 - 50, 72, th, rgb=FMUTE)
    add(ctx.Land(X1, Y1 + 175, 110, 975, th, fmt=lambda v: F.S2D_975, align="left", rgb=FINK, sfx=False))
    txt("FOREIGN CURRENCY", X1, Y1 + 260, 72, th, rgb=INK)
    txt("ASSETS · RBI", X1, Y1 + 335, 72, th, rgb=INK)
    txt(F.S2D_975_SUB[2], X1, Y1 + 415, 72, th, rgb=FMUTE)
    # 18 Dec 2026 (middle): 584.6 tokens pour in beside it as the camera pulls back
    X2, Y2 = x - 700, y - 300
    grid = add(TokenPile(X2, Y2, [(t_pour, F.S2D_TOK[2])], t_pour - 0.2, s=TS, g=TG, n_per=32, wave=1.0))
    add(ctx.Land(X2, Y2 - 150, 130, F.FCA_BN, t_pour, fmt=lambda v: F.S2D_NOW, align="left", rgb=FINK))
    txt(F.S2D_NOW_SUB, X2, Y2 - 70, 72, t_pour)
    gl, gt, gr, gb = grid.span()
    add(ctx.Land(X2, gb + 180, 150, 600, t_pour + 1.0, fmt=lambda v: F.S2D_X, align="left", rgb=ACC))
    txt(F.COMPUTED, X2 + 590, gb + 180, 72, t_pour + 1.0)
    # 47 tonnes (right): the second crate rides a dashed route off to the right on "England"
    GX, GY = x + 1350, y - 330
    add(GoldCrate(GX, GY, 520, 320, t_pour - 0.2, lit_t=t32g, leave_t=t32e - 0.3, leave=(1500.0, 0.0), t_out=t32e + 0.3))
    add(Rule((GX + 280, GY), (x + 1830, GY), t32s, dur=0.5, width=10, rgb=ACC, dash=(30, 22)))
    add(Arrow((x + 1720, GY), (x + 1835, GY), t32s + 0.4, dur=0.2, width=10, head=56, rgb=ACC))
    ink(F.S2D_ROUTE[0], x + 1830, y - 560, 90, t_pour - 0.2, lit_t=t32e, ghost=True, align="right", font="condb", rgb=ACC)
    add(ctx.Land(x + 760, y + 20, 150, 47, t32f, fmt=lambda v: F.S2D_T, align="left", rgb=FINK, spin_from=t_pour - 0.2))
    ink(F.S2D_HOW[0], x + 760, y + 115, 80, t_pour - 0.2, lit_t=t32s, ghost=True, align="left", font="condb", rgb=INK)
    txt(F.S2D_HOW[1].split(" · ")[0], x + 760, y + 195, 72, t32f)
    txt(F.S2D_HOW[1].split(" · ")[1], x + 760, y + 270, 72, t32f)
    txt(F.S2D_ROUTE[1], x + 1830, y + 400, 72, t32s, align="right")
    txt(F.S2D_ROUTE[2], x + 1830, y + 475, 72, t32s, align="right")
    # the camera ARRIVES PUSHED IN on the 1991 tokens, then pulls back to the whole station as the 2026 tokens pour in
    ZP = 4.5
    ctx.frame(L(31) - 0.25, X1 + 700, Y1 + 60, zoom=1.5, strength=0.20)        # the whip lands wide, then pushes in
    ctx.frame(L(31) + 0.35, X1 + 300, Y1 + 76, zoom=ZP, strength=0.18)
    ctx.frame(t31s + 0.35, X1 + 302, Y1 + 77, zoom=ZP + 0.06, strength=0.18)
    ctx.frame(t_pour + 1.05, x, y, zoom=Z, strength=0.22)
    ctx.frame(E(32) - 0.2, x - 8, y + 4, zoom=Z + 0.010, strength=0.22)

    # ======================================================================== 2E · 24 JUL 1991: A MERE FORTNIGHT (lines 33-34)
    x, y = ctx.st(2, 4)
    tE = L(33) - 0.8
    t33d, t33t, t33m, t33f = W(33, "twenty-fourth"), W(33, "told"), W(33, "mere"), W(33, "fortnight")
    t34s, t34b = W(34, "six"), W(34, "back")
    ink(F.S2E_HEAD, x - 1830, y - 690, 118, tE, lit_t=t33d, align="left")
    add(QuoteSheet(x - 880, y - 80, 1900, 1000, tE, F.S2E_Q, t33t - 0.1, type_dur=1.7, header=F.S2E_Q_HEAD[0],
                   sub=F.S2E_Q_HEAD[1], size=80, gap=1.5, hi=[(3, t33m - 0.05)]))
    add(WeekSlips(x - 1830, y + 500, F.COVER_1991_WEEKS, tE, lit=[(t33f, 0, 2)], s=96, g=14, cols=11))
    add(ctx.Land(x - 1570, y + 592, 150, 2, t33f, fmt=lambda v: F.S2E_WEEKS, align="left", rgb=ACC, spin_from=tE))
    txt(F.S2E_WEEKS_SUB, x - 1830, y + 700, 72, tE)
    # the gold: two spots; ≈ $600 million on "six"; the pledged crate comes back on "back"
    S1X, S2X, SY = x + 640, x + 1380, y - 330
    add(DashBox(S1X, SY, 560, 330, tE))
    add(DashBox(S2X, SY, 560, 330, tE))
    for (sx, s, sub) in ((S1X, F.S2E_SPOTS[0], F.S2E_SPOT_SUB[0]), (S2X, F.S2E_SPOTS[1], F.S2E_SPOT_SUB[1])):
        txt(s, sx - 280, SY + 260, 80, tE, rgb=INK)
        txt(sub, sx - 280, SY + 340, 72, tE)
    add(CrateBack(S2X, SY, 540, 310, tE, back_t=t34b - 0.45, back=(1700.0, 0.0), slide=0.9))
    add(ctx.Land(x + 250, y + 260, 160, 600, t34s, fmt=lambda v: F.S2E_600, align="left", rgb=FINK, spin_from=tE))
    txt(F.S2E_600_SUB[0], x + 250, y + 350, 72, t34s)
    txt(F.S2E_600_SUB[1], x + 250, y + 425, 72, t34s)
    ink(F.S2E_BACK[0], x + 250, y + 580, 84, tE, lit_t=t34b + 0.35, align="left", font="condb", rgb=ACC)
    txt(F.S2E_BACK[1], x + 250, y + 660, 72, t34b + 0.35)
    add(Ring(S2X, SY, 330, t34b + 0.45, width=10, ry=200))
    hold(L(33) + 0.35, E(34) - 0.2, x, y)

    # ======================================================================== 2F · LERMS; ONE RATE, SET BY THE MARKET (lines 35-37)
    x, y = ctx.st(2, 5)
    tF = L(35) - 0.8
    t35m, t35s = W(35, "March"), W(35, "sixty")
    t36f, t36o, t36m = W(36, "first"), W(36, "one"), W(36, "market")
    t37c = W(37, "climbing")
    # top left: LERMS, ten dockets split 6 / 4 on "sixty"
    ink(F.S2F_HEAD, x - 1830, y - 690, 118, tF, lit_t=t35m, align="left")
    dk = add(Dockets(x - 1830, y - 470, F.S2F_N, F.S2F_K, tF, t35s, s=128, g=18, shift=150))
    add(ctx.Land(x - 1830, y - 235, 120, 60, t35s, fmt=lambda v: F.S2F_MKT, align="left", rgb=ACC, spin_from=tF))
    lit(F.S2F_MKT_SUB, x - 1830, y - 160, 76, tF, t35s)
    xo = dk.x_of(F.S2F_K)
    add(ctx.Land(xo, y - 235, 120, 40, t35s, fmt=lambda v: F.S2F_OFF[0], align="left", rgb=FINK, spin_from=tF))
    lit(F.S2F_OFF[1], xo, y - 160, 76, tF, t35s)
    txt(F.S2F_UNIT.split(" · ")[0], x - 1830, y - 80, 72, tF)
    txt(" · ".join(F.S2F_UNIT.split(" · ")[1:]), x - 1830, y - 5, 72, tF)
    # top right: one rate from 1 Mar 1993
    ink(F.S2F_HEAD2, x + 100, y - 690, 110, tF, lit_t=t36f, ghost=True, align="left")
    ink(F.S2F_UNIFIED[0], x + 100, y - 540, 110, tF, lit_t=t36m, ghost=True, align="left", rgb=ACC)
    ink(F.S2F_UNIFIED[1], x + 100, y - 450, 80, tF, lit_t=t36m, ghost=True, align="left", font="condb", rgb=INK)
    txt(F.S2F_FLAT, x + 100, y - 350, 74, t36m + 0.4)
    ink(F.S2F_PEG, x + 100, y - 250, 84, tF, lit_t=t36o, ghost=True, align="left", font="condb", rgb=ACC)
    # bottom: the cut weight, 1F's snapped thread lying loose, the market rate row on its rule
    D3 = 60.0
    X3, Y3 = x - 1250, y + 250
    add(Weight(x - 1700, Y3, 105, tF))
    add(LooseThread((x - 1600, Y3 - 25), (X3 - 30, Y3 - 5), tF, sag=90, width=13))
    add(RateRule(X3, y + 120, D3, 35, tF, step=5, label_size=68, h=32))
    add(CoinRow(X3, Y3, D3, [(t36f, F.S2F_R0[1]), (t36o, F.S2F_R1[1])], t36f - 0.3, groove=False, wave=0.45))
    xr0 = X3 + F.S2F_R0[1] * D3
    add(Rule((xr0, Y3 + 40), (xr0, y + 350), t36f + 0.3, dur=0.15, width=6, rgb=FMUTE))
    add(ctx.Land(xr0 - 18, y + 400, 76, F.S2F_R0[1], t36f + 0.3, fmt=lambda v: F.S2F_R0[0], align="right", rgb=FMUTE,
                 font="condb", sfx=False))
    add(ctx.Land(X3 + F.S2F_R1[1] * D3 + 50, Y3 + 28, 84, F.S2F_R1[1], t36o, fmt=lambda v: F.S2F_R1[0], align="left",
                 rgb=INK, font="condb"))
    txt(F.S2F_R_SRC, X3, y + 495, 72, tF)
    # line 37: the line keeps climbing?  NEXT and the arrow out LEFT
    add(Arrow((X3 + F.S2F_R1[1] * D3 + 120, Y3 - 80), (x + 1420, y - 60), t37c - 0.35, dur=0.6, width=12, head=56,
              rgb=ACC, dash=(26, 20)))
    ink("?", x + 1500, y + 40, 200, tF, lit_t=t37c, rgb=ACC, font="fig", align="left", track=0.0)
    ink(F.S2F_NEXT, x - 1830, y + 645, 100, tF, lit_t=t37c - 0.5, align="left", font="head", rgb=INK)
    add(Arrow((x - 1320, y + 705), (x - 1820, y + 705), E(37) - 0.05, dur=0.4, width=14, head=64, rgb=ACC))
    hold(L(35) + 0.35, E(37) - 0.15, x, y)
    add(Veil(ctx.board, x - 2000, y - 900, x + 2000, y + 840, E(37) + 0.1, strength=0.30))
