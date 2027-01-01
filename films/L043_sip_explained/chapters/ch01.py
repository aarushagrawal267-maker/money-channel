"""Chapter I · THE MACHINE, with the hook (lines 1-24; row 1, aisle 1, running RIGHT; stations 1A..1F at x = 0 ... 27,000,
y = 0).

1A (1-7)   THE HOOK (frame 0, moving): two long wooden grain bins on ONE linear ₹ scale (0-45 lakh, chalked), OCT 2000 - SEP
           2010 and APR 2010 - MAR 2020; the slate PAST · 10 YEARS · INDEX, NOT A FUND with its dated source and the conventions.
           From frame 0 the jute (money PUT IN, one band a year) rises in both bins and the camera pushes in; line 2 "forty": the
           left bin's wheat (the gain) surges to ₹40.8 LAKH; line 3 "fifteen": the right bin's to ₹15.2 LAKH; line 4 "twelve":
           the red chalk line snaps across both at ₹12 LAKH PUT IN, BOTH; line 5 "three": dashed copies of the short bin stacked
           along the tall one, 2.7× (COMPUTED); line 6: the slate's honesty lines underlined vermilion; line 7 "S-I-P": HOW DOES
           SIP WORK? is stencilled onto the floor.
1B (8-11)  THREE OPEN QUESTIONS: three clerk's slates (A THE LATER START: A MISTAKE? / B AVERAGING: WHAT IT REALLY DOES / C A
           COST THAT COMPOUNDS), printed pale and lit on their lines; line 11: NEXT: THE MACHINE and the arrow.
1C (12-13) WHAT AN SIP IS: AMFI's definition on a RECREATION card (real words; "fixed amount" and "once a month" marked), and
           twelve monthly sacks (JAN ... DEC) that drop into their chalked slots on "once a month": THE UNIT, stencilled: 1 SACK
           = ONE MONTH'S ₹10,000 · THE GRAIN IN IT = THE UNITS IT BUYS; MINIMUM ₹500 A MONTH · ₹250 UNDER CHHOTI SIP.
1D (14-17) THE NAV: the formula slate (NAV = NET ASSETS ÷ UNITS OUTSTANDING, worked out daily, reg. 43); the clerk's clock at
           3:00 with the cut-off sector (MONEY IN BY 3:00 PM · CLOSING NAV OF THE DAY · the master circular); the same ₹10,000
           sack pours a big heap on a CHEAP DAY and a small one on a DEAR DAY (no figures: the mechanism only).
1E (18-21) THE TRUST: the fund as a sealed godown (the trust: sacks inside) under SEBI's regulations (in force 1 Apr 2026);
           the trustee's padlock on the door, unit holders' tokens outside, the AMC's register, the custodian's strongbox and key,
           each lit on its word.
1F (22-24) THE SCALE: SIP money every November, 2016 -> 2026, eleven jute bars on one scale; ₹31,965 CRORE lands on
           "thirty-one" (AMFI · NOVEMBER 2026 · RELEASED 10 DEC 2026), 8.2× in ten years, 9.99 CRORE ACCOUNTS, ≈ ₹3,200 PER
           ACCOUNT (a month, COMPUTED, accounts not people); line 24: NEXT: II · AVERAGING, HONESTLY and the arrow out RIGHT.
Facts from ctx.F only; every figure lands at once on its word ("?" before), never rolls. The bins' fills (pictures) move.
"""
import kit

from items import (ACC, FINK, FMUTE, GHOST, GRAIN, INK, JUTE, Arrow, Bracket, ChalkLine, ClockDial, Copies, Flash, GrainBin,
                   GrainHeap, Inlay, JuteBar, RecCard, Rule, SackRow, Slate, Stencil, TrustPlan, Veil, draw_sack)
from engine import Item, ramp


class _Sack(Item):
    """one sack standing on the floor (a prop that appears at t_in)"""
    z = 33

    def __init__(self, x, y, w, h, t_in, seed=0.0, t_out=None):
        super().__init__(t_in, t_out, None, False)
        self.x, self.y, self.w, self.h, self.seed = x, y, w, h, seed

    def bounds(self, res):
        import skia
        return skia.Rect.MakeXYWH(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)

    def draw(self, c, res, t):
        a = self.fade(t) * ramp(t, self.t_in, 0.3)
        k = abs(c.getTotalMatrix().getScaleX())
        draw_sack(c, self.x, self.y, self.w, self.h, a, 1.0, (self.seed - 0.5) * 10, self.seed, 0.0, k)


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    Z = 0.9105                                               # the station zoom (a 3660 x 1580 box in the safe area)

    def hold(t_a, t_b, x, y, z=Z, dz=0.006, light=None, strength=0.22, radius=None):
        """two keys (a slow drift in) that hold a station from t_a to t_b"""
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
                            spin_from=q_from, spin_rgb=k.pop("spin_rgb", (150, 150, 146)), **k))

    # ======================================================================== 1A · THE HOOK (lines 1-7), frame 0
    x, y = ctx.st(1, 0)
    T0 = -2.6                                                # the jute is already rising at frame 0
    PPU = 24.0                                                # world px per ₹ lakh (one linear scale for both bins)
    BASE = y + 480
    BW = 380
    XL, XR = x - 1250, x - 600                                # the two bins' centres
    top_units = F.A_SCALE_MAX
    t2f, t3f = W(2, "forty"), W(3, "fifteen")
    t4t = W(4, "twelve")
    t5t = W(5, "three")
    t6p, t6f = W(6, "past"), W(6, "fees")
    t7s = W(7, "S-I-P")
    vL, vR = F.A_VAL_L
    put = F.A_PUT_L
    # the money PUT IN rises in both bins from before frame 0 (a band a year), reaching ₹12 lakh as line 1 ends
    put_keys = [(T0, 0.0), (E(1) - 0.15, put)]
    binL = add(GrainBin(XL, BASE, BW, PPU, top_units, T0, put=put_keys, total=[(T0, 0.0), (E(1) - 0.15, put), (t2f - 0.05, put),
                                                                              (t2f + 1.05, vL)], bands=put / 10))
    binR = add(GrainBin(XR, BASE, BW, PPU, top_units, T0, put=put_keys, total=[(T0, 0.0), (E(1) - 0.15, put), (t3f - 0.05, put),
                                                                              (t3f + 0.75, vR)], bands=put / 10))
    # the chalked scale: an axis, ticks every ₹10 lakh (labels left of the axis)
    AX = x - 1490
    add(Rule((AX, BASE), (AX, binL.top_y(top_units)), T0, dur=0.01, width=10, rgb=FMUTE))
    for v, s in F.A_TICKS:
        yy = binL.top_y(v)
        add(Rule((AX - 20, yy), (XR + BW / 2 + 40, yy), T0, dur=0.01, width=4, rgb=(120, 120, 116), dash=(18, 26)))
        txt(s, AX - 36, yy + 26, 72, T0, rgb=FMUTE, align="right")
    txt("₹0", AX - 36, BASE + 26, 72, T0, rgb=FMUTE, align="right")
    # the two windows under the bins (dates only: the voice names the months)
    for cx_, (d0, d1) in ((XL, F.A_WIN[0]), (XR, F.A_WIN[1])):
        txt(d0, cx_, BASE + 120, 80, T0, rgb=FINK, font="head", align="center")
        txt(d1, cx_, BASE + 210, 72, T0, rgb=FMUTE, align="center")
    # the values land on their words ("?" from the line's start), the XIRR lit with them
    land(XL, binL.top_y(vL) - 40, 110, F.A_VAL[0], t2f + 0.35, q_from=L(2), align="center", rgb=FINK)
    txt(F.A_XIRR[0], XL, binL.top_y(vL) - 160, 72, t2f + 0.45, rgb=GRAIN, align="center")
    land(XR, binR.top_y(vR) - 40, 110, F.A_VAL[1], t3f + 0.25, q_from=L(3), align="center", rgb=FINK)
    txt(F.A_XIRR[1], XR, binR.top_y(vR) - 160, 72, t3f + 0.35, rgb=GRAIN, align="center")
    # line 4: the red chalk line snaps across both bins at ₹12 lakh: the money put in, the same both times
    y12 = binL.top_y(put)
    add(ChalkLine((AX - 20, y12), (XR + BW / 2 + 70, y12), t4t - 0.05, dur=0.35, width=16))
    txt(F.A_IN, XR + BW / 2 + 110, y12 + 28, 84, t4t + 0.15, rgb=ACC, font="condb")
    # line 5: the short bin's height stacked along the tall one: 2.7 copies (COMPUTED)
    add(Copies(XL, BASE, BW + 70, vR * PPU, vL / vR, t5t - 0.1, step=0.20))
    land(x + 1000, y + 330, 190, F.A_RATIO, t5t + 0.05, q_from=L(5), align="center", rgb=ACC)
    txt(F.A_RATIO_SUB, x + 1000, y + 430, 72, t5t + 0.2, rgb=FMUTE, align="center")
    # the slate (frame 0): PAST · 10 YEARS · INDEX, NOT A FUND, the dated source, the conventions; line 6 underlines it
    slate = add(Slate(x + 880, y - 390, 1900, 760, T0, [
        (F.A_TAG, 86, "head", FINK, None),
        ("NIFTY 50 TRI · NSE INDICES · TO 31 DEC 2026", 72, "condb", FMUTE, None),
        ("BEFORE COSTS AND TAX · COMPUTED", 72, "condb", FMUTE, None),
        ("₹10,000 ON THE FIRST TRADING DAY OF EACH MONTH", 72, "cond", FMUTE, None),
        ("VALUED AT THE LAST CLOSE · XIRR", 72, "cond", FMUTE, None)],
        marks=[(0, t6p), (2, t6f)], pad=70, gap=1.30))
    assert F.SRC_TRI == "NIFTY 50 TRI · NSE INDICES · TO 31 DEC 2026"
    assert F.CONV == "₹10,000 ON THE FIRST TRADING DAY OF EACH MONTH · VALUED AT THE LAST CLOSE · XIRR"
    # line 7: the question, stencilled on the floor
    add(Stencil(F.A_TITLE, x + 880, y + 650, 120, t7s - 0.05))
    # the camera: frame 0 wide on the whole station, pushing in; toward each bin as it rises; the red line; the ratio;
    # the slate; the stencil; then on to 1B
    ctx.frame(0.0, x - 20, y - 70, zoom=0.895, strength=0.16, light=(x - 300, y - 100))
    ctx.frame(E(1) - 0.1, x + 10, y - 40, zoom=0.905, strength=0.18, light=(x - 700, y - 100))
    ctx.frame(t2f + 0.6, x - 20, y - 30, zoom=0.912, strength=0.20, light=(XL, y - 200))
    ctx.frame(t3f + 0.4, x - 20, y - 10, zoom=0.914, strength=0.20, light=(XR, y))
    ctx.frame(t4t + 0.35, x - 10, y + 0, zoom=0.915, strength=0.20, light=(x - 700, y12))
    ctx.frame(t5t + 0.35, x, y - 5, zoom=Z, strength=0.20, light=(x - 300, y))
    ctx.frame(t6p + 0.2, x + 15, y - 15, zoom=Z + 0.004, strength=0.20, light=(x + 880, y - 390))
    ctx.frame(t7s + 0.3, x + 15, y + 5, zoom=Z + 0.004, strength=0.20, light=(x + 500, y + 300))
    ctx.frame(E(7) - 0.15, x + 20, y + 8, zoom=Z + 0.006, strength=0.20, light=(x + 500, y + 300))
    ctx.hook = dict(binL=binL, binR=binR, x=x, y=y, XL=XL, XR=XR, base=BASE, ppu=PPU)

    # ======================================================================== 1B · THREE OPEN QUESTIONS (lines 8-11)
    x, y = ctx.st(1, 1)
    tB = L(8) - 0.8
    chalk(F.B_HEAD, x - 1830, y - 690, 104, tB, lit_t=L(8) + 0.1, ghost=True, font="head", align="left")
    lit_q = [L(8) + 0.1, L(9) + 0.1, L(10) + 0.1]
    for i, key in enumerate("ABC"):
        letter, q1, q2, ans = F.LOOPS[key]
        sx = x - 1220 + i * 1220
        s_ = add(Slate(sx, y + 70, 1100, 1000, tB + 0.1 * i, [
            (letter, 250, "fig", ACC, lit_q[i]),
            (q1, 104, "head", FINK, lit_q[i]),
            (q2, 104, "head", FINK, lit_q[i]),
            (ans, 80, "condb", FMUTE, lit_q[i] + 0.3)], pad=80, gap=1.22, rot=(-1.2, 0.6, 1.4)[i]))
        ctx.loops.append(s_)
        add(Flash(sx, y + 70, 1160, 1060, lit_q[i] - 0.05, shake=False, flash=0.10, sfx=False))
    t11 = W(11, "machine")
    txt(F.B_NEXT, x + 1500, y + 700, 84, t11 - 0.2, rgb=ACC, font="head", align="right")
    add(Arrow((x + 1550, y + 672), (x + 1830, y + 672), t11, dur=0.3, width=16, head=60, rgb=ACC))
    hold(L(8) + 0.40, E(8) - 0.1, x - 30, y, z=Z, light=(x - 1220, y))
    hold(L(9) + 0.35, E(9) - 0.1, x - 20, y + 10, z=Z, light=(x, y))
    hold(L(10) + 0.35, E(10) - 0.1, x + 30, y + 10, z=Z, light=(x + 1220, y))
    hold(L(11) + 0.15, E(11) - 0.15, x, y + 20, z=Z, light=(x, y))

    # ======================================================================== 1C · WHAT AN SIP IS (lines 12-13)
    x, y = ctx.st(1, 2)
    tC = L(12) - 0.8
    chalk(F.C_HEAD, x - 1830, y - 690, 104, tC, lit_t=L(12) + 0.1, ghost=True, font="head", align="left")
    t12f, t13o = W(12, "fixed"), W(13, "once")
    t13f = W(13, "five")
    rc = add(RecCard(x - 830, y + 20, 1900, 820, tC, F.C_REC, header=F.C_REC_HEAD, footer=F.C_REC_FOOT, size=76,
                     hi=[(0, t12f), (2, t13o)], align="left", rot=-0.8))
    times = [t13o + 0.05 + 0.13 * i for i in range(12)]
    add(SackRow(x + 420, y - 400, 250, 6, 2, tC, times=times, w=200, h=236, labels=F.C_MONTHS, label_size=72,
                pitch_y=420, slots=True, label_dy=170))
    add(Stencil(F.UNIT, x + 1045, y + 410, 88, times[-1] + 0.35))
    txt(F.UNIT_SUB, x + 1045, y + 520, 76, times[-1] + 0.6, rgb=FINK, align="center")
    txt(F.C_MIN, x + 1045, y + 640, 72, t13f + 0.1, rgb=FMUTE, align="center")
    hold(L(12) + 0.40, E(12) - 0.1, x - 30, y, z=Z, light=(x - 830, y))
    hold(t13o + 0.2, E(13) - 0.15, x + 30, y + 20, z=Z, light=(x + 700, y))

    # ======================================================================== 1D · THE NAV (lines 14-17)
    x, y = ctx.st(1, 3)
    tD = L(14) - 0.8
    chalk(F.D_HEAD, x - 1830, y - 690, 104, tD, lit_t=L(14) + 0.1, ghost=True, font="head", align="left")
    t15n, t15d, t15e = W(15, "net"), W(15, "divided"), W(15, "every")
    t16t = W(16, "three")
    t17c, t17d = W(17, "cheap"), W(17, "dear")
    add(Slate(x - 1170, y - 20, 1280, 1060, tD, [
        (F.D_FORM[0], 150, "fig", ACC, L(14) + 0.5),
        ("NET ASSETS", 96, "head", FINK, t15n),
        ("÷ UNITS OUTSTANDING", 96, "head", FINK, t15d),
        ("WORKED OUT DAILY · REG. 43", 72, "condb", FMUTE, t15e),
        ("SEBI MF REGULATIONS, 2026", 72, "condb", FMUTE, t15e + 0.2)], pad=80, gap=1.30))
    assert F.D_DAILY == "WORKED OUT DAILY · SEBI MF REGULATIONS, 2026 · REG. 43" and F.D_FORM[1] == "NET ASSETS ÷ UNITS OUTSTANDING"
    add(ClockDial(x + 140, y - 300, 280, tD, hh=3, mm=0, mark_t=t16t - 0.1, spin_t=L(16)))
    txt(F.D_CUT[0].split(" · ")[1], x + 140, y + 130, 80, t16t, rgb=FINK, font="head", align="center")
    txt(F.D_CUT[1], x + 140, y + 240, 80, t16t + 0.5, rgb=ACC, font="head", align="center")
    txt("EQUITY SCHEMES · SEBI MASTER", x + 140, y + 360, 72, t16t + 0.6, rgb=FMUTE, align="center")
    txt("CIRCULAR · 20 MAR 2026", x + 140, y + 450, 72, t16t + 0.6, rgb=FMUTE, align="center")
    assert F.D_CUT_SRC.startswith("SEBI MASTER CIRCULAR · 20 MAR 2026")
    # the same ₹10,000 buys more on a cheap day, less on a dear day (the mechanism: no figures)
    for cx_, tt, r_, (h1, h2) in ((x + 1030, t17c, 250, F.D_CHEAP), (x + 1560, t17d, 118, F.D_DEAR)):
        add(_Sack(cx_, y - 520, 190, 224, tD + 0.2, seed=cx_ * 0.001))
        txt(F.D_SAME, cx_, y - 330, 72, tD + 0.2, rgb=FMUTE, align="center")
        add(GrainHeap(cx_, y + 20, r_, tt - 0.25, grow_t=tt - 0.25, dur=0.55))
        chalk(h1, cx_, y + 400, 74, tD, lit_t=tt, ghost=True, font="head", align="center")
        chalk(h2, cx_, y + 500, 74, tD, lit_t=tt + 0.15, ghost=True, font="head", align="center", rgb=GRAIN)
    hold(L(14) + 0.40, E(14) - 0.1, x - 30, y, z=Z, light=(x - 1170, y))
    hold(L(15) + 0.3, E(15) - 0.1, x - 30, y + 10, z=Z, light=(x - 1170, y))
    hold(L(16) + 0.35, E(16) - 0.1, x, y + 10, z=Z, light=(x + 140, y - 100))
    hold(L(17) + 0.30, E(17) + 0.15, x + 30, y + 10, z=Z, light=(x + 1300, y))          # (the dear heap pinned)

    # ======================================================================== 1E · THE TRUST (lines 18-21)
    x, y = ctx.st(1, 4)
    tE = L(18) - 0.8
    t18t = W(18, "trust")
    t19t, t19h = W(19, "trustee"), W(19, "holders")
    t20a = W(20, "asset")
    t21c = W(21, "custodian")
    chalk(F.E_HEAD, x - 1830, y - 690, 104, tE, lit_t=t18t, ghost=True, font="head", align="left")
    txt(F.E_SRC, x - 1830, y - 590, 72, L(18) + 0.4, rgb=FMUTE)
    tp = add(TrustPlan(x + 180, y + 130, 1400, 940, tE, dict(trust=t18t, trustee=t19t, holders=t19h, amc=t20a, custodian=t21c)))
    sp = tp.spots()
    lab = F.E_PARTS
    chalk(lab["trustee"][0], x - 1830, y - 380, 80, tE, lit_t=t19t, ghost=True, font="head", align="left")
    txt(lab["trustee"][1], x - 1830, y - 290, 72, t19t + 0.3, rgb=FMUTE)
    add(Arrow((x - 1150, y - 250), (sp["trustee"][0] - 80, sp["trustee"][1] - 90), t19t + 0.2, dur=0.35, width=12, head=50, rgb=ACC))
    chalk(lab["holders"][0], x - 1830, y + 560, 80, tE, lit_t=t19h, ghost=True, font="head", align="left")
    txt(lab["holders"][1], x - 1830, y + 650, 72, t19h + 0.3, rgb=FMUTE)
    chalk(lab["amc"][0], x + 980, y - 260, 100, tE, lit_t=t20a, ghost=True, font="head", align="left")
    txt("MANAGES THE SCHEME", x + 980, y - 165, 72, t20a + 0.3, rgb=FMUTE)
    txt("REG. 12", x + 980, y - 80, 72, t20a + 0.3, rgb=FMUTE)
    chalk(lab["custodian"][0], x + 980, y + 300, 100, tE, lit_t=t21c, ghost=True, font="head", align="left")
    txt("SAFEKEEPING OF ASSETS", x + 980, y + 395, 72, t21c + 0.3, rgb=FMUTE)
    txt("REG. 13", x + 980, y + 480, 72, t21c + 0.3, rgb=FMUTE)
    assert lab["amc"][1] == "MANAGES THE SCHEME · REG. 12" and lab["custodian"][1] == "SAFEKEEPING OF ASSETS · REG. 13"
    hold(L(18) + 0.45, E(18) - 0.1, x, y, z=Z, light=(x + 250, y + 130))
    hold(L(19) + 0.3, E(19) - 0.1, x - 30, y + 20, z=Z, light=(x - 700, y))
    hold(L(20) + 0.3, E(20) - 0.1, x + 30, y, z=Z, light=(x + 900, y - 150))
    hold(L(21) + 0.25, E(21) - 0.15, x + 30, y + 30, z=Z, light=(x + 900, y + 300))

    # ======================================================================== 1F · THE SCALE (lines 22-24)
    x, y = ctx.st(1, 5)
    tF = L(22) - 0.8
    chalk(F.F_HEAD, x - 1830, y - 690, 104, tF, lit_t=L(22) + 0.1, ghost=True, font="head", align="left")
    t22t = W(22, "thirty-one")
    t23n, t23t = W(23, "nine"), W(23, "three")
    bars = F.F_BARS
    vmax = bars[-1][1]
    BH = 1120.0
    B0 = y + 560
    for i, (yr, v) in enumerate(bars):
        bx = x - 1760 + i * 180
        last = i == len(bars) - 1
        add(JuteBar(bx, B0, 128, BH * v / vmax, (t22t - 0.15) if last else (L(22) + 0.2 + 0.09 * i), dur=0.5 if last else 0.35,
                    lit_t=(t22t + 0.2) if last else None))
        txt(str(yr), bx, B0 + 95, 72, tF, rgb=ACC if last else FMUTE, align="center")
    land(x + 200, y - 420, 150, F.F_VAL, t22t + 0.1, q_from=L(22), align="left", rgb=ACC)
    txt(F.F_SRC, x + 200, y - 320, 72, L(22) + 0.2, rgb=FMUTE)
    txt(F.F_GROW, x + 200, y - 225, 72, t22t + 0.6, rgb=FMUTE)
    land(x + 200, y + 20, 110, F.F_ACC, t23n, q_from=L(23), align="left", rgb=FINK)
    txt(F.F_ACC_SUB, x + 200, y + 110, 72, t23n + 0.2, rgb=FMUTE)
    land(x + 200, y + 310, 110, F.F_PER, t23t, q_from=L(23), align="left", rgb=FINK)
    txt(F.F_PER_SUB, x + 200, y + 400, 72, t23t + 0.2, rgb=FMUTE)
    t24 = W(24, "prices")
    txt(F.F_NEXT, x + 200, y + 640, 80, L(24) + 0.3, rgb=ACC, font="head")
    nw = kit.text_width(doc.res(), F.F_NEXT, 80, "head", 0.03)
    add(Arrow((x + 200 + nw + 40, y + 612), (x + 200 + nw + 300, y + 612), t24, dur=0.35, width=16, head=60, rgb=ACC))
    hold(L(22) + 0.40, t22t - 0.1, x - 30, y, z=Z, light=(x - 700, y + 100))
    hold(t22t + 0.35, E(22) - 0.05, x - 30, y - 10, z=Z, light=(x + 700, y - 300))
    hold(L(23) + 0.3, E(23) - 0.1, x + 20, y + 10, z=Z, light=(x + 900, y + 150))
    hold(L(24) + 0.25, E(24) - 0.15, x + 30, y + 20, z=Z, light=(x + 600, y + 300))
    add(Veil(ctx.board, x - 1900, y - 860, x + 1900, y + 840, E(24) + 0.1, strength=0.30))
