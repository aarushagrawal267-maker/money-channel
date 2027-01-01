"""Chapter III · WHO MOVES YOUR RATE (lines 39-51; row 3, y = 6,000, running RIGHT; stations 3A..3F at x = 0 ... 27,000).

3A (39-40) THE RBI SETS THE REPO RATE: P01 (the RBI building, Mumbai; CC BY 4.0, credit beside it; no emblem dominates); FROM
           1 OCT 2019 on "first"; THE EXTERNAL BENCHMARK RULE (pale from arrival) lights on "banks": COMMERCIAL BANKS ·
           FLOATING-RATE RETAIL LOANS / (HOUSING, AUTO …) · NEW LOANS FROM THAT DATE / RBI · CIRCULAR · 4 SEP 2019; its limits
           small (older MCLR / base-rate loans continue; HFCs and NBFCs use their own benchmarks); a green link from the
           building to the rule on "link".
3B (41-43) THE RULE'S BENCHMARKS: four slips (REPO RATE · RBI lit and marked on "repo"; the T-bill yields and any other FBIL
           benchmark on "benchmarks"); YOUR RATE = BENCHMARK + SPREAD: a BENCHMARK tread and a SPREAD piece that drops on top of
           it on "spread", bracketed YOUR RATE; SPREAD: SET AT SANCTION on "sanctioned"; the RBI's reset sentence on a
           RECREATION card (RBI · CIRCULAR · 4 SEP 2019; real words, no emblem or letterhead), marked on "reset" and "three";
           1C's month ring returns and lights 3 of its 12 segments: RESET: 3 MONTHS AT MOST.
3C (44-46) THE REPO AND SBI'S EBLR, 2022–23 (chapter III's revealing move): a % axis from 0; the camera arrives pushed in on
           the repo at 4.00% (BEFORE 4 MAY 2022) and pulls back as 6.50% (FROM 8 FEB 2023) lands: steps only, the months
           between are not drawn (the research holds no repo steps between 4 May 2022 and 8 Feb 2023); +2.5 POINTS bracketed,
           9 MONTHS; SBI's EBLR (SBI · EBLR HISTORY) climbs in its dated jumps 6.65 -> 9.15 (+2.5, THE SAME RISE); 2.65 ABOVE
           THE REPO (COMPUTED) bracketed between the two lines. No "within days" claim (SBI's first 2022 move came 28 days after
           the repo's).
3D (47-48) ONE STEP · ON THE EXAMPLE (+25 BP): lever 1, the unit tread (₹43,391, to scale) widens by a green sliver (+₹794 A
           MONTH on "eight"); OR lever 2, 1F's stair (240 treads) gets 12.4 more treads (+12.4 MONTHS on "year").
3E (49-50) A BIGGER STEP · AND A CUT: +50 BP: the tread widens (+₹1,595) or the stair grows (+27.2 MONTHS); −50 BP (the other
           way: a cut): the tread narrows (−₹1,569, a dashed sliver) or 20 treads lift out of the stair (−20 MONTHS).
3F (51)    WHICH LEVER MOVES? a wider tread (WIDER TREAD = BIGGER EMI) and a longer stair (MORE TREADS = LONGER LOAN); WHO
           CHOOSES? (no answer yet); a NEW tied file C (1B's question, still tied: OPENED IN VI); NEXT: IV · THE TENURE-CREEP
           TRAP and the green arrow out RIGHT; the station sinks back.
Facts from ctx.F only (the FILM BLOCK and the STAGE-2 BLOCK); every figure lands at once on its word.
"""
import kit
from engine import Print

from items import (ACC, ACC_DK, BRASS_LT, FINK, FMUTE, INK, Arrow, Bracket, FlightRow, Inlay, KeyTread, LitTxt, MonthRingN, Ping, Ring,
                   RecCard, Rule, Slip, SlipPale, StepLine, TiedFile, TreadPiece, Veil)

NOTE = (226, 220, 206)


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
        return add(ctx.Land(x, y, size, 1.0, t, fmt=lambda v, s=text: s, align=align, rgb=rgb, font=font,
                            spin_from=q_from, **k))

    def vbracket(x, y0, y1, t, tick=-45, width=10, rgb=ACC):
        add(Rule((x + tick, y0), (x, y0), t, dur=0.2, width=width, rgb=rgb))
        add(Rule((x, y0), (x, y1), t + 0.1, dur=0.4, width=width, rgb=rgb))
        add(Rule((x, y1), (x + tick, y1), t + 0.45, dur=0.2, width=width, rgb=rgb))

    Q = (96, 92, 86)

    # ======================================================================== 3A · THE RBI; THE EXTERNAL BENCHMARK RULE (39-40)
    x, y = ctx.st(3, 0)
    tA = L(39) - 0.8
    t39p = W(39, "repo")
    t40f, t40b, t40l, t40e = W(40, "first"), W(40, "banks"), W(40, "link"), W(40, "external")
    add(Print("P01", x - 1060, y - 175, 1480, rot=-0.8, t_in=tA, pin=False, sfx=False))
    txt(F.S3A_PHOTO[0], x - 1790, y + 500, 66, tA)
    txt(F.S3A_PHOTO[1], x - 1790, y + 578, 66, tA)
    RX = x - 210
    inlay(F.S3A_HEAD, RX, y - 640, 92, tA, lit_t=t39p, ghost=True, align="left", font="head")
    land(RX, y - 430, 130, F.S3A_FROM, t40f, rgb=ACC, font="head")
    add(SlipPale(RX, y - 70, 2040, 450, tA, t40b, F.S3A_RULE[0], list(F.S3A_RULE[1:]), size=88, sub_size=76,
             sub_fonts=["condb", "cond", "condb"], sub_rgbs=[INK, INK, ACC_DK], title_rgb=INK, title_lit=False))
    for k_, s_ in enumerate(F.S3A_LIMITS):
        lit(s_, RX, y + 285 + 80 * k_, 68, tA, t40e, rgb=NOTE, font="cond")
    add(Arrow((x - 330, y + 40), (RX - 20, y - 40), t40l - 0.1, dur=0.5, width=12, head=46, rgb=ACC))
    add(Ping(RX + 60, y - 70, t40l, r=180, rings=1))
    hold(L(39) + 0.45, E(39), x, y, light=(x - 1000, y - 100))
    ctx.frame(L(40) + 0.3, x + 18, y + 6, zoom=Z + 0.006, light=(x + 700, y - 200))
    ctx.frame(E(40) - 0.15, x + 26, y + 8, zoom=Z + 0.012, light=(x + 700, y))

    # ======================================================================== 3B · BENCHMARKS; YOUR RATE; THE RESET (41-43)
    x, y = ctx.st(3, 1)
    tB = L(41) - 0.8
    t41r, t41b = W(41, "repo"), W(41, "benchmarks")
    t42a, t42s, t42n = W(42, "adds"), W(42, "spread"), W(42, "sanctioned")
    t43r, t43t = W(43, "reset"), W(43, "three")
    inlay(F.S3B_HEAD, x - 1830, y - 690, 100, tB, lit_t=t41b, ghost=True, align="left", font="head")
    for k_, s_ in enumerate(F.S3B_BENCH):
        yy = y - 560 + 150 * k_
        add(Slip(x - 1830, yy, 1450, 124, tB, t41r if k_ == 0 else t41b + 0.1 * k_, s_, (), size=66, title_rgb=INK,
                 title_lit=False, sfx=(k_ < 2)))
    add(Rule((x - 1870, y - 600), (x - 1870, y - 520), t41r, dur=0.25, width=14, rgb=ACC))
    inlay(F.S3B_FORMULA, x - 1830, y + 100, 84, tB, lit_t=t42a, ghost=True, align="left", font="head")
    BW_, SW_ = 1000.0, 360.0
    add(KeyTread(x - 1830, y + 260, 130, [(tB, BW_)], tB))
    txt(F.S3B_PARTS[0], x - 1830 + BW_ / 2, y + 282, 64, tB, rgb=INK, align="center")
    add(TreadPiece([(t42s - 0.35, x - 1830 + BW_ + SW_ / 2, y + 120), (t42s - 0.3, x - 1830 + BW_ + SW_ / 2, y + 260)],
                   SW_, 130, t42s - 0.35, lit_t=t42s + 0.2, dur=0.35, label=F.S3B_PARTS[1], size=68))
    add(Bracket(x - 1830, x - 1830 + BW_ + SW_, y + 380, t42s + 0.35, tick=-40, width=10, rgb=ACC))
    lit(F.S3B_PARTS[2], x - 1830 + (BW_ + SW_) / 2, y + 465, 76, tB, t42s + 0.45, rgb=ACC, align="center")
    lit(F.S3B_SPREAD, x - 1830, y + 570, 66, tB, t42n, rgb=NOTE)
    hc = RecCard.need_h(len(F.S3B_CARD), 80, header=True, hs=66)
    add(RecCard(x + 860, y - 700 + hc / 2, 1740, hc, tB, F.S3B_CARD, header=F.S3B_CARD_HEAD, footer=F.RECREATION, size=80,
                header_size=66, hi=[(2, t43r), (3, t43t)]))
    add(MonthRingN(x + 300, y + 400, 210, tB, lit_t=t43t, n=F.EBLR_RULE["reset_max_months"], width=66))
    inlay(F.S3B_RING, x + 590, y + 430, 88, t43t - 0.3, lit_t=t43t, align="left", font="condb", rgb=ACC)
    hold(L(41) + 0.45, E(41), x, y, light=(x - 1100, y - 300))
    ctx.frame(L(42) + 0.3, x + 18, y + 6, zoom=Z + 0.006, light=(x - 1100, y + 300))
    ctx.frame(L(43) + 0.3, x + 24, y + 8, zoom=Z + 0.009, light=(x + 700, y - 200))
    ctx.frame(E(43) - 0.15, x + 30, y + 10, zoom=Z + 0.012, light=(x + 500, y + 100))

    # ======================================================================== 3C · THE STEP LINES: REPO AND SBI'S EBLR (44-46)
    x, y = ctx.st(3, 2)
    tC = L(44) - 0.8
    t44m = W(44, "May")
    t44f, t44s = W(44, "four"), W(44, "six")
    t45t, t45n = W(45, "two"), W(45, "nine")
    t46s, t46r, t46sa = W(46, "S B I"), W(46, "rose"), W(46, "same")
    d0, d1 = F.CHART_3C
    XA, XB = x - 1450, x + 1700
    BASE, PPT = y + 420, 95.0

    def X(d):
        return XA + (d - d0).days / (d1 - d0).days * (XB - XA)

    def Y(v):
        return BASE - v * PPT

    def dot(xx, yy, t, rgb=ACC):
        add(Ring(xx, yy, 9, t, width=20, rgb=rgb, dur=0.05))

    t_rev = t44s + 0.25                                       # heading, date ticks, sources and the gap note after the pull-back
    inlay(F.S3C_HEAD, x - 1830, y - 690, 100, t_rev - 0.3, lit_t=t_rev, align="left", font="head")
    txt("REPO: " + F.S3C_SRC[0] + " · SBI'S EBLR: " + F.S3C_SRC[1], x - 1830, y - 615, 64, t_rev, rgb=NOTE)
    add(Rule((XA, BASE), (XB, BASE), tC, dur=0.4, width=8, rgb=FINK))
    add(Rule((XA, BASE), (XA, Y(10) - 30), tC, dur=0.4, width=8, rgb=FINK))
    for (v, s_) in F.S3C_YTICKS:
        if v > 0:
            add(Rule((XA, Y(v)), (XB, Y(v)), tC + 0.1, dur=0.5, width=4, rgb=(92, 88, 82), dash=(22, 18)))
        add(Rule((XA - 30, Y(v)), (XA, Y(v)), tC, dur=0.2, width=6, rgb=FINK))
        txt(s_, XA - 45, Y(v) + 22, 64, tC, rgb=NOTE, align="right")
    txt(F.S3C_AXIS, XA + 30, Y(10) + 22, 64, tC, rgb=NOTE)
    for (d_, s_), al in zip(F.S3C_XTICKS, ("left", "center", "right")):
        add(Rule((X(d_), BASE), (X(d_), BASE + 30), tC, dur=0.2, width=6, rgb=FINK))
        txt(s_, X(d_), BASE + 95, 64, t_rev, rgb=NOTE, align=al)
    # the repo (RBI MPC resolutions): 4.00% up to 4 May 2022, 4.40% from 4 May 2022, 6.50% from 8 Feb 2023. The research holds
    # no step in between, so NO line is drawn from 4 May 2022 to 8 Feb 2023 (a gap, labelled); nothing is inferred from SBI.
    xa1, xb0 = X(F.D_REPO_A), X(F.D_REPO_B)
    t_step = t44f + 0.3
    add(StepLine([(XA, xa1, Y(F.REPO_A), t44m - 0.2), (xa1, xa1, Y(F.REPO_MAY22), t_step)], tC, rgb=ACC, width=14, dur=0.6))
    dot(xa1, Y(F.REPO_MAY22), t_step)
    add(StepLine([(xb0, XB, Y(F.REPO_B), t44s)], tC, rgb=ACC, width=14, dur=0.35))
    dot(xb0, Y(F.REPO_B), t44s)
    land(XA + 20, Y(F.REPO_A) + 85, 76, F.S3C_REPO_A[0], t44f, q_from=tC, rgb=ACC, font="condb", spin_rgb=FMUTE)
    lit(F.S3C_REPO_A[1], XA + 20, Y(F.REPO_A) + 160, 64, t44m - 0.3, t44m, rgb=NOTE)
    land(xa1 + 40, Y(F.REPO_MAY22) + 22, 64, F.S3C_REPO_STEP, t_step, rgb=ACC, font="condb")
    land(XB, Y(F.REPO_B) - 40, 76, F.S3C_REPO_B[0], t44s, rgb=ACC, font="condb", align="right")
    land(XB, Y(F.REPO_B) + 80, 64, F.S3C_REPO_B[1], t44s, rgb=NOTE, font="condb", align="right")
    txt(F.S3C_NOT_SHOWN, (xa1 + xb0) / 2 + 120, Y(F.REPO_MAY22) - 10, 64, t_rev, rgb=FMUTE, align="center")
    # line 45: the two measures, drawn apart from the rate path: a brace at the right edge between the 4.00 and 6.50 levels
    # (+2.5 POINTS) and the 4 May 2022 - 8 Feb 2023 span as a bracket under the axis (9 MONTHS)
    xr = XB + 80
    vbracket(xr, Y(F.REPO_A), Y(F.REPO_B), t45t - 0.3, tick=-35)
    land(xr - 50, Y(F.REPO_A) - 40, 92, F.S3C_RISE, t45t, rgb=ACC, align="right")
    land(xr - 50, Y(F.REPO_A) + 35, 64, F.S3C_RISE_SUB, t45t, rgb=NOTE, font="condb", align="right")
    add(Bracket(xa1, xb0, BASE + 150, t45n - 0.2, tick=-40, width=10, rgb=ACC))
    land((xa1 + xb0) / 2, BASE + 240, 84, F.S3C_MONTHS, t45n, rgb=ACC, font="head", align="center")
    # line 46: SBI's EBLR climbs in its dated jumps (SBI · EBLR HISTORY)
    eb = F.EBLR_2022
    n_ = len(eb)
    lv = []
    for k_, (d_, v_) in enumerate(eb):
        xs = XA if k_ == 0 else X(d_)
        xe = X(eb[k_ + 1][0]) if k_ + 1 < n_ else XB
        lv.append((xs, xe, Y(v_), t46s + (t46r - t46s) * k_ / (n_ - 1)))
    add(StepLine(lv, tC, rgb=BRASS_LT, width=12, dur=0.3))
    land(XA + 20, Y(eb[0][1]) - 54, 68, F.S3C_EBLR_A[0], t46s, rgb=BRASS_LT, font="condb")
    lit(F.S3C_EBLR_A[1], XA + 20, Y(eb[0][1]) - 128, 64, t46s - 0.3, t46s, rgb=NOTE)
    land(XB, Y(eb[-1][1]) - 40, 76, F.S3C_EBLR_B, t46r, rgb=BRASS_LT, font="condb", align="right")
    land(XB, Y(eb[-1][1]) - 135, 84, F.S3C_EBLR_RISE + " · " + F.S3C_SAME, t46sa, rgb=ACC, font="head", align="right")
    vbracket(XA + 40, Y(F.REPO_A), Y(eb[0][1]), t46sa + 0.25, tick=30, rgb=FINK, width=8)    # the 2.65 gap (4.00 to 6.65)
    lit(F.S3C_GAP, XA + 100, Y(eb[0][1]) + 80, 64, t46sa + 0.3, t46sa + 0.5, rgb=FINK)
    # the camera: arrives pushed in on the repo at 4%, pulls back as 6.5% lands (the reveal)
    ctx.frame(L(44) + 0.40, x - 1250, y + 115, zoom=1.5, strength=0.20, light=(x - 1100, y + 80))
    ctx.frame(t44s - 0.05, x - 1236, y + 117, zoom=1.52, strength=0.20, light=(x - 1000, y + 80))
    ctx.frame(t44s + 0.85, x, y, zoom=Z, strength=0.22, light=(x + 400, y))
    ctx.frame(E(44), x + 8, y + 4, zoom=Z + 0.003, strength=0.22, light=(x + 400, y))
    ctx.frame(L(45) + 0.3, x + 12, y + 6, zoom=Z + 0.005, light=(x + 800, y + 200))
    ctx.frame(L(46) + 0.3, x + 18, y + 8, zoom=Z + 0.008, light=(x, y - 200))
    ctx.frame(E(46) - 0.15, x + 26, y + 10, zoom=Z + 0.012, light=(x + 300, y - 200))

    # ======================================================================== 3D · ONE STEP ON THE EXAMPLE: TWO LEVERS (47-48)
    x, y = ctx.st(3, 3)
    tD = L(47) - 0.8
    t47s = W(47, "step")
    t48t, t48e, t48o, t48y = W(48, "Twenty-five"), W(48, "eight"), W(48, "or", 1), W(48, "year")
    inlay(F.S3D_HEAD, x - 1830, y - 690, 104, tD, lit_t=t47s, ghost=True, align="left", font="head")
    txt(F.S3D_NOTE, x - 1830, y - 605, 64, tD)
    land(x + 1830, y - 660, 130, F.S3D_BP, t48t, q_from=tD, rgb=ACC, align="right")
    RS = 0.07                                                 # ₹1 = 0.07 px: ₹43,391 = 3,037 px
    W0 = F.E * RS
    dw = F.STEPS[0.0025]["emi_change"] * RS
    inlay(F.S3D_L1, x - 1830, y - 450, 76, tD, lit_t=t48e - 0.2, ghost=True, align="left", font="condb")
    add(KeyTread(x - 1830, y - 300, 150, [(tD, W0), (t48e, W0 + dw)], tD, ref=(W0, t48e), lit_t=t48e, unlit_t=t48e + 1.4))
    land(x - 1830 + W0 / 2, y - 268, 92, F.rs(F.E), tD, rgb=INK, align="center")
    land(x - 1830 + W0 + dw + 60, y - 270, 104, F.S3D_EMI, t48e, q_from=tD, rgb=ACC)
    lit(F.S3E_A_MONTH, x - 1830 + W0 + dw + 60, y - 185, 70, t48e - 0.3, t48e, rgb=FINK)
    inlay(F.S3D_OR, x - 1830, y - 20, 96, tD, lit_t=t48o, ghost=True, align="left", font="head")
    inlay(F.S3D_L2, x - 1830 + 230, y - 20, 76, tD, lit_t=t48y - 0.2, ghost=True, align="left", font="condb")
    PITCH = 128.0
    sr = add(FlightRow(x - 1830, y + 70, F.SHARES, tD, pitch=PITCH, fw=106, th=30, lay=(tD, 0.01),
                       add=(t48y, F.STEPS[0.0025]["months_change"])))
    xe = sr.end_x(len(F.SHARES) + 13)
    land(xe + 60, y + 285, 96, F.S3D_MON, t48y, q_from=tD, rgb=ACC)
    txt(F.UNIT_SHORT, x - 1830, y + 520, 66, tD)
    hold(L(47) + 0.45, E(47), x, y, light=(x - 200, y - 200))
    ctx.frame(L(48) + 0.3, x + 16, y + 6, zoom=Z + 0.006, light=(x + 900, y - 250))
    ctx.frame(t48y - 0.1, x + 22, y + 8, zoom=Z + 0.009, light=(x + 900, y + 250))
    ctx.frame(E(48) - 0.15, x + 28, y + 10, zoom=Z + 0.012, light=(x + 700, y + 250))

    # ======================================================================== 3E · A BIGGER STEP, AND A CUT (49-50)
    x, y = ctx.st(3, 4)
    tE = L(49) - 0.8
    t49f, t49o, t49t = W(49, "Fifty"), W(49, "one"), W(49, "two")
    t50r, t50d, t50o, t50w = W(50, "Rates"), W(50, "down"), W(50, "one"), W(50, "twenty")
    inlay(F.S3E_HEAD, x - 1830, y - 690, 104, tE, lit_t=t49f, ghost=True, align="left", font="head")
    txt(F.S3E_NOTE, x - 1830, y - 605, 64, tE)
    RS = 0.034                                                # ₹1 = 0.034 px: ₹43,391 = 1,475 px (both rows)
    W0 = F.E * RS
    TX, SX = x - 1340, x + 420
    rows = [(y - 330, 0.005, t49f, t49o, t49t, "add"), (y + 280, -0.005, t50d, t50o, t50w, "cut")]
    for i, (ry, d, t_bp, t_emi, t_mon, kind) in enumerate(rows):
        bp, emi_s, mon_s = F.S3E_ROWS[i]
        dw = F.STEPS[d]["emi_change"] * RS
        land(x - 1830, ry + 40, 104, bp, t_bp, q_from=tE, rgb=ACC)
        add(KeyTread(TX, ry, 130, [(tE, W0), (t_emi, W0 + dw)], tE, ref=(W0, t_emi), lit_t=t_emi, unlit_t=t_emi + 1.4))
        land(TX + W0 / 2, ry + 27, 76, F.rs(F.E), tE, rgb=INK, align="center")
        land(TX, ry + 175, 92, emi_s, t_emi, q_from=tE, rgb=ACC)
        lit(F.S3E_A_MONTH, TX + 430, ry + 175, 70, t_emi - 0.3, t_emi, rgb=FINK)
        inlay(F.S3D_OR, SX - 170, ry + 25, 76, tE, lit_t=t_mon - 0.5, ghost=True, align="left", font="condb")
        if kind == "add":
            fr = add(FlightRow(SX, ry - 108, F.SHARES, tE, pitch=56, fw=46, th=18, lay=(tE, 0.01),
                               add=(t_mon, F.STEPS[d]["months_change"])))
        else:
            fr = add(FlightRow(SX, ry - 108, F.SHARES, tE, pitch=56, fw=46, th=18, lay=(tE, 0.01),
                               cut=(t_mon, -F.STEPS[d]["months_change"])))
        land(SX, ry + 175, 92, mon_s, t_mon, q_from=tE, rgb=ACC)
    lit(F.S3E_CUT, x - 1830, y + 110, 70, tE, t50r, rgb=FINK)
    txt(F.UNIT_SHORT, x - 1830, y + 640, 64, tE)
    hold(L(49) + 0.45, E(49), x, y, light=(x, y - 300))
    ctx.frame(L(50) + 0.3, x + 16, y + 6, zoom=Z + 0.006, light=(x, y + 250))
    ctx.frame(E(50) - 0.15, x + 26, y + 10, zoom=Z + 0.012, light=(x + 300, y + 250))

    # ======================================================================== 3F · WHICH LEVER? WHO CHOOSES? (line 51)
    x, y = ctx.st(3, 5)
    tF = L(51) - 0.8
    t51b, t51l, t51r, t51w, t51d = W(51, "bigger"), W(51, "longer"), W(51, "rises"), W(51, "who"), W(51, "decides")
    inlay(F.S3F_HEAD, x - 1830, y - 690, 110, tF, lit_t=t51b - 0.1, ghost=True, align="left", font="head")
    RS = 0.034
    W0 = F.E * RS
    dw = F.STEPS[0.005]["emi_change"] * RS * 2.0
    add(KeyTread(x - 1830, y - 340, 140, [(tF, W0), (t51b, W0 + dw)], tF, ref=(W0, t51b), lit_t=t51b))
    lit(F.S3F_EMI, x - 1830, y - 150, 76, tF, t51b, rgb=FINK)
    add(FlightRow(x + 120, y - 480, F.SHARES, tF, pitch=68, fw=56, th=20, lay=(tF, 0.01), add=(t51l, 24)))
    lit(F.S3F_TEN, x + 120, y - 150, 76, tF, t51l, rgb=FINK)
    txt(F.ILLUSTRATION, x + 1830, y - 560, 64, tF, align="right")
    inlay(F.S3F_Q, x - 1830, y + 170, 120, tF, lit_t=t51w, ghost=True, align="left", font="head", rgb=ACC)
    add(TiedFile(x + 1050, y + 250, 1300, 380, tF, "C", list(F.LOOPS["C"]), lit_t=t51r, size=66))
    inlay(F.S3F_NEXT, x + 1250, y + 645, 76, t51d - 0.3, lit_t=t51d, ghost=True, align="right", font="condb", rgb=FINK)
    add(Arrow((x + 1300, y + 620), (x + 1820, y + 620), t51d + 0.25, dur=0.4, width=14, head=60, rgb=ACC))
    ctx.frame(L(51) + 0.45, x, y, zoom=Z, light=(x - 300, y - 200))
    ctx.frame(E(51) - 0.15, x + 12, y + 6, zoom=Z + 0.012, light=(x + 300, y + 100))
    add(Veil(ctx.board, x - 2000, y - 900, x + 2000, y + 840, E(51) + 0.1, strength=0.30))
    # the U board: scene.py chalks the payoff at E + 0.30 over 0.55 s a line (the last line ends at E + 1.15, after the camera has
    # begun to leave at E + 1.10). Chalk it earlier and faster so the whole board is written as the camera lands (E + 0.50) and
    # reads for about a second (E + 0.5 .. E + 1.45); its flash strikes as the camera arrives.
    ctx.marks[3].t_in, ctx.marks[3].dur = E(51) - 0.20, 0.40
    ctx.marks[3].tack.t_in = E(51) + 0.55

