"""Chapter V · COSTS AND TAX (lines 67-77; row 5, aisle 5, running RIGHT; stations 5A..5F at x = 0 ... 27,000, y = 12,000).

5A (67-69) THE COST CAPS · EQUITY FUNDS: a staircase of timber blocks, one per slab of scheme assets, on ONE linear % scale from 0:
           the 2026 BER caps (solid) beside the 2018 TER caps (dashed outlines); the blocks rise as the voice names the caps;
           THESE ARE MAXIMUMS; 2.10% on "two", FIRST ₹500 on "first", the middle slabs and their caps on "steps", 0.95% on
           "zero", ABOVE ₹50,000 on "fifty"; SRC_REGS; line 69: vermilion '+' marks on every block (costs ON TOP, not a quantity)
           and a slate lit as the voice names them (+ BROKERAGE, UP TO 0.06% OF TRADE VALUE / + TRANSACTION COSTS / + STATUTORY
           LEVIES), EXIT LOAD: AT MOST 3% OF NAV on "three".
5B (70-71) DIRECT VS REGULAR (SEBI DATA · FY 2021-22 · PUBLISHED MAY 2023): SEBI's table as 8 pairs of chalk bars by fund size
           (total TER, weighted averages, one scale from 0); the direct bars roll up on "Direct", DIRECT PLANS: / NO COMMISSION;
           the regular bars on "regular"; the part above the direct level turns vermilion (the gap, +0.87 .. +1.12) and ≈ 0.9–1.1
           POINTS A YEAR lands on "one"; SEBI's own note (the gap is the distribution commission) and "a distributor's service has
           value to some" (the research's CARE) - no judgement.
5C (72-73) THE ONE-POINT GAP: two ILLUSTRATION bins (10% / 9% a year, 20 years of ₹10,000, ₹24 lakh in): ₹76.6 LAKH on
           "seventy-six", ₹67.3 LAKH on "sixty-seven" (₹9.3 LAKH APART · COMPUTED); CHAPTER V's REVEALING MOVE: the camera glides
           right on "real" to the REAL index path (Jan 2007 - Dec 2026, PAST, SRC_TRI): two bins pour to ₹89.5 lakh (untouched)
           and LEAK (a thin vermilion stream: the cost, year after year) to ₹78.3 lakh (−1% a year) and ₹68.6 lakh (−2%); a bracket:
           ₹9.7 LAKH on "nine"; ANSWER C: a NEW slate with a vermilion tick.
5D (74-75) THE TAX SLATE: chalked line by line (equity-oriented funds; RATES SINCE 23 JUL 2024 on "twenty-third"; THE LAW AS IT
           STOOD IN DEC 2026 on "December"; ≤ 12 MONTHS: 20% on "twenty"; LONGER: 12.5% on "twelve"; ABOVE ₹1.25 LAKH OF GAINS A
           YEAR; A UNION BUDGET CAN CHANGE THE TAX (shown here, while the voice does not say it); SRC_TAX under it from the end
           of line 74); an ILLUSTRATION slate: ₹3 LAKH LONG-TERM GAIN IN ONE YEAR -> ₹21,875 BEFORE SURCHARGE AND CESS.
5E (76)    RULES CHANGE: the staircase again, its steps CUT DOWN on "cut" from the 2018 caps (struck) to the 2026 caps (chalked on
           "April"), CAPS CUT · 1 APR 2026; the tax slate dated again: ANY UNION BUDGET MAY REWRITE IT on "Union".
5F (77)    COUNTED SO FAR: THE MATHS / THE COSTS / THE TAX ticked on their words; AND THE SAVER? beside a sack marked "?" on
           "investor"; NEXT: VI · STAYING POWER and the arrow out RIGHT; the station sinks back.
No advice anywhere (no "choose direct", no "switch", no "hold for a year"): rules and maths only. Facts from ctx.F only.
"""
import kit

from items import (ACC, FINK, FMUTE, GRAIN, JUTE, Arrow, Bracket, CapSteps, CutSteps, FlatBar, Flash, GrainBin, Inlay, Leak,
                   PairBars, Rule, SackRow, Slate, TickMark, Veil)

Q_RGB = (150, 150, 146)
GRID_RGB = (110, 110, 106)


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    Z = 0.9105
    res = doc.res()

    def hold(t_a, t_b, x, y, z=Z, dz=0.006, light=None, strength=0.22, radius=None):
        """two keys (a slow drift in; odd rows drift RIGHT) that hold a station from t_a to t_b"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light, radius=radius)
        if t_b - t_a > 0.15:
            ctx.frame(t_b, x + 6, y + 3, zoom=z + dz, strength=strength, light=light, radius=radius)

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

    def axis_y(x_ax, base, ticks, ppv, x1, t_in, zero="0%"):
        """a vertical chalk axis from 0 with dashed grid lines behind and tick labels left of it"""
        top = base - max(v for v, _s in ticks) * ppv - 60
        add(Rule((x_ax, base), (x_ax, top), t_in, dur=0.01, width=9, rgb=FMUTE))
        add(Rule((x_ax, base), (x1, base), t_in, dur=0.01, width=9, rgb=FMUTE))
        for v, s in ticks:
            yy = base - v * ppv
            add(Rule((x_ax - 18, yy), (x1, yy), t_in, dur=0.01, width=4, rgb=GRID_RGB, dash=(18, 26), z=25))
            txt(s, x_ax - 34, yy + 26, 72, t_in, align="right")
        if zero:
            txt(zero, x_ax - 34, base + 26, 72, t_in, align="right")

    # ======================================================================== 5A · THE COST CAPS (lines 67-69)
    x, y = ctx.st(5, 0)
    tA = L(67) - 0.8
    t67c, t67h, t67r = W(67, "caps"), W(67, "charge"), W(67, "ratio")
    t68t, t68f, t68s, t68z, t68y = W(68, "two"), W(68, "first"), W(68, "steps"), W(68, "zero"), W(68, "fifty")
    t69b, t69x, t69l, t69p, t69e, t69h = (W(69, "Brokerage"), W(69, "transaction"), W(69, "levies"), W(69, "top"),
                                          W(69, "exit"), W(69, "three"))
    chalk(F.S5A_HEAD, x - 1830, y - 700, 104, tA, lit_t=L(67) + 0.1, ghost=True, font="head", align="left")
    chalk(F.S5A_MAX, x - 1830, y - 595, 88, tA, lit_t=t67c, ghost=True, font="head", align="left", rgb=ACC)
    txt(F.S5A_SRC[0], x + 1830, y - 700, 72, tA, align="right")
    txt(F.S5A_SRC[1], x + 1830, y - 615, 72, tA, align="right")
    b1, b2 = F.S5A_BER.split(" · ")
    txt(b1, x + 1830, y - 530, 72, L(68), rgb=FINK, align="right")
    txt(b2, x + 1830, y - 445, 72, L(68), align="right")
    YB, PPV, SX0 = y + 420, 380.0, x - 1560
    nblk = 5 + 8 + 1
    tb = [t67h + (t67r - t67h) * k / (nblk - 1) for k in range(nblk)]    # the blocks rise as the voice names the caps
    steps, centres = [], []
    for i, (lab, new, old) in enumerate(F.S5A_STEPS):
        steps.append((SX0 + 300 * i, SX0 + 300 * (i + 1), new, old, tb[i]))
        centres.append((SX0 + 300 * i + 150, lab, new))
    for j, (new, old) in enumerate(zip(F.S5A_RAMP[1], F.S5A_RAMP[2])):
        steps.append((SX0 + 1500 + 60 * j, SX0 + 1560 + 60 * j, new, old, tb[5 + j]))
    steps.append((SX0 + 1980, SX0 + 2280, F.S5A_LAST[1], F.S5A_LAST[2], tb[13]))
    centres.append((SX0 + 2130, F.S5A_LAST[0], F.S5A_LAST[1]))
    add(CapSteps(YB, PPV, steps, tA, plus_t=t69p))
    axis_y(SX0 - 60, YB, F.S5A_TICKS, PPV, SX0 + 2300, tA)
    val_t = [t68t] + [t68s + 0.10 * k for k in range(1, 5)] + [t68z]
    lab_t = [t68f] + [t68s + 0.10 * k for k in range(1, 5)] + [t68y]
    for (cx_, (l1, l2), new), vt, lt in zip(centres, val_t, lab_t):
        land(cx_, YB - new * PPV + 90, 72, F.S5A_VAL(new), vt, rgb=FINK, font="head", align="center")
        txt(l1, cx_, YB + 85, 72, lt, rgb=FMUTE, align="center")
        txt(l2, cx_, YB + 165, 72, lt, rgb=FINK, align="center")
    rx = SX0 + 1740
    add(Bracket(SX0 + 1508, SX0 + 1972, YB - F.S5A_RAMP[2][0] * PPV - 45, t68s + 0.45, tick=30, width=10, rgb=FMUTE, sfx=False))
    for k, s_ in enumerate(F.S5A_RAMP[0]):
        txt(s_, rx, y - 420 + 85 * k, 72, t68s + 0.5, rgb=FINK if k else FMUTE, font="head" if k == 2 else "condb", align="center")
    txt(F.S5A_UNIT, SX0, YB + 265, 72, tA, rgb=FMUTE)
    PX0 = x + 790
    for k, s_ in enumerate(F.S5A_OLD):
        txt(s_, PX0, y - 330 + 80 * k, 72, tA, rgb=FMUTE)
    add(Slate(PX0 + 520, y + 240, 1040, 600, tA, [
        (F.S5A_TOP[0], 76, "condb", ACC, t69p),
        (F.S5A_TOP[1], 72, "condb", FINK, t69b),
        (F.S5A_TOP[2], 72, "condb", FINK, t69b + 0.1),
        (F.S5A_TOP[3], 72, "condb", FINK, t69x),
        (F.S5A_TOP[4], 72, "condb", FINK, t69l)], pad=60, gap=1.30, qmark=True))
    e1, e2 = F.S5A_TOP[5].split(": ")
    txt(e1 + ":", PX0, y + 625, 80, t69e, rgb=ACC, font="head")
    land(PX0, y + 715, 84, e2, t69h, q_from=t69e, rgb=ACC, font="head")
    hold(L(67) + 0.40, E(67) - 0.10, x - 20, y, light=(x - 900, y - 100))
    hold(L(68) + 0.30, E(68) - 0.05, x, y + 5, light=(x - 300, y))
    hold(L(69) + 0.30, E(69) + 0.10, x + 20, y + 8, light=(x + 1200, y + 200))

    # ======================================================================== 5B · DIRECT VS REGULAR (lines 70-71)
    x, y = ctx.st(5, 1)
    tB = L(70) - 0.8
    t70d, t70c, t70m = W(70, "Direct"), W(70, "distributor"), W(70, "commission")
    t71r, t71a, t71o, t71m = W(71, "regular"), W(71, "about"), W(71, "one", nth=1), W(71, "more")   # ("one" is inside "twenty-one")
    chalk(F.S5B_HEAD, x - 1830, y - 700, 104, tB, lit_t=L(70) + 0.1, ghost=True, font="head", align="left")
    txt(F.S5B_SUB[0], x - 1830, y - 615, 72, tB)
    txt(F.S5B_SUB[1], x - 1830, y - 530, 72, tB)
    txt(F.S5B_SRC, x + 1830, y - 700, 72, tB, rgb=FINK, align="right")
    YB, PPV, P0, PP, BWD = y + 400, 280.0, x - 1400, 280.0, 105.0
    pairs = [(P0 + PP * i, d, r) for i, (_lab, d, r, _g) in enumerate(F.S5B_BANDS)]
    add(PairBars(YB, PPV, BWD, pairs, tB, [t70d + 0.06 * i for i in range(8)], [t71r + 0.06 * i for i in range(8)], t71a))
    axis_y(P0 - 180, YB, F.S5B_TICKS, PPV, P0 + PP * 7 + 150, tB)
    for i, ((l1, l2), d, r, g) in enumerate(F.S5B_BANDS):
        cx_ = P0 + PP * i
        txt(l1, cx_, YB + 85, 72, tB, rgb=FMUTE, align="center")
        txt(l2, cx_, YB + 165, 72, tB, rgb=FINK, align="center")
        txt(F.S5B_GAPS(g), cx_ + BWD / 2 + 6, YB - r * PPV - 30, 72, t71a + 0.05 * i, rgb=ACC, align="center")
    txt(F.S5B_AXIS, P0 - 180, YB + 265, 72, tB, rgb=FMUTE)
    QX = x + 830
    for k, (lab, rgb, al) in enumerate((("LEFT BAR: " + F.S5B_LEG[0], FMUTE, 0.55), ("RIGHT BAR: " + F.S5B_LEG[1], FMUTE, 0.55),
                                        ("RED: " + F.S5B_LEG[2], ACC, 0.9))):
        ly = y - 380 + 85 * k
        add(FlatBar(QX, ly - 22, 80, 44, tB, rgb=rgb, dur=0.01))
        txt(lab, QX + 110, ly, 72, tB, rgb=FINK if k < 2 else ACC)
    land(QX, y - 60, 120, F.S5B_KEY.split(" POINTS")[0], t71o, q_from=L(71), rgb=ACC)
    txt("POINTS A YEAR", QX, y + 30, 84, t71o, rgb=FINK, font="head")
    assert F.S5B_KEY.split(" POINTS")[0] + " POINTS A YEAR" == F.S5B_KEY
    d1, d2 = F.S5B_DIRECT.split(": ")
    chalk(d1 + ":", QX, y + 170, 80, tB, lit_t=t70d, ghost=True, font="head", align="left")
    chalk(d2, QX, y + 255, 80, tB, lit_t=t70c, ghost=True, font="head", align="left", rgb=ACC)
    txt(F.S5B_NOTE[0], QX, y + 380, 72, t71r + 0.3, rgb=FMUTE)
    txt(F.S5B_NOTE[1], QX, y + 460, 72, t71r + 0.3, rgb=FMUTE)
    sv1, sv2 = F.S5B_SERVICE[:23], F.S5B_SERVICE[24:]
    assert sv1 + " " + sv2 == F.S5B_SERVICE
    txt(sv1, QX, y + 580, 72, t71r + 0.6, rgb=FMUTE)
    txt(sv2, QX, y + 660, 72, t71r + 0.6, rgb=FMUTE)
    hold(L(70) + 0.35, E(70) - 0.10, x - 20, y, light=(x - 600, y + 100))
    hold(L(71) + 0.30, E(71) + 0.10, x + 10, y + 5, light=(x + 300, y - 100))

    # ======================================================================== 5C · THE ONE-POINT GAP (lines 72-73), the glide
    x, y = ctx.st(5, 2)
    tC = L(72) - 0.8
    t72w, t72s, t72k, t72h = W(72, "twenty"), W(72, "seventy-six"), W(72, "sixty-seven"), W(72, "three")
    t73r, t73o, t73c, t73n = W(73, "real"), W(73, "one"), W(73, "cost"), W(73, "nine")
    t_g0 = t73r - 0.10                                      # the push-in onto the real path (chapter V's revealing move):
    t_g1 = t_g0 + 1.10                                      # the illustration fades as the camera leaves it
    chalk(F.S5C_HEAD, x - 1830, y - 700, 104, tC, lit_t=L(72) + 0.1, ghost=True, font="head", align="left", t_out=t_g0)
    txt(F.S5C_ILLUS[0], x - 1830, y - 615, 72, tC, rgb=ACC, t_out=t_g0)
    txt(F.S5C_ILLUS[1], x - 1830, y - 530, 72, tC, rgb=FMUTE, t_out=t_g0)
    txt(F.S5C_SUB, x - 1830, y - 445, 72, tC, rgb=FINK, t_out=t_g0)
    YB, PPL = y + 450, 8.5
    LK = F.LAKH
    XI = (x - 1500, x - 950)
    hi, lo, put = F.cost_hi / LK, F.cost_lo / LK, F.PUT_IN[20] / LK
    add(GrainBin(XI[0], YB, 280, PPL, F.S5C_TOP, tC, bands=1.2 * 2, t_out=t_g0,
                 put=[(tC, 0.0), (t72w - 0.1, 0.0), (t72w + 0.5, put)], total=[(tC, 0.0), (t72w - 0.1, 0.0), (t72w + 0.5, put),
                                                                               (t72s - 0.6, put), (t72s - 0.05, hi)]))
    add(GrainBin(XI[1], YB, 280, PPL, F.S5C_TOP, tC, bands=1.2 * 2, t_out=t_g0,
                 put=[(tC, 0.0), (t72w - 0.1, 0.0), (t72w + 0.5, put)], total=[(tC, 0.0), (t72w - 0.1, 0.0), (t72w + 0.5, put),
                                                                               (t72k - 0.6, put), (t72k - 0.05, lo)]))
    for cx_, (lab, val), tv in zip(XI, F.S5C_ILL, (t72s, t72k)):
        land(cx_, YB - (hi if tv == t72s else lo) * PPL - 40, 90, val, tv, q_from=L(72) + 0.3, rgb=FINK, align="center", t_out=t_g0)
        txt(lab, cx_, YB + 95, 76, tC, rgb=FINK, font="head", align="center", t_out=t_g0)
    txt(F.S5C_IN + " EACH", (XI[0] + XI[1]) / 2, YB + 180, 72, tC, rgb=FMUTE, align="center", t_out=t_g0)
    txt(F.S5C_ILL_GAP[0] + " APART · " + F.S5C_ILL_GAP[1], (XI[0] + XI[1]) / 2, YB + 265, 72, t72h + 0.15, rgb=FINK, align="center",
        t_out=t_g0)
    # the real path (Jan 2007 - Dec 2026): two bins pour to the untouched value, then leak the cost away, year after year
    XR = (x - 150, x + 430)
    untouched, r1, r2 = F.LATEST20["value"] / LK, F.REAL20_DRAG1["value"] / LK, F.REAL20_DRAG2["value"] / LK
    t_f1, t_l0, t_l1 = t_g0 + 0.85, t_g0 + 1.0, t73n - 0.10
    real = []
    for cx_, rv in zip(XR, (r1, r2)):
        real.append(add(GrainBin(cx_, YB, 280, PPL, F.S5C_TOP, tC, bands=1.2 * 2,
                                 put=[(t_g0, 0.0), (t_g0 + 0.35, put)],
                                 total=[(t_g0, 0.0), (t_g0 + 0.35, put), (t_f1, untouched), (t_l0, untouched), (t_l1, rv)])))
    add(Leak(XR[0] - 140, YB - 70, YB - 15, t_l0, t_l1, dx=-100.0, width=8))
    add(Leak(XR[1] + 140, YB - 70, YB - 15, t_l0, t_l1, dx=70.0, width=14))
    lk1, lk2 = F.S5C_LEAK.rsplit(" ", 2)[0], " ".join(F.S5C_LEAK.rsplit(" ", 2)[1:])
    assert lk1 + " " + lk2 == F.S5C_LEAK
    txt(lk1, XR[0] - 400, YB - 85, 72, t_l0, rgb=ACC, align="right")
    txt(lk2, XR[0] - 400, YB, 72, t_l0, rgb=ACC, align="right")
    yu = real[0].top_y(untouched)
    add(Rule((XR[0] - 150, yu), (XR[1] + 150, yu), t_l0, dur=0.3, width=7, rgb=FMUTE, dash=(20, 16), z=57))
    txt(F.S5C_UNTOUCHED.split(" ")[0], XR[0] - 190, yu - 20, 72, t_f1, rgb=FMUTE, align="right")
    txt(F.S5C_UNTOUCHED.split(" ", 1)[1], XR[0] - 190, yu + 70, 80, t_f1, rgb=FINK, font="head", align="right")
    y1 = real[0].top_y(r1)
    add(Rule((XR[0] - 150, y1), (XR[1] + 150, y1), t_l1, dur=0.3, width=7, rgb=FINK, dash=(20, 16), z=57))
    add(Bracket(y1 + 6, real[1].top_y(r2) - 6, XR[1], t73n - 0.1, tick=-40, width=14, rgb=ACC, vertical=True))
    for cx_, (lab, val) in zip(XR, F.S5C_REAL):
        txt(lab, cx_, YB + 95, 76, t_g0 + 0.3, rgb=FINK, font="head", align="center")
        land(cx_, YB + 185, 76, val, t_l1 + 0.1, q_from=t_g0 + 0.3, rgb=FINK, align="center")
    txt(" · ".join(F.S5C_REAL_HEAD), (XR[0] + XR[1]) / 2, YB + 280, 72, t_g0 + 0.3, rgb=FMUTE, align="center")
    for k, s_ in enumerate((F.PAST_A, F.PAST_B, F.SRC_TRI)):
        txt(s_, x + 1830, y - 615 + 85 * k, 72, t_g0 - 0.2, rgb=ACC if k == 0 else FMUTE, align="right")
    # ANSWER C: a NEW slate (the question from 1B) with a vermilion tick
    c3a, c3b = F.S5C_C[3].split(" LESS")
    assert c3a + " LESS" + c3b == F.S5C_C[3]
    SCX, SCY, SCW = x + 1265, y + 40, 1110
    sc = add(Slate(SCX, SCY, SCW, 820, tC, [
        (F.S5C_C[0], 100, "fig", ACC, t73c),
        (F.S5C_C[1], 72, "condb", FMUTE, None),
        (F.S5C_C[2], 76, "condb", FINK, t73c),
        (c3a, 110, "fig", ACC, t73n),
        ("LESS" + c3b, 76, "condb", FINK, t73n + 0.15),
        (F.S5C_C[4], 72, "condb", FMUTE, t73n + 0.45)], pad=110, gap=1.26, qmark=True))
    add(TickMark(SCX - SCW / 2 + 50, sc.row_y(res, 2) - 4, 60, t73c + 0.05))
    add(Flash(SCX, SCY, SCW + 80, 900, t73n - 0.05, shake=False, flash=0.10, sfx=False))
    ctx.frame(L(72) + 0.35, x - 20, y, zoom=Z, strength=0.22, light=(x - 1250, y))
    ctx.frame(t_g0, x - 14, y + 3, zoom=Z + 0.005, strength=0.22, light=(x - 1100, y - 100))
    ctx.frame(t_g1, x + 495, y + 80, zoom=0.98, strength=0.22, light=(x + 250, y - 100))
    ctx.frame(E(73) + 0.30, x + 503, y + 84, zoom=0.986, strength=0.22, light=(x + 900, y))

    # ======================================================================== 5D · THE TAX SLATE (lines 74-75)
    x, y = ctx.st(5, 3)
    tD = L(74) - 0.8
    t74t, t74d = W(74, "twenty-third"), W(74, "December")
    t75t, t75h, t75w, t75a, t75o = W(75, "twenty"), W(75, "held", nth=1), W(75, "twelve", nth=1), W(75, "above"), W(75, "one")
    chalk("THE TAX SLATE", x - 1830, y - 700, 104, tD, lit_t=L(74) + 0.1, ghost=True, font="head", align="left")
    add(Slate(x - 700, y - 20, 2100, 1060, tD, [
        (F.S5D_HEAD, 84, "head", FINK, L(74) + 0.1),
        (F.S5D_SUB, 72, "condb", FMUTE, L(74) + 0.4),
        (F.S5D_SINCE, 84, "head", FINK, t74t),
        (F.S5D_LAW, 84, "head", FINK, t74d),
        (F.S5D_SHORT, 110, "fig", ACC, t75t),
        (F.S5D_LONG[0], 110, "fig", ACC, t75w),
        (F.S5D_LONG[1], 84, "head", FINK, t75a),
        (F.S5D_BUDGET, 84, "head", ACC, t74d + 0.5)], pad=90, gap=1.28, qmark=True))
    txt(F.S5D_SRC[0], x - 1750, y + 630, 72, E(74) + 0.05, rgb=FMUTE)
    txt(F.S5D_SRC[1], x - 1750, y + 715, 72, E(74) + 0.05, rgb=FINK)
    add(Slate(x + 1170, y - 30, 1300, 860, tD, [
        (F.S5D_EX[0], 72, "condb", ACC, t75h),
        (F.S5D_EX[1], 84, "head", FINK, t75h + 0.15),
        (F.S5D_EX[2], 72, "condb", FMUTE, t75h + 0.15),
        ("ABOVE " + F.lakh_s(F.TAX_EQUITY_MF["ltcg_exempt"], 2) + ":", 72, "condb", FMUTE, t75o),
        (F.S5D_EX[3], 84, "head", FINK, t75o + 0.2),
        (F.S5D_EX[4], 110, "fig", ACC, t75o + 0.45),
        (F.S5D_EX[5], 72, "condb", FMUTE, t75o + 0.55)], pad=70, gap=1.25, qmark=True, align="center"))
    hold(L(74) + 0.35, E(74) - 0.10, x - 20, y, light=(x - 700, y - 200))
    hold(L(75) + 0.30, E(75) + 0.25, x + 10, y + 5, light=(x - 300, y + 250))

    # ======================================================================== 5E · RULES CHANGE (line 76)
    x, y = ctx.st(5, 4)
    tE = L(76) - 0.8
    t76c, t76a, t76u = W(76, "cut"), W(76, "April"), W(76, "Union")
    chalk(F.S5E_HEAD, x - 1830, y - 700, 104, tE, lit_t=L(76) + 0.05, ghost=True, font="head", align="left")
    txt(F.S5E_CUT, x - 1830, y - 605, 84, t76a, rgb=ACC, font="head")
    YB, PPV, SX = y + 380, 300.0, x - 1700
    rows = F.S5E_ROWS
    st5 = []
    for i in range(5):
        st5.append((SX + 220 * i, SX + 220 * (i + 1), F.S5A_STEPS[i][1], F.S5A_STEPS[i][2], 0))
    for j, (new, old) in enumerate(zip(F.S5A_RAMP[1], F.S5A_RAMP[2])):
        st5.append((SX + 1100 + 40 * j, SX + 1140 + 40 * j, new, old, 0))
    st5.append((SX + 1420, SX + 1640, F.S5A_LAST[1], F.S5A_LAST[2], 0))
    add(CutSteps(YB, PPV, st5, tE, t76c))
    add(Rule((SX - 40, YB), (SX + 1680, YB), tE, dur=0.01, width=9, rgb=FMUTE))
    main = [0, 1, 2, 3, 4, 6]
    for n_, i in enumerate(main):
        x0_, x1_, new, old, _ = st5[i] if i < 5 else st5[-1]
        cx_ = (x0_ + x1_) / 2
        yo = YB - old * PPV
        txt(rows[i][1], cx_, yo - 30, 64, tE, rgb=(170, 170, 164), font="head", align="center")
        w_ = tw(rows[i][1], 64, "head")
        add(Rule((cx_ - w_ / 2 - 10, yo - 52), (cx_ + w_ / 2 + 10, yo - 44), t76c + 0.04 * n_, dur=0.25, width=9, rgb=ACC))
        land(cx_, YB - new * PPV + 80, 64, rows[i][2], t76a + 0.05 * n_, rgb=FINK, font="head", align="center")
    txt(F.S5E_RAMP, SX, YB + 95, 72, tE, rgb=FMUTE)
    txt(F.S5E_OLD_NOTE[0], SX, YB + 200, 72, tE, rgb=FMUTE)
    txt(F.S5E_OLD_NOTE[1], SX, YB + 285, 72, t76a, rgb=FINK)
    TX = x + 1120
    add(Slate(TX, y - 60, 1400, 720, tE, [
        (F.S5E_TAX_HEAD, 80, "head", FINK, None),
        (F.S5D_SHORT, 84, "head", FINK, L(76) + 0.2),
        (F.S5D_LONG[0], 84, "head", FINK, L(76) + 0.3),
        (F.S5D_LONG[1], 72, "condb", FMUTE, L(76) + 0.3),
        (F.S5E_BUDGET, 80, "condb", ACC, t76u)], pad=80, gap=1.30, qmark=True))
    for k, s_ in enumerate(F.S5D_SRC[0].split(" · ") + [F.S5D_SRC[1]]):
        txt(s_, TX - 700, y + 410 + 85 * k, 72, tE, rgb=FMUTE)
    assert " · ".join(F.S5D_SRC[0].split(" · ")) == F.S5D_SRC[0]
    hold(L(76) + 0.35, E(76) + 0.10, x + 10, y, light=(x - 800, y))

    # ======================================================================== 5F · COUNTED SO FAR (line 77)
    x, y = ctx.st(5, 5)
    tF = L(77) - 0.8
    t77m, t77c, t77o, t77h, t77i = W(77, "maths"), W(77, "costs"), W(77, "out"), W(77, "hardest"), W(77, "investor")
    chalk(F.S5F_HEAD, x - 1830, y - 700, 104, tF, lit_t=L(77) + 0.1, ghost=True, font="head", align="left")
    SFX, SFY, SFW = x - 700, y - 40, 1700
    sf = add(Slate(SFX, SFY, SFW, 960, tF, [
        (F.S5F_ROWS[0], 110, "head", FINK, t77m),
        (F.S5F_ROWS[1], 110, "head", FINK, t77c),
        (F.S5F_ROWS[2], 110, "head", FINK, t77o),
        (F.S5F_LAST, 120, "head", ACC, t77i)], pad=240, gap=1.45))
    for k, tt in enumerate((t77m, t77c, t77o)):
        add(TickMark(SFX - SFW / 2 + 110, sf.row_y(res, k) - 8, 84, tt + 0.08))
    add(SackRow(x + 1100, y - 60, 400, 1, 1, tF, times=[t77h], w=420, h=500))
    chalk("?", x + 1100, y + 50, 300, t77i, rgb=ACC, font="head", align="center")
    txt(F.UNIT, x + 1100, y + 330, 72, t77h, rgb=FMUTE, align="center")
    txt(F.S5F_NEXT, x + 300, y + 690, 80, t77i - 0.2, rgb=ACC, font="head")
    nw = tw(F.S5F_NEXT, 80, "head")
    add(Arrow((x + 300 + nw + 40, y + 662), (x + 300 + nw + 330, y + 662), E(77) - 0.45, dur=0.35, width=16, head=60, rgb=ACC))
    hold(L(77) + 0.05, E(77) - 0.15, x, y + 10, light=(x + 200, y))     # (arrives early: "maths" lands after the whip)
    add(Veil(ctx.board, x - 1900, y - 860, x + 1900, y + 840, E(77) + 0.1, strength=0.30))
