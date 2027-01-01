"""Chapter I · HOW AN EMI IS BUILT, with the hook (lines 1-26; row 1, running RIGHT; stations 1A..1F at x = 0 ... 27,000, y = 0).

1A (1-6)   THE HOOK (frame 0): the question WHY DOES ₹50 LAKH / COST ₹1.04 CRORE? and two bars inlaid in the terrazzo on ONE
           rupee scale: BORROWED ₹50 LAKH (white chips) and REPAID ₹1.04 CRORE (the same ₹50 lakh of white + a grey block on
           top). Line 3: the ILLUSTRATION plate (its assumptions, the 8.5% note with SBI's dated card range). Line 4: the repaid
           bar's 240 treads (nosings, every 12th = a year) and THE UNIT: one big tread = one EMI = ₹43,391. Line 5: the grey
           block bracketed, ₹54.1 LAKH lands; line 6: it turns red-oxide (INTEREST) and a dashed outline of the loan beside it
           shows it is taller: ₹54.1 LAKH > ₹50 LAKH.
1B (7-11)  TEN YEARS IN (same rupee scale): the PAID column fills tread by tread (120 EMIs) past the ₹50 LAKH LINE to ₹52.1
           LAKH; the LOAN column drains only from ₹50 to ₹35.0 LAKH (STILL OWED). Right: three files tied with cotton tape
           (the open questions A, B, C), each question lit on its word.
1C (12-15) ONE EMI: one big blank tread (₹43,391); STILL OWED (a white column) and INTEREST FIRST; the rule INTEREST = BALANCE
           × 8.5% ÷ 12 and a ring of 12 month segments, one lit (0.708% A MONTH); the tread fills: red-oxide for the interest
           (its true share), white for the rest (THE REST REPAYS THE LOAN).
1D (16-19) EMI 1 and EMI 2 as two treads of a flight: ₹50,00,000 owed, ₹35,417 interest, ₹7,974 off the loan, 82% INTEREST;
           then ₹49,92,026 owed (₹50,00,000 − ₹7,974), ₹35,360 and ₹8,031.
1E (20-21) YEAR 1: a flight of 12 two-tone treads; ₹4.21 LAKH interest vs ₹99,511 off the loan; a green 80% line across it.
1F (22-26) THE WHOLE LOAN: 20 flights x 12 treads laid flight by flight (the red recedes); EMI 143 ringed (YEAR 12: PRINCIPAL
           WINS); EMI 166 (YEAR 14: 50% REPAID); flights 1-10 walked: 10 YEARS: ₹15.0 LAKH OF ₹50 LAKH · 30% · UNDER A THIRD; a
           NEW tied file A opens (answer A); 30 YEARS?; NEXT: II · THE TENURE TRADE; the accent arrow out RIGHT.
Facts from ctx.F only; every figure lands at once on its word (a lit slip, a lit Inlay label or ctx.Land with "?" before).
"""
import kit

from items import (ACC, ACC_DK, BRASS, BRASS_LT, FINK, FMUTE, GHOST, INK, MUTE, Arrow, Bracket, Flight, InlayBar, Inlay,
                   LitTxt, MonthRing, Ring, Rule, Slip, Stair, TiedFile, Tread, Veil)

LAKH_PX = 11.0                     # THE rupee scale of chapter I: 1 lakh = 11 world px (borrowed vs repaid; paid vs owed)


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

    def inlay(text, x, y, size, t_in, lit_t=None, **k):
        return add(Inlay(text, x, y, size, t_in, lit_t=lit_t, **k))

    def txt(text, x, y, size, t_in, rgb=FMUTE, font="condb", align="left", **k):
        return add(kit.Txt(text, x, y, size, t_in, rgb=rgb, font=font, align=align, track=k.pop("track", 0.03), **k))

    def land(x, y, size, text, t, q_from=None, rgb=FINK, align="left", font="fig", **k):
        """a fact that lands at once on its word ("?" for each digit from q_from)"""
        return add(ctx.Land(x, y, size, 1.0, t, fmt=lambda v, s=text: s, align=align, rgb=rgb, font=font,
                            spin_from=q_from, **k))

    def vbracket(x, y0, y1, t, tick=-50, width=10, rgb=ACC):
        """a vertical bracket drawn on at x from y0 to y1 (ticks point LEFT when tick < 0)"""
        add(Rule((x + tick, y0), (x, y0), t, dur=0.2, width=width, rgb=rgb))
        add(Rule((x, y0), (x, y1), t + 0.1, dur=0.4, width=width, rgb=rgb))
        add(Rule((x, y1), (x + tick, y1), t + 0.45, dur=0.2, width=width, rgb=rgb))

    # ======================================================================== 1A · THE HOOK (lines 1-6), frame 0
    x, y = ctx.st(1, 0)
    T0 = -1.0
    inlay(F.HOOK_Q[0], x - 1830, y - 610, 128, T0, align="left", track=0.01, font="head")       # WHY DOES ₹50 LAKH
    inlay(F.HOOK_Q[1], x - 1830, y - 455, 128, T0, align="left", track=0.01, font="head", rgb=ACC)   # COST ₹1.04 CRORE?
    # the bars, on ONE scale (1 lakh = 11 px): borrowed ₹50 lakh; repaid = the same ₹50 lakh + the interest block
    BASE = y + 600
    XB, XR, BW = x - 60, x + 620, 500
    h_loan = F.P / F.LAKH * LAKH_PX
    h_int = F.TOTAL_INTEREST / F.LAKH * LAKH_PX
    t3i, t4n, t4e = W(3, "illustration"), W(4, "two hundred"), W(4, "forty-three")
    t5, t6i, t6m = W(5, "fifty-four"), W(6, "interest"), W(6, "more")
    add(InlayBar(XB, BASE, BW, [dict(h=h_loan, kind="prin")], T0))
    add(InlayBar(XR, BASE, BW, [dict(h=h_loan, kind="prin"), dict(h=h_int, kind="neutral", to=(t6i - 0.1, "int"))], T0,
                 ribs=(F.TREADS, t4n)))
    txt(F.A_BORROWED["head"], XB, BASE + 95, 80, T0, rgb=FINK, align="center")
    txt(F.A_REPAID["head"], XR, BASE + 95, 80, T0, rgb=FINK, align="center")
    land(XB, BASE - h_loan - 45, 104, F.A_BORROWED["fig"], T0, align="center", sfx=False)
    land(XR, BASE - h_loan - h_int - 45, 104, F.A_REPAID["fig"], T0, align="center", sfx=False)
    txt(F.A_LOAN_PART, XR, BASE - h_loan / 2 + 30, 70, T0, rgb=INK, align="center")
    txt(F.SCALE_NOTE, XR, BASE - h_loan - h_int - 175, 66, T0, rgb=FMUTE, font="condb", align="center")
    # line 3: the illustration plate (no figure carries a value that is not already on screen at frame 0)
    inlay("ILLUSTRATION · COMPUTED", x - 1830, y - 300, 78, T0, lit_t=t3i - 0.1, ghost=True, align="left", font="condb", rgb=ACC)
    inlay(F.ASSUME_A, x - 1830, y - 215, 70, t3i - 0.3, lit_t=t3i, align="left", font="condb", track=0.02, worn=False)
    for k_, part in enumerate(F.ASSUME_B.split(" · ")):          # (figures: hidden until "illustration")
        inlay(part, x - 1830, y - 140 + 70 * k_, 66, t3i - 0.1 + 0.1 * k_, lit_t=t3i + 0.2 + 0.1 * k_, align="left",
              font="cond", track=0.02, rgb=FMUTE, worn=False)
    # line 4: the unit: one big tread = one EMI; the repaid bar's 240 treads
    TX, TY, TW, TH = x - 1830 + 640, y + 130, 1280, 150
    add(Tread(TX, TY, TW, TH, T0, F.FIRST_EMI_INTEREST_SHARE, fill_t=None, lit_t=t4e, unlit_t=t5))
    land(TX, TY + 34, 96, F.rs(F.E), t4e, q_from=T0, rgb=INK, align="center", spin_rgb=(96, 92, 86))
    slip(x - 1830, y + 400, 1300, 310, t4n - 0.2, t4e, F.UNIT_TREAD, F.UNIT_TREAD_SUB.split(" · "), size=80, sub_size=68,
         sub_fonts=["cond", "cond"], sub_rgbs=[MUTE, MUTE], title_rgb=ACC_DK, title_early=False)
    # line 5: the grey block bracketed, ₹54.1 LAKH lands; line 6: red-oxide = INTEREST, taller than the loan
    top_int, top_loan = BASE - h_loan - h_int, BASE - h_loan
    vbracket(XR + BW / 2 + 70, top_int, top_loan, t5 - 0.35, tick=-45)
    land(XR + BW / 2 + 130, top_int + 150, 96, F.A_INT_PART["fig"], t5, q_from=t5 - 0.4, rgb=FINK)
    inlay(F.A_INT_PART["head"], XR + BW / 2 + 130, top_int + 260, 84, t6i - 0.3, lit_t=t6i - 0.05, align="left",
          font="condb", rgb=ACC)
    ghost_x = XR + BW / 2 + 260
    add(Rule((ghost_x, top_loan), (ghost_x, top_loan - h_loan), t6m - 0.2, dur=0.5, width=8, rgb=BRASS_LT, dash=(26, 18)))
    add(Rule((ghost_x - 40, top_loan - h_loan), (ghost_x + 40, top_loan - h_loan), t6m + 0.2, dur=0.2, width=8, rgb=BRASS_LT))
    txt(F.A_GT, XR + BW / 2 + 130, top_loan - 40, 68, t6m + 0.1, rgb=ACC)
    ctx.frame(0.0, x - 330, y, zoom=Z - 0.012, strength=0.22, light=(x - 300, y - 100))     # frame 0: the hook centred
    ctx.frame(L(3) + 0.2, x - 250, y + 2, zoom=Z - 0.008, strength=0.22, light=(x - 600, y - 100))
    ctx.frame(t4e + 0.3, x - 120, y + 4, zoom=Z - 0.004, strength=0.22, light=(x - 600, y + 200))
    ctx.frame(t5 + 0.2, x + 20, y + 6, zoom=Z, strength=0.22, light=(x + 700, y - 100))
    ctx.frame(E(6) - 0.15, x + 26, y + 8, zoom=Z + 0.004, strength=0.22, light=(x + 800, y - 150))

    # ======================================================================== 1B · TEN YEARS IN; THE OPEN QUESTIONS (lines 7-11)
    x, y = ctx.st(1, 1)
    tB = L(7) - 0.8
    t7, t7f = W(7, "Ten"), W(7, "fifty-two")
    t8w, t8t = W(8, "whole"), W(8, "thirty-five")
    inlay(F.B_HEAD, x - 1830, y - 640, 104, tB, lit_t=t7, ghost=True, align="left", font="head")
    BASE = y + 600
    XP, XL, BW = x - 1480, x - 760, 500
    h_paid = F.B_PAID / F.LAKH * LAKH_PX
    h_owed = F.B_OWED / F.LAKH * LAKH_PX
    add(InlayBar(XP, BASE, BW, [dict(keys=[(t7, 0.0), (t7f, h_paid)], kind="prin")], tB, ribs=(F.B_YEARS * 12, t7)))
    add(InlayBar(XL, BASE, BW, [dict(keys=[(t7, h_loan), (t8t, h_owed)], kind="prin"),
                                dict(keys=[(t7, 0.0), (t8t, h_loan - h_owed)], kind="ghost")], tB))
    txt(F.B_PAID_LBL, XP, BASE + 95, 76, tB, rgb=FINK, align="center")
    txt(F.B_OWED_LBL, XL, BASE + 95, 76, tB, rgb=FINK, align="center")
    land(XP, BASE - h_paid - 45, 96, F.B_PAID_FIG, t7f, q_from=tB, align="center")
    land(XL, BASE - h_owed - 45, 96, F.B_OWED_FIG, t8t, q_from=tB, align="center", rgb=ACC)
    line_y = BASE - h_loan                                    # the ₹50 lakh line across both columns
    add(Rule((XP - BW / 2 - 80, line_y), (XL + BW / 2 + 80, line_y), t8w - 0.25, dur=0.5, width=8, rgb=BRASS_LT, dash=(26, 18)))
    txt("₹50 LAKH LINE", XL + BW / 2 + 110, line_y + 22, 64, t8w - 0.1, rgb=BRASS_LT, font="condb")
    txt("1 LINE = 1 EMI PAID · " + F.ILLUSTRATION, x - 1830, y - 555, 66, t7 + 0.4, rgb=FMUTE, font="cond")
    # the three open questions: files tied with cotton tape (stages open a NEW file at each answer)
    tq = [W(9, "third"), W(10, "fifty"), W(11, "three times")]
    lit_q = [L(9) + 0.1, L(10) + 0.1, L(11) + 0.1]
    for k, key in enumerate("ABC"):
        fy = y - 470 + k * 470
        f_ = add(TiedFile(x + 1050, fy, 1500, 400, tB, key, list(F.LOOPS[key]), lit_t=lit_q[k], size=70))
        ctx.loops.append(f_)
    hold(L(7) + 0.35, E(8), x, y, light=(x - 1100, y))
    ctx.frame(L(9) + 0.25, x + 30, y + 6, zoom=Z + 0.006, light=(x + 900, y - 300))
    ctx.frame(L(10) + 0.25, x + 34, y + 8, zoom=Z + 0.008, light=(x + 900, y))
    ctx.frame(L(11) + 0.25, x + 38, y + 10, zoom=Z + 0.010, light=(x + 900, y + 300))
    ctx.frame(E(11) - 0.15, x + 42, y + 12, zoom=Z + 0.012, light=(x + 500, y + 100))

    # ======================================================================== 1C · ONE EMI (lines 12-15)
    x, y = ctx.st(1, 2)
    tC = L(12) - 0.8
    t12 = W(12, "single")
    t13i, t13o = W(13, "interest"), W(13, "owed")
    t14, t14t = W(14, "Eight"), W(14, "twelfth")
    t15, t15l = W(15, "left"), W(15, "pays")                  # the white part fills on "pays" (pinned before the move)
    inlay(F.C_HEAD, x - 1830, y - 620, 118, tC, lit_t=t12 - 0.1, ghost=False, align="left", font="head")
    TW, TH = 3400, 300
    tr = add(Tread(x, y - 300, TW, TH, tC, F.FIRST_EMI_INTEREST_SHARE, fill_t=t15 - 0.1, dur=1.0, white_t=t15l - 0.2,
                   lit_t=t12, unlit_t=t13i))
    sx = tr.split_x()
    add(Bracket(x - TW / 2, sx - 30, y - 110, t13i - 0.1, tick=-40, width=10, rgb=ACC))
    inlay(F.C_FIRST, x - TW / 2, y - 20, 84, t13i - 0.3, lit_t=t13i - 0.05, align="left", font="condb", rgb=ACC)
    add(Bracket(sx + 30, x + TW / 2, y - 110, t15l - 0.25, tick=-40, width=10, rgb=FINK))
    inlay(F.C_REST, x + TW / 2, y - 20, 80, t15l - 0.45, lit_t=t15l - 0.15, align="right", font="condb", rgb=FINK)
    # what is still owed: a white column (₹50 lakh at the chapter's scale, shrunk to fit: 0.9 lakh px)
    XO, BO = x - 1600, y + 700
    add(InlayBar(XO, BO, 360, [dict(h=h_loan * 0.82, kind="prin")], tC))
    inlay(F.C_OWED, XO, BO - h_loan * 0.82 - 40, 72, tC, lit_t=t13o - 0.1, ghost=True, align="center", font="condb")
    # the rule and the twelve months
    inlay(F.C_RULE, x - 1260, y + 300, 92, t14 - 0.4, lit_t=t14 - 0.1, align="left", font="head")
    inlay(F.C_MONTH, x - 1260, y + 420, 80, t14t - 0.3, lit_t=t14t, align="left", font="condb", rgb=ACC)
    txt(F.C_MONTHLY_RESTS, x - 1260, y + 510, 64, t14t + 0.2, rgb=FMUTE, font="cond")
    add(MonthRing(x + 1430, y + 400, 230, t14 - 0.2, lit_t=t14t, width=64))
    inlay("÷ 12", x + 1430, y + 432, 96, t14 - 0.2, lit_t=t14t, align="center", font="head", ghost=True)
    hold(L(12) + 0.35, E(13), x, y, light=(x, y - 250))
    ctx.frame(L(14) + 0.3, x + 20, y + 6, zoom=Z + 0.006, light=(x + 100, y + 350))
    ctx.frame(L(15) + 0.3, x + 26, y + 8, zoom=Z + 0.010, light=(x, y - 250))
    ctx.frame(E(15) - 0.15, x + 32, y + 10, zoom=Z + 0.012, light=(x, y - 250))

    # ======================================================================== 1D · EMI 1 AND EMI 2 (lines 16-19)
    x, y = ctx.st(1, 3)
    tD = L(16) - 0.8
    t16 = W(16, "fifty")
    t17 = W(17, "thirty-five")
    t18, t18e = W(18, "seven"), W(18, "eighty")
    t19b, t19l = W(19, "balance"), W(19, "interest")         # EMI 2's figures land on "interest" (pinned ~1 s)
    TL, TR_, TH = x - 880, x + 1830, 250
    TWd = TR_ - TL
    T1Y, T2Y = y - 330, y - 330 + TH
    t1 = add(Tread((TL + TR_) / 2, T1Y, TWd, TH, tD, F.D1["interest"] / F.E, fill_t=t17 - 0.35, dur=0.6, white_t=t18 - 0.3))
    t2 = add(Tread((TL + TR_) / 2, T2Y, TWd, TH, t19b - 0.6, F.D2["interest"] / F.E, fill_t=t19b - 0.3, dur=0.5,
                   white_t=t19b))
    txt(F.D_INT_LBL, TL, T1Y - TH / 2 - 40, 68, t17 - 0.3, rgb=FMUTE, font="condb")
    txt(F.D_PRIN_LBL, TR_, T1Y - TH / 2 - 40, 68, t18 - 0.3, rgb=FMUTE, font="condb", align="right")
    for (ty, lbl, t_l) in ((T1Y, F.D_EMI1, tD), (T2Y, F.D_EMI2, t19b - 0.6)):
        txt(lbl, x - 1830, ty - 40, 80, t_l, rgb=BRASS_LT, font="head")
        txt("OWED", x - 1830, ty + 95, 64, t_l, rgb=FMUTE, font="cond")
    land(x - 1830, T1Y + 40, 84, F.D1_OWED, t16, q_from=tD)
    land(x - 1830, T2Y + 40, 84, F.D2_OWED, t19b, q_from=t19b - 0.6)
    s1x = t1.split_x()
    land((TL + s1x) / 2, T1Y + 38, 112, F.D1_INT, t17, q_from=tD, rgb=FINK, align="center")
    land((s1x + TR_) / 2, T1Y + 32, 84, F.D1_PRIN, t18, q_from=tD, rgb=INK, align="center")
    s2x = t2.split_x()
    land((TL + s2x) / 2, T2Y + 38, 112, F.D2_INT, t19l, q_from=t19b - 0.6, rgb=FINK, align="center")
    land((s2x + TR_) / 2, T2Y + 32, 84, F.D2_PRIN, t19l, q_from=t19b - 0.6, rgb=INK, align="center")
    land(x - 880, y + 330, 150, F.D1_SHARE, t18e, q_from=t18 - 0.2, rgb=ACC)
    add(Ring((TL + s1x) / 2, T1Y, 0.5 * (s1x - TL) + 30, t18e + 0.05, width=10, rgb=ACC, ry=TH / 2 + 40, dur=0.45))
    txt(f"{F.D1_OWED} − {F.D1_PRIN} = {F.D2_OWED}", x - 880, y + 470, 72, t19b, rgb=FINK)
    txt("INTEREST FOLLOWS THE BALANCE, MONTH BY MONTH", x - 880, y + 560, 66, t19b + 0.3, rgb=FMUTE, font="cond")
    hold(L(16) + 0.35, E(17), x, y, light=(x + 300, y - 250))
    ctx.frame(L(18) + 0.3, x + 20, y + 6, zoom=Z + 0.006, light=(x, y))
    ctx.frame(L(19) + 0.3, x + 26, y + 8, zoom=Z + 0.010, light=(x + 300, y - 100))
    ctx.frame(E(19) - 0.15, x + 32, y + 10, zoom=Z + 0.012, light=(x + 300, y - 100))

    # ======================================================================== 1E · YEAR 1 (lines 20-21)
    x, y = ctx.st(1, 4)
    tE = L(20) - 0.8
    t20f, t20o = W(20, "four"), W(20, "one lakh")
    t21, t21e = W(21, "twelve"), W(21, "eighty")
    inlay(F.E_HEAD, x - 1830, y - 640, 104, tE, lit_t=L(20) + 0.1, ghost=True, align="left", font="head")
    FW_, FTH = 1900, 100
    FXc, FY0 = x + 1830 - FW_ / 2 - 40, y - 560
    add(Flight(FXc, FY0, FW_, FTH, F.SHARES[:12], L(20) + 0.1, wave=0.07))
    txt("INTEREST", x - 1830, y - 330, 76, tE, rgb=FMUTE, font="condb")
    land(x - 1830, y - 170, 140, F.E_INT, t20f, q_from=tE, rgb=FINK)
    txt(F.D_PRIN_LBL, x - 1830, y + 20, 76, tE, rgb=FMUTE, font="condb")
    land(x - 1830, y + 170, 120, F.E_PRIN, t20o, q_from=tE, rgb=FINK)
    txt("YEAR 1 · " + F.ILLUSTRATION + " · " + F.COMPUTED, x - 1830, y + 300, 64, t20o + 0.3, rgb=FMUTE, font="cond")
    x80 = FXc - FW_ / 2 + 0.80 * FW_
    add(Rule((x80, FY0 - 30), (x80, FY0 + 12 * FTH + 30), t21e - 0.25, dur=0.6, width=12, rgb=ACC))
    txt(F.E_80, x80, FY0 - 60, 66, t21e - 0.1, rgb=ACC, align="center")
    txt(F.E_ALL80, x - 1830, y + 520, 84, t21e + 0.1, rgb=ACC, font="head")
    hold(L(20) + 0.35, E(20), x, y, light=(x, y))
    ctx.frame(L(21) + 0.3, x + 20, y + 6, zoom=Z + 0.008, light=(x + 600, y - 100))
    ctx.frame(E(21) - 0.15, x + 26, y + 8, zoom=Z + 0.012, light=(x + 400, y))

    # ======================================================================== 1F · THE WHOLE LOAN: 240 TREADS (lines 22-26)
    x, y = ctx.st(1, 5)
    tF = L(22) - 0.8
    t22y, t22s, t22g = W(22, "Year"), W(22, "shrinks"), W(22, "grows")
    t23, t23w = W(23, "forty"), W(23, "win")
    t24, t24f = W(24, "sixty"), W(24, "fourteen")
    t25t, t25h = W(25, "ten years"), W(25, "third")
    t26 = W(26, "thirty")
    inlay(F.F_HEAD, x - 1830, y - 690, 96, tF, lit_t=t22y - 0.1, ghost=True, align="left", font="head")
    X0, Y0, FWS, PITCH, THS = x - 1830, y - 430, 124.0, 150.0, 70.0
    lay = [t22y - 0.3 + (t22g + 0.4 - t22y) * k / 19.0 for k in range(20)]
    st = add(Stair(X0, Y0, F.SHARES, lay, fw=FWS, th=THS, pitch=PITCH, per=12, label_size=64,
                   walk=(t25t - 0.1, t25t + 0.9, F.B_YEARS * 12)))
    # EMI 143: ringed, labelled above the stair
    r143 = st.tread_rect(F.CROSSOVER_MONTH)
    add(Ring(r143.centerX(), r143.centerY(), 92, t23 - 0.05, width=10, rgb=ACC, ry=60))
    add(Rule((r143.centerX(), r143.top() - 70), (r143.centerX(), y - 540), t23 + 0.05, dur=0.3, width=8, rgb=ACC))
    land(r143.centerX() - 20, y - 575, 80, F.F_CROSS + ": PRINCIPAL WINS", t23, q_from=None, rgb=ACC, font="condb")
    # EMI 166: marked, labelled below the stair
    r166 = st.tread_rect(F.HALF_REPAID_MONTH)
    add(Ring(r166.centerX(), r166.centerY(), 92, t24 - 0.05, width=10, rgb=FINK, ry=60))
    add(Rule((r166.centerX(), r166.bottom() + 40), (r166.centerX(), y + 450), t24 + 0.05, dur=0.3, width=8, rgb=FINK))
    land(r166.centerX() - 20, y + 520, 76, F.F_HALF + ": 50% REPAID", t24, rgb=FINK, font="condb")
    # line 25: ten years walked: under a third of the loan
    add(Bracket(X0, X0 + 9 * PITCH + FWS, y + 450, t25t, tick=-40, width=10, rgb=ACC))
    land(X0, y + 530, 76, f"10 YEARS: {F.lakh(F.B_REPAID)} OF {F.lakh(F.P, 0)}", t25t + 0.2, rgb=FINK, font="condb")
    land(X0, y + 640, 76, F.B_SHARE_LBL, t25h, rgb=ACC, font="condb")
    fa = add(TiedFile(x + 1560, y - 40, 500, 360, tF, "A", [], open_t=t25h + 0.1, size=60))
    ctx.answer_A = fa
    inlay(F.ANSWER_A[0], x + 1560, y + 230, 74, t25h + 0.2, lit_t=t25h + 0.5, align="center", font="condb", rgb=ACC)
    # line 26: thirty years? and the hand-off
    inlay(F.F_30, x + 1560, y + 425, 100, t26 - 0.3, lit_t=t26, align="center", font="head", rgb=ACC)
    inlay(F.F_NEXT, r166.centerX() - 20, y + 640, 74, t26 - 0.2, lit_t=t26 + 0.1, align="left", font="condb", rgb=FINK)
    add(Arrow((x + 1300, y + 620), (x + 1820, y + 620), t26 + 0.3, dur=0.4, width=14, head=60, rgb=ACC))
    hold(L(22) + 0.35, E(22), x, y, light=(x, y))
    ctx.frame(L(23) + 0.3, x + 20, y + 6, zoom=Z + 0.004, light=(x - 100, y - 200))
    ctx.frame(L(24) + 0.3, x + 26, y + 8, zoom=Z + 0.008, light=(x + 200, y + 100))
    ctx.frame(L(25) + 0.3, x + 30, y + 10, zoom=Z + 0.010, light=(x - 800, y + 200))
    ctx.frame(E(26) - 0.15, x + 36, y + 12, zoom=Z + 0.012, light=(x + 600, y + 300))
    add(Veil(ctx.board, x - 2000, y - 900, x + 2000, y + 840, E(26) + 0.1, strength=0.30))
    # (stage 3) the U board: scene.py chalks the payoff at E + 0.30 over 0.55 s a line (the last line ends at E + 1.15, after the
    # camera has begun to leave at E + 1.10). Chalk it earlier and faster, as ch02-ch05 do, so the whole board is written as the
    # camera lands (E + 0.50) and reads for about a second; its flash strikes as the camera arrives. Nothing else in chapter I changes.
    ctx.marks[1].t_in, ctx.marks[1].dur = E(26) - 0.20, 0.40
    ctx.marks[1].tack.t_in = E(26) + 0.55
