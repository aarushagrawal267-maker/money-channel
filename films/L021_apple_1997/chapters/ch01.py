"""Chapter 1  THE HOLE  (lines 1-16).  Entry 1, the top band of the ledger; the camera reads it LEFT -> RIGHT.

Stations (ctx.st(1, k), k = 0..5, left to right):
    A k=0  line 1       the hook (frame 0): the question in black ink, the Apple campus sign (a later photo) and the loss
                        already written in red: −$1.045B, NET LOSS, FISCAL 1997; red double rule on "lost"
    B k=1  lines 2-3    today: $132.2B NET PROFIT, FISCAL 2026 (red ? marks from the line start, lands on "hundred");
                        ÷ 365 = $362M A DAY (on "pace"); the 1997 loss as a red dashed outline on one scale (waits from
                        line 2) and three black DAY blocks that cover it (DAY 1, DAY 2, DAY 3 between "earns" and "three");
                        ≈ 2.9 DAYS on "days"
    C k=2  lines 4-6    HOW DID IT TURN AROUND?; red tags SHRINKING SALES / JUNK-RATED DEBT on their words; four dashed
                        slots wait from line 4; COMING UP: the
                        Microsoft sign (THE DEAL), the Newton and eMate (THE CUTS), the iMac (THE IMAC) on their words, and a
                        closed red box "?" THE BORING FIX: 2× MICROSOFT'S $150M (on "twice")
    D k=3  lines 7-10   net sales bars on one scale, fiscal 1995-1998 (dashed empty columns first; each bar lands on its
                        word, its value in white inside it); the 1997 bar's lost third
                        as a red hatched ghost: −36%; a little ledger of losses in red ink: FISCAL 1996 (816), FISCAL 1997
                        (1,045), TWO YEARS (1,861) double-underlined
    E k=4  lines 11-13  Jobs's 2010 memory on a typeset slip + 90 day squares (on "ninety"); they go grey on "memory":
                        HIS MEMORY · NOT IN ANY FILING; the cash bars wait as dashed outlines with $?.??B from line 11;
                        THE FILINGS: cash Sept 1996 $1.75B vs Sept 1997 $1.46B on one scale,
                        the drop hatched red: DOWN $286M; NOT BROKE. BUT BLEEDING.
    F k=5  lines 14-16  S&P, OCT 1997: B− and CCC in red (dashed slots first), a JUNK stamp; a typeset excerpt of the
                        fiscal 1997 10-K (dashed slot first) with "significant voluntary employee turnover" underlined in
                        red; MAC OS · AGING (red, underlined), LATE 1996: A NEW OS? and a red pencil arrow out to the
                        right (the turn: the money column inks (1,045), then the carriage return to entry 2)
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll). Nothing here may be added after
E(16) + 0.4; scene.py adds the turn.
"""
import kit
from kit import Tag, Txt
from engine import PenMark, Print, Stamp

from items import (INK, MUTE, PENCIL, RED, Arrow, Block, DayCells, Entries, Excerpt, Hatch, QuoteSlip, Rule, Veil)


def build(film, doc, ctx):
    L, E, W, S, F = ctx.L, ctx.E, ctx.W, ctx.S, ctx.F
    add, cam, frame, head, note, Land = ctx.add, ctx.cam, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731
    B = lambda v: f"${v / 1e9:.2f}B"                                                   # noqa: E731

    # ================================================================ A  the hook (frame 0): line 1
    ax, ay = ctx.st(1, 0)
    ph = add(Print("P01", ax - 1010, ay + 10, 1500, rot=-1.6, t_in=-1.0, pin=False, border=0.025))
    pw, phh = ph.size_from(doc.meta)
    note("APPLE'S CAMPUS SIGN  ·  A LATER PHOTO", ax - 1010, ay + 10 + phh / 2 + 150, -1.0, max_w=1400)
    rx = ax + 810                                                   # the right column's centre
    q1, q2 = "HOW DID A $1 BILLION LOSS", "BECOME A COMEBACK?"
    qs = min(250, kit.fit(res, q1, 1950, "cond", 0.04))
    add(Txt(q1, rx, ay - 760 + qs * 0.9, qs, -1.0))
    add(Txt(q2, rx, ay - 760 + qs * 1.95, qs, -1.0))
    y_num = ay + 370
    add(Land(rx, y_num, 520, -F.NET[1997], -1.0, fmt=lambda v: f"−${v / 1e9:.3f}B", rgb=ctx.RED, max_w=1950))
    nw = min(tw(f"−${-F.NET[1997] / 1e9:.3f}B", 520, 0.03), 1950)
    t_lost = W(1, "lost")
    for k in (0, 1):                                                # the accountant's double rule, in red, on "lost"
        add(Rule((rx - nw / 2, y_num + 60 + 34 * k), (rx + nw / 2, y_num + 60 + 34 * k), t_lost + 0.05 + 0.12 * k, dur=0.35,
                 width=14, rgb=ctx.RED, sfx=(k == 0)))
    add(Txt("NET LOSS  ·  ONE FISCAL YEAR", rx, y_num + 225, 110, W(1, "single") - 0.1, rgb=ctx.RED, track=0.08))
    note(f"{F.FY97_LABEL}  ·  {F.SRC_K97}", rx, y_num + 335, -1.0, max_w=1950)
    z0 = frame(0.0, ax - 20, ay - 30, SW, 1700, rot=-0.3, strength=0.18, radius=3300)
    cam(t_lost + 0.4, ax + 20, ay - 30, z0 * 1.012, -0.1, radius=3000, strength=0.2, at=0.39, light=(rx, y_num - 200))
    cam(E(1) - 0.05, ax + 60, ay - 30, z0 * 1.025, 0.1, radius=3000, strength=0.22, at=0.39, light=(rx, y_num - 100))

    # ================================================================ B  today, and the three days: lines 2-3
    bx, by = ctx.st(1, 1)
    head("APPLE TODAY", bx - 1750, by - 640, L(2) - 0.4, align="left", size=110)
    t_132 = W(2, "hundred")
    lx = bx - 900
    add(Land(lx, by - 240, 420, F.FY26["net"], t_132, fmt=lambda v: f"${v / 1e9:.1f}B", hit=0.3, spin_from=L(2) - 0.4, max_w=1700))
    add(Txt("NET PROFIT  ·  FISCAL 2026", lx, by - 90, 110, t_132 + 0.15, track=0.08))
    note(F.FY26_LABEL + "  ·  " + F.SRC_K26, lx, by + 15, t_132 + 0.3, max_w=1750)
    t_pace = W(3, "pace")
    add(Txt("÷ 365 DAYS", bx + 950, by - 470, 130, t_pace - 0.2, rgb=MUTE, track=0.08))
    add(Land(bx + 950, by - 240, 260, F.profit_per_day_26, t_pace, fmt=lambda v: f"${v / 1e6:.0f}M", hit=0.15, spin_from=t_pace - 0.2))
    add(Txt("A DAY", bx + 950, by - 100, 110, t_pace + 0.1, track=0.1))
    # the 1997 loss on one scale, and three days of fiscal-2026 profit that cover it
    x0, wloss = bx - 1700, 3000.0
    yb0, yb1 = by + 300, by + 520
    day_w = wloss * F.profit_per_day_26 / -F.NET[1997]
    assert 2 * day_w < wloss < 3 * day_w
    t_earn, t_three = W(3, "earns"), W(3, "three")
    add(Block(x0, yb0, x0 + wloss, yb1, L(2) - 0.2, rgb=ctx.RED, dash=(46, 30), width=14, radius=6, z=26))
    add(Txt(f"THE 1997 LOSS: −${-F.NET[1997] / 1e9:.3f}B", x0, yb0 - 70, 100, L(2) - 0.1, rgb=ctx.RED, align="left", track=0.06))
    tds = [t_earn + 0.1, t_earn + 0.1 + (t_three - t_earn - 0.25) / 2, t_three - 0.15]
    for k, td in enumerate(tds):
        xa = x0 + k * day_w + (10 if k else 0)
        add(Block(xa, yb0 + 22, x0 + (k + 1) * day_w - 10, yb1 - 22, td, dur=0.35, rgb=INK, radius=4, sfx=True))
        add(Txt(f"DAY {k + 1}", x0 + (k + 0.5) * day_w, yb1 + 125, 100, td + 0.1, track=0.08))
    t_days = W(3, "days")
    add(Txt(f"≈ {F.days_to_earn_97_loss:.1f} DAYS", x0 + 3 * day_w, yb0 - 70, 130, t_days, align="right", track=0.06))
    note("FISCAL 2026 NET PROFIT ÷ 365, NEXT TO THE 1997 LOSS  ·  ONE SCALE  ·  " + F.NOT_INFLATION, bx, by + 765, t_days + 0.2, max_w=3500)
    frame(L(2) + 0.5, bx - 120, by, SW, SH, rot=0.2, strength=0.22, light=(lx, by - 250), radius=2600)
    frame(t_132 + 0.5, bx - 60, by, SW, SH, zoom=Z * 1.02, rot=0.1, strength=0.22, light=(lx + 300, by - 250), radius=2800)
    frame(t_pace + 0.3, bx + 0, by + 20, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.22, light=(bx + 300, by + 100), radius=2800)
    frame(t_three + 0.2, bx + 15, by + 30, SW, SH, zoom=Z * 1.04, rot=-0.2, strength=0.22, light=(bx, by + 400), radius=2600)
    frame(E(3) - 0.2, bx + 25, by + 40, SW, SH, zoom=Z * 1.05, rot=-0.25, strength=0.22, light=(bx, by + 400), radius=2600)

    # ================================================================ C  the question; coming up: lines 4-6
    cx, cy = ctx.st(1, 2)
    t_q = L(4) - 0.4
    add(Txt("HOW DID IT TURN AROUND?", cx, cy - 560, 230, t_q))
    add(Tag("SHRINKING SALES", cx - 820, cy - 430, 105, W(4, "shrinking") - 0.1, rgb=ctx.RED, rot=-1.5))
    add(Tag("JUNK-RATED DEBT", cx + 820, cy - 430, 105, W(4, "junk") - 0.1, rgb=ctx.RED, rot=1.5))
    add(Tag("COMING UP", cx - 1780, cy - 250, 95, L(5) - 0.1, rgb=INK, align="left", sfx=False))
    xs = [cx - 1350, cx - 450, cx + 450, cx + 1350]
    ty = cy + 170
    for k, x in enumerate(xs):                                      # the four slots wait on the sheet from line 4
        add(Block(x - 410, ty - 290, x + 410, ty + 290, L(4) - 0.3 + 0.12 * k, rgb=PENCIL, dash=(34, 26), width=8, radius=8, z=5))
    tiles = [("P03", "THE DEAL", W(5, "deal") - 0.15, -1.4), ("P04", "THE CUTS", W(5, "killed") - 0.15, 1.2),
             ("P05", "THE IMAC", W(5, "computer") - 0.3, -0.8)]
    for (key, lab, t, rot), x in zip(tiles, xs):
        add(Print(key, x, ty, 790, rot=rot, t_in=t, pin=False, border=0.03))
        add(Txt(lab, x, cy + 590, 125, t + 0.15, track=0.08))
    note("MICROSOFT'S CAMPUS", xs[0], cy + 700, tiles[0][2] + 0.3, max_w=800)
    note("NEWTON AND EMATE", xs[1], cy + 700, tiles[1][2] + 0.3, max_w=800)
    note("AN IMAC, 1998 MODEL", xs[2], cy + 700, tiles[2][2] + 0.3, max_w=800)
    t_fix, t_twice = W(6, "glamorous") - 0.2, W(6, "twice")
    add(Block(xs[3] - 380, ty - 270, xs[3] + 380, ty + 270, t_fix, rgb=ctx.RED, dash=(40, 28), width=14, radius=8))
    add(Txt("?", xs[3], ty + 150, 420, t_fix + 0.1, rgb=ctx.RED))
    add(Txt("THE BORING FIX", xs[3], cy + 590, 125, t_fix + 0.2, track=0.08))
    add(Txt("2× MICROSOFT'S $150M", xs[3], cy + 700, 92, t_twice, rgb=ctx.RED, track=0.04, max_w=820))
    frame(L(4) + 0.45, cx, cy - 60, SW, SH, rot=-0.2, strength=0.2, light=(cx, cy - 400), radius=2600)
    frame(W(4, "junk") + 0.3, cx + 20, cy - 40, SW, SH, zoom=Z * 1.02, rot=-0.1, strength=0.2, light=(cx, cy - 300), radius=2800)
    frame(L(5) + 0.4, cx - 60, cy, SW, SH, zoom=Z * 1.02, rot=0.0, strength=0.22, light=(xs[0], cy + 150), radius=2600)
    frame(W(5, "computer") + 0.3, cx + 20, cy + 10, SW, SH, zoom=Z * 1.03, rot=0.1, strength=0.22, light=(xs[2], cy + 150), radius=2600)
    frame(t_twice + 0.2, cx + 15, cy + 20, SW, SH, zoom=Z * 1.05, rot=0.2, strength=0.22, light=(xs[3], cy + 250), radius=2400)
    frame(E(6) - 0.2, cx + 20, cy + 30, SW, SH, zoom=Z * 1.06, rot=0.25, strength=0.22, light=(xs[3], cy + 250), radius=2400)

    # ================================================================ D  sales and the losses: lines 7-10
    dx, dy = ctx.st(1, 3)
    head("NET SALES  ·  FISCAL YEARS", dx - 1750, dy - 660, L(7) - 0.5, align="left", size=110)
    base = dy + 430
    hmax = 900.0
    sc = hmax / F.SALES[1995]
    bxs = {1995: dx - 1450, 1996: dx - 890, 1997: dx - 330, 1998: dx + 230}
    bw = 420
    add(Rule((dx - 1720, base), (dx + 500, base), L(7) - 0.4, dur=0.5, width=10, rgb=INK))
    for k, x in enumerate(bxs.values()):                            # four empty columns wait for their bars
        add(Block(x - bw / 2, base - hmax, x + bw / 2, base, L(7) - 0.35 + 0.08 * k, rgb=PENCIL, dash=(30, 24), width=7, radius=6, z=5))
    t_bar = {1995: W(7, "eleven") - 0.2, 1996: W(8, "Two") - 0.05, 1997: W(8, "seven") - 0.2, 1998: W(8, "six") - 0.2}
    t_val = {1995: W(7, "eleven"), 1996: W(8, "later"), 1997: W(8, "seven"), 1998: W(8, "six")}
    for yr, x in bxs.items():
        h = F.SALES[yr] * sc
        add(Block(x - bw / 2, base - h, x + bw / 2, base, t_bar[yr], dur=0.45, grow="up", rgb=INK, radius=6, sfx=True))
        add(Land(x, base - h + 140, 104, F.SALES[yr], t_val[yr], fmt=B, rgb=(252, 249, 242), z=72))
        add(Txt(str(yr), x, base + 125, 110, L(7) - 0.3, rgb=MUTE, track=0.06))
    # the lost third: the 1997 bar's ghost up to the 1995 level, hatched red
    t_36 = W(8, "seven") + 0.45
    h95, h97 = F.SALES[1995] * sc, F.SALES[1997] * sc
    x97 = bxs[1997]
    add(Block(x97 - bw / 2, base - h95, x97 + bw / 2, base - h97, t_36 - 0.1, rgb=ctx.RED, dash=(30, 22), width=9, radius=4))
    add(Hatch(x97 - bw / 2, base - h95, x97 + bw / 2, base - h97, t_36, dur=0.4, grow="down", spacing=36, width=7, frame=False))
    add(Txt(f"−{F.sales_drop_95_97 * 100:.0f}%", x97, base - h95 - 55, 150, t_36 + 0.2, rgb=ctx.RED))
    note(f"{F.SRC_K97} AND {F.SRC_K98}  ·  YEARS END IN LATE SEPTEMBER", dx - 600, dy + 765, L(7) + 0.3, max_w=2300)
    # the losses, as ledger entries in red ink
    ex0, ew = dx + 760, 1000
    head("NET INCOME, $M", ex0, dy - 560, L(7) + 0.3, align="left", size=100)
    add(Block(ex0 - 40, dy - 470, ex0 + ew + 40, dy + 380, L(7) + 0.4, rgb=PENCIL, dash=(30, 24), width=7, radius=8, z=5,
              t_out=W(9, "eight") - 0.2))
    t_816, t_1045, t_186 = W(9, "eight"), W(9, "then") + 0.25, W(10, "nine")
    add(Entries(ex0, dy - 300, ew, [dict(label="FISCAL 1996", fig=F.ledger(F.NET[1996]), t=t_816, red=True),
                                   dict(label="FISCAL 1997", fig=F.ledger(F.NET[1997]), t=t_1045, red=True)],
                total=dict(label="TWO YEARS", fig=F.ledger(-F.loss_2y), t=t_186, red=True), size=170, label_size=95))
    add(Txt(f"= −${F.loss_2y / 1e9:.2f}B", ex0 + ew, dy + 560, 150, t_186 + 0.6, rgb=ctx.RED, align="right"))
    # (stage 2: re-framed; the keys used to drift to dx + 200, which left the header and the source line 30 px from the
    # frame's left edge. Content spans dx - 1750 .. dx + 1800: every key keeps it >= 5 % inside the frame.)
    frame(L(7) + 0.45, dx - 100, dy, SW, SH, rot=0.2, strength=0.22, light=(dx - 700, dy), radius=2400)
    frame(W(8, "seven") + 0.3, dx - 60, dy, SW, SH, zoom=Z * 1.02, rot=0.1, strength=0.22, light=(dx - 500, dy), radius=2600)
    frame(L(9) + 0.4, dx + 30, dy - 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.22, light=(ex0 + 500, dy), radius=2400)
    frame(t_186 + 0.3, dx + 35, dy - 10, SW, SH, zoom=Z * 1.045, rot=-0.2, strength=0.22, light=(ex0 + 500, dy + 200), radius=2300)
    frame(E(10) - 0.2, dx + 30, dy, SW, SH, zoom=Z * 1.055, rot=-0.25, strength=0.22, light=(ex0 + 500, dy + 200), radius=2300)

    # ================================================================ E  his memory vs the filings: lines 11-13
    exx, eyy = ctx.st(1, 4)
    t_q90 = L(11) - 0.2
    qx = exx - 960
    add(QuoteSlip(exx - 900, eyy - 400, 1700, 660, t_q90, lines=[F.Q_D8[:F.Q_D8.index("going") - 1], F.Q_D8[F.Q_D8.index("going"):]],
                  source=F.SRC_D8, size=150, rot=-1.0))
    t90 = W(11, "ninety")
    cx_l = exx - 1640
    cells = add(DayCells(cx_l, eyy + 20, F.D8_DAYS, 18, 60, t90 - 0.1, gap=14, appear=0.7,
                         steps=[dict(t=W(12, "memory") - 0.1, a=0, b=F.D8_DAYS, state="grey", dur=0.5, order="random")]))
    cw, ch_ = cells.size()
    add(Txt(f"= {F.D8_DAYS} DAYS", cx_l, eyy + 20 + ch_ + 140, 120, t90 + 0.4, rgb=ctx.RED, align="left", track=0.06))
    add(Tag("HIS MEMORY  ·  NOT IN ANY FILING", cx_l, eyy + 20 + ch_ + 200, 88, W(12, "memory") + 0.3, rgb=INK, align="left"))
    t_fil = W(12, "filings")
    cx0 = exx + 150
    head("THE FILINGS: APPLE'S CASH", cx0, eyy - 640, t_fil - 0.1, align="left", size=110, rgb=INK)
    csc = 1500 / F.CASH[1996]
    w96, w97 = F.CASH[1996] * csc, F.CASH[1997] * csc
    t_175, t_146 = W(13, "seven"), W(13, "four")
    t_sk = L(11) + 0.3                                              # the cash skeleton waits on the right from line 11
    add(Txt("SEPT 1996", cx0, eyy - 330, 100, t_sk, rgb=MUTE, align="left", track=0.06))
    add(Block(cx0, eyy - 290, cx0 + w96, eyy - 110, t_sk, rgb=PENCIL, dash=(34, 26), width=8, radius=6, z=5))
    add(Block(cx0, eyy - 290, cx0 + w96, eyy - 110, t_175 - 0.25, dur=0.45, rgb=INK, radius=6, sfx=True))
    add(Land(cx0 + w96, eyy - 330, 150, F.CASH[1996], t_175, fmt=B, align="right", spin_from=t_sk))
    add(Txt("SEPT 1997", cx0, eyy + 70, 100, t_sk + 0.1, rgb=MUTE, align="left", track=0.06))
    add(Block(cx0, eyy + 110, cx0 + w96, eyy + 290, t_sk + 0.1, rgb=PENCIL, dash=(34, 26), width=8, radius=6, z=5))
    add(Block(cx0, eyy + 110, cx0 + w97, eyy + 290, t_146 - 0.25, dur=0.45, rgb=INK, radius=6, sfx=True))
    add(Land(cx0 + w97, eyy + 70, 150, F.CASH[1997], t_146, fmt=B, align="right", spin_from=t_sk + 0.1))
    t_drop = W(13, "four") + 0.3                                    # right after $1.46B lands, so it reads before the move
    add(Hatch(cx0 + w97, eyy + 110, cx0 + w96, eyy + 290, t_drop, dur=0.35, grow="right", spacing=32, width=7))
    add(Txt(f"DOWN ${F.cash_drop_97 / 1e6:.0f}M", cx0 + w96, eyy + 440, 140, t_drop + 0.2, rgb=ctx.RED, align="right"))
    add(Txt("NOT BROKE. BUT BLEEDING.", cx0 + 750, eyy + 640, 130, W(13, "six") + 0.45, track=0.05))
    note("INCL. CASH EQUIVALENTS  ·  " + F.SRC_K97, cx0 + 750, eyy + 760, t_fil + 0.2, max_w=1750)
    frame(L(11) + 0.45, exx - 240, eyy, SW, SH, rot=-0.2, strength=0.22, light=(qx, eyy - 200), radius=2300)
    frame(t90 + 0.6, exx - 190, eyy + 20, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.22, light=(qx, eyy + 150), radius=2300)
    frame(W(12, "memory") + 0.4, exx - 150, eyy + 20, SW, SH, zoom=Z * 1.04, rot=0.0, strength=0.22, light=(qx, eyy + 250), radius=2400)
    frame(t_fil + 0.3, exx + 40, eyy, SW, SH, zoom=Z * 1.03, rot=0.1, strength=0.22, light=(cx0 + 750, eyy - 100), radius=2400)
    frame(t_146 + 0.4, exx + 50, eyy + 10, SW, SH, zoom=Z * 1.05, rot=0.2, strength=0.22, light=(cx0 + 750, eyy + 100), radius=2300)
    frame(E(13) - 0.05, exx + 45, eyy + 15, SW, SH, zoom=Z * 1.06, rot=0.25, strength=0.22, light=(cx0 + 750, eyy + 300), radius=2300)

    # ================================================================ F  junk, turnover, the aging OS: lines 14-16
    fx, fy = ctx.st(1, 5)
    sx = fx - 1260
    head("S&P  ·  OCTOBER 1997", sx, fy - 650, L(14) - 0.3, size=110)
    t_b, t_c, t_junk = W(14, "minus") - 0.15, W(14, "triple"), W(14, "junk")
    for k in (-1, 1):                                               # two empty rating slots wait from the line start
        add(Block(sx + 330 * k - 300, fy - 560, sx + 330 * k + 300, fy - 150, L(14) - 0.3, rgb=PENCIL, dash=(30, 24), width=7,
                  radius=8, z=5, t_out=t_b - 0.1))
    exw, exh, exy = 1300, 1180, fy - 120                          # the excerpt page (its dashed slot waits from line 14)
    add(Block(fx + 230 - exw / 2, exy - exh / 2, fx + 230 + exw / 2, exy + exh / 2, L(14) - 0.2, rgb=PENCIL, dash=(30, 24), width=7,
              radius=6, z=5, t_out=L(15) - 0.3))
    add(Txt("B−", sx - 330, fy - 230, 400, t_b, rgb=ctx.RED))
    add(Txt("CCC", sx + 330, fy - 230, 400, t_c, rgb=ctx.RED))
    add(Txt("APPLE'S DEBT RATINGS", sx, fy - 70, 100, L(14) - 0.2, rgb=MUTE, track=0.08))
    add(Stamp("JUNK", sx, fy + 190, size=200, rot=-7, t_in=t_junk - 0.04, rgb=ctx.RED))
    note("SENIOR / SUBORDINATED DEBT  ·  " + F.SRC_K97, sx, fy + 420, t_b + 0.4, max_w=1150)
    t15 = L(15) - 0.25
    xx = fx + 230
    exc = add(Excerpt(xx, exy, exw, exh, t15, kicker=F.SRC_K97 + "  ·  TYPESET EXCERPT",
                      text=f"… {F.Q_TURNOVER} …", size=104, rows_before=2, rows_after=2, rot=0.8))
    assert exc.margin(res) >= 0.07, exc.margin(res)                # every row sits on the paper (stage-2 fix)
    for (px, py), wd in exc.spans(res, F.Q_TURNOVER):
        add(PenMark("underline", px, py + 70, wd + 30, 14, t_in=W(15, "significant") + 0.1, dur=0.9, width=14, seed=5, rot=0.8, rgb=ctx.RED))
    # stage 4: once line 16 moves on to the OS, the excerpt (line 15's beat) sinks back into the sheet, so the turn's hold
    # (scene.py aims it to keep MAC OS / AGING / LATE 1996: >= 6 % inside the frame) shows no slip cut at its left edge
    add(Veil(film, ctx.ledger, xx - exw / 2 - 90, exy - exh / 2 - 90, xx + exw / 2 + 90, exy + exh / 2 + 90, W(16, "late") - 0.1,
             strength=0.9, dur=0.9))
    rx2 = fx + 1360
    add(Tag("MAC OS", rx2, fy - 620, 120, L(16) - 0.05, rgb=INK))
    add(Txt("AGING", rx2, fy - 300, 190, W(16, "ageing") - 0.05, rgb=ctx.RED, track=0.06))      # US spelling (voice: "ageing")
    add(PenMark("underline", rx2, fy - 255, 470, 16, t_in=W(16, "ageing") + 0.2, dur=0.4, width=14, seed=9, rgb=ctx.RED))
    add(Txt("LATE 1996:", rx2, fy - 20, 160, W(16, "late") - 0.05, rgb=ctx.RED))
    add(Txt("A NEW OS?", rx2, fy + 170, 150, W(16, "shopping")))
    add(Arrow((rx2 - 330, fy + 360), (fx + 2050, fy + 360), W(16, "new") - 0.1, dur=0.5, width=16, head=80, rgb=ctx.RED, sfx=True))
    frame(L(14) + 0.45, fx - 290, fy, SW, SH, rot=-0.2, strength=0.22, light=(sx, fy - 100), radius=2300)
    frame(t_junk + 0.3, fx - 250, fy + 10, SW, SH, zoom=Z * 1.02, rot=-0.1, strength=0.22, light=(sx, fy + 100), radius=2400)
    frame(L(15) + 0.4, fx - 80, fy, SW, SH, zoom=Z * 1.03, rot=0.1, strength=0.22, light=(xx, fy - 100), radius=2400)
    frame(L(16) + 0.4, fx - 40, fy, SW, SH, zoom=Z * 1.03, rot=0.2, strength=0.22, light=(rx2 - 200, fy - 100), radius=2400)
    frame(E(16) + 0.1, fx - 20, fy + 20, SW, SH, zoom=Z * 1.045, rot=0.3, strength=0.22, light=(rx2, fy + 100), radius=2400)
