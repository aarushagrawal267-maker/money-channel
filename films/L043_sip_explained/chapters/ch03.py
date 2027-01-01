"""Chapter III · THE MATHS OF TIME (lines 41-53; row 3, aisle 3, running RIGHT; stations 3A..3F at x = 0 ... 27,000, y = 6,000).

ILLUSTRATION on every frame of the chapter: F.ILLUS ("ILLUSTRATION · ASSUMED 10% A YEAR · NOT A FORECAST · AMFI CALCULATOR METHOD",
set in two or three lines) at each station's heading. Every bin is on ONE linear scale from ₹0: F.S3_PPL = 9.5 world px per
₹1 lakh (3A, 3B, 3C lying along the aisle, 3D, 3E). Jute = money put in (a band a year), wheat = growth.
3A (41-42) THE CALCULATOR'S METHOD: AMFI's formula on a slate (FV = P × ((1 + i)^n - 1) ÷ i × (1 + i) on "calculator"; P, i =
           YEARLY RATE ÷ 12, n, PAID AT THE START OF EACH MONTH on "method"; the source dated); line 42: ten years = 120 sacks
           dropping row by row (a year a row) from "Ten years"; a 10-year bin: jute to ₹12 LAKH PUT IN on "twelve", wheat to
           ₹20.7 LAKH on "twenty".
3B (43-45) 10 · 20 · 30 YEARS: three bins on the chapter's scale (₹0 .. ₹2 crore ticks); the 20-year bin fills, ₹76.6 LAKH on
           "seventy-six"; on "Thirty" the 30-year bin fills and RUNS OFF THE TOP and the camera CLIMBS it (chapter III's
           revealing move): ₹2.28 CRORE on "two" at its top; 3× THE YEARS on "Three", 11× THE MONEY on "eleven" (COMPUTED);
           line 45 (the camera at the top): a dashed line at the 20-year level, a bracket on the 30-year bin's last ten years:
           YEARS 21–30 ADD +₹1.51 CRORE on "more", VS ₹76.6 LAKH IN YEARS 1–20 on "twenty".
3C (46-48) START LATER · ALL STOP AT 60: three bins lying along the aisle (the same scale): AGE 30–60 fills on "thirty", ₹2.28
           CRORE on "two"; AGE 35–60 on "thirty-five", ₹1.34 CRORE on "one"; AGE 40–60 on "forty", ₹76.6 LAKH on "seventy-six";
           line 48: a dashed outline stretches the 40-60 bin to the 30-60 bin's length: ₹29,768 A MONTH on "thirty" (FROM 40 ·
           COMPUTED · TO REACH ₹2.28 CRORE AT 60).
3D (49-50) A YEARLY STEP-UP: twenty sacks, one a year, each 5% bigger in AREA than the last (YEAR 1 ₹10,000 · YEAR 20 ₹25,270 A
           MONTH), dropping in from "five"; +5% A YEAR lit; two bins: FLAT ₹10,000 (₹24 LAKH IN, ₹76.6 LAKH) and +5% A YEAR
           (₹39.7 LAKH IN on "thirty-nine", ₹1.08 CRORE on "one").
3E (51-52) OTHER RATES, OTHER NUMBERS: the 20-year bin at 10% with FAINT dashed marks at the 8% and 12% levels (labels "8%" /
           "12%" only: no rupee figure for either) on "eight" / "twelve"; AMFI's calculator disclaimer on a RECREATION card,
           marked on "fixed".
3F (53)    THE SAME 10%, EVERY YEAR?: ten equal heaps (the assumed steady years) struck through in vermilion on "nobody"; REAL
           YEARS: UP, DOWN, UNEVEN; NEXT: IV · REAL HISTORY and the arrow out RIGHT; the station sinks back.
Facts from ctx.F only; every figure lands at once on its word ("?" before, or hidden); the bins' fills move.
"""
import math

import kit

from items import (ACC, FINK, FMUTE, GHOST, GRAIN, JUTE, Arrow, Bracket, Flash, GrainBin, GrainHeap, Inlay, Plate, RecCard, Rule,
                   SackRow, SizedSacks, Slate, Turned, Veil)

Q_RGB = (150, 150, 146)
FAINT = (150, 150, 146)


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    Z = 0.9105
    res = doc.res()
    PPL = F.S3_PPL                                            # world px per ₹1 lakh: ONE scale for every bin of the chapter
    LK = F.LAKH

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

    def illus(x0, y0, t_in, align="left", four=False):
        """the chapter's honesty stamp (F.ILLUS) in two lines (four when the space is narrow)"""
        parts = F.ILLUS.split(" · ")
        assert " · ".join(parts) == F.ILLUS and len(parts) == 4 and F.ILLUS_A == " · ".join(parts[:2])
        if four:
            for k, s_ in enumerate(parts):
                txt(s_, x0, y0 + 80 * k, 72, t_in, rgb=ACC if k < 2 else FMUTE, align=align)
        else:
            txt(F.ILLUS_A, x0, y0, 72, t_in, rgb=ACC, align=align)
            txt(F.ILLUS_B, x0, y0 + 80, 72, t_in, rgb=FMUTE, align=align)

    def lakhs(v):
        return v / LK

    def axis(ax, base, top_l, ticks, t_in, x1, labels_right=False, late=None, zero_dy=0.0):
        """a chalked ₹ axis from ₹0 (ticks in lakh, dashed grid lines behind the bins); late = (v, t): labels of ticks at v
        lakh or more appear at t (they sit in the top 7 % of the station's frame until the camera climbs)"""
        add(Rule((ax, base), (ax, base - top_l * PPL), t_in, dur=0.01, width=10, rgb=FMUTE))
        for v, s in [(0, "₹0")] + list(ticks):
            yy = base - v * PPL
            if v:
                add(Rule((ax - 20, yy), (x1, yy), t_in, dur=0.01, width=4, rgb=(120, 120, 116), dash=(18, 26), z=25))
            tl = late[1] if (late and v >= late[0]) else t_in
            on_sacks = yy < ctx.row_y(3) - 1100                 # above the kerb: the label lies on the sacks
            if on_sacks:
                w_ = tw(s, 72) + 60
                add(Plate(ax - 30 - w_ / 2 + 30 if not labels_right else ax + 30 + w_ / 2 - 30, yy, w_, 110, tl))
            dy = zero_dy if v == 0 else 0.0                  # (stage 4 review) 3E lifts its "₹0" clear of the bin's label
            if labels_right:
                txt(s, ax + 30, yy + 26 + dy, 72, tl, rgb=FINK if on_sacks else FMUTE, align="left")
            else:
                txt(s, ax - 30, yy + 26 + dy, 72, tl, rgb=FINK if on_sacks else FMUTE, align="right")

    G10, G20, G30 = lakhs(F.GRID[(F.MAIN, 10)]), lakhs(F.GRID[(F.MAIN, 20)]), lakhs(F.GRID[(F.MAIN, 30)])
    P10, P20, P30 = lakhs(F.PUT_IN[10]), lakhs(F.PUT_IN[20]), lakhs(F.PUT_IN[30])
    BAND = lakhs(12 * F.SIP)                                  # one band of jute = one year's ₹1.2 lakh

    # ======================================================================== 3A · THE CALCULATOR'S METHOD (lines 41-42)
    x, y = ctx.st(3, 0)
    tA = L(41) - 0.8
    chalk(F.S3A_HEAD, x - 1830, y - 700, 104, tA, lit_t=L(41) + 0.1, ghost=True, font="head", align="left")
    illus(x - 1830, y - 615, tA)
    t41c, t41m = W(41, "calculator"), W(41, "method")
    t42y, t42k, t42t, t42w = W(42, "Ten"), W(42, "thousand"), W(42, "twelve"), W(42, "twenty")
    add(Slate(x - 1120, y + 130, 1380, 880, tA, [
        (F.S3A_FORM[0], 84, "fig", ACC, t41c),
        (F.S3A_FORM[1], 72, "head", FINK, t41m),
        (F.S3A_FORM[2], 72, "head", FINK, t41m + 0.25),
        (F.S3A_FORM[3], 72, "head", FINK, t41m + 0.50),
        (F.S3A_FORM[4], 72, "condb", FMUTE, t41m + 0.75)], pad=70, gap=1.50))
    txt(F.S3A_SRC, x - 1830, y + 720, 72, tA, rgb=FMUTE)
    # ten years = 120 sacks, a year a row, dropping in from "Ten years"
    times = [t42y + 0.02 + 0.0155 * i for i in range(120)]
    add(SackRow(x - 320, y - 330, 88, 12, 10, tA, times=times, w=74, h=84, pitch_y=88, slots=True))
    txt(F.S3A_SACKS, x + 164, y + 600, 80, t42y + 0.1, rgb=FINK, font="head", align="center")
    BXA, BBA = x + 1150, y + 480
    bin10 = add(GrainBin(BXA, BBA, 360, PPL, 28.0, tA, bands=BAND,
                         put=[(tA, 0.0), (t42y + 0.15, 0.0), (t42t - 0.05, P10)],
                         total=[(tA, 0.0), (t42y + 0.15, 0.0), (t42t - 0.05, P10), (t42w - 0.55, P10), (t42w - 0.05, G10)]))
    axis(BXA + 230, BBA, 28.0, F.S3A_TICKS[1:], tA, BXA + 230, labels_right=True)
    land(BXA, bin10.top_y(28.0) - 70, 104, F.S3A_VAL, t42w, q_from=L(42), rgb=FINK, align="center")
    txt(F.S3A_IN, BXA, BBA + 100, 76, t42t, rgb=FINK, font="head", align="center")
    txt(F.S3A_YRS, BXA, BBA + 185, 72, t42y, rgb=FMUTE, align="center")
    hold(L(41) + 0.35, E(41) - 0.10, x - 30, y, light=(x - 1150, y + 100))
    hold(L(42) + 0.30, E(42) - 0.05, x + 30, y + 10, light=(x + 600, y + 150))

    # ======================================================================== 3B · 10 · 20 · 30 YEARS (lines 43-45), the climb
    x, y = ctx.st(3, 1)
    tB = L(43) - 0.8
    hb = x + 1830
    chalk(F.S3B_HEAD, hb, y - 700, 104, tB, lit_t=L(43) + 0.1, ghost=True, font="head", align="right")
    illus(hb, y - 615, tB, align="right", four=True)
    BB3 = y + 450
    X10, X20, X30, AX3 = x - 850, x - 250, x + 350, x - 1170
    t43w, t43s = W(43, "Twenty"), W(43, "seventy-six")
    t44h, t44t, t44r, t44e = W(44, "Thirty"), W(44, "two"), W(44, "Three"), W(44, "eleven")
    t45m, t45f, t45w = W(45, "more"), W(45, "first"), W(45, "twenty")
    axis(AX3, BB3, 212.0, F.S3B_TICKS, tB, X30 + 210, late=(150, W(44, "Thirty")))
    b10 = add(GrainBin(X10, BB3, 340, PPL, 23.0, tB, bands=BAND, put=[(tB, P10)], total=[(tB, G10)], sfx=False))
    b20 = add(GrainBin(X20, BB3, 340, PPL, 79.0, tB, bands=BAND,
                       put=[(tB, 0.0), (t43w - 0.05, 0.0), (t43w + 0.30, P20)],
                       total=[(tB, 0.0), (t43w - 0.05, 0.0), (t43w + 0.30, P20), (t43s - 0.05, G20)]))
    b30 = add(GrainBin(X30, BB3, 340, PPL, 232.0, tB, bands=BAND,
                       put=[(tB, 0.0), (t44h - 0.02, 0.0), (t44h + 0.28, P30)],
                       total=[(tB, 0.0), (t44h - 0.02, 0.0), (t44h + 0.28, P30), (t44t - 0.05, G30)]))
    for cx_, (yrs, lab, val, pin) in zip((X10, X20, X30), F.S3B_BINS):
        txt(lab, cx_, BB3 + 95, 80, tB, rgb=FINK, font="head", align="center")
        txt(pin, cx_, BB3 + 180, 72, tB, rgb=FMUTE, align="center")
    txt(F.S3B_BINS[0][2], X10, b10.top_y(23.0) - 40, 90, tB, rgb=FINK, font="fig", align="center")
    land(X20, b20.top_y(79.0) - 45, 96, F.S3B_BINS[1][2], t43s, q_from=L(43), rgb=FINK, align="center")
    ytop30 = b30.top_y(G30)
    add(Slate(X30 - 640, ytop30 + 20, 760, 170, t44h, [(F.S3B_BINS[2][2], 100, "fig", ACC, t44t)], pad=50, gap=1.0,
              align="center", qmark=True))
    add(Arrow((X30 - 250, ytop30 + 20), (X30 - 190, ytop30 + 20), t44t + 0.1, dur=0.25, width=12, head=40, rgb=ACC))
    # the legend (right, middle): under the caption band when the camera is at the top
    for k, (rgb, lab) in enumerate(((JUTE, F.S3B_LEGEND[0]), (GRAIN, F.S3B_LEGEND[1]))):
        ly = y - 30 + 100 * k
        add(Rule((x + 700, ly - 22), (x + 770, ly - 22), tB, dur=0.01, width=40, rgb=rgb))
        txt(lab, x + 800, ly, 72, tB, rgb=FMUTE)
    txt(F.S3B_SCALE, x + 700, y + 190, 76, tB, rgb=FINK, font="head")
    # the top (seen when the camera has climbed): 3× / 11×, the 20-year level, the bracket on the last ten years
    va, vb = F.S3B_ADD[2].split(" IN ")
    add(Slate(x + 1245, y - 1360, 1150, 1000, t44h, [
        (F.S3B_X3, 100, "head", FINK, t44r),
        (F.S3B_X11, 100, "head", ACC, t44e),
        (F.S3B_X_SUB[0], 72, "condb", FMUTE, t44e + 0.2),
        (F.S3B_X_SUB[1], 72, "condb", FMUTE, t44e + 0.2),
        (F.S3B_ADD[0], 84, "head", FINK, t45m),
        (F.S3B_ADD[1], 96, "fig", ACC, t45m),
        (va, 72, "condb", FMUTE, t45w),
        ("IN " + vb, 72, "condb", FMUTE, t45w)], pad=70, gap=1.34, qmark=True))
    y20 = b20.top_y(G20)
    add(Rule((X20 + 200, y20), (X30 - 200, y20), t45f - 0.1, dur=0.3, width=10, rgb=FINK, dash=(30, 22)))
    BRX = X30 + 235
    add(Bracket(y20 - 4, b30.top_y(G30) + 4, BRX, t45m - 0.15, tick=-40, width=14, rgb=ACC, vertical=True))
    # the camera: the station; on "Thirty" it climbs the 30-year bin as the wheat runs off the top, and holds at the top
    top_c = y - 1040
    hold(L(43) + 0.40, t44h - 0.05, x, y, light=(x - 250, y))
    ctx.frame(t44h + 0.45, x + 8, y - 480, zoom=Z + 0.002, strength=0.22, light=(X30, y - 600))
    ctx.frame(t44t + 0.35, x + 10, top_c, zoom=Z + 0.004, strength=0.22, light=(X30, y - 1300))
    ctx.frame(E(44) - 0.05, x + 14, top_c + 2, zoom=Z + 0.005, strength=0.22, light=(x + 700, y - 1400))
    ctx.frame(L(45) + 0.30, x + 16, top_c + 4, zoom=Z + 0.005, strength=0.22, light=(BRX, y - 1000))
    ctx.frame(E(45) - 0.10, x + 20, top_c + 6, zoom=Z + 0.006, strength=0.22, light=(BRX, y - 1000))

    # ======================================================================== 3C · START LATER · ALL STOP AT 60 (lines 46-48)
    x, y = ctx.st(3, 2)
    tC = L(46) - 0.8
    chalk(F.S3C_HEAD, x - 1830, y - 700, 104, tC, lit_t=L(46) + 0.1, ghost=True, font="head", align="left")
    illus(x - 1830, y - 615, tC)
    X0 = x - 1300                                             # the bins' base (₹0), lying along the aisle, growing RIGHT
    ROWS = (y - 290, y + 110, y + 510)
    words = ((W(46, "thirty"), W(46, "two")), (W(47, "thirty-five"), W(47, "one")), (W(47, "forty"), W(47, "seventy-six")))
    ends = []
    for (age, lab, yrs, val, pin), ry, (tw_, tv_) in zip(F.S3C_ROWS, ROWS, words):
        put_l, tot_l = lakhs(F.SIP * 12 * (60 - age)), lakhs(F.late[age])
        top_l = tot_l + 6.0
        gb = GrainBin(X0, ry, 280, PPL, top_l, tC, bands=BAND, pour=False,
                      put=[(tC, 0.0), (tw_ + 0.02, 0.0), (tw_ + 0.35, put_l)],
                      total=[(tC, 0.0), (tw_ + 0.02, 0.0), (tw_ + 0.35, put_l), (tv_ - 0.05, tot_l)])
        add(Turned(gb, X0, ry, 90))
        xe = X0 + tot_l * PPL
        ends.append(xe)
        txt(lab, x - 1830, ry + 10, 84, tw_, rgb=FINK, font="head")
        txt(yrs, x - 1830, ry + 95, 72, tw_ + 0.1, rgb=FMUTE)
        land(xe + 70, ry + 35, 100, val, tv_, q_from=tw_, rgb=FINK)
        txt(pin, xe + 70, ry + 120, 72, tv_ + 0.2, rgb=FMUTE)
    # line 48: the 40-60 bin stretched (dashed) to the 30-60 bin's length: the monthly sum that would take
    t48c, t48t = W(48, "Catching"), W(48, "thirty")
    ry3 = ROWS[2]
    xa, xb = ends[2] + 40, ends[0]
    for (p0, p1) in (((xa, ry3 - 150), (xb, ry3 - 150)), ((xa, ry3 + 150), (xb, ry3 + 150)), ((xb, ry3 - 150), (xb, ry3 + 150))):
        add(Rule(p0, p1, t48c + 0.05, dur=0.5, width=9, rgb=FINK, dash=(30, 22)))
    land(xb + 70, ry3 - 40, 90, F.S3C_CATCH[0], t48t, q_from=t48c, rgb=ACC)
    txt(F.S3C_CATCH[1], xb + 70, ry3 + 50, 72, t48t + 0.15, rgb=FMUTE)
    txt(F.S3C_CATCH[2], xb - 30, ry3 - 60, 72, t48t + 0.15, rgb=FMUTE, align="right")
    hold(L(46) + 0.35, E(46) - 0.10, x + 20, y, light=(x - 300, ROWS[0]))
    hold(L(47) + 0.30, E(47) - 0.10, x, y + 10, light=(x - 500, ROWS[1]))
    hold(L(48) + 0.30, E(48) - 0.05, x - 20, y + 15, light=(x + 500, ROWS[2]))

    # ======================================================================== 3D · A YEARLY STEP-UP (lines 49-50)
    x, y = ctx.st(3, 3)
    tD = L(49) - 0.8
    t49f = W(49, "five")
    t50n, t50o = W(50, "thirty-nine"), W(50, "one")
    chalk(F.S3D_HEAD, x - 1830, y - 700, 104, tD, lit_t=L(49) + 0.1, ghost=True, font="head", align="left")
    illus(x - 1830, y - 615, tD)
    sacks = []
    for k, pay in enumerate(F.S3D_PAY):                       # one sack a year, its AREA true to that year's monthly sum
        f = math.sqrt(pay / F.SIP)
        row, col = divmod(k, 10)
        sacks.append((x - 1700 + 185 * col, (y - 270, y + 190)[row], 110 * f, 130 * f, t49f + 0.05 + 0.085 * k))
    add(SizedSacks(sacks, tD, lit=(t49f + 0.05 + 0.085 * 19 + 0.3, (0, 19))))
    txt(F.S3D_FIRST, x - 1830, y - 110, 72, t49f + 0.1, rgb=FMUTE)
    txt(F.S3D_LAST, sacks[19][0] + 90, y + 350, 72, sacks[19][4] + 0.2, rgb=FMUTE, align="right")
    txt(F.S3D_NOTE, x - 1830, y + 470, 72, tD, rgb=FMUTE)
    XF, XS, BB4, AX4 = x + 760, x + 1400, y + 450, x + 500
    axis(AX4, BB4, 112.0, F.S3D_TICKS, tD, XS + 200)
    add(GrainBin(XF, BB4, 360, PPL, 80.0, tD, bands=BAND, put=[(tD, P20)], total=[(tD, G20)], sfx=False))
    sb = add(GrainBin(XS, BB4, 360, PPL, 112.0, tD, bands=None,
                      put=[(tD, 0.0), (t50n - 0.60, 0.0), (t50n - 0.05, lakhs(F.STEP5[1]))],
                      total=[(tD, 0.0), (t50n - 0.60, 0.0), (t50n - 0.05, lakhs(F.STEP5[1])), (t50o - 0.70, lakhs(F.STEP5[1])),
                             (t50o - 0.05, lakhs(F.STEP5[0]))]))
    txt(F.S3D_FLAT[2], XF, BB4 - 80 * PPL - 45, 96, tD, rgb=FINK, font="fig", align="center")
    land(XS, sb.top_y(112.0) - 45, 96, F.S3D_STEP[2], t50o, q_from=L(50), rgb=ACC, align="center")
    txt(F.S3D_FLAT[0], XF, BB4 + 95, 76, tD, rgb=FINK, font="head", align="center")
    txt(F.S3D_FLAT[1], XF, BB4 + 180, 72, tD, rgb=FMUTE, align="center")
    chalk(F.S3D_STEP[0], XS, BB4 + 95, 76, tD, lit_t=t49f, ghost=False, font="head", align="center", rgb=ACC)
    txt(F.S3D_STEP[1], XS, BB4 + 180, 72, t50n, rgb=FINK, align="center")
    txt(F.S3D_YRS, (XF + XS) / 2, BB4 + 270, 72, tD, rgb=FMUTE, align="center")
    hold(L(49) + 0.35, E(49) - 0.10, x - 20, y, light=(x - 800, y))
    hold(L(50) + 0.30, E(50) - 0.10, x + 30, y + 5, light=(x + 1100, y - 100))

    # ======================================================================== 3E · OTHER RATES, OTHER NUMBERS (lines 51-52)
    x, y = ctx.st(3, 4)
    tE = L(51) - 0.8
    chalk(F.S3E_HEAD, x - 1830, y - 700, 104, tE, lit_t=L(51) + 0.1, ghost=True, font="head", align="left")
    illus(x - 1830, y - 615, tE)
    t51e, t51t, t51m = W(51, "eight"), W(51, "twelve"), W(51, "moves")
    t52f = W(52, "fixed")
    XB5, BB5, AX5 = x - 1100, y + 560, x - 1370
    axis(AX5, BB5, 103.0, [F.S3D_TICKS[0], F.S3D_TICKS[1]], tE, XB5 + 200, zero_dy=-10.0)
    gb5 = add(GrainBin(XB5, BB5, 360, PPL, 103.0, tE, bands=BAND, put=[(tE, P20)], total=[(tE, G20)], sfx=False))
    txt(F.S3E_MAIN[1], XB5 + 240, gb5.top_y(G20) + 30, 90, tE, rgb=FINK, font="fig")
    for (r_, lab, lv), tt in zip(F.S3E_GHOST, (t51e, t51t)):        # faint marks only: no rupee figure for 8% or 12%
        yy = gb5.top_y(lv)
        add(Rule((XB5 - 215, yy), (XB5 + 215, yy), tt, dur=0.3, width=9, rgb=FAINT, dash=(26, 18)))
        txt(lab, XB5 + 240, yy + 26, 72, tt, rgb=FAINT)
    txt(F.S3E_MAIN[0], XB5, BB5 + 108, 80, tE, rgb=FINK, font="head", align="center")     # (review) 16+ px from "₹0"
    txt(F.S3E_NOTE, XB5 - 230, BB5 + 188, 72, t51t + 0.2, rgb=FMUTE)
    ch_ = RecCard.need_h(len(F.S3E_CARD), size=76, hs=72)
    add(RecCard(x + 760, y + 60, 2100, ch_, tE, F.S3E_CARD, header=F.S3E_CARD_HEAD, footer=F.S3E_CARD_FOOT, size=76,
                hi=[(0, t52f - 0.1), (1, t52f + 0.3)], align="left", rot=0.5))
    hold(L(51) + 0.35, E(51) - 0.10, x - 30, y, light=(x - 1100, y - 100))
    hold(L(52) + 0.30, E(52) - 0.15, x + 30, y + 5, light=(x + 700, y))

    # ======================================================================== 3F · THE SAME 10%, EVERY YEAR? (line 53)
    x, y = ctx.st(3, 5)
    tF = L(53) - 0.8
    chalk(F.S3F_HEAD, x - 1830, y - 700, 104, tF, lit_t=L(53) + 0.1, ghost=True, font="head", align="left")
    illus(x - 1830, y - 615, tF)
    t53n, t53r = W(53, "nobody"), W(53, "real")
    for j in range(10):
        add(GrainHeap(x - 1500 + 330 * j, y - 80, 118, tF, grow_t=tF, dur=0.01, sfx=False))
    txt(F.S3F_ROW, x, y + 160, 80, tF, rgb=FMUTE, font="head", align="center")
    add(Rule((x - 1700, y + 30), (x + 1700, y - 190), t53n + 0.12, dur=0.35, width=20, rgb=ACC, sfx=True))
    add(Flash(x, y - 80, 3500, 420, t53n + 0.12, shake=False, flash=0.08, sfx=False))
    txt(F.S3F_REAL, x, y + 330, 84, t53r, rgb=FINK, font="head", align="center")
    txt(F.S3F_NEXT, x + 200, y + 640, 80, t53r - 0.1, rgb=ACC, font="head")
    nw = tw(F.S3F_NEXT, 80, "head")
    add(Arrow((x + 200 + nw + 40, y + 612), (x + 200 + nw + 300, y + 612), t53r + 0.1, dur=0.35, width=16, head=60, rgb=ACC))
    hold(L(53) + 0.05, E(53) - 0.15, x, y + 10, light=(x, y))   # (arrives early: the strike lands on "nobody")
    add(Veil(ctx.board, x - 1900, y - 860, x + 1900, y + 840, E(53) + 0.1, strength=0.30))
