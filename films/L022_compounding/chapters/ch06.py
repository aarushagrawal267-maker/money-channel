"""Chapter 6  WHICH LEVER WINS + WHAT TO DO  (lines 67-78).  Band 6 (y = 15000), the last stretch of the hill; read LEFT -> RIGHT.

Stations (ctx.st(6, k), k = 0..5 in visiting order: x = 0, 4600, 9200, 13800, 18400, 23000):
    A k=0  line 67      the starting point: the BASE CASE card of ch2 B again ($300 A MONTH, 30 YEARS, AGE 35 TO 65, 7% A YEAR
                        ASSUMED) and ch2 C's pile at its scale (27 a row, cell 54: 108 white + 243 orange), popping in on
                        "base case"; $351K lands on "three hundred"
    B k=1  lines 68-72a CHANGE ONE LEVER, KEEP THE REST: five bars on one scale ($741K = 2010 px; white = put in, orange =
                        growth), the BASE CASE bar ($351K) as reference with a dashed line at its end; each change on its line,
                        with its lever disc: 2 RATE 9% A YEAR $511K, 1 AMOUNT $600 A MONTH $702K, 3 TIME FROM AGE 25 $741K (the
                        longest), 4 LEAKS 1% A YEAR IN FEES $292K (the part lost to the fee ice-hatched); on "Time wins" an
                        orange ring round the TIME row's end
    C k=2  lines 72b-73 TIME VS AMOUNT: what each win costs in EXTRA deposits (ch4 E's blocks: cell 30): 36 white blocks
                        (+$36,000 IN) on "thirty-six" vs 108 (+$108,000 IN) on "one hundred and eight"; VALUE AT 65 $741K vs
                        $702K; rings: the 36 blocks on "extra years", $741K on "bigger"
    D k=3  lines 74-75  THE FOUR NUMBERS (ch4 A's row of signs, 820 x 430): tags RAISE IT on "raise", SHRINK THEM on "shrink",
                        RISK + LUCK on "risk"; line 75: the other three sink back on "time", an orange ring round TIME; under
                        the row a lane on an age ruler 25 ... 65 where a ball rolls and the groove behind it melts to dashed
                        ice (`FadeTrack`), GONE IF UNUSED on "disappears"
    E k=4  line 76      the hook again: SAME $96,000 IN; Sam's and Maya's piles at the hook's scale (20 a row, cell 36);
                        MAYA $200 A MONTH · FROM AGE 25 (underlined on "early" and "small"), SAM $400 A MONTH · FROM AGE 45;
                        tags SMALL · EARLY on "Small", BIG · LATE on "big"; Maya's $494K ringed on "beat"
    F k=5  lines 77-78  three cards, each with its lever's disc: 1 AUTOMATE (P02, AUTO-TRANSFER on "transfer", ON PAYDAY on
                        "payday", a step strip UP WITH EACH PAY RISE on "raised"); 4 COSTS (a snowball loses its 17% wedge on
                        "costs": THE 1% FEE, 30 YEARS −$58K); 4 REAL TERMS ($351K ON PAPER, the 351-block pile, its top 206
                        melt on "buy": $145K WHAT IT BUYS, ringed; the paper figure sinks back on "not")
    then        the camera pulls out to the right zone and lands ON the chapter's payoff sign (WHICH LEVER WINS · TIME,
                planted by scene.py at E(78) + 0.1) with ctx.P_END at 59 % across (zoom 0.345): ctx.end_cam; finale.py
                takes over from there (the end screen: the right 40 % stays plain snow).
Every number comes from ctx.F (facts.py) and lands with ctx.Land (no roll) or waits as ? until its word.
"""
import kit
from kit import Tag, Txt
from engine import PenMark

from items import (ICE, INK, MUTE, ORANGE, ORANGE_FILL, SIGN, WHITE, Block, Blocks, Disc, FadeTrack, Hatch, MeltBall, Panel,
                   Rule, Ruler, Sign, StepStrip, Strip, Veil, Words)


def kit_print(key, x, y, w, t_in, rot=-1.5):
    """A photo lying flat on the snow (no pin)."""
    from engine import Print
    pr = Print(key, x, y, w, rot=rot, t_in=t_in, pin=False, border=0.03)
    pr.z = 40                                                       # above the card it lies on (Panel z 15)
    return pr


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
    NAME = {1: "AMOUNT", 2: "RATE", 3: "TIME", 4: "LEAKS"}                          # the lever numbers (ch1 D, ch2 A)

    # ================================================================ A  the starting point: line 67
    ax, ay = ctx.st(6, 0)
    t0a = L(67) - 0.6
    t_base, t_about, t_351 = W(67, "base"), W(67, "about"), W(67, "three hundred")
    head("THE TEST  ·  THE STARTING POINT", ax - 1750, ay - 620, t0a, align="left")
    cxp, cyp = ax - 880, ay + 40                                    # ch2 B's card, the same size
    add(Panel(cxp, cyp, 1700, 780, t0a, sfx=False))
    add(Txt("BASE CASE", cxp, cyp - 260, 95, t0a + 0.1, rgb=MUTE, track=0.12))
    add(PenMark("underline", cxp, cyp - 225, tw("BASE CASE", 95, 0.12) + 60, 12, t_in=t_base + 0.05, dur=0.4, width=12, seed=7,
                rgb=ORANGE))
    colx = (cxp - 560, cxp, cxp + 560)
    for x in (colx[0] + 280, colx[1] + 280):
        add(Rule((x, cyp - 170), (x, cyp + 260), t0a + 0.1, dur=0.3, width=5, rgb=ICE))
    add(Land(colx[0], cyp + 60, 230, F.P, t0a + 0.1, fmt=dollars))
    add(Land(colx[1], cyp + 60, 230, F.YEARS, t0a + 0.1, fmt=lambda v: f"{v:.0f}"))
    add(Land(colx[2], cyp + 60, 230, F.R * 100, t0a + 0.1, fmt=lambda v: f"{v:.0f}%", rgb=ORANGE))
    add(Txt("A MONTH", colx[0], cyp + 190, 95, t0a + 0.1, rgb=MUTE, track=0.08))
    add(Txt("YEARS", colx[1], cyp + 190, 95, t0a + 0.1, rgb=MUTE, track=0.08))
    add(Txt("A YEAR", colx[2], cyp + 190, 95, t0a + 0.1, rgb=MUTE, track=0.08))
    add(Txt("AGE 35 TO 65", colx[1], cyp + 300, 90, t0a + 0.1, rgb=MUTE, track=0.08))
    add(Txt("ASSUMED", colx[2], cyp + 300, 90, t0a + 0.1, rgb=ORANGE, track=0.12))
    # ch2 C's pile, the same scale: 27 a row, cell 54
    cols, cell, gap = 27, 54, 9
    pit = cell + gap
    pw = cols * pit - gap
    x0p, basep = ax + 60, ay + 480
    n_in, n_all = F.BASE_IN_BLOCKS, F.BASE_BLOCKS
    pile = add(Blocks(x0p, basep, [(n_in, "white"), (n_all - n_in, "orange")], cols, cell, t_base + 0.05, gap=gap, appear=0.4,
                      ghost=True, ghost_from=t0a, waves=[(0, n_in, t_base + 0.05, 0.3), (n_in, n_all, t_about - 0.1, 0.5)]))
    add(Rule((x0p - 50, basep + 14), (x0p + pw + 50, basep + 14), t0a, dur=0.4, width=10, rgb=INK))
    add(Land(x0p + pw / 2, pile.top_y() - 60, 230, F.base, t_351, fmt=Kf, rgb=ORANGE, spin_from=t0a))
    note(f"{F.UNIT}  ·  WHITE: PUT IN  ·  ORANGE: GROWTH  ·  {F.MONTHLY_NOTE}", ax, ay + 760, t0a, max_w=3400)
    frame(L(67) + 0.45, ax - 10, ay + 0, SW, SH, rot=0.2, strength=0.2, radius=2600, light=(cxp, cyp))
    frame(t_base + 0.2, ax - 5, ay + 0, SW, SH, zoom=Z * 1.02, rot=0.1, strength=0.2, radius=2600, light=(cxp + 300, cyp))
    frame(t_351 + 0.3, ax + 5, ay + 5, SW, SH, zoom=Z * 1.035, rot=-0.05, strength=0.2, radius=2600, light=(x0p + pw / 2, ay))
    frame(E(67) - 0.15, ax + 10, ay + 5, SW, SH, zoom=Z * 1.04, rot=-0.15, strength=0.2, radius=2700, light=(x0p + pw / 2, ay - 100))

    # ================================================================ B  one lever at a time: lines 68-71 (+ "Time wins")
    bx, by = ctx.st(6, 1)
    t0b = L(68) - 0.45
    head("CHANGE ONE LEVER, KEEP THE REST  ·  VALUE AT 65", bx - 1750, by - 620, t0b, align="left")
    x0, xmax = bx - 760, bx + 1250
    sc = (xmax - x0) / F.s25                                        # $741K -> 2010 px: one scale for all five bars
    bh = 130
    ys = [by - 430 + 240 * i for i in range(5)]
    xb_base = x0 + F.base * sc
    lab_x, disc_x = bx - 1610, bx - 1695
    # the base case: the reference (just said)
    add(Words([("BASE CASE", INK)], lab_x, ys[0] + 38, 105, t0b))
    add(Strip(x0, ys[0] - bh / 2, x0 + F.base_in * sc, ys[0] + bh / 2, t0b, dur=0.3, width=7, sfx=False))
    add(Block(x0 + F.base_in * sc + 4, ys[0] - bh / 2 + 4, xb_base, ys[0] + bh / 2 - 4, t0b + 0.1, dur=0.4, rgb=ORANGE_FILL, radius=4))
    add(Block(x0, ys[0] - bh / 2, xmax, ys[0] + bh / 2, t0b, rgb=ICE, dash=(26, 18), width=7, radius=6, z=5))
    add(Land(xmax + 50, ys[0] + 52, 150, F.base, t0b, fmt=Kf, align="left"))
    add(Rule((xb_base, ys[0] + bh / 2 + 20), (xb_base, ys[4] + bh / 2 + 30), t0b + 0.2, dur=0.5, width=8, rgb=ICE, dash=(24, 16)))
    words = {2: (W(68, "Two"), W(68, "five")), 1: (W(69, "Double"), W(69, "seven")), 3: (W(70, "Start"), W(70, "seven")),
             4: (W(71, "one percent"), W(71, "two hundred"))}
    rows = {}
    for (lev, lab, v, put_in), y in zip(F.LEVER_ROWS, ys[1:]):
        t_l, t_v = words[lev]
        y0_, y1_ = y - bh / 2, y + bh / 2
        rows[lev] = (y, x0 + v * sc)
        add(Block(x0, y0_, xmax, y1_, t0b, rgb=ICE, dash=(26, 18), width=7, radius=6, z=5))        # the empty slot waits
        add(Disc(disc_x, y, 58, lev, t_l - 0.05))
        add(Words([(NAME[lev] + "  ", MUTE), (lab, INK)], lab_x, y + 38, 105, t_l - 0.05, max_w=x0 - lab_x - 40))
        add(Strip(x0, y0_, x0 + put_in * sc, y1_, t_l + 0.1, dur=0.3, width=7, sfx=False))
        xv = x0 + v * sc
        add(Block(x0 + put_in * sc + 4, y0_ + 4, xv, y1_ - 4, t_v - 0.45, dur=0.45, rgb=ORANGE_FILL, radius=4, sfx=True))
        if lev == 4:                                                # the part the fee takes: melted
            add(Hatch(xv + 10, y0_ + 10, xb_base - 8, y1_ - 10, W(71, "down") - 0.05, dur=0.35, rgb=ICE, spacing=34, width=6,
                      frame=False))
        add(Land(xmax + 50, y + 52, 150, v, t_v, fmt=Kf, rgb=(ORANGE if lev == 3 else INK), align="left", spin_from=t0b))
    t_wins = W(72, "Time")
    yt, xt = rows[3]
    add(PenMark("ellipse", xt + 175, yt + 5, 620, 250, t_in=t_wins + 0.02, dur=0.45, width=14, seed=21, rgb=ORANGE))
    note(f"{F.RATES_NOTE}  ·  WHITE: PUT IN  ·  ORANGE: GROWTH  ·  DASHED LINE: BASE CASE", bx, by + 760, t0b, max_w=3300)
    frame(L(68) + 0.45, bx + 0, by + 0, SW, SH, rot=-0.2, strength=0.2, radius=2700, light=(bx - 300, ys[0]))
    frame(words[2][0] + 0.3, bx + 5, by + 0, SW, SH, zoom=Z * 1.01, rot=-0.1, strength=0.2, radius=2700, light=(bx, ys[1]))
    frame(L(69) + 0.3, bx + 10, by + 5, SW, SH, zoom=Z * 1.02, rot=0.0, strength=0.2, radius=2700, light=(bx + 100, ys[2]))
    frame(L(70) + 0.3, bx + 15, by + 5, SW, SH, zoom=Z * 1.03, rot=0.1, strength=0.2, radius=2700, light=(bx + 200, ys[3]))
    frame(L(71) + 0.3, bx + 20, by + 10, SW, SH, zoom=Z * 1.04, rot=0.15, strength=0.2, radius=2800, light=(bx + 100, ys[4]))
    frame(t_wins + 0.25, bx + 25, by + 10, SW, SH, zoom=Z * 1.05, rot=0.2, strength=0.2, radius=2600, light=(xt, yt))
    frame(t_wins + 0.6, bx + 28, by + 10, SW, SH, zoom=Z * 1.052, rot=0.2, strength=0.2, radius=2600, light=(xt, yt))

    # ================================================================ C  the cost of each win: lines 72 ("look at the cost") - 73
    cx, cy = ctx.st(6, 2)
    t0c = t_wins - 0.2
    t_cost, t_36, t_108 = W(72, "cost"), W(72, "thirty-six"), W(73, "one hundred")
    t_extra, t_big = W(73, "extra"), W(73, "bigger")
    head("TIME VS AMOUNT  ·  WHAT EACH WIN COSTS", cx - 1750, cy - 620, t0c, align="left")
    bxl = cx - 640                                                  # the blocks column (ch4 E's scale: cell 30)
    xr = cx + 1250                                                  # the results column
    add(Txt("EXTRA PUT IN", bxl, cy - 440, 100, t0c, rgb=MUTE, align="left", track=0.08))
    add(Txt("VALUE AT 65", xr, cy - 440, 100, t0c, rgb=MUTE, track=0.08))
    cellc, gapc = 30, 5
    pitc = cellc + gapc
    y1, y2 = cy - 120, cy + 400                                     # block bases of the two rows
    spec = [(3, "FROM AGE 25", f"${F.P} A MONTH  ·  40 YEARS", F.EXTRA_BLOCKS["time"], 6, F.EXTRA_IN["time"], t_36, F.s25, y1),
            (1, f"${2 * F.P} A MONTH", "FROM AGE 35  ·  30 YEARS", F.EXTRA_BLOCKS["amount"], 18, F.EXTRA_IN["amount"], t_108,
             F.dbl_amt, y2)]
    assert 40 == 65 - 25 and F.YEARS == 65 - 35
    for lev, lab, sub, nb, colsb, extra, t_n, v, yb in spec:
        ym = yb - 3 * pitc                                          # the row's middle (six rows of blocks)
        add(Disc(cx - 1695, ym - 40, 58, lev, t0c))
        add(Words([(NAME[lev] + "  ", MUTE), (lab, INK)], cx - 1610, ym, 115, t0c, max_w=900))
        add(Txt(sub, cx - 1610, ym + 120, 88, t0c, rgb=MUTE, align="left", track=0.06))
        add(Blocks(bxl, yb, [(nb, "white")], colsb, cellc, t_n - 0.3, gap=gapc, appear=0.3 if nb < 50 else 0.5, ghost=True,
                   ghost_from=t0c))
        add(Land(bxl, yb + 160, 150, extra, t_n, fmt=lambda v_: f"+${v_:,.0f} IN", align="left", spin_from=t0c))
        add(Land(xr, ym + 85, 240, v, t0c, fmt=Kf, rgb=(ORANGE if lev == 3 else INK)))
        add(Rule((cx + 360, ym), (xr - 380, ym), t0c, dur=0.4, width=8, rgb=ICE, dash=(22, 16)))
    pw36 = 6 * pitc - gapc
    add(PenMark("ellipse", bxl + pw36 / 2, y1 - 3 * pitc - 4, pw36 + 150, 6 * pitc + 50, t_in=t_extra + 0.05, dur=0.45, width=14,
                seed=31, rgb=ORANGE))
    add(PenMark("ellipse", xr, y1 - 3 * pitc - 5, 700, 270, t_in=t_big + 0.02, dur=0.45, width=16, seed=32, rgb=ORANGE))
    note(f"{F.UNIT}  ·  BASE CASE: {Kf(F.base_in)} PUT IN  ·  {A7}", cx, cy + 760, t0c, max_w=3300)
    frame(t_cost + 0.3, cx - 15, cy + 0, SW, SH, rot=0.2, strength=0.2, radius=2700, light=(cx - 800, y1))
    frame(t_36 + 0.3, cx - 10, cy + 0, SW, SH, zoom=Z * 1.02, rot=0.1, strength=0.2, radius=2400, light=(bxl + 200, y1 - 100))
    frame(L(73) + 0.3, cx - 5, cy + 5, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.2, radius=2500, light=(bxl + 300, y2 - 100))
    frame(t_108 + 0.4, cx + 0, cy + 5, SW, SH, zoom=Z * 1.035, rot=-0.05, strength=0.2, radius=2600, light=(bxl + 300, y2 - 100))
    frame(t_extra + 0.2, cx + 5, cy + 5, SW, SH, zoom=Z * 1.045, rot=-0.15, strength=0.2, radius=2700, light=(bxl + 400, y1))
    frame(t_big + 0.3, cx + 10, cy + 5, SW, SH, zoom=Z * 1.05, rot=-0.2, strength=0.2, radius=2600, light=(xr - 200, y1 - 100))
    frame(E(73) - 0.15, cx + 12, cy + 5, SW, SH, zoom=Z * 1.055, rot=-0.25, strength=0.2, radius=2600, light=(xr - 200, y1 - 100))

    # ================================================================ D  what you can do with each: lines 74-75
    dx, dy = ctx.st(6, 3)
    t0d = L(74) - 0.45
    head("THE FOUR NUMBERS  ·  WHAT YOU CAN DO", dx - 1750, dy - 620, t0d, align="left")
    sw_, sh_, pitch = 820, 430, 900                                 # ch4 A's row of signs
    sxs = [dx - 1.5 * pitch + k * pitch for k in range(4)]
    sy = dy - 290
    for k in range(4):
        add(Sign(sxs[k], sy, sw_, sh_, t0d, num=k + 1, title=NAME[k + 1], sfx=False))
    ty = sy + sh_ / 2 + 150
    t_raise, t_shrink, t_risk = W(74, "raise"), W(74, "shrink"), W(74, "risk")
    t_time, t_gone, t_use = W(75, "time"), W(75, "disappears"), W(75, "use")
    add(Tag("RAISE IT", sxs[0], ty, 100, t_raise - 0.05, rgb=SIGN, text_rgb=WHITE))
    add(Tag("SHRINK THEM", sxs[3], ty, 100, t_shrink - 0.05, rgb=SIGN, text_rgb=WHITE, sfx=False))       # (one slide for the row)
    add(Tag("RISK + LUCK", sxs[1], ty, 100, t_risk - 0.05, rgb=MUTE, text_rgb=WHITE, sfx=False))
    for k in (0, 1, 3):                                             # the other three sink back on "time"
        add(Veil(ctx.snow, sxs[k] - sw_ / 2 - 80, sy - sh_ / 2 - 70, sxs[k] + sw_ / 2 + 100, ty + 110, t_time - 0.05, strength=0.6))
    add(PenMark("ellipse", sxs[2], sy - 15, sw_ + 260, sh_ + 170, t_in=t_time + 0.1, dur=0.5, width=16, seed=41, rgb=ORANGE))   # clear of the tag
    add(Tag("GONE IF UNUSED", sxs[2], ty, 100, t_gone, rgb=ORANGE))
    xa0, xa1, yl = dx - 1500, dx + 1500, dy + 400                    # age 25 .. 65
    add(FadeTrack(xa0, xa1, yl, t0d, t_time + 0.15, t_use + 0.35, r0=52, r1=92, lag=300))
    add(Ruler(xa0, xa1, yl + 140, t0d, ticks=[(xa0 + (a - 25) * 75, f"AGE {a}" if a == 25 else str(a)) for a in (25, 35, 45, 55, 65)],
              minor=[xa0 + (a - 25) * 75 for a in range(25, 66, 5)], size=85, dur=0.5))
    frame(L(74) + 0.45, dx - 10, dy - 10, SW, SH, rot=-0.2, strength=0.2, radius=2600, light=(sxs[0], sy + 100))
    frame(t_shrink + 0.2, dx - 5, dy - 5, SW, SH, zoom=Z * 1.02, rot=-0.1, strength=0.2, radius=2600, light=(sxs[3], sy + 100))
    frame(t_risk + 0.2, dx + 0, dy + 0, SW, SH, zoom=Z * 1.025, rot=0.0, strength=0.2, radius=2600, light=(sxs[1], sy + 100))
    frame(L(75) + 0.3, dx + 5, dy + 5, SW, SH, zoom=Z * 1.04, rot=0.1, strength=0.2, radius=2400, light=(sxs[2], sy + 100))
    frame(t_gone + 0.3, dx + 10, dy + 10, SW, SH, zoom=Z * 1.05, rot=0.2, strength=0.2, radius=2800, light=(dx, yl - 100))
    frame(E(75) - 0.15, dx + 15, dy + 10, SW, SH, zoom=Z * 1.055, rot=0.25, strength=0.2, radius=2800, light=(dx + 600, yl - 100))

    # ================================================================ E  the hook again: small and early: line 76
    ex, ey = ctx.st(6, 4)
    t0e = L(76) - 0.45
    t_early, t_small, t_Small, t_beat, t_big = (W(76, "early"), W(76, "small"), W(76, "small", nth=1), W(76, "beat"), W(76, "big"))
    head(f"SAME {dollars(F.maya_in)} IN  ·  {F.EXAMPLE}  ·  {A7}", ex - 1750, ey - 620, t0e, align="left")
    cell, gap, colsm = 36, 6, 20                                    # the hook's blocks (ch1 A, ch4 F)
    pwm = colsm * (cell + gap) - gap
    base = ey + 600
    sx0, mx0 = ex - 170, ex + 1780 - pwm
    w_in = F.IN_BLOCKS
    sam = add(Blocks(sx0, base, [(w_in, "white"), (F.SAM_BLOCKS - w_in, "orange")], colsm, cell, t0e, gap=gap, appear=0.4, sfx=False))
    maya = add(Blocks(mx0, base, [(w_in, "white"), (F.MAYA_BLOCKS - w_in, "orange")], colsm, cell, t0e + 0.1, gap=gap, appear=0.5,
                      sfx=False))
    add(Rule((sx0 - 60, base + 12), (mx0 + pwm + 40, base + 12), t0e, dur=0.3, width=10, rgb=INK))
    add(Txt("SAM", sx0 + pwm / 2, base + 140, 110, t0e, track=0.1))
    add(Txt("MAYA", mx0 + pwm / 2, base + 140, 110, t0e, track=0.1))
    ysm = maya.top_y() - 55
    add(Land(sx0 + pwm / 2, sam.top_y() - 55, 190, F.sam, t0e + 0.3, fmt=Kf))
    add(Land(mx0 + pwm / 2, ysm, 190, F.maya, t0e + 0.4, fmt=Kf, rgb=ORANGE))
    add(PenMark("ellipse", mx0 + pwm / 2, ysm - 65, tw(Kf(F.maya), 190) + 230, 250, t_in=t_beat + 0.02, dur=0.45, width=14, seed=51,
                rgb=ORANGE))
    lx = ex - 1750
    mp, sp_ = F.MAYA_PLAN, F.SAM_PLAN
    rows_e = [("MAYA", f"${mp['monthly']} A MONTH", f"FROM AGE {mp['start']}", ey - 380, "SMALL  ·  EARLY", ORANGE, t_Small),
              ("SAM", f"${sp_['monthly']} A MONTH", f"FROM AGE {sp_['start']}", ey + 240, "BIG  ·  LATE", SIGN, t_big)]
    for name, amt, age, y, tag, rgb, t_tag in rows_e:
        add(Txt(name, lx, y, 150, t0e, align="left", track=0.1))
        add(Words([(amt, MUTE), ("  ·  ", MUTE), (age, MUTE)], lx, y + 135, 105, t0e))
        add(Tag(tag, lx, y + 300, 110, t_tag - 0.05, rgb=rgb, text_rgb=WHITE, align="left", sfx=(name == "MAYA")))
    wa, wd = tw(rows_e[0][1], 105), tw("  ·  ", 105)
    wg = tw(rows_e[0][2], 105)
    add(PenMark("underline", lx + wa + wd + wg / 2, ey - 380 + 135 + 30, wg + 40, 12, t_in=t_early + 0.05, dur=0.4, width=12, seed=52,
                rgb=ORANGE))
    add(PenMark("underline", lx + wa / 2, ey - 380 + 135 + 30, wa + 40, 12, t_in=t_small + 0.05, dur=0.4, width=12, seed=53,
                rgb=ORANGE))
    frame(L(76) + 0.45, ex - 10, ey + 5, SW, SH, rot=0.2, strength=0.2, radius=2700, light=(ex + 800, ey + 100))
    frame(t_early + 0.3, ex - 5, ey + 5, SW, SH, zoom=Z * 1.015, rot=0.1, strength=0.2, radius=2700, light=(ex - 900, ey - 200))
    frame(t_small + 0.2, ex + 0, ey + 10, SW, SH, zoom=Z * 1.025, rot=0.0, strength=0.2, radius=2700, light=(ex - 900, ey - 150))
    frame(t_Small + 0.2, ex + 5, ey + 10, SW, SH, zoom=Z * 1.035, rot=-0.1, strength=0.2, radius=2800, light=(ex - 600, ey))
    frame(t_big + 0.2, ex + 10, ey + 10, SW, SH, zoom=Z * 1.045, rot=-0.2, strength=0.2, radius=2900, light=(ex, ey))
    frame(E(76) - 0.15, ex + 12, ey + 10, SW, SH, zoom=Z * 1.05, rot=-0.25, strength=0.2, radius=2900, light=(ex + 300, ey))

    # ================================================================ F  what to do: lines 77-78
    fx, fy = ctx.st(6, 5)
    t0f = L(77) - 0.45
    t_tr, t_pay, t_rsd, t_inc = W(77, "transfer"), W(77, "payday"), W(77, "raised"), W(77, "income")
    t_watch, t_costs, t_think, t_buy, t_not = W(78, "Watch"), W(78, "costs"), W(78, "think"), W(78, "buy"), W(78, "not")
    top, bot = fy - 640, fy + 690
    cards = [(fx - 1780, fx - 480, t0f, 1, "AUTOMATE"), (fx - 390, fx + 610, t_watch - 0.15, 4, "COSTS"),
             (fx + 700, fx + 1780, t_think - 0.15, 4, "REAL TERMS")]
    for l_, r_, t_, lev, title in cards:
        mid = (l_ + r_) / 2
        add(Block(l_, top, r_, bot, t0f, rgb=ICE, dash=(26, 18), width=7, radius=30, z=5, t_out=t_ + 0.5))
        add(Panel(mid, (top + bot) / 2, r_ - l_, bot - top, t_, sfx=(t_ > t0f)))
        add(Disc(l_ + 110, top + 120, 58, lev, t_ + 0.1))
        add(Txt(title, l_ + 195, top + 165, 130, t_ + 0.1, align="left", track=0.06))
    # card 1: automate it
    c1l = cards[0][0]
    add(kit_print("P02", c1l + 290, fy + 150, 440, t0f + 0.05, rot=-1.2))
    rcx = c1l + 925
    add(Tag("AUTO-TRANSFER", rcx, fy - 60, 90, t_tr - 0.05, rgb=SIGN, text_rgb=WHITE))
    add(Txt("ON PAYDAY", rcx, fy - 220, 100, t_pay, rgb=MUTE, track=0.08))
    add(StepStrip(rcx - 300, rcx + 300, fy + 370, [70 + 26 * k for k in range(6)], t_rsd - 0.05, dur=0.9, sfx=False))
    add(Txt("UP WITH YOUR PAY", rcx, fy + 500, 90, t_inc - 0.1, rgb=MUTE, track=0.06))
    # card 2: the costs (ch5 C's melting ball, smaller)
    c2m = (cards[1][0] + cards[1][1]) / 2
    add(MeltBall(c2m, fy - 20, 300, F.fee_share, t_watch - 0.05, t_costs - 0.05, dur=0.8))
    add(Txt(f"THE 1% FEE, {F.YEARS} YEARS", c2m, fy + 420, 95, t_costs + 0.1, rgb=MUTE, track=0.06))
    add(Land(c2m, fy + 600, 190, F.fee_lost, t_costs + 0.1, fmt=lambda v: "−" + Kf(v), rgb=ORANGE, spin_from=t_watch))
    # card 3: real terms (ch5 D's pile, smaller)
    c3l, c3r = cards[2][0], cards[2][1]
    c3m = (c3l + c3r) / 2
    colsr, cellr, gapr = 27, 22, 4
    pwr = colsr * (cellr + gapr) - gapr
    pr0, prb = c3m - pwr / 2, fy + 170
    add(Words([(Kf(F.base), INK), ("  ON PAPER", MUTE)], c3l + 80, fy - 240, 150, t_think, max_w=c3r - c3l - 160))
    add(Blocks(pr0, prb, [(F.BASE_IN_BLOCKS, "white"), (F.BASE_GROWTH_BLOCKS, "orange")], colsr, cellr, t_think - 0.1, gap=gapr,
               appear=0.4, steps=[dict(t=t_buy - 0.35, a=F.REAL_BLOCKS, b=F.BASE_BLOCKS, state="melt", dur=0.6, order="rev")]))
    add(Land(c3l + 80, fy + 420, 190, F.base_real, t_buy, fmt=Kf, rgb=ORANGE, align="left", spin_from=t_think))
    add(Txt("WHAT IT BUYS TODAY", c3l + 80, fy + 540, 95, t_buy + 0.1, rgb=MUTE, align="left", track=0.06))
    add(PenMark("ellipse", c3l + 80 + tw(Kf(F.base_real), 190) / 2, fy + 352, tw(Kf(F.base_real), 190) + 200, 250, t_in=t_buy + 0.3,
                dur=0.45, width=14, seed=61, rgb=ORANGE))
    add(Block(c3l + 40, fy - 390, c3r - 30, fy - 185, t_not + 0.05, dur=0.35, rgb=WHITE, alpha=0.62, radius=0, z=75))   # it sinks back
    note(f"{F.FEE_NOTE}  ·  {F.INFL_NOTE}  ·  {F.UNIT}", fx, fy + 770, t0f, max_w=3300)
    frame(L(77) + 0.45, fx - 10, fy + 15, SW, SH, rot=-0.2, strength=0.2, radius=2600, light=(c1l + 650, fy))
    frame(t_tr + 0.3, fx - 5, fy + 15, SW, SH, zoom=Z * 1.01, rot=-0.1, strength=0.2, radius=2400, light=(c1l + 700, fy))
    frame(t_rsd + 0.3, fx + 0, fy + 15, SW, SH, zoom=Z * 1.02, rot=0.0, strength=0.2, radius=2400, light=(c1l + 800, fy + 200))
    frame(t_costs + 0.3, fx + 5, fy + 15, SW, SH, zoom=Z * 1.03, rot=0.1, strength=0.2, radius=2400, light=(c2m, fy))
    frame(t_think + 0.4, fx + 10, fy + 15, SW, SH, zoom=Z * 1.04, rot=0.15, strength=0.2, radius=2400, light=(c3m, fy))
    frame(t_buy + 0.4, fx + 15, fy + 15, SW, SH, zoom=Z * 1.05, rot=0.2, strength=0.2, radius=2400, light=(c3m, fy + 150))
    t_out_f = E(78) - 0.95                                          # leave for the payoff sign (it plants in view)
    frame(t_out_f, fx + 20, fy + 15, SW, SH, zoom=Z * 1.055, rot=0.25, strength=0.2, radius=2400, light=(c3m, fy + 150))

    # ================================================================ then: ON the payoff sign, P_END at 59 % across (the end screen)
    px, py = ctx.P_END
    PX = 0.59                                                       # P_END's place across the frame (the right 40 % stays snow)

    def at(z, fy_):
        """camera centre that puts P_END at PX across and fy_ down at zoom z"""
        return px + (0.5 - PX) * kit.FW / z, py + (0.5 - fy_) * 2160 / z
    z0, fy0 = 0.345, 0.36                                           # the sign at 8-39 % across, 25-46 % down; the ball above it
    ctx.end_at, ctx.end_px = at, PX
    ctx.end_cam = (ctx.t_final, z0 * 1.015, fy0)
    film.cam(ctx.t_final - 0.12, *at(z0 * 1.022, fy0), z0 * 1.022, 0.0)          # arrives just before the sign drops
    film.focus(ctx.t_final - 0.12, ctx.XZR, py, 4200, 0.1)
    film.cam(ctx.t_final, *at(z0 * 1.015, fy0), z0 * 1.015, 0.0)
    film.focus(ctx.t_final, ctx.XZR, py, 4200, 0.1)
