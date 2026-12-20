"""Chapter 3  LEVER 2: THE RATE  (lines 29-39).  Band 3 (y = 6000), the third stretch of the hill; read RIGHT -> LEFT.

Stations (ctx.st(3, k), k = 0..5 in visiting order: x = 23000, 18400, 13800, 9200, 4600, 0):
    A k=0  line 29      a small sign 2 · THE RATE plants on "rate"; FIXED: a padlock + $300 A MONTH on "three hundred", a
                        padlock + 30 YEARS on "thirty"; THE RATE as a control: a rolled groove with ticks 3% 5% 7% 9% and a
                        snowball knob that rolls from 3% to 9% (and grows) on "change only the rate"
    B k=1  lines 30-32  four columns of snow blocks (ONE BLOCK = $1,000, 18 a row), the same 108 white blocks at the foot
                        of each (SAME $108K IN, a dashed line across); dashed slots + $???K wait; the orange growth pops on
                        each figure's word: 3% $174K, 5% $245K, 7% $351K, 9% $511K; line 32: +2 POINTS and a dashed line
                        at the 7% height on "seven to nine", the 160 blocks above it turn deep orange with a bracket:
                        +$160K on "one hundred and sixty", +46% VS 7% on "almost half"
    C k=2  lines 33-34  (right half first, a close-up) two made-up paths over time (ILLUSTRATION, NOT REAL DATA): STEADIER ·
                        LOWER RETURN (navy) and BUMPIER · HIGHER RETURN, ON AVERAGE (orange), a big drop ringed on "bigger
                        swings"; line 34 pulls back: the NYSE photo (P03), 2008 on "two thousand and eight", S&P 500 on
                        "S and P", a bar = its value at the start of 2008 whose right 36.55% melts on "lost": −36.55%
                        (source line: Damodaran, NYU Stern, total return, dividends included)
    D k=3  lines 35-36  +50%, THEN −50% on one scale: START $10,000 (white); +50%: the orange $5,000 grows on "fifty" ($15,000);
                        THEN −50%: the $15,000 column melts to $7,500 (dashed ice outline of what is lost) on "fall";
                        AVERAGE RETURN (+50% − 50%) ÷ 2 = 0% on "zero"; a dashed line at $10,000 on "ten thousand";
                        $7,500 on "seven thousand"
    E k=4  lines 37-38  THIN ICE: an orange warning triangle on "anyone", HIGH RETURNS, NO RISK? on "little"; three warning
                        cards land on their words: GUARANTEED, ACT NOW, NEVER DOWN; an orange stamp SCAM SIGNS on "classic"
    F k=5  line 39      LEVER 2 IN SHORT: two trail signs, A BETTER RATE · +2 POINTS (stamp POWERFUL on "powerful") and AN
                        UNREAL RATE · HIGH RETURNS, NO RISK (stamp A TRAP on "trap"); an orange arrow out LEFT to the bend
                        (the turn: payoff sign THE RATE · +2 POINTS = +$160K)
Every number comes from ctx.F (facts.py) and lands with ctx.Land (no roll) or waits as ? until its word.
Nothing here may be added after E(39) + 0.4; scene.py adds the turns.
"""
import math

import kit
from kit import Txt
from engine import PenMark, Print, Stamp

from items import (ICE, INK, MUTE, ORANGE, ORANGE_FILL, WHITE, Arrow, Block, Blocks, Bracket, Curve, Lock, Panel, Rule,
                   Ruler, Sign, Slider, Strip, Veil, Warn, Words)


def build(film, doc, ctx):
    L, E, W, S, F = ctx.L, ctx.E, ctx.W, ctx.S, ctx.F
    add, cam, frame, head, note, Land = ctx.add, ctx.cam, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731
    Kf = F.K
    dollars = lambda v: f"${v:,.0f}"                                                # noqa: E731

    # ================================================================ A  lever 2: keep the rest, change only the rate: line 29
    ax, ay = ctx.st(3, 0)
    t_rate, t_300, t_30, t_chg, t_rate2 = W(29, "rate"), W(29, "three hundred"), W(29, "thirty"), W(29, "change"), W(29, "rate", nth=1)
    add(Sign(ax - 1000, ay - 430, 1500, 420, t_rate - 0.15, num=2, title="THE RATE"))
    sx = ax + 160
    add(Txt("FIXED", sx - 60, ay - 560, 95, L(29) - 0.3, rgb=MUTE, align="left", track=0.12))
    add(Lock(sx, ay - 400, 100, t_300 - 0.1))
    add(Land(sx + 120, ay - 345, 160, F.P, t_300, fmt=lambda v: f"${v:.0f} A MONTH", align="left", spin_from=L(29) - 0.3))
    add(Lock(sx, ay - 190, 100, t_30 - 0.1))
    add(Land(sx + 120, ay - 135, 160, F.YEARS, t_30, fmt=lambda v: f"{v:.0f} YEARS", align="left", spin_from=L(29) - 0.3))
    g0, g1, gy = ax - 1250, ax + 1550, ay + 260                    # the rate control
    rx = lambda r: g0 + (r - 3) / 6 * (g1 - g0)                     # noqa: E731
    add(Txt("THE RATE", ax - 1750, gy + 50, 120, L(29) - 0.3, align="left", track=0.06))
    add(Slider(g0, g1, gy, [(rx(r), f"{r}%") for r, _ in F.RATES], [(L(29) - 0.3, rx(3)), (t_chg - 0.05, rx(3)), (t_rate2 + 0.15, rx(9))],
               L(29) - 0.35, r0=85, r1=150, size=150, groove=180))
    note(F.RATES_NOTE, ax, ay + 760, L(29) - 0.2, max_w=3000)
    frame(L(29) + 0.5, ax - 20, ay + 40, SW, SH, rot=0.2, strength=0.2, radius=2600, light=(ax - 800, ay - 300))
    frame(t_300 + 0.3, ax - 10, ay + 40, SW, SH, zoom=Z * 1.02, rot=0.1, strength=0.2, radius=2600, light=(sx + 400, ay - 300))
    frame(t_chg + 0.2, ax + 0, ay + 45, SW, SH, zoom=Z * 1.035, rot=-0.05, strength=0.2, radius=2700, light=(ax + 200, gy))
    frame(E(29) - 0.15, ax + 10, ay + 45, SW, SH, zoom=Z * 1.045, rot=-0.15, strength=0.2, radius=2700, light=(rx(9), gy))

    # ================================================================ B  four rates, four columns of blocks: lines 30-32
    bx, by = ctx.st(3, 1)
    head(f"${F.P} A MONTH  ·  {F.YEARS} YEARS  ·  FOUR RATES", bx - 1750, by - 620, L(30) - 0.4, align="left")
    cols, cell, gap = 18, 24, 4
    pit = cell + gap
    cw = cols * pit - gap                                          # 500
    base = by + 400
    n_in = F.BASE_IN_BLOCKS
    assert n_in % cols == 0
    y_in = base - n_in // cols * pit                               # the top of the white part
    xs = [bx - 1700 + i * (cw + 260) for i in range(4)]            # left edges of the four columns
    t_d = L(30) - 0.4
    words = [(W(30, "three"), W(30, "one hundred")), (W(30, "five"), W(30, "two hundred")),
             (W(31, "seven"), W(31, "three hundred")), (W(31, "nine"), W(31, "over"))]
    tops = []
    for i, ((rate, v), (t_r, t_v), nb) in enumerate(zip(F.RATES, words, F.RATE_BLOCKS)):
        x0 = xs[i]
        rows = math.ceil(nb / cols)
        top = base - rows * pit + gap
        tops.append(top)
        add(Block(x0 - 14, top - 14, x0 + cw + 14, base + 6, t_d, rgb=ICE, dash=(26, 18), width=6, radius=8, z=5, t_out=t_v + 0.2))
        add(Blocks(x0, base, [(n_in, "white")], cols, cell, t_d, gap=gap, appear=0.4, sfx=(i == 0)))
        steps = [dict(t=W(32, "one hundred") - 0.15, a=F.RATE_BLOCKS[2] - n_in, b=nb - n_in, state="hot", dur=0.5)] if i == 3 else ()
        add(Blocks(x0, y_in, [(nb - n_in, "orange")], cols, cell, t_v - 0.3, gap=gap, appear=0.5, steps=steps))
        add(Land(x0 + cw / 2, top - 40, 150, v, t_v, fmt=Kf, rgb=ORANGE if i == 3 else INK, spin_from=t_d))
        add(Txt(f"{rate}%", x0 + cw / 2, base + 170, 150, t_d, track=0.04))
    add(Rule((xs[0] - 40, y_in + 2), (xs[3] + cw + 40, y_in + 2), t_d + 0.2, dur=0.6, width=6, rgb=INK, dash=(26, 18)))
    add(Txt(f"SAME {Kf(F.base_in)} IN", xs[3] + cw + 90, y_in + 30, 95, t_d + 0.4, rgb=MUTE, align="left", track=0.06))
    # line 32: 7% -> 9%: +2 points, +$160K, +46%
    t_79, t_160, t_half = W(32, "seven"), W(32, "one hundred"), W(32, "almost")
    y351 = base - (F.RATE_BLOCKS[2] / cols) * pit                 # the 7% column's height, carried across
    add(Rule((xs[2] + cw + 10, y351), (xs[3] + cw + 40, y351), t_79 - 0.1, dur=0.4, width=8, rgb=INK, dash=(26, 18)))
    add(Rule((xs[3] + cw + 50, tops[3] + 4), (xs[3] + cw + 50, y351 - 4), t_160 - 0.1, dur=0.35, width=14, rgb=ORANGE, sfx=True))
    ax3 = xs[3] + cw + 110
    add(Txt(f"+{F.POINTS} POINTS", ax3, by - 470, 110, t_79, rgb=MUTE, align="left", track=0.08))
    add(Land(ax3, by - 250, 200, F.f9 - F.f7, t_160, fmt=lambda v: "+" + Kf(v), rgb=ORANGE, align="left", spin_from=t_79 + 0.1))
    add(Land(ax3, by - 60, 160, (F.f9 - F.f7) / F.f7 * 100, t_half, fmt=lambda v: f"+{v:.0f}%", rgb=ORANGE, align="left"))
    add(Txt(f"VS {F.RATES[2][0]}%", ax3, by + 50, 95, t_half + 0.2, rgb=MUTE, align="left", track=0.08))
    note(F.RATES_NOTE + "  ·  " + F.UNIT, bx - 1750, by + 760, L(30) - 0.2, align="left", max_w=3300)
    cxs = [x + cw / 2 for x in xs]
    frame(L(30) + 0.45, bx - 200, by + 40, SW, SH, rot=-0.2, strength=0.2, radius=2600, light=(cxs[0] + 200, by + 100))
    frame(W(30, "five") + 0.2, bx - 180, by + 40, SW, SH, zoom=Z * 1.02, rot=-0.1, strength=0.2, radius=2600, light=(cxs[1], by + 50))
    frame(L(31) + 0.4, bx - 120, by + 35, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.2, radius=2700, light=(cxs[2], by - 50))
    frame(W(31, "nine") + 0.6, bx - 80, by + 30, SW, SH, zoom=Z * 1.04, rot=0.1, strength=0.2, radius=2700, light=(cxs[3], by - 150))
    frame(L(32) + 0.4, bx - 40, by + 30, SW, SH, zoom=Z * 1.05, rot=0.15, strength=0.2, radius=2600, light=(cxs[3] + 400, by - 250))
    frame(t_half - 0.4, bx - 20, by + 25, SW, SH, zoom=Z * 1.06, rot=0.2, strength=0.2, radius=2500, light=(ax3 + 200, by - 200))
    frame(E(32) - 0.15, bx - 10, by + 25, SW, SH, zoom=Z * 1.065, rot=0.25, strength=0.2, radius=2500, light=(ax3 + 200, by - 150))

    # ================================================================ C  bigger swings; 2008: lines 33-34
    cx, cy = ctx.st(3, 2)
    # right half (line 33, a close-up): two made-up paths
    p0, p1, pt, pb = cx + 260, cx + 1720, cy - 240, cy + 280
    n = 48
    uu = [i / n for i in range(n + 1)]
    calm = [0.10 + 0.42 * u + 0.012 * math.sin(i * 1.3) for i, u in zip(range(n + 1), uu)]
    dip = lambda u: 0.30 * math.exp(-((u - 0.62) / 0.06) ** 2)     # noqa: E731  one hard fall (made up)
    wild = [0.10 + 0.78 * u + 0.07 * math.sin(u * 27) + 0.04 * math.sin(u * 61 + 1.0) - dip(u) for u in uu]
    wild[-1] = 0.86
    P = lambda vals: [(p0 + (p1 - p0) * u, pb - (pb - pt) * v) for u, v in zip(uu, vals)]   # noqa: E731
    t_people, t_chase, t_swing = W(33, "people"), W(33, "chase"), W(33, "swings")
    add(Ruler(p0, p1, pb + 10, L(33) - 0.4, size=90, dur=0.5))
    add(Curve(P(calm), L(33) - 0.2, dur=1.0, width=14, rgb=INK, dot=True))
    add(Curve(P(wild), t_chase - 0.1, dur=1.5, width=14, rgb=ORANGE, dot=True))
    add(Words([("STEADIER", INK), ("  ·  LOWER RETURN", MUTE)], p0, cy - 490, 100, L(33) - 0.1, track=0.06))
    add(Words([("BUMPIER", ORANGE), ("  ·  HIGHER RETURN, ON AVERAGE", MUTE)], p0, cy - 370, 100, t_chase + 0.2, track=0.06))
    i_lo = min(range(int(n * 0.5), int(n * 0.75)), key=lambda i: wild[i])
    i_hi = max(range(int(n * 0.4), i_lo), key=lambda i: wild[i])
    (xh, yh), (xl, yl) = P(wild)[i_hi], P(wild)[i_lo]
    add(PenMark("ellipse", (xh + xl) / 2, (yh + yl) / 2, abs(xl - xh) + 230, abs(yl - yh) + 200, t_in=t_swing - 0.2, dur=0.45, width=12,
                seed=9, rgb=ORANGE))
    add(Txt("A BIG DROP", xl + 150, yl + 110, 100, t_swing + 0.1, rgb=ORANGE, align="left", track=0.06))
    note(F.ILLUSTRATION, p0, cy + 420, L(33) - 0.1, align="left")
    # left half (line 34): the stock market in 2008
    t_08, t_sp, t_lost = W(34, "two thousand"), W(34, "S and P"), W(34, "lost")
    add(Print("P03", cx - 1250, cy - 230, 950, rot=1.2, t_in=L(34) - 0.3, pin=False, border=0.03))
    tx = cx - 640
    add(Txt("2008", tx, cy - 400, 230, t_08 - 0.05, align="left", track=0.04))
    add(Txt("S&P 500", tx, cy - 230, 150, t_sp - 0.05, align="left", track=0.05))
    add(Txt("TOTAL RETURN,", tx, cy - 130, 90, t_sp + 0.15, rgb=MUTE, align="left", track=0.07))
    add(Txt("DIVIDENDS INCLUDED", tx, cy - 45, 90, t_sp + 0.2, rgb=MUTE, align="left", track=0.07))
    b0, b1, bt, bb = cx - 1720, cx - 200, cy + 300, cy + 420
    keep = 1 + F.SP500_2008                                        # what was left of each $1 at the end of 2008
    bm = b0 + (b1 - b0) * keep
    add(Txt("ITS VALUE THROUGH 2008", b0, bb + 110, 90, L(34) - 0.1, rgb=MUTE, align="left", track=0.07))
    add(Strip(b0, bt, b1, bb, L(34) - 0.2, dur=0.6, width=8, t_out=t_lost - 0.05, sfx=False))
    add(Strip(b0, bt, bm, bb, t_lost - 0.05, dur=0.01, width=8, sfx=False))
    add(Block(bm + 8, bt, b1, bb, t_lost, rgb=ICE, dash=(26, 18), width=7, radius=4))
    add(Land(tx, cy + 190, 190, F.SP500_2008 * 100, t_lost, fmt=lambda v: F.SP_2008, rgb=ORANGE, align="left"))
    add(Veil(ctx.snow, p0 - 120, cy - 620, cx + 1790, cy + 470, L(34) + 0.3, t_out=E(34) + 0.3, strength=0.5))   # the made-up paths step back
    src = F.SRC_SP.split(" · ")
    note("SOURCE: " + src[0], b0, cy + 640, L(34) + 0.2, align="left")
    note(src[1], b0, cy + 735, L(34) + 0.3, align="left")
    cam(L(33) + 0.45, cx + 990, cy - 50, 1.32, 0.2, radius=1700, strength=0.16, light=(cx + 990, cy - 30))   # close: the right half
    cam(t_swing - 0.6, cx + 1000, cy - 45, 1.35, 0.05, radius=1700, strength=0.16, light=(xl, yl))
    cam(E(33) - 0.1, cx + 1005, cy - 40, 1.37, -0.05, radius=1700, strength=0.16, light=(xl, yl))
    frame(L(34) + 0.45, cx - 120, cy + 30, SW, SH, rot=-0.1, strength=0.2, radius=2400, light=(cx - 900, cy - 150))
    frame(t_sp + 0.4, cx - 130, cy + 35, SW, SH, zoom=Z * 1.02, rot=-0.15, strength=0.2, radius=2400, light=(cx - 700, cy - 150))
    frame(t_lost + 0.3, cx - 140, cy + 40, SW, SH, zoom=Z * 1.035, rot=-0.2, strength=0.2, radius=2300, light=(cx - 800, cy + 300))
    frame(E(34) - 0.15, cx - 150, cy + 40, SW, SH, zoom=Z * 1.04, rot=-0.25, strength=0.2, radius=2300, light=(cx - 800, cy + 300))

    # ================================================================ D  +50%, then -50%: lines 35-36
    dx, dy = ctx.st(3, 3)
    head(f"+{F.SWING}%, THEN −{F.SWING}%  ·  " + F.EXAMPLE, dx - 1750, dy - 620, L(35) - 0.4, align="left")
    dbase = dy + 420
    vs = 840.0 / F.up                                              # $15,000 -> 840 px
    cw = 420
    c1, c2, c3 = dx - 1350, dx - 650, dx + 50
    h10, h15, h75 = F.L0 * vs, F.up * vs, F.down * vs
    t_rise, t_50, t_fall, t_zero = W(36, "rise"), W(36, "fifty"), W(36, "fall"), W(36, "zero")
    t_10k, t_75 = W(36, "ten thousand"), W(36, "seven thousand")
    td0 = L(35) - 0.4
    add(Rule((c1 - cw / 2 - 60, dbase + 8), (c3 + cw / 2 + 60, dbase + 8), td0, dur=0.4, width=10, rgb=INK))
    for x, (_, lab) in zip((c1, c2, c3), F.UPDOWN):
        add(Txt(lab, x, dbase + 150, 120, td0, track=0.05))
    # start
    add(Strip(c1 - cw / 2, dbase - h10, c1 + cw / 2, dbase, td0, dur=0.5, grow="up", width=8, sfx=False))
    add(Land(c1, dbase - h10 - 40, 140, F.L0, td0 + 0.2, fmt=dollars))
    # +50 %
    add(Block(c2 - cw / 2 - 12, dbase - h15 - 12, c2 + cw / 2 + 12, dbase + 4, td0, rgb=ICE, dash=(26, 18), width=6, radius=8, z=5,
              t_out=t_50))
    add(Strip(c2 - cw / 2, dbase - h10, c2 + cw / 2, dbase, t_rise - 0.1, dur=0.3, grow="up", width=8, sfx=False))
    add(Block(c2 - cw / 2, dbase - h15, c2 + cw / 2, dbase - h10, t_50 - 0.05, dur=0.35, rgb=ORANGE_FILL, grow="up", radius=4, sfx=True))
    add(Land(c2, dbase - h15 - 40, 140, F.up, t_50 + 0.25, fmt=dollars, spin_from=td0))
    # then -50 %: the $15,000 melts to $7,500
    add(Block(c3 - cw / 2 - 12, dbase - h15 - 12, c3 + cw / 2 + 12, dbase + 4, td0, rgb=ICE, dash=(26, 18), width=6, radius=8, z=5,
              t_out=t_fall - 0.3))
    add(Strip(c3 - cw / 2, dbase - h10, c3 + cw / 2, dbase, t_fall - 0.35, dur=0.2, grow="up", width=8, t_out=t_fall, sfx=False))
    add(Block(c3 - cw / 2, dbase - h15, c3 + cw / 2, dbase - h10, t_fall - 0.3, dur=0.2, rgb=ORANGE_FILL, grow="up", radius=4,
              t_out=t_fall))
    add(Strip(c3 - cw / 2, dbase - h75, c3 + cw / 2, dbase, t_fall, dur=0.01, grow="up", width=8, sfx=False))
    add(Block(c3 - cw / 2, dbase - h15, c3 + cw / 2, dbase - h75 - 8, t_fall + 0.05, rgb=ICE, dash=(26, 18), width=7, radius=4))
    add(Land(c3, dbase - h75 / 2 + 45, 125, F.down, t_75, fmt=dollars, rgb=ORANGE, spin_from=t_fall + 0.2, z=72))
    add(Rule((c1 - cw / 2, dbase - h10), (c3 + cw / 2 + 60, dbase - h10), t_10k - 0.1, dur=0.5, width=7, rgb=INK, dash=(26, 18), z=65))
    # the average
    rx3 = dx + 760
    add(Txt("AVERAGE RETURN", rx3, dy - 380, 110, t_zero - 0.6, rgb=MUTE, align="left", track=0.08))
    add(Txt(f"(+{F.SWING}% − {F.SWING}%) ÷ 2", rx3, dy - 220, 130, t_zero - 0.5, align="left", track=0.05))
    add(Land(rx3, dy + 30, 260, (F.SWING - F.SWING) / 2, t_zero, fmt=lambda v: f"= {v:.0f}%", rgb=ORANGE, align="left"))
    note(f"{F.EXAMPLE}  ·  WHITE: THE $10,000  ·  ORANGE: GROWTH  ·  DASHED: LOST", dx - 300, dy + 760, L(35) - 0.2, max_w=3000)
    frame(L(35) + 0.45, dx - 40, dy + 40, SW, SH, rot=0.2, strength=0.2, radius=2600, light=(c1, dy + 100))
    frame(t_rise + 0.3, dx - 35, dy + 40, SW, SH, zoom=Z * 1.02, rot=0.1, strength=0.2, radius=2600, light=(c2, dy))
    frame(t_fall + 0.3, dx - 30, dy + 40, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.2, radius=2600, light=(c3, dy))
    frame(t_zero + 0.2, dx - 20, dy + 35, SW, SH, zoom=Z * 1.045, rot=-0.1, strength=0.2, radius=2600, light=(rx3 + 300, dy - 150))
    frame(t_75 - 0.3, dx - 10, dy + 35, SW, SH, zoom=Z * 1.055, rot=-0.2, strength=0.2, radius=2600, light=(c3, dy + 100))
    frame(E(36) - 0.15, dx - 5, dy + 35, SW, SH, zoom=Z * 1.06, rot=-0.25, strength=0.2, radius=2600, light=(c3, dy + 100))

    # ================================================================ E  thin ice: warning signs: lines 37-38
    ex, ey = ctx.st(3, 4)
    t_any, t_little = W(37, "anyone"), W(37, "little")
    add(Warn(ex - 1100, ey - 200, 880, W(37, "careful") - 0.05))
    add(Txt("THIN ICE", ex - 1100, ey + 400, 220, W(37, "promising"), track=0.06))
    add(Txt("HIGH RETURNS, NO RISK?", ex - 1100, ey + 540, 110, t_little, rgb=ORANGE, track=0.07))
    cards = [("GUARANTEED", "BIG RETURNS, PROMISED", W(38, "guaranteed")), ("ACT NOW", "PRESSURE TO DECIDE TODAY", W(38, "pressure")),
             ("NEVER DOWN", "RETURNS THAT NEVER GO DOWN", W(38, "never"))]
    kx = ex + 800
    for k, (title, sub, t) in enumerate(cards):
        y = ey - 430 + k * 370
        add(Block(kx - 900, y - 145, kx + 900, y + 145, L(37) - 0.4 + 0.08 * k, rgb=ICE, dash=(28, 20), width=7, radius=16, z=5, t_out=t))
        add(Panel(kx, y, 1800, 290, t - 0.1, edge=ORANGE))
        add(Warn(kx - 760, y - 5, 150, t - 0.05, sfx=False))
        add(Txt(title, kx - 640, y + 25, 150, t - 0.05, align="left", track=0.05))
        add(Txt(sub, kx - 640, y + 115, 84, t + 0.1, rgb=MUTE, align="left", track=0.07))
    t_cls = W(38, "classic")
    add(Stamp("SCAM SIGNS", kx, ey + 640, size=130, rot=-5, t_in=t_cls - 0.05, rgb=ORANGE))
    frame(L(37) + 0.45, ex - 20, ey + 40, SW, SH, rot=-0.2, strength=0.2, radius=2400, light=(ex - 1100, ey - 100))
    frame(t_little + 0.2, ex - 10, ey + 40, SW, SH, zoom=Z * 1.02, rot=-0.1, strength=0.2, radius=2400, light=(ex - 1000, ey + 200))
    frame(L(38) + 0.4, ex + 0, ey + 40, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.2, radius=2600, light=(kx, ey - 400))
    frame(W(38, "never") + 0.3, ex + 10, ey + 40, SW, SH, zoom=Z * 1.045, rot=0.1, strength=0.2, radius=2600, light=(kx, ey + 100))
    frame(E(38) - 0.15, ex + 20, ey + 45, SW, SH, zoom=Z * 1.055, rot=0.2, strength=0.2, radius=2600, light=(kx, ey + 400))

    # ================================================================ F  powerful vs a trap: line 39
    fx, fy = ctx.st(3, 5)
    head("LEVER 2 IN SHORT", fx - 1750, fy - 620, L(39) - 0.4, align="left")
    t_better, t_pow, t_too, t_trap = W(39, "better"), W(39, "powerful"), W(39, "too-good"), W(39, "trap")
    for k, x in enumerate((fx - 880, fx + 880)):                    # the two signs' slots wait
        add(Block(x - 825, fy - 430, x + 825, fy + 130, L(39) - 0.4 + 0.08 * k, rgb=ICE, dash=(28, 20), width=7, radius=40, z=5,
                  t_out=(t_better, t_too)[k]))
    add(Sign(fx - 880, fy - 150, 1650, 560, t_better - 0.1, kicker="A BETTER RATE", figure=f"+{F.POINTS} POINTS"))
    add(Stamp("POWERFUL", fx - 880, fy + 360, size=190, rot=-4, t_in=t_pow - 0.05, rgb=ORANGE))
    add(Sign(fx + 880, fy - 150, 1650, 560, t_too - 0.1, kicker="AN UNREAL RATE", figure="HIGH RETURNS, NO RISK"))
    add(Stamp("A TRAP", fx + 880, fy + 360, size=190, rot=4, t_in=t_trap - 0.05, rgb=ORANGE))
    add(Arrow((fx + 600, fy + 640), (fx - 1740, fy + 640), t_trap - 0.3, dur=0.5, width=16, head=80, rgb=ORANGE, sfx=True))
    frame(L(39) + 0.45, fx + 0, fy + 20, SW, SH, rot=0.2, strength=0.2, radius=2600, light=(fx - 880, fy))
    frame(t_too + 0.2, fx - 10, fy + 25, SW, SH, zoom=Z * 1.02, rot=0.1, strength=0.2, radius=2600, light=(fx + 600, fy))
    frame(E(39) + 0.1, fx - 30, fy + 30, SW, SH, zoom=Z * 1.035, rot=-0.05, strength=0.2, radius=2600, light=(fx, fy + 300))
