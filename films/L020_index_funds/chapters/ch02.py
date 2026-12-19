"""Chapter 2  TWO WAYS TO RUN  (lines 16-29).  Lane 2; the camera runs RIGHT -> LEFT along it (in from the FINISH side).

Stations (ctx.st(2, k), k in visiting order = right to left; inside a station the camera drifts left too):
    A k=0  lines 16-17  1975: a name card JOHN BOGLE (founder of Vanguard); 1976: a typeset card FIRST INDEX INVESTMENT
                        TRUST (Aug 31, 1976, tracks the S&P 500); a navy stamp FLOP lands on the card on "flopped"
    B k=1  line 18      the goal as a tall dashed gauge ($150M) and what it raised as a green sliver at its foot ($11.3M),
                        on ONE scale, a dashed tick at a tenth: UNDER A TENTH, 7.5% OF THE GOAL
    C k=2  lines 19-21  ACTIVE MANAGEMENT: a white runner breaks out of its lane ahead of the green pacer (AHEAD OF THE
                        PACER?); the list again, worked by a manager: a magnifier sweeps it (RESEARCH), four rows ringed
                        (PICK), the rest fade (SKIP), rings dropped and new ones drawn (TRADE), an arrow back: AGAIN
    D k=3  lines 22-23  the exchange-hall photo (P02, A STOCK EXCHANGE) with RESEARCH / TRADING tags and a hatched bill
                        (COSTS) -> HIGHER FEES; a fund fact sheet (ILLUSTRATION), its EXPENSE RATIO row ringed:
                        % OF YOUR MONEY, EVERY YEAR
    E k=4  lines 24-26  one $10,000 bar per fund type, true scale: the active fee sliver (0.64%, white) and the index fee
                        hair-line (0.05%, green); a lens enlarges the last $100 of each: $64 (hatched) vs $5 (green)
    F k=5  lines 27-29  side view: hurdles pop up at YEAR 1 ... YEAR 6 in the active lane (the fee, every year); the white
                        runner jumps every one and only draws level with the pacer (=); a card slides in at the lane end:
                        1991 / ON AVERAGE? and a navy stamp NO on "cannot" (chapter 3 opens on that paper)
Every number comes from ctx.F (facts.py). Keys stay in [L(16) - 0.3, E(29) + 0.4]; scene.py adds the turn.
"""
import math

import kit
from kit import Num, Tag, Txt
from engine import PenMark, Print, Stamp

from items import (PAPER_INK, Arrow, Block, FactSheet, Hatch, Hurdle, NoteCard, PathRunner, PickSheet, Rule, Runner, Shift)


def build(film, doc, ctx):
    L, E, W, S, F = ctx.L, ctx.E, ctx.W, ctx.S, ctx.F
    add, cam, frame, head, note = ctx.add, ctx.cam, ctx.frame, ctx.head, ctx.note
    GREEN, WHITE = ctx.GREEN, ctx.WHITE
    SW, SH = ctx.SW, ctx.SH
    GREY = S.mute
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731
    year = lambda v: f"{v:.0f}"                                                        # noqa: E731
    Z = ctx.fit(SW, SH)

    def Land(x, y, size, value, t, **k):
        """A figure that lands at once on its word: no roll (start = value), so no frame ever shows a passing number."""
        return Num(x, y, size, value, t, dur=0.01, start=value, **k)

    # ================================================================ A  1975 Bogle, 1976 the first index fund, FLOP: lines 16-17
    ax, ay = ctx.st(2, 0)
    lx, rx = ax - 950, ax + 830
    t75, t76 = W(16, "seventy"), W(17, "seventy")
    add(Land(lx, ay - 400, 440, F.VANGUARD_FOUNDED, t75, fmt=year, hit=0.2, spin_from=L(16) - 0.75))
    add(NoteCard(lx, ay + 230, 1300, 640, W(16, "John") - 0.2, title="JOHN BOGLE", t_title=W(16, "John") - 0.1, title_size=200,
                 lines=[("FOUNDER OF VANGUARD", W(16, "founded"))], line_size=115, rot=-1.2))
    add(Arrow((lx + 480, ay - 560), (rx - 480, ay - 560), L(17) - 0.15, dur=0.45, width=12, head=60, rgb=GREY))
    add(Land(rx, ay - 400, 440, F.FIRST_INDEX_YEAR, t76, fmt=year, hit=0.2, spin_from=W(16, "founded")))
    t_card = W(17, "launched") - 0.15
    card = add(NoteCard(rx, ay + 255, 1660, 790, t_card, kicker="VANGUARD", title=F.FIRST_INDEX_NAME, t_title=W(17, "first") - 0.1,
                        title_size=150, lines=[(f"LAUNCHED {F.FIRST_INDEX_LAUNCHED}", W(17, "fund")), ("TRACKS THE S&P 500", W(17, "everyday"))],
                        line_size=110, rot=1.0))
    t_flop = W(17, "flopped")
    add(Stamp("FLOP", rx + 560, ay + 545, size=165, rot=-9, t_in=t_flop - 0.04, rgb=PAPER_INK))
    note(f"{F.SRC_VANGUARD}  ·  CARDS TYPESET FOR THIS FILM", rx, ay + 760, t_card + 0.3, max_w=1700)
    assert card is not None
    frame(L(16) + 0.5, ax - 380, ay, SW, SH, zoom=Z * 1.06, rot=-0.2, light=(lx, ay - 100), radius=2400)
    frame(W(16, "Bogle") + 0.2, ax - 420, ay + 10, SW, SH, zoom=Z * 1.08, rot=-0.1, light=(lx, ay + 200), radius=2300)
    frame(L(17) + 0.45, ax + 60, ay + 10, SW, SH, zoom=Z * 1.03, rot=0.1, light=(rx, ay - 100), radius=2400)
    frame(W(17, "everyday") + 0.2, ax + 40, ay + 20, SW, SH, zoom=Z * 1.04, rot=0.2, light=(rx, ay + 250), radius=2300)
    frame(E(17) - 0.15, ax - 20, ay + 30, SW, SH, zoom=Z * 1.06, rot=0.3, light=(rx + 300, ay + 380), radius=2200)

    # ================================================================ B  the goal vs what it raised, one scale: line 18
    bx, by = ctx.st(2, 1)
    gx0, gx1, gy0, gy1 = bx - 1250, bx - 690, by - 720, by + 640
    gh = gy1 - gy0
    frac = F.FIRST_INDEX_RAISED / F.FIRST_INDEX_TARGET
    assert abs(frac - 0.0753) < 0.001
    t150, t113 = W(18, "fifty"), W(18, "eleven")
    head(f"RAISING THE MONEY  ·  {F.FIRST_INDEX_YEAR}", bx + 900, by - 640, L(18) - 0.5, size=105)
    add(Block(gx0, gy0, gx1, gy1, L(18) - 0.55, dur=0.6, dash=(48, 32), width=12, rgb=WHITE, radius=10))
    add(Block(gx0 + 16, gy1 - gh * frac, gx1 - 16, gy1 - 8, t113 - 0.15, dur=0.3, grow="up", rgb=GREEN, radius=6))
    y10 = gy1 - gh * 0.10
    add(Rule((gx0 - 110, y10), (gx1 + 110, y10), t113 + 0.25, dur=0.35, width=8, rgb=WHITE, dash=(26, 18)))
    add(Txt("A TENTH", gx0 - 140, y10 + 32, 90, t113 + 0.35, rgb=GREY, align="right", track=0.06))
    lab = gx1 + 130
    add(Txt("THE GOAL", lab, gy0 + 85, 110, L(18) + 0.05, rgb=GREY, align="left", track=0.08))
    add(Land(lab, gy0 + 380, 300, F.FIRST_INDEX_TARGET, t150, fmt=lambda v: f"${v / 1e6:.0f}M", align="left", hit=0.15,
            spin_from=L(18) + 0.05))
    add(Txt("RAISED", lab, gy1 - 300, 110, t113 - 0.3, rgb=GREY, align="left", track=0.08))
    add(Land(lab, gy1 - 10, 300, F.FIRST_INDEX_RAISED, t113, fmt=lambda v: f"${v / 1e6:.1f}M", align="left", rgb=GREEN, hit=0.2,
            spin_from=t113 - 0.3))
    cx2 = bx + 980
    t_tenth = W(18, "three") - 0.1
    add(Txt("UNDER A TENTH", cx2, by + 60, 230, t_tenth, max_w=1500))
    add(Txt(f"{frac * 100:.1f}% OF THE GOAL", cx2, by + 220, 120, t_tenth + 0.2, rgb=GREY, track=0.06))
    note(F.SRC_VANGUARD, cx2, by + 640, L(18) - 0.3)
    frame(L(18) + 0.45, bx + 120, by, SW, SH, rot=0.2, light=(gx0 + 300, by - 200), radius=2400)
    frame(t150 + 0.3, bx + 60, by, SW, SH, zoom=Z * 1.02, rot=0.1, light=(lab + 250, gy0 + 250), radius=2300)
    frame(t113 + 0.25, bx - 20, by + 20, SW, SH, zoom=Z * 1.04, rot=-0.1, light=(gx1, gy1 - 150), radius=2300)
    frame(E(18) - 0.1, bx - 80, by + 20, SW, SH, zoom=Z * 1.05, rot=-0.2, light=(cx2, by + 100), radius=2400)

    # ================================================================ C  the other way: beat the index; research, pick, skip, trade: lines 19-21
    cx, cy = ctx.st(2, 2)
    # right: a short two-lane track; the white runner breaks out of its lane ahead of the green pacer
    r0, r1 = cx + 230, cx + 1760
    ly = (cy - 600, cy - 280, cy + 40)
    for k, yy in enumerate(ly):
        add(Rule((r0, yy), (r1, yy), L(19) - 0.7 + 0.08 * k, dur=0.6, width=9, rgb=GREY))
    add(Rule((r0 + 40, ly[0]), (r0 + 40, ly[2]), L(19) - 0.5, dur=0.35, width=16, rgb=WHITE))
    add(Tag("ACTIVE MANAGEMENT", r0, cy - 790, 95, L(19) + 0.05, rgb=WHITE, align="left"))
    add(Txt("INDEX", r0 - 50, cy - 410, 90, L(19) - 0.4, rgb=GREEN, align="right", track=0.08))
    add(Txt("ACTIVE", r0 - 50, cy - 90, 90, L(19) - 0.3, rgb=WHITE, align="right", track=0.08))
    py_, ay_ = (ly[0] + ly[1]) / 2, (ly[1] + ly[2]) / 2
    t_go, t_end = L(19) + 0.1, E(21) + 0.3
    sp = 820.0 / (t_end - t_go)                                     # the pacer's even pace (world px per second)
    add(Runner((r0 + 160, py_), (r0 + 980, py_), t_go, t_end, r=62, t_in=L(19) - 0.5))
    t_try, t_beat = W(19, "try"), W(19, "beat")
    xa = r0 + 160 + sp * (t_try - t_go)
    add(PathRunner([(r0 + 160, ay_), (xa, ay_), (xa + 360, ay_ - 110), (xa + 760, ly[1] - 60), (r1 - 170, ly[1] - 70)],
                   [t_go, t_try, t_beat, t_beat + 0.4, t_beat + 1.0], r=62, rgb=WHITE, t_in=L(19) - 0.4))
    add(Txt("AHEAD OF THE PACER?", r1, cy + 200, 110, t_beat + 0.15, align="right", track=0.05))
    # tags under the track: what an active manager does, lit on the words; an arrow back = again
    words = [("RESEARCH", W(20, "researches")), ("PICK", W(20, "buys")), ("SKIP", W(20, "skips")), ("TRADE", W(21, "trading"))]
    tsz, gap = 95, 60
    wds = [tw(wd, tsz, 0.06) + tsz * 0.9 for wd, _ in words]
    x = r0 + (r1 - r0 - (sum(wds) + gap * 3)) / 2
    tag_mid = []
    for (wd, t), w_ in zip(words, wds):
        add(Tag(wd, x, cy + 300, tsz, t - 0.05, rgb=WHITE if wd != "SKIP" else GREY, align="left"))
        tag_mid.append(x + w_ / 2)
        x += w_ + gap
    span = tag_mid[-1] - tag_mid[0]
    t_again = W(21, "views")
    add(PenMark("arrow", (tag_mid[0] + tag_mid[-1]) / 2, cy + 520, span, 110, t_in=t_again - 0.2, dur=0.55, width=12, seed=5, rot=180, rgb=WHITE))
    add(Txt("AGAIN", (tag_mid[0] + tag_mid[-1]) / 2, cy + 720, 100, t_again + 0.2, track=0.1))
    # left: the list, worked by a manager
    t_buy, t_skip, t_tr = W(20, "buys"), W(20, "skips"), W(21, "trading")
    picks = [dict(row=2, t=t_buy, t_out=t_tr + 0.05), dict(row=6, t=t_buy + 0.14), dict(row=10, t=t_buy + 0.28, t_out=W(21, "change") - 0.05),
             dict(row=13, t=t_buy + 0.42, t_out=W(21, "their")),
             dict(row=8, t=t_tr + 0.2), dict(row=1, t=W(21, "their") + 0.15), dict(row=12, t=W(21, "change") + 0.1)]
    sheet = add(PickSheet(cx - 1000, cy - 30, 1120, 1480, L(19) - 0.6, header="THE LIST", rows=16, cols=1, t_rows=L(19) - 0.45, rows_dur=0.7,
                          rot=-1.0, lens=(W(20, "researches") - 0.1, t_buy - 0.2, 1, 14), picks=picks, t_skip=t_skip - 0.05))
    assert sheet is not None
    frame(L(19) + 0.45, cx + 220, cy, SW, SH, rot=-0.2, light=(cx + 950, cy - 300), radius=2300)
    frame(t_beat + 0.35, cx + 160, cy, SW, SH, zoom=Z * 1.03, rot=-0.1, light=(cx + 1250, cy - 250), radius=2300)
    frame(W(20, "researches") + 0.2, cx - 60, cy, SW, SH, zoom=Z * 1.02, rot=0.0, light=(cx - 1000, cy - 100), radius=2400)
    frame(t_skip + 0.25, cx - 140, cy + 10, SW, SH, zoom=Z * 1.04, rot=0.1, light=(cx - 950, cy + 100), radius=2300)
    frame(t_tr + 0.25, cx - 100, cy + 20, SW, SH, zoom=Z * 1.04, rot=0.2, light=(cx - 200, cy + 250), radius=2600)
    frame(E(21) - 0.15, cx - 170, cy + 30, SW, SH, zoom=Z * 1.06, rot=0.3, light=(cx - 600, cy + 150), radius=2600)

    # ================================================================ D  research and trading cost money; the expense ratio: lines 22-23
    dx, dy = ctx.st(2, 3)
    px_, pw, py_p = dx + 860, 1380, dy - 250
    ph = add(Print("P02", px_, py_p, pw, rot=1.0, t_in=L(22) - 0.6, pin=False, border=0.02))
    phh = ph.size_from(doc.meta)[1]
    add(Tag("A STOCK EXCHANGE", px_ - pw / 2 + 20, py_p - phh / 2 - 70, 90, L(22) - 0.4, rgb=GREY, align="left", rot=1.0, sfx=False))
    add(Tag("RESEARCH", px_ - pw / 2 + 60, py_p + phh / 2 - 200, 105, W(22, "research") - 0.05, rgb=WHITE, align="left", rot=-2.0))
    add(Tag("TRADING", px_ + pw / 2 - 60, py_p + phh / 2 - 200, 105, W(22, "trading") - 0.05, rgb=WHITE, align="right", rot=2.0))
    t_cost = W(22, "costs")
    hb = (px_ - 470, py_p + phh / 2 + 70, px_ + 520, py_p + phh / 2 + 180)
    add(Shift(Hatch(*hb, t_cost - 0.1, dur=0.35, spacing=34, width=8), a=(0, -160), b=(0, 0), t0=t_cost - 0.1, dur=0.35))
    add(Txt("COSTS", px_ - 510, hb[3] - 10, 110, t_cost, rgb=GREY, align="right", track=0.08))
    add(Txt("HIGHER FEES", px_, dy + 640, 200, W(22, "charge") - 0.05))
    # the fact sheet: one row is the fee
    sx_, sy_ = dx - 1020, dy - 110
    fs = add(FactSheet(sx_, sy_, 1100, 1320, W(22, "charge") - 0.15, header="FUND FACT SHEET", sub="ILLUSTRATION",
                       rows=[None, None, "EXPENSE RATIO", None, None, None], rows_dur=0.5, rot=-1.0))
    t_er = W(23, "expense")
    rx_, ry_ = fs.row_xy(2)
    add(PenMark("ellipse", rx_, ry_, 1060, fs.lead * 0.95, t_in=t_er + 0.05, dur=0.4, width=12, seed=3, rot=-1.0, rgb=PAPER_INK))
    add(Txt("% OF YOUR MONEY, EVERY YEAR", sx_, dy + 720, 115, W(23, "yearly") + 0.05, max_w=1300, track=0.05))
    frame(L(22) + 0.45, dx + 230, dy, SW, SH, rot=-0.2, light=(px_, dy - 150), radius=2400)
    frame(t_cost + 0.3, dx + 180, dy + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, light=(px_, dy + 250), radius=2400)
    frame(L(23) + 0.3, dx - 120, dy + 10, SW, SH, zoom=Z * 1.04, rot=0.1, light=(sx_, dy), radius=2400)
    frame(E(23) - 0.05, dx - 200, dy + 20, SW, SH, zoom=Z * 1.06, rot=0.2, light=(sx_, ry_), radius=2200)

    # ================================================================ E  0.64% vs 0.05% on one $10,000 bar each; the lens: lines 24-26
    ex, ey = ctx.st(2, 4)
    x0, x1 = ex - 1600, ex + 820                                    # one $10,000 bar = 2420 px (true scale)
    BW = x1 - x0
    nx = ex + 1330                                                  # the number column
    t_act, t_idx = W(24, "zero"), W(25, "zero")
    head(F.FEE_LABEL, ex, ey - 700, L(24) - 0.5, size=100, max_w=3500)
    rows = ((ey - 520, ey - 390, "ACTIVE FUNDS", WHITE, F.FEE_ACTIVE, t_act, L(24) - 0.75),       # both bars are on the board
            (ey - 220, ey - 90, "INDEX FUNDS", GREEN, F.FEE_INDEX, t_idx, L(24) - 0.55))        # when the camera lands
    for (y0, y1, lab_, rgb, fee, t_hit, t_bar) in rows:
        add(Txt(lab_ + "  ·  $10,000", x0, y0 - 40, 100, t_bar, rgb=rgb, align="left", track=0.08))
        add(Block(x0, y0, x1, y1, t_bar, dur=0.8, rgb=(46, 78, 130), glow=False, radius=10))
        sw = max(5.0, BW * fee)                                     # 0.64% = 15 px; 0.05% = 1.2 px, drawn 5 px (a hair-line)
        add(Block(x1 - sw, y0, x1, y1, t_hit - 0.12, dur=0.15, rgb=rgb, glow=(rgb == GREEN), radius=2))
        add(PenMark("ellipse", x1 - 6, (y0 + y1) / 2, 200, 250, t_in=t_hit + 0.25, dur=0.45, width=12, seed=7, rgb=WHITE, t_out=W(26, "ten") - 0.5))
        add(Land(nx, y1, 250, fee * 100, t_hit, decimals=2, suffix="%", rgb=rgb, hit=0.2, spin_from=L(24) - 0.4, max_w=800))
    # the lens: the last $100 (1 %) of each bar, enlarged 100 x
    t_lens = W(26, "ten") - 0.2
    lb = (x1 - BW * 0.01, ey - 545, x1 + 6, ey - 65)
    add(Block(*lb, t_lens, dur=0.3, dash=(20, 14), width=8, rgb=WHITE, radius=4))
    p0, p1 = (x0, ey + 40), (x1, ey + 40)
    add(Rule((lb[0], lb[3]), p0, t_lens + 0.1, dur=0.4, width=6, rgb=GREY, dash=(24, 18)))
    add(Rule((lb[2], lb[3]), p1, t_lens + 0.1, dur=0.4, width=6, rgb=GREY, dash=(24, 18)))
    add(Txt("THE LAST $100 OF EACH, ENLARGED", x0, ey + 140, 90, t_lens + 0.35, rgb=GREY, align="left", track=0.06))
    t64, t5 = W(26, "sixty"), W(26, "five")
    for (y0, y1, rgb, fee, t_hit, val) in ((ey + 190, ey + 340, WHITE, F.FEE_ACTIVE, t64, F.PER_10K_ACTIVE),
                                           (ey + 400, ey + 550, GREEN, F.FEE_INDEX, t5, F.PER_10K_INDEX)):
        add(Block(x0, y0, x1, y1, t_lens + 0.3, dur=0.5, rgb=(46, 78, 130), glow=False, radius=8))
        xf = x1 - BW * (fee * 100)                                  # fee / 1 % of the bar: 64 % and 5 % of the enlarged strip
        if rgb == WHITE:
            add(Hatch(xf, y0, x1, y1, t_hit - 0.2, dur=0.35, grow="left", spacing=40, width=8))
        else:
            add(Block(xf, y0, x1, y1, t_hit - 0.2, dur=0.25, grow="left", rgb=GREEN, radius=6))
        add(Land(nx, y1, 250, val, t_hit, prefix="$", rgb=rgb, hit=0.2, spin_from=t_lens + 0.3))
    add(Txt("A YEAR", nx, ey + 680, 110, t64 + 0.2, rgb=GREY, track=0.1))
    note(F.SRC_ICI_FEES, x0, ey + 680, L(24) - 0.3, align="left", max_w=2300)
    frame(L(24) + 0.5, ex + 160, ey, SW, SH, rot=-0.2, light=(ex - 200, ey - 450), radius=2600)
    frame(t_act + 0.3, ex + 100, ey - 10, SW, SH, zoom=Z * 1.02, rot=-0.1, light=(x1, ey - 450), radius=2400)
    frame(L(25) + 0.4, ex + 60, ey - 10, SW, SH, zoom=Z * 1.03, rot=0.0, light=(ex - 200, ey - 150), radius=2600)
    frame(t_idx + 0.3, ex + 20, ey, SW, SH, zoom=Z * 1.04, rot=0.1, light=(x1 + 200, ey - 150), radius=2400)
    frame(t_lens + 0.5, ex - 20, ey + 30, SW, SH, zoom=Z * 1.04, rot=0.2, light=(ex, ey + 350), radius=2700)
    frame(t5 + 0.15, ex - 80, ey + 50, SW, SH, zoom=Z * 1.06, rot=0.3, light=(ex + 500, ey + 400), radius=2500)

    # ================================================================ F  the fee every year = a hurdle; tie; 1991: lines 27-29
    fx, fy = ctx.st(2, 5)
    rs, re_ = fx - 560, fx + 1720
    gyP, gyA = fy - 400, fy + 230                                   # ground lines (side view): the pacer's lane, the active lane
    for k, (gy, rgb) in enumerate(((gyP, GREEN), (gyA, WHITE))):
        add(Rule((rs, gy), (re_, gy), L(27) - 0.7 + 0.1 * k, dur=0.6, width=10, rgb=GREY))
    add(Txt("INDEX", rs, gyP - 170, 90, L(27) - 0.5, rgb=GREEN, align="left", track=0.08))
    add(Txt("ACTIVE", rs, gyA - 170, 90, L(27) - 0.4, rgb=WHITE, align="left", track=0.08))
    hx = [fx - 120 + k * 300 for k in range(6)]
    t_ev, t_lose = W(27, "every"), W(27, "lose")
    hh, hw = 250, 170
    for k, x in enumerate(hx):
        th = t_ev - 0.1 + k * (t_lose + 0.1 - t_ev) / 5
        add(Hurdle(x, gyA, hw, hh, th, bar=66, sfx=(k % 2 == 0)))
        add(Rule((x, gyA - 20), (x, gyA + 20), th, dur=0.1, width=8, rgb=GREY))
        add(Txt(f"YEAR {k + 1}", x, gyA + 120, 84, th + 0.05, rgb=GREY, track=0.06))
    add(Txt("YEAR AFTER YEAR", re_, fy - 650, 140, t_ev - 0.1, align="right", track=0.05))
    # the race: the pacer runs free; the white runner clears every hurdle and only draws level (a tie)
    t_r0, t_tie = L(28) + 0.05, W(28, "tie")
    xs0, xs1 = rs + 140, re_ - 140
    r_ = 58
    add(Runner((xs0, gyP - r_), (xs1, gyP - r_), t_r0, t_tie, r=r_, t_in=L(27) - 0.5))
    pts, ts = [], []
    n = 120
    for j in range(n + 1):
        u = j / n
        x = xs0 + (xs1 - xs0) * u
        lift = max([0.0] + [360 * (1 - ((x - h) / 190) ** 2) for h in hx if abs(x - h) < 190])
        pts.append((x, gyA - r_ - lift)); ts.append(t_r0 + (t_tie - t_r0) * u)
    add(PathRunner(pts, ts, r=r_, rgb=WHITE, t_in=L(27) - 0.4))
    add(Tag(f"THE HURDLE: {F.FEE_ACTIVE * 100:.2f}% A YEAR", re_, gyA + 230, 100, W(28, "fee") - 0.1, rgb=WHITE, align="right"))
    assert round(F.FEE_ACTIVE * 100, 2) == 0.64
    add(Rule((xs1, gyP - 2 * r_ - 40), (xs1, gyA + 10), t_tie + 0.05, dur=0.3, width=8, rgb=WHITE, dash=(22, 16)))
    add(Txt("=", xs1 + 150, (gyP + gyA) / 2 - 20, 220, t_tie + 0.1, rgb=WHITE))
    # small numbers (line 27) on the left, until the card slides in over them
    t_pap = W(29, "paper") - 0.2
    kx, ky = fx - 1260, fy - 40
    add(Land(kx, fy - 250, 240, F.FEE_ACTIVE * 100, L(27) - 0.6, decimals=2, suffix="%", t_out=t_pap - 0.5, sfx=False))
    add(Land(kx, fy + 60, 240, F.FEE_INDEX * 100, L(27) - 0.5, decimals=2, suffix="%", rgb=GREEN, t_out=t_pap - 0.5, sfx=False))
    add(Txt("THE FEES", kx, fy - 560, 100, L(27) - 0.6, rgb=GREY, track=0.1, t_out=t_pap - 0.5))
    # the card at the lane's end: 1991, on average?  (chapter 3 opens on this paper)
    add(Shift(NoteCard(kx, ky, 960, 1250, t_pap, kicker="A PAPER", title="1991", t_title=W(29, "ninety") - 0.05, title_size=330,
                       lines=[("ON AVERAGE?", W(29, "average") - 0.1)], line_size=130, rot=-1.5), a=(-700, 0), b=(0, 0), t0=t_pap, dur=0.55))
    add(Stamp("NO", kx + 120, ky + 440, size=190, rot=-10, t_in=W(29, "cannot") - 0.04, rgb=PAPER_INK))
    frame(L(27) + 0.45, fx + 380, fy, SW, SH, rot=-0.2, light=(fx + 700, fy + 150), radius=2600)
    frame(t_lose + 0.1, fx + 330, fy + 10, SW, SH, zoom=Z * 1.02, rot=-0.1, light=(fx + 800, fy + 100), radius=2600)
    frame(L(28) + 0.4, fx + 280, fy, SW, SH, zoom=Z * 1.03, rot=0.0, light=(fx + 400, fy - 100), radius=2500)
    frame(t_tie + 0.2, fx + 230, fy, SW, SH, zoom=Z * 1.05, rot=0.1, light=(fx + 1300, fy - 50), radius=2300)
    frame(t_pap + 0.5, fx - 60, fy, SW, SH, zoom=Z * 1.04, rot=0.2, light=(kx, fy), radius=2300)
    frame(E(29) + 0.1, fx - 150, fy + 20, SW, SH, zoom=Z * 1.06, rot=0.3, light=(kx, fy + 150), radius=2300)
    assert math.isfinite(sp)
