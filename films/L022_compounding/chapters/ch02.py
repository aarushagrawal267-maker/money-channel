"""Chapter 2  LEVER 1: THE AMOUNT  (lines 19-28).  Band 2 (y = 3000), the second stretch of the hill; read LEFT -> RIGHT.

Stations (ctx.st(2, k), k = 0..5 in visiting order: x = 0, 4600, 9200, 13800, 18400, 23000):
    A k=0  line 19      THE WHOLE IDEA IN ONE LINE (the old video's equation): FINAL BALANCE ≈ AMOUNT × (1 + RATE −
                        LEAKS)^TIME waits in ice; each lever lights on its word with its orange number disc under it (the
                        numbers of chapter 1's signs: 1 AMOUNT on "how much", 2 RATE on "rate", 3 TIME on "how long", 4
                        LEAKS on "leaks"); LEAKS = FEES, TAXES, INFLATION
    B k=1  lines 20-21  a small sign 1 · THE AMOUNT plants on "amount"; the piggy-bank photo (P01) with a navy tag EVERY
                        MONTH on "every month"; line 21: THE BASE CASE card: $300 A MONTH / 30 YEARS / 7% A YEAR ASSUMED,
                        each figure on its word
    C k=2  lines 22-24  the pile (ONE BLOCK = $1,000, 27 a row): 351 dashed skeleton blocks wait; 108 white on "one hundred
                        and eight" ($108,000 · YOUR MONEY IN, navy bracket); 243 orange on top on "three hundred and fifty"
                        ($351K AFTER 30 YEARS); line 24: orange bracket 69% GROWTH on "seventy", 31% on "your own money"
    D k=3  lines 25-26  monthly amount vs value after 30 years on one scale: the $300 column ($351K) and dashed slots; an
                        orange straight line from zero through the column tops on "straight line"; 2× IN on "double", the
                        $600 column fills to the line on the second "double": $702K, 2× OUT; line 26: $100 -> $117K and
                        $500 -> $585K on their words
    E k=4  line 27      what goes in each month over 30 years: SAME $300 A MONTH (a flat strip, -> $351K, from $108K in)
                        vs RAISED 3% A YEAR (a strip that steps up every year, grows on "raise"; -> $481K on "four
                        hundred", from $171K in)
    F k=5  line 28      LEVER 1 IN SHORT: START WITH WHAT YOU CAN on "start" (+ RAISE IT WHEN YOUR INCOME RISES); a
                        snowball rolls along its own little groove and gathers the white deposit blocks lying ahead of it
                        (it grows as it goes) on "whatever you add ... machine"; an orange arrow out RIGHT to the bend
                        (the turn: payoff sign THE AMOUNT · 2× IN = 2× OUT)
Every number comes from ctx.F (facts.py) and lands with ctx.Land (no roll) or waits as ? until its word.
Nothing here may be added after E(28) + 0.4; scene.py adds the turns.
"""
import math

import kit
from kit import Tag, Txt
from engine import PenMark

from items import (ICE, INK, MUTE, ORANGE, ORANGE_FILL, SIGN, WHITE, Arrow, Block, Blocks, Bracket, Curve, Disc, LitWords,
                   Panel, Rule, Ruler, Run, Sign, StepStrip, Strip, Words)


def build(film, doc, ctx):
    L, E, W, S, F = ctx.L, ctx.E, ctx.W, ctx.S, ctx.F
    add, cam, frame, head, note, Land = ctx.add, ctx.cam, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731
    Kf = F.K
    dollars = lambda v: f"${v:,.0f}"                                                # noqa: E731

    # ================================================================ A  the whole idea in one line: line 19
    ax, ay = ctx.st(2, 0)
    t_amt, t_rate, t_time, t_leak = W(19, "how"), W(19, "rate"), W(19, "how long"), W(19, "leaks")
    t0 = L(19) - 0.6
    head("THE WHOLE IDEA IN ONE LINE", ax - 1750, ay - 620, t0, align="left")
    fy = ay - 20                                                    # the formula's baseline
    form = add(LitWords([dict(text="AMOUNT", t=t_amt), dict(text=" × (1 + ", rgb=MUTE), dict(text="RATE", t=t_rate),
                         dict(text=" − ", rgb=MUTE), dict(text="LEAKS", t=t_leak), dict(text=")", rgb=MUTE),
                         dict(text="TIME", t=t_time, scale=0.55, rise=0.62)],
                        ax, fy, 280, t0, max_w=3400))
    fx0 = ax - form.width(res) / 2
    add(Txt("FINAL BALANCE  ≈", fx0, fy - 340, 120, t0, rgb=MUTE, align="left", track=0.07))
    for i, n, t in ((0, 1, t_amt), (2, 2, t_rate), (6, 3, t_time), (4, 4, t_leak)):
        x = form.run_x(res, i)
        add(Disc(x, ay + 175, 70, n, t - 0.05, sfx=(n == 1)))
    add(Txt("LEAKS = FEES, TAXES AND INFLATION", ax, ay + 430, 110, t_leak + 0.15, rgb=MUTE, track=0.07))
    frame(L(19) + 0.5, ax + 0, ay - 120, SW, SH, zoom=Z * 1.02, rot=-0.2, strength=0.18, radius=3000,
          light=(form.run_x(res, 0), ay))
    frame(t_rate + 0.25, ax + 10, ay - 125, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.18, radius=3000, light=(form.run_x(res, 2), ay))
    frame(t_time + 0.3, ax + 20, ay - 130, SW, SH, zoom=Z * 1.04, rot=0.05, strength=0.18, radius=3000, light=(form.run_x(res, 5), ay))
    frame(E(19) - 0.15, ax + 30, ay - 130, SW, SH, zoom=Z * 1.05, rot=0.15, strength=0.18, radius=3000, light=(form.run_x(res, 4), ay + 150))

    # ================================================================ B  lever 1, a little every month; the base case: lines 20-21
    bx, by = ctx.st(2, 1)
    px, py = bx - 1050, by + 30
    add(kit_print("P01", px, py, 1250, L(20) - 0.4))
    t_every = W(20, "every")
    add(Tag("EVERY MONTH", px, py + 470, 100, t_every - 0.05, rgb=SIGN, text_rgb=WHITE))
    add(Sign(bx + 880, by - 430, 1600, 420, W(20, "amount") - 0.15, num=1, title="THE AMOUNT"))
    cxp, cyp = bx + 880, by + 240                                     # the base-case card
    t_card = L(21) - 0.2
    add(Panel(cxp, cyp, 1700, 780, t_card))
    add(Txt("THE BASE CASE", cxp, cyp - 260, 95, t_card + 0.15, rgb=MUTE, track=0.12))
    colx = (cxp - 560, cxp, cxp + 560)
    for x in (colx[0] + 280, colx[1] + 280):
        add(Rule((x, cyp - 170), (x, cyp + 260), t_card + 0.2, dur=0.3, width=5, rgb=ICE))
    t300, t30, t7 = W(21, "three hundred"), W(21, "thirty"), W(21, "seven")
    add(Land(colx[0], cyp + 60, 230, F.P, t300, fmt=dollars, spin_from=t_card + 0.15))
    add(Land(colx[1], cyp + 60, 230, F.YEARS, t30, fmt=lambda v: f"{v:.0f}", spin_from=t_card + 0.15))
    add(Land(colx[2], cyp + 60, 230, F.R * 100, t7, fmt=lambda v: f"{v:.0f}%", rgb=ORANGE, spin_from=t_card + 0.15))
    add(Txt("A MONTH", colx[0], cyp + 190, 95, t300 + 0.15, rgb=MUTE, track=0.08))
    add(Txt("YEARS", colx[1], cyp + 190, 95, t30 + 0.15, rgb=MUTE, track=0.08))
    add(Txt("A YEAR", colx[2], cyp + 190, 95, t7 + 0.15, rgb=MUTE, track=0.08))
    add(Txt("ASSUMED", colx[2], cyp + 300, 90, t7 + 0.3, rgb=ORANGE, track=0.12))
    note(F.MONTHLY_NOTE, cxp, by + 760, t_card + 0.3, max_w=1700)
    frame(L(20) + 0.45, bx - 30, by + 60, SW, SH, rot=0.2, strength=0.2, radius=2600, light=(bx - 600, by - 100))
    frame(t_every + 0.3, bx - 20, by + 65, SW, SH, zoom=Z * 1.02, rot=0.1, strength=0.2, radius=2500, light=(px, by + 150))
    frame(L(21) + 0.4, bx + 0, by + 70, SW, SH, zoom=Z * 1.03, rot=-0.05, strength=0.2, radius=2500, light=(cxp - 200, cyp))
    frame(t7 + 0.3, bx + 15, by + 75, SW, SH, zoom=Z * 1.045, rot=-0.15, strength=0.2, radius=2500, light=(cxp + 300, cyp))
    frame(E(21) - 0.15, bx + 20, by + 75, SW, SH, zoom=Z * 1.05, rot=-0.2, strength=0.2, radius=2500, light=(cxp + 300, cyp))

    # ================================================================ C  the pile: lines 22-24
    cx, cy = ctx.st(2, 2)
    head(f"${F.P} A MONTH  ·  {F.YEARS} YEARS  ·  " + F.ASSUMED.split(" · ")[0], cx - 1750, cy - 620, L(22) - 0.4, align="left")
    cols, cell, gap = 27, 54, 9
    pit = cell + gap
    n_in, n_gr = F.BASE_IN_BLOCKS, F.BASE_GROWTH_BLOCKS
    assert n_in % cols == 0 and (n_in + n_gr) % cols == 0                         # 4 white rows + 9 orange rows: a clean block
    x0, base = cx - 1400, cy + 430
    pw = cols * pit - gap
    r_in = n_in // cols
    y_split = base - r_in * pit                                    # bottom of the orange part
    top = base - (n_in + n_gr) // cols * pit + gap
    t_108, t_351 = W(22, "one hundred"), W(23, "three hundred")
    add(Blocks(x0, base, [(n_in, "white")], cols, cell, t_108 - 0.15, gap=gap, appear=0.6, ghost=True, ghost_from=L(22) - 0.4))
    add(Blocks(x0, y_split, [(n_gr, "orange")], cols, cell, t_351 - 0.25, gap=gap, appear=0.8, ghost=True,
               ghost_from=L(22) - 0.4))
    add(Rule((x0 - 50, base + 14), (x0 + pw + 50, base + 14), L(22) - 0.4, dur=0.4, width=10, rgb=INK))
    lx = x0 + pw + 140                                             # the labels' column
    bxr = x0 + pw + 50                                             # the brackets
    add(Rule((bxr, y_split + 6), (bxr, base - 4), t_108 + 0.05, dur=0.3, width=14, rgb=INK))
    add(Land(lx, base - 40, 170, F.base_in, t_108, fmt=dollars, align="left", spin_from=L(22) - 0.4))
    add(Txt("YOUR MONEY IN", lx, base + 80, 100, t_108 + 0.2, rgb=MUTE, align="left", track=0.08))
    add(Land(lx, top + 160, 250, F.base, t_351, fmt=Kf, rgb=ORANGE, align="left", spin_from=L(22) - 0.4))
    add(Txt(f"AFTER {F.YEARS} YEARS", lx, top + 290, 100, t_351 + 0.2, rgb=MUTE, align="left", track=0.08))
    t_70, t_own = W(24, "seventy"), W(24, "your")
    add(Rule((bxr, top + 4), (bxr, y_split - 10), t_70 - 0.1, dur=0.35, width=16, rgb=ORANGE, sfx=True))
    add(Words([(f"{round(F.growth_share * 100)}%", ORANGE), ("  GROWTH", ORANGE)], lx, y_split - 60, 190, t_70))
    w108 = tw(dollars(F.base_in), 170, 0.03)
    add(Land(lx + w108 + 70, base - 40, 170, (1 - F.growth_share) * 100, t_own, fmt=lambda v: f"·  {v:.0f}%", align="left"))
    note(F.UNIT + "  ·  WHITE: YOUR MONEY  ·  ORANGE: GROWTH", cx - 150, cy + 690, L(22) - 0.2, max_w=3000)
    frame(L(22) + 0.45, cx - 180, cy + 0, SW, SH, rot=-0.2, strength=0.2, radius=2600, light=(x0 + pw / 2, base - 100))
    frame(t_108 + 0.6, cx - 170, cy + 5, SW, SH, zoom=Z * 1.02, rot=-0.1, strength=0.2, radius=2600, light=(x0 + pw / 2 + 300, base - 100))
    frame(L(23) + 0.4, cx - 160, cy + 10, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.2, radius=2700, light=(x0 + pw / 2, top + 250))
    frame(t_351 + 0.5, cx - 150, cy + 15, SW, SH, zoom=Z * 1.045, rot=0.1, strength=0.2, radius=2700, light=(lx, top + 200))
    frame(L(24) + 0.4, cx - 140, cy + 20, SW, SH, zoom=Z * 1.05, rot=0.15, strength=0.2, radius=2700, light=(lx, y_split - 150))
    frame(t_own + 0.3, cx - 130, cy + 20, SW, SH, zoom=Z * 1.06, rot=0.2, strength=0.2, radius=2700, light=(lx, base - 100))
    frame(E(24) - 0.15, cx - 125, cy + 20, SW, SH, zoom=Z * 1.065, rot=0.25, strength=0.2, radius=2700, light=(lx, base - 100))

    # ================================================================ D  a straight line: lines 25-26
    dx, dy = ctx.st(2, 3)
    head("MONTHLY AMOUNT  ·  VALUE AFTER 30 YEARS", dx - 1750, dy - 620, L(25) - 0.4, align="left")
    ox, dbase = dx - 1700, dy + 430                                # $0 at ox; 4 px per $ a month
    xm = lambda m: ox + 4.0 * m                                     # noqa: E731
    vsc = 850.0 / F.AMOUNTS[600]                                   # $702K -> 850 px
    share_in = F.base_in / F.base                                  # the white part of every column (31 %)
    cw = 240
    t_str, t_dbl, t_dbl2 = W(25, "straight"), W(25, "double"), W(25, "double", nth=1)
    t_100, t_117 = W(26, "one hundred"), W(26, "one hundred and")
    t_500, t_585 = W(26, "five hundred a"), W(26, "five hundred and")
    add(Ruler(ox - 30, xm(600) + 160, dbase + 10, L(25) - 0.45,
              ticks=[(xm(m), f"${m}") for m in (100, 300, 500, 600)], minor=[xm(m) for m in (200, 400)], size=100, dur=0.5))
    add(Txt("A MONTH", xm(600) + 110, dbase + 145, 100, L(25) - 0.3, rgb=MUTE, align="left", track=0.06))

    def column(m, t, dur=0.5, slot_from=None):
        v = F.AMOUNTS[m]
        h = v * vsc
        x = xm(m)
        if slot_from is not None:
            add(Block(x - cw / 2, dbase - h, x + cw / 2, dbase, slot_from, rgb=ICE, dash=(28, 20), width=8, radius=6, z=5, t_out=t + 0.3))
        add(Strip(x - cw / 2, dbase - h * share_in, x + cw / 2, dbase, t, dur=dur * 0.5, grow="up", width=6, sfx=False))
        add(Block(x - cw / 2, dbase - h, x + cw / 2, dbase - h * share_in, t + dur * 0.45, dur=dur * 0.6, rgb=ORANGE_FILL, grow="up",
                  radius=4, z=21, sfx=True))
        return x, dbase - h

    t_d0 = L(25) - 0.4
    x300, y300 = column(300, t_d0, dur=0.5)
    lab = lambda x, y, v, t, **k: Land(x + 30, y - 50, 140, v, t, fmt=Kf, align="right", **k)   # noqa: E731  (above-left of the top: clear of the line)
    add(lab(x300, y300, F.AMOUNTS[300], t_d0 + 0.3))
    x100, y100 = column(100, t_100 - 0.15, slot_from=t_d0)
    add(lab(x100, y100, F.AMOUNTS[100], t_117, spin_from=t_d0))
    x500, y500 = column(500, t_500 - 0.15, slot_from=t_d0)
    add(lab(x500, y500, F.AMOUNTS[500], t_585, spin_from=t_d0))
    x600, y600 = column(600, t_dbl2 - 0.25, dur=0.5, slot_from=t_d0)
    add(lab(x600, y600, F.AMOUNTS[600], t_dbl2 + 0.1, rgb=ORANGE, spin_from=t_d0))
    # the straight line: from zero through every column top
    xe = xm(600) + 110
    add(Curve([(ox, dbase), (xe, dbase - F.AMOUNTS[600] * vsc * (xe - ox) / (xm(600) - ox))], t_str - 0.1, dur=0.9, width=16,
              rgb=ORANGE, dot=False, z=46))
    rx = dx + 950                                                  # the right column: 2x in, 2x out
    add(Txt("2× IN", rx, dy - 170, 190, t_dbl, rgb=ORANGE, align="left", track=0.05))
    add(Txt(f"${2 * F.P} = 2 × ${F.P}", rx, dy - 50, 100, t_dbl + 0.2, rgb=MUTE, align="left", track=0.06))
    add(Txt("2× OUT", rx, dy + 230, 190, t_dbl2 + 0.1, rgb=ORANGE, align="left", track=0.05))
    add(Txt(f"{Kf(F.AMOUNTS[600])} = 2 × {Kf(F.base)}", rx, dy + 350, 100, t_dbl2 + 0.3, rgb=MUTE, align="left", track=0.06))
    note(f"{F.ASSUMED.split(' · ')[0]}  ·  {F.EXAMPLE}  ·  WHITE: YOUR MONEY IN  ·  ORANGE: GROWTH", dx, dy + 760, L(25) - 0.2,
         max_w=3200)
    frame(L(25) + 0.45, dx - 20, dy + 10, SW, SH, rot=-0.2, strength=0.2, radius=2600, light=(x300, dy + 100))
    frame(t_str + 0.6, dx - 10, dy + 15, SW, SH, zoom=Z * 1.02, rot=-0.1, strength=0.2, radius=2800, light=(dx - 300, dy))
    frame(t_dbl2 + 0.4, dx + 0, dy + 20, SW, SH, zoom=Z * 1.035, rot=0.0, strength=0.2, radius=2600, light=(dx + 700, dy))
    frame(L(26) + 0.4, dx + 10, dy + 20, SW, SH, zoom=Z * 1.04, rot=0.1, strength=0.2, radius=2600, light=(x100 + 300, dy + 200))
    frame(t_500 + 0.3, dx + 20, dy + 25, SW, SH, zoom=Z * 1.05, rot=0.15, strength=0.2, radius=2600, light=(x500, dy + 50))
    frame(E(26) - 0.15, dx + 25, dy + 25, SW, SH, zoom=Z * 1.055, rot=0.2, strength=0.2, radius=2600, light=(x500, dy + 50))

    # ================================================================ E  raise it every year: line 27
    ex, ey = ctx.st(2, 4)
    head("WHAT GOES IN EACH MONTH, OVER 30 YEARS", ex - 1750, ey - 620, L(27) - 0.4, align="left")
    sx0, sx1 = ex - 1700, ex + 700
    h0 = 110
    t_raise, t_3, t_480 = W(27, "raise"), W(27, "three"), W(27, "four hundred")
    # row 1: the same $300 every month
    add(Txt(f"SAME ${F.P} A MONTH", sx0, ey - 440, 120, L(27) - 0.4, align="left", track=0.06))
    add(Strip(sx0, ey - 380, sx1, ey - 380 + h0, L(27) - 0.4, dur=0.5, dividers=F.YEARS, width=8))
    # row 2: raised 3 % every year (a step up each year)
    sb = ey + 400
    add(Words([("RAISED ", INK), (f"{F.RAISE * 100:.0f}%", ORANGE), (" A YEAR", INK)], sx0, ey + 20, 120, t_3 - 0.05, track=0.06))
    add(Strip(sx0, sb - h0 * max(F.RAISE_STEPS), sx1, sb, L(27) - 0.4, dash=(30, 22), width=7, t_out=t_raise + 0.3))   # waits
    add(StepStrip(sx0, sx1, sb, [h0 * k for k in F.RAISE_STEPS], t_raise + 0.05, dur=1.3))
    add(Ruler(sx0, sx1, sb + 10, L(27) - 0.4, ticks=[(sx0 + (y - 0.5) * (sx1 - sx0) / F.YEARS, "YEAR 1" if y == 1 else str(y))
                                                     for y in (1, 10, 20, 30)], size=90, dur=0.4))
    # results
    rx = sx1 + 260
    y1m = ey - 380 + h0 / 2
    add(Arrow((sx1 + 40, y1m), (rx - 60, y1m), L(27) - 0.2, dur=0.3, width=10, head=40, rgb=INK))
    add(Land(rx, y1m + 70, 200, F.base, L(27) - 0.2, fmt=Kf, align="left"))
    add(Txt(f"FROM {Kf(F.base_in)} IN", rx, y1m + 180, 95, L(27) - 0.1, rgb=MUTE, align="left", track=0.08))
    y2m = sb - h0 * max(F.RAISE_STEPS) * 0.6
    add(Arrow((sx1 + 40, y2m), (rx - 60, y2m), t_480 - 0.3, dur=0.3, width=12, head=46, rgb=ORANGE))
    add(Land(rx, y2m + 80, 240, F.stepup, t_480, fmt=Kf, rgb=ORANGE, align="left", spin_from=L(27) - 0.2))
    add(Txt(f"FROM {Kf(F.stepup_in)} IN", rx, y2m + 200, 95, t_480 + 0.2, rgb=MUTE, align="left", track=0.08))
    note(F.ASSUMED, ex - 150, ey + 760, L(27) - 0.2, max_w=3000)
    frame(L(27) + 0.45, ex - 140, ey + 10, SW, SH, rot=0.2, strength=0.2, radius=2600, light=(ex - 500, ey - 250))
    frame(W(27, "income") + 0.2, ex - 130, ey + 15, SW, SH, zoom=Z * 1.025, rot=0.1, strength=0.2, radius=2600, light=(ex - 500, ey + 250))
    frame(t_480 + 0.3, ex - 115, ey + 20, SW, SH, zoom=Z * 1.04, rot=-0.05, strength=0.2, radius=2600, light=(rx + 200, ey + 150))
    frame(E(27) - 0.15, ex - 110, ey + 20, SW, SH, zoom=Z * 1.05, rot=-0.1, strength=0.2, radius=2600, light=(rx + 200, ey + 150))

    # ================================================================ F  start with what you can; into the machine: line 28
    fx, fy = ctx.st(2, 5)
    head("LEVER 1 IN SHORT", fx - 1750, fy - 620, L(28) - 0.4, align="left")
    t_start, t_what, t_mach = W(28, "start"), W(28, "whatever"), W(28, "machine")
    add(Txt("START WITH WHAT YOU CAN", fx - 1750, fy - 300, 200, t_start - 0.1, align="left", track=0.05))
    add(Txt("RAISE IT WHEN YOUR INCOME RISES", fx - 1750, fy - 150, 110, t_start + 0.35, rgb=MUTE, align="left", track=0.07))
    gy = fy + 280                                                  # the little groove
    pts = [(fx - 1600 + i * 50, gy) for i in range(int(2850 / 50) + 1)]
    mini = Run(pts, [(t_what - 0.3, 0.0)], r0=130, r1=300, step=20, t_in=L(28) - 0.4)
    mini.z = 50
    mini.keys = [(t_what - 0.3, 0.0), (t_mach + 0.1, mini.length)]
    add(mini)

    def t_reach(x):
        """When the ball's front edge reaches x (searching the eased timetable)."""
        lo, hi = mini.keys[0][0], mini.keys[-1][0]
        for _ in range(40):
            mid = (lo + hi) / 2
            s_ = mini.s_at(mid)
            bx_, _, _, _ = mini.pos(s_)
            if bx_ + float(mini.r_at(s_)) * 0.5 < x:
                lo = mid
            else:
                hi = mid
        return hi
    bc, bg = 92, 5                                                 # little brick piles of deposit blocks ahead of the ball (3 x 3;
    for k, x in enumerate((fx - 950, fx - 350, fx + 250, fx + 850)):   # stage 3: were 3 x 2 of 72, too small next to the ball)
        tr = t_reach(x - 1.5 * bc)
        add(Blocks(x - 1.5 * bc - bg, gy + 1.5 * bc + bg, [(9, "white")], 3, bc, L(28) - 0.35 + 0.06 * k, gap=bg, appear=0.2,
                   t_out=tr - 0.1, sfx=False))
    add(Txt("YOUR DEPOSITS  ·  " + F.UNIT, fx - 550, gy + 290, 90, L(28) - 0.2, rgb=MUTE, track=0.08))
    add(Arrow((fx + 150, fy + 710), (fx + 1740, fy + 710), t_mach - 0.25, dur=0.5, width=16, head=80, rgb=ORANGE, sfx=True))
    frame(L(28) + 0.45, fx + 0, fy - 20, SW, SH, rot=-0.2, strength=0.2, radius=2600, light=(fx - 800, fy - 250))
    frame(t_what + 0.2, fx + 10, fy - 15, SW, SH, zoom=Z * 1.02, rot=-0.1, strength=0.2, radius=2800, light=(fx - 200, gy))
    frame(E(28) + 0.1, fx + 30, fy - 10, SW, SH, zoom=Z * 1.035, rot=0.05, strength=0.2, radius=2800, light=(fx + 800, gy))


def kit_print(key, x, y, w, t_in, rot=-1.5):
    """A photo lying flat on the snow (no pin)."""
    from engine import Print
    return Print(key, x, y, w, rot=rot, t_in=t_in, pin=False, border=0.03)
