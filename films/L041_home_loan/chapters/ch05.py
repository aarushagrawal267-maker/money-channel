"""Chapter V · PAYING EARLY (lines 66-75; row 5, y = 12,000, running RIGHT; stations 5A..5F at x = 0 ... 27,000).
The VOICE says no year in this chapter: every date is on screen only.

5A (66-67) PRE-PAYMENT CHARGES · THE RULES, DATED: a brass rail with three dated slips lit on their words (5 JUN 2012 · BANKS:
           home loans on a floating interest rate, on "barred"; 7 MAY 2014: all floating-rate term loans to individual
           borrowers, on "later"; 2 AUG 2019: purposes other than business, on "business"); the 7 May 2014 sentence on a
           RECREATION card, marked on "every" and "individuals"; a small stair whose last treads lift out (paid early).
5B (68-69) 2 JUL 2025 · THE RBI'S PRE-PAYMENT DIRECTIONS (loans sanctioned or renewed from 1 Jan 2026): four doorways on the
           landing, their nameplates lit on their words (COMMERCIAL BANKS, CO-OP BANKS, NBFCs, HFCs), joined by one brass strip
           on "one" (THE SAME RULE · ALL FOUR); the rule (floating rate, individuals, non-business: no pre-payment charge);
           line 69: whatever the source of funds, no minimum lock-in; fixed rate: as per the lender's approved policy.
5C (70-72) THE RACE IN REVERSE (chapter V's revealing move): 1F's stair returns; the camera arrives pushed in on EMI 60 (the
           first 60 treads walked green on "sixtieth", ₹44.06 LAKH OWED on "forty-four"); a ₹5 lakh block of white chips slides
           in on "paid" and every later tread turns less red (the interest drops at once); the camera pulls back as the last
           36 treads (three flights) rise out of the stair on "thirty-six" (−36 EMIs; LAST EMI: NO. 204 · IN YEAR 17 on
           "three"); line 72: the interest column (chapter I's ₹54.1 lakh, one scale) shrinks, −₹10.7 LAKH on "ten".
5D (73)    SAME END DATE · A SMALLER EMI: every tread after EMI 60 narrows on "drops" (dashed slivers); the unit tread narrows
           (−₹4,924 on "four": ₹43,391 TO ₹38,467); three balance curves from 0 (the original, same EMI, same end date, the
           last drawn on "end"; the ₹5 lakh drop drawn at once); −₹3.9 LAKH on "three" (same EMI: −₹10.7 lakh, beside it).
5E (74)    A TRADE-OFF · NOT ADVICE: the same ₹5 lakh block and three places it could go (the loan, an emergency fund: a steel
           dabba, a costlier debt: a block of red-oxide), each lit on its word.
5F (75)    THE NEXT CHOICE: CHOICE 1 · PAY EARLY (a stair with treads lifted out); CHOICE 2 · AT EVERY RATE MOVE: the unit tread
           rocks on "moves" (II's floating tread), WIDER TREAD? / MORE TREADS?; NEXT: VI · ONE RISE, TWO PRICES and the green
           arrow out RIGHT; the station sinks back.
Facts from ctx.F only (the FILM, STAGE-2 and STAGE-3 BLOCKS); every figure lands at once on its word ("?" before). Never
"free" without "floating-rate"; the prepayment is an ILLUSTRATION and a trade-off, never an instruction.
"""
import kit

from items import (ACC, BRASS, BRASS_LT, FINK, FMUTE, INK, Arrow, BalanceChart, Bracket, ChipBlock, Dabba, Doorway, Inlay,
                   InlayBar, KeyTread, LitTxt, RecCard, Ring, Rule, Slip, SlipPale, StairRow, Veil, WobbleTread)

NOTE = (226, 220, 206)
LAKH_PX = 11.0                    # chapter I's rupee scale (1 lakh = 11 world px): 5C's interest column uses it too


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    Z = 0.9105

    def hold(t_a, t_b, x, y, z=Z, dz=0.012, light=None, strength=0.22, radius=None):
        """two keys (a slow drift in) that hold a station from t_a to t_b (odd rows drift RIGHT)"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light, radius=radius)
        if t_b - t_a > 0.15:
            ctx.frame(t_b, x + 8, y + 4, zoom=z + dz, strength=strength, light=light, radius=radius)

    def inlay(text, x, y, size, t_in, lit_t=None, **k):
        return add(Inlay(text, x, y, size, t_in, lit_t=lit_t, **k))

    def txt(text, x, y, size, t_in, rgb=NOTE, font="condb", align="left", **k):
        return add(kit.Txt(text, x, y, size, t_in, rgb=rgb, font=font, align=align, track=k.pop("track", 0.03), **k))

    def lit(text, x, y, size, t_in, lit_t, rgb=FINK, align="left", font="condb", **k):
        return add(LitTxt(text, x, y, size, t_in, lit_t, font=font, align=align, rgb=rgb, track=k.pop("track", 0.03), **k))

    def land(x, y, size, text, t, q_from=None, rgb=FINK, align="left", font="fig", **k):
        """a fact that lands at once on its word ("?" for each digit from q_from)"""
        return add(ctx.Land(x, y, size, 1.0, t, fmt=lambda v, s=text: s, align=align, rgb=rgb, font=font,
                            spin_from=q_from, **k))

    def vbracket(x, y0, y1, t, tick=-45, width=10, rgb=ACC):
        add(Rule((x + tick, y0), (x, y0), t, dur=0.2, width=width, rgb=rgb))
        add(Rule((x, y0), (x, y1), t + 0.1, dur=0.4, width=width, rgb=rgb))
        add(Rule((x, y1), (x + tick, y1), t + 0.45, dur=0.2, width=width, rgb=rgb))

    # ======================================================================== 5A · PRE-PAYMENT CHARGES: THE RULES, DATED (66-67)
    x, y = ctx.st(5, 0)
    tA = L(66) - 0.8
    t66r, t66b, t66p = W(66, "rules"), W(66, "barred"), W(66, "prepaying")
    t67l, t67e, t67i, t67b = W(67, "later"), W(67, "every"), W(67, "individuals"), W(67, "business")
    inlay(F.S5A_HEAD, x - 1830, y - 690, 100, tA, lit_t=t66r, ghost=True, align="left", font="head")
    add(Rule((x - 1790, y - 600), (x + 1790, y - 600), tA, dur=0.5, width=10, rgb=BRASS))
    t_sl = [t66b, t67l, t67b]
    for k_, (ti, *subs) in enumerate(F.S5A_SLIPS):
        sx = x - 1830 + k_ * 1240
        add(Rule((sx + 560, y - 625), (sx + 560, y - 560), tA, dur=0.2, width=8, rgb=BRASS))
        add(Ring(sx + 560, y - 600, 20, t_sl[k_], width=18, rgb=ACC, dur=0.15))
        add(SlipPale(sx, y - 365, 1150, 370, tA, t_sl[k_], ti, subs, size=80, sub_size=68, sub_fonts=["condb"] * 3,
                     sub_rgbs=[INK] * 3, title_rgb=INK, title_lit=False, sfx=(k_ != 1)))
    hc = RecCard.need_h(len(F.S5A_CARD), 72, header=True, hs=64)
    add(RecCard(x - 470, y - 110 + hc / 2, 2700, hc, tA, F.S5A_CARD, header=F.S5A_CARD_HEAD, footer=F.RECREATION, size=72,
                header_size=64, hi=[(1, t67e), (2, t67i)]))
    # a small stair whose last treads lift out (paid early): no penalty on a floating-rate home loan
    add(StairRow(x + 1130, y - 30, F.SHARES[:60], tA, pitch=130, fw=104, th=24, lay=(tA, 0.01), lift=(t66p, 18, 90)))
    for k_, s_ in enumerate(F.S5A_ICON):
        lit(s_, x + 1130, y + 400 + 75 * k_, 68, tA, t66p + 0.2, rgb=ACC if k_ == 2 else FINK)
    hold(L(66) + 0.45, E(66), x, y, light=(x - 1000, y - 200))
    ctx.frame(L(67) + 0.3, x + 16, y + 6, zoom=Z + 0.006, light=(x + 200, y - 100))
    ctx.frame(E(67) - 0.15, x + 26, y + 10, zoom=Z + 0.012, light=(x + 800, y))

    # ======================================================================== 5B · THE 2025 DIRECTIONS: ONE RULE, FOUR LENDERS (68-69)
    x, y = ctx.st(5, 1)
    tB = L(68) - 0.8
    t68d, t68b, t68c, t68n, t68h = W(68, "Directions"), W(68, "banks"), W(68, "co-operative"), W(68, "N B F"), W(68, "housing")
    t68o, t68r, t68l = W(68, "one"), W(68, "rule"), W(68, "loans")
    t69s, t69k, t69f = W(69, "source"), W(69, "lock"), W(69, "Fixed")
    inlay(F.S5B_HEAD, x - 1830, y - 690, 96, tB, lit_t=t68d, ghost=True, align="left", font="head")
    lit(F.S5B_FROM, x - 1830, y - 605, 70, tB, t68l, rgb=FINK)
    txt(F.S5B_DOORS_NOTE, x + 1830, y - 605, 64, tB, align="right")
    DX = [x - 1365, x - 455, x + 455, x + 1365]
    t_door = [t68b, t68c, t68n, t68h]
    for i in range(4):
        add(Doorway(DX[i], y - 230, 800, tB, F.S5B_DOORS[i], lit_t=t_door[i], size=70))
    add(Rule((DX[0] - 400, y + 20), (DX[3] + 400, y + 20), t68o - 0.1, dur=0.5, width=16, rgb=ACC))
    lit(F.S5B_SAME, x, y + 110, 76, tB, t68o, rgb=ACC, align="center")
    add(SlipPale(x - 1830, y + 340, 1700, 280, tB, t68r, F.S5B_RULE[0], [F.S5B_RULE[1]], size=76, sub_size=84,
                 sub_fonts=["condb"], sub_rgbs=[(22, 112, 76)], title_rgb=INK, title_lit=False))
    lit(F.S5B_SRC[0], x + 90, y + 265, 74, tB, t69s, rgb=FINK)
    lit(F.S5B_SRC[1], x + 90, y + 360, 74, tB, t69k, rgb=FINK)
    lit(F.S5B_FIXED2[0], x + 90, y + 480, 70, tB, t69f, rgb=NOTE)
    lit(F.S5B_FIXED2[1], x + 90, y + 560, 70, tB, t69f, rgb=NOTE)
    hold(L(68) + 0.45, E(68), x, y, light=(x, y - 200))
    ctx.frame(L(69) + 0.3, x + 16, y + 6, zoom=Z + 0.006, light=(x + 800, y + 300))
    ctx.frame(E(69) - 0.15, x + 24, y + 8, zoom=Z + 0.012, light=(x + 800, y + 300))

    # ======================================================================== 5C · THE RACE IN REVERSE: ₹5 LAKH AFTER EMI 60 (70-72)
    x, y = ctx.st(5, 2)
    tC = L(70) - 0.8
    t70i, t70f, t70p, t70s, t70q = W(70, "illustration"), W(70, "five"), W(70, "paid"), W(70, "sixtieth"), W(70, "forty-four")
    t71k, t71e, t71t, t71h = W(71, "Keep"), W(71, "ends"), W(71, "thirty-six"), W(71, "three")
    t72t = W(72, "ten")
    inlay(F.S5C_HEAD, x - 1830, y - 690, 100, tC, lit_t=t70i, ghost=True, align="left", font="head")
    txt(F.S5C_NOTE, x - 1830, y - 605, 64, tC)
    lit(F.S5C_SAME, x + 1830, y - 690, 76, tC, t71k, rgb=FINK, align="right")
    PIT, FW, TH_ = 172.0, 142.0, 30.0
    SX, SY = x - 1830, y - 500
    t_pay = t70p + 0.35
    add(StairRow(SX, SY, F.SHARES, tC, pitch=PIT, fw=FW, th=TH_, lay=(tC, 0.01), walk=(t70s, F.PREPAY_AFTER),
                 retint=(t_pay + 0.3, F.PP_SHARES_KEEP_EMI, F.PREPAY_AFTER), lift=(t71t, F.PP_MONTHS_SAVED, 150)))
    xm = SX + 5 * PIT - 15
    add(Rule((xm, SY - 40), (xm, SY + 12 * TH_ + 40), t70s, dur=0.3, width=10, rgb=ACC))
    land(x - 1830, y - 40, 76, F.S5C_AT, t70s, q_from=tC, rgb=ACC, font="condb", spin_rgb=FMUTE)
    land(x - 1830, y + 70, 90, F.S5C_OWED, t70q, q_from=tC, rgb=FINK)
    BXc, BYc = xm + 320, y + 40
    add(ChipBlock([(t70f - 0.1, BXc, BYc + 200), (t70p, BXc, BYc)], 440, 150, t70f - 0.1, kind="prin", label=F.S5C_PAID,
                  size=84, lit_t=t_pay, dur=0.4))
    lit(F.S5C_PAID_SUB, BXc, BYc + 160, 64, t70p + 0.35, t70p + 0.45, rgb=NOTE, align="center")
    add(Arrow((xm + 110, BYc - 85), (xm + 30, SY + 12 * TH_ + 10), t_pay, dur=0.3, width=12, head=44, rgb=ACC))
    x17 = SX + 16 * PIT + FW + 15                          # the new end: after flight 17 (EMI 204)
    add(Rule((x17, SY - 40), (x17, SY + 12 * TH_ + 40), t71h - 0.1, dur=0.3, width=10, rgb=ACC))
    land(SX + 18 * PIT + FW / 2, y - 50, 96, F.S5C_FEWER, t71t, q_from=tC, rgb=ACC, align="center")
    land(x + 1830, y + 55, 68, F.S5C_END, t71h, rgb=FINK, font="condb", align="right")
    # line 72: the interest on one scale (chapter I's 1 lakh = 11 px): ₹54.1 lakh shrinks by ₹10.7 lakh
    t72in = t71t + 0.5
    BX2, BB = x + 100, y + 700
    h0 = F.TOTAL_INTEREST / F.LAKH * LAKH_PX
    h1 = F.PP_INTEREST_KEEP_EMI / F.LAKH * LAKH_PX
    add(InlayBar(BX2, BB, 240, [dict(h=h0, kind="ghost")], t72in, frame=False))
    add(InlayBar(BX2, BB, 240, [dict(keys=[(t72in, h0), (t72t - 0.1, h0), (t72t + 0.35, h1)], kind="int")], t72in))
    txt(F.S5C_INT0[0] + " · " + F.S5C_INT0[1], BX2 + 190, BB - h0 + 45, 66, t72in, rgb=FINK)
    vbracket(BX2 + 150, BB - h0, BB - h1, t72t - 0.05, tick=-30)
    land(BX2 + 200, BB - h1 + 150, 110, F.S5C_SAVE[0], t72t, q_from=t72in, rgb=ACC)
    lit(F.S5C_SAVE[1], BX2 + 200, BB - h1 + 230, 64, t72t - 0.3, t72t, rgb=NOTE)
    txt(F.S5C_INT_HEAD, BX2 + 190, BB - 20, 64, t72in)
    # the camera: arrives pushed in on EMI 60, pulls back as three flights rise out of the stair (the reveal)
    ctx.frame(L(70) + 0.45, x - 820, y - 228, zoom=1.35, strength=0.20, light=(x - 900, y - 250))
    ctx.frame(t71e - 0.25, x - 810, y - 224, zoom=1.36, strength=0.20, light=(x - 900, y - 200))
    ctx.frame(t71t + 0.45, x, y, zoom=Z, strength=0.22, light=(x + 700, y - 150))
    ctx.frame(E(71), x + 6, y + 3, zoom=Z + 0.004, light=(x + 700, y))
    ctx.frame(L(72) + 0.3, x + 12, y + 6, zoom=Z + 0.008, light=(x + 1100, y + 300))
    ctx.frame(E(72) - 0.15, x + 20, y + 8, zoom=Z + 0.012, light=(x + 1100, y + 300))

    # ======================================================================== 5D · SAME END DATE: EVERY TREAD NARROWS (73)
    x, y = ctx.st(5, 3)
    tD = L(73) - 0.8
    t73e, t73d, t73f, t73t = W(73, "end"), W(73, "drops"), W(73, "four"), W(73, "three")
    inlay(F.S5D_HEAD, x - 1830, y - 690, 100, tD, lit_t=t73e, ghost=True, align="left", font="head")
    txt(F.S5C_NOTE, x - 1830, y - 605, 64, tD)
    PIT, FW, TH_ = 100.0, 88.0, 21.0
    SX, SY = x - 1830, y - 520
    fw2 = FW * F.PP_NEW_EMI / F.E                           # tread width = the EMI, to scale
    add(StairRow(SX, SY, F.PP_SHARES_KEEP_END, tD, pitch=PIT, fw=FW, th=TH_, lay=(tD, 0.01), walk=(tD, F.PREPAY_AFTER),
                 narrow=(t73d, fw2, F.PREPAY_AFTER)))
    xm = SX + 5 * PIT - 6
    add(Rule((xm, SY - 30), (xm, SY + 12 * TH_ + 30), tD, dur=0.2, width=8, rgb=ACC))
    txt(F.S5D_MARK, SX, SY + 12 * TH_ + 95, 64, tD)
    # the unit tread (the EMI, to scale) narrows
    RS = 1500.0 / F.E
    KX = x + 300
    txt(F.S4A_EMI_LBL, KX, y - 525, 66, tD)
    add(KeyTread(KX, y - 400, 130, [(tD, F.E * RS), (t73d, F.PP_NEW_EMI * RS)], tD, ref=(F.E * RS, t73d), lit_t=t73d,
                 unlit_t=t73d + 1.6))
    land(KX + F.E * RS / 2 - 80, y - 372, 84, F.rs(F.E), tD, rgb=INK, align="center", t_out=t73d - 0.5)  # the old EMI ...
    land(KX + F.PP_NEW_EMI * RS / 2, y - 372, 84, F.rs(F.PP_NEW_EMI), t73f, q_from=t73d + 0.1, rgb=INK, align="center",
         spin_rgb=(96, 92, 86))                                                             # ... the new one, on its word
    land(x + 1830, y - 525, 110, F.S5D_EMI_DOWN, t73f, q_from=tD, rgb=ACC, align="right")
    land(KX, y - 240, 66, F.S5D_EMI_NEW, t73f + 0.1, rgb=NOTE, font="condb")
    # three balance curves from 0 (ONE SCALE): the original, same EMI, same end date
    CX0, CB, CWd, CH = x - 1500, y + 560, 2000.0, 460.0
    ch = add(BalanceChart(CX0, CB, CWd, CH, F.N, F.P, [
        dict(pts=F.BAL_ORIG, t=tD, dur=0.01, rgb=FINK, width=8, dash=(22, 14)),
        dict(pts=F.BAL_KEEP_EMI, t=tD, dur=0.01, rgb=BRASS_LT, width=10),
        dict(pts=F.BAL_KEEP_END, t=t73e, dur=1.0, rgb=ACC, width=12, glow=True)], tD))
    add(Rule((CX0, CB), (CX0 + CWd, CB), tD, dur=0.3, width=6, rgb=FINK))
    add(Rule((CX0, CB), (CX0, CB - CH - 30), tD, dur=0.3, width=6, rgb=FINK))
    for (v, s_) in F.S5D_CHART[1]:
        add(Rule((CX0 - 26, ch.Y(v)), (CX0, ch.Y(v)), tD, dur=0.2, width=5, rgb=FINK))
        txt(s_, CX0 - 40, ch.Y(v) + 22, 64, tD, align="right")
    txt(F.S5D_CHART[0], CX0 + 30, CB - CH - 20, 64, tD)
    for (m, s_), al, dx in zip(F.S5D_CHART[2], ("center", "right", "left"), (0, 20, -20)):
        add(Rule((ch.X(m), CB), (ch.X(m), CB + 26), tD, dur=0.2, width=5, rgb=FINK))
        txt(s_, ch.X(m) + dx, CB + 90, 64, tD, align=al)
    LX = x + 700
    samples = [(FINK, (22, 14), 8), (BRASS_LT, None, 10), (ACC, None, 12)]
    for k_, lbl in enumerate(F.S5D_LEGEND):
        yy = y + 60 + 95 * k_
        rgb, dash, wd = samples[k_]
        add(Rule((LX, yy - 22), (LX + 140, yy - 22), tD if k_ < 2 else t73e, dur=0.3, width=wd, rgb=rgb, dash=dash))
        if k_ < 2:
            txt(lbl, LX + 180, yy, 70, tD, rgb=FINK)
        else:
            lit(lbl, LX + 180, yy, 70, tD, t73e, rgb=ACC)
    land(LX + 180, y + 470, 110, F.S5D_SAVE[0], t73t, q_from=tD, rgb=ACC)
    lit(F.S5D_SAVE[1], LX + 180, y + 550, 64, t73t - 0.3, t73t, rgb=NOTE)
    hold(L(73) + 0.45, t73f, x, y, light=(x + 700, y - 300))
    ctx.frame(t73t - 0.3, x + 16, y + 6, zoom=Z + 0.008, light=(x, y + 250))
    ctx.frame(E(73) - 0.15, x + 24, y + 8, zoom=Z + 0.012, light=(x + 300, y + 250))

    # ======================================================================== 5E · A TRADE-OFF, NOT ADVICE (74)
    x, y = ctx.st(5, 4)
    tE = L(74) - 0.8
    t74s, t74j, t74e, t74c = W(74, "Spare"), W(74, "jobs"), W(74, "emergency"), W(74, "costlier")
    inlay(F.S5E_HEAD, x - 1830, y - 690, 110, tE, lit_t=t74s, ghost=True, align="left", font="head")
    txt(F.S5E_NOTE, x - 1830, y - 600, 66, tE)
    BXc, BYc = x - 850, y - 20
    add(ChipBlock([(tE, BXc, BYc)], 640, 230, tE, kind="prin", label=F.S5C_PAID, size=110))
    DXs = x + 330
    dest = [(y - 400, t74s + 0.1), (y + 40, t74e), (y + 460, t74c)]
    add(StairRow(DXs - 160, y - 500, F.SHARES[:60], tE, pitch=66, fw=52, th=16, lay=(tE, 0.01), lift=(t74s + 0.3, 12, 50),
                 sfx=False))
    add(Dabba(DXs, y + 40, 150, tE, lit_t=t74e))
    add(ChipBlock([(tE, DXs, y + 460)], 330, 130, tE, kind="int", lit_t=t74c))
    for k_, (dy, tk) in enumerate(dest):
        add(Arrow((BXc + 340, BYc + (dy - BYc) * 0.15), (DXs - 230, dy), tk, dur=0.4, width=12, head=48, rgb=ACC))
        lit(F.S5E_OPTS[k_], DXs + 240, dy + 28, 80, tE, tk, rgb=FINK)
    ctx.frame(L(74) + 0.45, x, y, zoom=Z, light=(x - 600, y - 100))
    ctx.frame(E(74) - 0.15, x + 12, y + 6, zoom=Z + 0.012, light=(x + 700, y))

    # ======================================================================== 5F · THE NEXT CHOICE (75)
    x, y = ctx.st(5, 5)
    tF = L(75) - 0.8
    t75c, t75a, t75m = W(75, "choice"), W(75, "Another"), W(75, "moves")
    inlay(F.S5F_HEAD, x - 1830, y - 690, 110, tF, lit_t=t75a, ghost=True, align="left", font="head")
    lit(F.S5F_ONE, x - 1830, y - 470, 80, tF, t75c - 0.3, rgb=FINK)
    add(StairRow(x - 1830, y - 380, F.SHARES[:96], tF, pitch=84, fw=66, th=20, lay=(tF, 0.01), lift=(tF + 0.2, 24, 60),
                 sfx=False))
    lit(F.S5F_TWO, x - 60, y - 470, 80, tF, t75a, rgb=FINK)
    add(WobbleTread(x + 860, y - 190, 1700, 230, tF, F.FIRST_EMI_INTEREST_SHARE, t75m - 0.15, amp=1.5, freq=0.85,
                    fill_t=tF - 3.0, dur=0.5, lit_t=t75a, sfx=False))
    for k_, (ax, lbl) in enumerate(zip((x + 80, x + 1050), F.S5F_LEVERS)):
        add(Arrow((ax + 300, y - 40), (ax + 300, y + 90), t75m, dur=0.3, width=12, head=44, rgb=ACC))
        lit(lbl, ax + 300, y + 190, 84, tF, t75m, rgb=ACC, align="center", font="head")
    txt(F.UNIT_SHORT, x - 1830, y + 250, 66, tF)
    inlay(F.S5F_NEXT, x + 1250, y + 645, 76, t75m - 0.3, lit_t=t75m, ghost=True, align="right", font="condb", rgb=FINK)
    add(Arrow((x + 1300, y + 620), (x + 1820, y + 620), t75m + 0.25, dur=0.4, width=14, head=60, rgb=ACC))
    ctx.frame(L(75) + 0.45, x, y, zoom=Z, light=(x - 300, y - 200))
    ctx.frame(E(75) - 0.15, x + 12, y + 6, zoom=Z + 0.012, light=(x + 300, y + 100))
    add(Veil(ctx.board, x - 2000, y - 900, x + 2000, y + 840, E(75) + 0.1, strength=0.30))
    # the U board: chalk it earlier and faster than scene.py does (as ch02 / ch03), so the whole board is written as the camera
    # lands (E + 0.50) and reads for about a second; its flash strikes as the camera arrives.
    ctx.marks[5].t_in, ctx.marks[5].dur = E(75) - 0.20, 0.40
    ctx.marks[5].tack.t_in = E(75) + 0.55
