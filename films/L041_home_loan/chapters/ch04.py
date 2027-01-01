"""Chapter IV · THE TENURE-CREEP TRAP (lines 52-65; row 4, y = 9,000, running LEFT; stations 4A..4F at x = 27,000 ... 0).
Pays open question B.

4A (52-54) THE 2022–23 RISE, ON ONE LOAN (the ILLUSTRATION: F.ASSUME_SHOCK on screen): the rate as steps from 0 (6.75% for the
           first 12 EMIs on "six", the jump to 9.25% from EMI 13 on "nine", +2.5 POINTS bracketed on "two": the same rise as
           III's repo and SBI's EBLR); two treads at the same width (the EMI ₹38,018, kept): EMI 1 fills two-tone (₹28,125 +
           ₹9,893); EMI 13 fills almost all red-oxide on "thirty-seven" (₹37,598 of ₹38,018; ₹420 off the loan; 98.9%).
4B (55-58) SAME EMI · THE STAIR KEEPS GOING (chapter IV's revealing move): the camera arrives pushed in on the first 20 years
           of flights (the planned end marked) and pulls back as 30 more years of flights are laid down the station, row by
           row, each row darker (further down the well): 599 EMIs on "ninety-nine", 49 YEARS 11 MONTHS on "fifty"; keeping
           the end date would need ₹45,498 (+20%); line 56: two red-oxide columns on one scale rise (₹1.78 CRORE on "one",
           ₹41.2 LAKH on "forty-one"); line 57: ABOVE 9.35% on "nine", a tread fills ALL red-oxide and its interest spills past
           its end (the balance grows: never ends; negative amortisation, which the RBI's 2023 rules forbid); line 58: the 30
           extra years turn to pale dashed outlines on "arithmetic" (arithmetic only) and the ILLUSTRATION label is bracketed.
4C (59-60) WHAT THE RBI FOUND: the RBI's 10 Aug 2023 sentence on a RECREATION card (no emblem, no letterhead, no official
           named), marked on "several", "elongation", "Without", "consent"; answer B: a NEW tied file B (1B's question on its
           slip) is untied on "consent" and ringed: B · ANSWERED / THE EMI WAS KEPT, / SO THE TENURE STRETCHED.
4D (61-62) THE RBI'S 2023 RESET RULES (circular 18 Aug 2023; existing and new loans by 31 Dec 2023): slips lit one by one
           (AT SANCTION on "sanction", ANY INCREASE on "increase"); AT A RESET, THE BORROWER CHOOSES: four tread pictures lit on
           their words (a wider tread, more treads, some of each, treads lifted out).
4E (63-64) the all-red tread returns and a green stop bar cuts its overflow on "amortisation" (NEVER A GROWING BALANCE); a generic
           quarterly statement (the RBI's list of contents) with NUMBER OF EMIs LEFT marked on "instalments"; FIXED-RATE SWITCH?
           the RBI's wording before and after 1 Oct 2025 ("shall provide the option" struck on "Since"; "may, at its option,
           provide a choice" marked on "only").
4F (65)    FEWER TREADS? the example's 240 treads; the last 36 rise out as a question; NEXT: V · PAYING EARLY and the green
           arrow out LEFT; the station sinks back.
Facts from ctx.F only (the FILM, STAGE-2 and STAGE-3 BLOCKS); every figure lands at once on its word ("?" before).
"""
import kit

from items import (ACC, BRASS_LT, FINK, FMUTE, INK, Arrow, Bracket, FormCard, Inlay, KeyTread, LitTxt, OverTread, Ping,
                   RecCard, Ring, Rule, SlipPale, StairRow, StepLine, TiedFile, Tread, Veil)

NOTE = (226, 220, 206)


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    Z = 0.9105

    def hold(t_a, t_b, x, y, z=Z, dz=0.012, light=None, strength=0.22, radius=None):
        """two keys (a slow drift in) that hold a station from t_a to t_b (even rows drift LEFT)"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light, radius=radius)
        if t_b - t_a > 0.15:
            ctx.frame(t_b, x - 8, y + 4, zoom=z + dz, strength=strength, light=light, radius=radius)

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

    Q = (96, 92, 86)

    # ======================================================================== 4A · THE 2022–23 RISE, ON ONE LOAN (52-54)
    x, y = ctx.st(4, 0)
    tA = L(52) - 0.8
    t52i, t52y, t52s, t52e = W(52, "illustration"), W(52, "years"), W(52, "six"), W(52, "thirty-eight")
    t53y, t53s, t53t, t53n = W(53, "year"), W(53, "same"), W(53, "two"), W(53, "nine")
    t54t, t54n, t54i = W(54, "thirty-seven"), W(54, "next"), W(54, "interest")
    inlay(F.S4A_HEAD, x - 1830, y - 690, 104, tA, lit_t=t52i, ghost=True, align="left", font="head")
    txt(F.ASSUME_SHOCK, x - 1830, y - 605, 64, tA)
    land(x + 1830, y - 660, 84, F.S4A_TERMS, t52y, q_from=tA, rgb=FINK, font="condb", align="right", spin_rgb=FMUTE)
    # the rate as steps, from 0 (EMIs 1-24)
    XA, XB, BASE, PPT = x - 1640, x - 330, y + 330, 70.0

    def X(m):
        return XA + m / 24.0 * (XB - XA)

    def Y(v):
        return BASE - v * PPT

    add(Rule((XA, BASE), (XB, BASE), tA, dur=0.4, width=8, rgb=FINK))
    add(Rule((XA, BASE), (XA, Y(10) - 30), tA, dur=0.4, width=8, rgb=FINK))
    for (v, s_) in F.S4A_YTICKS:
        if v > 0:
            add(Rule((XA, Y(v)), (XB, Y(v)), tA + 0.1, dur=0.5, width=4, rgb=(92, 88, 82), dash=(22, 18)))
        add(Rule((XA - 30, Y(v)), (XA, Y(v)), tA, dur=0.2, width=6, rgb=FINK))
        txt(s_, XA - 45, Y(v) + 22, 64, tA, align="right")
    txt(F.S4A_AXIS, XA + 30, Y(10) + 22, 64, tA)
    for k_, s_ in enumerate(F.S4A_XTICKS):
        add(Rule((X(12 * (k_ + 1)), BASE), (X(12 * (k_ + 1)), BASE + 30), tA, dur=0.2, width=6, rgb=FINK))
        txt(s_, X(12 * k_ + 6), BASE + 95, 64, tA, align="center")
    rA, rB = F.SHOCK_START * 100, F.SHOCK_RATE_AFTER * 100
    add(StepLine([(XA, X(12), Y(rA), t52s), (X(12), XB, Y(rB), t53n)], tA, rgb=ACC, width=14, dur=0.5))
    land(XA + 30, Y(rA) + 88, 96, F.SHOCK_PCT_A, t52s, q_from=tA, rgb=ACC)
    land(XB, Y(rB) - 40, 96, F.SHOCK_PCT_B, t53n, q_from=tA, rgb=ACC, align="right")
    lit(F.S4A_FROM, X(12) + 30, Y(rB) + 80, 66, t53n - 0.3, t53n, rgb=NOTE)
    vbracket(X(12) - 30, Y(rA), Y(rB), t53t - 0.3, tick=-35)
    land(X(12) - 80, (Y(rA) + Y(rB)) / 2 + 30, 84, F.S4_RISE, t53t, rgb=ACC, font="head", align="right")
    lit(F.S4A_BACK[0], XA - 190, BASE + 205, 64, t53s - 0.3, t53s, rgb=NOTE)
    lit(F.S4A_BACK[1], XA - 190, BASE + 280, 64, t53s - 0.3, t53s, rgb=NOTE)
    # two treads, the same width (the EMI, kept): EMI 1 and EMI 13
    TX, TW, TH = x - 30, 1800.0, 160.0
    land(TX, y - 420, 120, F.S4A_EMI, t52e, q_from=tA, rgb=ACC)
    txt(F.S4A_EMI_LBL, TX + 600, y - 425, 70, tA)
    land(TX, y - 250, 76, F.S4A_T1, t52s + 0.1, q_from=tA, rgb=FINK, font="condb", spin_rgb=FMUTE)
    s1 = F.SHOCK_SHARES[0]
    add(Tread(TX + TW / 2, y - 140, TW, TH, tA, s1, fill_t=t52e - 0.1, dur=0.45))
    land(TX + TW * s1 / 2, y - 112, 76, F.S4A_T1_INT, t52e + 0.5, rgb=FINK, align="center")
    land(TX + TW * (1 + s1) / 2, y - 114, 64, F.S4A_T1_PRIN, t52e + 0.6, rgb=INK, align="center", font="condb")
    land(TX, y + 60, 76, F.S4A_T13, t53n, q_from=tA, rgb=FINK, font="condb", spin_rgb=FMUTE)
    s13 = F.SHOCK_SHARES[F.RISE_AFTER]
    add(Tread(TX + TW / 2, y + 170, TW, TH, tA, s13, fill_t=t54t - 0.25, dur=0.45, lit_t=t54t + 0.1, unlit_t=t54t + 1.8))
    land(TX + TW * 0.45, y + 198, 96, F.S4A_INT13, t54t, q_from=tA, rgb=FINK, align="center", spin_rgb=(200, 190, 176))
    xs = TX + TW * (1 + s13) / 2
    add(Rule((xs, y + 265), (xs, y + 300), t54n, dur=0.2, width=8, rgb=ACC))
    land(TX + TW, y + 375, 76, F.S4A_PRIN13, t54n, rgb=ACC, font="condb", align="right")
    land(TX, y + 375, 66, F.S4A_SHARE13, t54i, rgb=NOTE, font="condb")
    txt(F.S4A_UNIT, x - 1830, y + 690, 64, tA)
    hold(L(52) + 0.45, E(52), x, y, light=(x - 900, y))
    ctx.frame(L(53) + 0.3, x - 14, y + 6, zoom=Z + 0.006, light=(x - 900, y - 100))
    ctx.frame(L(54) + 0.3, x - 18, y + 8, zoom=Z + 0.010, light=(x + 800, y + 150))
    ctx.frame(E(54) - 0.15, x - 26, y + 10, zoom=Z + 0.016, light=(x + 800, y + 150))

    # ======================================================================== 4B · SAME EMI: THE STAIR KEEPS GOING (55-58)
    x, y = ctx.st(4, 1)
    tB = L(55) - 0.8
    t55u, t55r, t55n, t55f = W(55, "unchanged"), W(55, "runs"), W(55, "ninety-nine"), W(55, "fifty")
    t56o, t56f = W(56, "one"), W(56, "forty-one")
    t57n, t57c, t57i = W(57, "nine"), W(57, "cover"), W(57, "interest")
    t58a, t58l = W(58, "arithmetic"), W(58, "lenders")
    inlay(F.S4B_HEAD, x - 1830, y - 690, 100, tB, lit_t=t55u, ghost=True, align="left", font="head")
    for k_, s_ in enumerate(F.S4B_SHOCK):
        txt(s_, x + 1830, y - 700 + 70 * k_, 64, tB, align="right")
    # the stair: 10 flights (years) a row; rows 1-2 = the planned 20 years (laid); rows 3-5 laid on "runs" .. "months",
    # each darker (further down the well)
    SX, PIT, FW, TH_ = x - 1570, 100.0, 80.0, 19.0
    per_row = F.FLIGHT * F.S4B_PER_ROW
    RY0, RYP = y - 545, 262.0
    dims = [0.0, 0.0, 0.16, 0.30, 0.44]
    span = (t55r, t55n + 0.35)
    d_ = (span[1] - span[0]) / 3.0
    for k_ in range(F.S4B_NROWS):
        ry = RY0 + k_ * RYP
        sh = F.SHOCK_SHARES[k_ * per_row:(k_ + 1) * per_row]
        t_lay = tB + 0.05 * k_ if k_ < 2 else span[0] + d_ * (k_ - 2)
        add(StairRow(SX, ry, sh, tB, pitch=PIT, fw=FW, th=TH_, slots=F.S4B_PER_ROW, lay=(t_lay, 0.5 if k_ < 2 else d_ * 0.9),
                     dim=dims[k_], ghost_t=t58a if k_ >= 2 else None, sfx=(k_ != 1)))
        txt(F.S4B_ROWS[k_], x - 1830, ry + 138, 64, tB if k_ < 2 else t_lay, rgb=NOTE if k_ < 2 else FMUTE)
    yp = RY0 + 2 * RYP - 17
    add(Rule((SX - 20, yp), (x - 500, yp), tB, dur=0.4, width=8, rgb=BRASS_LT, dash=(26, 16)))
    txt(F.S4B_PLAN, x - 480, yp + 22, 64, tB, rgb=BRASS_LT)
    MX = x - 450
    land(MX, y - 450, 130, F.S4B_EMIS, t55n, q_from=tB, rgb=ACC)
    land(MX, y - 350, 76, F.S4B_YM, t55f, rgb=FINK, font="condb")
    lit(F.S4B_KEEP_END[0], MX, y - 250, 64, E(55) - 0.5, E(55) - 0.2, rgb=NOTE)
    lit(F.S4B_KEEP_END[1], MX, y - 180, 64, E(55) - 0.5, E(55) - 0.2, rgb=NOTE)
    # line 56: the interest, two red-oxide columns on one scale (1 lakh = 5 px)
    LK = 5.0
    BX, BW, BB = [x + 1230, x + 1620], 260, y + 560
    hs = [F.SHOCK_BASE_INTEREST / F.LAKH * LK, F.SHOCK_INTEREST_KEEP_EMI / F.LAKH * LK]
    tb = [t56f, t56o]
    txt(F.S4B_INT_HEAD, x + 1830, y - 500, 64, tB, align="right")
    from items import InlayBar
    for i in range(2):
        add(InlayBar(BX[i], BB, BW, [dict(keys=[(tb[i] - 0.30, 0.0), (tb[i] + 0.10, hs[i])], kind="int")], tB))
    land(BX[0], BB - hs[0] - 45, 84, F.S4B_INT[0], tb[0], rgb=FINK, align="center")
    land(x + 1830, BB - hs[1] - 45, 84, F.S4B_INT[1], tb[1], rgb=ACC, align="right")
    for i, (l1, l2) in enumerate(((F.S4B_INT_LBL[0].rsplit(" ", 1)), F.S4B_INT_LBL[1].split(" · "))):
        txt(l1, BX[i], BB + 75, 64, tB, align="center")
        txt(l2, BX[i], BB + 145, 64, tB, align="center")
    # line 57: above 9.35% the EMI no longer covers the interest (a tread ALL red-oxide; the interest spills past its end)
    t57in = E(56) - 0.2
    land(MX, y + 105, 96, F.S4B_BRK, t57n, q_from=t57in, rgb=ACC)
    add(OverTread(MX, y + 230, 900, 140, t57in, fill_t=t57n - 0.1, over_t=t57c - 0.2, over_w=250))
    lit(F.S4B_RED, MX, y + 395, 70, t57c - 0.4, t57c, rgb=FINK)
    lit(F.S4B_NEGAM[0], MX, y + 478, 64, t57i - 0.3, t57i, rgb=NOTE)
    lit(F.S4B_NEGAM[1], MX, y + 548, 64, t57i - 0.3, t57i, rgb=NOTE)
    # line 58: arithmetic only (the 30 extra years turn pale and dashed; the ILLUSTRATION label is bracketed)
    add(Rule((x + 1860, y - 755), (x + 1860, y - 615), t58a, dur=0.3, width=10, rgb=ACC))
    # the camera: arrives pushed in on the planned 20 years, pulls back as 30 more years of flights are laid (the reveal)
    ctx.frame(L(55) + 0.45, x - 760, y - 215, zoom=1.35, strength=0.20, light=(x - 1000, y - 300))
    ctx.frame(t55r - 0.05, x - 770, y - 210, zoom=1.36, strength=0.20, light=(x - 1000, y - 250))
    ctx.frame(t55n + 0.45, x, y, zoom=Z, strength=0.22, light=(x - 700, y + 100))
    ctx.frame(E(55), x - 6, y + 3, zoom=Z + 0.003, light=(x - 300, y))
    ctx.frame(L(56) + 0.3, x - 10, y + 5, zoom=Z + 0.005, light=(x + 1300, y))
    ctx.frame(L(57) + 0.3, x - 16, y + 7, zoom=Z + 0.008, light=(x + 300, y + 300))
    ctx.frame(L(58) + 0.3, x - 20, y + 8, zoom=Z + 0.010, light=(x - 500, y))
    ctx.frame(E(58) - 0.15, x - 26, y + 10, zoom=Z + 0.012, light=(x - 300, y))

    # ======================================================================== 4C · WHAT THE RBI FOUND; ANSWER B (59-60)
    x, y = ctx.st(4, 2)
    tC = L(59) - 0.8
    t59r, t59s, t59e = W(59, "reviews"), W(59, "several"), W(59, "elongation")
    t60w, t60c, t60b = W(60, "Without"), W(60, "consent"), W(60, "borrowers")
    inlay(F.S4C_TITLE, x - 1830, y - 690, 104, tC, lit_t=t59r, ghost=True, align="left", font="head")
    hc = RecCard.need_h(len(F.S4C_CARD), 74, header=True, hs=70)
    CX_ = x - 600
    add(RecCard(CX_, y - 585 + hc / 2, 2440, hc, tC, F.S4C_CARD, header=F.S4C_HEAD, footer=F.RECREATION, size=74,
                header_size=70, hi=[(3, t59s), (4, t59e), (5, t60w), (6, t60c)]))
    txt(F.S4C_SRC, CX_, y - 585 + hc + 90, 64, tC, align="center")
    FX, FY = x + 1290, y - 150
    add(TiedFile(FX, FY, 1040, 380, tC, "B", list(F.LOOPS["B"]), lit_t=tC, open_t=t60c, size=64))
    add(Ring(FX, FY, 640, t60c + 0.55, width=12, rgb=ACC, ry=290, dur=0.45))
    inlay(F.ANSWER_B[0], FX, y + 250, 86, t60c + 0.3, lit_t=t60c + 0.6, align="center", font="head", rgb=ACC)
    lit(F.ANSWER_B[1], FX, y + 365, 72, t60c + 0.3, t60b, rgb=FINK, align="center")
    lit(F.ANSWER_B[2], FX, y + 450, 72, t60c + 0.3, t60b, rgb=FINK, align="center")
    hold(L(59) + 0.45, E(59), x, y, light=(x - 600, y - 100))
    ctx.frame(L(60) + 0.3, x - 14, y + 6, zoom=Z + 0.006, light=(x + 900, y - 100))
    ctx.frame(E(60) - 0.15, x - 22, y + 8, zoom=Z + 0.012, light=(x + 900, y))

    # ======================================================================== 4D · THE RBI'S 2023 RESET RULES (61-62)
    x, y = ctx.st(4, 3)
    tD = L(61) - 0.8
    t61r, t61e, t61s, t61i = W(61, "rules"), W(61, "end"), W(61, "sanction"), W(61, "increase")
    t62c, t62h, t62l, t62m, t62p = W(62, "choose"), W(62, "higher"), W(62, "longer"), W(62, "mix"), W(62, "prepay")
    inlay(F.S4D_HEAD, x - 1830, y - 690, 104, tD, lit_t=t61r, ghost=True, align="left", font="head")
    land(x - 1830, y - 605, 66, F.S4D_DATE, t61e, rgb=NOTE, font="condb")
    txt(F.S4D_SCOPE, x - 1830, y - 530, 64, tD)
    add(SlipPale(x - 1830, y - 240, 1720, 340, tD, t61s, F.S4D_R1[0], list(F.S4D_R1[1:]), size=90, sub_size=76,
                 sub_fonts=["condb", "condb"], sub_rgbs=[INK, INK], title_rgb=INK, title_lit=False))
    add(SlipPale(x - 1830, y + 200, 1720, 340, tD, t61i, F.S4D_R2[0], list(F.S4D_R2[1:]), size=90, sub_size=76,
                 sub_fonts=["condb", "condb"], sub_rgbs=[INK, INK], title_rgb=INK, title_lit=False))
    inlay(F.S4D_R3, x + 60, y - 415, 84, tD, lit_t=t62c, ghost=True, align="left", font="condb")
    # the four choices as tread pictures (2 x 2), lit on their words
    GX, GY = [x + 60, x + 1010], [y - 230, y + 230]
    t_opt = [t62h, t62l, t62m, t62p]
    for i in range(4):
        gx, gy = GX[i % 2], GY[i // 2]
        to = t_opt[i]
        if i in (0, 2):                                      # a wider tread (the EMI)
            w0 = 620.0 if i == 0 else 380.0
            dw = 170.0 if i == 0 else 80.0
            add(KeyTread(gx, gy, 110, [(tD, w0), (to, w0 + dw)], tD, ref=(w0, to), lit_t=to, unlit_t=to + 1.2))
        if i in (1, 2):                                      # more treads (the tenure)
            ox = gx + (0 if i == 1 else 530)
            add(StairRow(ox, gy - 96, F.SHARES[:36], tD, pitch=66, fw=52, th=16, lay=(tD, 0.01),
                         add=(to, 12 if i == 1 else 6), sfx=False))
        if i == 3:                                           # treads lifted out (prepay)
            add(StairRow(gx, gy - 96, F.SHARES[:60], tD, pitch=66, fw=52, th=16, lay=(tD, 0.01), lift=(to, 18, 70),
                         sfx=False))
        lbl = F.S4D_OPTS[i]
        if i == 3:
            a_, b_ = lbl.rsplit(", ", 1)
            lit(a_ + ",", gx, gy + 200, 70, tD, to, rgb=FINK)
            lit(b_, gx, gy + 280, 70, tD, to, rgb=FINK)
        else:
            lit(lbl, gx, gy + 200, 70, tD, to, rgb=FINK)
    hold(L(61) + 0.45, E(61), x, y, light=(x - 900, y - 100))
    ctx.frame(L(62) + 0.3, x - 14, y + 6, zoom=Z + 0.006, light=(x + 900, y - 100))
    ctx.frame(E(62) - 0.15, x - 22, y + 8, zoom=Z + 0.012, light=(x + 900, y + 100))

    # ======================================================================== 4E · NO GROWING BALANCE; THE STATEMENT; THE SWITCH (63-64)
    x, y = ctx.st(4, 4)
    tE = L(63) - 0.8
    t63q, t63i = W(63, "quarterly"), W(63, "instalments")
    t63n = W(63, "amortisation")                             # (the camera lands on 4E just after "negative")
    t64s, t64S, t64o = W(64, "switch"), W(64, "Since"), W(64, "only")
    # col 1: the all-red tread returns; a green stop bar cuts its overflow
    txt(F.S4B_RED.split(" · ")[0], x - 1830, y - 520, 70, tE)
    add(OverTread(x - 1830, y - 370, 820, 150, tE, over_t=tE, over_w=240, stop_t=t63n))
    add(SlipPale(x - 1830, y + 90, 1250, 420, tE, t63n, F.S4E_NEGAM[0], list(F.S4E_NEGAM[1:]), size=80, sub_size=66,
                 sub_fonts=["condb", "condb"], sub_rgbs=[INK, INK], title_rgb=INK, title_lit=False))
    # col 2: a generic quarterly statement: the RBI's list of what it must show, EMIs left marked
    FCX, FW_ = x + 95, 1250
    rows = []
    for s_ in F.S4E_STMT_ROWS:
        rows += [(s_[0], len(s_) == 1)] + ([(s_[1], True)] if len(s_) > 1 else [])
    add(FormCard(FCX, y - 100, FW_, 900, tE, F.S4E_STMT_HEAD, rows, hi=(3, t63i), size=64, title_size=70))
    txt(F.S4E_STMT_NOTE, FCX - FW_ / 2, y + 450, 64, tE)
    lit(F.ILLUSTRATION + " · " + F.S4E_FORM_NOTE, FCX - FW_ / 2, y + 525, 64, tE, t63q, rgb=NOTE)
    # col 3: the fixed-rate switch: the RBI's words before and after 1 Oct 2025
    C3, CW = x + 760, 1070
    inlay(F.S4E_SW_HEAD, C3, y - 600, 84, tE, lit_t=t64s, ghost=True, align="left", font="head")
    lines = [F.S4E_SW_OLD] + F.S4E_SW_NEW2
    hc = RecCard.need_h(len(lines), 66, header=True, hs=64)
    CT = y - 500
    add(RecCard(C3 + CW / 2, CT + hc / 2, CW, hc, tE, lines, header=F.S4E_SW_CARD_HEAD, footer=F.RECREATION, size=66,
                header_size=64, hi=[(1, t64o), (2, t64o + 0.15)]))
    y_old = CT + 70 + 64 * 1.30 + 66 * 1.0
    wo = kit.text_width(doc.res(), F.S4E_SW_OLD, 66, "serif", 0.0)
    add(Rule((C3 + CW / 2 - wo / 2 - 20, y_old - 22), (C3 + CW / 2 + wo / 2 + 20, y_old - 22), t64S, dur=0.35, width=8,
             rgb=(150, 62, 40)))
    lit(F.S4E_SW_NOTE2[0], C3, CT + hc + 110, 72, tE, t64S, rgb=ACC)
    lit(F.S4E_SW_NOTE2[1], C3, CT + hc + 200, 72, tE, t64o, rgb=ACC)
    hold(L(63) + 0.45, E(63), x, y, light=(x - 600, y - 100))
    ctx.frame(L(64) + 0.3, x - 14, y + 6, zoom=Z + 0.006, light=(x + 1100, y - 100))
    ctx.frame(E(64) - 0.15, x - 22, y + 8, zoom=Z + 0.012, light=(x + 1100, y))

    # ======================================================================== 4F · FEWER TREADS? (line 65)
    x, y = ctx.st(4, 5)
    tF = L(65) - 0.8
    t65r, t65o, t65w = W(65, "race"), W(65, "other"), W(65, "way")
    txt(F.S4F_NOTE, x - 1830, y - 610, 64, tF)
    add(StairRow(x - 1830, y - 530, F.SHARES, tF, pitch=172, fw=142, th=34, lay=(tF, 0.01),
                 lift=(t65r, F.PP_MONTHS_SAVED, 120), sfx=False))
    inlay(F.S4F_Q, x - 1830, y + 250, 170, tF, lit_t=t65r, ghost=True, align="left", font="head", rgb=ACC)
    add(Arrow((x + 1560, y - 50), (x + 880, y - 50), t65r + 0.1, dur=0.4, width=16, head=60, rgb=ACC))
    txt(F.UNIT_SHORT, x - 1830, y + 380, 66, tF)
    inlay(F.S4F_NEXT, x - 1220, y + 645, 76, t65o - 0.3, lit_t=t65o, ghost=True, align="left", font="condb", rgb=FINK)
    add(Arrow((x - 1260, y + 620), (x - 1820, y + 620), t65w, dur=0.4, width=14, head=60, rgb=ACC))
    ctx.frame(L(65) + 0.40, x, y, zoom=Z, light=(x, y - 200))
    ctx.frame(E(65) - 0.15, x - 10, y + 5, zoom=Z + 0.010, light=(x - 300, y))
    add(Veil(ctx.board, x - 2000, y - 900, x + 2000, y + 840, E(65) + 0.1, strength=0.30))
    # the U board: chalk it earlier and faster than scene.py does (as ch02 / ch03), so the whole board is written as the camera
    # lands (E + 0.50) and reads for about a second; its flash strikes as the camera arrives.
    ctx.marks[4].t_in, ctx.marks[4].dur = E(65) - 0.20, 0.40
    ctx.marks[4].tack.t_in = E(65) + 0.55
