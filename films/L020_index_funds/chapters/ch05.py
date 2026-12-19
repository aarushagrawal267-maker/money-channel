"""Chapter 5  PICKING WINNERS  (lines 60-74).  Lane 5; the camera runs LEFT -> RIGHT along it (in from the START side).

Stations (ctx.st(5, k), k in visiting order = left to right):
    A k=0  lines 60-61  the obvious plan: an old quotation board (P04) and a podium of last year's leaders; the #1 is ringed
                        (FIND A WINNER?) and a coin points at it (INVEST?); then a report cover typeset for this film:
                        S&P DOW JONES INDICES, U.S. PERSISTENCE SCORECARD, YEAR-END 2025 (title only)
    B k=1  lines 62-64  164 (TOP QUARTER, 2021): 164 dots fill a funnel; EVERY YEAR? they drop out in random order (no counts
                        on the way: the report gives none) on their way to a dashed box STILL TOP QUARTER IN 2025?: 0 OF 164
    C k=2  lines 65-67  TOP HALF, YEAR AFTER YEAR: the funds' bar 4.5% vs four coins (2022 ... 2025) that flip to ½ each:
                        ½ × ½ × ½ × ½ = 6.25% (PURE CHANCE), the coin bar on the same scale, 4.5% < 6.25%
    D k=3  lines 68-69  ONE YEAR: a race of 25 dots, 5 end ahead of the market (as about 1 in 5 did in 2025), each with a die
                        (PARTLY CHANCE); NEXT YEAR: the same 25 run again, last year's leaders ringed: 4 of 5 fall behind,
                        new dots lead (illustration)
    E k=4  lines 70-71  a register of the large-cap US funds alive in mid-2006 (one row = 1 %): 63.5 rows are struck out one by
                        one; 36.5% STILL OPEN (mid-2006 to mid-2026); stamps CLOSED and MERGED; 63.5% GONE; WINNERS RARELY LAST
    F k=5  lines 72-74  a green stream (the money moving) and $19.1T (index mutual funds + index ETFs, year-end 2025); the index
                        share of long-term fund assets as two split bars: 2010 19%, 2025 52%; the green pacer runs in and
                        cracks: THE CATCH (into chapter 6)
Every number comes from ctx.F (facts.py). Keys stay in [L(60) - 0.3, E(74) + 0.4]; scene.py adds the turns.
"""
import numpy as np

import kit
from kit import Coins, Flow, Num, SplitBar, Tag, Txt
from engine import PenMark, Print, Stamp

from items import (BAR_BLUE, PAPER_INK, PAPER_MUTE, Arc, Arrow, Block, DotsAt, FlipCoin, LuckRace, Register, Rule, Runner, Ticket)


def build(film, doc, ctx):
    L, E, W, S, F = ctx.L, ctx.E, ctx.W, ctx.S, ctx.F
    add, frame, head, note = ctx.add, ctx.frame, ctx.head, ctx.note
    GREEN, WHITE = ctx.GREEN, ctx.WHITE
    SW, SH = ctx.SW, ctx.SH
    GREY = S.mute
    res = doc.res()
    Z = ctx.fit(SW, SH)
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731

    def Land(x, y, size, value, t, **k):
        """A figure that lands at once on its word: no roll (start = value), so no frame ever shows a passing number."""
        return Num(x, y, size, value, t, dur=0.01, start=value, **k)

    # ================================================================ A  the obvious plan; the scorecard: lines 60-61
    ax, ay = ctx.st(5, 0)
    phx, phy, phw = ax - 1080, ay - 150, 1300
    ph = add(Print("P04", phx, phy, phw, rot=-1.0, t_in=L(60) - 0.7, pin=False, border=0.02))
    phh = ph.size_from(doc.meta)[1]
    note("AN OLD QUOTATION BOARD (PHOTO)", phx, phy + phh / 2 + 140, L(60) - 0.4)
    t_find, t_win, t_inv = W(60, "find"), W(60, "winning"), W(60, "invest")
    base = ay + 420
    pod = [(2, ax - 150, 280), (1, ax + 150, 430), (3, ax + 450, 200)]               # (place, x, height)
    for j, (place, x, h) in enumerate(pod):
        add(Block(x - 140, base - h, x + 140, base, L(60) - 0.6 + 0.08 * j, dur=0.45, grow="up", rgb=BAR_BLUE, glow=False, radius=8))
        add(Txt(str(place), x, base - h / 2 + 60, 170, L(60) - 0.4 + 0.08 * j, track=0.0))
        add(Runner((x, base - h - 78), (x, base - h - 78), t_find - 0.3 + 0.1 * j, t_find - 0.29 + 0.1 * j, r=64, rgb=WHITE, trail=False,
                   sfx=(j == 1)))
    add(Rule((ax - 340, base), (ax + 640, base), L(60) - 0.6, dur=0.4, width=10, rgb=GREY))
    w1x, w1y = ax + 150, base - 430 - 78
    add(Tag("FIND A WINNER?", w1x, ay - 560, 110, t_find - 0.1, rgb=WHITE))
    add(PenMark("ellipse", w1x, w1y, 215, 215, t_in=t_win - 0.05, dur=0.45, width=12, seed=4, rgb=WHITE))
    add(Txt("RANKED BY RECENT RETURNS", ax + 150, base + 120, 88, L(60) - 0.2, rgb=GREY, track=0.06))
    add(Txt("ILLUSTRATION", ax + 150, base + 215, 84, L(60) - 0.1, rgb=GREY, track=0.08))
    cnx, cny = ax + 760, w1y
    add(Coins(cnx, cny, 1, t_inv - 0.3, r=88, symbol="$", rgb=WHITE, ink=PAPER_INK))
    add(Arrow((cnx - 110, cny), (w1x + 110, w1y), t_inv - 0.05, dur=0.35, width=12, head=55, rgb=WHITE))
    add(Txt("INVEST?", cnx, cny + 220, 115, t_inv + 0.05, track=0.06))
    # the report (line 61): a dashed place waits, then the cover drops (typeset for this film: title only)
    rpx, rpy, rpw, rph = ax + 1380, ay - 40, 820, 1260
    t_rep, t_per, t_sc = L(61) - 0.15, W(61, "Persistence"), W(61, "Scorecard")
    add(Block(rpx - rpw / 2, rpy - rph / 2, rpx + rpw / 2, rpy + rph / 2, L(60) - 0.4, dur=0.4, dash=(30, 22), width=8, rgb=GREY, radius=6,
              t_out=t_rep + 0.2))
    org, ttl1, yr = F.SCORECARD_TITLE
    t1a, t1b = ttl1.split(" ", 1)[0], ttl1.split(" ", 1)[1].split(" ")
    add(Ticket(rpx, rpy, rpw, rph, t_rep, stub=0.0, rot=1.2, bar=PAPER_INK, texts=[
        dict(text=org, t=t_rep + 0.15, fx=0.1, fy=0.12, size=58, rgb=PAPER_MUTE, track=0.1, max_w=0.8),
        dict(text=t1a, t=t_per - 0.2, fx=0.1, fy=0.33, size=140),
        dict(text=t1b[0], t=t_per - 0.1, fx=0.1, fy=0.46, size=140, max_w=0.82),
        dict(text=t1b[1], t=t_sc - 0.1, fx=0.1, fy=0.59, size=140, max_w=0.82),
        dict(text=yr, t=t_sc + 0.15, fx=0.1, fy=0.75, size=80, rgb=PAPER_MUTE, track=0.08),
    ], rules=[dict(fy=0.17, t=t_rep + 0.1, fx0=0.1, fx1=0.9), dict(fy=0.66, t=t_sc, fx0=0.1, fx1=0.9),
              dict(fy=0.84, t=t_rep + 0.3, fx0=0.1, fx1=0.88), dict(fy=0.88, t=t_rep + 0.35, fx0=0.1, fx1=0.7),
              dict(fy=0.92, t=t_rep + 0.4, fx0=0.1, fx1=0.82)]))
    assert ttl1 == "U.S. PERSISTENCE SCORECARD" and F.SRC_PERSIST.endswith(yr)
    note("COVER TYPESET FOR THIS FILM", rpx - 60, ay + 720, t_rep + 0.2)
    frame(L(60) + 0.5, ax - 160, ay, SW, SH, rot=-0.3, light=(phx, phy), radius=2400)
    frame(t_find + 0.3, ax - 80, ay - 10, SW, SH, zoom=Z * 1.02, rot=-0.2, light=(w1x, ay - 150), radius=2300)
    frame(t_inv + 0.25, ax - 10, ay - 10, SW, SH, zoom=Z * 1.03, rot=-0.1, light=(cnx - 200, cny), radius=2300)
    frame(L(61) + 0.4, ax + 110, ay, SW, SH, zoom=Z * 1.04, rot=0.0, light=(rpx, rpy - 100), radius=2300)
    frame(E(61) - 0.2, ax + 170, ay + 10, SW, SH, zoom=Z * 1.06, rot=0.1, light=(rpx, rpy), radius=2200)

    # ================================================================ B  164 top-quarter funds; how many stayed? 0: lines 62-64
    bx, by = ctx.st(5, 1)
    t_top, t_q, t_large, t164 = W(62, "top"), W(62, "quarter"), W(62, "large"), W(62, "one", nth=1)
    t_ev, t_thr, t0_, t_sgl = W(63, "every"), W(63, "through"), W(64, "Zero"), W(64, "single")
    heights = [16, 15, 14, 13, 12, 11, 11, 10, 10, 9, 9, 8, 8, 7, 6, 5]               # a funnel of dots, wide to narrow
    assert sum(heights) == F.PERSIST_TOPQ_START == 164
    fyc = by - 20
    pts = []
    for c, h in enumerate(heights):
        for j in range(h):
            pts.append((bx - 1640 + c * 62, fyc + (j - (h - 1) / 2) * 50))
    add(DotsAt(pts, t_top - 0.15, r=19, appear=0.8,
               steps=[dict(t=t_ev - 0.1, a=0, b=len(pts), state="out", dur=t0_ - 0.25 - (t_ev - 0.1), order="random", seed=17)]))
    sx0, sx1 = bx - 1700, bx - 470                                  # the funnel's mouth and spout
    for (ya, yb) in ((fyc - 430, fyc - 100), (fyc + 430, fyc + 100)):
        add(Rule((sx0, ya), (sx1, yb), L(62) - 0.6, dur=0.5, width=10, rgb=GREY))
        add(Rule((sx1, yb), (bx + 330, yb), L(62) - 0.45, dur=0.4, width=10, rgb=GREY))
    bxl, bxr, byt, byb = bx + 340, bx + 1720, by - 420, by + 380
    add(Block(bxl, byt, bxr, byb, L(62) - 0.5, dur=0.4, dash=(34, 24), width=10, rgb=WHITE, radius=12))
    add(Txt(f"STILL TOP QUARTER IN {F.PERSIST_YEARS[1]}?", (bxl + bxr) / 2, byt - 70, 105, L(63) - 0.2, track=0.06, max_w=1380))
    add(Land(sx0 - 20, by - 520, 260, F.PERSIST_TOPQ_START, t164, align="left", hit=0.25, spin_from=t_top - 0.1))
    hx = sx0 - 20 + tw("164", 260, 0.03) + 50
    add(Txt(f"TOP QUARTER · {F.PERSIST_YEARS[0]}", hx, by - 580, 110, t_q - 0.05, align="left", track=0.06))
    add(Txt("LARGE-CAP US FUNDS  ·  ONE DOT EACH", hx, by - 485, 88, t_large - 0.05, rgb=GREY, align="left", track=0.08))
    add(Arrow((sx1 + 40, fyc), (bxl - 50, fyc), t_thr - 0.1, dur=0.5, width=10, head=50, rgb=WHITE, dash=(26, 18)))
    add(Txt("EVERY YEAR?", (sx1 + bxl) / 2, fyc - 150, 110, t_ev - 0.05, track=0.06))
    add(Land((bxl + bxr) / 2, by + 190, 520, F.PERSIST_TOPQ_STAYED, t0_, hit=0.45, spin_from=L(63) + 0.3))
    add(Txt(f"OF {F.PERSIST_TOPQ_START}", (bxl + bxr) / 2, by + 320, 120, t_sgl - 0.05, rgb=GREY, track=0.08))
    note(f"{F.SRC_PERSIST}  ·  LARGE-CAP US FUNDS", bx, by + 735, L(62) - 0.4, max_w=3500)
    frame(L(62) + 0.45, bx - 150, by, SW, SH, rot=0.1, light=(bx - 1100, by - 100), radius=2400)
    frame(t164 + 0.3, bx - 190, by - 10, SW, SH, zoom=Z * 1.03, rot=0.0, light=(bx - 1400, by - 400), radius=2300)
    frame(L(63) + 0.4, bx - 60, by, SW, SH, zoom=Z * 1.02, rot=0.1, light=(bx - 300, by - 50), radius=2800)
    frame(t_thr + 0.2, bx + 40, by + 10, SW, SH, zoom=Z * 1.03, rot=0.2, light=(bx + 600, by), radius=2600)
    frame(t0_ + 0.25, bx + 140, by + 10, SW, SH, zoom=Z * 1.05, rot=0.3, light=((bxl + bxr) / 2, by), radius=2300)
    frame(E(64) - 0.15, bx + 170, by + 20, SW, SH, zoom=Z * 1.06, rot=0.3, light=((bxl + bxr) / 2, by + 100), radius=2300)

    # ================================================================ C  top half: 4.5% vs coin flips 6.25%: lines 65-67
    cx, cy = ctx.st(5, 2)
    t_half, t45, t_coin, t625, t_pct = W(65, "half"), W(66, "four"), W(67, "coin"), W(67, "six"), W(67, "percent")
    head(f"TOP HALF, YEAR AFTER YEAR  ·  {F.PERSIST_YEARS[0]}–{F.PERSIST_YEARS[1]}", cx - 1750, cy - 640, L(65) - 0.5, size=105,
         align="left")
    yb, kp, bw = cy + 380, 640 / (F.COIN4 * 100), 150
    xf, xc = cx - 1380, cx - 820
    add(Rule((xf - 260, yb), (xc + 260, yb), L(65) - 0.6, dur=0.5, width=10, rgb=GREY))
    for x in (xf, xc):
        add(Block(x - bw, yb - 700, x + bw, yb, L(65) - 0.5, dur=0.3, dash=(28, 20), width=8, rgb=GREY, radius=10))
    hf, hc = F.PERSIST_TOPHALF * 100 * kp, F.COIN4 * 100 * kp
    add(Block(xf - bw, yb - hf, xf + bw, yb, t45 - 0.25, dur=0.3, grow="up", rgb=WHITE, radius=10))
    add(Land(xf, yb - hf - 50, 200, F.PERSIST_TOPHALF * 100, t45, decimals=1, suffix="%", hit=0.25, spin_from=t_half - 0.2))
    add(Block(xc - bw, yb - hc, xc + bw, yb, t625 - 0.25, dur=0.3, grow="up", rgb=GREY, radius=10))
    add(Txt(f"{F.COIN4 * 100:.2f}%", xc, yb - hc - 50, 170, t625 + 0.25, rgb=GREY))
    add(Txt("<", (xf + xc) / 2, yb - 240, 240, t_pct, track=0.0))
    for x, lab, sub, rgb, t in ((xf, "FUNDS", "LARGE-CAP US", WHITE, L(65) - 0.4), (xc, "COIN FLIPS", "½ EACH YEAR", GREY, t_coin)):
        add(Txt(lab, x, yb + 110, 100, t, rgb=rgb, track=0.06))
        add(Txt(sub, x, yb + 200, 84, t + 0.1, rgb=GREY, track=0.06))
    coin_x = [cx + 20 + j * 400 for j in range(4)]
    coin_y, cr = cy - 260, 135
    yrs = range(F.PERSIST_YEARS[0] + 1, F.PERSIST_YEARS[1] + 1)
    assert len(coin_x) == len(yrs) == 4
    for j, (x, y_) in enumerate(zip(coin_x, yrs)):
        add(Arc(x, coin_y, cr * 0.9, -90, 360, L(65) - 0.45 + 0.06 * j, dur=0.4, width=8, rgb=GREY, dash=(20, 16), t_out=t_coin - 0.2 + 0.08 * j))
        add(FlipCoin(x, coin_y, cr, t_coin - 0.25 + 0.08 * j, t_coin + 0.6 + 0.08 * j, face="½", spins=3, sfx=(j % 2 == 0)))
        add(Txt(str(y_), x, coin_y + cr + 120, 90, L(65) - 0.4 + 0.06 * j, rgb=GREY, track=0.06))
        if j < 3:
            add(Txt("×", x + 200, coin_y + 45, 130, L(65) - 0.3 + 0.06 * j, rgb=GREY, track=0.0))
    add(Land(cx + 620, cy + 260, 250, F.COIN4 * 100, t625, decimals=2, prefix="= ", suffix="%", hit=0.25, spin_from=t_coin))
    add(Txt("PURE CHANCE", cx + 620, cy + 370, 100, t625 + 0.2, rgb=GREY, track=0.08))
    note(F.SRC_PERSIST, cx, cy + 735, L(65) - 0.4, max_w=3500)
    frame(L(65) + 0.45, cx - 120, cy, SW, SH, rot=0.3, light=(xf + 250, cy - 100), radius=2500)
    frame(t45 + 0.3, cx - 170, cy + 10, SW, SH, zoom=Z * 1.03, rot=0.2, light=(xf, cy - 150), radius=2200)
    frame(L(67) + 0.35, cx + 40, cy, SW, SH, zoom=Z * 1.03, rot=0.1, light=(cx + 620, coin_y), radius=2400)
    frame(t625 + 0.3, cx + 80, cy + 10, SW, SH, zoom=Z * 1.05, rot=0.0, light=(cx + 620, cy + 100), radius=2400)
    frame(E(67) - 0.2, cx + 60, cy + 20, SW, SH, zoom=Z * 1.06, rot=-0.1, light=(cx - 300, cy), radius=2800)

    # ================================================================ D  one year: partly chance; next year: different leaders: 68-69
    dx, dy = ctx.st(5, 3)
    t_one, t_beat, t_part, t_ch = W(68, "one"), W(68, "beat"), W(68, "partly"), W(68, "chance")
    t_ch2, t_rep2, t_cmd = W(69, "chance"), W(69, "repeat"), W(69, "command")
    assert round((1 - F.LC_UNDER_2025) * 25) == 5                     # 5 of 25 ahead in one year: about 1 in 5, as in 2025
    rx0, rx1 = dx - 1150, dx + 1600
    r1 = add(LuckRace(rx0, rx1, dy - 420, dy + 0, t_one - 0.15, t_beat + 0.15, n=25, lanes=5, behind=20, pace=0.62, seed=31, r=30,
                      t_dim=t_beat + 0.35, t_in=L(68) - 0.6, t_dice=t_ch - 0.15))
    lead1 = r1.ahead()
    rng = np.random.default_rng(4)
    keep = int(lead1[2])                                             # one of last year's leaders leads again; four new ones
    others = [int(i) for i in rng.permutation([i for i in range(25) if i not in lead1])[:4]]
    r2 = add(LuckRace(rx0, rx1, dy + 300, dy + 720, t_ch2 - 0.05, t_rep2 + 0.35, n=25, lanes=5, behind=20, pace=0.62, seed=47, r=30,
                      t_dim=t_rep2 + 0.55, t_in=L(68) - 0.5, t_dice=t_cmd - 0.1, marks=lead1, t_mark=L(69) - 0.4))
    r2.retarget([keep] + others, seed=9)
    assert len(r2.ahead()) == 5 and len(set(r2.ahead()) & set(lead1)) == 1
    add(Tag("ONE YEAR", dx - 1650, dy - 700, 100, L(68) - 0.4, rgb=WHITE, align="left"))
    add(Txt("LUCK", dx + 1080, dy - 150, 300, W(68, "luck") - 0.1, track=0.1, t_out=t_beat - 0.75))   # clears before the leaders arrive
    add(Tag("PARTLY CHANCE", dx + 1650, dy - 700, 100, t_part - 0.05, rgb=WHITE, align="right"))
    add(Txt("THE MARKET", r1.pacer_x(1e9) - 40, r1.bottom + 100, 88, t_beat + 0.2, rgb=GREEN, align="right", track=0.08))
    add(Tag("NEXT YEAR?", dx - 1650, dy + 70, 100, L(68) - 0.3, rgb=WHITE, align="left", sfx=False))
    add(Txt("RINGED: LAST YEAR'S LEADERS", dx + 1650, dy + 170, 88, L(69) - 0.3, rgb=GREY, align="right", track=0.06))
    note("ONE DOT = ONE FUND  ·  WHO LEADS IS AN ILLUSTRATION", dx - 100, dy - 640, L(68) - 0.4, max_w=1900)
    frame(L(68) + 0.45, dx - 120, dy, SW, SH, rot=-0.1, light=(dx - 500, dy - 300), radius=2500)
    frame(t_beat + 0.3, dx - 40, dy, SW, SH, zoom=Z * 1.03, rot=0.0, light=(dx + 500, dy - 280), radius=2400)
    frame(t_ch + 0.2, dx + 30, dy + 10, SW, SH, zoom=Z * 1.04, rot=0.1, light=(dx + 600, dy - 320), radius=2400)
    frame(L(69) + 0.3, dx + 10, dy + 40, SW, SH, zoom=Z * 1.04, rot=0.2, light=(dx, dy + 420), radius=2500)
    frame(E(69) - 0.2, dx + 90, dy + 50, SW, SH, zoom=Z * 1.06, rot=0.3, light=(dx + 600, dy + 420), radius=2400)

    # ================================================================ E  funds vanish: 36.5% still open after 20 years: lines 70-71
    ex, ey = ctx.st(5, 4)
    t_van, t_alive, t_3rd, t_rem = W(70, "vanish"), W(70, "alive"), W(70, "third"), W(70, "remain")
    t_rest, t_cl, t_mg, t_rare = W(71, "rest"), W(71, "closed"), W(71, "merged"), W(71, "rarely")
    gone = round(1 - F.LC_SURVIVE_20Y, 4)
    rgx, rgy, rgw, rgh = ex - 880, ey - 70, 1300, 1400
    reg = add(Register(rgx, rgy, rgw, rgh, L(70) - 0.6, header="FUNDS ALIVE IN MID-2006", rows=100, cols=4, t_rows=L(70) - 0.45,
                       rows_dur=0.8, footer="LARGE-CAP US  ·  ONE ROW = 1% OF THEM", t_footer=L(70) - 0.2, rot=-0.8,
                       strike=(t_van + 0.2, t_3rd - 0.25 - (t_van + 0.2), gone, 3)))
    assert abs(len(reg.struck) - 1 + reg.struck[-1][2] - gone * 100) < 1e-6          # 63.5 rows struck
    add(Stamp("CLOSED", rgx - 260, rgy - 280, size=140, rot=-9, t_in=t_cl - 0.04, rgb=PAPER_INK))
    add(Stamp("MERGED", rgx + 230, rgy + 300, size=140, rot=7, t_in=t_mg - 0.04, rgb=PAPER_INK))
    nx = ex + 930
    add(Land(nx, ey - 130, 420, F.LC_SURVIVE_20Y * 100, t_3rd, decimals=1, suffix="%", hit=0.3, spin_from=t_alive - 0.2))
    add(Txt("STILL OPEN", nx, ey + 10, 130, t_rem - 0.1, track=0.06))
    add(Txt("MID-2006 TO MID-2026", nx, ey + 110, 95, t_3rd + 0.2, rgb=GREY, track=0.06))
    add(Rule((nx - 420, ey + 170), (nx + 420, ey + 170), t_rest - 0.2, dur=0.4, width=6, rgb=GREY))
    add(Land(nx, ey + 380, 200, gone * 100, t_rest, decimals=1, suffix="%", rgb=GREY, hit=0.15, spin_from=t_rem + 0.2))
    add(Txt("GONE", nx, ey + 480, 105, t_cl - 0.1, rgb=GREY, track=0.1))
    add(Txt("WINNERS RARELY LAST", nx, ey - 560, 130, t_rare - 0.1, track=0.05, max_w=1250))
    note(f"{F.SRC_SPIVA}  ·  SURVIVORSHIP", ex, ey + 740, L(70) - 0.4, max_w=3500)
    frame(L(70) + 0.45, ex - 160, ey, SW, SH, rot=0.3, light=(rgx, ey - 100), radius=2400)
    frame(t_alive + 0.2, ex - 110, ey + 10, SW, SH, zoom=Z * 1.02, rot=0.2, light=(rgx, ey + 100), radius=2400)
    frame(t_3rd + 0.3, ex + 40, ey, SW, SH, zoom=Z * 1.04, rot=0.1, light=(nx, ey - 150), radius=2300)
    frame(t_mg + 0.2, ex - 30, ey + 10, SW, SH, zoom=Z * 1.04, rot=0.0, light=(rgx + 100, ey + 50), radius=2500)
    frame(t_rare + 0.25, ex + 70, ey, SW, SH, zoom=Z * 1.05, rot=-0.1, light=(nx, ey - 400), radius=2400)
    frame(E(71) - 0.2, ex + 110, ey + 10, SW, SH, zoom=Z * 1.06, rot=-0.2, light=(nx, ey - 200), radius=2500)

    # ================================================================ F  the money moved: $19.1T, 19% -> 52%; the catch: lines 72-74
    fx, fy = ctx.st(5, 5)
    t_mon, t_ix, t_end, t191 = W(72, "money"), W(72, "index"), W(72, "end"), W(72, "nineteen")
    t52, t19, t15 = W(73, "fifty"), W(73, "nineteen"), W(73, "fifteen")
    t_perf, t_catch = W(74, "perfect"), W(74, "catch")
    lx = fx - 900
    add(Flow([(fx - 1760, fy + 330), (fx - 120, fy + 330)], t_mon - 0.15, dur=0.8, width=44, rgb=GREEN, coin_rgb=(190, 245, 214),
             label="INTO INDEX FUNDS", label_size=100, speed=900))
    add(Txt("INDEX MUTUAL FUNDS + INDEX ETFS", lx, fy - 470, 105, t_ix - 0.1, track=0.05, max_w=1550))
    assert F.INDEX_TNA_2025 == 19.1e12
    add(Land(lx, fy - 120, 440, F.INDEX_TNA_2025, t191, fmt=lambda v: f"${v / 1e12:.1f}T", rgb=GREEN, hit=0.4,
             spin_from=L(72) - 0.3, max_w=1500))
    add(Txt("TOTAL ASSETS  ·  US  ·  YEAR-END 2025", lx, fy + 20, 95, t_end - 0.05, rgb=GREY, track=0.06, max_w=1550))
    # the index share of long-term fund assets: 2010 and 2025, one scale (a whole bar = 100 %)
    bx0, bw_ = fx + 210, 1500
    rows = ((F.INDEX_SHARE_2010, 2010, fy - 300, t19, 190), (F.INDEX_SHARE_2025, 2025, fy + 40, t52, 250))
    assert 2025 - 2010 == 15
    head("INDEX SHARE OF US LONG-TERM FUND ASSETS", bx0 + bw_ / 2, fy - 620, L(72) - 0.3, size=95, max_w=1580)
    for share, yr_, yy, t, vs in rows:
        add(SplitBar(bx0 + bw_ / 2, yy, bw_, 140, share, L(72) - 0.4, t_part=t - 0.25, t_rest=t - 0.05, part_rgb=GREEN, rest_rgb=BAR_BLUE,
                     lift=40, part_dur=0.35, rest_dur=0.5))
        add(Txt(str(yr_), bx0, yy - 110, 110, L(72) - 0.3, rgb=WHITE if yr_ == 2025 else GREY,
                align="left", track=0.06))
        add(Land(bx0 + bw_, yy - 105, vs, share * 100, t, suffix="%", rgb=GREEN, align="right", hit=0.25, spin_from=L(72) + 0.5))
    add(Txt("THE REST", bx0 + bw_ - 20, fy + 40 + 140, 84, t52 + 0.3, rgb=GREY, align="right", track=0.08))
    add(Arrow((bx0 - 90, fy - 250), (bx0 - 90, fy - 10), t15 - 0.15, dur=0.4, width=10, head=46, rgb=GREY, dash=(22, 16)))
    add(Txt("15 YEARS", bx0 - 140, fy - 105, 90, t15, rgb=GREY, align="right", track=0.06))
    # line 74: the pacer runs in, and cracks
    px0, px1, py = fx + 260, fx + 1080, fy + 440
    add(Runner((px0, py), (px1, py), L(74) - 0.1, t_perf - 0.2, r=110, t_in=L(74) - 0.3))
    for k, (p0, p1) in enumerate((((px1 - 50, py - 125), (px1 + 30, py - 35)), ((px1 + 30, py - 35), (px1 - 28, py + 30)),
                                  ((px1 - 28, py + 30), (px1 + 42, py + 125)))):
        add(Rule(p0, p1, t_perf + 0.05 + 0.08 * k, dur=0.1, width=20, rgb=kit.NAVY, z=40, sfx=(k == 0)))
    add(Tag("THE CATCH", px1 + 190, py - 60, 110, t_catch - 0.1, rgb=WHITE, align="left"))
    note(f"{F.SRC_ICI_BOOK}  ·  INDEX MUTUAL FUNDS + INDEX ETFS", fx, fy + 740, L(72) - 0.4, max_w=3500)
    frame(L(72) + 0.45, fx - 160, fy, SW, SH, rot=0.3, light=(lx, fy + 100), radius=2500)
    frame(t191 + 0.3, fx - 210, fy - 10, SW, SH, zoom=Z * 1.04, rot=0.2, light=(lx, fy - 150), radius=2300)
    frame(L(73) + 0.45, fx + 60, fy, SW, SH, zoom=Z * 1.03, rot=0.1, light=(bx0 + 750, fy + 40), radius=2300)
    frame(t19 + 0.3, fx + 100, fy - 10, SW, SH, zoom=Z * 1.04, rot=0.0, light=(bx0 + 750, fy - 250), radius=2300)
    frame(L(74) + 0.35, fx + 130, fy + 30, SW, SH, zoom=Z * 1.04, rot=-0.1, light=(px1 - 200, py), radius=2300)
    frame(E(74) + 0.1, fx + 170, fy + 50, SW, SH, zoom=Z * 1.06, rot=-0.2, light=(px1, py - 50), radius=2200)
