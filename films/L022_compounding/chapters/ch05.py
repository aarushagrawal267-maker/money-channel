"""Chapter 5  LEVER 4: THE LEAKS  (lines 53-66).  Band 5 (y = 12000), the fifth stretch of the hill; read RIGHT -> LEFT.

Stations (ctx.st(5, k), k = 0..5 in visiting order: x = 23000, 18400, 13800, 9200, 4600, 0):
    A k=0  lines 53-55  a small sign 4 · THE LEAKS plants on "leaks"; three white blocks melt to dashed ice, one on each
                        word: FEES, INFLATION, TAXES; A FUND FEE: 1% A YEAR on "one percent" (? before); a snowball (your
                        balance) at the end of a groove, ringed in orange on "whole balance": TAKEN FROM ALL OF IT; line 55:
                        the ball rolls LEFT, still growing, and leaves melt puddles behind it that grow with it: THE BIGGER
                        THE BALL, THE BIGGER THE MELT (ILLUSTRATION) on "compounds"
    B k=1  lines 56-58  four bars on one scale ($351K = the full dashed outline of every bar): white = the same $108K in,
                        orange = growth, the part left dashed = lost to the fee (ice hatching on the value's word): NO FEE
                        $351K, 0.1% FEE $344K, 1% FEE $292K, 2% FEE $245K; = THE 5% RESULT OF LEVER 2 under the 2% bar
    C k=2  line 59      the base case as ONE snowball (its AREA = $351K, no fee); a wedge of 17% (`F.fee_share`) melts out
                        of it on "quietly takes" (dashed ice rim, ice hatching): 17% ≈ 1/6 on "sixth", LEFT: $292K, −$58K on
                        "sixty"
    D k=3  lines 60-62  (left) WHAT $100 BUYS at 3% inflation: seven columns, years 0 ... 30, the lost part of each dashed:
                        $100 -> $41; a dashed orange marker at year 24: PRICES ×2 on "twenty-four", 72 ÷ 3 = 24 on
                        "seventy-two" (the shortcut of ch4 B again); (right) the 351-block pile of ch2 C: $351K on "three
                        hundred and fifty-one", its top 206 blocks melt top-down on "only buy": $145K on "one hundred and
                        forty-five"; line 62: NOMINAL on "nominal" (+ ON PAPER), REAL on "real" (+ WHAT IT BUYS)
    E k=4  lines 63-64  TAX-ADVANTAGED ACCOUNTS (EXAMPLES): a white block melts beside TAXES · LEAK 3 OF 3 on "Taxes"; three
                        piles of blocks; packed-snow walls (`Fort`) build round them on "accounts where", each pile grows a
                        row on "grow"; US 401(K) AND IRA, UK ISAS AND PENSIONS, CANADA TFSA AND RRSP land on their words (the
                        old spec's examples, no figures); a stamp RULES AND LIMITS VARY on "vary"
    F k=5  lines 65-66  LEVER 4 IN SHORT: a waterfall on one scale: 7% (orange) on "seven", −1% FEE melts off on "one percent",
                        −3% INFLATION on "three percent" (down to 1.06 / 1.03 − 1), ≈ 2.9% REAL (orange) on "left" / "roughly";
                        an orange arrow out LEFT to the bend (the turn: payoff sign THE LEAKS · 1% FEE = −$58K)
Every number comes from ctx.F (facts.py) and lands with ctx.Land (no roll) or waits as ? until its word.
Nothing here may be added after E(66) + 0.4; scene.py adds the turns.
"""
import kit
from kit import Tag, Txt
from engine import PenMark, Stamp

from items import (ICE, INK, MUTE, ORANGE, ORANGE_FILL, SIGN, WHITE, Arrow, Block, Blocks, Fort, Hatch, MeltBall, Puddle,
                   Rule, Ruler, Run, Sign, Strip)


def build(film, doc, ctx):
    L, E, W, S, F = ctx.L, ctx.E, ctx.W, ctx.S, ctx.F
    add, cam, frame, head, note, Land = ctx.add, ctx.cam, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731
    Kf = F.K
    pct = lambda v: f"{v:g}%"                                                       # noqa: E731

    def melt_chip(x, y, word, t, t_wait, size=130, cell=96):
        """A white block that melts to dashed ice on its word, the word beside it. (x, y) = the word's baseline-left of the
        chip; returns the x after it."""
        add(Blocks(x, y + 8, [(1, "white")], 1, cell, t_wait, appear=0, sfx=False,
                   steps=[dict(t=t - 0.08, a=0, b=1, state="melt", dur=0.01)]))
        add(Txt(word, x + cell + 40, y, size, t_wait, rgb=ICE, align="left", track=0.05, t_out=t - 0.3))   # waits in ice
        add(Txt(word, x + cell + 40, y, size, t - 0.05, align="left", track=0.05))
        return x + cell + 40 + tw(word, size, 0.05)

    # ================================================================ A  lever 4: the leaks; a fee on the whole ball: lines 53-55
    ax, ay = ctx.st(5, 0)
    t53 = L(53)
    t_lk = W(53, "leaks")
    add(Sign(ax - 1000, ay - 430, 1500, 420, t_lk - 0.15, num=ctx.LEVER[5], title="THE LEAKS"))
    xc = ax - 1750
    for word, t in (("FEES", W(53, "fees")), ("INFLATION", W(53, "inflation")), ("TAXES", W(53, "taxes"))):
        xc = melt_chip(xc, ay - 40, word, t, t53 - 0.4) + 90
    assert xc < ax + 100, xc
    t_one, t_whole, t_comp = W(54, "one"), W(54, "whole"), W(55, "compounds")
    rx = ax + 300
    add(Txt("FUND FEE", rx, ay - 560, 100, t53 - 0.3, rgb=MUTE, align="left", track=0.08))
    add(Land(rx, ay - 330, 220, 1.0, t_one, fmt=lambda v: f"{v:.0f}% / YEAR", rgb=ORANGE, align="left", spin_from=t53 - 0.3))
    gy = ay + 380                                                   # the groove the ball rolls along (right -> left)
    bx0, bx1 = ax + 1350, ax - 1150
    r_a, r_b = 200.0, 300.0                                         # the balance still grows (less): an illustration
    pts = [(bx0 - i * 20, gy) for i in range(int((bx0 - bx1) / 20) + 1)]
    t_r0, t_r1 = W(55, "So") - 0.05, E(55) - 0.1
    add(Rule((bx0, gy), (bx1 - r_b, gy), t53 - 0.4, dur=0.6, width=9, rgb=ICE, dash=(26, 18), z=5))   # the lane it will roll
    ball = Run(pts, [(t_r0, 0.0), (t_r1, bx0 - bx1)], r0=r_a, r1=r_b, step=20, t_in=t53 - 0.4)
    ball.z = 40
    add(ball)
    add(PenMark("ellipse", bx0, gy, 2 * r_a + 130, 2 * r_a + 120, t_in=t_whole - 0.05, dur=0.45, width=14, seed=7, rgb=ORANGE,
                t_out=t_r0 + 0.1))
    add(Txt("TAKEN FROM ALL OF IT", bx0 + 240, gy - r_a - 110, 110, t_whole + 0.15, rgb=ORANGE, align="right", track=0.06,
            t_out=t_r0 + 0.1))

    def t_pass(x):
        """When the ball's centre passes x (searching the eased timetable)."""
        lo, hi = ball.keys[0][0], ball.keys[-1][0]
        for _ in range(40):
            mid = (lo + hi) / 2
            if ball.pos(ball.s_at(mid))[0] > x:
                lo = mid
            else:
                hi = mid
        return hi
    for k, x in enumerate((ax + 1000, ax + 560, ax + 120, ax - 320, ax - 760)):    # melt puddles behind it, growing with it
        s_ = bx0 - x
        r_ = float(ball.r_at(s_))
        add(Puddle(x, gy, 0.55 * r_, 0.34 * r_, t_pass(x - r_ * 1.6), dur=0.35, z=45))
    add(Txt("THE BIGGER THE BALL,", rx, ay - 175, 110, t_comp - 0.05, align="left", track=0.06))
    add(Txt("THE BIGGER THE MELT", rx, ay - 50, 110, t_comp + 0.1, align="left", track=0.06))
    note(f"ILLUSTRATION  ·  {F.FEE_NOTE}", ax + 450, ay + 760, t53 - 0.2)
    frame(L(53) + 0.45, ax - 20, ay + 0, SW, SH, rot=0.2, strength=0.2, radius=2600, light=(ax - 900, ay - 300))
    frame(W(53, "fees") + 0.3, ax - 15, ay + 5, SW, SH, zoom=Z * 1.02, rot=0.1, strength=0.2, radius=2600, light=(ax - 900, ay - 100))
    frame(L(54) + 0.4, ax - 5, ay + 5, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.2, radius=2600, light=(rx + 500, ay - 350))
    frame(t_whole + 0.2, ax + 5, ay + 10, SW, SH, zoom=Z * 1.035, rot=-0.1, strength=0.2, radius=2600, light=(bx0 - 300, gy - 100))
    frame(L(55) + 0.2, ax + 0, ay + 15, SW, SH, zoom=Z * 1.04, rot=-0.15, strength=0.2, radius=2900, light=(ax + 300, gy))
    frame(E(55) - 0.15, ax - 10, ay + 15, SW, SH, zoom=Z * 1.045, rot=-0.2, strength=0.2, radius=2900, light=(ax - 500, gy))

    # ================================================================ B  four fees, four bars: lines 56-58
    bx, by = ctx.st(5, 1)
    t56 = L(56)
    head(f"${F.P} EVERY MONTH  ·  {F.YEARS} YEARS  ·  ASSUMED 7% A YEAR BEFORE FEES", bx - 1750, by - 620, t56 - 0.4, align="left")
    x0 = bx - 1050
    Lf = 2300.0
    sc = Lf / F.base                                                # $351K -> 2300 px (the whole dashed outline)
    bh = 150
    rows = [by - 360, by - 100, by + 160, by + 420]
    words = [(W(56, "no fee"), W(56, "three hundred", nth=1)), (W(57, "zero"), W(57, "three hundred")),
             (W(57, "one percent", nth=1), W(57, "two hundred")), (W(58, "two percent"), W(58, "two hundred"))]
    xin = x0 + F.base_in * sc
    for (fee, v), y, (t_f, t_v) in zip(F.FEES, rows, words):
        y0_, y1_ = y - bh / 2, y + bh / 2
        add(Block(x0, y0_, x0 + Lf, y1_, t56 - 0.4, rgb=ICE, dash=(26, 18), width=7, radius=6, z=5))
        lab = "NO FEE" if fee == 0 else f"{pct(fee)} FEE"
        add(Txt(lab, x0 - 60, y + 45, 125, t56 - 0.4, align="right", track=0.05))
        add(Strip(x0, y0_, xin, y1_, t_f - 0.25, dur=0.3, width=7, sfx=False))
        xv = x0 + v * sc
        add(Block(xin + 4, y0_ + 4, xv, y1_ - 4, t_f + 0.02, dur=0.45, rgb=ORANGE_FILL, radius=4, sfx=True))
        if fee > 0:
            add(Hatch(xv + 10, y0_ + 10, x0 + Lf - 8, y1_ - 10, t_v - 0.1, dur=0.35, rgb=ICE, spacing=34, width=6, frame=False))
        add(Land(x0 + Lf + 50, y + 55, 150, v, t_v, fmt=Kf, align="left", spin_from=t56 - 0.4))
    add(Txt(f"7% − 2% FEE = THE 5% RESULT OF LEVER 2 ({Kf(F.f5)})", x0, rows[3] + bh / 2 + 115, 95, words[3][1] + 0.35, rgb=MUTE,
            align="left", track=0.06))
    note(f"{F.FEE_NOTE}  ·  WHITE: THE SAME {Kf(F.base_in)} IN  ·  DASHED: LOST TO THE FEE", bx, by + 760, t56 - 0.2, max_w=3300)
    frame(L(56) + 0.45, bx + 0, by - 10, SW, SH, rot=-0.2, strength=0.2, radius=2700, light=(bx - 300, rows[0]))
    frame(words[0][0] + 0.3, bx + 5, by - 5, SW, SH, zoom=Z * 1.02, rot=-0.1, strength=0.2, radius=2700, light=(bx + 300, rows[0]))
    frame(L(57) + 0.3, bx + 10, by + 0, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.2, radius=2700, light=(bx + 300, rows[1]))
    frame(words[2][0] + 0.3, bx + 15, by + 5, SW, SH, zoom=Z * 1.035, rot=0.1, strength=0.2, radius=2700, light=(bx + 300, rows[2]))
    frame(L(58) + 0.3, bx + 20, by + 10, SW, SH, zoom=Z * 1.045, rot=0.2, strength=0.2, radius=2700, light=(bx + 300, rows[3]))
    frame(E(58) - 0.15, bx + 25, by + 10, SW, SH, zoom=Z * 1.05, rot=0.25, strength=0.2, radius=2700, light=(bx + 300, rows[3]))

    # ================================================================ C  one sixth of the ball melts: line 59
    cx, cy = ctx.st(5, 2)
    t59 = L(59)
    head(f"THE 1% FEE  ·  ${F.P} EVERY MONTH, {F.YEARS} YEARS", cx - 1750, cy - 620, t59 - 0.4, align="left")
    t_takes, t_sixth, t_fin, t_60 = W(59, "takes"), W(59, "sixth"), W(59, "final"), W(59, "sixty")
    mb = add(MeltBall(cx - 820, cy + 70, 570, F.fee_share, t59 - 0.4, t_takes - 0.1, dur=0.85))
    add(Txt(f"THE BALL = {Kf(F.base)}, NO FEE", cx - 820, cy + 760, 100, t59 - 0.3, rgb=MUTE, track=0.07))
    rc = cx + 100
    add(Txt("THE FEE TAKES", rc, cy - 420, 105, t59 - 0.3, rgb=MUTE, align="left", track=0.08))
    add(Land(rc, cy - 160, 300, F.fee_lost, t_60, fmt=lambda v: "−" + Kf(v), rgb=ORANGE, align="left", spin_from=t59 - 0.3))
    add(Land(rc, cy + 120, 190, F.fee_share * 100, t_sixth, fmt=lambda v: f"{v:.0f}%  ≈  1/6", align="left", spin_from=t59 - 0.3))
    add(Txt("OF THE BALL", rc, cy + 240, 100, t_sixth + 0.2, rgb=MUTE, align="left", track=0.08))
    add(Land(rc, cy + 440, 150, F.fee1, t_fin, fmt=lambda v: "LEFT: " + Kf(v), align="left"))
    wx, wy = mb.wedge_xy(1.12)
    add(Rule((wx + 30, wy - 20), (rc - 60, cy - 250), t_60 - 0.25, dur=0.3, width=10, rgb=ORANGE, dash=(24, 16)))
    note(F.FEE_NOTE + "  ·  THE BALL'S AREA = THE BALANCE", cx + 800, cy + 760, t59 - 0.2, max_w=1800)
    frame(L(59) + 0.45, cx - 20, cy + 15, SW, SH, rot=0.2, strength=0.2, radius=2600, light=(cx - 820, cy))
    frame(t_takes + 0.25, cx - 15, cy + 15, SW, SH, zoom=Z * 1.02, rot=0.1, strength=0.2, radius=2400, light=(cx - 600, cy - 200))
    frame(t_sixth + 0.3, cx - 5, cy + 20, SW, SH, zoom=Z * 1.035, rot=0.0, strength=0.2, radius=2600, light=(rc + 300, cy))
    frame(t_60 + 0.2, cx + 5, cy + 20, SW, SH, zoom=Z * 1.045, rot=-0.1, strength=0.2, radius=2600, light=(rc + 300, cy - 150))
    frame(E(59) - 0.15, cx + 10, cy + 20, SW, SH, zoom=Z * 1.05, rot=-0.15, strength=0.2, radius=2600, light=(rc + 300, cy - 150))

    # ================================================================ D  inflation: what $100 buys; nominal vs real: lines 60-62
    dx, dy = ctx.st(5, 3)
    t60 = L(60)
    head("WHAT $100 BUYS  ·  " + F.INFL_NOTE, dx - 1750, dy - 620, t60 - 0.4, align="left")
    dbase = dy + 420
    hsc = 650.0 / 100                                               # $100 -> 650 px
    cw, cp = 130, 215
    cxs = [dx - 1650 + k * cp for k in range(len(F.buys))]          # years 0, 5, ... 30
    t_3, t_dbl, t_24, t_72 = W(60, "three"), W(60, "double"), W(60, "twenty-four"), W(60, "seventy-two")
    for k, (x, b) in enumerate(zip(cxs, F.buys)):
        add(Block(x - cw / 2, dbase - 100 * hsc, x + cw / 2, dbase, t60 - 0.4, rgb=ICE, dash=(22, 16), width=6, radius=4, z=5))
        tk = t_3 - 0.1 + 0.2 * k
        add(Strip(x - cw / 2, dbase - b * hsc, x + cw / 2, dbase, tk, dur=0.3, grow="up", width=7, sfx=(k == 0)))
        if k:
            add(Hatch(x - cw / 2 + 8, dbase - 100 * hsc + 8, x + cw / 2 - 8, dbase - b * hsc - 10, tk + 0.25, dur=0.3, rgb=ICE,
                      spacing=30, width=5, frame=False))
    add(Ruler(cxs[0] - 120, cxs[-1] + 120, dbase + 12, t60 - 0.4, size=85, dur=0.5,
              ticks=[(cxs[k], "YEAR 0" if k == 0 else str(5 * k)) for k in (0, 2, 4, 6)], minor=[cxs[k] for k in (1, 3, 5)]))
    add(Txt("$100", cxs[0], dbase - 100 * hsc - 50, 130, t60 - 0.4))
    t_41 = t_3 - 0.1 + 0.2 * 6 + 0.25
    add(Land(cxs[-1], dbase - F.buys[-1] * hsc - 50, 150, F.buys[-1], t_41, fmt=lambda v: f"${v:.0f}", rgb=ORANGE, spin_from=t60 - 0.4))
    x24 = cxs[0] + cp * 24 / 5
    add(Rule((x24, dbase - 4), (x24, dbase - 100 * hsc - 60), t_24 - 0.2, dur=0.4, width=10, rgb=ORANGE, dash=(24, 16), sfx=True))
    add(Txt("PRICES ×2", x24, dbase - 100 * hsc - 110, 110, t_24, rgb=ORANGE, track=0.05))
    add(Txt("72 ÷ 3 = 24 YEARS", x24, dbase - 100 * hsc - 250, 110, t_72 - 0.05, track=0.05))
    # right: the base-case pile; what it buys in today's money
    cols, cell, gap = 27, 34, 5
    pit = cell + gap
    px0 = dx + 120
    t351, t_only, t145 = W(61, "three hundred"), W(61, "only"), W(61, "one hundred")
    pile = add(Blocks(px0, dbase, [(F.BASE_IN_BLOCKS, "white"), (F.BASE_GROWTH_BLOCKS, "orange")], cols, cell, t60 - 0.35, gap=gap,
                      appear=0.5, steps=[dict(t=t_only - 0.1, a=F.REAL_BLOCKS, b=F.BASE_BLOCKS, state="melt", dur=0.9, order="rev")]))
    rcx = px0 + cols * pit + 40
    add(Land(rcx, dy - 40, 160, F.base, t351, fmt=Kf, align="left", spin_from=t60 - 0.35))
    t_nom, t_real, t_stat, t_act = W(62, "nominal"), W(62, "real"), W(62, "statement"), W(62, "actually")
    add(Tag("NOMINAL", rcx, dy + 10, 88, t_nom - 0.05, rgb=SIGN, text_rgb=WHITE, align="left"))
    add(Txt("ON PAPER", rcx, dy + 215, 95, t_stat, rgb=MUTE, align="left", track=0.08))
    add(Land(rcx, dy + 400, 180, F.base_real, t145, fmt=Kf, rgb=ORANGE, align="left", spin_from=t_only))
    add(Tag("REAL", rcx, dy + 440, 88, t_real - 0.05, rgb=ORANGE, align="left"))
    add(Txt("WHAT IT BUYS", rcx, dy + 650, 95, t_act, rgb=MUTE, align="left", track=0.08))
    note("DASHED: LOST TO 3% INFLATION", px0 + 524, dy + 560, t_only)
    note(F.UNIT + "  ·  " + F.EXAMPLE, dx - 900, dy + 760, t60 - 0.2)
    frame(L(60) + 0.45, dx - 20, dy - 10, SW, SH, rot=-0.2, strength=0.2, radius=2600, light=(dx - 900, dy))
    frame(t_dbl + 0.2, dx - 15, dy - 5, SW, SH, zoom=Z * 1.02, rot=-0.1, strength=0.2, radius=2500, light=(dx - 900, dy + 100))
    frame(t_72 + 0.2, dx - 10, dy + 0, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.2, radius=2400, light=(x24, dy - 150))
    frame(L(61) + 0.3, dx - 5, dy + 5, SW, SH, zoom=Z * 1.035, rot=0.1, strength=0.2, radius=2600, light=(px0 + 500, dy + 100))
    frame(t145 + 0.3, dx + 5, dy + 10, SW, SH, zoom=Z * 1.04, rot=0.15, strength=0.2, radius=2600, light=(rcx, dy + 100))
    frame(t_stat + 0.1, dx + 10, dy + 10, SW, SH, zoom=Z * 1.05, rot=0.2, strength=0.2, radius=2600, light=(rcx, dy + 50))
    frame(E(62) - 0.15, dx + 15, dy + 10, SW, SH, zoom=Z * 1.055, rot=0.25, strength=0.2, radius=2600, light=(rcx, dy + 150))

    # ================================================================ E  taxes: sheltered piles: lines 63-64
    ex, ey = ctx.st(5, 4)
    t63 = L(63)
    head(F.TAX_HEAD, ex - 1750, ey - 620, t63 - 0.4, align="left")
    t_tax, t_acc, t_grow = W(63, "taxes"), W(63, "accounts"), W(63, "grow")
    xc = melt_chip(ex + 640, ey - 620, "TAXES", t_tax, t63 - 0.4, size=120, cell=86)
    add(Txt("·  LEAK 3 OF 3", xc + 30, ey - 620, 100, t_tax + 0.15, rgb=MUTE, align="left", track=0.07))
    fxs = [ex - 1180, ex, ex + 1180]
    fyc = ey + 110
    cols, cell, gap = 12, 48, 7
    pit = cell + gap
    pw = cols * pit - gap
    t_c = [W(64, "the US"), W(64, "ISAs"), W(64, "tax-free")]
    for k, (x, (country, accts), tc) in enumerate(zip(fxs, F.TAX_EXAMPLES, t_c)):
        add(Blocks(x - pw / 2, fyc + 140, [(24, "white"), (36, "orange")], cols, cell, t63 - 0.35 + 0.1 * k, gap=gap, sfx=(k == 0),
                   waves=[(0, 48, t63 - 0.35 + 0.1 * k, 0.5), (48, 60, t_grow - 0.1 + 0.08 * k, 0.35)]))
        add(Fort(x, fyc, 1000, 640, t_acc - 0.1 + 0.2 * k, dur=0.8, thick=70, sfx=(k == 0)))
        add(Txt(country, x, fyc - 400, 170, tc, track=0.06))
        add(Txt(accts, x, fyc + 470, 110, tc + 0.15, rgb=MUTE, track=0.06))
    add(Stamp("RULES AND LIMITS VARY", ex, ey + 715, size=110, rot=-3, t_in=W(64, "vary") - 0.05, rgb=ORANGE))
    frame(L(63) + 0.45, ex + 10, ey + 20, SW, SH, rot=0.2, strength=0.2, radius=2600, light=(ex + 900, ey - 500))
    frame(t_acc + 0.3, ex + 5, ey + 25, SW, SH, zoom=Z * 1.02, rot=0.1, strength=0.2, radius=3000, light=(ex, fyc))
    frame(t_c[0] + 0.2, ex + 0, ey + 30, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.2, radius=2600, light=(fxs[0], fyc))
    frame(t_c[1] + 0.3, ex - 5, ey + 30, SW, SH, zoom=Z * 1.035, rot=-0.1, strength=0.2, radius=2600, light=(fxs[1], fyc))
    frame(t_c[2] + 0.4, ex - 10, ey + 35, SW, SH, zoom=Z * 1.04, rot=-0.15, strength=0.2, radius=2600, light=(fxs[2], fyc))
    frame(E(64) - 0.15, ex - 15, ey + 40, SW, SH, zoom=Z * 1.05, rot=-0.25, strength=0.2, radius=3000, light=(ex, ey + 300))

    # ================================================================ F  the leaks together: lines 65-66
    fx, fy = ctx.st(5, 5)
    t65 = L(65)
    head("LEVER 4 IN SHORT", fx - 1750, fy - 620, t65 - 0.4, align="left")
    fb = fy + 400
    vs = 760.0 / 7.0                                                # 7% -> 760 px
    w_ = 380
    xs = [fx - 1350, fx - 750, fx - 150, fx + 450]
    lv = [F.R * 100, F.NET_FEE * 100, F.real_net * 100]             # 7 -> 6 -> 2.91 (the levels after each step)
    yl = [fb - v * vs for v in lv]
    t_7, t_1, t_3_, t_left, t_rough = W(65, "seven"), W(65, "one percent"), W(65, "three percent"), W(66, "left"), W(66, "roughly")
    tw0 = t65 - 0.4
    for x, (top, bot) in zip(xs, ((yl[0], fb), (yl[0], yl[1]), (yl[1], yl[2]), (yl[2], fb))):     # skeletons
        add(Block(x - w_ / 2, top, x + w_ / 2, bot, tw0, rgb=ICE, dash=(26, 18), width=7, radius=6, z=5))
    add(Rule((xs[0] - w_ / 2 - 60, fb + 10), (xs[3] + w_ / 2 + 60, fb + 10), tw0, dur=0.4, width=10, rgb=INK))
    # 7 %
    add(Block(xs[0] - w_ / 2, yl[0], xs[0] + w_ / 2, fb, t_7 - 0.15, dur=0.4, rgb=ORANGE_FILL, grow="up", radius=6, sfx=True))
    add(Land(xs[0], yl[0] - 50, 170, lv[0], t_7, fmt=pct, spin_from=tw0))
    # -1 % fee, -3 % inflation: chunks that melt off (ice hatching, dashed rim)
    for x, (top, bot), t, lab in ((xs[1], (yl[0], yl[1]), t_1, "−1%"), (xs[2], (yl[1], yl[2]), t_3_, "−3%")):
        add(Hatch(x - w_ / 2 + 8, top + 8, x + w_ / 2 - 8, bot - 8, t - 0.1, dur=0.35, rgb=ICE, grow="down", spacing=34, width=6,
                  frame=False))
        add(Txt(lab, x, top - 50, 170, t, track=0.03))
    for i in range(3):                                              # dashed connectors at each level
        add(Rule((xs[i] + w_ / 2 + 10, yl[i]), (xs[i + 1] - w_ / 2 - 10, yl[i]), (t_7, t_1, t_3_)[i] + 0.25, dur=0.3, width=7, rgb=INK,
                 dash=(20, 14)))
    # what is left: the real return
    add(Block(xs[3] - w_ / 2, yl[2], xs[3] + w_ / 2, fb, t_left - 0.1, dur=0.4, rgb=ORANGE_FILL, grow="up", radius=6, sfx=True))
    add(Land(xs[3] + w_ / 2 + 80, yl[2] + 40, 260, F.real_net * 100, t_rough + 0.05, fmt=lambda v: f"≈ {v:.1f}%", rgb=ORANGE,
             align="left", spin_from=tw0))
    add(Txt("REAL, A YEAR", xs[3] + w_ / 2 + 90, yl[2] + 170, 110, W(66, "real") + 0.05, rgb=MUTE, align="left", track=0.08))
    for x, lab, t in zip(xs, ("RETURN, ASSUMED", "FEE", "INFLATION", "REAL RETURN"), (tw0, t_1, t_3_, t_left)):
        add(Txt(lab, x, fb + 130, 100, t, rgb=MUTE, track=0.07))
    add(Arrow((fx + 640, fy + 640), (fx - 1740, fy + 640), W(66, "year") - 0.3, dur=0.5, width=16, head=80, rgb=ORANGE, sfx=True))
    note(f"EXACTLY: 1.06 ÷ 1.03 − 1 = {F.real_net * 100:.1f}% A YEAR  ·  ASSUMED RATES", fx + 300, fy + 760, tw0 + 0.2)
    frame(L(65) + 0.45, fx + 0, fy + 0, SW, SH, rot=-0.2, strength=0.2, radius=2600, light=(xs[0], fy))
    frame(t_7 + 0.2, fx + 5, fy + 0, SW, SH, zoom=Z * 1.02, rot=-0.1, strength=0.2, radius=2600, light=(xs[0] + 200, fy - 100))
    frame(t_1 + 0.2, fx + 10, fy + 5, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.2, radius=2600, light=(xs[1], fy - 100))
    frame(t_3_ + 0.3, fx + 15, fy + 10, SW, SH, zoom=Z * 1.035, rot=0.1, strength=0.2, radius=2600, light=(xs[2], fy))
    frame(L(66) + 0.3, fx + 20, fy + 15, SW, SH, zoom=Z * 1.045, rot=0.2, strength=0.2, radius=2700, light=(xs[3] + 300, fy + 100))
    frame(E(66) + 0.1, fx + 25, fy + 15, SW, SH, zoom=Z * 1.05, rot=0.25, strength=0.2, radius=2800, light=(fx, fy + 300))
