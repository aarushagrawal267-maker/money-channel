"""Chapter V · THE BUDGET · USED OR NEW (lines 62-71; row 5, running RIGHT; stations 5A..5F at x = 0 ... 27,000, y = 12,000).
Answers OPEN QUESTION C (1B's tag C: USED: REALLY CHEAPER?) in 5E, as line 70 says "it's gone".

5A (62-63) EVERY $100 SPENT · 2025 (BLS, 2025, released 29 Oct 2026; households = consumer units): a 10 x 10 grid of floor-tape
           tiles, 1 tile = 1% of spending, painted in by category in reading order (split tiles true to the share): transportation
           (orange) on "transportation" and 16.5% on "sixteen"; housing 33.9, food 13.0, personal insurance + pensions 12.4,
           healthcare 7.9 and ALL OTHER 16.3 (COMPUTED) after "spending"; $13,492 A YEAR on "thirteen", ≈ $1,124 A MONTH ($13,492
           ÷ 12 · COMPUTED) on "one"; #2 AFTER HOUSING on "second", the housing tiles ringed on "housing"; the BLS receipt.
5B (64)    WHAT THE AVERAGE COVERS (explained BEFORE compared): BLS's $13,492 household transportation tape on a yearly tape
           measure, in BLS's four parts as published (vehicle purchases $5,023 · gasoline + other fuels $2,503 · other vehicle
           expenses $4,765 · public + other transportation $1,199; BLS rounding); ALL HOUSEHOLDS (CONSUMER UNITS) · NEW AND OLD
           VEHICLES on "every"; a newer car rolls in on "new", an older one on "old"; 1.9 VEHICLES PER HOUSEHOLD on "one"; 89% HAVE AT
           LEAST ONE; MANY BOUGHT NO VEHICLE THAT YEAR.
5C (65)    ONE CAR · ONE HOUSEHOLD: on one yearly axis, AAA 2026 · NEW CAR $12,863 (orange, the hook's colour; NEW CAR · 5 YEARS ·
           75,000 MILES; full cost per year) unrolls and lands on "Triple", beside BLS 2025 · HOUSEHOLD $13,492 (all its vehicles,
           fuel, insurance, fares; cash spent per year); ≈ 95% ($12,863 ÷ $13,492 · COMPUTED) on "about"; TWO DIFFERENT MEASURES ·
           NOT A SUM (1A's words) on "average"; the AAA and BLS receipts. The point is the size: never one sum.
5D (66-67) USED OR NEW · ILLUSTRATION: two generic cars (NEW · AAA 2026 · AVERAGE MSRP $39,376; 3 YEARS OLD · SAME CAR TYPE, its
           tag on "three") and EVERY assumption on its own thermal receipt: the used price (61% of new left, KBB × $39,376 AAA MSRP =
           $24,019 · COMPUTED), value years 6-8 (KBB's year-5 pace continued · ASSUMED), the used loan (11.16% · Experian Q3 2026 · 5
           years · 15% down), insurance, fuel, license + taxes the same (ASSUMED), repairs AAA's new-car figure × 1, 1.5, 2 (ASSUMED),
           both 5 years, 75,000 miles; a receipt spike with the bills still on it.
5E (68-71) 5-YEAR TOTALS (1 TAPE SEGMENT = $5,000 · OVER 5 YEARS; a steel rule $0-$70,000): two stacked tapes from $0 in II's six
           colours and F.PART_ORDER (depreciation charcoal, named since III), each beside its car: NEW $64,315 on "sixty-four"
           ($22,110 depreciation, $5,920 interest written on their blocks); 3 YEARS OLD $55,401 on "fifty-five" ($12,798, $6,316);
           DEPRECIATION −$9,312 on "nine" (both blocks boxed), INTEREST +$396 · COMPUTED on "three" (2nd); GAP $8,914 · COMPUTED;
           line 70: the used car's repair block GROWS to × 1.5 from "fifty" ($59,800; GAP $4,515 ≈ HALF on "halves") and to × 2 from
           "double" ($64,199; LEVEL ($116) on "gone"): the tapes end level. ANSWER C: a new small tag (C · USED: REALLY CHEAPER? ·
           CHEAPER HERE, BY LESS THAN IT LOOKS · IT DEPENDS ON REPAIRS · ILLUSTRATION) with an orange tick, held into line 71.
5F (71)    THE THREE QUESTIONS: 1B's three tags, each answered and ticked (A in III, B in IV, C in V); NEXT: VI · WHAT YOU CAN TAKE
           and the arrow out RIGHT; Veil at E(71) + 0.1.
Facts from ctx.F only (the STAGE-3 BLOCK); every figure lands at once on its word ("?" before), never rolls. Pictures move.
"""
import kit

from items import (ACC, ACC_DK, INK, MUTE, PAPER, PART_RGB, Arrow, CarTop, GlowBox, MaskLabel, Receipt, Rule, SmallTag, Spike,
                   StackTape, SteelRule, Stencil, Tape, TapeMeasure, TickMark, TileGrid, Veil, WorkTag)

PRICE = (74, 98, 132)                 # slate: vehicle purchases (as the car's price in chapter I)
HOUSE = (100, 108, 122)
BLS_GREY = (128, 134, 144)            # a household's transportation (BLS), never one of AAA's six colours
CAT_RGB = [HOUSE, ACC, (160, 146, 116), (132, 150, 164), (186, 178, 160), (222, 218, 208)]
BLS_PART_RGB = [PRICE, PART_RGB["Fuel"], (140, 140, 146), (176, 150, 104)]
OLD_CAR = (150, 136, 112)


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
        """a fact that lands at once on its word ("?" for each digit from q_from)"""
        return add(ctx.Land(x, y, size, 1.0, t, fmt=lambda v, s=text: s, align=align, rgb=rgb, font=font,
                            spin_from=q_from, spin_rgb=k.pop("spin_rgb", (128, 124, 118)), **k))

    def receipt(x, y, lines, t, w=700, size=70, lit=None, rot=0.0):
        rows = [(s, size, INK, (lit[i] if lit else None)) for i, s in enumerate(lines)]
        return add(Receipt(x, y, w, t, rows, rot=rot, pad=36, gap=1.28))

    def tw(s, size, font):
        return kit.text_width(res, s, size, font, 0.03)

    def swatch(x0, yc, rgb, t, w=90, h=56):
        add(Tape(x0, yc, h, float(w), [dict(v0=0.0, v1=1.0, rgb=rgb)], t, unroll=[(t, 1.0)], seg=None, roll=False))

    # ======================================================================== 5A · EVERY $100 SPENT (lines 62-63)
    x, y = ctx.st(5, 0)
    ti = L(62) - 0.8
    t_tr, t16, t_sp = W(62, "transportation"), W(62, "sixteen"), W(62, "spending")
    t13, t1124, t_2nd, t_hou = W(63, "thirteen"), W(63, "one"), W(63, "second"), W(63, "housing")
    add(Stencil(F.S5A_HEAD, x - 1830, y - 690, 120, ti, sfx=False))
    paint_t = [t_sp - 0.05, t_tr - 0.05, t_sp + 0.20, t_sp + 0.40, t_sp + 0.60, t_sp + 0.80]
    parts = [dict(n=v, rgb=rgb, t=pt, dur=(0.8 if i == 1 else 0.5), hi_t=(t_hou - 0.05 if i == 0 else None))
             for i, ((_n, v), rgb, pt) in enumerate(zip(F.S5A_CATS, CAT_RGB, paint_t))]
    add(TileGrid(x - 1760, y - 560, 104, 12, ti, parts))
    txt(F.S5A_GRID, x - 1760, y + 680, 64, ti)
    # the key: each category with its BLS share (transportation the hero row), lit as it is painted
    KX, KF = x - 520, x + 960
    ky = y - 560
    for i, ((name, v), fig, rgb, pt) in enumerate(zip(F.S5A_CATS, F.S5A_CAT_FIG, CAT_RGB, paint_t)):
        hero = i == 1
        step = 125 if hero else 80
        if hero:
            ky += 40
        swatch(KX, ky - (30 if hero else 22), rgb, ti, h=(70 if hero else 56))
        txt(name, KX + 130, ky, 76 if hero else 64, ti, rgb=ACC_DK if hero else INK, font="condx" if hero else "condb")
        if hero:
            land(KF, ky + 8, 120, fig, t16 + 0.02, q_from=ti, rgb=ACC_DK, align="right")
        else:
            land(KF, ky, 66, fig, pt + 0.3, q_from=ti, rgb=INK, align="right", font="condx")
        ky += step
    # the dollars and the rank
    land(x - 470, y + 110, 170, F.S5A_YEAR, t13 + 0.02, q_from=ti)
    txt(F.S5A_YEAR_SUB, x - 470 + tw(F.S5A_YEAR, 170, "fig") + 50, y + 105, 66, t13 + 0.2, rgb=INK)
    land(x - 470, y + 280, 96, F.S5A_MONTH, t1124 + 0.02, q_from=ti, font="condx")
    txt(F.S5A_MONTH_SUB, x - 470, y + 365, 64, t1124 + 0.2)
    txt(F.S5A_RANK, x - 470, y + 530, 100, t_2nd + 0.02, rgb=ACC_DK, font="condx")
    receipt(x + 960, y + 30, F.S5A_SRC_LINES2, ti, w=880, size=68, rot=0.5)
    hold(L(62) + 0.45, E(62) + 0.05, x, y, light=(x - 900, y - 100))
    hold(L(63) + 0.05, E(63) + 0.15, x + 4, y + 2, light=(x - 300, y + 200))

    # ======================================================================== 5B · WHAT THE AVERAGE COVERS (line 64)
    x, y = ctx.st(5, 1)
    ti = L(64) - 0.7
    X0, YP = x - 1400, 0.12                                  # BLS's yearly household transportation: $0-$14,000 over 1,680 px
    t_every, t_new, t_old, t_19 = W(64, "every"), W(64, "new"), W(64, "old"), W(64, "one")
    add(Stencil(F.S5B_HEAD, x - 1830, y - 690, 120, ti, sfx=False))
    add(MaskLabel(F.S5B_TOTAL_SUB, X0, y - 480, 66, ti))
    parts, v0 = [], 0.0
    for (_n, v), rgb in zip(F.S5B_PARTS, BLS_PART_RGB):
        parts.append(dict(v0=v0, v1=v0 + v, rgb=rgb))
        v0 += v
    add(Tape(X0, y - 350, 150, YP, parts, ti, unroll=[(ti, v0)], seg=F.S2_SEG, roll=False))
    tmb = add(TapeMeasure(X0, y - 140, YP, F.S5B_AXIS_MAX, ti, ext=[(ti, float(F.S5B_AXIS_MAX))], major=2000, minor=1000,
                          label=F.K_TICK, h=100, size=66, sfx=False))
    land(tmb.x_at(F.ce["transport"]) + 50, y - 298, 150, F.S5B_TOTAL, ti)
    for i, ((name, v), fig, rgb) in enumerate(zip(F.S5B_PARTS, F.S5B_PART_FIG, BLS_PART_RGB)):
        ry = y + 20 + i * 95 + (75 if i == 3 else 0)
        swatch(X0, ry - 22, rgb, ti)
        txt(name, X0 + 130, ry, 64, ti, rgb=INK)
        txt(fig, X0 + 130 + tw(name, 64, "condb") + 40, ry, 66, ti, rgb=INK, font="condx")
        if i == 2:
            txt(F.S5B_OTHER_SUB, X0 + 130, ry + 80, 64, ti)
    txt(F.S5B_ROUND, X0, y + 475, 64, ti)
    txt(F.S5B_ALL, X0, y + 570, 64, t_every - 0.05, rgb=INK)
    receipt(x + 950, y - 640, F.S5A_SRC_LINES, ti, w=880, size=68, rot=-0.5)
    add(CarTop(500, t_new - 0.5, [(t_new - 0.5, x + 3100, y - 40, 180.0), (t_new + 0.5, x + 1400, y - 40, 180.0)]))
    add(CarTop(500, t_old - 0.5, [(t_old - 0.5, x + 3100, y + 270, 180.0), (t_old + 0.5, x + 1400, y + 270, 180.0)], rgb=OLD_CAR))
    add(MaskLabel("NEW", x + 1010, y - 25, 66, t_new + 0.1, align="right"))
    add(MaskLabel("OLD", x + 1010, y + 285, 66, t_old + 0.1, align="right"))
    land(x + 960, y + 540, 110, F.S5B_VEH[: F.S5B_VEH.index(" PER")], t_19 + 0.02, q_from=ti, font="condx")
    txt(F.S5B_VEH[F.S5B_VEH.index("PER"):], x + 960, y + 620, 64, t_19 + 0.2, rgb=INK)
    txt(F.S5B_HAVE, x + 960, y + 695, 64, t_19 + 0.4)
    hold(L(64) + 0.40, E(64) + 0.15, x, y, light=(x + 300, y))

    # ======================================================================== 5C · ONE CAR · ONE HOUSEHOLD (line 65): compared
    x, y = ctx.st(5, 2)
    ti = L(65) - 0.7
    X0, YP = x - 1400, 0.18                                  # one yearly axis: $0-$14,000 over 2,520 px
    t_aaa, t_about, t_avg = W(65, "Triple"), W(65, "about"), W(65, "average")
    add(Stencil(F.S5C_HEAD, x - 1830, y - 690, 120, ti, sfx=False))
    add(MaskLabel(F.S2_UNIT, x - 380, y - 700, 66, ti, rot=-0.5))
    tmc = add(TapeMeasure(X0, y + 260, YP, F.S5C_AXIS_MAX, ti, ext=[(ti, float(F.S5C_AXIS_MAX))], major=2000, minor=1000,
                          label=F.K_TICK, h=100, size=66, sfx=False))
    (la, va, aa, ba), (lb, vb, ab, bb) = F.S5C_ROWS
    add(MaskLabel(la, X0, y - 600, 66, ti, rgb=ACC_DK))
    add(Tape(X0, y - 440, 140, YP, [dict(v0=0.0, v1=float(va), rgb=ACC)], ti, unroll=[(t_aaa - 0.9, 0.0), (t_aaa - 0.03, float(va))],
             seg=F.S2_SEG))
    land(tmc.x_at(va) + 50, y - 388, 150, F.S5C_FIG[0], t_aaa + 0.02, q_from=ti, rgb=ACC_DK)
    add(MaskLabel(aa, X0 + 10, y - 285, 64, ti, rot=0.3))
    txt(ba, x + 100, y - 285, 64, ti)
    add(MaskLabel(lb, X0, y - 185, 66, ti))
    add(Tape(X0, y - 70, 140, YP, [dict(v0=0.0, v1=float(vb), rgb=BLS_GREY)], ti, unroll=[(ti, float(vb))], seg=F.S2_SEG, roll=False))
    land(tmc.x_at(vb) + 50, y - 18, 150, F.S5C_FIG[1], ti)
    txt(ab + " · " + bb, X0, y + 85, 64, ti)
    xa = tmc.x_at(va)
    add(Rule((xa, y - 440 + 74), (xa, y - 70 + 74), t_about - 0.3, dur=0.3, width=9, rgb=ACC, dash=(24, 16)))
    land(X0, y + 530, 130, F.S5C_RATIO, t_about + 0.02, rgb=ACC_DK)
    txt(F.S5C_RATIO_SUB, X0 + 360, y + 515, 64, t_about + 0.2, rgb=INK)
    add(Stencil(F.S5C_DIFF, x - 1790, y + 690, 86, t_avg - 0.1, rgb=ACC))
    receipt(x + 700, y + 380, F.S5C_AAA_LINES, ti, w=560, size=68, rot=0.6)
    receipt(x + 1275, y + 380, F.S5C_BLS_LINES, ti, w=575, size=68, rot=-0.6)
    hold(L(65) + 0.35, E(65) + 0.15, x, y, light=(x - 200, y - 200))

    # ======================================================================== 5D · USED OR NEW · ILLUSTRATION (lines 66-67)
    x, y = ctx.st(5, 3)
    ti = L(66) - 0.7
    t_ass, t3, t5 = W(66, "assumption"), W(67, "three"), W(67, "five")
    t_back = W(66, "illustration") - 0.10                    # the pull-back (the chapter's revealing move)
    add(Stencil(F.S5D_HEAD, x - 1830, y - 690, 120, t_back + 0.2))
    cl = 640
    cn, cu = (x - 1500, y - 380), (x - 1500, y + 150)
    add(CarTop(cl, ti, [(ti, *cn, 0.0)], sfx=False))
    add(CarTop(cl, ti, [(ti, *cu, 0.0)], rgb=OLD_CAR, sfx=False))
    mir = lambda c: (c[0] + cl * 0.155 + 14, c[1] - cl * 0.44 * 0.55)   # the left mirror (seen from above)
    add(SmallTag(x - 1090, y - 560, 910, 230, ti, [(F.S5D_TAG_NEW[0], 76, "condx", INK, None), (F.S5D_TAG_NEW[1], 64, "condb", MUTE, None)],
                 rot=-0.8, string_to=mir(cn)))
    add(SmallTag(x - 1090, y - 30, 910, 230, t3 - 0.2, [(F.S5D_TAG_USED[0], 76, "condx", ACC_DK, t3 - 0.02),
                                                      (F.S5D_TAG_USED[1], 64, "condb", MUTE, t3 + 0.2)], rot=0.8, string_to=mir(cu)))
    # a receipt spike, its bills still on it (the assumptions were taken off it and laid out)
    sx, sy = x - 1380, y + 560
    for (dx, dy, r) in ((-20, 30, -7.0), (25, 10, 5.0)):
        add(Receipt(sx - 200 + dx, sy - 60 + dy, 400, ti, [("", 60, INK, None)] * 2, rot=r, pad=30, gap=1.28, sfx=False))
    add(Spike(sx, sy - 10, ti, base=False))
    # every assumption on its own receipt (two columns of three)
    cols = (x - 60, x + 900)
    rows = (y - 630, y - 140, y + 290)
    order = (0, 1, 2, 3, 4, 5)
    for k, idx in enumerate(order):
        rx, ry = cols[k // 3], rows[k % 3]
        lines = F.S5D_RECEIPTS[idx]
        t_r = t_back + 0.25 + 0.12 * k                        # laid down as the camera pulls back ("every assumption")
        receipt(rx, ry, lines, t_r, w=900, size=68, rot=(-0.6, 0.5, -0.4, 0.6, -0.5, 0.4)[k])
    add(GlowBox(cols[0] - 14, rows[0] - 14, cols[0] + 914, rows[0] + 36 * 2 + 4 * 87 + 44, t3 - 0.05, width=10))
    add(GlowBox(cols[1] - 14, rows[2] - 14, cols[1] + 914, rows[2] + 36 * 2 + 3 * 87 + 44, t5 - 0.05, width=10))
    ctx.frame(L(66) + 0.40, x - 1010, y - 130, zoom=1.68, strength=0.14, light=(x - 1000, y - 200))
    ctx.frame(t_back, x - 1004, y - 128, zoom=1.69, strength=0.14, light=(x - 1000, y - 200))
    ctx.frame(t_back + 0.75, x, y, zoom=Z, strength=0.16, light=(x + 700, y - 100))
    ctx.frame(E(66) + 0.05, x + 4, y + 2, zoom=Z + 0.003, strength=0.16, light=(x + 700, y - 100))
    hold(L(67) + 0.05, E(67) + 0.15, x + 6, y + 3, light=(x - 300, y + 100))

    # ======================================================================== 5E · 5-YEAR TOTALS (lines 68-71): answer C
    x, y = ctx.st(5, 4)
    ti = L(68) - 0.7
    X0, P5 = x - 1300, 0.04                                  # over 5 years: $0-$70,000 over 2,800 px (a steel rule, said on screen)
    t64, t55 = W(68, "sixty-four"), W(69, "fifty-five")
    t_dep, t_int = W(69, "nine"), W(69, "three", nth=1)
    t_50, t_half, t_dbl, t_gone = W(70, "fifty"), W(70, "halves"), W(70, "double"), W(70, "gone")
    add(Stencil(F.S5E_HEAD, x - 1830, y - 690, 120, ti, sfx=False))
    add(MaskLabel(F.S5E_UNIT, x - 880, y - 700, 66, ti, rot=-0.4))
    rul = add(SteelRule(X0, y + 20, P5, F.S5E_AXIS_MAX, ti, major=10_000, minor=5_000, label=F.K_TICK, h=90, size=64, sfx=False,
                        tail=230))
    YN, YU, TH = y - 470, y - 150, 120
    add(CarTop(420, ti, [(ti, x - 1610, YN, 0.0)], sfx=False))
    add(CarTop(420, ti, [(ti, x - 1610, YU, 0.0)], rgb=OLD_CAR, sfx=False))
    add(MaskLabel(F.S5E_NEW_LABEL, x - 1830, YN - 110, 66, ti))
    add(MaskLabel(F.S5E_USED_LABEL, x - 1830, YU - 135, 66, ti, rgb=ACC_DK))
    # the new car's stack (AAA's parts x 5) and the used car's (its repair block grows in line 70)
    new_parts = [dict(rgb=PART_RGB[k], keys=[(ti, F.S5E_NEW[k])]) for k in F.PART_ORDER]
    used_parts = []
    for k in F.PART_ORDER:
        if k == "Maintenance, repair, tires":
            m1, m15, m2 = (F.S5E_USED[m][k] for m in F.S5E_MULTS)
            keys = [(ti, m1), (t_50 - 0.05, m1), (t_50 + 0.55, m15), (t_dbl - 0.05, m15), (t_dbl + 0.5, m2)]
        else:
            keys = [(ti, F.S5E_USED[1.0][k])]
        used_parts.append(dict(rgb=PART_RGB[k], keys=keys))
    snew = add(StackTape(X0, YN, TH, P5, new_parts, ti, unroll=[(t64 - 0.95, 0.0), (t64 - 0.03, sum(F.S5E_NEW.values()))], seg=F.S5E_SEG))
    sused = add(StackTape(X0, YU, TH, P5, used_parts, ti, unroll=[(t55 - 0.95, 0.0), (t55 - 0.03, 1e6)], seg=F.S5E_SEG))
    iD, iI = F.PART_ORDER.index("Depreciation"), F.PART_ORDER.index("Finance charges")
    # totals after the tape ends; the used total re-lands after each growth (hidden while the tape moves)
    land(rul.x_at(F.AAA_5Y) + 50, YN + 46, 130, F.S5E_NEW_FIG, t64 + 0.02, q_from=ti)
    used_t = {1.0: (t55 + 0.02, t_50 - 0.6), 1.5: (t_50 + 0.6, t_dbl - 0.6), 2.0: (t_dbl + 0.55, None)}
    for m in F.S5E_MULTS:
        tin, tout = used_t[m]
        land(rul.x_at(F.USED_5Y[m]) + 50, YU + 46, 130, F.S5E_USED_FIG[m], tin, q_from=(ti if m == 1.0 else None), t_out=tout)
    # the figures written on the depreciation and interest blocks (the used car's move with its growing repair block)
    for i_, fig, t_in in ((iD, F.S5E_DEP_FIG[0], t64 + 0.1), (iI, F.S5E_INT_FIG[0], t64 + 0.1)):
        a_, b_ = snew.part_x(i_, t64 + 1)
        land((a_ + b_) / 2, YN + 27, 76, fig, t_in, rgb=PAPER, align="center")
    for m in F.S5E_MULTS:
        tin, tout = used_t[m]
        tt = tin + 0.01
        for i_, fig in ((iD, F.S5E_DEP_FIG[1]), (iI, F.S5E_INT_FIG[1])):
            a_, b_ = sused.part_x(i_, tt + 0.6)
            land((a_ + b_) / 2, YU + 27, 76, fig, tin + 0.08, rgb=PAPER, align="center", t_out=tout)
    # line 69: depreciation (both blocks boxed) and interest (both boxed)
    for st_, yy in ((snew, YN), (sused, YU)):
        a_, b_ = st_.part_x(iD, t55 + 0.5)
        add(GlowBox(a_, yy - TH / 2, b_, yy + TH / 2, t_dep - 0.05, width=10, t_out=t_50 - 0.6, sfx=(st_ is snew)))
        a_, b_ = st_.part_x(iI, t55 + 0.5)
        add(GlowBox(a_, yy - TH / 2, b_, yy + TH / 2, t_int - 0.05, width=10, t_out=t_50 - 0.6, sfx=(st_ is snew)))
    # the gap: a bracket between the tape ends (re-drawn after each growth) and its figure in the notes
    xn = rul.x_at(F.AAA_5Y)
    gap_t = {1.0: (t_int + 1.2, t_50 - 0.6), 1.5: (t_half - 0.05, t_dbl - 0.6), 2.0: (t_gone - 0.05, None)}
    for m in F.S5E_MULTS:
        tin, tout = gap_t[m]
        xu = rul.x_at(F.USED_5Y[m])
        add(Rule((xn, YN + TH / 2 + 6), (xn, YU - TH / 2 - 6), tin - 0.2, dur=0.2, width=8, rgb=ACC, dash=(22, 16), t_out=tout))
        if m < 2.0:
            add(Rule((xu, YU - TH / 2 - 40), (xn, YU - TH / 2 - 40), tin, dur=0.3, width=10, rgb=ACC, t_out=tout))
        land(x + 40, y + 560, 76, F.S5E_GAP[m], tin + 0.02, rgb=ACC_DK, font="condx", t_out=tout)
    iM = F.PART_ORDER.index("Maintenance, repair, tires")
    for m, tin, tout in ((1.5, t_50 + 0.02, t_dbl - 0.6), (2.0, t_dbl + 0.02, None)):
        a_, b_ = sused.part_x(iM, tin + 0.7)
        txt("REPAIRS " + F.S5E_REP[m], (a_ + b_) / 2, YU - TH / 2 - 32, 70, tin, rgb=ACC_DK, font="condx", align="center", t_out=tout)
    # the key (II's six colours, F.PART_ORDER) and the notes
    for i, (k, name) in enumerate(zip(F.PART_ORDER, F.S5E_KEY)):
        kx, kyy = X0 + (i % 3) * 1000, y + 190 + (i // 3) * 78
        swatch(kx, kyy - 22, PART_RGB[k], ti)
        txt(name, kx + 130, kyy, 64, ti, rgb=INK)
    land(x + 40, y + 390, 66, F.S5E_DEP_DIFF, t_dep + 0.02, rgb=ACC_DK, font="condx")
    land(x + 40 + tw(F.S5E_DEP_DIFF, 66, "condx") + 50, y + 390, 66, F.S5E_INT_DIFF, t_int + 0.02, rgb=ACC_DK, font="condx")
    txt(F.S5E_BOTH, x + 40, y + 470, 64, ti)
    txt(F.S5E_ASSUMED, x + 40, y + 650, 64, ti)
    # answer C: a new small tag with an orange tick (on "gone"), held into line 71
    t_c = t_gone + 0.05
    ty = y + 400
    add(SmallTag(x - 1830, ty, 1780, 330, ti, [(F.S5E_C[0], 66, "condb", MUTE, None), (F.S5E_C[1], 68, "condx", ACC_DK, t_c),
                                               (F.S5E_C[2], 64, "condb", INK, t_c)], letter="C", rot=-0.5))
    add(TickMark(x - 1830 + 360 + tw(F.S5E_C[0], 66, "condb") + 100, ty + 38 + 66 * 1.22 - 2, 90, t_c + 0.2))
    hold(L(68) + 0.40, E(68) + 0.05, x, y, light=(x - 200, y - 450))
    hold(L(69) + 0.05, E(69) + 0.05, x + 4, y + 2, light=(x + 300, y - 250))
    hold(L(70) + 0.05, L(71) + 1.10, x + 8, y + 4, light=(x + 400, y - 100))

    # ======================================================================== 5F · THE THREE QUESTIONS (line 71): the hand-off
    x, y = ctx.st(5, 5)
    ti = L(71) - 0.4
    for i, (letter, l1, l2, ans) in enumerate(F.LOOPS):
        tx = x - 1760 + i * 1230
        add(WorkTag(tx, y - 560, 1130, 860, ti, letter, [(l1, 104, "condx", INK), (l2, 104, "condx", INK), (ans, 74, "hand", MUTE)],
                    ti, rot=(-1.2, 0.6, -0.4)[i], sfx=False))
        add(TickMark(tx + 170 + tw(ans, 74, "hand") + 100, y - 560 + 330 + 104 * 1.28 * 2 + 74 * 1.28 - 8, 100, ti + 0.15 * i,
                     sfx=(i == 2)))
    add(MaskLabel(F.S5F_NEXT, x + 20, y + 640, 76, ti))
    add(Arrow((x + 1400, y + 612), (x + 1820, y + 612), ti + 0.3, dur=0.5, width=16, head=64, rgb=ACC))
    ctx.frame(L(71) + 1.58, x, y, zoom=Z, strength=0.16, light=(x, y - 100))
    ctx.frame(E(71) - 0.15, x + 6, y + 3, zoom=Z + 0.003, strength=0.16, light=(x, y - 100))
    add(Veil(ctx.board, x - 2000, y - 900, x + 2000, y + 800, E(71) + 0.1, strength=0.30))
