"""Chapter III · NOMINAL VS REAL (lines 41-54; row 3, y = 6,000, running RIGHT; stations 3A..3F at x = 0 ... 27,000).

3A (41-42) THE SALARIED AVERAGE, 2022-2024 (PLFS Annual Report 2025, Statement 11; ₹ / MONTH, 1D's month page): three columns
           on one scale from ₹0, laid out as empty slots with "?" blocks; 2022 rises and ₹19,316 lands on "nineteen"; 2023
           (₹20,408, not spoken) and 2024 rise, ₹21,455 lands on "twenty-one"; the index under each (= 100 / 105.7 / 111.1,
           COMPUTED); on "eleven" a dashed line at 2022's height, a bracket to 2024's and +11.1% (2022 TO 2024 · COMPUTED);
           2022-2024: SAME SURVEY DESIGN.
3B (43-47) PAY VS PRICES · INDEX, 2022 = 100 (chapter III's revealing move): the pay line (blue) is drawn between the known
           yearly points only (straight segments); the price line (MoSPI CPI, calendar-year averages, white) draws on over
           "consumer price index" and +10.9% lands on "ten": the two lie on top of each other. Line 44: the camera pushes in on
           2024 and a loupe (× 6) shows the hair's gap; REAL +0.2% (COMPUTED) on "zero". Line 45: the camera pulls back; the
           2025 column is hatched (2025 · NEW SURVEY DESIGN); the 2025 segments draw DASHED: pay +5.8% on "five point", prices
           +2.2% on "two point"; OCT 2025 · PRICES +0.25% ON OCT 2024 on "quarter". Line 46: REAL +3.5% IN 2025 (COMPUTED) on
           "three". Line 47: the hatch flares on "design"; NOT STRICTLY COMPARABLE stamped on "comparable".
3C (48)    2022'S PAY AT 2025 PRICES: three bars on one scale from ₹0 (₹ / MONTH): 2022 as paid ₹19,316; the same pay at 2025
           prices, its price part hatched, ₹21,889 (COMPUTED, with its CPI inputs) on "twenty-one"; 2025 as paid ₹22,699 (NEW
           DESIGN · NOT STRICTLY COMPARABLE); on "most" its price part is hatched and the real part lit yellow.
3D (49-51) SIX YEARS ON · AFTER PRICES (PLFS 2017-18 and 2023-24, Jul-Sep quarters, old design, rural and urban separately,
           each deflated by its own CPI; every change COMPUTED with its nominal inputs): three panels, three measures (never
           one scale of rupees): salaried +0.4% / +1.7% (ROUGHLY FLAT on "roughly"), self-employed −1.7% / −4.1% (SLIGHTLY DOWN
           on "slipped"), casual +22.4% / +21.7% on "twenty-two" (UP ≈ 22% · A LOW BASE on "low": ₹232 -> ₹387, ₹294 -> ₹497 a
           day).
3E (52)    The IHD-ILO sentence on a RECREATION card (exact words, MAR 2024), marked on "real"; a rail of years 2012-2025 with
           the three looks: the report's 2012-22 (lit on "report"), the older survey's two quarters, the calendar years 2022-2025.
3F (53-54) ANSWER C: 3B's chart small (the near-touch ringed on "Barely", the 2025 parting on "twenty-five"); a NEW ticket C
           punched on "Barely" (C · ANSWERED / 2022-24: REAL +0.2% · 2025: +3.5%); NEXT: IV · WHAT MOVES EARNINGS and the
           yellow arrow out RIGHT; the station sinks back.
Facts from ctx.F only (the FILM BLOCK and the STAGE-2 BLOCK); every figure lands at once on its word ("?" before, or hidden).
"""
import kit
from engine import Stamp

from items import (ACC, CAS, FINK, GHOST, INK, ON_ACC, SAL, SE, Arrow, Dot, Hatch, Inlay, LitTxt, Loupe, MonthPage,
                   PaintBlock, PBar, RecCard, Ring, Rule, Slip, Ticket, VBracket, Veil, BoxMark)

NOTE = (222, 220, 210)
Q_ON_ACC = (44, 36, 8)
PRICE = (240, 238, 230)            # the price line: white paint (not a world's colour)
STAMP_INK = (60, 40, 150)
WRGB = dict(sal=SAL, se=SE, cas=CAS)


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    Z = 0.9105
    res = doc.res()

    def hold(t_a, t_b, x, y, z=Z, dz=0.012, light=None, strength=0.22, radius=None):
        """two keys (a slow drift in) that hold a station from t_a to t_b (odd rows drift RIGHT)"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light, radius=radius)
        if t_b - t_a > 0.15:
            ctx.frame(t_b, x + 8, y + 4, zoom=z + dz, strength=strength, light=light, radius=radius)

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
        return add(ctx.Land(x, y, size, 1.0, t, fmt=lambda v, s=text: s, align=align, rgb=rgb, font=font,
                            spin_from=q_from, **k))

    def block(x, y, text, t, q_from, size=110, pad=90, h=None, t_block=None):
        """a key figure on a yellow painted block (laid out from q_from: '?' until its word)"""
        w = kit.text_width(res, text, size, "fig", 0.0) + pad
        add(PaintBlock(x, y, w, h or size * 1.45, t_block if t_block is not None else q_from, dur=0.3))
        land(x, y + size * 0.34, size, text, t, q_from=q_from, rgb=ON_ACC, align="center", spin_rgb=(110, 90, 20),
             accent=Q_ON_ACC)
        return w

    # ======================================================================== 3A · THE SALARIED AVERAGE, 2022-2024 (lines 41-42)
    x, y = ctx.st(3, 0)
    tA = L(41) - 0.8
    t41s, t41n = W(41, "salaried"), W(41, "nineteen")
    t42y, t42n, t42e = W(42, "twenty-four"), W(42, "twenty-one"), W(42, "eleven")
    inlay(F.S3A_HEAD, x - 1830, y - 700, 96, tA, lit_t=t41s, ghost=True, font="head", worn=True)
    add(MonthPage(x - 1550, y - 330, 540, 380, tA, lit_t=tA, rgb=SAL, sfx=False))
    txt(F.S3A_MONTH[1], x - 1830, y - 66, 64, tA)
    inlay(F.S3A_SPAN[0], x - 1830, y + 200, 76, tA, lit_t=L(42) + 0.2, ghost=True, font="head", rgb=FINK)
    inlay(F.S3A_SPAN[1], x - 1830, y + 285, 76, tA, lit_t=L(42) + 0.2, ghost=True, font="head", rgb=FINK)
    SA = 0.040                                                    # world px per rupee (one scale, from ₹0)
    BA = y + 420
    CXS = [x - 380, x + 320, x + 1020]
    CW = 380.0
    t_col = [t41n - 0.45, L(42) + 0.05, t42n - 0.45]
    t_val = [t41n, L(42) + 0.40, t42n]
    # the axis from ₹0 (left) and faint grid lines
    AXX = x - 700
    add(Rule((AXX, BA), (AXX, BA - 25_000 * SA), tA, dur=0.01, width=6, rgb=(210, 208, 198)))
    add(Rule((AXX, BA), (CXS[-1] + CW / 2 + 60, BA), tA, dur=0.01, width=8, rgb=(210, 208, 198)))
    for v_, s_ in F.S3A_TICKS:
        add(Rule((AXX - 26, BA - v_ * SA), (AXX, BA - v_ * SA), tA, dur=0.01, width=6, rgb=(210, 208, 198)))
        txt(s_, AXX - 40, BA - v_ * SA + 22, 64, tA, align="right")
    for k, (yr, v, s, idx) in enumerate(F.S3A_COLS):
        cx = CXS[k]
        add(PBar(cx, BA, v * SA, CW, t_col[k], rgb=SAL, dur=0.4, vertical=True, lane=25_000 * SA * 0.98,
                 lane_early=t_col[k] - tA))
        top = BA - v * SA
        block(cx, top - 100, s, t_val[k], tA + 0.1 * k, size=96, pad=80, h=136)
        inlay(yr, cx, BA + 92, 90, tA, lit_t=(W(41, "twenty") if k == 0 else t42y if k == 2 else L(42)), ghost=True,
              font="head", rgb=FINK, align="center")
        inlay(idx, cx, BA + 170, 70, t_val[k] - 0.2, lit_t=t_val[k] + 0.15, font="condb", rgb=NOTE, align="center")
    txt(F.S3A_IDX, x - 1830, BA + 170, 64, t41n + 0.15)
    # line 42: +11.1% (a dashed line at 2022's height, a bracket up to 2024's)
    y22, y24 = BA - F.S3A_COLS[0][1] * SA, BA - F.S3A_COLS[2][1] * SA
    add(Rule((CXS[0] + CW / 2 + 10, y22), (CXS[2] + CW / 2 + 60, y22), t42e - 0.25, dur=0.4, width=10, rgb=ACC, dash=(30, 20)))
    add(VBracket(CXS[2] + CW / 2 + 70, y22, y24, t42e - 0.05, tick=-30, width=10))
    land(CXS[2] + CW / 2 + 110, y22 - 20, 120, F.S3A_UP, t42e, rgb=ACC)
    inlay(F.S3A_UP_SUB[0], CXS[2] + CW / 2 + 116, y22 + 60, 64, t42e - 0.1, lit_t=t42e + 0.15, font="condb", rgb=FINK)
    inlay(F.S3A_UP_SUB[1], CXS[2] + CW / 2 + 116, y22 + 132, 64, t42e - 0.1, lit_t=t42e + 0.2, font="condb", rgb=NOTE)
    txt(F.SRC_PAY, x - 1830, y + 706, 64, tA + 0.2)
    hold(L(41) + 0.40, E(41), x, y, light=(x - 400, y))
    ctx.frame(L(42) + 0.30, x + 8, y + 4, zoom=Z + 0.006, light=(x + 700, y - 100))
    ctx.frame(t42e + 0.3, x + 14, y + 6, zoom=Z + 0.010, light=(x + 900, y - 300))
    ctx.frame(E(42) - 0.15, x + 20, y + 8, zoom=Z + 0.012, light=(x + 700, y - 200))

    # ======================================================================== 3B · PAY VS PRICES, ONE INDEX (lines 43-47)
    x, y = ctx.st(3, 1)
    tB = L(43) - 0.8
    YRS = F.YEARS
    XY = {yr: x - 1150 + 800 * k for k, yr in enumerate(YRS)}
    Yv = lambda v: y + 400 - (v - 100) * 50                       # noqa: E731
    t43c, t43i, t43r, t43t = W(43, "consumer"), W(43, "index"), W(43, "rose"), W(43, "ten")
    t44z = W(44, "zero")
    t45y, t45p, t45f = W(45, "twenty-five"), W(45, "pay"), W(45, "five point")
    t45c, t45t, t45q = W(45, "prices"), W(45, "two point"), W(45, "quarter")
    t46t = W(46, "three")
    t47d, t47c = W(47, "design"), W(47, "comparable")
    inlay(F.S3B_HEAD.split(" · ")[0], x, y - 700, 100, tB, lit_t=L(43) + 0.1, ghost=True, font="head", worn=True, align="center")
    txt(F.S3B_HEAD.split(" · ")[1], x, y - 622, 66, tB, align="center")
    for v_, s_ in F.S3B_TICKS:
        add(Rule((x - 1440, Yv(v_)), (x + 1400, Yv(v_)), tB, dur=0.01, width=4, rgb=(150, 152, 150), dash=(24, 30)))
        txt(s_, x - 1500, Yv(v_) + 24, 70, tB, align="right", font="head", rgb=NOTE)
    for yr in YRS:
        inlay(str(yr), XY[yr], y + 492, 84, tB, lit_t=(t45y if yr == 2025 else tB + 0.1), ghost=True, font="head", rgb=FINK,
              align="center")
    # the 2025 column: hatched from "twenty twenty-five" (new survey design); it flares on "design" (line 47)
    add(Hatch(XY[2024] + 40, Yv(120) - 20, XY[2025] + 150, Yv(100) + 30, t45y - 0.1, rgb=FINK, alpha=0.16, pulse_t=t47d - 0.1))
    inlay(F.S3B_NEW, XY[2025], y + 566, 64, t45y - 0.1, lit_t=t45y + 0.1, font="condb", rgb=ACC, align="center")
    # the lines: straight segments between the known yearly points only
    pts_p = {yr: (XY[yr], Yv(F.PAY_IDX[yr])) for yr in YRS}
    pts_c = {yr: (XY[yr], Yv(F.CPI_IDX[yr])) for yr in YRS}
    t_pay = [tB + 0.25, tB + 0.55, t45p - 0.1]                  # pay: known from 3A; 2025 on "pay"
    t_cpi = [t43c - 0.15, t43i + 0.15, t45c - 0.05]             # prices: over "consumer price index"; 2025 on "prices"
    for k in range(3):
        a_, b_ = YRS[k], YRS[k + 1]
        dash = (46, 26) if b_ == 2025 else None
        add(Rule(pts_p[a_], pts_p[b_], t_pay[k], dur=0.45, width=26, rgb=SAL, dash=dash))
        add(Rule(pts_c[a_], pts_c[b_], t_cpi[k], dur=0.55, width=11, rgb=PRICE, dash=dash))
    for k, yr in enumerate(YRS):
        add(Dot(*pts_p[yr], 24, tB + 0.15 if k == 0 else t_pay[k - 1] + 0.45, rgb=SAL))
        add(Dot(*pts_c[yr], 13, (t43c - 0.15) if k == 0 else t_cpi[k - 1] + 0.55, rgb=PRICE))
    # the 2022-24 labels at the 2024 point (they give way when 2025 is drawn)
    p24, c24 = pts_p[2024], pts_c[2024]
    land(p24[0] + 70, p24[1] - 46, 74, F.S3B_PAY + " " + F.S3B_UP_PAY, tB + 0.9, rgb=SAL, font="head", t_out=t45y - 0.5)
    land(c24[0] + 70, c24[1] + 88, 74, F.S3B_CPI + " " + F.S3B_UP_CPI, t43t, rgb=PRICE, font="head", t_out=t45y - 0.5)
    txt(F.S3B_CPI_SUB, c24[0] + 74, c24[1] + 160, 64, t43t + 0.1, t_out=t45y - 0.5)
    # line 44: push in; the loupe; REAL +0.2% (COMPUTED)
    segs = [(pts_p[2023], pts_p[2024], SAL, 26), (pts_c[2023], pts_c[2024], PRICE, 11)]
    add(Loupe(x + 1110, y - 600, 210, p24[0], (p24[1] + c24[1]) / 2, F.S3B_LOUPE_MAG, segs, L(44) - 0.05,
              t_out=t45y - 0.8, dots=[(p24[0], p24[1], 24, SAL), (c24[0], c24[1], 13, PRICE)]))
    txt(F.S3B_LOUPE, x + 1110, y - 335, 64, L(44) + 0.2, align="center", t_out=t45y - 0.8)
    RLX = x - 390
    land(RLX, y - 500, 110, F.S3B_REAL, t44z, rgb=ACC, align="center")
    inlay(F.S3B_REAL_SUB[0], RLX, y - 428, 64, t44z - 0.1, lit_t=t44z + 0.15, font="condb", rgb=FINK, align="center")
    inlay(F.S3B_REAL_SUB[1], RLX, y - 360, 64, t44z - 0.1, lit_t=t44z + 0.2, font="condb", rgb=NOTE, align="center")
    # line 45: the 2025 segments (dashed) and their changes; OCT 2025
    p25, c25 = pts_p[2025], pts_c[2025]
    land(p25[0] - 300, p25[1] + 40, 90, F.S3B_UP25_PAY, t45f, rgb=FINK, font="head", align="right")
    land(c25[0] - 260, c25[1] + 150, 90, F.S3B_UP25_CPI, t45t, rgb=FINK, font="head", align="right")
    inlay(F.S3B_PAY + " " + F.S3B_PAY_PTS[2025], p25[0] + 60, p25[1] + 26, 74, t45p + 0.3, lit_t=t45p + 0.55, font="head",
          rgb=SAL)
    inlay(F.S3B_CPI + " " + F.S3B_CPI_PTS[2025], c25[0] + 60, c25[1] + 26, 74, t45c + 0.4, lit_t=t45c + 0.6, font="head",
          rgb=PRICE)
    add(Slip(x - 1440, y - 180, 1460, 250, t45q - 0.25, t45q, F.S3B_OCT[0], [F.S3B_OCT[1], F.S3B_OCT[2]], size=84,
             sub_size=64, title_rgb=INK, sub_fonts=["condb", "condb"], title_early=False))
    # line 46: REAL +3.5% IN 2025 (COMPUTED) on a yellow block inside the 2025 column
    block(x + 850, y + 130, F.S3B_REAL25, t46t, t46t - 0.35, size=84, pad=80, h=130)
    inlay(F.S3B_REAL25_SUB[0], x + 850, y + 262, 64, t46t - 0.1, lit_t=t46t + 0.15, font="condb", rgb=FINK, align="center")
    inlay(F.S3B_REAL25_SUB[1], x + 850, y + 334, 64, t46t - 0.1, lit_t=t46t + 0.2, font="condb", rgb=NOTE, align="center")
    # line 47: NOT STRICTLY COMPARABLE, stamped on the 2025 column
    add(Stamp(F.S3B_NOTCOMP, x + 880, y - 20, size=70, rot=-6.0, t_in=t47c - 0.05, rgb=ACC))
    txt(F.S3B_SRC, x - 1830, y + 706, 64, tB + 0.2)
    # the camera: hold; PUSH IN on 2024 for line 44 (the heading centred, nothing cut at the edges); pull back for 2025
    hold(L(43) + 0.40, E(43), x, y, light=(x - 300, y))
    ctx.frame(L(44) + 0.15, x + 200, y - 440, zoom=1.45, strength=0.20, light=(p24[0], p24[1] - 250))
    ctx.frame(E(44) - 0.10, x + 210, y - 436, zoom=1.46, strength=0.20, light=(p24[0], p24[1] - 250))
    ctx.frame(L(45) + 0.55, x + 6, y + 4, zoom=Z + 0.004, light=(x + 800, y - 200))
    ctx.frame(t45q + 0.3, x + 10, y + 6, zoom=Z + 0.006, light=(x - 200, y - 300))
    ctx.frame(L(46) + 0.30, x + 14, y + 8, zoom=Z + 0.008, light=(x + 850, y + 100))
    ctx.frame(L(47) + 0.30, x + 18, y + 10, zoom=Z + 0.010, light=(x + 850, y - 100))
    ctx.frame(E(47) - 0.15, x + 22, y + 12, zoom=Z + 0.012, light=(x + 700, y))

    # ======================================================================== 3C · 2022'S PAY AT 2025 PRICES (line 48)
    x, y = ctx.st(3, 2)
    tC = L(48) - 0.7
    t48w, t48t, t48m = W(48, "worth"), W(48, "twenty-one"), W(48, "most")
    inlay(F.S3C_HEAD, x - 1830, y - 700, 96, tC, lit_t=tC + 0.1, font="head", worn=True)
    SCc = 2800.0 / F.r25["p"]
    XC = x - 1700
    RYc = [y - 430, y - 110, y + 230]
    vals = [F.r22["p"], F.salary_2022_in_2025_rupees, F.r25["p"]]
    labs = [r_[0] for r_ in F.S3C_ROWS]
    l22, l25p, l25 = (v_ * SCc for v_ in vals)
    for k in range(3):
        inlay(labs[k], XC, RYc[k] - 92, 76, tC, lit_t=tC + 0.1, font="head", rgb=FINK)
    add(PBar(XC, RYc[0], l22, 130, tC, rgb=SAL, dur=0.3))
    add(PBar(XC, RYc[1], l22, 130, tC + 0.1, rgb=SAL, dur=0.3, ext=(l25p - l22, t48w - 0.2, 0.45), rgb2=FINK))
    add(PBar(XC, RYc[2], l25, 130, tC + 0.2, rgb=SAL, dur=0.3))
    txt(F.S3C_ROWS[0][1], XC + l22 + 40, RYc[0] + 30, 90, tC + 0.3, rgb=FINK, font="fig")
    txt(F.S3C_ROWS[2][1], XC + l25 + 40, RYc[2] + 30, 90, tC + 0.5, rgb=FINK, font="fig")
    wq = kit.text_width(res, F.S3C_ROWS[1][1], 96, "fig", 0.0) + 80
    block(XC + l25p + 40 + wq / 2, RYc[1], F.S3C_ROWS[1][1], t48t, tC + 0.3, size=96, pad=80, h=140)
    txt(F.S3C_CALC, XC, RYc[1] + 125, 64, t48t + 0.1)
    txt(F.S3C_NEW, XC + kit.text_width(res, labs[2], 76, "head", 0.03) + 60, RYc[2] - 92, 64, tC + 0.2, rgb=NOTE)
    # guides: 2022's pay and its value at 2025 prices, down through the rows
    add(Rule((XC + l22, RYc[0] + 70), (XC + l22, RYc[2] + 75), tC + 0.3, dur=0.4, width=6, rgb=(210, 208, 198), dash=(18, 14)))
    add(Rule((XC + l25p, RYc[1] + 70), (XC + l25p, RYc[2] + 75), t48t + 0.2, dur=0.4, width=6, rgb=ACC, dash=(18, 14)))
    # "most of the rise was prices": the 2025 bar's price part hatched, its real part yellow
    add(Hatch(XC + l22, RYc[2] - 65, XC + l25p, RYc[2] + 65, t48m - 0.1, rgb=FINK, alpha=0.55, step=34, width=9, outline=False,
              z=40))
    add(PBar(XC + l25p, RYc[2], l25 - l25p, 130, t48m + 0.1, rgb=ACC, dur=0.3, z=41))
    inlay(F.S3C_PARTS[0], XC + (l22 + l25p) / 2, RYc[2] + 150, 70, t48m - 0.1, lit_t=t48m + 0.05, font="head", rgb=FINK,
          align="center")
    inlay(F.S3C_PARTS[1], XC + l25p + 30, RYc[2] + 235, 70, t48m + 0.1, lit_t=t48m + 0.25, font="head", rgb=ACC)
    add(Rule((XC + (l25p + l25) / 2, RYc[2] + 70), (XC + (l25p + l25) / 2, RYc[2] + 180), t48m + 0.15, dur=0.2, width=6,
             rgb=ACC))
    AXc = RYc[2] + 300
    add(Rule((XC, AXc), (XC + l25 + 40, AXc), tC, dur=0.01, width=6, rgb=(210, 208, 198)))
    for v_, s_ in F.S3C_TICKS:
        add(Rule((XC + v_ * SCc, AXc), (XC + v_ * SCc, AXc + 24), tC, dur=0.01, width=6, rgb=(210, 208, 198)))
        txt(s_, XC + v_ * SCc, AXc + 84, 64, tC, align="center")
    txt(F.S3C_NOTE, x - 1830, y + 706, 64, tC + 0.2)
    hold(L(48) + 0.40, t48w - 0.2, x, y, light=(x - 300, y - 200))
    ctx.frame(t48t + 0.4, x + 12, y + 6, zoom=Z + 0.006, light=(x + 700, y - 100))
    ctx.frame(t48m + 0.2, x + 16, y + 8, zoom=Z + 0.010, light=(x + 700, y + 200))
    ctx.frame(E(48) - 0.15, x + 20, y + 10, zoom=Z + 0.012, light=(x + 600, y + 150))

    # ======================================================================== 3D · SIX YEARS ON, AFTER PRICES (lines 49-51)
    x, y = ctx.st(3, 3)
    tD = L(49) - 0.7
    t49s = W(49, "same")
    t50s, t50r, t50e, t50l = W(50, "salaried"), W(50, "roughly"), W(50, "self"), W(50, "slipped")
    t51t, t51l = W(51, "twenty-two"), W(51, "low")
    inlay(F.S3D_HEAD, x - 1830, y - 700, 96, tD, lit_t=tD + 0.1, font="head", worn=True)
    lit(F.S3D_SUB, x - 1830, y - 622, 64, tD, t49s - 0.1, rgb=NOTE)
    PCX = [x - 1240, x, x + 1240]
    PW = 1140.0
    Z0 = y + 150
    SP = 16.0                                                     # world px per percentage point (the same in each panel)
    t_bar = dict(sal=t50s - 0.1, se=t50e - 0.05, cas=t51t - 0.35)
    t_val = dict(sal=t50s + 0.25, se=t50e + 0.3, cas=t51t)
    t_ver = dict(sal=t50r, se=t50l, cas=t51l)
    for pc, P in zip(PCX, F.S3D_PANELS):
        kk = P["key"]; rgb = WRGB[kk]
        inlay(P["name"], pc, y - 510, 74, tD, lit_t=tD + 0.2, ghost=True, font="head", rgb=rgb, align="center")
        txt(P["measure"], pc, y - 444, 64, tD, align="center")
        add(Rule((pc - PW / 2 + 30, Z0), (pc + PW / 2 - 30, Z0), tD, dur=0.3, width=8, rgb=(210, 208, 198)))
        inlay(F.S3D_VERDICT[kk], pc, y - 360, 74, t_ver[kk] - 0.25, lit_t=t_ver[kk], font="head", rgb=ACC, align="center")
        for j, b in enumerate(P["bars"]):
            bx = pc + (-270 if j == 0 else 270)
            L_ = b["real"] * SP
            add(PBar(bx, Z0, L_, 250, t_bar[kk] + 0.12 * j, rgb=rgb, dur=0.5 if kk == "cas" else 0.35, vertical=True))
            yl = Z0 - L_ - 30 if L_ >= 0 else Z0 - L_ + 96
            land(bx, yl, 96, b["lab"], t_val[kk] + 0.05 * j, q_from=tD, rgb=FINK, align="center", spin_rgb=(150, 152, 150))
            inlay(b["area"], bx, y + 392, 70, tD, lit_t=tD + 0.3, ghost=True, font="head", rgb=FINK, align="center")
            inlay(b["y17"], bx, y + 462, 64, t_val[kk] - 0.2, lit_t=t_val[kk] + 0.1, font="condb", rgb=NOTE, align="center")
            inlay(b["y23"], bx, y + 532, 64, t_val[kk] - 0.2, lit_t=t_val[kk] + 0.15, font="condb", rgb=NOTE, align="center")
    # the casual pair: the low base, boxed on "low"
    add(BoxMark(PCX[2] - PW / 2 + 20, y + 410, PCX[2] + PW / 2 - 20, y + 560, t51l - 0.05, width=10))
    txt(F.S3D_SRC, x - 1830, y + 636, 64, tD + 0.2)
    txt(F.S3D_CPI, x - 1830, y + 708, 64, tD + 0.2)
    hold(L(49) + 0.40, E(49), x, y, light=(x, y - 400))
    ctx.frame(L(50) + 0.30, x + 8, y + 4, zoom=Z + 0.006, light=(x - 1240, y))
    ctx.frame(t50e + 0.2, x + 12, y + 6, zoom=Z + 0.008, light=(x, y))
    ctx.frame(L(51) + 0.25, x + 16, y + 8, zoom=Z + 0.010, light=(x + 1240, y - 100))
    ctx.frame(E(51) - 0.15, x + 20, y + 10, zoom=Z + 0.012, light=(x + 1240, y + 200))

    # ======================================================================== 3E · THE IHD-ILO FINDING; THREE LOOKS (line 52)
    x, y = ctx.st(3, 4)
    tE = L(52) - 0.6
    t52p, t52r = W(52, "report"), W(52, "real")
    hc = RecCard.need_h(len(F.S3E_CARD), 80, header=True, hs=66)
    add(RecCard(x, y - 790 + hc / 2, 3300, hc, tE, F.S3E_CARD, header=F.S3E_CARD_HEAD, footer=F.RECREATION, size=80,
                header_size=66, hi=[(1, t52r - 0.05)]))
    top2 = y - 790 + hc + 70
    inlay(F.S3E_HEAD, x - 1830, top2 + 70, 80, tE, lit_t=t52p, ghost=True, font="head", rgb=FINK)
    X0y, PYR = x - 1620, 240.0
    Xy = lambda v: X0y + (v - F.S3E_YEARS[0]) * PYR              # noqa: E731
    RAIL = top2 + 150
    add(Rule((Xy(F.S3E_YEARS[0]), RAIL), (Xy(F.S3E_YEARS[-1] + 1), RAIL), tE, dur=0.01, width=10, rgb=(210, 208, 198)))
    for yr in F.S3E_YEARS:
        add(Rule((Xy(yr), RAIL - 18), (Xy(yr), RAIL + 18), tE, dur=0.01, width=6, rgb=(210, 208, 198)))
        txt(str(yr), Xy(yr + 0.5), RAIL + 80, 64, tE, align="center")
    add(Rule((Xy(F.S3E_YEARS[-1] + 1), RAIL - 18), (Xy(F.S3E_YEARS[-1] + 1), RAIL + 18), tE, dur=0.01, width=6,
             rgb=(210, 208, 198)))
    rows_y = [RAIL + 180, RAIL + 330, RAIL + 480]
    for k, (lab, a_, b_, pts) in enumerate(F.S3E_SPANS):
        yy = rows_y[k]
        rgb = ACC if k == 0 else (190, 190, 182)
        t0_ = t52p - 0.1 if k == 0 else tE
        if pts:
            add(Rule((Xy(a_), yy), (Xy(b_), yy), t0_, dur=0.3, width=6, rgb=rgb, dash=(18, 14)))
            add(Dot(Xy(a_), yy, 22, t0_, rgb=rgb)); add(Dot(Xy(b_), yy, 22, t0_, rgb=rgb))
        else:
            add(PBar(Xy(a_), yy, Xy(b_) - Xy(a_), 40, t0_, rgb=rgb, dur=0.5, sfx=False))
        if k == 2:
            txt(lab, Xy(b_), yy + 80, 64, t0_ + 0.1, rgb=NOTE, align="right")
        else:
            txt(lab, Xy(a_), yy + 80, 64, t0_ + 0.1, rgb=ACC if k == 0 else NOTE)
    hold(L(52) + 0.40, t52r, x, y, light=(x, y - 450))
    ctx.frame(E(52) - 0.15, x + 16, y + 8, zoom=Z + 0.012, light=(x, y - 250))

    # ======================================================================== 3F · ANSWER C (lines 53-54)
    x, y = ctx.st(3, 5)
    tF = L(53) - 0.7
    t53b, t53u, t53y = W(53, "Barely"), W(53, "until"), W(53, "twenty-five")
    t54m = W(54, "move")
    inlay(F.S3F_HEAD, x - 1830, y - 700, 96, tF, lit_t=tF + 0.1, font="head", worn=True)
    MX = {yr: x - 1700 + 500 * k for k, yr in enumerate(YRS)}
    MYv = lambda v: y + 300 - (v - 100) * 44                       # noqa: E731
    add(Hatch(MX[2024] + 30, MYv(120), MX[2025] + 100, MYv(100) + 20, tF, rgb=FINK, alpha=0.16))
    for yr in YRS:
        txt(str(yr), MX[yr], y + 400, 70, tF, align="center", font="head", rgb=FINK)
    for k in range(3):
        a_, b_ = YRS[k], YRS[k + 1]
        dash = (34, 20) if b_ == 2025 else None
        add(Rule((MX[a_], MYv(F.PAY_IDX[a_])), (MX[b_], MYv(F.PAY_IDX[b_])), tF, dur=0.01, width=20, rgb=SAL, dash=dash, z=50))
        add(Rule((MX[a_], MYv(F.CPI_IDX[a_])), (MX[b_], MYv(F.CPI_IDX[b_])), tF, dur=0.01, width=9, rgb=PRICE, dash=dash, z=51))
    txt(F.S3B_PAY, MX[2025] + 150, MYv(F.PAY_IDX[2025]) + 22, 70, tF, rgb=SAL, font="head")
    txt(F.S3B_CPI, MX[2025] + 150, MYv(F.CPI_IDX[2025]) + 22, 70, tF, rgb=PRICE, font="head")
    add(Ring(MX[2024], MYv(F.PAY_IDX[2024]), 80, t53b - 0.05, width=11))
    add(Ring(MX[2025], (MYv(F.PAY_IDX[2025]) + MYv(F.CPI_IDX[2025])) / 2, 120, t53y - 0.1, width=11, ry=150))
    txt(F.S3F_SUB, x - 1830, y + 480, 64, tF)
    fc = add(Ticket(x + 1080, y - 330, 1500, 390, tF, "C", list(F.LOOPS["C"][:2]), punch_t=t53b - 0.2, size=76))
    inlay(F.ANSWER_C[0], x + 1080, y + 0, 84, t53b + 0.1, lit_t=t53b + 0.3, font="condb", rgb=ACC, align="center")
    inlay(F.ANSWER_C[1], x + 1080, y + 130, 80, t53u, lit_t=t53u + 0.2, font="head", rgb=FINK, align="center")
    inlay(F.S3F_NEXT, x + 330, y + 470, 76, t54m - 0.5, lit_t=t54m - 0.2, font="condb", rgb=FINK)
    add(Arrow((x + 1300, y + 560), (x + 1820, y + 560), t54m + 0.1, dur=0.4, width=14, head=60, rgb=ACC))
    hold(L(53) + 0.40, E(53), x, y, light=(x + 800, y - 250))
    ctx.frame(L(54) + 0.25, x + 10, y + 6, zoom=Z + 0.008, light=(x + 700, y + 300))
    ctx.frame(E(54) - 0.15, x + 16, y + 10, zoom=Z + 0.012, light=(x + 500, y + 300))
    add(Veil(ctx.board, x - 2000, y - 900, x + 2000, y + 840, E(54) + 0.1, strength=0.30))
