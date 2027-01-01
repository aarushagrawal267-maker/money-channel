"""Chapter VI · ONE RISE, TWO PRICES · TAX · HABITS (lines 76-92; row 6, y = 15,000, running LEFT; stations 6A..6F at
x = 27,000 ... 0). Pays open question C.

6A (76-77) THE REPO AND SBI'S EBLR, 2025–26: step lines on a % axis from 0 (Jan 2025 - Dec 2026): the repo from 6.50% (since
           8 Feb 2023) steps down four times as the voice says 2025 (7 FEB, 9 APR, 6 JUN, 5 DEC; each date with its step), the
           four dates light on "four", −1.25 POINTS (6.50% TO 5.25%) bracketed on "one"; line 77: the two 2026 rises (7 OCT on
           "two", 4 DEC on "rises"), 6.00% lands on "six" with AS OF DEC 2026 / RBI · 4 DEC 2026 (marked on "December"). SBI's
           EBLR (brass) follows every move a moment later (SBI'S EBLR MOVED 6–11 DAYS AFTER EACH REPO CHANGE, 2023–26 ·
           COMPUTED); SBI'S EBLR 8.65% and SBI's card range 8.00%–9.30% (a band at the right edge, the example's 8.5% inside it)
           with SBI · 15 DEC 2026. Steps jump, never roll; no "today" anywhere.
6B (78-81) THE 2026 RISE, ON OUR LOAN (the ILLUSTRATION, +75 BP from EMI 13; chapter VI's revealing move): two stairs on one
           tread scale, one above the other. On "thirteenth" every tread of the upper stair from EMI 13 turns redder (the
           interest share at 9.25%, EMI kept); line 79: 39 more treads are laid after the last (+39 EMIs on "thirty-nine", the
           last part-sized), +₹16.6 LAKH (a red-oxide bar on one scale) on "sixteen"; line 80: the lower stair keeps its 240
           treads, each from EMI 13 a little wider (to scale), and the unit tread (the EMI, to scale) widens by a green part:
           +₹2,321 on "two thousand", SAME 240 EMIs · SAME END on "same", +₹5.3 LAKH on "five"; line 81: two more ₹5.3 lakh
           bars slide in end to end under the first: three of them still fall short of the ₹16.6 lakh bar (MORE THAN 3× on
           "three"); ANSWER C: a NEW tied file C (1B's question) is untied on "cost" and ringed.
6C (82-86) TAX, AS DATED FACTS: three granite plates light on line 82's words (ACT NO. 30 OF 2025 · IN FORCE 1 APR 2026 · TAX
           YEAR 2026–27; the Act's full dated label F.SRC_TAX from the end of line 82: line 82 says the name); SECTION 22
           (FORMERLY 24(b)): a brass-framed niche of ₹2 LAKH a year (self-occupied property; ₹30,000 if the conditions are not
           met) on "two"; line 84: the example's year-1 interest rises beside it to ₹4.21 LAKH on "four", two niches' height
           stacked beside it: ≈ 2.1× THE CAP on "twice"; line 85: SECTION 123 + SCHEDULE XV (FORMERLY 80C): a ₹1.5 LAKH
           niche, shared, the example's year-1 principal (₹99,511) inside it; line 86: OLD REGIME · BY OPTION on both, then
           SECTION 202 (the default regime): both niches as empty dashed outlines, struck on "neither". No rupee savings, no
           regime advice.
6D (87)    HOUSING IN BANK CREDIT: a square of 100 terrazzo cells = gross bank credit (₹229.9 LAKH CRORE, 1 cell ≈ ₹2.3 lakh
           crore); 15 cells wash green on "thirty-four" as ₹34.92 LAKH CRORE (HOUSING LOANS · BANKS, 30 SEP 2026 · RBI BULLETIN)
           lands; ABOUT 15 CELLS framed on "fifteen" (two RBI returns: approximate); +11.5% IN A YEAR.
6E (88-89) FIVE HABITS (FOR EDUCATION ONLY · NOT FINANCIAL ADVICE / NO LENDER IS RECOMMENDED printed in the world): 1 · READ
           THE KFS: a generic drawn KFS (RECREATION: the RBI template's line "Total Interest Amount to be charged during the
           entire tenor of the loan", marked on "prints"; the example's ₹54.1 LAKH lands in its box on "total"); 2 · KNOW THE
           TERMS: BENCHMARK (a tread), SPREAD (a piece drops onto it), RESET DATES (the month ring, 3 of 12) lit on their words.
6F (90-92) 3 · A QUESTION, IN WRITING (a slip; WIDER TREAD? / MORE TREADS? lit on "E M I" and "tenure"); 4 · CHECK THE
           STATEMENT (4E's generic quarterly statement, NUMBER OF EMIs LEFT marked on "instalments"); 5 · PAID EARLY: APPLIED
           HOW? (V's ₹5 lakh block and two arrows: SMALLER EMI? on "smaller", SHORTER LOAN? on "shorter"); the green arrow out
           LEFT on "loan"; the station sinks back. The finale (chapters/finale.py) owns the turn onto U6 and the lift-off.
Facts from ctx.F only (FILM, STAGE-2, STAGE-3 and STAGE-4 BLOCKS); every figure lands at once on its word ("?" or nothing before);
habits and questions, never instructions (re-worded: rule 5).
"""
import kit

from items import (AnswerFile, ACC, ACC_DK, BRASS, BRASS_LT, FINK, FMUTE, INK, INT, MUTE, Arrow, CapNiche, CellSquare, ChipBlock, FlightRow,
                   FormCard, GranitePlate, GrowStair, HInlayBar, InlayBar, Inlay, KeyTread, KfsForm, LitTxt, MonthRingN, Ping,
                   Ring, Rule, SlipPale, StairRow, StepLine, TiedFile, TreadPiece, Veil)

NOTE = (226, 220, 206)
Q = (96, 92, 86)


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

    # ======================================================================== 6A · THE REPO AND SBI'S EBLR, 2025–26 (76-77)
    x, y = ctx.st(6, 0)
    tA = L(76) - 0.8
    t76r, t76f, t76y, t76n, t76o = W(76, "Rates"), W(76, "fell"), W(76, "twenty-five"), W(76, "four"), W(76, "one")
    t77t, t77r, t77s, t77d = W(77, "two"), W(77, "rises"), W(77, "six", 1), W(77, "December")   # "six" 0 is in "twenty-six"
    d0, d1 = F.S6A_RANGE
    XA, XB = x - 1580, x + 830                                # the time axis: 1 Jan 2025 .. 31 Dec 2026
    BASE, PPT = y + 470, 100.0                                # 0% at BASE, 100 world px a point (10% at y - 530)

    def X(d):
        return XA + (d - d0).days / (d1 - d0).days * (XB - XA)

    def Y(v):
        return BASE - v * PPT

    inlay(F.S6A_HEAD, x - 1830, y - 690, 100, tA, lit_t=t76r, align="left", font="head")
    txt(F.S6A_LAG, x - 1830, y - 612, 64, tA + 0.1, rgb=NOTE)
    add(Rule((XA, BASE), (XB + 60, BASE), tA, dur=0.4, width=8, rgb=FINK))
    add(Rule((XA, BASE), (XA, Y(10) - 30), tA, dur=0.4, width=8, rgb=FINK))
    for (v, s_) in F.S6A_YTICKS:
        if v > 0:
            add(Rule((XA, Y(v)), (XB + 60, Y(v)), tA + 0.1, dur=0.5, width=4, rgb=(92, 88, 82), dash=(22, 18)))
        add(Rule((XA - 30, Y(v)), (XA, Y(v)), tA, dur=0.2, width=6, rgb=FINK))
        txt(s_, XA - 45, Y(v) + 22, 64, tA, rgb=NOTE, align="right")
    txt(F.S6A_AXIS, XA + 200, Y(10) + 46, 64, tA, rgb=NOTE)
    xmid = X(F.date(2026, 1, 1))
    add(Rule((xmid, BASE + 10), (xmid, Y(10)), tA + 0.2, dur=0.4, width=5, rgb=(110, 104, 96), dash=(14, 12)))
    for k_, s_ in enumerate(F.S6A_YEARS):                      # the two years, faint, at the top of the plot
        txt(s_, (XA + xmid) / 2 if k_ == 0 else (xmid + XB) / 2, BASE - 40, 76, tA, rgb=(150, 144, 134), align="center",
            font="head")
    # the card band (SBI · 15 DEC 2026) at the right edge: from 15 Dec 2026 to the axis end, 8.00% .. 9.30%
    t_sbi = t77s + 0.55
    xb0 = X(F.SBI_CARD["wef"])
    add(InlayBar(xb0 + 45 + 30, Y(F.SBI_CARD["low"]), 90, [dict(h=(F.SBI_CARD["high"] - F.SBI_CARD["low"]) * PPT, kind="ghost")],
                 t_sbi, frame=False))
    # the repo: 6.50% from the left, four cuts in 2025 (drawn across "fell ... twenty-five"), two rises in 2026
    t_cut = [t76f + 0.05 + (t76y + 0.25 - t76f) * k_ / 3 for k_ in range(4)]
    t_rise = [t77t, t77r + 0.05]
    tms = t_cut + t_rise
    moves = F.S6A_REPO
    lv = [(XA, X(moves[0][0]), Y(F.S6A_REPO0[1]), tA + 0.2)]
    for k_, (d_, v_) in enumerate(moves):
        xe = X(moves[k_ + 1][0]) if k_ + 1 < len(moves) else XB
        lv.append((X(d_), xe, Y(v_), tms[k_]))
    add(StepLine(lv, tA, rgb=ACC, width=14, dur=0.3))
    # SBI's EBLR follows each move a moment later (its own dated levels: 6-11 days after the repo)
    eb = F.S6A_EBLR
    lve = [(XA, X(eb[0][0]), Y(F.S6A_EBLR0[1]), tA + 0.3)]
    for k_, (d_, v_) in enumerate(eb):
        xe = X(eb[k_ + 1][0]) if k_ + 1 < len(eb) else XB
        lve.append((X(d_), xe, Y(v_), tms[k_] + 0.18))
    add(StepLine(lve, tA, rgb=BRASS_LT, width=11, dur=0.3))
    xn = X(F.date(2026, 4, 1))                                # where both lines are flat (2026, before the rises)
    txt(F.S6A_NAMES[0], xn, Y(F.S6A_CUTS[-1][1]) + 78, 66, tA + 0.2, rgb=ACC, align="center")
    txt(F.S6A_NAMES[1], xn, Y(F.S6A_EBLR[3][1]) - 34, 66, tA + 0.3, rgb=BRASS_LT, align="center")
    # each move's date under the axis, with its step (two rows so near dates never touch); lit on "four" (the 2025 four)
    for k_, ((d_, v_), s_) in enumerate(zip(moves, F.S6A_TICKS)):
        xx = X(d_)
        add(Rule((xx, BASE), (xx, BASE + 30 + 60 * (k_ % 2)), tms[k_], dur=0.15, width=5, rgb=FINK))
        lt = t76n + 0.08 * k_ if k_ < 4 else tms[k_]
        add(LitTxt(s_, xx, BASE + 95 + 62 * (k_ % 2), 64, tms[k_], lt, rgb=ACC, dim_rgb=NOTE, font="condb", align="center",
                   track=0.03))
    # −1.25 POINTS: a brace between the 6.50 and 5.25 levels, after 5 Dec 2025, on "one"
    xbr = X(moves[3][0]) + 170
    vbracket(xbr, Y(F.S6A_REPO0[1]), Y(F.S6A_CUTS[-1][1]), t76o - 0.3, tick=-35)
    land(xbr + 30, Y(F.S6A_CUTS[-1][1]) - 140, 92, F.S6A_CUT, t76o, q_from=tA, rgb=ACC, spin_rgb=Q)
    lit(F.S6A_CUT_SUB, xbr + 30, Y(F.S6A_CUTS[-1][1]) - 62, 64, t76o - 0.3, t76o, rgb=NOTE)
    # the end of line 77: 6.00% AS OF DEC 2026 (the date rule), then SBI's EBLR 8.65% and the card range, dated
    RX = XB + 150
    land(RX, Y(F.REPO_LATEST[1]) + 40, 120, F.S6A_END, t77s, q_from=tA, rgb=ACC, spin_rgb=Q)
    land(RX, Y(F.REPO_LATEST[1]) + 125, 74, F.S6A_END_SRC[0], t77s, rgb=ACC, font="condb")
    land(RX, Y(F.REPO_LATEST[1]) + 212, 64, F.S6A_END_SRC[1], t77s, rgb=NOTE, font="condb")
    add(Rule((RX - 10, Y(F.REPO_LATEST[1]) + 143), (RX + 520, Y(F.REPO_LATEST[1]) + 143), t77d, dur=0.35, width=8, rgb=ACC))
    land(RX, Y(F.SBI_CARD["high"]) - 95, 64, F.S6A_CARD[0], t_sbi, rgb=BRASS_LT, font="condb")
    land(RX, Y(F.SBI_CARD["high"]) - 10, 80, F.S6A_CARD[1], t_sbi, rgb=BRASS_LT, font="condb")
    land(RX, Y(F.SBI_CARD["eblr"]) + 60, 72, F.S6A_EBLR_END, t_sbi + 0.15, rgb=BRASS_LT, font="condb")
    land(RX, Y(F.SBI_CARD["low"]) + 85, 64, F.S6A_SBI_SRC, t_sbi + 0.15, rgb=NOTE, font="condb")
    add(Rule((xb0 + 30, Y(F.RATE * 100)), (xb0 + 120, Y(F.RATE * 100)), t_sbi + 0.3, dur=0.2, width=6, rgb=FINK))
    txt(F.S6A_SRC, x - 1830, y + 722, 64, tA, rgb=NOTE)
    hold(L(76) + 0.45, E(76), x, y, light=(x - 700, y - 100))
    ctx.frame(L(77) + 0.3, x - 14, y + 6, zoom=Z + 0.006, light=(x + 700, y - 100))
    ctx.frame(E(77) - 0.15, x - 22, y + 8, zoom=Z + 0.012, light=(x + 900, y - 150))

    # ======================================================================== 6B · THE 2026 RISE, ON OUR LOAN (78-81)
    x, y = ctx.st(6, 1)
    tB = L(78) - 0.8
    t78p, t78s, t78t = W(78, "Put"), W(78, "seventy-five"), W(78, "thirteenth")
    t79k, t79n, t79s = W(79, "Keep"), W(79, "thirty-nine"), W(79, "sixteen")
    t80r, t80t, t80s, t80f = W(80, "Raise"), W(80, "two"), W(80, "same"), W(80, "five")
    t81s, t81m, t81t, t81c = W(81, "same"), W(81, "More"), W(81, "three"), W(81, "cost")
    t_open = t81t + 0.1                                        # line 81 is short: the answer opens on "three times"
    inlay(F.S6B_HEAD, x - 1830, y - 690, 100, tB, lit_t=t78p, ghost=True, align="left", font="head")
    txt(F.S5C_NOTE, x - 1830, y - 612, 64, tB)
    land(x + 1830, y - 668, 120, F.S6B_BP, t78s, q_from=tB, rgb=ACC, align="right", spin_rgb=Q)
    land(x + 1830, y - 580, 72, F.S6B_FROM, t78t, rgb=FINK, font="condb", align="right")
    PIT, FW, TH = 66.0, 52.0, 17.0
    SX = x - 1830
    SY1, SY2 = y - 445, y - 45
    # row 1: the EMI kept: the stair turns redder from EMI 13, then grows by 39 treads (the last part-sized)
    inlay(F.S6B_L1, SX, SY1 - 30, 78, tB, lit_t=t79k, ghost=True, align="left", font="head")
    add(GrowStair(SX, SY1, F.SHARES, tB, pitch=PIT, fw=FW, th=TH, lay=(tB, 0.01), slots=24,
                  retint=(t78t, F.S6B_KEEP_SHARES, F.RISE_AFTER), more_shares=F.S6B_KEEP_SHARES,
                  add=(t79n - 0.1, F.RISE[0.0075]["emis_total"] - 1 - F.TREADS + F.S6B_LAST_FRAC)))
    x_end1 = SX + 23 * PIT + FW * F.S6B_LAST_FRAC
    x_240 = SX + 19 * PIT + FW + 7
    add(Rule((x_240, SY1 - 25), (x_240, SY1 + 12 * TH + 25), tB, dur=0.2, width=6, rgb=BRASS_LT, dash=(12, 8)))
    land(SX + 24 * PIT + 20, SY1 + 150, 96, F.S6B_MORE, t79n, q_from=tB, rgb=ACC, spin_rgb=Q)
    lit(F.S6B_MORE_SUB, SX, SY1 + 12 * TH + 90, 64, t79n - 0.3, t79n + 0.1, rgb=NOTE)
    # row 2: the EMI raised: the same 240 treads, each from EMI 13 a little wider (to scale)
    inlay(F.S6B_L2, SX, SY2 - 30, 78, tB, lit_t=t80r, ghost=True, align="left", font="head")
    fw2 = FW * F.RISE[0.0075]["new_emi"] / F.E
    add(GrowStair(SX, SY2, F.SHARES, tB, pitch=PIT, fw=FW, th=TH, lay=(tB, 0.01),
                  retint=(t80t, F.S6B_RAISE_SHARES, F.RISE_AFTER), widen=(t80t, fw2, F.RISE_AFTER)))
    add(Rule((x_240, SY2 - 25), (x_240, SY2 + 12 * TH + 25), tB, dur=0.2, width=6, rgb=BRASS_LT, dash=(12, 8)))
    lit(F.S6B_SAME, SX + 20 * PIT + 30, SY2 + 130, 70, tB, t80s, rgb=ACC)
    # the extra interest on one scale (70 px a lakh): +₹16.6 lakh (EMI kept), +₹5.3 lakh (EMI raised); then 3 × ₹5.3 lakh
    LK = 70.0
    wk, wr = F.TENURE_CREEP_COST_075 / F.LAKH * LK, F.EMI_RISE_COST_075 / F.LAKH * LK
    YB1, YB2, BH = y + 400, y + 520, 80
    txt(F.S6B_INT_HEAD, SX, y + 320, 64, tB)
    add(HInlayBar(SX, YB1, BH, [(wk, "int")], tB, grow=(t79s - 0.35, 0.45)))
    add(HInlayBar(SX, YB2, BH, [(wr, "int")], tB, grow=(t80f - 0.35, 0.35)))
    LX = SX + wk + 60
    land(LX, YB1 + 32, 90, F.S6B_INT_KEEP, t79s, rgb=FINK)
    land(LX, YB2 + 32, 90, F.S6B_INT_RAISE, t80f, rgb=FINK)
    for k_ in (1, 2):                                          # two more ₹5.3 lakh bars slide in, end to end
        tk = t81m - 0.15 + 0.18 * k_
        add(ChipBlock([(tk - 0.01, SX + wr / 2, YB2 + 160), (tk, SX + wr * k_ + wr / 2, YB2)], wr - 4, BH, tk - 0.2,
                      kind="int", dur=0.35))
    xg = SX + 3 * wr
    add(Rule((SX + wk, YB1 - 55), (SX + wk, YB2 + 55), t81t + 0.15, dur=0.3, width=8, rgb=ACC, dash=(16, 10)))
    land(SX, y + 665, 96, F.S6B_X3, t81t, rgb=ACC, font="head")
    lit(F.S6B_X3_SUB, SX + 760, y + 660, 66, t81t - 0.3, t81t + 0.15, rgb=NOTE)
    # right: the unit tread (the EMI, to scale) widens by ₹2,321 from EMI 13 (the green part = what it adds)
    KX, KY = x + 250, y - 390
    RS = 1500.0 / F.RISE[0.0075]["new_emi"]
    txt(F.S6B_EMI_LBL, KX, KY - 110, 64, tB)
    add(KeyTread(KX, KY, 130, [(tB, F.E * RS), (t80t, F.RISE[0.0075]["new_emi"] * RS)], tB, ref=(F.E * RS, t80t), lit_t=t80t,
                 unlit_t=t80t + 1.6))
    land(KX + F.E * RS / 2, KY + 30, 84, F.rs(F.E), tB, rgb=INK, align="center", t_out=t80t - 0.45)
    land(KX + F.RISE[0.0075]["new_emi"] * RS / 2, KY + 30, 84, F.rs(F.RISE[0.0075]["new_emi"]), t80t + 0.1, rgb=INK,
         align="center")
    land(KX, KY + 190, 100, F.S6B_UP, t80t, q_from=tB, rgb=ACC, spin_rgb=Q)
    lit(F.S6B_UP_SUB, KX, KY + 262, 64, t80t - 0.3, t80t + 0.1, rgb=NOTE)
    # ANSWER C: a NEW tied file C (1B's question), untied on "cost" and ringed
    FX, FY = x + 1160, y + 260
    add(AnswerFile(FX, FY, 1260, 360, tB, "C", list(F.LOOPS["C"]), answer=list(F.ANSWER_C[1:]), lit_t=tB, open_t=t_open,
                   size=64, answer_size=66))
    add(Ring(FX, FY, 730, t_open + 0.5, width=12, rgb=ACC, ry=260, dur=0.45))
    inlay(F.ANSWER_C[0], FX, y + 615, 84, t_open + 0.2, lit_t=t_open + 0.35, align="center", font="head", rgb=ACC)
    hold(L(78) + 0.45, E(78), x, y, light=(x - 700, y - 300))
    ctx.frame(L(79) + 0.3, x - 10, y + 5, zoom=Z + 0.004, light=(x - 900, y - 150))
    ctx.frame(L(80) + 0.3, x - 16, y + 7, zoom=Z + 0.007, light=(x + 300, y - 100))
    ctx.frame(L(81) + 0.3, x - 22, y + 9, zoom=Z + 0.010, light=(x - 200, y + 350))
    ctx.frame(E(81) + 0.25, x - 26, y + 10, zoom=Z + 0.012, light=(x + 400, y + 350))

    # ======================================================================== 6C · TAX, AS DATED FACTS (82-86)
    x, y = ctx.st(6, 2)
    tC = L(82) - 0.8
    t82t, t82a, t82p, t82y = W(82, "tax?"), W(82, "Act"), W(82, "April"), W(82, "year")
    t83s, t83f, t83a, t83t = W(83, "Section"), W(83, "formerly"), W(83, "allows"), W(83, "two", 1)   # "two" 0: "twenty-two"
    t84f, t84n, t84w = W(84, "first-year"), W(84, "four"), W(84, "twice")
    t85p, t85s, t85o, t85h, t85f = W(85, "Principal"), W(85, "section"), W(85, "one", 1), W(85, "shared"), W(85, "formerly")
    t86o, t86d, t86s, t86n = W(86, "old-regime"), W(86, "default"), W(86, "section"), W(86, "neither")
    inlay(F.S6C_HEAD, x - 1830, y - 690, 100, tC, lit_t=t82t, ghost=True, align="left", font="head")
    txt(F.S6C_NOTE, x + 1830, y - 690, 64, tC, align="right")
    # line 82: three granite plates, their dated figures lit on their words; the Act's full label from the end of line 82
    PW = 1180.0
    plates = [("ACT", F.S6C_LAW[0].replace("ACT ", ""), t82a), ("IN FORCE", F.S6C_LAW[1].replace("IN FORCE ", ""), t82p),
              ("TAX YEAR", F.S6C_LAW[2].replace("TAX YEAR ", ""), t82y)]
    for k_, (lab, fig, tl) in enumerate(plates):
        px = x - 1830 + PW / 2 + k_ * (PW + 60)
        add(GranitePlate(px, y - 505, PW, 150, tC, lit_t=tl))
        txt(lab, px - PW / 2 + 50, y - 482, 64, tC, rgb=FMUTE)
        land(px + PW / 2 - 50, y - 478, 80, fig, tl, rgb=FINK, font="head", align="right")
    txt(F.S6C_SRC, x - 1830, y - 362, 64, E(82) + 0.06, rgb=NOTE)              # line 82 says the Act's name: after it
    # left: SECTION 22 (formerly 24(b)): a ₹2 lakh niche; the example's year-1 interest beside it
    LP = 140.0                                                 # 1 lakh = 140 world px (this station's scale)
    NB = y + 560
    tag = "OLD REGIME · BY OPTION"
    inlay(F.S6C_A[0], x - 1830, y - 235, 96, t83s - 0.3, lit_t=t83s, align="left", font="head")
    inlay(F.S6C_A[1], x - 1225, y - 235, 74, t83f - 0.3, lit_t=t83f, align="left", font="condb", rgb=FINK)
    lit(tag, x - 1830, y - 160, 66, t86o - 0.3, t86o, rgb=ACC, dim_rgb=(58, 56, 52))
    hA = F.TAX["interest_cap_self_occupied"] / F.LAKH * LP
    add(CapNiche(x - 1830, NB, 360, hA, tC, lit_t=t83t))
    land(x - 1430, NB - hA - 28, 104, F.S6C_A_CAP, t83t, q_from=tC, rgb=ACC, spin_rgb=Q)
    for k_, s_ in enumerate(("A YEAR, AT MOST", "ON HOME-LOAN INTEREST", F.S6C_A_SUB[1])):
        lit(s_, x - 1430, NB - hA + 62 + 64 * k_, 64, t83a - 0.3, t83a + 0.1 * k_, rgb=NOTE)
    lit("₹30,000 IF THE CONDITIONS", x - 1830, NB + 85, 64, t83t - 0.3, t83t + 0.4, rgb=FMUTE)
    lit("ARE NOT MET", x - 1830, NB + 150, 64, t83t - 0.3, t83t + 0.4, rgb=FMUTE)
    hI = F.YEAR1_INTEREST / F.LAKH * LP
    IX = x - 400
    add(InlayBar(IX, NB, 300, [dict(keys=[(t84f - 0.1, 0.0), (t84n, hI)], kind="int")], t84f - 0.3))
    lit(F.S6C_Y1[0], IX, NB - hI - 130, 70, t84f - 0.3, t84f, rgb=FINK, align="center")
    land(IX, NB - hI - 40, 100, F.S6C_Y1[1], t84n, q_from=t84f - 0.3, rgb=FINK, align="center", spin_rgb=Q)
    add(Rule((x - 1830, NB - hA), (IX + 190, NB - hA), t84n + 0.3, dur=0.4, width=7, rgb=BRASS_LT, dash=(20, 14)))
    # ≈ 2.1× THE CAP: two niches' height stacked beside the column
    for k_ in range(2):
        add(InlayBar(IX + 250, NB - k_ * hA, 100, [dict(h=hA, kind="ghost")], t84w - 0.1 + 0.15 * k_, frame=False))
    land(IX + 340, NB - hA - 60, 100, F.S6C_X2.split(" THE ")[0], t84w, q_from=t84f - 0.3, rgb=ACC, spin_rgb=Q)
    lit("THE CAP", IX + 340, NB - hA + 20, 70, t84w - 0.3, t84w + 0.1, rgb=ACC)
    lit(F.COMPUTED, IX + 340, NB - hA + 90, 64, t84w - 0.3, t84w + 0.1, rgb=NOTE)
    # right top: SECTION 123 + SCHEDULE XV (formerly 80C): a ₹1.5 lakh niche, shared; the year-1 principal inside it
    RX = x + 560
    hB = F.TAX["principal_cap_shared"] / F.LAKH * LP
    NB2 = y + 170
    inlay(F.S6C_B[0].split(" + ")[0], RX, y - 300, 96, t85s - 0.3, lit_t=t85s, align="left", font="head")
    lit("+ " + F.S6C_B[0].split(" + ")[1] + " · " + F.S6C_B[1], RX, y - 228, 64, t85s - 0.3, t85f, rgb=FINK)
    lit(tag, RX, y - 160, 66, t86o - 0.3, t86o, rgb=ACC, dim_rgb=(58, 56, 52))
    add(CapNiche(RX, NB2, 320, hB, tC, lit_t=t85o))
    hP = F.YEAR1_PRINCIPAL / F.LAKH * LP
    add(InlayBar(RX + 160, NB2 - 8, 260, [dict(keys=[(t85p, 0.0), (t85p + 0.5, hP)], kind="prin")], t85p - 0.2, frame=False))
    land(RX + 380, NB2 - hB + 70, 100, F.S6C_B_CAP, t85o, q_from=tC, rgb=ACC, spin_rgb=Q)
    for k_, s_ in enumerate(("A YEAR, AT MOST", "SHARED WITH ALL", "SCHEDULE XV ITEMS")):
        lit(s_, RX + 380, NB2 - hB + 140 + 62 * k_, 64, t85h - 0.3, t85h + 0.05 * k_, rgb=NOTE)
    land(RX + 160, NB2 - 36, 64, F.S6C_B_PRIN[1], t85p + 0.45, rgb=INK, font="condb", align="center")
    land(RX, NB2 - hB - 45, 64, F.S6C_B_PRIN[0], t85p + 0.3, rgb=FINK, font="condb")
    # line 86: section 202, the default regime: neither (both niches as dashed outlines, struck)
    NB3 = y + 600
    inlay(F.S6C_NEW[0].split(" (")[0], RX, y + 400, 96, t86s - 0.3, lit_t=t86s, align="left", font="head")
    lit("DEFAULT REGIME · " + F.S6C_NEW[1].split(" · ")[0], RX, y + 465, 64, t86d - 0.3, t86d, rgb=FINK)
    lit(F.S6C_NEW[1].split(" · ")[1], RX, y + 527, 64, t86d - 0.3, t86d, rgb=NOTE)
    for k_, hh in enumerate((hA, hB)):
        add(CapNiche(RX + 1000 + k_ * 150, NB3, 110, hh * 0.36, tC, dashed=True, strike_t=t86n + 0.12 * k_))
    land(RX, y + 640, 100, F.S6C_NEITHER[0], t86n, rgb=ACC, font="head")
    lit(F.S6C_NEITHER[1], RX, y + 712, 64, t86n - 0.3, t86n + 0.1, rgb=NOTE)
    hold(L(82) + 0.45, E(82), x, y, light=(x - 600, y - 400))
    ctx.frame(L(83) + 0.3, x - 8, y + 4, zoom=Z + 0.004, light=(x - 1100, y + 150))
    ctx.frame(L(84) + 0.3, x - 12, y + 5, zoom=Z + 0.006, light=(x - 600, y + 150))
    ctx.frame(L(85) + 0.3, x - 16, y + 6, zoom=Z + 0.008, light=(x + 900, y - 100))
    ctx.frame(L(86) + 0.3, x - 20, y + 7, zoom=Z + 0.010, light=(x + 700, y + 300))
    ctx.frame(E(86) - 0.15, x - 24, y + 8, zoom=Z + 0.012, light=(x + 300, y + 200))

    # ======================================================================== 6D · HOUSING IN BANK CREDIT (87)
    x, y = ctx.st(6, 3)
    tD = L(87) - 0.8
    t87s, t87t, t87p, t87f = W(87, "scale:"), W(87, "thirty-four"), W(87, "September,"), W(87, "fifteen")
    inlay(F.S6D_HEAD, x - 1830, y - 690, 100, tD, lit_t=t87s, ghost=True, align="left", font="head")
    txt(F.S6D_SRC2, x - 1830, y - 612, 64, tD)
    CELL, GAP = 112.0, 10.0
    SQ0 = y - 520
    add(CellSquare(x - 1830, SQ0, 10, 10, CELL, tD, gap=GAP, lit=(t87t - 0.05, F.S6D_CELLS), ring_t=t87f))
    R0 = x - 1830 + 10 * (CELL + GAP) + 120
    txt(F.S6D_ALL[0], R0, y - 440, 76, tD, rgb=FINK)
    fa, ua = F.S6D_ALL[1].split(" ", 1)                      # ₹229.9 · LAKH CRORE (the unit set beside the figure)
    txt(fa, R0, y - 330, 104, tD, rgb=FINK, font="fig")
    txt(ua, R0 + kit.text_width(doc.res(), fa, 104, "fig", 0.03) + 30, y - 330, 80, tD, rgb=FINK, font="head")
    txt(F.S6D_CELL, R0, y - 255, 64, tD, rgb=NOTE)
    lit(F.S6D_HOUSING[0], R0, y - 80, 78, tD, t87t, rgb=ACC)
    fh, uh = F.S6D_HOUSING[1].split(" ", 1)                  # ₹34.92 · LAKH CRORE
    land(R0, y + 50, 130, fh, t87t, q_from=tD, rgb=ACC, spin_rgb=Q)
    lit(uh, R0 + kit.text_width(doc.res(), fh, 130, "fig", 0.03) + 36, y + 50, 96, tD, t87t, rgb=ACC, font="head")
    lit(F.S6D_SRC, R0, y + 125, 66, t87t - 0.3, t87t + 0.1, rgb=NOTE)
    lit(F.S6D_GROWTH, R0, y + 225, 66, t87p - 0.3, t87p, rgb=FINK)
    land(R0, y + 420, 100, F.S6D_SHARE[0], t87f, rgb=ACC, font="head")
    lit(F.S6D_SHARE[1], R0, y + 495, 66, t87f - 0.3, t87f + 0.1, rgb=NOTE)
    ctx.frame(L(87) + 0.45, x, y, zoom=Z, light=(x - 900, y - 100))
    ctx.frame(t87t + 0.4, x - 8, y + 4, zoom=Z + 0.005, light=(x + 300, y - 100))
    ctx.frame(E(87) - 0.15, x - 14, y + 6, zoom=Z + 0.012, light=(x, y + 150))

    # ======================================================================== 6E · FIVE HABITS: READ THE KFS · KNOW THE TERMS (88-89)
    x, y = ctx.st(6, 4)
    tE = L(88) - 0.8
    t88h, t88r, t88p, t88t = W(88, "habits,"), W(88, "Read"), W(88, "prints"), W(88, "total")
    t89k, t89b, t89s, t89r = W(89, "Know"), W(89, "benchmark,"), W(89, "spread,"), W(89, "reset")
    inlay(F.S6E_HEAD, x - 1830, y - 690, 110, tE, lit_t=t88h, ghost=True, align="left", font="head")
    txt(F.S6E_HONEST[0], x + 1830, y + 600, 76, tE, rgb=FINK, align="right")
    txt(F.S6E_HONEST[1], x + 1830, y + 685, 70, tE, rgb=FINK, align="right")
    # 1 · READ THE KFS: a generic drawn KFS (RECREATION: the RBI template's own words), the example's total interest
    inlay(F.S6E_H1, x - 1830, y - 470, 84, tE, lit_t=t88r, ghost=True, align="left", font="head", rgb=ACC)
    rows = [(None, True), (F.S6E_KFS_ROWS[0], True), (None, True), (F.S6E_KFS_ROWS[1], False), (F.S6E_KFS_ROWS[2], True),
            (None, True)]
    KW, KH = 1900.0, 900.0
    add(KfsForm(x - 1830 + KW / 2, y - 400 + KH / 2 + 20, KW, KH, tE, F.S6E_KFS_TITLE, F.S6E_KFS_SUB, rows,
                values=[(4, F.S6E_KFS_VALUE, t88t)], hi=(3, t88p), size=64, box_w=420))
    txt(F.S6E_KFS_NOTE[1], x - 1830, y + 610, 64, tE)
    txt(F.S6E_KFS_RULE, x - 1830, y + 685, 64, tE)
    # 2 · KNOW THE TERMS: benchmark (a tread), spread (a piece drops onto it), reset dates (the month ring)
    C2 = x + 300
    inlay(F.S6E_H2, C2, y - 470, 84, tE, lit_t=t89k, ghost=True, align="left", font="head", rgb=ACC)
    TW_ = 640.0
    add(KeyTread(C2, y - 190, 120, [(tE, TW_)], tE, lit_t=t89b, unlit_t=t89b + 1.4))
    add(TreadPiece([(t89s - 0.3, C2 + TW_ / 2, y - 420), (t89s - 0.25, C2 + TW_ / 2, y - 285)], TW_, 60, t89s - 0.3,
                   lit_t=t89s + 0.1, dur=0.3))
    lit(F.S6E_TERMS[1][0], C2 + TW_ + 70, y - 300, 80, tE, t89s, rgb=FINK)
    lit(F.S6E_TERMS[1][1], C2 + TW_ + 70, y - 235, 64, tE, t89s, rgb=NOTE)
    lit(F.S6E_TERMS[0][0], C2 + TW_ + 70, y - 110, 80, tE, t89b, rgb=FINK)
    lit(F.S6E_TERMS[0][1], C2 + TW_ + 70, y - 45, 64, tE, t89b, rgb=NOTE)
    add(MonthRingN(C2 + 300, y + 330, 190, tE, lit_t=t89r, n=F.EBLR_RULE["reset_max_months"], width=60))
    lit(F.S6E_TERMS[2][0], C2 + TW_ + 70, y + 320, 80, tE, t89r, rgb=FINK)
    lit(F.S6E_TERMS[2][1], C2 + TW_ + 70, y + 385, 64, tE, t89r, rgb=NOTE)
    ctx.frame(L(88) + 0.45, x, y, zoom=Z, light=(x - 800, y - 100))
    ctx.frame(E(88), x - 8, y + 4, zoom=Z + 0.004, light=(x - 800, y + 100))
    ctx.frame(L(89) + 0.3, x - 12, y + 6, zoom=Z + 0.008, light=(x + 900, y))
    ctx.frame(E(89) - 0.15, x - 18, y + 8, zoom=Z + 0.012, light=(x + 900, y + 100))

    # ======================================================================== 6F · HABITS 3-5 (90-92)
    x, y = ctx.st(6, 5)
    tF = L(90) - 0.8
    t90a, t90w, t90e, t90t, t90c = W(90, "ask"), W(90, "writing:"), W(90, "E M I"), W(90, "tenure?"), W(90, "cost?")
    t91c, t91i = W(91, "Check"), W(91, "instalments")
    t92p, t92a, t92s, t92h, t92l = W(92, "paying"), W(92, "applied:"), W(92, "smaller"), W(92, "shorter"), W(92, "loan.")
    C1, C2, C3 = x - 1830, x - 560, x + 700
    inlay(F.S6F_H3, C1, y - 680, 72, tF, lit_t=t90a, ghost=True, align="left", font="head", rgb=ACC)
    inlay(F.S6F_H4, C2, y - 680, 72, tF, lit_t=t91c, ghost=True, align="left", font="head", rgb=ACC)
    inlay(F.S6F_H5, C3, y - 680, 72, tF, lit_t=t92p, ghost=True, align="left", font="head", rgb=ACC)
    # 3 · a question, in writing: a slip; the two levers as III's pictures (a wider tread, more treads)
    add(SlipPale(C1, y - 420, 1150, 330, tF, t90w, F.S6F_Q[0], list(F.S6F_Q[1]), size=80, sub_size=70,
                 sub_fonts=["condb", "condb"], sub_rgbs=[INK, INK], title_rgb=ACC_DK, title_lit=False))
    add(KeyTread(C1, y - 60, 100, [(tF, 420.0), (t90e, 500.0)], tF, share=F.FIRST_EMI_INTEREST_SHARE, ref=(420.0, t90e),
                 lit_t=t90e, unlit_t=t90e + 1.2, sfx=False))
    lit(F.S5F_LEVERS[0], C1 + 560, y - 35, 74, tF, t90e, rgb=ACC, font="head")
    add(FlightRow(C1, y + 120, F.SHARES[:48], tF, pitch=84, fw=66, th=18, lay=(tF, 0.01), add=(t90t, 12), sfx=False))
    lit(F.S5F_LEVERS[1], C1 + 560, y + 250, 74, tF, t90t, rgb=ACC, font="head")
    # 4 · check the statement: IV's generic quarterly statement, NUMBER OF EMIs LEFT marked
    rows = []
    for s_ in F.S4E_STMT_ROWS:
        rows += [(s_[0], len(s_) == 1)] + ([(s_[1], True)] if len(s_) > 1 else [])
    add(FormCard(C2 + 600, y - 60, 1200, 880, tF, F.S4E_STMT_HEAD, rows, hi=(3, t91i), size=62, title_size=68))
    txt(F.S4E_STMT_NOTE, C2, y + 470, 64, tF)
    txt(F.ILLUSTRATION + " · " + F.S4E_FORM_NOTE, C2, y + 545, 64, tF)
    # 5 · paid early: applied how? V's ₹5 lakh block, two arrows: a smaller EMI (a tread narrows) or a shorter loan
    BXc, BYc = C3 + 250, y - 330
    add(ChipBlock([(tF, BXc, BYc)], 480, 160, tF, kind="prin", label=F.S5C_PAID, size=84, lit_t=t92a))
    add(Arrow((BXc + 120, BYc + 100), (C3 + 300, y - 110), t92s - 0.1, dur=0.35, width=12, head=44, rgb=ACC))
    add(KeyTread(C3 + 200, y - 30, 100, [(tF, 480.0), (t92s, 400.0)], tF, share=F.FIRST_EMI_INTEREST_SHARE, ref=(480.0, t92s),
                 lit_t=t92s, unlit_t=t92s + 1.2))
    lit(F.S6F_OPTS[0], C3 + 200, y + 110, 76, tF, t92s, rgb=ACC, font="head")
    add(Arrow((BXc + 250, BYc + 90), (C3 + 860, y + 170), t92h - 0.1, dur=0.35, width=12, head=44, rgb=ACC))
    add(StairRow(C3 + 650, y + 200, F.SHARES[:36], tF, pitch=84, fw=66, th=18, lay=(tF, 0.01), lift=(t92h, 12, 60), sfx=False))
    lit(F.S6F_OPTS[1], x + 1800, y + 510, 76, tF, t92h, rgb=ACC, font="head", align="right")
    add(Arrow((x - 1260, y + 660), (x - 1820, y + 660), t92l, dur=0.4, width=14, head=60, rgb=ACC))
    ctx.frame(L(90) + 0.45, x, y, zoom=Z, light=(x - 1100, y - 100))
    ctx.frame(E(90), x - 8, y + 4, zoom=Z + 0.004, light=(x - 1100, y))
    ctx.frame(L(91) + 0.3, x - 12, y + 5, zoom=Z + 0.007, light=(x, y - 100))
    ctx.frame(L(92) + 0.3, x - 16, y + 6, zoom=Z + 0.010, light=(x + 1100, y))
    ctx.frame(E(92) - 0.15, x - 20, y + 8, zoom=Z + 0.012, light=(x + 600, y + 100))
    add(Veil(ctx.board, x - 2000, y - 900, x + 2000, y + 840, E(92) + 0.1, strength=0.30))
