"""Chapter II · THE WHOLE BILL (lines 24-37; row 2, running LEFT; stations 2A..2F at x = 27,000 ... 0, y = 3,000).

THE UNIT OF CHAPTER II: the voice says YEARLY dollars, so II has its own axis: a second steel tape measure printed PER YEAR,
its floor tape jointed every $1,000 (1 TAPE SEGMENT = $1,000 A YEAR, said on screen). Monthly and yearly amounts never share an
axis; the one monthly figure in II (AAA's $1,071.92 a month, 1A's orange tape) is a note: "= $1,071.92 A MONTH x 12 · COMPUTED".

2A (24-27) PER YEAR: the yearly tape measure ($0-$3,000) is pulled out on line 24 and PER YEAR is sprayed on "year"; two rolls
           wait at $0 ($?,??? placeholders): INSURANCE (blue) lands at $2,098 on "two" with AAA's own profile (FULL COVERAGE ·
           DRIVER UNDER 65 · 6+ YEARS DRIVING / NO ACCIDENTS · SUBURB OR CITY); FUEL (yellow) lands at $2,598 on "two" (17.32¢ A
           MILE x 15,000 MILES · COMPUTED); a generic red fuel can (no brand) and two dated receipts side by side: AAA · 15 SEP 2026
           / PRICED AT $4.15/GAL ("four") and EIA · NOV 2026 / REGULAR $3.82/GAL ("three") - a second dated figure, never "AAA is
           wrong". The AAA receipt (YOUR DRIVING COSTS 2026 · 15 SEP 2026) top right.
2B (28-30) THREE MORE PARTS on the same yearly axis: MAINTENANCE + TIRES (green) $1,760 ("one"; 11.73¢ A MILE x 15,000 = $1,759.50
           ≈ $1,760 · COMPUTED; a stack of tires drops on "tires"), LOAN INTEREST (violet) $1,184 ("one"; 5-YEAR LOAN · 15% DOWN ·
           NATIONAL AVERAGE RATE), LICENSE + TAXES (teal) $802 ("eight"; TAXES + FEES AT PURCHASE · YEARLY LICENSE FEES; a BLANK
           plate-sized tag drops on "License"). The AAA receipt.
2C (31-32) THE WHOLE BILL · PER YEAR (the chapter's revealing move: the camera arrives pushed in on the bill, pulls back on
           "Altogether"): the five parts laid end to end in F.PART_ORDER on a $0-$13,000 yearly axis (II's colours and order, for the
           finale; the hook's orange tape lies over them and is PEELED OFF as the camera lands, re-laying the cost in six colours),
           then on "block" one more block is drawn on as a DASHED, UNNAMED outline ("?") - $4,422 on "four" - beside a
           receipt spike holding five bills (the AAA receipt on top) and an EMPTY spike (NO BILL, ringed on "no"). Line 32: AAA'S
           TOTAL $12,863 at the end of the tape on "twelve" with NEW CAR · 5 YEARS · 75,000 MILES, $35 / DAY ("thirty-five"),
           86¢ / MILE ("eighty-six") and = $1,071.92 A MONTH x 12 · COMPUTED (the tie to 1A); a colour key. No sum of the rounded
           parts is ever shown (they make $12,864; AAA's total is $12,863).
2D (33)    BY TYPE OF CAR · PER YEAR: eight rows true to scale on one axis from $0 ($0-$17,000): AAA's seven categories in grey vinyl
           tape, smallest first, and AAA's AVERAGE $12,863 in orange (the hook's colour) in its place; SMALL SEDAN $9,259 lands on
           "nine", the middle five follow as their tapes unroll, 1/2-TON PICKUP $16,449 on "sixteen" (AAA's own name; no shaming);
           NEW CAR · 5 YEARS · 75,000 MILES; the AAA receipt.
2E (34)    BY MILEAGE · PER YEAR: 10,000 / 15,000 / 20,000 MI/YR on the same axis as 2D: $10,992 ("ten"), $12,863 (AAA'S BASE, orange,
           with its assumptions), $14,799 ("fourteen"), each with AAA's cost a mile ($1.10 / 86¢ / 74¢); a generic car rolls along
           the bottom as the miles grow; the AAA receipt.
2F (35-37) MEDIUM SEDANS ONLY (AAA: NOT COMPARABLE WITH THE $12,863 AVERAGE; NEW CAR · 5 YEARS · 75,000 MILES): three generic cars
           roll in on "Electric", "gas", "hybrid"; three stacked tapes in the six colours (fuel first, so line 35 compares fuel from
           $0; the dashed block last) unroll to fuel: FUEL $712.50 ("seven"), FUEL $2,215 ("two"), FUEL $1,436 (after); line 36
           they unroll on to the totals $13,662 ("thirteen"), $10,582 ("ten"), $10,204 ("ten", 2nd); line 37: the fuel gap marked
           (ELECTRIC FUEL: $1,502.50 LESS A YEAR · COMPUTED, on "saving"), then the three dashed blocks glow orange on "biggest"
           with their figures ($6,786 / $3,330 / $3,739). NEXT: III · THE MISSING BILL and the arrow out LEFT; Veil at E(37) + 0.1.
Facts from ctx.F only (the FILM BLOCK and the STAGE-2 BLOCK); every figure lands at once on its word ("?" before), never rolls.
Pictures move (the tape measure is pulled out, tapes unroll, tires and a plate tag drop, a block is drawn on, cars roll in).
"""
import kit

from items import (ACC, ACC_DK, INK, MUTE, PART_RGB, Arrow, CarTop, FuelCan, GlowBox, MaskLabel, PlateTag,
                   PeelTape, Receipt, Ring, Spike, Stencil, Tape, TapeMeasure, TireStack, Veil)

CAT_TAPE = (116, 122, 130)            # grey vinyl: a category's total (2D, 2E); AAA's average stays orange (the hook's colour)
DEP = PART_RGB["Depreciation"]


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    Z = 0.9105
    res = doc.res()

    def hold(t_a, t_b, x, y, z=Z, dz=0.006, light=None, strength=0.16, radius=None):
        """two keys (a slow drift in; even rows drift LEFT) that hold a station from t_a to t_b"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light, radius=radius)
        if t_b - t_a > 0.15:
            ctx.frame(t_b, x - 6, y + 3, zoom=z + dz, strength=strength, light=light, radius=radius)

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

    def unit_strip(x0, y0, t, size=70, rot=-0.5):
        return add(MaskLabel(F.S2_UNIT, x0, y0, size, t, rot=rot))

    # ======================================================================== 2A · PER YEAR (lines 24-27)
    x, y = ctx.st(2, 0)
    ti = L(24) - 0.8
    X0, YPP = x - 1400, 0.7                                  # the yearly tape measure: $0 .. $3,000 over 2,100 px
    TH = 150
    t_year = W(24, "year")
    t_ins, t_fuel = W(25, "two"), W(26, "two")
    t_gas, t_eia = W(26, "four"), W(27, "three")
    yi, yf, yb = y - 400, y + 70, y + 380                    # insurance row, fuel row, the blade
    add(Stencil(F.S2A_HEAD, x - 1830, y - 690, 120, t_year - 0.05))
    unit_strip(x - 1240, y - 700, t_year + 0.2)
    tm = add(TapeMeasure(X0, yb, YPP, F.S2A_AXIS_MAX, ti, ext=[(ti, 420.0), (L(24) + 0.55, 420.0), (t_year - 0.1, float(F.S2A_AXIS_MAX))],
                         major=1000, minor=500, label=F.YEAR_TICK, h=100, size=66))
    for (part, ry, tl) in (("Insurance", yi, t_ins), ("Fuel", yf, t_fuel)):
        v = F.S2_YEAR[part]
        add(MaskLabel(F.PART_LABEL[part], X0, ry - 125, 70, ti))
        add(Tape(X0, ry, TH, YPP, [dict(v0=0.0, v1=v, rgb=PART_RGB[part])], ti, unroll=[(tl - 0.9, 0.0), (tl - 0.03, v)], seg=F.S2_SEG))
        land(tm.x_at(v) + 64, ry + 56, 160, F.S2_FIG[part], tl + 0.02, q_from=ti)
    t_full = W(25, "full")
    txt(F.S2A_INS_DEF[0], X0, yi + 160, 66, t_full - 0.1)
    txt(F.S2A_INS_DEF[1], X0, yi + 238, 66, t_full - 0.1)
    txt(F.S2A_FUEL_DEF, X0, yf + 160, 66, t_fuel + 0.3)
    receipt(x + 1240, y - 600, F.S2_SRC_LINES, ti, w=590, size=70, rot=0.7)
    # AAA priced fuel at $4.15 a gallon; EIA's November average beside it: two dated figures (line 27), never "AAA is wrong"
    add(FuelCan(x + 1350, y + 390, 560, ti, rot=-8.0))
    receipt(X0 + 20, y + 480, F.S2A_GAS_LINES, ti, w=880, size=68, lit=(None, t_gas + 0.02), rot=-0.5)
    receipt(x - 360, y + 480, F.S2A_EIA_LINES, ti, w=880, size=68, lit=(None, t_eia + 0.02), rot=0.6)
    hold(L(24) + 0.45, t_ins - 0.45, x, y, light=(x - 300, y - 150))
    hold(t_ins - 0.2, E(25) + 0.05, x + 4, y + 2, light=(x - 500, y - 320))
    hold(L(26) + 0.05, E(26) + 0.05, x + 8, y + 4, light=(x - 350, y + 200))
    hold(L(27) + 0.05, E(27) + 0.10, x + 10, y + 5, light=(x - 200, y + 480))

    # ======================================================================== 2B · THREE MORE PARTS (lines 28-30)
    x, y = ctx.st(2, 1)
    ti = L(28) - 0.7
    X0 = x - 1400
    TH = 140
    t_m, t_f, t_l = W(28, "one"), W(29, "one"), W(30, "eight")
    rows = (("Maintenance, repair, tires", y - 490, t_m, F.S2B_MAINT_DEF), ("Finance charges", y - 140, t_f, F.S2B_FIN_DEF),
            ("Licence, registration, taxes", y + 210, t_l, F.S2B_LRT_DEF))
    add(Stencil(F.S2B_HEAD, x - 1830, y - 690, 120, ti, sfx=False))
    unit_strip(x - 760, y - 700, ti)
    tmb = add(TapeMeasure(X0, y + 520, YPP, F.S2A_AXIS_MAX, ti, ext=[(ti, float(F.S2A_AXIS_MAX))], major=1000, minor=500,
                          label=F.YEAR_TICK, h=100, size=66, sfx=False))
    for (part, ry, tl, d) in rows:
        v = F.S2_YEAR[part]
        add(MaskLabel(F.PART_LABEL[part], X0, ry - 100, 70, ti))
        add(Tape(X0, ry, TH, YPP, [dict(v0=0.0, v1=v, rgb=PART_RGB[part])], ti, unroll=[(tl - 0.9, 0.0), (tl - 0.03, v)], seg=F.S2_SEG))
        land(tmb.x_at(v) + 64, ry + 54, 150, F.S2_FIG[part], tl + 0.02, q_from=ti)
        txt(d, X0, ry + 158, 66, tl + 0.3)
    add(TireStack(x + 1230, y - 420, 250, W(28, "tires") - 0.25, n=3, drop=260))
    add(PlateTag(x + 760, y + 200, 600, W(30, "License") - 0.05, rot=-4.0, drop=260))
    receipt(x + 1240, y + 240, F.S2_SRC_LINES, ti, w=590, size=70, rot=-0.6)
    hold(L(28) + 0.30, E(28) + 0.05, x, y, light=(x - 400, y - 420))
    hold(L(29) + 0.05, E(29) + 0.05, x + 4, y + 2, light=(x - 500, y - 110))
    hold(L(30) + 0.05, E(30) + 0.15, x + 8, y + 4, light=(x - 100, y + 230))

    # ======================================================================== 2C · THE WHOLE BILL (lines 31-32)
    x, y = ctx.st(2, 2)
    ti = L(31) - 0.7
    X0, YPP2 = x - 1400, 0.2                                 # the yearly tape measure: $0 .. $13,000 over 2,600 px
    YT, TH = y - 330, 200
    t_blk, t_dep = W(31, "block"), W(31, "four")
    t_no = W(31, "no")
    t_all, t_tot = W(32, "Altogether"), W(32, "twelve")
    t_day, t_mile = W(32, "thirty-five"), W(32, "eighty-six")
    t_back = t_all - 0.55                                    # the pull-back (the chapter's revealing move)
    parts, v0 = [], 0.0
    for k in F.PART_ORDER:
        v1 = v0 + F.S2_YEAR[k]
        parts.append(dict(v0=v0, v1=v1, rgb=PART_RGB[k]) if k != "Depreciation" else dict(v0=v0, v1=v1, rgb=DEP, style="ghost"))
        v0 = v1
    v5, vall = parts[-1]["v0"], parts[-1]["v1"]
    add(Stencil(F.S2C_HEAD, x - 1830, y - 690, 120, t_back, sfx=False))
    unit_strip(x - 400, y - 700, t_back)
    # the yearly tape measure is pulled out as the camera pulls back (in the close view only the bill shows)
    tmc = add(TapeMeasure(X0, y - 40, YPP2, F.S2C_AXIS_MAX, ti, ext=[(ti, 0.0), (t_back, 0.0), (t_all + 0.45, float(F.S2C_AXIS_MAX))],
                          major=2000, minor=1000, label=F.YEAR_TICK, h=100, size=66))
    add(Tape(X0, YT, TH, YPP2, parts, ti, unroll=[(ti, v5), (t_blk - 0.1, v5), (t_blk + 0.5, vall)], seg=F.S2_SEG, roll=False))
    xd0, xd1 = tmc.x_at(v5), tmc.x_at(vall)
    xdc = (xd0 + xd1) / 2
    # the hook's orange tape (1A: its last third already peeled) lies over the five parts and is peeled off as the camera lands:
    # under it, the same bill in the six parts' colours (F.PART_ORDER; the finale reuses these colours and this order)
    add(PeelTape(X0, YT, TH + 8, YPP2, v5, ACC, ti, L(31) + 0.28, dur=0.75, seg=F.S2_SEG))
    add(MaskLabel(F.S2C_Q, xdc, YT + 40, 110, t_blk + 0.45, align="center", tape=False))
    land(xdc, YT - 140, 150, F.S2_FIG["Depreciation"], t_dep + 0.02, q_from=ti, align="center")
    # AAA's own total at the end of the tape (never a sum of the rounded parts)
    add(MaskLabel("AAA'S TOTAL", xd1 + 64, YT - 110, 76, t_tot - 0.1, lit_t=t_tot + 0.05, rot=-0.6))
    land(xd1 + 64, YT + 60, 160, F.S2_TOTAL_FIG, t_tot + 0.02, q_from=ti, rgb=ACC_DK)
    # the bills: five receipts spiked (the AAA receipt on top) and the EMPTY spike (no bill)
    sx, sy = x + 880, y + 180
    for i, (dx, dy, r) in enumerate(((-20, 30, -7.0), (25, 10, 5.0), (-10, 20, 2.5), (10, 0, -3.0))):
        add(Receipt(sx - 280 + dx, sy - 60 + dy, 560, ti, [("", 70, INK, None)] * 4, rot=r, pad=36, gap=1.28, sfx=False))
    receipt(sx - 280, sy - 60, F.S2_SRC_LINES, ti, w=560, size=68, rot=-0.8)
    add(Spike(sx, sy - 10, ti, base=False))
    ex, ey = x + 1540, y + 200
    add(Spike(ex, ey, ti))
    add(Ring(ex, ey, 175, t_no - 0.05, width=12, rgb=ACC))
    add(MaskLabel(F.S2C_NOBILL, ex, ey + 262, 76, t_no - 0.15, lit_t=t_no, align="center", rgb=ACC_DK))
    # the colour key (laid out at the pull-back; the dashed key is lit when the block is drawn)
    key = [(PART_RGB[k], F.PART_LABEL[k]) for k in F.PART_ORDER[:-1]] + [(None, F.S2C_LEGEND[-1])]
    for i, (rgb, name) in enumerate(key):
        kx, ky = X0 + (i // 3) * 1080, y + 150 + (i % 3) * 100
        tk = t_back if rgb is not None else max(t_back, t_blk + 0.5)
        sw = [dict(v0=0.0, v1=1.0, rgb=rgb)] if rgb is not None else [dict(v0=0.0, v1=1.0, rgb=DEP, style="ghost")]
        add(Tape(kx, ky - 24, 56, 110.0, sw, tk, unroll=[(tk, 1.0)], seg=None, roll=False))
        txt(name, kx + 140, ky, 66, tk, rgb=INK)
    add(MaskLabel(F.AAA_ASSUME, X0 + 10, y + 560, 66, t_tot + 0.15, lit_t=t_tot + 0.3, rot=0.4))
    land(X0, y + 715, 120, F.S2_DAY, t_day + 0.02, q_from=t_tot + 0.3, rgb=ACC_DK)
    land(X0 + 520, y + 715, 120, F.S2_MILE, t_mile + 0.02, q_from=t_tot + 0.3, rgb=ACC_DK)
    txt(F.S2_MONTH, X0 + 1110, y + 700, 66, t_tot + 0.6)
    # camera: pushed in on the bill (line 31), back to the whole station on "Altogether"
    ctx.frame(L(31) + 0.30, x + 700, y, zoom=1.28, strength=0.14, light=(x + 700, y - 150))
    ctx.frame(t_back - 0.05, x + 694, y + 3, zoom=1.292, strength=0.14, light=(x + 900, y + 100))
    ctx.frame(t_all + 0.35, x + 6, y + 3, zoom=Z, strength=0.16, light=(x + 300, y - 150))
    ctx.frame(E(32) + 0.15, x, y + 6, zoom=Z + 0.006, strength=0.16, light=(x - 300, y + 450))

    # ======================================================================== 2D · BY TYPE OF CAR (line 33)
    x, y = ctx.st(2, 3)
    ti = L(33) - 0.7
    X0, CPP = x - 1000, 0.12                                 # $0 .. $17,000 over 2,040 px
    t9, t16 = W(33, "nine"), W(33, "sixteen")
    add(Stencil(F.S2D_HEAD, x - 1830, y - 690, 120, ti, sfx=False))
    add(MaskLabel(F.AAA_ASSUME, x - 380, y - 700, 66, ti, rot=0.4))
    tmd = add(TapeMeasure(X0, y + 660, CPP, F.S2D_AXIS_MAX, ti, ext=[(ti, float(F.S2D_AXIS_MAX))], major=2000, minor=1000,
                          label=F.K_TICK, h=100, size=66, sfx=False))
    rows = list(F.S2D_ROWS)
    rows.insert(4, ("AVERAGE", F.AAA_TOTAL))
    assert rows[3][1] < F.AAA_TOTAL < rows[5][1]
    cats = [r for r in rows if r[0] != "AVERAGE"]
    lt = {r[0]: t9 + (t16 - t9) * i / 6 for i, r in enumerate(cats)}      # the middle five land as their tapes unroll
    lt[cats[0][0]], lt[cats[-1][0]] = t9, t16
    for i, (name, v) in enumerate(rows):
        ry = y - 550 + i * 136
        avg = name == "AVERAGE"
        add(MaskLabel(name, X0 - 60, ry + 25, 66, ti, align="right", rgb=ACC_DK if avg else INK))
        if avg:
            add(Tape(X0, ry, 92, CPP, [dict(v0=0.0, v1=float(v), rgb=ACC)], ti, unroll=[(ti, float(v))], seg=F.S2_SEG, roll=False))
            land(tmd.x_at(v) + 50, ry + 42, 120, F.usd(v), ti, rgb=ACC_DK)
        else:
            tl_ = lt[name]
            add(Tape(X0, ry, 92, CPP, [dict(v0=0.0, v1=float(v), rgb=CAT_TAPE)], ti,
                     unroll=[(tl_ - (0.9 if i == 0 else 0.55), 0.0), (tl_ - 0.03, float(v))], seg=F.S2_SEG))
            land(tmd.x_at(v) + 50, ry + 42, 120, F.usd(v), tl_ + 0.02, q_from=ti)
    receipt(x + 1240, y - 600, F.S2_SRC_LINES, ti, w=590, size=70, rot=0.6)
    hold(L(33) + 0.30, t16 - 0.6, x, y, light=(x - 300, y - 250))
    hold(t16 - 0.3, E(33) + 0.05, x + 4, y + 2, light=(x, y + 250))

    # ======================================================================== 2E · BY MILEAGE (line 34)
    x, y = ctx.st(2, 4)
    ti = L(34) - 0.7
    X0 = x - 1000
    t10, t20 = W(34, "ten"), W(34, "fourteen")
    add(Stencil(F.S2E_HEAD, x - 1830, y - 690, 120, ti, sfx=False))
    txt(F.S2E_NOTE, X0, y - 565, 66, ti)
    tme = add(TapeMeasure(X0, y + 470, CPP, F.S2D_AXIS_MAX, ti, ext=[(ti, float(F.S2D_AXIS_MAX))], major=2000, minor=1000,
                          label=F.K_TICK, h=100, size=66, sfx=False))
    for i, ((lab, v, pm), tl_) in enumerate(zip(F.S2E_ROWS, (t10, None, t20))):
        ry = y - 420 + i * 300
        base = tl_ is None
        add(MaskLabel(lab, X0 - 60, ry + 25, 70, ti, align="right", rgb=ACC_DK if base else INK))
        if base:
            add(Tape(X0, ry, 150, CPP, [dict(v0=0.0, v1=float(v), rgb=ACC)], ti, unroll=[(ti, float(v))], seg=F.S2_SEG, roll=False))
            land(tme.x_at(v) + 50, ry + 52, 150, F.usd(v), ti, rgb=ACC_DK)
            txt(pm, X0, ry + 140, 66, ti, rgb=INK)
            add(MaskLabel(F.S2E_BASE + " · " + F.AAA_ASSUME, X0 + 420, ry + 140, 66, ti, rot=0.3))
        else:
            add(Tape(X0, ry, 150, CPP, [dict(v0=0.0, v1=float(v), rgb=CAT_TAPE)], ti, unroll=[(tl_ - 0.9, 0.0), (tl_ - 0.03, float(v))],
                     seg=F.S2_SEG))
            land(tme.x_at(v) + 50, ry + 52, 150, F.usd(v), tl_ + 0.02, q_from=ti)
            txt(pm, X0, ry + 140, 66, tl_ + 0.25, rgb=INK)
    receipt(x + 1240, y - 600, F.S2_SRC_LINES, ti, w=590, size=70, rot=-0.6)
    add(CarTop(560, ti, [(ti, x - 700, y + 690, 0.0), (t10 - 0.2, x - 700, y + 690, 0.0), (t20 + 0.6, x + 1250, y + 690, 0.0)],
               rgb=(92, 110, 96)))
    hold(L(34) + 0.30, t20 - 0.5, x, y, light=(x - 300, y - 300))
    hold(t20 - 0.25, E(34) + 0.05, x + 4, y + 2, light=(x, y + 200))

    # ======================================================================== 2F · MEDIUM SEDANS ONLY (lines 35-37)
    x, y = ctx.st(2, 5)
    ti = L(35) - 0.7
    X0, PP = x - 930, 0.15                                   # $0 .. $14,000 over 2,100 px
    TH = 120
    tf = (W(35, "seven"), W(35, "two"), W(35, "two") + 0.85)
    tt = (W(36, "thirteen"), W(36, "ten"), W(36, "ten", nth=1))
    t_car = (W(35, "Electric"), W(35, "gas"), W(35, "hybrid"))
    t_sav, t_big = W(37, "saving"), W(37, "biggest")
    car_rgb = ((86, 102, 122), (150, 54, 46), (86, 118, 92))
    add(Stencil(F.S2F_HEAD, x - 1830, y - 690, 120, ti, sfx=False))
    add(MaskLabel(F.S2F_NOTE, x - 700, y - 700, 70, ti, rot=-0.4))
    tmf = add(TapeMeasure(X0, y + 400, PP, F.S2F_AXIS_MAX, ti, ext=[(ti, float(F.S2F_AXIS_MAX))], major=2000, minor=1000,
                          label=F.K_TICK, h=100, size=66, sfx=False))
    pts = ("Electric", "Gas", "Hybrid")
    row_y = (y - 460, y - 160, y + 140)
    for i, ((name, p, tot), ry) in enumerate(zip(F.S2F_ROWS, row_y)):
        pt = pts[i]
        add(CarTop(420, ti, [(ti, x - 2700, ry, 0.0), (t_car[i] - 0.15, x - 2700, ry, 0.0), (t_car[i] + 0.55, x - 1600, ry, 0.0)],
                   rgb=car_rgb[i]))
        add(MaskLabel(name, X0, ry - 95, 66, ti))
        segs, v0 = [], 0.0
        for k in F.S2F_ORDER:
            v1 = v0 + p[k]
            rgb = PART_RGB[F.S2F_PART[k]]
            segs.append(dict(v0=v0, v1=v1, rgb=rgb) if k != "dep" else dict(v0=v0, v1=v1, rgb=DEP, style="ghost"))
            v0 = v1
        vf, ve = p["fuel"], v0
        add(Tape(X0, ry, TH, PP, segs, ti, unroll=[(tf[i] - 0.8, 0.0), (tf[i] - 0.03, vf), (tt[i] - 0.95, vf), (tt[i] - 0.03, ve)],
                 seg=None))
        land(X0 + tw(name, 66, "hand") + 150, ry - 95, 100, F.S2F_FUEL[pt], tf[i] + 0.02, q_from=ti)
        land(tmf.x_at(ve) + 50, ry + 52, 150, F.S2F_TOTAL[pt], tt[i] + 0.02, q_from=ti)
        xd0, xd1 = tmf.x_at(segs[-1]["v0"]), tmf.x_at(ve)
        add(GlowBox(xd0, ry - TH / 2, xd1, ry + TH / 2, t_big + 0.1 * i))
        land((xd0 + xd1) / 2, ry + 34, 96, F.S2F_DEP[pt], t_big + 0.1 * i + 0.05, rgb=ACC_DK, align="center")
    # line 37: the fuel saving is real (the three fuel tapes ringed on "saving", then the blocks on "biggest")
    for i, ((_n, p, _t), ry) in enumerate(zip(F.S2F_ROWS, row_y)):
        add(GlowBox(X0, ry - TH / 2, tmf.x_at(p["fuel"]), ry + TH / 2, t_sav - 0.05 + 0.08 * i, width=10, t_out=t_big + 0.6))
    txt(F.S2F_SAVING, X0, y + 300, 72, t_sav + 0.05, rgb=ACC_DK, font="condx")
    receipt(x + 1240, y - 300, F.S2_SRC_LINES, ti, w=590, size=70, rot=0.6)
    add(MaskLabel(F.AAA_ASSUME, x + 250, y + 700, 66, ti, rot=-0.3))
    add(MaskLabel(F.S2F_NEXT, x - 1240, y + 700, 76, E(37) - 1.0))
    add(Arrow((x - 1320, y + 668), (x - 1820, y + 668), E(37) - 0.9, dur=0.5, width=16, head=64, rgb=ACC))
    hold(L(35) + 0.35, E(35) + 0.05, x, y, light=(x - 700, y - 150))
    hold(L(36) + 0.05, E(36) + 0.05, x + 4, y + 2, light=(x + 200, y - 150))
    hold(L(37) + 0.05, E(37) - 0.15, x + 8, y + 4, light=(x + 400, y - 150))
    add(Veil(ctx.board, x - 2000, y - 900, x + 2000, y + 800, E(37) + 0.1, strength=0.30))
