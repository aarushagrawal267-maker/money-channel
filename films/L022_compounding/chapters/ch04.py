"""Chapter 4  LEVER 3: TIME  (lines 40-52).  Band 4 (y = 9000), the fourth stretch of the hill; read LEFT -> RIGHT.

Stations (ctx.st(4, k), k = 0..5 in visiting order: x = 0, 4600, 9200, 13800, 18400, 23000):
    A k=0  line 40      the tease of chapter 1 answered: the four small signs of ch1 D again (1 AMOUNT, 2 RATE, 4 LEAKS on the
                        board, TIME's slot dashed); the sign 3 · TIME plants on "time"; the other three sink back on "This";
                        ch1 D's orange tag ? ONE OF THESE IS THE MOST UNDERESTIMATED waits in the middle and slides under
                        TIME on "underestimate", an orange ring round TIME
    B k=1  lines 41-43  72 ÷ RATE ≈ YEARS TO DOUBLE (waits in ice; 72 lights on "seventy-two", RATE on "return", YEARS TO
                        DOUBLE on "double"); three rolled grooves (3% 7% 9%) on one 40-year ruler, a small snowball at year
                        0 on each; on each rate's word 72 ÷ r = lands, and a snowball of twice the AREA pops at every
                        doubling mark (72 / r years): 3% one (24 on "twenty-four"), 7% three (~10 on "ten"), 9% five (8 on
                        "eight")
    C k=2  lines 44-46  ONE DEPOSIT OF $10,000 AT AGE 25: five piles of blocks (10 a row: one row = the $10,000) on an age
                        ruler 25 ... 65, dashed until their word: $10,000 on "ten thousand", ≈ ×2 between the ages on
                        "doubles", $20K / $39K / $76K / $150K on their words; line 46: the top 74 blocks of the 65 pile turn
                        deep orange (LAST 10 YEARS +$73.6K) on "last decade", a navy bracket FIRST 30 YEARS +$66K on "first"
    D k=3  lines 47-48  $300 A MONTH TO AGE 65: three lanes on one age ruler, FROM 25 / 35 / 45; a snowball rolls down each
                        on "Start" (the ball's AREA = the balance at that age, `F.START_PATHS`; its groove widens with it)
                        and its figure lands as it arrives: $741K / $351K / $152K (deposits $144K / $108K / $72K IN): the
                        ball that starts ten years later is visibly smaller at 65
    E k=4  lines 49-50  IF YOU WAIT FROM 25 TO 35: WHAT IT SAVES: 36 white blocks, $36,000 on "thirty-six"; WHAT IT COSTS:
                        the 741-block pile (39 a row) whose top ten rows (390 blocks) melt to dashed ice, top down, on
                        "cuts": FROM 35 $351K on "half", −$391K on "four hundred"
    F k=5  lines 51-52  Maya's $494K (the hook's blocks, 20 a row) split by WHEN it went in: DEPOSITED AT 25-35, $24,000 IN ->
                        $260K (24 white on "first ten years", the growth on "end up"); 53% OF HER $494K on "half"; DEPOSITED
                        AT 35-65, $72,000 IN -> $234K on "final balance"; line 52: an orange ring round the 24 early white
                        blocks on "earliest", a row of snowballs doubling (×2 ×2 ×2) on "most doublings"; an orange arrow
                        out RIGHT to the bend (the turn: payoff sign TIME · 10 YEARS LATE = −$391K)
Every number comes from ctx.F (facts.py) and lands with ctx.Land (no roll) or waits as ? until its word.
Nothing here may be added after E(52) + 0.4; scene.py adds the turns.
"""
import math

import kit
from kit import Tag, Txt
from engine import PenMark

from items import (ICE, INK, MUTE, ORANGE, WHITE, Arrow, Ball, Block, Blocks, Groove, Lane, LitWords, Rule, Ruler, Shift, Sign,
                   Strip, Veil, Words)


def build(film, doc, ctx):
    L, E, W, S, F = ctx.L, ctx.E, ctx.W, ctx.S, ctx.F
    add, cam, frame, head, note, Land = ctx.add, ctx.cam, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731
    Kf = F.K
    dollars = lambda v: f"${v:,.0f}"                                                # noqa: E731
    A7 = F.ASSUMED.split(" · ")[0]                                                  # ASSUMED 7% A YEAR

    # ================================================================ A  the one people underestimate: line 40
    ax, ay = ctx.st(4, 0)
    t_time, t_this, t_und = W(40, "time"), W(40, "This"), W(40, "underestimate")
    t0 = L(40) - 0.6
    head("THE FOUR NUMBERS", ax - 1750, ay - 620, t0, align="left")
    sw_, sh_, pitch = 820, 430, 900
    sxs = [ax - 1.5 * pitch + k * pitch for k in range(4)]          # -1350 ... +1350: edges at x ± 1750
    sy = ay - 250
    names = ("AMOUNT", "RATE", "TIME", "LEAKS")                     # as on ch1 D's four signs
    for k in (0, 1, 3):
        add(Sign(sxs[k], sy, sw_, sh_, t0, num=k + 1, title=names[k], sfx=False))
    add(Strip(sxs[2] - sw_ / 2, sy - sh_ / 2, sxs[2] + sw_ / 2, sy + sh_ / 2, t0, dash=(28, 20), width=7, t_out=t_time - 0.15))
    add(Txt("3", sxs[2], sy + 55, 160, t0, rgb=ICE, t_out=t_time - 0.15))
    add(Sign(sxs[2], sy, sw_, sh_, t_time - 0.12, num=ctx.LEVER[4], title=names[2]))
    for xa_, xb_ in ((sxs[0], sxs[1]), (sxs[3], sxs[3])):            # the other three sink back into the snow
        add(Veil(ctx.snow, xa_ - sw_ / 2 - 70, sy - sh_ / 2 - 70, xb_ + sw_ / 2 + 90, sy + sh_ / 2 + 110, t_this - 0.1, strength=0.6))
    # chapter 1's open question waits in the middle, then slides under TIME
    ty = sy + sh_ / 2 + 175
    tag = Tag("?  ONE OF THESE IS THE MOST UNDERESTIMATED", sxs[2], ty, 110, t0, rgb=ORANGE)
    add(Shift(tag, a=(ax - sxs[2], 0), b=(0, 0), t0=t_und - 0.35, dur=0.6))
    add(PenMark("ellipse", sxs[2], sy + 10, sw_ + 260, sh_ + 230, t_in=t_und + 0.15, dur=0.5, width=16, seed=11, rgb=ORANGE))
    note("YOUR MONEY IS THE SNOWBALL  ·  THE HILL IS TIME", ax, ay + 470, t0 + 0.2)
    ah = 1180                                                       # the block framed: header .. note (no lower half here)
    frame(L(40) + 0.5, ax - 10, ay - 95, SW, ah, rot=-0.2, strength=0.18, radius=3200)
    frame(t_this + 0.1, ax + 0, ay - 95, SW, ah, zoom=Z * 1.02, rot=-0.1, strength=0.2, radius=2600, light=(sxs[2], sy + 100))
    frame(t_und + 0.45, ax + 25, ay - 90, SW, ah, zoom=Z * 1.04, rot=0.05, strength=0.2, radius=2300, light=(sxs[2], sy + 150))
    frame(E(40) - 0.15, ax + 35, ay - 90, SW, ah, zoom=Z * 1.05, rot=0.15, strength=0.2, radius=2300, light=(sxs[2], sy + 150))

    # ================================================================ B  the Rule of 72: lines 41-43
    bx, by = ctx.st(4, 1)
    t41 = L(41)
    head("THE DOUBLING SHORTCUT", bx - 1750, by - 620, t41 - 0.4, align="left")
    head("EACH BALL: TWICE THE ONE BEFORE", bx + 1750, by - 620, t41 - 0.3, size=95, align="right")
    for k_, part in enumerate(F.RATES_NOTE.split(" · ")):
        note(part, bx - 1750, by + 640 + 95 * k_, t41 - 0.3, align="left")
    t72, t_ret, t_dbl = W(41, "seventy-two"), W(42, "return"), W(42, "double")
    add(LitWords([dict(text="72", t=t72, rgb=ORANGE), dict(text="  ÷  ", rgb=MUTE), dict(text="RATE", t=t_ret),
                  dict(text="  ≈  ", rgb=MUTE), dict(text="YEARS TO DOUBLE", t=t_dbl)], bx, by - 330, 230, t41 - 0.5, max_w=3400))
    x0r, x1r = bx - 650, bx + 1550                                  # year 0 .. 40 (the 40 years from 25 to 65)
    yx = lambda y: x0r + (x1r - x0r) * y / F.HORIZON                # noqa: E731
    r0 = 28.0
    words43 = {3: (W(43, "three"), W(43, "twenty-four")), 7: (W(43, "seven"), W(43, "ten")), 9: (W(43, "nine"), W(43, "eight"))}
    rows = [(3, by - 120), (7, by + 150), (9, by + 420)]
    lab_x = bx - 1500
    for rate, y in rows:
        t_r, t_v = words43[rate]
        add(Groove(x0r, x1r, y, t41 - 0.4, w=40, dur=0.6))
        add(Ball(x0r, y, r0, t41 - 0.3, sfx=False))
        add(Txt(f"{rate}%", bx - 1750, y + 55, 160, t41 - 0.4, align="left", track=0.03))
        d = F.DOUBLE_72[rate]
        eq = "=" if abs(d - round(d)) < 1e-9 else "≈"
        lhs = f"72 ÷ {rate} {eq} "
        add(Txt(lhs, lab_x, y + 45, 115, t_r - 0.05, rgb=MUTE, align="left", track=0.05))
        add(Land(lab_x + tw(lhs, 115, 0.05) + 10, y + 55, 165, d, t_v, fmt=lambda v: f"{v:.0f}", rgb=ORANGE, align="left",
                 spin_from=t_r))
        marks = F.DOUBLE_MARKS[rate]
        step = 0.22 if len(marks) <= 3 else 0.12
        t_b = t_v - 0.1 if len(marks) == 1 else (t_v - 0.12 if rate == 7 else t_v - 0.35)
        for k, yrs in enumerate(marks, 1):
            add(Ball(yx(yrs), y, r0 * 2 ** (k / 2), t_b + step * (k - 1), sfx=(k == 1)))   # twice the area at each doubling
    add(Ruler(x0r, x1r, by + 620, t41 - 0.4, ticks=[(yx(y), "YEAR 0" if y == 0 else str(y)) for y in (0, 10, 20, 30, 40)],
              minor=[yx(y) for y in range(0, 41, 5)], size=85, dur=0.5))
    frame(L(41) + 0.45, bx - 10, by - 30, SW, SH, rot=0.2, strength=0.18, radius=3000, light=(bx - 300, by - 330))
    frame(t_ret + 0.2, bx + 0, by - 25, SW, SH, zoom=Z * 1.02, rot=0.1, strength=0.18, radius=3000, light=(bx, by - 330))
    frame(t_dbl + 0.3, bx + 5, by - 20, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.2, radius=2800, light=(bx + 500, by - 250))
    frame(words43[3][1] + 0.1, bx + 10, by - 15, SW, SH, zoom=Z * 1.035, rot=-0.1, strength=0.2, radius=2600, light=(bx, rows[0][1]))
    frame(words43[7][1] + 0.2, bx + 15, by - 10, SW, SH, zoom=Z * 1.04, rot=-0.15, strength=0.2, radius=2600, light=(bx + 200, rows[1][1]))
    frame(E(43) - 0.15, bx + 20, by - 5, SW, SH, zoom=Z * 1.05, rot=-0.25, strength=0.2, radius=2700, light=(bx + 400, rows[2][1]))

    # ================================================================ C  $10,000 once at 25, doubling each decade: lines 44-46
    cx, cy = ctx.st(4, 2)
    t44 = L(44)
    head(f"ONE DEPOSIT OF {dollars(F.L0)} AT AGE 25  ·  NOTHING ADDED", cx - 1750, cy - 620, t44 - 0.4, align="left")
    t_seven = W(44, "seven")
    add(Txt(f"{A7}", cx + 1750, cy - 620, 110, t_seven - 0.05, rgb=ORANGE, align="right", track=0.07))
    cols, cell, gap = 10, 40, 6                                     # 10 a row: one row = the $10,000
    pit = cell + gap
    pw = cols * pit - gap
    base = cy + 400
    pxs = [cx - 1540 + i * 600 for i in range(5)]                   # pile centres at ages 25, 35, 45, 55, 65
    counts = [F.L0 // F.BLOCK + sum(F.DECADE_BLOCKS[:k]) for k in range(5)]                 # 10, 20, 39, 76, 150
    vals = [F.L0, F.d35, F.d45, F.d55, F.d65]
    t_pile = [W(44, "ten"), W(45, "twenty"), W(45, "thirty-nine"), W(45, "seventy-six"), W(45, "one hundred")]
    t_last, t_first, t_comb = W(46, "last"), W(46, "first"), W(46, "combined")
    gfrom = t44 - 0.4
    add(Ruler(pxs[0] - pw / 2 - 60, pxs[4] + pw / 2 + 60, base + 14, gfrom, size=100, dur=0.5,
              ticks=[(x, f"AGE {a}" if a == 25 else str(a)) for x, a in zip(pxs, F.DECADE_AGES)]))
    tops = []
    for i, (x, n, v, t) in enumerate(zip(pxs, counts, vals, t_pile)):
        steps = [dict(t=t_last - 0.1, a=counts[3], b=n, state="hot", dur=0.5)] if i == 4 else ()
        b = add(Blocks(x - pw / 2, base, [(F.L0 // F.BLOCK, "white"), (n - F.L0 // F.BLOCK, "orange")], cols, cell, t - 0.25,
                       gap=gap, appear=0.15 + 0.45 * n / 150, steps=steps, ghost=True, ghost_from=gfrom, sfx=(i in (0, 4))))
        tops.append(b.top_y())
        add(Land(x, b.top_y() - 50, 140, v, t, fmt=(dollars if i == 0 else Kf), rgb=(ORANGE if i == 4 else INK), spin_from=gfrom))
    t_dbls = W(44, "doubles")
    for i in range(4):
        add(Txt("≈ ×2", (pxs[i] + pxs[i + 1]) / 2, base + 14 + 135, 100, t_dbls - 0.05 + 0.12 * i, rgb=ORANGE, track=0.04))
    # line 46: the last decade vs the first three
    x65 = pxs[4] + pw / 2
    yb = lambda n: base - (n / cols) * pit                          # noqa: E731  (height of n blocks in a 10-a-row pile)
    rx_ = x65 + 50
    add(Rule((rx_, tops[4] + 2), (rx_, yb(counts[3]) - 4), t_last - 0.05, dur=0.35, width=16, rgb=ORANGE, sfx=True))
    add(Rule((rx_, yb(counts[3]) + 4), (rx_, yb(F.L0 // F.BLOCK) - 2), t_first - 0.1, dur=0.35, width=14, rgb=INK))
    lx = rx_ + 60
    ym1 = (tops[4] + yb(counts[3])) / 2
    ym2 = (yb(counts[3]) + yb(F.L0 // F.BLOCK)) / 2
    add(Land(lx, ym1 + 20, 150, F.gains[3], t_last + 0.15, fmt=lambda v: f"+${v / 1e3:.1f}K", rgb=ORANGE, align="left"))
    add(Txt("LAST 10 YEARS", lx, ym1 + 125, 95, t_last + 0.3, rgb=MUTE, align="left", track=0.06))
    add(Land(lx, ym2 + 20, 150, sum(F.gains[:3]), t_comb - 0.05, fmt=lambda v: "+" + Kf(v), align="left", spin_from=t_first))
    add(Txt("FIRST 30 YEARS", lx, ym2 + 125, 95, t_first + 0.1, rgb=MUTE, align="left", track=0.06))
    note(F.UNIT + "  ·  WHITE: THE $10,000  ·  ORANGE: GROWTH", cx, cy + 760, t44 - 0.2, max_w=3200)
    frame(L(44) + 0.45, cx - 30, cy + 5, SW, SH, rot=0.2, strength=0.2, radius=2800, light=(pxs[0] + 300, cy + 150))
    frame(t_seven + 0.2, cx - 25, cy + 5, SW, SH, zoom=Z * 1.02, rot=0.1, strength=0.2, radius=2800, light=(cx - 600, cy + 300))
    frame(t_pile[1] + 0.2, cx - 15, cy + 10, SW, SH, zoom=Z * 1.025, rot=0.0, strength=0.2, radius=2700, light=(pxs[1], cy + 200))
    frame(t_pile[2] + 0.3, cx - 5, cy + 10, SW, SH, zoom=Z * 1.03, rot=-0.05, strength=0.2, radius=2700, light=(pxs[2], cy + 150))
    frame(t_pile[3] + 0.3, cx + 5, cy + 10, SW, SH, zoom=Z * 1.035, rot=-0.1, strength=0.2, radius=2700, light=(pxs[3], cy + 100))
    frame(t_pile[4] + 0.4, cx + 15, cy + 10, SW, SH, zoom=Z * 1.04, rot=-0.15, strength=0.2, radius=2700, light=(pxs[4], cy))
    frame(L(46) + 0.3, cx + 25, cy + 10, SW, SH, zoom=Z * 1.05, rot=-0.2, strength=0.2, radius=2500, light=(x65 + 300, cy - 50))
    frame(E(46) - 0.15, cx + 30, cy + 10, SW, SH, zoom=Z * 1.055, rot=-0.25, strength=0.2, radius=2500, light=(x65 + 300, cy + 100))

    # ================================================================ D  start at 25, 35 or 45: lines 47-48
    dx, dy = ctx.st(4, 3)
    t47 = L(47)
    head(f"${F.P} EVERY MONTH TO AGE 65  ·  {A7}", dx - 1750, dy - 620, t47 - 0.4, align="left")
    xa = lambda age: dx - 1300 + (age - 25) * 60.0                  # noqa: E731  age 25 .. 65 -> 2400 px
    ry = dy + 470
    add(Ruler(xa(25) - 60, xa(65) + 60, ry, t47 - 0.4, ticks=[(xa(a), f"AGE {a}" if a == 25 else str(a)) for a in F.DECADE_AGES],
              minor=[xa(a) for a in range(25, 66, 5)], size=100, dur=0.5))
    rmax = 150.0                                                    # the start-at-25 ball at 65; AREA = the balance
    lane_y = {25: dy - 330, 35: dy - 20, 45: dy + 270}
    times = {25: (W(47, "start"), W(47, "seven hundred")), 35: (W(48, "start"), W(48, "three hundred")),
             45: (W(48, "start", nth=1), W(48, "one hundred"))}
    vx = xa(65) + rmax + 60
    for a in (25, 35, 45):
        y = lane_y[a]
        ts, tv = times[a]
        pv = F.START_PATHS[a]
        pts = [(xa(age), y) for age in range(a, 66)]
        r_tab = [((age - a) * 60.0, max(22.0, rmax * math.sqrt(pv[age - 25] / F.s25))) for age in range(a, 66)]
        lane = Lane(pts, [(ts - 0.05, 0.0), (tv - 0.05, (65 - a) * 60.0)], r_tab, t_in=t47 - 0.4)
        add(Groove(xa(a), xa(65), y, t47 - 0.4, w=44, dash=(26, 18), t_out=tv))
        add(lane)
        add(Txt(f"FROM {a}", xa(a) - 50, y + 40, 110, t47 - 0.4, align="right", track=0.06))
        add(Land(vx, y + 55, 170, F.START_END[a], tv, fmt=Kf, rgb=(ORANGE if a == 25 else INK), align="left", spin_from=t47 - 0.4))
        add(Txt(f"{Kf(F.START_IN[a])} IN", vx, y + 160, 90, tv + 0.2, rgb=MUTE, align="left", track=0.07))
    note(f"THE BALL'S AREA = THE BALANCE  ·  {F.EXAMPLE}  ·  NO FEES, NO TAXES", dx, dy + 760, t47 - 0.2, max_w=3200)
    frame(L(47) + 0.45, dx - 20, dy - 10, SW, SH, rot=-0.2, strength=0.2, radius=2800, light=(dx - 500, lane_y[25]))
    frame(times[25][0] + 0.3, dx - 15, dy - 5, SW, SH, zoom=Z * 1.02, rot=-0.1, strength=0.2, radius=2800, light=(dx, lane_y[25]))
    frame(times[25][1] + 0.3, dx - 5, dy + 0, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.2, radius=2700, light=(vx, lane_y[25]))
    frame(times[35][0] + 0.3, dx + 5, dy + 5, SW, SH, zoom=Z * 1.035, rot=0.1, strength=0.2, radius=2700, light=(dx + 300, lane_y[35]))
    frame(times[45][0] + 0.3, dx + 15, dy + 10, SW, SH, zoom=Z * 1.045, rot=0.2, strength=0.2, radius=2700, light=(dx + 500, lane_y[45]))
    frame(E(48) - 0.15, dx + 20, dy + 10, SW, SH, zoom=Z * 1.05, rot=0.25, strength=0.2, radius=2900, light=(dx + 600, dy))

    # ================================================================ E  ten years of waiting: lines 49-50
    ex, ey = ctx.st(4, 4)
    t49 = L(49)
    head("IF YOU WAIT FROM 25 TO 35", ex - 1750, ey - 620, t49 - 0.4, align="left")
    cell, gap = 30, 5                                               # one scale for both piles
    pit = cell + gap
    t_36, t_cuts, t_half, t_400 = W(49, "thirty-six"), W(50, "cuts"), W(50, "half"), W(50, "four hundred")
    # left: what waiting saves
    lx0, lb = ex - 1700, ey - 40                                    # its top level with the big pile's top
    add(Txt("WHAT IT SAVES", lx0, ey - 320, 100, t49 - 0.4, rgb=MUTE, align="left", track=0.08))
    add(Blocks(lx0, lb, [(F.WAIT_SAVED_BLOCKS, "white")], 6, cell, t_36 - 0.3, gap=gap, appear=0.3, ghost=True, ghost_from=t49 - 0.4))
    add(Land(lx0, ey + 130, 170, F.START_IN[25] - F.START_IN[35], t_36, fmt=dollars, align="left", spin_from=t49 - 0.4))
    add(Txt("LESS PUT IN", lx0, ey + 240, 100, t_36 + 0.2, rgb=MUTE, align="left", track=0.08))
    # right: what it costs: the start-at-25 pile, its top ten rows melt
    cols = 39
    assert F.S25_BLOCKS % cols == 0 and F.S35_BLOCKS % cols == 0           # 19 rows -> 9 rows: whole rows melt
    rx0, rb = ex - 700, ey + 420
    pile = add(Blocks(rx0, rb, [(F.START_IN[25] // F.BLOCK, "white"), (F.S25_BLOCKS - F.START_IN[25] // F.BLOCK, "orange")], cols,
                      cell, t49 - 0.35, gap=gap, appear=0.5,
                      steps=[dict(t=t_cuts - 0.05, a=F.S35_BLOCKS, b=F.S25_BLOCKS, state="melt", dur=1.4, order="rev")]))
    ptop = pile.top_y()
    y351 = rb - F.S35_BLOCKS // cols * pit + gap
    pr = rx0 + cols * pit - gap
    add(Txt("WHAT IT COSTS", rx0, ptop - 75, 100, t49 - 0.4, rgb=MUTE, align="left", track=0.08))
    add(Rule((pr + 40, ptop + 4), (pr + 40, y351 - 8), t_cuts, dur=0.5, width=12, rgb=ICE, dash=(26, 18)))
    add(Rule((pr + 40, y351 + 8), (pr + 40, rb - 4), t_half - 0.1, dur=0.35, width=12, rgb=INK))
    lx = pr + 100
    add(Txt("FROM 25", lx, ey - 300, 95, t49 - 0.3, rgb=MUTE, align="left", track=0.08))
    add(Land(lx, ey - 180, 150, F.s25, t49 - 0.3, fmt=Kf, align="left"))
    add(Land(lx, ey + 60, 240, F.s25 - F.s35, t_400, fmt=lambda v: "−" + Kf(v), rgb=ORANGE, align="left", spin_from=t_cuts + 0.2))
    add(Txt("FROM 35", lx, ey + 200, 95, t_half, rgb=MUTE, align="left", track=0.08))
    add(Land(lx, ey + 330, 150, F.s35, t_half, fmt=Kf, align="left"))
    note(F.UNIT + "  ·  WHITE: PUT IN  ·  ORANGE: GROWTH  ·  DASHED: LOST BY WAITING", ex, ey + 760, t49 - 0.2, max_w=3300)
    frame(L(49) + 0.45, ex - 20, ey - 10, SW, SH, rot=0.2, strength=0.2, radius=2800, light=(ex - 1100, ey + 100))
    frame(t_36 + 0.3, ex - 15, ey - 5, SW, SH, zoom=Z * 1.02, rot=0.1, strength=0.2, radius=2500, light=(ex - 1300, ey + 150))
    frame(L(50) + 0.3, ex - 5, ey + 0, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.2, radius=2700, light=(ex, ey))
    frame(t_half + 0.2, ex + 5, ey + 5, SW, SH, zoom=Z * 1.04, rot=-0.1, strength=0.2, radius=2700, light=(ex + 400, ey))
    frame(t_400 + 0.3, ex + 15, ey + 5, SW, SH, zoom=Z * 1.05, rot=-0.2, strength=0.2, radius=2600, light=(lx + 200, ey))
    frame(E(50) - 0.15, ex + 20, ey + 5, SW, SH, zoom=Z * 1.055, rot=-0.25, strength=0.2, radius=2600, light=(lx + 200, ey))

    # ================================================================ F  Maya's earliest dollars: lines 51-52
    fx, fy = ctx.st(4, 5)
    t51 = L(51)
    head(f"MAYA'S {Kf(F.maya)} AT 65, BY WHEN IT WENT IN", fx - 1750, fy - 620, t51 - 0.4, align="left")
    cols, cell, gap = 20, 36, 6                                     # the hook's blocks (ch1 A): same scale
    pit = cell + gap
    pw = cols * pit - gap
    base = fy + 330
    ms = F.MAYA_SPLIT
    e_w, l_w = ms["early_in"] // F.BLOCK, ms["late_in"] // F.BLOCK
    t_first10, t_24, t_end, t_hlf, t_fin = W(51, "first"), W(51, "twenty-four"), W(51, "end"), W(51, "half"), W(51, "final")
    x1, x2 = fx - 1720, fx - 760
    gfrom = t51 - 0.4
    p1 = add(Blocks(x1, base, [(e_w, "white"), (ms["early"] - e_w, "orange")], cols, cell, t_first10 - 0.1, gap=gap,
                    waves=[(0, e_w, t_first10 - 0.1, 0.3), (e_w, ms["early"], t_end - 0.1, 0.7)]))
    p2 = add(Blocks(x2, base, [(l_w, "white"), (ms["late"] - l_w, "orange")], cols, cell, t_fin - 0.35, gap=gap, appear=0.6))
    for p_, t_ in ((p1, t_end + 0.5), (p2, t_fin + 0.2)):           # dashed slots wait (not block ghosts: the early white
        top_ = p_.y - math.ceil(p_.n / cols) * pit + gap            # blocks must stand out on their word)
        add(Block(p_.x - 16, top_ - 16, p_.x + pw + 16, base + 6, gfrom, rgb=ICE, dash=(26, 18), width=7, radius=8, z=5, t_out=t_))
    add(Rule((x1 - 40, base + 12), (x2 + pw + 40, base + 12), gfrom, dur=0.4, width=10, rgb=INK))
    add(Land(x1 + pw / 2, p1.top_y() - 50, 170, F.maya_first10, t_end + 0.5, fmt=Kf, rgb=ORANGE, spin_from=gfrom))
    add(Land(x2 + pw / 2, p2.top_y() - 50, 170, F.maya_rest, t_fin + 0.2, fmt=Kf, spin_from=gfrom))
    add(Txt("DEPOSITED AT 25-35", x1 + pw / 2, base + 140, 105, gfrom, track=0.06))
    add(Txt("DEPOSITED AT 35-65", x2 + pw / 2, base + 140, 105, gfrom, track=0.06))
    add(Land(x1 + pw / 2, base + 250, 100, ms["early_in"], t_24, fmt=lambda v: f"${v:,.0f} IN", rgb=MUTE, spin_from=gfrom))
    add(Land(x2 + pw / 2, base + 250, 100, ms["late_in"], t_fin, fmt=lambda v: f"${v:,.0f} IN", rgb=MUTE, spin_from=gfrom))
    # right column: more than half; the doublings
    rc = fx + 420
    add(Land(rc, fy - 230, 280, F.maya_first10 / F.maya * 100, t_hlf, fmt=lambda v: f"{v:.0f}%", rgb=ORANGE, align="left",
             spin_from=gfrom))
    add(Txt(f"OF HER {Kf(F.maya)}", rc, fy - 100, 110, t_hlf + 0.2, rgb=MUTE, align="left", track=0.07))
    t_early, t_dbls = W(52, "earliest"), W(52, "doublings")
    add(PenMark("ellipse", x1 + pw / 2, base - pit, pw + 90, 2 * pit + 100, t_in=t_early + 0.05, dur=0.45, width=14, seed=5,
                rgb=ORANGE))
    rr = [60 * 2 ** (k / 2) for k in range(4)]                       # twice the area each time
    bxs, xcur = [], rc + 60
    for r in rr:
        bxs.append(xcur + r); xcur += 2 * r + 110
    by_ = fy + 300
    t_b0 = t_dbls - 0.45
    add(Groove(bxs[0] - rr[0], bxs[-1] + rr[-1] * 0.6, by_ + 40, t_b0 - 0.2, w=50, dur=0.4))
    for k, (x, r) in enumerate(zip(bxs, rr)):
        add(Ball(x, by_ + 40 - r * 0.15, r, t_b0 + 0.16 * k, sfx=(k == 0)))
        if k:
            add(Txt("×2", (bxs[k - 1] + rr[k - 1] + x - r) / 2, by_ + 75, 95, t_b0 + 0.16 * k + 0.05, rgb=ORANGE, track=0.02))
    add(Arrow((fx + 260, fy + 640), (fx + 1740, fy + 640), t_dbls + 0.1, dur=0.5, width=16, head=80, rgb=ORANGE, sfx=True))
    note(F.UNIT + "  ·  " + F.EXAMPLE, fx - 760, fy + 760, t51 - 0.2)
    frame(L(51) + 0.45, fx - 20, fy + 0, SW, SH, rot=-0.2, strength=0.2, radius=2800, light=(fx - 900, fy + 100))
    frame(t_first10 + 0.3, fx - 15, fy + 0, SW, SH, zoom=Z * 1.02, rot=-0.1, strength=0.2, radius=2500, light=(x1 + pw / 2, base - 80))
    frame(t_end + 0.3, fx - 5, fy + 5, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.2, radius=2600, light=(x1 + pw / 2, fy))
    frame(t_hlf + 0.3, fx + 5, fy + 5, SW, SH, zoom=Z * 1.04, rot=0.1, strength=0.2, radius=2800, light=(fx, fy - 100))
    frame(L(52) + 0.4, fx + 10, fy + 5, SW, SH, zoom=Z * 1.045, rot=0.15, strength=0.2, radius=2600, light=(x1 + pw / 2, base - 100))
    frame(t_dbls - 0.3, fx + 20, fy + 10, SW, SH, zoom=Z * 1.05, rot=0.2, strength=0.2, radius=2800, light=(fx + 900, fy + 300))
    frame(E(52) + 0.1, fx + 25, fy + 10, SW, SH, zoom=Z * 1.055, rot=0.25, strength=0.2, radius=2800, light=(fx + 900, fy + 400))
