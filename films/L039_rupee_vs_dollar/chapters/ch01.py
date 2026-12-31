"""Chapter I · THE FIXED YEARS (lines 1-24; row 1, running RIGHT; stations 1A..1F at x = 0 ... 27,000, y = 0).

1A (1-6)   THE HOOK at true scale (frame 0): the question; one brass rule, two coin rows on it: 3.32 coins (1947-48, RBI)
           and 92.91 coins (23 Dec 2026, FBIL) = 28 x as long; how to read the rate (a bigger number = a weaker rupee).
1B (7-10)  THE TWIST on one measure (import cover): July 1991, about ₹26, about 2 weeks (2 week slips) and gold leaving
           in a crate; late 2026, about ₹93, around 10 months (43.3 week slips); reserves $700.9 billion (18 Dec 2026).
1C (11-13) three OPEN QUESTIONS: three maroon ledgers tied with cotton string, tags A B C (stages 2-4 untie a NEW one).
1D (14-17) THE FIXED YEARS: the rate (a coin row) tied by a cotton thread to a £ weight (pegged to sterling); 19 Sep 1949:
           the row steps 3.32 -> 4.76 coins; ≈ ₹4.76 for ≈ 16.7 years.
1E (18-20) MON 6 JUN 1966: the row steps 4.76 -> 7.50 (+57.5% rupees per dollar); the brass bar of what ₹100 fetched
           shortens $21.00 -> $13.33 (−36.5%, the RBI's measure): one event, two measures.
1F (21-24) from 25 Sep 1975 a basket of currencies (the thread now tied to a cane basket); the drift in four rows (World
           Bank calendar averages 1975, 1980, 1985, 1990 = ₹17.50); the thread pulls taut ("the pressure builds") and
           SNAPS on "broke"; NEXT: II · 1991; the arrow out RIGHT.
Facts from ctx.F only; every figure lands at once on its word (a lit slip, a lit ink label or ctx.Land).
"""
import kit

from items import (ACC, ACC_DK, FINK, FMUTE, INK, MUTE, Arrow, Basket, BrassBar, Bracket, CoinRow, GoldCrate, Ink,
                   Ledger, LitTxt, Ping, RateRule, Ring, Rule, Slip, Thread, Veil, WeekSlips, Weight)


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    Z = 0.9105                                               # the station zoom (a 3660 x 1580 box in the safe area)

    def hold(t_a, t_b, x, y, z=Z, dz=0.012, light=None, strength=0.22, radius=None):
        """two keys (a slow drift in) that hold a station from t_a to t_b"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light, radius=radius)
        if t_b - t_a > 0.15:
            ctx.frame(t_b, x + 8, y + 4, zoom=z + dz, strength=strength, light=light, radius=radius)

    def slip(x, y, w, h, t_in, lit_t, title, subs=(), **k):
        return add(Slip(x, y, w, h, t_in, lit_t, title, subs, **k))

    def ink(text, x, y, size, t_in, lit_t=None, **k):
        return add(Ink(text, x, y, size, t_in, lit_t=lit_t, **k))

    def txt(text, x, y, size, t_in, rgb=FMUTE, font="condb", align="left", **k):
        return add(kit.Txt(text, x, y, size, t_in, rgb=rgb, font=font, align=align, track=k.pop("track", 0.03), **k))

    # ======================================================================== 1A · THE HOOK (lines 1-6), frame 0
    x, y = ctx.st(1, 0)
    T0 = -1.0
    ink(F.HOOK_Q[0], x - 1830, y - 575, 200, T0, align="left", track=0.02)
    q2 = ink(F.HOOK_Q[1], x - 1830, y - 360, 200, T0, align="left", track=0.02, rgb=ACC)
    D = 29.0                                                  # ONE COIN = ₹1 at this size for both rows (true scale)
    X0 = x - 1750
    add(RateRule(X0, y - 205, D, 100, T0, step=10, label_size=72, h=40))
    t1 = W(1, "three")
    t2 = W(2, "ninety-two")
    t3 = W(3, "Twenty-eight")
    rA = add(CoinRow(X0, y + 10, D, [(T0, F.A_R1["coins"])], T0, groove_n=F.A_R1["coins"], sfx=False))
    add(ctx.Land(X0 + 3.32 * D + 70, y + 64, 150, F.rate_1947, T0, fmt=lambda v: F.A_R1["fig"], align="left", rgb=FINK, sfx=False))
    txt(F.A_R1["label"] + " · " + F.A_R1["note"], X0 + 640, y + 40, 74, T0, rgb=INK)
    rB = add(CoinRow(X0, y + 330, D, [(T0, F.A_R2["coins"])], T0, groove_n=F.A_R2["coins"], sfx=False))
    txt(F.A_R2["label"] + " · " + F.A_R2["note"], X0, y + 232, 74, T0, rgb=INK)
    add(ctx.Land(rB.x_of(F.A_R2["coins"]) + 50, y + 392, 180, F.LATEST["rate"], T0, fmt=lambda v: F.A_R2["fig"], align="left",
                 rgb=ACC, sfx=False))
    # line 1: the short row is ringed; line 2: a ping at the long row's end; line 3: ×28 lands, the long row underlined
    add(Ring(X0 + 3.32 * D / 2, y + 10, 100, t1 - 0.05, width=12, ry=58))
    add(Ping(rB.x_of(F.A_R2["coins"]), y + 330, t2, r=170))
    ink(F.A_TIMES, x + 1460, y - 470, 300, T0, lit_t=t3 - 0.05, rgb=ACC, font="fig", align="center", track=0.0)
    add(LitTxt("IN RUPEES", x + 1460, y - 375, 76, T0, t3, font="condb", align="center", rgb=INK))
    add(LitTxt("PER DOLLAR", x + 1460, y - 290, 76, T0, t3, font="condb", align="center", rgb=INK))
    add(Rule((X0, y + 395), (rB.x_of(F.A_R2["coins"]), y + 395), t3, dur=0.6, width=10, rgb=ACC))
    t4 = W(4, "falling")
    add(Rule((x - 1830, y - 330), (x - 1830 + 1580, y - 330), t4 - 0.1, dur=0.5, width=14, rgb=ACC))
    # lines 5-6: the unit and how to read it (slips, bottom)
    slip(x - 1830, y + 615, 1640, 240, T0, None, F.UNIT_COIN, ["A ROW = RUPEES NEEDED FOR $1"],
         size=100, sub_size=84, sub_fonts=["condb"], sub_rgbs=[INK])
    txt(F.DRAWN_COINS, X0, y + 470, 70, T0, rgb=FMUTE, font="cond")
    t5, t6 = W(5, "price"), W(6, "weaker")
    slip(x + 80, y + 615, 1750, 240, T0, t5, F.A_READ[0], [F.A_READ[1]], size=96, sub_size=92,
         sub_fonts=["condb"], sub_rgbs=[ACC_DK], title_rgb=INK)
    ctx.frame(0.0, x, y, zoom=Z - 0.012, strength=0.22)
    ctx.frame(t2 - 0.2, x + 8, y + 4, zoom=Z - 0.008, strength=0.22)
    ctx.frame(t3 + 0.5, x + 24, y + 6, zoom=Z - 0.004, strength=0.22, light=(x + 200, y + 150))
    ctx.frame(L(5) + 0.3, x + 30, y + 8, zoom=Z, strength=0.22, light=(x, y + 400))
    ctx.frame(E(6) - 0.2, x + 36, y + 10, zoom=Z + 0.004, strength=0.22, light=(x + 300, y + 450))
    ctx.rates["hook"] = (rA, rB)

    # ======================================================================== 1B · THE TWIST, ONE MEASURE (lines 7-10)
    x, y = ctx.st(1, 1)
    tB = L(7) - 0.8
    ink(F.B_HEAD, x - 1830, y - 690, 118, tB, align="left")
    txt(F.UNIT_WEEK, x + 1830, y - 700, 76, tB, rgb=FMUTE, align="right")
    # left: July 1991
    t7j, t7n = W(7, "July"), W(7, "twenty-six")
    ink(F.B_91["label"], x - 1830, y - 520, 110, tB, lit_t=t7j, ghost=False, align="left")
    add(ctx.Land(x - 1830, y - 300, 200, 26, t7n, fmt=lambda v: F.B_91["fig"], align="left", rgb=FINK, spin_from=tB))
    txt(F.B_91["note"].split(" · ")[0], x - 1830, y - 205, 72, t7n, rgb=FMUTE)
    txt(" · ".join(F.B_91["note"].split(" · ")[1:]), x - 1830, y - 135, 72, t7n, rgb=FMUTE)
    t8w, t8g = W(8, "two"), W(8, "gold")
    add(WeekSlips(x - 1830, y - 50, F.COVER_1991_WEEKS, tB, lit=[(t8w, 0, 2)], s=96, g=14, cols=11))
    add(ctx.Land(x - 1570, y + 44, 150, 2, t8w, fmt=lambda v: F.B_91["cover"], align="left", rgb=ACC, sfx=False))
    txt(F.B_91["cover_src"].split(" · ")[0], x - 1830, y + 150, 72, t8w, rgb=FMUTE)
    txt(" · ".join(F.B_91["cover_src"].split(" · ")[1:]), x - 1830, y + 222, 72, t8w, rgb=FMUTE)
    add(GoldCrate(x - 1480, y + 530, 680, 380, tB, lit_t=t8g))
    add(LitTxt(F.B_GOLD.split(" · ")[0], x - 1090, y + 500, 78, tB, t8g, font="condb", align="left", rgb=INK))
    add(LitTxt(F.B_GOLD.split(" · ")[1], x - 1090, y + 590, 74, tB, t8g, font="condb", align="left", rgb=FMUTE))
    # right: late 2026
    t9l, t9n, t9t, t9r = W(9, "late"), W(9, "ninety-three"), W(9, "ten"), W(9, "reserves")
    XR = x - 120
    ink(F.B_26["label"], XR, y - 520, 110, tB, lit_t=t9l, ghost=False, align="left")
    add(ctx.Land(XR, y - 300, 200, 93, t9n, fmt=lambda v: F.B_26["fig"], align="left", rgb=FINK, spin_from=tB))
    txt(f"{F.dmy(F.LATEST['date'])}: {F.LATEST_S}", XR, y - 205, 72, t9n, rgb=FMUTE)
    txt(F.SRC_FBIL, XR, y - 135, 72, t9n, rgb=FMUTE)
    wk = add(WeekSlips(XR, y - 50, F.COVER_2026_WEEKS, tB, lit=[(t9t, 0, 44)], s=96, g=14, cols=11))
    l_, t_, r_, b_ = wk.span()
    add(ctx.Land(r_ + 70, y + 90, 150, 10, t9t, fmt=lambda v: F.B_26["cover"].replace("≈ ", "≈"), align="left", rgb=ACC,
                 spin_from=tB, max_w=1830 + x - r_ - 90))
    txt("“AROUND 10", r_ + 70, y + 190, 72, t9t, rgb=FMUTE)
    txt("MONTHS” · RBI", r_ + 70, y + 275, 72, t9t, rgb=FMUTE)
    txt("4 DEC 2026", r_ + 70, y + 360, 72, t9t, rgb=FMUTE)
    slip(XR, y + 640, 1950, 200, t9r - 0.15, t9r, F.RES_S, ["RESERVES · AS ON 18 DEC 2026 · RBI"], size=110, sub_size=76,
         title_font="condb", title_rgb=ACC_DK, title_early=False, sub_fonts=["condb"], sub_rgbs=[INK])
    # line 10: the two covers bracketed
    t10 = W(10, "stronger")
    add(Ring(x - 1830 + 103, y - 2, 150, t10 - 0.6, width=12, ry=90))
    add(Bracket(XR, r_, b_ + 40, t10 - 0.05, tick=-40, width=12))
    hold(L(7) + 0.35, E(10) - 0.2, x, y)

    # ======================================================================== 1C · THREE SEALED LEDGERS (lines 11-13)
    x, y = ctx.st(1, 2)
    tC = L(11) - 0.8
    ink(F.C_HEAD, x - 1830, y - 690, 118, tC, align="left")
    lit = [W(11, "falling"), W(12, "stop"), W(13, "bad")]
    for k, (title, s1, s2, s3) in enumerate(F.LOOPS):
        cx = x - 1220 + k * 1220
        lg = add(Ledger(cx, y + 340, 880, 600, tC, "ABC"[k], lit_t=lit[k], rot=(-3.0, 1.5, -1.0)[k]))
        ctx.loops.append(lg)
        slip(cx - 560, y - 300, 1120, 440, tC, lit[k], title, [s1, s2, s3], size=96, sub_size=84,
             sub_fonts=["condb", "condb", "cond"], sub_rgbs=[INK, INK, ACC_DK])
    hold(L(11) + 0.35, E(13) - 0.2, x, y)

    # ======================================================================== 1D · THE FIXED YEARS (lines 14-17)
    x, y = ctx.st(1, 3)
    tD = L(14) - 0.8
    DB = 150.0                                                # ONE COIN = ₹1 at this size in 1D and 1E (1F: 0.8 x)
    ink(F.D_HEAD, x - 1830, y - 690, 118, tD, align="left")
    t15 = W(15, "tied")
    t16 = W(16, "thirty")
    t17f, t17s = W(17, "four"), W(17, "seventeen")
    wx, wy = x - 1500, y - 190
    add(Weight(wx, wy, 230, tD, sym="£"))
    txt("POUND STERLING", wx, wy + 330, 76, tD, rgb=INK, align="center")
    X1 = x - 1000
    add(RateRule(X1, y - 380, DB, 8, tD, step=1, label_size=72, h=38))
    row = add(CoinRow(X1, y - 190, DB, [(tD, F.rate_1947), (t16, F.OFFICIAL_1960_65)], tD, groove_n=8, wave=0.5))
    add(Thread((wx + 230, wy), (X1 - 40, y - 190), t15 - 0.1, sag=90, draw_on=0.6))
    ink(F.D_TIED, x - 1830, y - 560, 96, tD, lit_t=t15, ghost=True, align="left", font="condb", rgb=ACC)
    # the 1947-48 figure (dated) stays; the 1949 step and its figure land on their words
    add(ctx.Land(X1, y + 20, 120, F.rate_1947, tD, fmt=lambda v: "1947-48: " + F.D_R47["fig"], align="left",
                 rgb=FMUTE, sfx=False, font="condb"))
    txt(F.D_R47["note"], X1, y + 100, 72, tD, rgb=FMUTE)
    ink(F.D_DEV49, X1, y + 300, 110, tD, lit_t=t16, align="left", font="head", rgb=INK)
    txt("AS THE STERLING AREA DID · " + F.SRC_RBI_CHRON, X1, y + 390, 74, t16, rgb=FMUTE)
    add(ctx.Land(x + 1830, y - 130, 240, F.OFFICIAL_1960_65, t17f, fmt=lambda v: F.D_R50["fig"], align="right", rgb=ACC,
                 spin_from=tD))
    txt(F.D_R50["note"].split(": ")[0], x + 1830, y - 30, 72, t17f, rgb=FMUTE, align="right")
    txt(F.D_R50["note"].split(": ")[1], x + 1830, y + 50, 72, t17f, rgb=FMUTE, align="right")
    txt(F.D_FLAT, X1, y + 590, 80, t17s, rgb=INK)
    add(Rule((X1, y + 640), (X1 + 2700, y + 640), t17s - 0.1, dur=0.8, width=10, rgb=ACC))
    hold(L(14) + 0.35, E(17) - 0.2, x, y)

    # ======================================================================== 1E · MON 6 JUN 1966 (lines 18-20)
    x, y = ctx.st(1, 4)
    tE = L(18) - 0.8
    t18d, t18s = W(18, "sixth"), W(18, "seven")
    t19, t20o, t20t = W(19, "fifty-seven"), W(20, "other"), W(20, "thirty-six")
    ink(F.E_HEAD, x - 1830, y - 690, 118, tE, lit_t=t18d, align="left")
    txt("RUPEES FOR $1", x - 1830, y - 575, 80, tE, rgb=INK)
    X2 = x - 1830
    XC = x - 1740                                             # the coin row and its rule sit a little in from the edge
    add(RateRule(XC, y - 470, DB, 9, tE, step=1, label_size=68, h=36))
    add(CoinRow(XC, y - 320, DB, [(tE, F.OFFICIAL_1960_65), (t18s, F.DEVALUATION_1966["after"])], tE, groove_n=9, wave=0.5))
    add(ctx.Land(XC + 4.7619 * DB, y - 165, 90, F.OFFICIAL_1960_65, tE, fmt=lambda v: "WAS " + F.E_BEFORE["fig"], align="center",
                 rgb=FMUTE, sfx=False, font="condb"))
    add(Rule((XC + 4.7619 * DB, y - 400), (XC + 4.7619 * DB, y - 240), tE, dur=0.01, width=6, rgb=FMUTE))
    add(ctx.Land(XC + 9 * DB + 70, y - 260, 170, 7.5, t18s, fmt=lambda v: F.E_AFTER["fig"], align="left", rgb=FINK,
                 spin_from=tE))
    add(ctx.Land(x + 1830, y - 380, 220, 57.5, t19, fmt=lambda v: F.E_MORE, align="right", rgb=ACC, spin_from=tE))
    add(LitTxt(F.E_MORE_SUB[0] + " " + F.E_MORE_SUB[1], x + 1830, y - 270, 76, tE, t19, font="condb", align="right", rgb=INK))
    txt("BEFORE: " + F.E_BEFORE["note"], X2, y - 60, 72, tE, rgb=FMUTE)
    txt("AFTER: " + F.E_AFTER["note"], X2, y + 22, 72, t18s, rgb=FMUTE)
    # the second measure: what ₹100 fetched in dollars (a brass bar that shortens)
    txt("WHAT ₹100 FETCHED, IN DOLLARS · " + F.COMPUTED, X2, y + 190, 80, tE, rgb=INK)
    PX = 100.0                                                # world px per dollar
    bar = add(BrassBar(X2, y + 320, 120, [(tE, F.E_USD100[0] * PX), (t20t, F.E_USD100[1] * PX)], tE, ghost_len=F.E_USD100[0] * PX))
    add(ctx.Land(X2 + F.E_USD100[0] * PX + 50, y + 360, 110, 21.0, tE, fmt=lambda v: F.E_USD100_S[0], align="left", rgb=FMUTE,
                 sfx=False, font="condb", t_out=t20t))
    add(ctx.Land(X2 + F.E_USD100[1] * PX + 50, y + 360, 130, 13.33, t20t + 0.3, fmt=lambda v: F.E_USD100_S[1], align="left",
                 rgb=FINK))
    add(ctx.Land(x + 1830, y + 380, 220, 36.5, t20t, fmt=lambda v: F.E_DEV, align="right", rgb=ACC, spin_from=tE))
    add(LitTxt(F.E_DEV_SUB[0] + " " + F.E_DEV_SUB[1].split(" · ")[0], x + 1830, y + 480, 76, tE, t20t, font="condb", align="right",
               rgb=INK))
    add(LitTxt(F.E_DEV_SUB[1].split(" · ")[1], x + 1830, y + 565, 76, tE, t20t, font="condb", align="right", rgb=ACC_DK))
    ink(F.E_SAME, X2, y + 640, 104, tE, lit_t=t20o, ghost=True, align="left", rgb=INK)
    hold(L(18) + 0.35, E(20) - 0.2, x, y)

    # ======================================================================== 1F · THE BASKET, THE DRIFT, THE SNAP (lines 21-24)
    x, y = ctx.st(1, 5)
    tF = L(21) - 0.8
    t21y, t21b, t21n = W(21, "seventy-five"), W(21, "basket"), W(21, "band")
    t22 = W(22, "seventeen")
    t23 = W(23, "pressure")
    t24y, t24b = W(24, "ninety-one"), W(24, "broke")
    ink(F.F_BASKET.split(": ")[0], x - 1830, y - 690, 118, tF, lit_t=t21y, align="left")
    ink(F.F_BASKET.split(": ")[1], x - 1830, y - 560, 100, tF, lit_t=t21b, ghost=True, align="left", font="condb", rgb=ACC)
    bx, by = x - 1540, y - 40
    add(Basket(bx, by, 560, 500, tF))
    X3 = x - 860
    ys = [y - 330, y - 150, y + 30, y + 210]
    DF = DB * 0.65
    add(RateRule(X3, y - 470, DF, 20, tF, step=5, label_size=68, h=34))
    for k, ((yr, lab, v), yy) in enumerate(zip(F.F_ROWS, ys)):
        tk = t21b + 0.25 * k if k < 3 else t22
        add(CoinRow(X3, yy, DF, [(tk, v)], tF, wave=0.4, sfx=(k == 3), groove=False))   # no empty groove: it would show the length early
        add(ctx.Land(X3 + v * DF + 40, yy + 30, 84 if k < 3 else 100, v, tk, fmt=lambda _v, s=lab: s, align="left",
                     rgb=FMUTE if k < 3 else ACC, font="condb", sfx=False))
    txt(F.SRC_WB + "S", X3, y + 360, 72, tF, rgb=FMUTE)
    add(LitTxt(F.F_BAND, X3, y + 445, 76, tF, t21n, font="condb", align="left", rgb=INK))
    th = add(Thread((bx + 250, by - 40), (X3 - 40, y - 60), t21b - 0.2, sag=110, tight_t=t23, snap_t=t24b, draw_on=0.6, width=14))
    ink(F.F_SNAP, bx, y + 560, 170, tF, lit_t=t24y, rgb=ACC, font="fig", align="center")
    ink(F.F_NEXT, x + 1830, y + 640, 100, tF, lit_t=t24y, align="right", font="head", rgb=INK)
    add(Arrow((x + 1320, y + 700), (x + 1820, y + 700), t24b, dur=0.4, width=14, head=64, rgb=ACC))
    hold(L(21) + 0.35, E(24) - 0.15, x, y)
    add(Veil(ctx.board, x - 2000, y - 900, x + 2000, y + 840, E(24) + 0.1, strength=0.30))
