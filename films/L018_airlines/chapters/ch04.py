"""Chapter 4  BAGS, SEATS & FREIGHT  (lines 46-56, 3:57-4:51).  Region 4, bottom right of the board.

Stations (ctx.st(4, col, row)), in the order the camera visits them (in from above, then leftwards, exit bottom-left):
    A (2,0)  lines 46-48  baggage claim photo; 7.4 suitcases (one = $1B of baggage fees) over 6 coins (the whole US
                          industry's net profit); a dashed line and a red ring mark the suitcases that stick out
    B (1,0)  lines 49-50  a balance: the $165B weight (fees & extras) drops and tips it, the $162B weight (air cargo)
                          drops and it swings back to almost level, fees still the heavier pan
    C (0,0)  lines 51-54  premium cabin photo (right); Delta's two ticket bars against their 2024 marks (+7 %, -5 %); push in
                          on the bar ends: ALMOST LEVEL
    D (0,1)  lines 55-56  one dollar as 100 coins: 72 tickets, 14 fees & extras, 14 cargo; WOULD YOU OWN ONE?; route out
Every number comes from ctx.F (facts.py). Nothing here may be added after E(56) + 0.4.
"""
import kit
from kit import Num, Tag, Txt
from engine import PenMark, Print

from items import Balance, Block, CentGrid, Rule, Units


def build(film, doc, ctx):
    L, E, W, S, F = ctx.L, ctx.E, ctx.W, ctx.S, ctx.F
    add, cam, frame, head, note = ctx.add, ctx.cam, ctx.frame, ctx.head, ctx.note
    GOLD, RED = ctx.GOLD, ctx.RED
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    bn = lambda v, d=1: f"${v / 1e9:,.{d}f}B"                                   # noqa: E731

    # ================================================================ A  bags against the whole profit: lines 46-48
    ax, ay = ctx.st(4, 2, 0)
    assert F.US_BAGS_25 > F.US_NET_25
    px = ax - 1140
    photo = add(Print("P06", px, ay - 190, 1240, rot=-0.8, t_in=L(46) - 0.75, pin=False, border=0.02))
    ph = photo.size_from(doc.meta)[1]
    add(Tag("US AIRLINES  ·  2025", px, ay - 190 + ph / 2 + 50, 125, W(46, "US") - 0.05, rot=-0.8, rgb=GOLD))
    x0, s, gap = ax - 330, 230, 36
    head("ONE SYMBOL = $1 BILLION", x0, ay - 660, L(46) - 0.6, align="left")
    t74, t60 = W(46, "seven"), W(47, "six")
    y1, y2 = ay - 150, ay + 510                                              # centre lines of the two rows
    add(Num(x0, y1 - 180, 340, F.US_BAGS_25, t74, dur=0.01, rgb=GOLD, align="left", hit=0.35, spin_from=L(46) - 0.4,
            fmt=lambda v: bn(F.US_BAGS_25)))
    add(Txt("BAGGAGE FEES", x0 + 850, y1 - 180, 140, W(46, "baggage") - 0.1, rgb=S.mute, align="left", track=0.06))
    bags = add(Units(x0, y1, F.US_BAGS_25 / 1e9, t74 - 0.05, s=s, gap=gap, step=0.1, rgb=GOLD, glyph="bag"))
    add(Num(x0, y2 - 180, 340, F.US_NET_25, t60, dur=0.01, align="left", hit=0.3, spin_from=L(47) - 0.1, fmt=lambda v: bn(F.US_NET_25)))
    add(Txt("NET PROFIT, AFTER TAX", x0 + 850, y2 - 180, 140, W(47, "earned") - 0.1, rgb=S.mute, align="left", track=0.06))
    coins = add(Units(x0, y2, F.US_NET_25 / 1e9, t60 - 0.05, s=s, gap=gap, step=0.09, rgb=S.ink, glyph="coin"))
    note("US BUREAU OF TRANSPORTATION STATISTICS, MAY 2026", x0, ay + 715, W(46, "collected"), size=88, align="left", max_w=2000)
    # line 48: fees are revenue; the suitcases that stick out past the profit
    add(Txt("FEES ARE REVENUE, NOT PROFIT", px, ay + 520, 125, W(48, "not") - 0.1, max_w=1280, track=0.05))
    xe = coins.right + gap / 2
    for k, (ya, yb) in enumerate(((y1 - 150, y1 + 160), (y2 - 140, y2 + 140))):          # in two parts: the row-2 label sits between them
        add(Rule((xe, ya), (xe, yb), W(48, "bags") - 0.1 + 0.2 * k, dur=0.3, width=9, rgb=S.ink, dash=(30, 24), z=40))
    ex0 = xe + gap / 2
    add(PenMark("ellipse", (ex0 + bags.end_x) / 2 + 10, y1 + 5, bags.end_x - ex0 + 190, 400, t_in=W(48, "more") - 0.05, dur=0.45, width=13,
                seed=5, rot=-3, rgb=RED))
    frame(L(46) + 0.45, ax - 40, ay, SW, SH, rot=0.3, light=(px + 200, ay - 150), radius=2600)
    frame(t74 + 0.4, ax + 50, ay - 10, SW, SH, zoom=Z * 1.05, rot=0.1, light=(x0 + 900, y1 - 100), radius=1900, strength=0.45)
    frame(E(46) - 0.05, ax + 60, ay - 10, SW, SH, zoom=Z * 1.06, rot=0.0, light=(x0 + 900, y1 - 100), radius=1900, strength=0.45)
    frame(t60 + 0.4, ax + 50, ay + 20, SW, SH, zoom=Z * 1.05, rot=-0.2, light=(x0 + 800, y2 - 100), radius=1900, strength=0.45)
    frame(E(47) - 0.05, ax + 40, ay + 20, SW, SH, zoom=Z * 1.06, rot=-0.3, light=(x0 + 800, y2 - 100), radius=1900, strength=0.45)
    frame(W(48, "not") + 0.35, ax - 50, ay + 20, SW, SH, zoom=Z * 1.03, rot=-0.1, light=(px, ay + 380), radius=1900, strength=0.45)
    frame(W(48, "bags") + 0.3, ax + 40, ay + 10, SW, SH, zoom=Z * 1.06, rot=0.1, light=(xe, ay + 150), radius=1700, strength=0.5)
    frame(W(48, "more") + 0.45, ax + 85, ay + 10, SW, SH, zoom=Z * 1.1, rot=0.2, light=(bags.end_x - 200, y1 + 40), radius=1300, strength=0.55)
    frame(E(48) - 0.2, ax + 90, ay + 10, SW, SH, zoom=Z * 1.11, rot=0.3, light=(bags.end_x - 200, y1 + 40), radius=1300, strength=0.55)

    # ================================================================ B  fees against freight: lines 49-50
    bx, by = ctx.st(4, 1, 0)
    assert F.ANC_26 > F.CARGO_26
    t165, t162 = W(49, "a hundred"), W(50, "a hundred")
    head("GLOBAL AIRLINES  ·  2026 FORECAST", bx - 1750, by - 680, L(49) - 0.7, align="left")
    bal = add(Balance(bx, by - 400, L(49) - 0.7,
                      left=dict(text=bn(F.ANC_26, 0), label="FEES & EXTRAS", t=W(49, "fees") - 0.1, t_num=t165, rgb=GOLD, label_rgb=GOLD),
                      right=dict(text=bn(F.CARGO_26, 0), label="AIR CARGO", t=W(50, "cargo") - 0.15, t_num=t162, rgb=S.ink),
                      tilts=(10.0, 2.2)))
    note("IATA, JUNE 2026", bx + 1750, by + 760, L(49) + 0.4, size=92, align="right")
    lx, rx = bx - bal.half, bx + bal.half
    frame(L(49) + 0.45, bx + 40, by, SW, SH, rot=-0.3, light=(bx, by - 100), radius=2700)
    frame(W(49, "extras") + 0.3, bx - 30, by + 10, SW, SH, zoom=Z * 1.04, rot=-0.1, light=(lx, by + 150), radius=1800, strength=0.5)
    frame(t165 + 0.4, bx - 55, by + 15, SW, SH, zoom=Z * 1.07, rot=0.1, light=(lx, by + 150), radius=1700, strength=0.5)
    frame(E(49) - 0.05, bx - 55, by + 15, SW, SH, zoom=Z * 1.08, rot=0.2, light=(lx, by + 150), radius=1700, strength=0.5)
    frame(W(50, "cargo") + 0.5, bx + 50, by + 10, SW, SH, zoom=Z * 1.06, rot=0.3, light=(rx, by + 50), radius=1700, strength=0.5)
    frame(t162 + 0.45, bx + 30, by, SW, SH, zoom=Z * 1.03, rot=0.1, light=(bx, by + 20), radius=2600)
    frame(E(50) - 0.2, bx + 10, by, SW, SH, zoom=Z * 1.04, rot=0.0, light=(bx, by + 20), radius=2600)

    # ================================================================ C  the front of the plane: lines 51-54
    cx, cy = ctx.st(4, 0, 0)
    assert 0.07 < F.prem_g < 0.075 and -0.05 < F.main_g < -0.04
    pcx = cx + 1215                                                          # the photo on the right: the camera comes from there
    pc = add(Print("P07", pcx, cy - 100, 1100, rot=-0.9, t_in=L(51) - 0.7, pin=False, border=0.02))
    pch = pc.size_from(doc.meta)[1]
    add(Tag("PREMIUM CABIN", pcx, cy - 100 + pch / 2 + 50, 125, W(51, "front") - 0.1, rot=-0.9, rgb=GOLD))   # a British Airways cabin: never "Delta"
    x0, full, bh = cx - 1730, 2150.0, 240
    sc = full / F.DAL_MAIN[2024]                                             # world px per dollar: all four values on one scale
    p24, p25, m25 = F.DAL_PREMIUM[2024] * sc, F.DAL_PREMIUM[2025] * sc, F.DAL_MAIN[2025] * sc
    y1, y2 = cy - 235, cy + 265
    ink = dict(rgb=kit.NAVY, shadow=False, pop=False)
    head("DELTA TICKET REVENUE, 2025", x0, cy - 640, L(52) - 0.25, align="left")
    # line 52: premium, past its 2024 mark
    t_p, t221 = W(52, "premium") - 0.15, W(52, "twenty-two")
    add(Txt("PREMIUM", x0, y1 - bh / 2 - 45, 140, t_p, align="left", track=0.05))
    add(Block(x0, y1 - bh / 2, x0 + p24, y1 + bh / 2, t_p + 0.05, dur=0.6, rgb=GOLD, radius=22, sfx=True))
    add(Block(x0 + p24 - 60, y1 - bh / 2, x0 + p25, y1 + bh / 2, W(52, "grew") - 0.1, dur=0.5, rgb=GOLD, radius=22))
    add(Rule((x0 + p24, y1 - bh / 2 + 14), (x0 + p24, y1 + bh / 2 - 14), W(52, "grew") - 0.2, dur=0.3, width=8, rgb=kit.NAVY, dash=(22, 18), z=40))
    add(Txt("2024", x0 + p24 - 26, y1 + bh / 2 - 28, 92, W(52, "grew") - 0.1, rgb=kit.NAVY, align="right", track=0.06, shadow=False))
    add(Num(x0 + full, y1 - bh / 2 - 45, 150, 7, W(52, "seven") - 0.05, dur=0.01, rgb=GOLD, align="right", fmt=lambda v: "+7% VS 2024"))
    add(Num(x0 + 70, y1 + 68, 190, F.DAL_PREMIUM[2025], t221, dur=0.01, align="left", hit=0.25, fmt=lambda v: bn(F.DAL_PREMIUM[2025]), **ink))
    # line 53: main cabin, back from its 2024 mark
    t_fell, t234 = W(53, "fell"), W(53, "twenty-three")
    add(Txt("MAIN CABIN", x0, y2 - bh / 2 - 45, 140, L(53) - 0.05, align="left", track=0.05))
    add(Block(x0, y2 - bh / 2, x0 + m25, y2 + bh / 2, L(53), dur=0.5, rgb=S.mute, radius=22, sfx=True))
    add(Block(x0 + m25 + 10, y2 - bh / 2, x0 + full, y2 + bh / 2, L(53) + 0.3, dur=0.2, rgb=S.mute, radius=22, t_out=t_fell - 0.1))   # the part that goes
    add(Block(x0 + m25 + 16, y2 - bh / 2 + 6, x0 + full, y2 + bh / 2 - 6, t_fell + 0.2, dur=0.4, rgb=RED, dash=(36, 26), width=10, radius=18))
    add(Num(x0 + p25 - 60, y2 - bh / 2 - 45, 150, 5, W(53, "five") - 0.05, dur=0.01, rgb=RED, align="right", fmt=lambda v: "−5% VS 2024"))   # left of line 54's rule
    add(Num(x0 + 70, y2 + 68, 190, F.DAL_MAIN[2025], t234, dur=0.01, align="left", hit=0.25, fmt=lambda v: bn(F.DAL_MAIN[2025]), **ink))
    # line 54: the two ends, almost level
    t_al = W(54, "almost")
    xe = x0 + p25
    add(Rule((xe, y1 + bh / 2 + 10), (xe, y2 + bh / 2 + 50), t_al - 0.15, dur=0.45, width=10, rgb=S.ink, dash=(30, 24), z=40))
    add(PenMark("ellipse", (xe + x0 + m25) / 2, y2, m25 - p25 + 170, 360, t_in=W(54, "much") - 0.05, dur=0.4, width=12, seed=8, rot=-2, rgb=RED))
    add(Txt("ALMOST LEVEL", x0 + full, cy + 540, 170, t_al + 0.2, rgb=GOLD, align="right", track=0.05))
    cam(L(51) + 0.45, pcx - 330, cy - 90, 1.2, -0.4, radius=1500, strength=0.45, light=(pcx, cy - 100), at=0.34)       # the photo first
    cam(E(51) + 0.1, pcx - 350, cy - 90, 1.24, -0.3, radius=1500, strength=0.45, light=(pcx, cy - 100), at=0.34)
    frame(W(52, "premium") + 0.3, cx - 30, cy - 10, SW, SH, zoom=Z * 1.04, rot=0.0, light=(x0 + 900, y1), radius=2000, strength=0.45)
    frame(t221 + 0.4, cx - 55, cy - 10, SW, SH, zoom=Z * 1.06, rot=-0.2, light=(x0 + 1500, y1), radius=1800, strength=0.5)
    frame(E(52) - 0.05, cx - 55, cy - 10, SW, SH, zoom=Z * 1.07, rot=-0.3, light=(x0 + 1500, y1), radius=1800, strength=0.5)
    frame(W(53, "five") + 0.4, cx - 50, cy + 10, SW, SH, zoom=Z * 1.05, rot=0.1, light=(x0 + 1500, y2), radius=1800, strength=0.5)
    frame(E(53) - 0.05, cx - 50, cy + 10, SW, SH, zoom=Z * 1.06, rot=0.2, light=(x0 + 1500, y2), radius=1800, strength=0.5)
    cam(t_al + 0.45, x0 + 900, cy + 40, 1.32, -0.2, radius=1300, strength=0.5, light=(xe, cy + 60))                   # the bars only: the photo is out of frame
    cam(W(54, "main") + 0.5, x0 + 912, cy + 40, 1.35, -0.3, radius=1300, strength=0.5, light=(xe + 60, cy + 150))
    frame(W(54, "fewer") + 0.4, cx + 30, cy + 10, SW, SH, zoom=Z * 1.02, rot=0.2, light=(pcx, cy - 50), radius=2200, strength=0.45)
    frame(E(54) - 0.3, cx + 40, cy + 20, SW, SH, zoom=Z * 1.04, rot=0.3, light=(pcx, cy - 50), radius=2200, strength=0.45)

    # ================================================================ D  72 cents of every dollar: lines 55-56
    dx, dy = ctx.st(4, 0, 1)
    whole = F.PAX_REV_26 + F.ANC_26 + F.CARGO_26
    n_t, n_f, n_c = (round(100 * v / whole) for v in (F.PAX_REV_26, F.ANC_26, F.CARGO_26))
    assert (n_t, n_f, n_c) == (72, 14, 14) and round(F.ticket_share * 100) == 72
    t72 = W(55, "seventy-two")
    grid = add(CentGrid(dx, dy - 250, [dict(n=n_t, rgb=S.ink, t=t72 - 0.6, dur=0.5),
                                       dict(n=n_f, rgb=GOLD, t=L(55) + 0.15, dur=0.25),
                                       dict(n=n_c, rgb=S.mute, t=L(55) + 0.5, dur=0.25)], L(55) - 0.65))
    left, right = dx - grid.w / 2, dx + grid.w / 2
    head("WHERE AIRLINE REVENUE COMES FROM  ·  2026 FORECAST", left, dy - 690, L(55) - 0.65, align="left")
    note("100 COINS = $1", right, dy - 690, L(55) - 0.5, size=110, align="right")
    note("IATA, JUNE 2026", right, dy + 745, L(55) + 0.8, size=92, align="right")
    add(Txt(f"FEES & EXTRAS  {bn(F.ANC_26, 0)}", right, dy + 195, 140, L(55) + 0.3, rgb=GOLD, align="right", track=0.05))
    add(Txt(f"AIR CARGO  {bn(F.CARGO_26, 0)}", right, dy + 375, 140, L(55) + 0.65, rgb=S.mute, align="right", track=0.05))
    n72 = add(Num(left, dy + 440, 420, n_t, t72, dur=0.01, suffix="¢", align="left", hit=0.35, spin_from=L(55) + 0.2))
    lx = left + n72.width(res) + 90
    add(Txt("OF EVERY $1", lx, dy + 275, 115, W(55, "every") - 0.1, rgb=S.mute, align="left", track=0.06))
    add(Txt("PASSENGER TICKETS", lx, dy + 440, 150, W(55, "passenger") - 0.1, align="left", track=0.05))
    frame(L(55) + 0.5, dx, dy - 20, SW, SH, rot=-0.3, light=(dx + 900, dy - 250), radius=2500)
    frame(t72 + 0.4, dx - 50, dy, SW, SH, zoom=Z * 1.05, rot=-0.1, light=(left + 900, dy + 50), radius=2100, strength=0.45)
    frame(E(55) - 0.05, dx - 55, dy, SW, SH, zoom=Z * 1.06, rot=0.0, light=(left + 900, dy + 150), radius=2100, strength=0.45)
    # line 56: the question, then the route to Buffett
    t_q = W(56, "would") - 0.15
    one = add(Txt("WOULD YOU", left, dy + 745, 240, t_q, align="left", type_on=0.3))
    add(Txt("OWN ONE?", left + one.width(res) + 80, dy + 745, 240, W(56, "own") - 0.1, rgb=GOLD, align="left", type_on=0.3))
    film.cue("impact", W(56, "own"), 0.3)
    frame(W(56, "own") + 0.45, dx - 60, dy + 30, SW, SH, zoom=Z * 1.04, rot=0.1, light=(left + 900, dy + 640), radius=2000, strength=0.45)
    frame(W(56, "Warren") - 0.1, dx - 70, dy + 30, SW, SH, zoom=Z * 1.05, rot=0.2, light=(left + 900, dy + 640), radius=2000, strength=0.45)
    ctx.route_out(4, (left - 140, dy - 250), W(56, "Warren") - 0.1)
    frame(W(56, "answer") + 0.1, dx - 150, dy + 10, SW, SH, zoom=Z * 1.02, rot=0.0, light=(left - 100, dy - 250), radius=2600)
    frame(E(56) + 0.3, dx - 270, dy - 50, SW, SH, zoom=Z * 1.0, rot=-0.3, light=(left - 400, dy - 400), radius=2800)
