"""Chapter 3  THE ARITHMETIC  (lines 30-45).  Lane 3; the camera runs LEFT -> RIGHT along it (in from the START side).

Stations (ctx.st(3, k), k in visiting order = left to right):
    A k=0  lines 30-31  Sharpe's title page, typeset for this film (Financial Analysts Journal, Jan/Feb 1991; "The Arithmetic
                        of Active Management"; William F. Sharpe); NOBEL LAUREATE points at the author (blue marker on the
                        name); the camera pushes in while a blue highlighter runs over the title word by word; stamp SIMPLE
    B k=1  lines 32-33  THE WHOLE MARKET (100%): one long bar; its left part turns green (INDEX), the rest white (ACTIVE);
                        brackets join them: INDEX + ACTIVE = THE MARKET (the split is an illustration)
    C k=2  lines 34-36  three bars on one scale: MARKET 8% = INDEX 8% = AVG ACTIVE $ 8% (before costs; illustration); then a
                        balance: +1 POINT (above the market) and -1 POINT (below) and the beam comes back level:
                        AVERAGE = THE MARKET
    D k=3  lines 37-39  a waterfall: 8% - 0.64% (hatched) = 7.36%; FOOLISHNESS? struck, the 7.36% ringed (arithmetic); the
                        hatched fee flies over and becomes the first layer of a hurdle: FEES 0.64%, then dashed layers
                        (size unknown) TRADING COSTS and TAXES SOONER (TAXABLE ACCOUNTS)
    E k=4  lines 40-43  a line chart: $100,000 at year 0, 30 YEARS, 7% assumed before fees (ILLUSTRATION); the green line
                        (index fee 0.05%) draws to $750,626, the white one (active fee 0.64%) to $635,843
    F k=5  lines 44-45  the two end values as bars on one scale; the gap hatched: $114,783 from 0.64% - 0.05% = 0.59 points a
                        year; then a small race (illustration): the field ends behind the pacer, ONE dot far ahead is
                        ringed: ? / WHICH ONE, BEFOREHAND?
Every number comes from ctx.F (facts.py). Keys stay in [L(30) - 0.3, E(45) + 0.4]; scene.py adds the turns.
"""
import numpy as np

import kit
from kit import Bars, LineChart, Num, Tag, Txt
from engine import PenMark, Stamp

from items import (WHITE as _W, Arrow, Balance, Block, Hatch, Marker, Ping, Race, Rule, Shift, TitlePage)


def build(film, doc, ctx):
    L, E, W, S, F = ctx.L, ctx.E, ctx.W, ctx.S, ctx.F
    add, cam, frame, head, note = ctx.add, ctx.cam, ctx.frame, ctx.head, ctx.note
    GREEN, WHITE = ctx.GREEN, ctx.WHITE
    SW, SH = ctx.SW, ctx.SH
    GREY = S.mute
    BAR = (46, 78, 130)                                                # a plain bar on the blueprint (money, not yet split)
    res = doc.res()
    Z = ctx.fit(SW, SH)

    def Land(x, y, size, value, t, **k):
        """A figure that lands at once on its word: no roll (start = value), so no frame ever shows a passing number."""
        return Num(x, y, size, value, t, dur=0.01, start=value, **k)
    assert WHITE == _W

    # ================================================================ A  Sharpe's paper (1991): lines 30-31
    ax, ay = ctx.st(3, 0)
    px, rcx = ax - 760, ax + 1000
    page = add(TitlePage(px, ay, 1480, 1560, L(30) - 0.75, kicker=F.SHARPE_JOURNAL,
                         title=list(F.SHARPE_TITLE), author=F.SHARPE_AUTHOR, size=170, rot=-0.6))
    assert F.SHARPE_YEAR == 1991
    t_nob, t_wil = W(30, "Nobel"), W(30, "William")
    # the push-in on the title (line 31) would cut 1991 / NOBEL LAUREATE / the arrow at the frame's right edge: they fade out
    # while still fully in frame (t_clr) and come back as the camera pulls out again (t_back), before SIMPLE lands
    t_clr, t_back = W(31, "Its") - 0.71, W(31, "Management") + 1.2         # 125.30 s (after "Sharpe"), 128.85 s
    ya = ay + page.author_y() - 30
    lxp = px - 1480 / 2 + 148
    aw = kit.text_width(res, F.SHARPE_AUTHOR, 75, "cond", 0.06)
    for t_a, t_b, first in ((L(30) - 0.7, t_clr, True), (t_back, None, False)):
        add(Txt(str(F.SHARPE_YEAR), rcx, ay - 380, 400, t_a if first else t_back, t_out=t_b))
        add(Tag("NOBEL LAUREATE", rcx, ay - 200, 115, t_nob - 0.05 if first else t_back + 0.05, rgb=WHITE, t_out=t_b, sfx=first))
        add(Arrow((rcx - 420, ay - 60), (px + 740 + 50, ya), t_nob + 0.35 if first else t_back + 0.15, dur=0.5 if first else 0.35,
                  width=12, head=60, rgb=WHITE, t_out=t_b))
    add(Marker(lxp + aw / 2, ya, aw + 40, 95, t_wil - 0.1, dur=0.4))
    spans = page.spans(res)
    for (cxy, wd), t in zip(spans, (W(31, "Arithmetic") - 0.15, W(31, "Active") - 0.2, W(31, "Management") - 0.05)):
        add(Marker(cxy[0], cxy[1], wd + 40, 150, t, dur=0.38, rot=-0.6))
    t_simple = W(31, "simple")
    add(Stamp("SIMPLE", rcx, ay + 380, size=170, rot=-6, t_in=t_simple - 0.04, rgb=WHITE))
    note("TITLE PAGE TYPESET FOR THIS FILM (RECREATION)", rcx, ay + 720, L(30) - 0.6, max_w=1550)
    tcx, tcy = spans[1][0]
    frame(L(30) + 0.5, ax - 100, ay, SW, SH, rot=-0.2, light=(px, ay - 300), radius=2500)
    frame(t_nob + 0.35, ax - 60, ay, SW, SH, zoom=Z * 1.02, rot=-0.1, light=(rcx, ay - 200), radius=2400)
    frame(t_wil + 0.2, ax - 120, ay + 10, SW, SH, zoom=Z * 1.03, rot=0.0, light=(px - 200, ay + 150), radius=2300)
    cam(W(31, "Arithmetic") + 0.05, tcx + 260, tcy - 40, 1.22, 0.1, radius=1700, strength=0.45, at=0.40, light=(tcx, tcy))
    cam(W(31, "Management") + 0.45, tcx + 290, tcy - 30, 1.25, 0.2, radius=1700, strength=0.45, at=0.40, light=(tcx, tcy + 100))
    frame(t_simple + 0.2, ax + 80, ay + 10, SW, SH, zoom=Z * 1.03, rot=0.2, light=(rcx - 300, ay + 200), radius=2700)
    frame(E(31) - 0.15, ax + 140, ay + 20, SW, SH, zoom=Z * 1.05, rot=0.3, light=(rcx, ay + 300), radius=2500)

    # ================================================================ B  the whole market = index + active: lines 32-33
    bx, by = ctx.st(3, 1)
    x0, x1 = bx - 1700, bx + 1700
    BW = x1 - x0
    xs = x0 + BW * 0.40                                              # the split: an illustration
    yt, yb = by - 330, by - 40
    t_ev = W(32, "every")
    add(Txt("THE WHOLE MARKET", x0, by - 430, 190, L(32) - 0.6, align="left"))
    add(Land(x1, by - 430, 190, 100, W(32, "market"), suffix="%", align="right", spin_from=L(32) + 0.1))
    add(Block(x0, yt, x1, yb, L(32) - 0.5, dur=0.4, dash=(40, 28), width=8, rgb=GREY, radius=12))
    add(Block(x0, yt, x1, yb, t_ev - 0.05, dur=1.1, rgb=BAR, glow=False, radius=12))
    t_ix, t_ac, t_tog = W(33, "index"), W(33, "rest"), W(33, "Together")
    add(Block(x0, yt, xs - 8, yb, t_ix - 0.2, dur=0.5, rgb=GREEN, radius=12))
    add(Block(xs + 8, yt, x1, yb, t_ac - 0.1, dur=0.7, rgb=WHITE, radius=12))

    def bracket(l, r, y, t, rgb, up=40):
        add(Rule((l, y), (r, y), t, dur=0.35, width=10, rgb=rgb))
        add(Rule((l, y), (l, y - up), t, dur=0.15, width=10, rgb=rgb))
        add(Rule((r, y), (r, y - up), t, dur=0.15, width=10, rgb=rgb))
    bracket(x0 + 10, xs - 30, by + 50, t_ix, GREEN)
    bracket(xs + 30, x1 - 10, by + 50, t_ac + 0.1, WHITE)
    add(Txt("INDEX", (x0 + xs) / 2, by + 200, 140, t_ix + 0.1, rgb=GREEN, track=0.1))
    add(Txt("ACTIVE", (xs + x1) / 2, by + 200, 140, W(33, "managed"), track=0.1))
    bracket(x0 + 10, x1 - 10, by + 300, t_tog - 0.1, WHITE, up=50)
    add(Rule((bx, by + 300), (bx, by + 350), t_tog + 0.15, dur=0.15, width=10, rgb=WHITE))
    add(Txt("INDEX + ACTIVE = THE MARKET", bx, by + 520, 170, t_tog + 0.3, max_w=3300))
    note("HOW THE MARKET SPLITS BETWEEN INDEX AND ACTIVE: ILLUSTRATION", bx, by + 680, t_ix, max_w=3400)
    frame(L(32) + 0.45, bx - 120, by, SW, SH, rot=-0.2, light=(x0 + 700, by - 250), radius=2700)
    frame(W(32, "market") + 0.2, bx - 70, by, SW, SH, zoom=Z * 1.02, rot=-0.1, light=(bx, by - 200), radius=3000)
    frame(t_ix + 0.2, bx - 30, by, SW, SH, zoom=Z * 1.03, rot=0.0, light=(x0 + 700, by), radius=2500)
    frame(t_ac + 0.3, bx + 30, by + 10, SW, SH, zoom=Z * 1.03, rot=0.1, light=(x1 - 1000, by), radius=2600)
    frame(t_tog + 0.3, bx + 80, by + 30, SW, SH, zoom=Z * 1.05, rot=0.2, light=(bx, by + 350), radius=3000)
    frame(E(33) - 0.15, bx + 120, by + 40, SW, SH, zoom=Z * 1.06, rot=0.3, light=(bx, by + 400), radius=3000)

    # ================================================================ C  8% = 8% = 8%; zero-sum before costs: lines 34-36
    cx, cy = ctx.st(3, 2)
    bxs = cx - 930
    landed = lambda v: f"{v:.0f}%" if v > F.MKT - 0.01 else ""      # noqa: E731  (a value shows only once its bar has landed)
    t8a, t8b, t8c = W(34, "eight"), W(34, "eight", nth=1), W(35, "eight")
    bars = add(Bars(bxs, cy + 300, [
        dict(label="MARKET", value=F.MKT, t=t8a - 0.25, dur=0.3, rgb=WHITE, t_label=L(34) - 0.3),
        dict(label="INDEX", value=F.MKT, t=t8b - 0.25, dur=0.3, rgb=GREEN, t_label=W(34, "Index") - 0.2),
        dict(label="AVG ACTIVE $", sub="BEFORE COSTS", value=F.MKT, t=t8c - 0.25, dur=0.3, rgb=WHITE, t_label=W(35, "average") - 0.2),
    ], height=650, bar_w=330, pitch=560, t_in=L(34) - 0.5, fmt=landed, vmax=F.MKT, label_size=100, sub_size=84, value_size=200))
    for k in range(3):                                               # three empty slots wait for their bars
        add(Block(bars.bar_x(k) - 175, bars.bar_top(k), bars.bar_x(k) + 175, cy + 300, L(34) - 0.45 + 0.1 * k, dur=0.3, dash=(30, 22),
                  width=8, rgb=GREY, radius=10))
    for k, t in ((0, t8b), (1, t8c)):
        add(Txt("=", (bars.bar_x(k) + bars.bar_x(k + 1)) / 2, bars.bar_top(0) - 50, 170, t + 0.1, rgb=GREY))
    head("ONE YEAR, BEFORE COSTS  ·  ILLUSTRATION", bxs, cy - 640, L(34) - 0.5, size=100)
    blx = cx + 1010
    t_zero, t_beat, t_anot = W(36, "zero"), W(36, "beats"), W(36, "another")
    head("ZERO-SUM, BEFORE COSTS  ·  ILLUSTRATION", blx, cy - 640, t_zero - 0.2, size=100)
    add(Balance(blx, cy - 300, t_zero - 0.3, left=dict(text="+1 POINT", label="ABOVE THE MARKET", t=t_beat - 0.15, rgb=WHITE),
                right=dict(text="−1 POINT", label="BELOW THE MARKET", t=t_anot - 0.1, rgb=GREY),
                tilts=(8.0, 0.0), half=520, drop=380, pan_w=470, box=(440, 230), text_size=150, label_size=88, accent=WHITE))
    add(Txt("AVERAGE = THE MARKET", blx, cy + 640, 130, t_anot + 0.3))
    note(F.DISCLAIMER, cx, cy + 765, L(34) - 0.5, max_w=3500)
    frame(L(34) + 0.45, bxs, cy - 100, 2000, 1300, rot=-0.2, light=(bars.bar_x(0), cy - 200), radius=2200)
    frame(t8b + 0.3, bxs + 30, cy - 100, 2000, 1300, zoom=ctx.fit(2000, 1300) * 1.02, rot=-0.1, light=(bars.bar_x(1), cy - 200), radius=2200)
    frame(t8c + 0.3, bxs + 60, cy - 90, 2000, 1300, zoom=ctx.fit(2000, 1300) * 1.03, rot=0.0, light=(bars.bar_x(2), cy - 150), radius=2200)
    frame(L(36) + 0.5, cx + 60, cy, SW, SH, rot=0.1, light=(blx, cy - 100), radius=2400)
    frame(t_beat + 0.3, cx + 120, cy + 10, SW, SH, zoom=Z * 1.03, rot=0.2, light=(blx, cy), radius=2300)
    frame(E(36) - 0.15, cx + 160, cy + 20, SW, SH, zoom=Z * 1.05, rot=0.3, light=(blx, cy + 250), radius=2400)

    # ================================================================ D  8% - 0.64% = 7.36%; more costs, a taller hurdle: lines 37-39
    dx, dy = ctx.st(3, 3)
    wb, k = dy + 280, 90.0                                          # the baseline; world px per percentage point
    c1, c2, c3 = dx - 1560, dx - 920, dx - 280
    hw = 190
    fee = F.FEE_ACTIVE * 100
    top1, top3 = wb - F.MKT * k, wb - F.AVG_ACTIVE_NET * k
    assert abs((top3 - top1) - fee * k) < 1e-6
    add(Rule((c1 - 280, wb), (c3 + 280, wb), L(37) - 0.7, dur=0.5, width=10, rgb=GREY))
    add(Block(c1 - hw, top1, c1 + hw, wb, L(37) - 0.6, dur=0.5, grow="up", rgb=WHITE, radius=8))
    add(Txt(f"{F.MKT:.0f}%", c1, top1 - 40, 190, L(37) - 0.5))
    t_costs, t_fee, t_less = W(37, "costs"), W(37, "fee"), W(37, "less")
    add(Rule((c1 + hw, top1), (c2 - hw, top1), t_costs - 0.2, dur=0.3, width=6, rgb=GREY, dash=(20, 14)))
    add(Hatch(c2 - hw, top1, c2 + hw, top3, t_costs - 0.1, dur=0.4, grow="down", spacing=26, width=6))
    add(Txt(f"−{fee:.2f}%", c2, top1 - 40, 170, t_fee - 0.05))
    add(Rule((c2 + hw, top3), (c3 - hw, top3), t_fee + 0.2, dur=0.3, width=6, rgb=GREY, dash=(20, 14)))
    add(Block(c3 - hw, top3, c3 + hw, wb, t_less - 0.45, dur=0.4, grow="up", rgb=WHITE, radius=8))
    add(Land(c3, top3 - 40, 230, F.AVG_ACTIVE_NET, t_less, decimals=2, suffix="%", hit=0.2, spin_from=L(37) + 0.3))
    for x, lab, t, rgb in ((c1, "MARKET", L(37) - 0.5, GREY), (c2, "− AVG FEE", t_costs, GREY), (c3, "= AVG ACTIVE $", t_less - 0.4, WHITE)):
        add(Txt(lab, x, wb + 125, 105, t, rgb=rgb, track=0.05, max_w=560))
    note(f"ILLUSTRATION  ·  FEE: {F.FEE_LABEL}", dx, dy + 650, L(37) - 0.5, max_w=3500)
    note(F.DISCLAIMER, dx, dy + 760, L(37) - 0.5, max_w=3500)
    # line 38, right of the waterfall: not foolishness (struck); the 7.36% ringed: arithmetic
    t_fool, t_ar, t_off = W(38, "foolish"), W(38, "arithmetic"), L(39) - 0.15
    qx = dx + 960
    add(Txt("FOOLISHNESS?", qx, dy - 260, 190, t_fool - 0.25, rgb=GREY, track=0.06, t_out=t_off))
    add(PenMark("strike", qx, dy - 325, 1150, 50, t_in=t_fool + 0.3, dur=0.3, width=16, seed=6, rgb=WHITE, t_out=t_off))
    add(PenMark("ellipse", c3, top3 - 120, 620, 330, t_in=t_ar - 0.05, dur=0.5, width=14, seed=11, rgb=WHITE))
    add(Arrow((qx - 420, dy - 30), (c3 + 330, top3 - 60), t_ar, dur=0.4, width=12, head=60, rgb=WHITE, t_out=t_off))
    add(Txt("ARITHMETIC", qx, dy + 120, 220, t_ar - 0.05, t_out=t_off))
    # the hurdle, taller, built where line 38 stood: the fee (to scale), then trading costs and taxes (dashed: no figure)
    hx, hh, LH = dx + 760, 230, 220
    t_fees, t_only, t_trade, t_tax = W(39, "fees"), W(39, "only"), W(39, "trade"), W(39, "taxes")
    h1 = fee * k
    layers = [(wb - h1, wb, t_fees - 0.1), (wb - h1 - LH, wb - h1, t_trade - 0.15), (wb - h1 - 2 * LH, wb - h1 - LH, t_tax - 0.15)]
    add(Shift(Hatch(hx - hh, wb - h1, hx + hh, wb, t_fees - 0.1, dur=0.01, spacing=26, width=6),
              a=(c2 - hx, top1 - (wb - h1)), b=(0, 0), t0=t_fees - 0.1, dur=0.55))
    for (y0, y1, t) in layers[1:]:
        add(Block(hx - hh, y0 + 6, hx + hh, y1 - 6, t, dur=0.3, dash=(22, 14), width=8, rgb=WHITE, radius=6))
        add(Hatch(hx - hh + 14, y0 + 20, hx + hh - 14, y1 - 20, t + 0.05, dur=0.3, grow="up", spacing=40, width=5, frame=False, alpha=0.55))
        add(Txt("?", hx, (y0 + y1) / 2 + 45, 130, t + 0.2, rgb=WHITE))
    post_tops = (wb - h1 - 40, wb - h1 - LH - 40, wb - h1 - 2 * LH - 40)
    seg = [(wb, post_tops[0], t_fees + 0.3), (post_tops[0], post_tops[1], t_trade - 0.15), (post_tops[1], post_tops[2], t_tax - 0.15)]
    for (ya_, yb_, t) in seg:
        for xx in (hx - hh - 50, hx + hh + 50):
            add(Rule((xx, ya_), (xx, yb_), t, dur=0.3, width=22, rgb=GREY))
    labx = hx + hh + 120
    add(Txt(f"FEES  {fee:.2f}%", labx, wb - h1 / 2 + 38, 105, t_fees + 0.2, align="left", track=0.05))
    add(Txt("TRADING COSTS", labx, (layers[1][0] + layers[1][1]) / 2 + 38, 105, t_trade, align="left", track=0.05))
    add(Txt("TAXES SOONER", labx, (layers[2][0] + layers[2][1]) / 2 + 5, 105, t_tax, align="left", track=0.05))
    add(Txt("(TAXABLE ACCOUNTS)", labx, (layers[2][0] + layers[2][1]) / 2 + 105, 84, t_tax + 0.3, rgb=GREY, align="left", track=0.05))
    add(Tag("THE HURDLE", hx, post_tops[2] - 220, 110, t_only - 0.1, rgb=WHITE))
    add(Txt("DASHED: NO FIGURE", hx, wb + 125, 90, t_trade + 0.3, rgb=GREY, track=0.06))
    frame(L(37) + 0.45, dx - 200, dy, SW, SH, rot=-0.2, light=(c2, dy - 300), radius=2400)
    frame(t_fee + 0.3, dx - 150, dy, SW, SH, zoom=Z * 1.02, rot=-0.1, light=(c2, dy - 450), radius=2300)
    frame(t_less + 0.25, dx - 100, dy + 10, SW, SH, zoom=Z * 1.03, rot=0.0, light=(c3, dy - 300), radius=2300)
    frame(t_fool + 0.25, dx - 40, dy + 10, SW, SH, zoom=Z * 1.03, rot=0.1, light=(qx - 200, dy - 200), radius=2600)
    frame(t_ar + 0.3, dx, dy + 20, SW, SH, zoom=Z * 1.04, rot=0.1, light=(c3 + 500, dy - 150), radius=2700)
    frame(t_trade + 0.2, dx + 120, dy + 10, SW, SH, zoom=Z * 1.04, rot=0.2, light=(hx + 200, dy - 50), radius=2400)
    frame(E(39) - 0.15, dx + 180, dy + 20, SW, SH, zoom=Z * 1.06, rot=0.3, light=(hx + 200, dy - 100), radius=2300)

    # ================================================================ E  a small fee over 30 years (illustration): lines 40-43
    ex, ey = ctx.st(3, 4)
    yrs = range(F.YEARS + 1)
    t_g, t_w = W(42, "grows") - 0.75, W(43, "active") - 0.35
    t750, t636 = W(42, "seven"), W(43, "six")
    assert t_g + 1.35 <= t750 and t_w + 1.2 <= t636
    ch = add(LineChart(ex - 300, ey - 170, 2600, 1000, [
        dict(values=[F.grow(F.FEE_INDEX, y) for y in yrs], t=t_g, dur=1.35, rgb=GREEN, glow=True, width=20),
        dict(values=[F.grow(F.FEE_ACTIVE, y) for y in yrs], t=t_w, dur=1.2, rgb=WHITE, width=16),
    ], t_in=L(40) - 0.5, y_min=0, y_max=800_000, x_labels=[(0.0, "YEAR 0"), (1 / 3, "10"), (2 / 3, "20")],
        y_labels=[(100_000, "$100K"), (400_000, "$400K"), (700_000, "$700K")], label_size=120, tick_size=90, width=16))
    sx, sy = ch.point(0, 0)
    gx, gy = ch.point(0, F.YEARS)
    wx, wy = ch.point(1, F.YEARS)
    add(Ping(sx, sy, 90, W(41, "seven") + 0.3, n=1, rgb=WHITE, sfx=False))
    add(Land(sx + 30, sy + 165, 150, F.P0, W(40, "one"), prefix="$", align="left", spin_from=L(40) + 0.4))
    add(Txt("30 YEARS", ex + 1000, ey + 330 + 112, 110, W(40, "thirty"), align="right", track=0.06))
    assert F.YEARS == 30 and F.GROSS == 0.07
    add(Land(sx + 60, ey - 420, 300, F.GROSS * 100, W(41, "seven"), suffix="%", align="left", hit=0.2, spin_from=L(41)))
    add(Txt("ASSUMED, BEFORE FEES", sx + 60, ey - 290, 100, W(41, "before") - 0.1, rgb=GREY, align="left", track=0.06))
    add(Tag("ILLUSTRATION", sx + 60, ey - 230, 90, W(41, "illustration") - 0.05, rgb=WHITE, align="left"))
    nx = gx + 90
    add(Txt(f"INDEX FEE {F.FEE_INDEX * 100:.2f}%", nx, gy - 175, 100, W(42, "index") - 0.1, rgb=GREEN, align="left", track=0.06))
    add(Land(nx, gy - 20, 180, F.END_INDEX, t750, prefix="$", rgb=GREEN, align="left", hit=0.2, spin_from=t_g, max_w=780))
    add(Land(nx, wy + 160, 180, F.END_ACTIVE, t636, prefix="$", align="left", hit=0.2, spin_from=t_w, max_w=780))
    add(Txt(f"ACTIVE FEE {F.FEE_ACTIVE * 100:.2f}%", nx, wy + 275, 100, W(43, "active") - 0.1, align="left", track=0.06))
    note(f"HYPOTHETICAL  ·  FEES: {F.FEE_LABEL}  ·  ICI", ex, ey + 600, L(40) - 0.3, max_w=3500)
    note(F.DISCLAIMER, ex, ey + 705, L(40) - 0.3, max_w=3500)
    frame(L(40) + 0.45, ex - 150, ey, SW, SH, rot=-0.2, light=(sx + 300, ey + 100), radius=2600)
    frame(W(40, "thirty") + 0.3, ex - 100, ey, SW, SH, zoom=Z * 1.02, rot=-0.1, light=(ex + 400, ey + 250), radius=2800)
    frame(W(41, "seven") + 0.35, ex - 120, ey - 10, SW, SH, zoom=Z * 1.03, rot=0.0, light=(sx + 400, ey - 350), radius=2400)
    frame(L(42) + 0.4, ex - 40, ey - 10, SW, SH, zoom=Z * 1.03, rot=0.1, light=(ex, ey - 200), radius=2800)
    frame(t750 + 0.3, ex + 80, ey - 20, SW, SH, zoom=Z * 1.05, rot=0.2, light=(gx + 300, gy), radius=2300)
    frame(t636 + 0.3, ex + 140, ey - 10, SW, SH, zoom=Z * 1.06, rot=0.3, light=(gx + 300, (gy + wy) / 2 + 100), radius=2300)
    frame(E(43) - 0.15, ex + 170, ey, SW, SH, zoom=Z * 1.07, rot=0.3, light=(gx + 300, (gy + wy) / 2 + 100), radius=2400)

    # ================================================================ F  the gap; can you pick the winners? lines 44-45
    fx, fy = ctx.st(3, 5)
    fb, kk = fy + 300, 900.0 / F.END_INDEX
    gxb, wxb, bw2 = fx - 1500, fx - 900, 190
    h_i, h_a = F.END_INDEX * kk, F.END_ACTIVE * kk
    add(Rule((gxb - 300, fb), (wxb + 300, fb), L(44) - 0.8, dur=0.5, width=10, rgb=GREY))
    add(Block(gxb - bw2, fb - h_i, gxb + bw2, fb, L(44) - 0.7, dur=0.5, grow="up", rgb=GREEN, radius=8))
    add(Block(wxb - bw2, fb - h_a, wxb + bw2, fb, L(44) - 0.6, dur=0.5, grow="up", rgb=WHITE, radius=8))
    for x, lab, val, rgb in ((gxb, "INDEX FEE", F.END_INDEX, GREEN), (wxb, "ACTIVE FEE", F.END_ACTIVE, WHITE)):
        add(Txt(lab, x, fb + 115, 95, L(44) - 0.6, rgb=rgb, track=0.06))
        add(Txt(f"${val:,.0f}", x, fb + 250, 130, L(44) - 0.5, rgb=rgb, max_w=560))
    t_gap, t_115, t_lt = W(44, "gap"), W(44, "one"), W(44, "less")
    add(Rule((gxb + bw2, fb - h_i), (wxb + bw2 + 40, fb - h_i), t_gap - 0.3, dur=0.3, width=6, rgb=GREY, dash=(20, 14)))
    add(Hatch(wxb - bw2, fb - h_i, wxb + bw2, fb - h_a, t_gap - 0.15, dur=0.35, grow="down", spacing=30, width=7))
    gtx = fx - 560
    add(Txt("THE GAP", gtx, fy - 640, 110, t_gap - 0.05, rgb=GREY, align="left", track=0.1))
    add(Land(gtx, fy - 400, 280, F.FEE_GAP, t_115, prefix="$", align="left", hit=0.3, spin_from=t_gap + 0.1, max_w=1050))
    add(Txt(f"{F.FEE_ACTIVE * 100:.2f}% − {F.FEE_INDEX * 100:.2f}% FEES", gtx, fy - 240, 105, t_lt - 0.15, rgb=GREY, align="left", track=0.05))
    add(Txt(f"= {F.FEE_DIFF_PTS:.2f} POINTS A YEAR", gtx, fy - 100, 120, t_lt + 0.05, align="left", track=0.05))
    add(PenMark("underline", gtx + 470, fy - 70, 940, 30, t_in=t_lt + 0.4, dur=0.4, width=12, seed=3, rgb=WHITE))
    note("$100,000  ·  30 YEARS  ·  7% A YEAR BEFORE FEES, ASSUMED  ·  ILLUSTRATION", fx - 700, fy + 660, L(44) - 0.5, max_w=2100)
    note(F.DISCLAIMER, fx, fy + 765, L(44) - 0.5, max_w=3500)
    # the race (illustration): the average loses; one dot far ahead: can you know which one beforehand?
    t_lose, t_win, t_adv = W(45, "lose"), W(45, "winners"), W(45, "advance")
    race = add(Race(fx + 520, fx + 1780, fy - 100, fy + 440, L(45) - 0.25, t_lose + 0.1, n=25, lanes=5, behind=24, pace=0.42, seed=21,
                    t_dim=t_lose + 0.25, t_in=L(45) - 0.6))
    i_lead = int(np.where(~race.isb)[0][0])
    race.f[i_lead], race.lane[i_lead], race.jy[i_lead] = 0.90, 1, 0.0   # the one fund far ahead, in the 2nd lane (an illustration)
    lx_ = race.x0 + race.f[i_lead] * (race.x1 - race.x0)
    ly_ = race.lane_y(race.lane[i_lead]) + race.jy[i_lead]
    head("ONE DOT = ONE FUND  ·  ILLUSTRATION", fx + 1150, fy - 560, L(45) - 0.6, size=90)
    add(Txt("INDEX", race.pacer_x(1e9), race.pacer_y - 80, 84, t_lose + 0.2, rgb=GREEN, track=0.1))
    add(PenMark("ellipse", lx_, ly_, 190, 190, t_in=t_win + 0.05, dur=0.45, width=12, seed=9, rgb=WHITE))
    add(Txt("?", lx_, ly_ - 190, 300, t_win + 0.3))
    add(Txt("WHICH ONE, BEFOREHAND?", fx + 1150, fy + 590, 120, t_adv - 0.2, track=0.05, max_w=1150))
    frame(L(44) + 0.45, fx - 300, fy, SW, SH, rot=-0.2, light=(wxb, fy - 400), radius=2500)
    frame(t_lt + 0.2, fx - 220, fy + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, light=(gtx + 300, fy - 300), radius=2400)
    frame(L(45) + 0.4, fx + 120, fy, SW, SH, zoom=Z * 1.03, rot=0.1, light=(fx + 1200, fy), radius=2500)
    frame(t_win + 0.3, fx + 220, fy + 10, SW, SH, zoom=Z * 1.05, rot=0.2, light=(lx_, ly_), radius=2200)
    frame(E(45) + 0.1, fx + 260, fy + 20, SW, SH, zoom=Z * 1.06, rot=0.3, light=(lx_ - 100, ly_ + 100), radius=2300)
