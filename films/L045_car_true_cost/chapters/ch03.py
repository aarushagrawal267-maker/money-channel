"""Chapter III · THE COST WITH NO BILL (lines 38-47; row 3, running RIGHT; stations 3A..3F at x = 0 ... 27,000, y = 6,000).
Answers OPEN QUESTION A (1B's tag A: THE COST WITH NO BILL?) in 3A, as line 38 names depreciation.

3A (38-41) THE SIXTH PART · PER YEAR: II's whole bill again (the five coloured parts and the dashed block, $0-$13,000 yearly axis,
           AAA'S TOTAL $12,863 with NEW CAR · 5 YEARS · 75,000 MILES); on "depreciation" the dashed block is filled charcoal and
           named DEPRECIATION (written on it), and a new small tag answers A (A · THE COST WITH NO BILL? · DEPRECIATION + an orange
           tick); AAA's definition NEW PRICE − TRADE-IN VALUE AFTER 5 YEARS · AAA on "gap". Line 39: $4,422 pings on "four"; the block
           is laid five times under itself (true to scale) and $22,110 lands on "twenty-two" (2nd) with OVER 5 YEARS / $4,422 x 5.
           Line 40: 34% is written on the block on "third", ringed orange (≈ 1/3 · BIGGEST OF THE SIX on "largest"). Line 41: a
           generic car (no badge, no plate) with a manila trade-in tag tied to its mirror: PAID AT THE END: / SOLD · TRADED · /
           WRITTEN OFF, lit on the words.
3B (42-43) KBB · VALUE LEFT: KBB's average table as six separate rows on a percent tape measure (never a curve): NEW 100%; each
           year's slate value tape unrolls over a dashed outline of the new price (what is gone stays dashed): 84% ("eighty-four"),
           72% ("Seventy-two"), 61% ("sixty-one"), 52% (year 4, no word: just before "forty-five"), 45% ("forty-five"); the KBB
           receipt (CAR DEPRECIATION PAGE · UNDATED · READ 1 JAN 2027); % OF THE NEW PRICE · AVERAGE TABLE · YEAR MARKS ONLY.
3C (44)    A SECOND MEASURE: iSeeCars on the same percent axis: NEW PRICE* 100% and 5 YEARS OLD, whose last 41.8% is peeled away on
           "forty-one" (41.8% LOST); KBB's year-5 mark (45% LEFT) as a dashed reference on "differ"; a generic car with a tag:
           ASKING PRICE (on "asking"); ASKING PRICES OF 5-YEAR-OLD CARS / VS THEIR NEW PRICE (*INFLATION-ADJUSTED); the iSeeCars
           receipt (MARCH 2026 · ASKING PRICES · 950,000+ CARS).
3D (45)    ISEECARS · BY MODEL (no model names): % lost in charcoal tape: LOWEST 9.6% ("nine"), AVERAGE 41.8%, HIGHEST 63.1%
           ("sixty-three"); a bracket BY MODEL: 9.6% TO 63.1%.
3E (46)    DIFFERENT MEASURES (the chapter's revealing move): the camera arrives pushed in on three upright tape markers on one
           percent axis (% of the new price lost in 5 years): 41.8% ISEECARS (asking prices), 55% KBB (average table, year 5) and
           AAA ≈ 56% ($22,110 ÷ its own $39,376 average MSRP · COMPUTED: AAA's basket, never KBB's price); it pulls back during "no
           single true number" (whole and still from L(46) + 1.45 to L(47) - 0.15, about 2.1 s); on "range" a hatched band unrolls
           from 9.6% to 63.1% (MODELS) - EACH MEASURES SOMETHING DIFFERENT. None is crowned.
3F (47)    PER MONTH: the hand-off to IV: 1A's white tape (MONTHLY LOAN PAYMENT $773, EXPERIAN · Q3 2026) on the monthly tape measure,
           1B's tag B lit (SMALLER PAYMENT, BIGGER WHAT?), the generic car; NEXT: IV · THE LOAN and the arrow out RIGHT; Veil at
           E(47) + 0.1.
Facts from ctx.F only; every figure lands at once on its word ("?" before, or with its tape), never rolls.
"""
import kit

from items import (ACC, ACC_DK, INK, MUTE, PAPER, PART_RGB, PAY_TAPE, Arrow, Bracket, CarTop, GlowBox, MaskLabel, Marker, Ping,
                   Receipt, Rule, SmallTag, Stencil, Tape, TapeMeasure, TickMark, Veil, WorkTag)

PRICE = (74, 98, 132)                 # slate: the value of the car (as the price tapes in chapter I)
DEP = PART_RGB["Depreciation"]


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    Z = 0.9105
    res = doc.res()

    def hold(t_a, t_b, x, y, z=Z, dz=0.006, light=None, strength=0.16, radius=None):
        """two keys (a slow drift in; odd rows drift RIGHT) that hold a station from t_a to t_b"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light, radius=radius)
        if t_b - t_a > 0.15:
            ctx.frame(t_b, x + 6, y + 3, zoom=z + dz, strength=strength, light=light, radius=radius)

    def txt(text, x, y, size, t_in, rgb=MUTE, font="condb", align="left", **k):
        return add(kit.Txt(text, x, y, size, t_in, rgb=rgb, font=font, align=align, track=k.pop("track", 0.03), **k))

    def land(x, y, size, text, t, q_from=None, rgb=INK, align="left", font="fig", **k):
        return add(ctx.Land(x, y, size, 1.0, t, fmt=lambda v, s=text: s, align=align, rgb=rgb, font=font,
                            spin_from=q_from, spin_rgb=k.pop("spin_rgb", (128, 124, 118)), **k))

    def receipt(x, y, lines, t, w=700, size=70, lit=None, rot=0.0):
        rows = [(s, size, INK, (lit[i] if lit else None)) for i, s in enumerate(lines)]
        return add(Receipt(x, y, w, t, rows, rot=rot, pad=36, gap=1.28))

    def tw(s, size, font):
        return kit.text_width(res, s, size, font, 0.03)

    def pct_axis(X0, yb, t, vmax=100, pp=20.0):
        return add(TapeMeasure(X0, yb, pp, vmax, t, ext=[(t, float(vmax))], major=20 if pp < 30 else 10, minor=10 if pp < 30 else 5,
                               label=F.PCT_TICK, h=100, size=66, sfx=False))

    # ======================================================================== 3A · THE SIXTH PART (lines 38-41): answer A
    x, y = ctx.st(3, 0)
    ti = L(38) - 0.8
    X0, YPP = x - 1400, 0.2                                  # II's whole-bill axis: $0 .. $13,000 a year over 2,600 px
    YT, TH = y - 330, 200
    t_dep = W(38, "depreciation")
    t_gap = W(38, "gap")
    t_four = W(39, "four")
    t_22 = W(39, "twenty-two", nth=1)                        # "twenty-two" (1st) is inside "four hundred twenty-two"
    t_third, t_large = W(40, "third"), W(40, "largest")
    t_paid, t_sold, t_wo = W(41, "paid"), W(41, "sold"), W(41, "written")
    add(Stencil(F.S3A_HEAD, x - 1830, y - 690, 120, ti, sfx=False))
    add(MaskLabel(F.S2_UNIT, x - 400, y - 700, 70, ti, rot=-0.5))
    tma = add(TapeMeasure(X0, y - 40, YPP, F.S2C_AXIS_MAX, ti, ext=[(ti, float(F.S2C_AXIS_MAX))], major=2000, minor=1000,
                          label=F.YEAR_TICK, h=100, size=66, sfx=False))
    parts, v0 = [], 0.0
    for k in F.PART_ORDER:
        v1 = v0 + F.S2_YEAR[k]
        parts.append(dict(v0=v0, v1=v1, rgb=PART_RGB[k]) if k != "Depreciation" else
                     dict(v0=v0, v1=v1, rgb=DEP, style="ghost", t_solid=t_dep + 0.2))   # filled as the camera lands
        v0 = v1
    v5, vall = parts[-1]["v0"], parts[-1]["v1"]
    add(Tape(X0, YT, TH, YPP, parts, ti, unroll=[(ti, vall)], seg=F.S2_SEG, roll=False))
    xd0, xd1 = tma.x_at(v5), tma.x_at(vall)
    xdc = (xd0 + xd1) / 2
    add(MaskLabel(F.S2C_Q, xdc, YT + 40, 110, ti, align="center", tape=False, t_out=t_dep + 0.3))
    add(MaskLabel(F.S3A_NAME, xd0 + 30, YT + 26, 66, t_dep + 0.5, rgb=PAPER, tape=False))
    land(xd1 - 30, YT + 36, 100, F.S3A_PCT, t_third + 0.02, rgb=PAPER, align="right")
    add(GlowBox(xd0, YT - TH / 2, xd1, YT + TH / 2, t_third - 0.05))
    land(xdc, YT - 140, 150, F.S2_FIG["Depreciation"], ti, align="center")
    add(Ping(xdc, YT - 190, t_four, r=210))
    add(MaskLabel("AAA'S TOTAL", xd1 + 64, YT - 110, 76, ti, rot=-0.6))
    land(xd1 + 64, YT + 60, 160, F.S2_TOTAL_FIG, ti, rgb=ACC_DK)
    add(MaskLabel(F.AAA_ASSUME, x + 330, y + 700, 66, ti, rot=-0.3))
    txt(F.S3A_DEF, X0, y - 575, 66, t_gap - 0.05)
    txt(F.S3A_PCT_SUB, X0, y - 470, 80, t_large - 0.05, rgb=ACC_DK, font="condx")
    # answer A: a new small tag with an orange tick
    t_ans = t_dep + 0.6
    add(SmallTag(x - 1400, y + 105, 1450, 265, ti, [(F.S3A_A[0], 72, "condx", INK, None), (F.S3A_A[1], 96, "condx", ACC_DK, t_ans)],
                 letter="A", rot=-0.6))
    add(TickMark(x - 1040 + tw(F.S3A_A[1], 96, "condx") + 110, y + 105 + 38 + 72 * 1.22 + 96 * 1.22 - 6, 110, t_ans + 0.25))
    # $22,110 over five years: the block laid five times, true to scale, one under another
    for i in range(5):
        tb = t_22 - 0.75 + 0.14 * i
        add(Tape(xd0, y + 140 + i * 84, 64, YPP, [dict(v0=0.0, v1=float(F.W["dep"]), rgb=DEP)], ti,
                 unroll=[(tb, 0.0), (tb + 0.22, float(F.W["dep"]))], seg=F.S2_SEG, roll=False))
    land(xd1 + 64, y + 360, 150, F.S3A_5Y, t_22 + 0.02, q_from=ti, rgb=ACC_DK)
    for j, s in enumerate(F.S3A_5Y_SUB.split(" · ")):
        txt(s, xd1 + 66, y + 450 + 78 * j, 66, t_22 + 0.3, rgb=INK)
    # line 41: paid when the car is sold, traded or written off (a trade-in tag tied to a generic car's mirror)
    cx, cy, CL = x - 1050, y + 610, 640
    add(CarTop(CL, ti, [(ti, cx, cy, 0.0)], sfx=False))
    add(SmallTag(x - 560, y + 418, 810, 345, t_paid - 0.2, [(F.S3A_TAG[0], 66, "condb", MUTE, t_paid - 0.05),
                                                          (F.S3A_TAG[1], 80, "condx", INK, t_sold - 0.02),
                                                          (F.S3A_TAG[2], 80, "condx", INK, t_wo - 0.02)],
                 rot=1.2, string_to=(cx + CL * 0.155 + 14, cy - CL * 0.44 * 0.55)))
    hold(L(38) + 0.45, E(38) + 0.05, x, y, light=(x + 500, y - 250))
    hold(L(39) + 0.05, E(39) + 0.05, x + 4, y + 2, light=(x + 800, y + 250))
    hold(L(40) + 0.05, E(40) + 0.05, x + 8, y + 4, light=(x + 700, y - 300))
    hold(L(41) + 0.05, E(41) + 0.15, x + 10, y + 5, light=(x - 600, y + 500))

    # ======================================================================== 3B · KBB · VALUE LEFT (lines 42-43)
    x, y = ctx.st(3, 1)
    ti = L(42) - 0.7
    X0, PP = x - 1200, 20.0                                  # percent of the new price: 0-100% over 2,000 px
    add(Stencil(F.S3B_HEAD, x - 1830, y - 690, 120, ti, sfx=False))
    pct_axis(X0, y + 600, ti)
    lt = (None, W(42, "eighty-four"), W(43, "Seventy-two"), W(43, "sixty-one"), W(43, "three") + 0.42, W(43, "forty-five"))
    for i, ((lab, v), tl) in enumerate(zip(F.S3B_ROWS, lt)):
        ry = y - 540 + i * 170
        add(MaskLabel(lab, X0 - 60, ry + 25, 66, ti, align="right"))
        if tl is None:
            add(Tape(X0, ry, 110, PP, [dict(v0=0.0, v1=100.0, rgb=PRICE)], ti, unroll=[(ti, 100.0)], seg=None, roll=False))
            land(X0 + v * PP - 28, ry + 34, 96, f"{v}%", ti, rgb=PAPER, align="right")
        else:
            add(Tape(X0, ry, 110, PP, [dict(v0=0.0, v1=100.0, rgb=DEP, style="ghost")], ti, unroll=[(ti, 100.0)], seg=None, roll=False))
            add(Tape(X0, ry, 110, PP, [dict(v0=0.0, v1=float(v), rgb=PRICE)], ti, unroll=[(tl - 0.75, 0.0), (tl - 0.03, float(v))],
                     seg=None))
            land(X0 + v * PP - 28, ry + 34, 96, f"{v}%", tl + 0.02, rgb=PAPER, align="right")
    txt(F.S3B_NOTE, X0, y + 470, 66, ti)
    receipt(x + 1000, y - 600, F.S3B_SRC_LINES, ti, w=760, size=70, rot=0.6)
    hold(L(42) + 0.30, E(42) + 0.05, x, y, light=(x - 300, y - 400))
    hold(L(43) + 0.05, E(43) + 0.15, x + 4, y + 2, light=(x - 300, y + 50))

    # ======================================================================== 3C · A SECOND MEASURE (line 44): iSeeCars
    x, y = ctx.st(3, 2)
    ti = L(44) - 0.7
    X0 = x - 1200
    t41, t_dif, t_ask = W(44, "forty-one"), W(44, "differ"), W(44, "asking")
    add(Stencil(F.S3C_HEAD, x - 1830, y - 690, 120, ti, sfx=False))
    pct_axis(X0, y + 230, ti)
    r1, r2 = y - 420, y - 150
    add(MaskLabel(F.S3C_ROWS[0], X0 - 60, r1 + 25, 66, ti, align="right"))
    add(MaskLabel(F.S3C_ROWS[1], X0 - 60, r2 + 25, 66, ti, align="right"))
    add(Tape(X0, r1, 110, PP, [dict(v0=0.0, v1=100.0, rgb=PRICE)], ti, unroll=[(ti, 100.0)], seg=None, roll=False))
    land(X0 + 100 * PP - 28, r1 + 34, 96, "100%", ti, rgb=PAPER, align="right")
    add(Tape(X0, r2, 110, PP, [dict(v0=0.0, v1=F.S3C_LEFT, rgb=PRICE), dict(v0=F.S3C_LEFT, v1=100.0, rgb=PRICE, t_lift=t41 - 0.45)],
             ti, unroll=[(ti, 100.0)], seg=None, roll=False))
    land(X0 + (F.S3C_LEFT + 100) / 2 * PP, r2 + 36, 100, F.S3C_LOST, t41 + 0.02, rgb=ACC_DK, align="center")   # hidden until its word
    xk = X0 + 45 * PP
    add(Rule((xk, r1 - 85), (xk, r2 + 85), t_dif - 0.1, dur=0.35, width=9, rgb=ACC, dash=(24, 16)))
    txt(F.S3C_KBB, xk + 24, y + 20, 66, t_dif + 0.1, rgb=ACC_DK)
    txt(F.S3C_NOTE[0], X0, y + 380, 66, ti)
    txt(F.S3C_NOTE[1], X0, y + 460, 66, ti)
    receipt(x + 1000, y - 600, F.S3C_SRC_LINES, ti, w=760, size=70, rot=-0.6)
    add(CarTop(700, ti, [(ti, x + 1250, y + 560, 0.0)], rgb=(120, 112, 98), sfx=False))
    add(SmallTag(x + 180, y + 530, 660, 175, t_ask - 0.18, [(F.S3C_TAG, 72, "condx", INK, t_ask - 0.02)], rot=-1.0,
                 string_to=(x + 1250 - 700 * 0.47, y + 560 + 30)))
    hold(L(44) + 0.35, E(44) + 0.15, x, y, light=(x - 100, y - 200))

    # ======================================================================== 3D · BY MODEL (line 45): no model names
    x, y = ctx.st(3, 3)
    ti = L(45) - 0.7
    X0, PP = x - 1250, 40.0                                  # % lost in 5 years: 0-70% over 2,800 px (its own axis)
    t9, t63 = W(45, "nine"), W(45, "sixty-three")
    add(Stencil(F.S3D_HEAD, x - 1830, y - 690, 120, ti, sfx=False))
    pct_axis(X0, y + 300, ti, vmax=70, pp=PP)
    for i, ((lab, v), fig, tl) in enumerate(zip(F.S3D_ROWS, F.S3D_FIG, (t9, None, t63))):
        ry = y - 380 + i * 250
        add(MaskLabel(lab, X0 - 60, ry + 25, 66, ti, align="right"))
        if tl is None:
            add(Tape(X0, ry, 130, PP, [dict(v0=0.0, v1=float(v), rgb=DEP)], ti, unroll=[(ti, float(v))], seg=None, roll=False))
            land(X0 + v * PP + 50, ry + 46, 130, fig, ti)
        else:
            add(Tape(X0, ry, 130, PP, [dict(v0=0.0, v1=float(v), rgb=DEP)], ti, unroll=[(tl - 0.7, 0.0), (tl - 0.03, float(v))], seg=None))
            land(X0 + v * PP + 50, ry + 46, 130, fig, tl + 0.02, q_from=ti, rgb=ACC_DK)
    xl, xh = X0 + F.ISEECARS["lowest"] * PP, X0 + F.ISEECARS["highest"] * PP
    add(Bracket(xl, xh, y - 530, t63 + 0.05, tick=30, width=11, rgb=ACC))
    land(x + 180, y - 585, 80, F.S3D_RANGE, t63 + 0.2, rgb=ACC_DK, font="condx")
    txt(F.S3D_NOTE, X0, y + 450, 66, ti)
    receipt(x + 1240, y + 385, F.S3C_SRC_LINES[:3], ti, w=590, size=70, rot=0.5)
    hold(L(45) + 0.30, E(45) + 0.15, x, y, light=(x - 200, y - 150))

    # ======================================================================== 3E · DIFFERENT MEASURES (line 46): the revealing move
    x, y = ctx.st(3, 4)
    ti = L(46) - 0.7
    X0, PE = x - 1400, 40.0                                  # % of the new price lost in 5 years: 0-70% over 2,800 px
    t_rng = W(46, "range")
    t_back = L(46) + 0.62                                    # the pull-back (stage-2 review: the whole view holds 2+ s)
    t_wide = t_back + 0.83                                   # whole and still from here (227.85) to the move to 3F (230.0)
    t_leave = L(47) - 0.15
    add(Stencil(F.S3E_HEAD, x - 1830, y - 690, 120, t_back + 0.1))
    pct_axis(X0, y + 260, ti, vmax=70, pp=PE)
    tops = {"ISEECARS": y - 100, "KBB": y - 330, "AAA": y - 560}
    for (who, v, fig, subs) in F.S3E_MARKS:
        xm = X0 + v * PE
        add(Marker(xm, y + 205, tops[who], ti, rgb=ACC if who != "AAA" else ACC_DK, w=34))
        if who == "AAA":                                      # to the right of its marker (KBB's is 46 px to its left)
            add(kit.Txt(fig, xm + 52, tops[who] + 50, 120, ti, rgb=INK, font="fig", align="left", track=0.03))
            for j, s in enumerate(subs):
                txt(s, xm + 54, tops[who] + 125 + 75 * j, 66, ti)
        else:
            add(kit.Txt(fig, xm - 40, tops[who] + 50, 120, ti, rgb=INK, font="fig", align="right", track=0.03))
            for j, s in enumerate(subs):
                txt(s, xm - 40, tops[who] + 125 + 75 * j, 66, ti, align="right")
    add(Tape(X0, y + 165, 50, PE, [dict(v0=F.ISEECARS["lowest"], v1=F.ISEECARS["highest"], rgb=DEP, style="hatch")], ti,
             unroll=[(ti, F.ISEECARS["lowest"]), (t_rng - 0.2, F.ISEECARS["lowest"]), (t_rng + 0.7, F.ISEECARS["highest"])], seg=None,
             roll=False))
    txt(F.S3E_MODELS, X0 + F.ISEECARS["highest"] * PE + 40, y + 190, 66, t_rng + 0.6, rgb=INK)
    txt(F.S3E_AXIS, X0, y + 400, 66, t_back + 0.1)
    add(MaskLabel(F.S3E_STRIP, X0 + 10, y + 540, 70, t_rng - 0.15, lit_t=t_rng + 0.2, rot=-0.4))
    ctx.frame(L(46) + 0.35, x + 650, y - 200, zoom=1.30, strength=0.14, light=(x + 700, y - 250))
    ctx.frame(t_back, x + 656, y - 198, zoom=1.31, strength=0.14, light=(x + 700, y - 250))
    ctx.frame(t_wide, x, y, zoom=Z, strength=0.16, light=(x, y + 50))
    ctx.frame(t_leave, x + 6, y + 3, zoom=Z + 0.004, strength=0.16, light=(x, y + 100))

    # ======================================================================== 3F · PER MONTH (line 47): the hand-off to IV
    x, y = ctx.st(3, 5)
    ti = L(47) - 0.8
    X0 = x - 1350
    add(Stencil(F.A_HEAD, x - 1830, y - 690, 120, ti, sfx=False))
    add(MaskLabel(F.UNIT, x - 1150, y - 700, 70, ti, rot=-0.6))
    tmf = add(TapeMeasure(X0, y + 20, 2.0, F.S3F_AXIS_MAX, ti, ext=[(ti, float(F.S3F_AXIS_MAX))], major=200, minor=100,
                          label=F.A_TICK, h=110, size=66, sfx=False))
    add(MaskLabel(F.A_PAY_LABEL, X0, y - 405, 70, ti))
    add(Tape(X0, y - 280, 160, 2.0, [dict(v0=0.0, v1=float(F.A_PAY), rgb=PAY_TAPE)], ti, unroll=[(ti, float(F.A_PAY))], roll=False))
    land(tmf.x_at(F.A_PAY) + 64, y - 220, 160, F.A_PAY_FIG, ti)
    txt(F.S3F_PAY_SRC, X0, y - 110, 66, ti)
    lB = F.LOOPS[1]
    add(WorkTag(x + 680, y - 600, 1100, 820, ti, lB[0], [(lB[1], 104, "condx", INK), (lB[2], 104, "condx", INK), (lB[3], 74, "hand", MUTE)],
                L(47) - 0.3, rot=0.8))
    add(CarTop(900, ti, [(ti, x - 900, y + 520, 0.0)], sfx=False))
    add(MaskLabel(F.S3F_NEXT, x + 40, y + 640, 76, L(47) - 0.3))
    add(Arrow((x + 1320, y + 612), (x + 1820, y + 612), L(47) - 0.2, dur=0.5, width=16, head=64, rgb=ACC))
    ctx.frame(L(47) + 0.35, x, y, zoom=Z, strength=0.16, light=(x + 300, y - 100))
    ctx.frame(E(47) - 0.15, x + 6, y + 3, zoom=Z + 0.003, strength=0.16, light=(x + 300, y - 100))
    add(Veil(ctx.board, x - 2000, y - 900, x + 2000, y + 800, E(47) + 0.1, strength=0.30))
