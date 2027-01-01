"""Chapter I · A PREMIUM-ONLY MARKET, with the hook (lines 1-22; row 1, pan row 1, running RIGHT; stations 1A..1F at
x = 0 ... 27,000, y = 0).

1A (1-5)   THE HOOK (frame 0, moving): ONE KILO · 1969, two teak troughs on ONE linear price axis (₹0-14 a kilo). From before
           frame 0 a plain clear pouch pours white powder into the left trough as the camera pushes in; it lands at ₹3 on
           "three" (NIRMA'S OWN SITE · OUTLOOK, 2017), tops up to ₹3.50 on "half" (OUTLOOK, 1997 · BUSINESS TODAY; the ₹3 tick
           stays: the price BY SOURCE); line 3: a plain white carton pours the right trough to ₹13 on "thirteen" (CHEAPEST BRAND
           · 1969); line 4: the tall column is ruled into quarters, the first quarter lit rose: ≈ ¼ (23-27%, COMPUTED); line 5:
           CHEAP — AND STILL IN BUSINESS? painted in rose. 1 POUCH = 1 KILO on the salt from frame 0.
1B (6-9)   REAL TERMS: the same kilos on ONE linear axis ₹0-700 (COMPUTED, World Bank CPI for India 1969 -> 2025): the left
           trough fills to ₹160 ("sixty") and ₹186 ("eighty-six"), the carton's to ≈ ₹690 ("adjusted"); a plain white pouch
           fills a third trough to ₹93 on "ninety-three" (WHEEL 1 KG MRP · AS REPORTED 10 NOV 2026); line 8: two dashed copies
           of the ₹93 column stack up along the ₹186 column (≈ 2×, COMPUTED); line 9: the caveat plate lights.
1C (10-14) FOUR OPEN QUESTIONS: four tin plates (A PRICE OR COST? / B THE GIANT'S REPLY? / C SODA ASH IN CALIFORNIA? / D CHEAP:
           DID IT LAST?), pale until their lines; line 14: NEXT: THE MARKET, 1959 – 1969 and the arrow.
1D (15-17) THE MARKET BEFORE 1969: a painted year line 1959 ... 1969; 1959 marked on "fifty-nine" (SURF LAUNCHED · HUL
           CHRONOLOGY); PREMIUM BRANDS ONLY painted along the decade on "premium"; Nirma's own words on a RECREATION card (R1),
           marked on "premium" and "multinationals"; a plain white carton (generic).
1E (18-20) THE FIRST STANDARD · 1968: the BIS foreword on a RECREATION card (R2), marked on "spray"; a generic spray tower draws
           itself on "spray" (line 19: slurry in, powder out), LARGE-SCALE PLANTS on "plants"; line 20: the tin plate SOAP PRICES ·
           CONTROLLED INFORMALLY · 1968 – 1974 · HUL CHRONOLOGY lit on "sixty-eight".
1F (21-22) A SEGMENT LEFT OUT: the Darden case abstract on a RECREATION card (R3), "previously ignored market segment" marked on
           "ignored"; line 22: a generic mixing pan, its paddle turning and the powder heaping on "mixing"; NEXT: II · CHEAP BY
           DESIGN and the arrow out RIGHT.
Facts from ctx.F only; every figure lands at once on its word ("?" before), never rolls. The troughs' fills (pictures) move.
"""
import kit

from items import (ACC, ACC_LT, GHOST, INK, MUTE, Arrow, Copies, Flash, Inlay, MixingPan, Pack, RecCard, Rule, SprayTower,
                   Stencil, TinPlate, Trough, Veil, wrap_words)


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    Z = 0.9105                                               # the station zoom (a 3660 x 1580 box in the safe area)
    res = doc.res()

    def hold(t_a, t_b, x, y, z=Z, dz=0.006, light=None, strength=0.18, radius=None):
        """two keys (a slow drift in) that hold a station from t_a to t_b"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light, radius=radius)
        if t_b - t_a > 0.15:
            ctx.frame(t_b, x + 6, y + 3, zoom=z + dz, strength=strength, light=light, radius=radius)

    def txt(text, x, y, size, t_in, rgb=MUTE, font="condb", align="left", **k):
        return add(kit.Txt(text, x, y, size, t_in, rgb=rgb, font=font, align=align, track=k.pop("track", 0.03), **k))

    def paint_(text, x, y, size, t_in, lit_t=None, align="left", **k):
        return add(Inlay(text, x, y, size, t_in, lit_t=lit_t, align=align, **k))

    def land(x, y, size, text, t, q_from=None, rgb=INK, align="left", font="fig", **k):
        """a fact that lands at once on its word ("?" for each digit from q_from)"""
        return add(ctx.Land(x, y, size, 1.0, t, fmt=lambda v, s=text: s, align=align, rgb=rgb, font=font,
                            spin_from=q_from, spin_rgb=k.pop("spin_rgb", (150, 142, 134)), **k))

    def axis(x_ax, base, ppu, ticks, t_in, right):
        """a painted price axis: the spine, a tick and a faint dashed guide at each value, the labels left of the spine"""
        top = base - ticks[-1][0] * ppu
        add(Rule((x_ax, base + 10), (x_ax, top - 10), t_in, dur=0.01, width=10, rgb=MUTE))
        for v, s in ticks:
            yy = base - v * ppu
            add(Rule((x_ax - 22, yy), (right, yy), t_in, dur=0.01, width=4, rgb=(176, 168, 156), dash=(18, 26)))
            txt(s, x_ax - 40, yy + 26, 76, t_in, rgb=MUTE, align="right")

    # ======================================================================== 1A · THE HOOK (lines 1-5), frame 0
    x, y = ctx.st(1, 0)
    T0 = -1.6                                                # the pour is already running at frame 0
    BASE = y + 330
    PPU = 830.0 / F.A_AXIS_MAX                               # world px per ₹ a kilo (ONE linear axis for both troughs)
    AX = x - 1340
    XL, XR = x - 950, x + 250                                # the two troughs' centres
    TW = 300
    t1 = W(1, "three")
    t2 = W(2, "half")
    t3 = W(3, "thirteen")
    t4 = W(4, "quarter")
    t5 = W(5, "business")
    lo, hi, ch = F.LAUNCH_LOW, F.LAUNCH_HIGH, F.CHEAPEST_BRAND_RS_PER_KG
    paint_(F.A_HEAD, x - 1830, y - 690, 104, T0, font="head")
    axis(AX, BASE, PPU, F.A_TICKS, T0, XR + TW / 2 + 40)
    # the plain clear pouch pours into the left trough from before frame 0 (to ₹3 on "three", topped up to ₹3.50 on "half")
    trL = add(Trough(XL, BASE, TW, PPU, F.A_AXIS_MAX, T0, fill=[(T0, 0.0), (t1 - 0.05, lo), (t2 - 0.25, lo), (t2 + 0.30, hi)],
                     src=(XL - 40, y + 420)))
    add(Pack(XL - 40, y + 560, 340, 330, T0, kind="pouch", tag=F.A_POUCH_TAG, tag_size=78,
             tilt=[(T0, 14.0), (t1 - 0.05, 14.0), (t1 + 0.35, 0.0), (t2 - 0.30, 0.0), (t2 - 0.15, 10.0), (t2 + 0.30, 10.0), (t2 + 0.65, 0.0)],
             fill=[(T0, 1.0), (t1, 0.55), (t2 + 0.3, 0.42)]))
    # the plain white carton pours the right trough to ₹13 on "thirteen"
    trR = add(Trough(XR, BASE, TW, PPU, F.A_AXIS_MAX, T0, fill=[(T0, 0.0), (t3 - 0.45, 0.0), (t3 + 0.30, ch)], src=(XR + 30, y + 420)))
    add(Pack(XR + 30, y + 560, 340, 320, T0, kind="carton", tag=F.A_CARTON_TAG, tag_size=78,
             tilt=[(T0, 0.0), (t3 - 0.55, 0.0), (t3 - 0.40, -10.0), (t3 + 0.30, -10.0), (t3 + 0.60, 0.0)]))
    # the values land on their words ("?" from the line's start); the ₹3 tick stays when ₹3.50 lands (the price BY SOURCE)
    lx = XL + TW / 2 + 190
    y3, y35 = trL.top_y(lo), trL.top_y(hi)
    add(Rule((XL + TW / 2 + 8, y3), (XL + TW / 2 + 60, y3), t1, dur=0.15, width=8, rgb=INK))
    add(Rule((lx - 30, BASE - 30 - 165), (XL + TW / 2 + 70, y3), t1 + 0.1, dur=0.25, width=5, rgb=MUTE))
    land(lx, y + 190, 120, F.A_LO, t1 + 0.05, q_from=-1.0)
    txt(F.A_LO_SRC[0], lx, y + 270, 74, t1 + 0.25)
    txt(F.A_LO_SRC[1], lx, y + 345, 74, t1 + 0.25)
    add(Rule((XL + TW / 2 + 8, y35), (XL + TW / 2 + 90, y35), t2 + 0.25, dur=0.15, width=10, rgb=ACC))
    add(Rule((lx - 30, y - 150), (XL + TW / 2 + 100, y35 - 4), t2 + 0.3, dur=0.25, width=5, rgb=ACC))
    land(lx, y - 120, 120, F.A_HI, t2 + 0.15, q_from=L(2), rgb=ACC)
    txt(F.A_HI_SRC[0], lx, y - 40, 74, t2 + 0.35)
    txt(F.A_HI_SRC[1], lx, y + 35, 74, t2 + 0.35)
    rx = XR + TW / 2 + 90
    land(rx, y - 450, 150, F.A_CHEAP, t3 + 0.2, q_from=-1.0)
    paint_(F.A_CHEAP_LAB[0], rx, y - 365, 80, t3 + 0.35, font="head")
    txt(F.A_CHEAP_LAB[1], rx, y - 285, 74, t3 + 0.45)
    # line 4: the tall column ruled into quarters; the first quarter lit rose (it meets the short column)
    add(Copies(XR, BASE, TW + 50, ch / 4 * PPU, 4.0, t4 - 0.15, step=0.12, fill_first=True))
    add(Rule((XL - TW / 2 - 30, trL.top_y(ch / 4)), (XL + TW / 2 + 30, trL.top_y(ch / 4)), t4 + 0.35, dur=0.3, width=8, rgb=ACC,
             dash=(30, 20)))
    land(rx, y + 190, 150, F.A_QUARTER, t4 + 0.05, q_from=L(4), rgb=ACC)
    txt(F.A_QUARTER_SUB, rx, y + 275, 74, t4 + 0.30)
    # the unit (frame 0) and line 5's question, painted in rose
    txt(F.A_UNIT, x - 1830, y - 600, 76, T0, rgb=INK)
    # (painted from the line's start and pinned: the question holds about 2 s before the camera leaves)
    t5c = W(5, "cheap")
    add(Stencil(F.A_QUESTION[0], x + 1130, y - 150, 104, L(5) + 0.05))
    add(Stencil(F.A_QUESTION[1], x + 1130, y - 10, 104, min(t5c, t5 - 0.3)))
    # the camera: frame 0 wide on the station, pushing in; toward each trough as it fills; the quarters; the question
    # (frame 0 closer on the troughs and the pour, drifting in; the camera widens to the whole station as the quarters come)
    ctx.frame(0.0, x - 450, y + 10, zoom=0.93, strength=0.10, light=(XL, y + 100))
    ctx.frame(t1 + 0.2, x - 440, y + 2, zoom=0.965, strength=0.13, light=(XL + 200, y + 100))
    ctx.frame(t2 + 0.5, x - 420, y + 0, zoom=0.968, strength=0.14, light=(XL + 300, y))
    ctx.frame(t3 + 0.5, x - 230, y - 2, zoom=0.966, strength=0.14, light=(XR + 200, y - 200))
    ctx.frame(max(t3 + 0.9, t4 - 0.35), x - 210, y - 2, zoom=0.966, strength=0.14, light=(XR + 200, y - 100))
    ctx.frame(t4 + 0.55, x, y, zoom=Z, strength=0.16, light=(XR, y))
    ctx.frame(L(5) + 0.4, x + 20, y - 5, zoom=Z + 0.003, strength=0.16, light=(x + 1000, y - 100))
    ctx.frame(E(5) + 0.05, x + 26, y - 2, zoom=Z + 0.005, strength=0.16, light=(x + 1000, y - 100))
    ctx.hook = dict(x=x, y=y, XL=XL, XR=XR, base=BASE, ppu=PPU, trL=trL, trR=trR)

    # ======================================================================== 1B · REAL TERMS (lines 6-9)
    x, y = ctx.st(1, 1)
    tB = L(6) - 0.8
    BASE = y + 330
    PPU = 830.0 / F.B_AXIS_MAX
    AX = x - 1340
    X1, X2, X3 = x - 1100, x - 250, x + 650
    TW = 280
    t6a, t6s, t6e = W(6, "Adjusted"), W(6, "sixty"), W(6, "eighty-six")
    t7 = W(7, "ninety-three")
    t8 = W(8, "twice")
    t9 = W(9, "Different")
    paint_(F.B_HEAD, x - 1830, y - 690, 104, tB, lit_t=L(6) + 0.1, ghost=True, font="head")
    axis(AX, BASE, PPU, F.B_TICKS, tB, X3 + TW / 2 + 40)
    b1 = add(Trough(X1, BASE, TW, PPU, F.B_AXIS_MAX, tB, fill=[(tB, 0.0), (t6s - 0.4, 0.0), (t6s + 0.05, F.launch_low_2025),
                                                              (t6e - 0.25, F.launch_low_2025), (t6e + 0.15, F.launch_high_2025)],
                     src=(X1 - 30, y + 430)))
    add(Trough(X2, BASE, TW, PPU, F.B_AXIS_MAX, tB, fill=[(tB, 0.0), (t6a - 0.1, 0.0), (t6a + 1.0, F.cheapest_2025)],
               src=(X2 + 20, y + 430)))
    add(Trough(X3, BASE, TW, PPU, F.B_AXIS_MAX, tB, fill=[(tB, 0.0), (t7 - 0.45, 0.0), (t7 + 0.05, F.WHEEL["mrp_1kg_nov2026"])],
               src=(X3 - 20, y + 430), lit=(t7 + 0.1, ACC_LT)))
    add(Pack(X1 - 30, y + 560, 300, 300, tB, kind="pouch", tag=("1969",), tag_size=78))
    add(Pack(X2 + 20, y + 560, 300, 290, tB, kind="carton", tag=("1969",), tag_size=78))
    add(Pack(X3 - 20, y + 560, 330, 300, tB, kind="white", tag=("NOV 2026",), tag_size=78,
             tilt=[(tB, 0.0), (t7 - 0.55, 0.0), (t7 - 0.4, 12.0), (t7 + 0.1, 12.0), (t7 + 0.45, 0.0)]))
    lx = X1 + TW / 2 + 60
    y160, y186 = b1.top_y(F.launch_low_2025), b1.top_y(F.launch_high_2025)
    add(Rule((X1 + TW / 2 + 8, y160), (X1 + TW / 2 + 45, y160), t6s, dur=0.15, width=8, rgb=INK))
    add(Rule((X1 + TW / 2 + 8, y186), (X1 + TW / 2 + 45, y186), t6e + 0.1, dur=0.15, width=10, rgb=INK))
    land(lx, y - 20, 120, F.B_HI, t6e + 0.05, q_from=L(6))
    txt(F.B_HI_SUB, lx, y + 60, 76, t6e + 0.25)
    land(lx, y + 175, 90, F.B_LO, t6s + 0.05, q_from=L(6))
    txt(F.B_LO_SUB, lx, y + 255, 76, t6s + 0.2)
    land(X2 + TW / 2 + 60, y - 470, 120, F.B_CHEAP, t6a + 1.0, q_from=L(6))
    txt(F.B_CHEAP_SUB, X2 + TW / 2 + 60, y - 390, 76, t6a + 1.1)
    land(X3 + TW / 2 + 70, y + 260, 150, F.B_NOW, t7 + 0.1, q_from=L(7), rgb=ACC)
    paint_(F.B_NOW_LAB[0], X3 + TW / 2 + 70, y + 350, 80, t7 + 0.3, font="head")
    w_src = F.B_NOW_LAB[1].split(" · ")
    txt(w_src[0], X3 + TW / 2 + 70, y + 430, 76, t7 + 0.4)
    txt(w_src[1], X3 + TW / 2 + 70, y + 505, 76, t7 + 0.4)
    assert " · ".join(w_src) == F.SRC_WHEEL
    # line 8: two dashed copies of the ₹93 column stack up along the ₹186 column: they match
    add(Copies(X1, BASE, TW + 60, F.WHEEL["mrp_1kg_nov2026"] * PPU, 2.0, t8 - 0.25, step=0.28))
    land(lx, y - 330, 150, F.B_TWICE, t8 + 0.1, q_from=L(8), rgb=ACC)
    txt(F.B_TWICE_SUB[1].split(" · ")[0], lx, y - 250, 76, t8 + 0.3)
    txt(F.B_TWICE_SUB[1].split(" · ")[1], lx, y - 180, 76, t8 + 0.3)
    parts = F.B_TWICE_SUB[0].split(" · ")
    # the plate: the CPI factor and source (lit on "adjusted"), the two ratios (on "twice"), the caveat (on "different")
    add(TinPlate(x + 1350, y - 300, 920, 800, tB, [
        (F.B_PLATE[0], 80, "head", INK, t6a),
        (F.B_PLATE[1], 76, "condb", MUTE, t6a + 0.2),
        (F.B_PLATE[2], 76, "condb", MUTE, t6a + 0.2),
        (parts[0], 76, "condb", INK, t8 + 0.3),
        (parts[1], 76, "condb", INK, t8 + 0.4),
        (F.B_PLATE[3], 84, "condb", ACC, t9),
        (F.B_PLATE[4], 76, "condb", INK, t9 + 0.15)], pad=60, gap=1.28, qmark=True))
    hold(L(6) + 0.40, t6e - 0.1, x - 60, y, light=(X2, y - 100))
    hold(t6e + 0.3, E(6) - 0.1, x - 40, y + 10, light=(X1 + 300, y))
    hold(L(7) + 0.3, E(7) - 0.1, x + 20, y + 10, light=(X3 + 300, y + 150))
    hold(L(8) + 0.3, E(8) - 0.1, x - 30, y, light=(X1 + 300, y - 150))
    hold(L(9) + 0.25, E(9) - 0.15, x + 30, y, light=(x + 1370, y - 300))

    # ======================================================================== 1C · FOUR OPEN QUESTIONS (lines 10-14)
    x, y = ctx.st(1, 2)
    tC = L(10) - 0.8
    paint_(F.C_HEAD, x - 1830, y - 690, 104, tC, lit_t=L(10) + 0.1, ghost=True, font="head")
    lit_q = [L(10) + 0.1, L(11) + 0.1, L(12) + 0.1, L(13) + 0.1]
    for i, key in enumerate("ABCD"):
        letter, q1, q2, ans = F.LOOPS[key]
        sx = x - 1380 + i * 920
        p_ = add(TinPlate(sx, y + 20, 820, 960, tC + 0.1 * i, [
            (letter, 220, "display", ACC, lit_q[i]),
            (q1, 96, "head", INK, lit_q[i]),
            (q2, 96, "head", INK, lit_q[i]),
            (ans, 76, "condb", MUTE, lit_q[i] + 0.3)], pad=70, gap=1.24, rot=(-1.0, 0.6, -0.5, 1.2)[i]))
        ctx.loops.append(p_)
        add(Flash(sx, y + 20, 880, 1020, lit_q[i] - 0.05, shake=False, flash=0.10, sfx=False))
    t14 = W(14, "market")
    nw = kit.text_width(res, F.C_NEXT, 84, "head", 0.03)
    txt(F.C_NEXT, x + 1500 - nw, y + 700, 84, t14 - 0.2, rgb=ACC, font="head")
    add(Arrow((x + 1540, y + 672), (x + 1820, y + 672), t14, dur=0.3, width=16, head=60, rgb=ACC))
    hold(L(10) + 0.40, E(10) - 0.1, x - 40, y, light=(x - 1380, y))
    hold(L(11) + 0.35, E(11) - 0.1, x - 20, y + 10, light=(x - 460, y))
    hold(L(12) + 0.35, E(12) - 0.1, x + 20, y + 10, light=(x + 460, y))
    hold(L(13) + 0.30, E(13) - 0.1, x + 40, y + 10, light=(x + 1380, y))
    hold(L(14) + 0.15, E(14) - 0.15, x + 30, y + 20, light=(x + 600, y + 300))

    # ======================================================================== 1D · THE MARKET BEFORE 1969 (lines 15-17)
    x, y = ctx.st(1, 3)
    tD = L(15) - 0.8
    t15 = W(15, "fifty-nine")
    t16 = W(16, "premium")
    t17 = W(17, "multinationals")
    paint_(F.D_HEAD, x - 1830, y - 690, 104, tD, lit_t=L(15) + 0.1, ghost=True, font="head")
    y0_, y1_ = F.D_YEARS
    YL, XA, XB = y - 250, x - 1500, x + 1500
    add(Rule((XA - 80, YL), (XB + 80, YL), tD, dur=0.01, width=12, rgb=INK))
    for yr in range(y0_, y1_ + 1):
        xx = XA + (XB - XA) * (yr - y0_) / (y1_ - y0_)
        add(Rule((xx, YL - 30), (xx, YL + 30), tD, dur=0.01, width=8, rgb=INK))
        if yr in (y0_, 1964, y1_):
            txt(str(yr), xx, YL + 125, 90, tD, rgb=MUTE, align="center")
    # 1959: Surf launched (HUL chronology), marked on "fifty-nine"
    add(Rule((XA, YL - 60), (XA, YL + 60), t15, dur=0.2, width=18, rgb=ACC))
    paint_(F.D_SURF[1], XA - 60, YL - 175, 96, t15 + 0.1, font="head", align="left")
    txt(F.D_SURF[2], XA - 60, YL - 85, 78, t15 + 0.2, align="left")
    # the decade: premium brands only, painted along the line on "premium"
    add(Rule((XA + 60, YL), (XB, YL), t16 - 0.1, dur=0.6, width=30, rgb=ACC_LT))
    paint_("PREMIUM BRANDS ONLY", XB, YL - 85, 96, tD, lit_t=t16 + 0.2, ghost=True, font="head", align="right")
    # Nirma's own words on a RECREATION card (R1), and a plain white carton (generic)
    lines = wrap_words(res, F.D_REC[0], 84, 2640)
    i_prem = next(i for i, s in enumerate(lines) if "premium" in s)
    i_mnc = next(i for i, s in enumerate(lines) if "MNCs" in s)
    hh = RecCard.need_h(len(lines), 84, True, 74, True, 74)
    add(RecCard(x + 240, y + 730 - hh / 2, 2880, hh, tD + 0.2, lines, header=F.D_REC_HEAD, footer=F.D_REC_FOOT, size=84, header_size=74,
                hi=[(i_prem, t16), (i_mnc, t17)], align="left", footer_size=74, rot=-0.4))
    add(Pack(x - 1540, y + 380, 340, 340, tD, kind="carton", tag=("PREMIUM",), tag_size=78, rot=-6))
    hold(L(15) + 0.40, E(15) - 0.1, x - 40, y, light=(XA + 300, YL))
    hold(L(16) + 0.35, E(16) - 0.1, x, y + 10, light=(x + 240, y + 300))
    hold(L(17) + 0.30, E(17) + 0.10, x + 20, y + 10, light=(x + 240, y + 300))

    # ======================================================================== 1E · THE FIRST STANDARD · 1968 (lines 18-20)
    x, y = ctx.st(1, 4)
    tE = L(18) - 0.8
    t18 = W(18, "spray")
    t19s, t19p = W(19, "spray"), W(19, "plants")
    t20 = W(20, "sixty-eight")
    paint_(F.E_HEAD, x - 1830, y - 690, 104, tE, lit_t=L(18) + 0.1, ghost=True, font="head")
    lines = wrap_words(res, F.E_REC[0], 76, 1760)
    i_spray = [i for i, s in enumerate(lines) if any(w_ in s for w_ in ("spray", "dried", "large", "sector"))]
    hh = RecCard.need_h(len(lines), 76, True, 74, True, 74)
    add(RecCard(x - 800, y - 590 + hh / 2, 1960, hh, tE + 0.2, lines, header=F.E_REC_HEAD, footer=F.E_REC_FOOT, size=76,
                hi=[(i, t18 + 0.12 * k) for k, i in enumerate(i_spray)], align="left", footer_size=74, header_size=74, rot=0.3))
    tw_ = add(SprayTower(x + 1180, y - 170, 1100, 1160, tE + 0.1, t19s - 0.2))
    g = tw_.geom()
    paint_(F.E_TOWER[0], x + 1180, y + 540, 86, tE, lit_t=t19s, ghost=True, font="head", align="center")
    txt(F.E_TOWER[1], x + 1180, y + 620, 74, t19s + 0.3, align="center")
    paint_(F.E_PLANT, x + 1180, y + 705, 80, tE, lit_t=t19p, ghost=True, font="head", align="center", rgb=ACC)
    txt(F.E_TOWER_PARTS[0], g["cx"] - 520, g["pipe_y"] - 34, 74, t19s + 0.6, align="left")
    txt(F.E_TOWER_PARTS[1], g["air"][0] + 30, g["air"][1] + 110, 74, t19s + 0.9, align="left")
    txt(F.E_TOWER_PARTS[2], g["heap"][0] - 180, g["heap"][1] + 20, 74, t19s + 1.1, align="right")
    add(TinPlate(x - 800, y + 450, 1960, 480, tE, [
        (F.E_SOAP[0] + " · " + F.E_SOAP[1], 84, "head", INK, t20 + 0.3),
        (F.E_SOAP[2], 120, "fig", ACC, t20),
        (F.E_SOAP[3], 74, "condb", MUTE, t20 + 0.4)], pad=70, gap=1.20, qmark=True))
    hold(L(18) + 0.40, E(18) - 0.1, x - 40, y, light=(x - 800, y - 300))
    hold(L(19) + 0.35, E(19) - 0.1, x + 30, y + 10, light=(x + 1180, y - 100))
    hold(L(20) + 0.30, E(20) - 0.1, x - 30, y + 20, light=(x - 800, y + 450))

    # ======================================================================== 1F · A SEGMENT LEFT OUT (lines 21-22)
    x, y = ctx.st(1, 5)
    tF = L(21) - 0.8
    t21 = W(21, "ignored")
    t22 = W(22, "mixing")
    paint_(F.F_HEAD, x - 1830, y - 690, 104, tF, lit_t=L(21) + 0.1, ghost=True, font="head")
    lines = wrap_words(res, F.F_REC_SHOWN, 92, 1880)
    i_ign = [i for i, s in enumerate(lines) if any(w_ in s for w_ in ("previously", "ignored", "segment"))]
    hh = RecCard.need_h(len(lines), 92, True, 76, True, 76)
    add(RecCard(x - 760, y + 20, 2100, hh, tF + 0.2, lines, header=F.F_REC_HEAD, footer=F.F_REC_FOOT, size=92,
                hi=[(i, t21 + 0.12 * k) for k, i in enumerate(i_ign)], align="left", header_size=76, footer_size=76, rot=-0.5))
    add(MixingPan(x + 960, y - 130, 440, tF + 0.2, t22 - 0.2, stir_dur=2.2))
    paint_(F.F_PAN[0], x + 960, y + 480, 88, tF, lit_t=t22, ghost=True, font="head", align="center")
    txt(F.F_PAN[1], x + 960, y + 565, 76, t22 + 0.3, align="center")
    t22e = E(22)
    nw = kit.text_width(res, F.F_NEXT, 84, "head", 0.03)
    txt(F.F_NEXT, x + 1500 - nw, y + 705, 84, t22e - 0.9, rgb=ACC, font="head")
    add(Arrow((x + 1540, y + 677), (x + 1820, y + 677), t22e - 0.6, dur=0.35, width=16, head=60, rgb=ACC))
    hold(L(21) + 0.40, E(21) - 0.1, x - 30, y, light=(x - 800, y - 100))
    hold(L(22) + 0.25, E(22) - 0.15, x + 30, y + 20, light=(x + 980, y - 100))
    add(Veil(ctx.board, x - 1900, y - 860, x + 1900, y + 840, E(22) + 0.1, strength=0.30))
