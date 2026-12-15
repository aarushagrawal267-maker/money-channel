"""Chapter 3  THE MILES MACHINE  (lines 30-45, 2:35-3:56).  Region 3, top right of the board.

Stations (ctx.st(3, col, row)), in the order the camera visits them (a vertical snake, exit bottom-right, downwards):
    A (0,0)  lines 30-31  the deal as a flow: AIRLINE <-> BANK -> YOU (miles out, a thick gold stream of cash back), the seat later
    B (0,1)  lines 32-33  American Airlines: a sliver of net profit against a tower of partner cash; the camera rides it up
    C (1,1)  lines 34-36  Delta: $8.2B from American Express (the film's one boom; it pays off the hook's "$?.?B"),
                          the smaller pre-tax profit under it, then 1 dollar in 8 of Delta's revenue
    D (1,0)  lines 37-38  three cards: cash today / the airline sets the price / some miles never get used
    E (2,0)  lines 39-42  United's 8-K page (recreation R1): the loan beside it, push in on the real sentence, the sum
    F (2,1)  lines 43-45  34 cents against 18 cents of every dollar; NOT JUST AN AIRLINE. A MILES BUSINESS.; route out, down
Every number comes from ctx.F (facts.py). Nothing here may be added after E(45) + 0.4.
"""
import kit
from kit import Bars, Coins, Flow, Node, Num, SplitBar, Tag, Txt
from engine import PaperDoc, PenMark, Print

from items import Arrow, Block, Panel


def build(film, doc, ctx):
    L, E, W, S, F = ctx.L, ctx.E, ctx.W, ctx.S, ctx.F
    add, cam, frame, head, note = ctx.add, ctx.cam, ctx.frame, ctx.head, ctx.note
    GOLD, RED = ctx.GOLD, ctx.RED
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    bn = lambda v, d=1: f"${v / 1e9:,.{d}f}B"                                   # noqa: E731

    # ================================================================ A  the deal: lines 30-31
    ax, ay = ctx.st(3, 0, 0)
    ny, nw, nh = ay + 100, 940, 600
    head("HOW THE MILES DEAL WORKS", ax - 1360 - nw / 2, ay - 610, L(30) - 0.7, align="left")
    airline = add(Node(ax - 1360, ny, nw, nh, L(30) - 0.7, title="AIRLINE", kind="tint", rgb=GOLD))
    bank = add(Node(ax, ny, nw, nh, L(30) - 0.5, title="BANK", rgb=S.mute))
    you = add(Node(ax + 1360, ny, nw, nh, W(30, "you") - 0.3, title="YOU", rgb=S.mute))
    t_cash = W(30, "banks") + 0.1
    add(Flow.link(airline, bank, W(30, "miles") - 0.15, fa=0.24, fb=0.24, width=24, rgb=S.ink, dur=0.5, label="MILES", label_size=125))
    add(Flow.link(bank, airline, t_cash, fa=0.74, fb=0.74, width=110, rgb=GOLD, coin_rgb=kit.NAVY, dur=0.6, label="CASH", label_size=140,
                  label_side=-1))
    add(Coins(airline.x, ny - nh / 2 - 160, 4, t_cash + 0.45, r=92))
    add(Flow.link(bank, you, W(30, "hand") - 0.1, fa=0.24, fb=0.24, width=24, rgb=S.ink, dur=0.5, label="MILES", label_size=125))
    add(Print("P05", ax + 680, ay - 450, 660, rot=1.5, t_in=W(30, "credit") - 0.1, pin=False, border=0.02))
    # line 31: the seat comes back, later (thin, dashed)
    yb = ny + nh / 2
    add(Flow([(you.x, yb + 40), (you.x, yb + 300), (airline.x, yb + 300), (airline.x, yb + 40)], W(31, "redeem") - 0.1, dur=0.9, width=16,
             rgb=S.mute, dash=(60, 42), tokens=False, corner=180, label="SEAT, LATER", label_size=135, label_rgb=S.ink))
    frame(L(30) + 0.45, ax - 60, ay, SW, SH, rot=0.3, light=(ax - 700, ny - 50), radius=2400)
    frame(W(30, "hand") + 0.4, ax + 30, ay, SW, SH, zoom=Z * 1.01, rot=0.1, light=(ax + 700, ny - 150), radius=2300)
    frame(E(30) - 0.05, ax + 40, ay, SW, SH, zoom=Z * 1.02, rot=0.0, light=(ax + 700, ny - 150), radius=2300)
    frame(W(31, "seat") + 0.1, ax + 10, ay + 20, SW, SH, zoom=Z * 1.02, rot=-0.2, light=(ax, yb + 200), radius=2500)
    frame(E(31) - 0.2, ax, ay + 25, SW, SH, zoom=Z * 1.03, rot=-0.3, light=(ax, yb + 200), radius=2500)

    # ================================================================ B  American Airlines: lines 32-33
    bx, by = ctx.st(3, 0, 1)
    assert 55 < F.aal_ratio < 57
    base = by + 420
    photo = add(Print("P03", bx - 1060, by - 150, 1300, rot=-0.9, t_in=L(32) - 0.65, pin=False, border=0.02))
    ph = photo.size_from(doc.meta)[1]
    add(Tag("AMERICAN AIRLINES  ·  2025", bx - 1060, by - 150 + ph / 2 + 50, 125, W(32, "American") + 0.25, rot=-0.9, rgb=GOLD))
    bars = add(Bars(bx + 640, base, [
        dict(label="NET PROFIT", value=F.AAL_NET, t=W(32, "net") - 0.1, dur=0.4, rgb=S.ink),
        dict(label="CASH FROM PARTNERS", sub="CREDIT CARD & OTHERS", value=F.AAL_PARTNER_CASH, t=W(33, "paid") - 0.55, dur=1.8, rgb=GOLD,
             t_label=W(33, "credit") - 0.1),
    ], height=1150, bar_w=480, pitch=1000, t_in=L(32) - 0.65, fmt=lambda v: "", label_size=150, sub_size=110))
    x1, x2, top2 = bars.bar_x(0), bars.bar_x(1), bars.bar_top(1)
    add(Num(x1, base - 80, 270, F.AAL_NET / 1e6, W(32, "one"), dur=0.01, prefix="$", suffix="M", hit=0.25, spin_from=W(32, "net")))
    t62, t56 = W(33, "six"), W(33, "fifty-six")
    add(Num(x2, top2 - 60, 320, F.AAL_PARTNER_CASH, t62 + 0.1, dur=0.01, rgb=GOLD, hit=0.4, fmt=lambda v: bn(F.AAL_PARTNER_CASH)))
    add(Num(x1 + 110, by - 330, 520, round(F.aal_ratio), t56, dur=0.01, rgb=GOLD, hit=0.35, fmt=lambda v: f"≈ {round(F.aal_ratio)}×"))
    add(Txt(f"{bn(F.AAL_PARTNER_CASH)} ÷ ${F.AAL_NET / 1e6:.0f}M", x1 + 110, by - 160, 130, t56 + 0.3, rgb=S.mute, track=0.06))
    note("PARTNER CASH IS REVENUE, NOT PROFIT", bx - 1060, by + 655, W(33, "cash") - 0.1, size=105, max_w=1500)
    note("AMERICAN AIRLINES 2025 FORM 10-K", bx - 1060, by + 790, W(33, "cash") + 0.1, size=105, max_w=1500)
    frame(L(32) + 0.45, bx - 100, by, SW, SH, rot=-0.3, light=(bx - 1060, by - 150), radius=2300)
    frame(W(32, "net") + 0.5, bx + 40, by + 60, SW, SH, zoom=Z * 1.05, rot=0.1, light=(x1, base - 150), radius=1700, strength=0.5)
    frame(E(32) - 0.1, bx + 50, by + 70, SW, SH, zoom=Z * 1.07, rot=0.2, light=(x1, base - 150), radius=1700, strength=0.5)
    # line 33: the tower. The camera rides it up, then pulls back to hold both bars
    frame(L(33) + 0.5, bx + 60, by + 70, SW, SH, zoom=Z * 1.08, rot=0.2, light=(x2 - 300, base - 250), radius=1900, strength=0.5)   # hold, then ride
    cam(t62 + 0.45, x2 + 60, top2 - 40, 1.3, -0.3, radius=1300, strength=0.5, light=(x2, top2 - 60), at=0.36)
    cam(W(33, "cash") + 0.2, x2 + 70, top2 - 30, 1.33, -0.2, radius=1300, strength=0.5, light=(x2, top2 - 60), at=0.36)
    zb = ctx.fit(3500, 1840)
    frame(t56 + 0.35, bx, by - 120, 3500, 1840, rot=0.2, light=(x1 + 150, by - 350), radius=2500, strength=0.35)
    frame(E(33) - 0.3, bx + 30, by - 120, 3500, 1840, zoom=zb * 1.03, rot=0.3, light=(x1 + 150, by - 350), radius=2500, strength=0.35)

    # ================================================================ C  Delta and American Express: lines 34-36
    cx, cy = ctx.st(3, 1, 1)
    assert F.DAL_AMEX > F.DAL_PRETAX and abs(F.amex_share - 1 / 8) < 0.01
    pc = add(Print("P04", cx - 1150, cy - 300, 1120, rot=0.8, t_in=L(34) - 0.65, pin=False, border=0.02))
    pch = pc.size_from(doc.meta)[1]
    add(Tag("DELTA  ·  2025", cx - 1150, cy - 300 + pch / 2 + 50, 125, W(34, "Delta") + 0.2, rot=0.8, rgb=GOLD))
    kx, kw = cx - 400, 2150.0                                                 # numbers column; kw = the $8.2B underline
    t82, t62d = W(34, "eight"), W(35, "six")
    add(Txt("AMERICAN EXPRESS PAID DELTA", kx, cy - 610, 135, W(34, "American") - 0.1, rgb=S.mute, align="left", track=0.06))
    add(Num(kx, cy - 140, 600, F.DAL_AMEX, t82, dur=0.01, rgb=GOLD, align="left", hit=0.6, spin_from=L(34) - 0.5,
            fmt=lambda v: bn(F.DAL_AMEX)))                                   # "$?.?B" (the hook's tease) until the word
    film.cue("boom", t82, 0.55)                                              # the film's one boom
    film.shake(t82 + 0.03, 14, 0.4)
    add(Block(kx, cy - 95, kx + kw, cy - 45, t82 + 0.1, dur=0.6, rgb=GOLD, radius=12))
    add(Txt("DELTA'S WHOLE PRE-TAX PROFIT", kx + 800, cy + 265, 130, W(35, "entire") - 0.1, rgb=S.mute, align="left", track=0.05, max_w=1320))
    add(Num(kx, cy + 265, 350, F.DAL_PRETAX, t62d, dur=0.01, align="left", hit=0.3, spin_from=W(35, "entire") - 0.1,
            fmt=lambda v: bn(F.DAL_PRETAX)))
    add(Block(kx, cy + 305, kx + kw * F.DAL_PRETAX / F.DAL_AMEX, cy + 355, t62d + 0.1, dur=0.5, rgb=S.mute, radius=12))
    # line 36: one dollar in eight
    t18 = W(36, "one")
    sb = add(SplitBar(cx, cy + 540, 3500, 140, F.amex_share, L(36) - 0.15, t18 - 0.1, L(36) + 0.05, part_rgb=GOLD, rest_rgb=S.mute,
                      rest_dur=0.6, lift=55))
    add(Txt("≈ 1 IN 8 DOLLARS OF DELTA'S REVENUE", cx - 1750, cy + 765, 150, t18 + 0.15, rgb=GOLD, align="left", track=0.05))
    add(Txt("DELTA'S TOTAL REVENUE, 2025", cx + 1750, cy + 760, 105, L(36) + 0.3, rgb=S.mute, align="right", track=0.06))
    add(PenMark("ellipse", sb.part_x(), cy + 515, 560, 330, t_in=W(36, "eight") + 0.1, dur=0.4, width=13, seed=9, rot=-3, rgb=RED))
    frame(L(34) + 0.45, cx - 60, cy - 10, SW, SH, rot=0.3, light=(cx - 700, cy - 300), radius=2600)
    frame(t82 + 0.3, cx + 40, cy - 30, SW, SH, zoom=Z * 1.07, rot=-0.1, light=(kx + 650, cy - 330), radius=1900, strength=0.5)
    frame(E(34) - 0.05, cx + 60, cy - 30, SW, SH, zoom=Z * 1.09, rot=-0.2, light=(kx + 650, cy - 330), radius=1900, strength=0.5)
    frame(t62d + 0.35, cx + 40, cy + 10, SW, SH, zoom=Z * 1.04, rot=0.1, light=(kx + 600, cy + 150), radius=2000, strength=0.45)
    frame(E(35) - 0.05, cx + 30, cy + 20, SW, SH, zoom=Z * 1.05, rot=0.2, light=(kx + 600, cy + 150), radius=2000, strength=0.45)
    frame(t18 + 0.35, cx - 70, cy + 90, SW, SH, zoom=Z * 1.02, rot=-0.1, light=(cx - 900, cy + 560), radius=2100, strength=0.45)
    frame(E(36) - 0.3, cx - 90, cy + 95, SW, SH, zoom=Z * 1.03, rot=-0.2, light=(cx - 900, cy + 560), radius=2100, strength=0.45)

    # ================================================================ D  why it works: lines 37-38
    dx, dy = ctx.st(3, 1, 0)
    head("WHY THE DEAL WORKS FOR THE AIRLINE", dx, dy - 690, L(37) - 0.7)
    pw, ph_, pcy = 1090, 1120, dy + 70
    iy = pcy - 180                                                           # the pictogram line
    cards = [(dx - 1200, L(37) - 0.6, ("CASH TODAY,", "SEAT LATER"), (W(37, "cash") - 0.1, W(37, "seat") - 0.05)),
             (dx, L(37) + 0.55, ("THE AIRLINE", "SETS THE PRICE"), (W(38, "airline") + 0.1, W(38, "how"))),
             (dx + 1200, L(37) + 0.75, ("SOME MILES", "NEVER GET USED"), (W(38, "some") + 0.1, W(38, "never")))]
    for k, (px, t, (l1, l2), (ta, tb)) in enumerate(cards):
        add(Panel(px, pcy, pw, ph_, t, rgb=GOLD if k == 0 else S.rail, stroke=14))
        add(Txt(str(k + 1), px - pw / 2 + 90, pcy - ph_ / 2 + 215, 190, t + 0.1, rgb=GOLD, align="left"))
        add(Txt(l1, px, pcy + 250, 150, ta, max_w=pw - 130))
        add(Txt(l2, px, pcy + 430, 150, tb, max_w=pw - 130, rgb=GOLD if k == 0 else S.ink))
    c1, c2, c3 = cards[0][0], cards[1][0], cards[2][0]
    # 1: coins now, an empty (dashed) seat later
    t_seat = W(37, "seat") - 0.05
    add(Coins(c1 - 240, iy, 2, W(37, "cash") - 0.1, r=88, gap=200))
    add(Arrow((c1 - 30, iy), (c1 + 150, iy), t_seat - 0.15, dur=0.35, width=14, head=62, rgb=S.mute))
    add(Panel(c1 + 300, iy, 190, 190, t_seat, rgb=S.ink, dash=(34, 24), fill=False, stroke=12, radius=34, sfx=False))
    # 2: one seat = ? miles (the airline fills in the number)
    add(Panel(c2 - 330, iy, 190, 190, W(38, "airline") + 0.1, rgb=S.ink, stroke=12, radius=34, sfx=False))
    add(Num(c2 - 185, iy + 62, 175, 0, 1e9, dur=0.01, align="left", spin_from=W(38, "how"), fmt=lambda v: "= ??? MILES", spin_rgb=S.ink))
    # 3: five miles coins, two of them never spent
    t_nv = W(38, "never")
    add(Coins(c3 - 175, iy, 3, W(38, "some") + 0.1, r=78, gap=175, symbol="M"))
    add(Coins(c3 + 262, iy, 2, W(38, "some") + 0.3, r=78, gap=175, symbol="M", rgb=kit.shade_of(S.mute, 0.75), ink=kit.NAVY, sfx=False))
    add(PenMark("strike", c3 + 262, iy, 430, 60, t_in=t_nv, dur=0.3, width=16, seed=4, rgb=RED))
    frame(L(37) + 0.45, dx - 60, dy, SW, SH, rot=-0.3, light=(c1, pcy - 50), radius=2300)
    frame(W(37, "seat") + 0.35, dx - 90, dy + 10, SW, SH, zoom=Z * 1.04, rot=-0.1, light=(c1, pcy), radius=1700, strength=0.5)
    frame(W(38, "airline") + 0.5, dx, dy + 10, SW, SH, zoom=Z * 1.05, rot=0.1, light=(c2, pcy), radius=1700, strength=0.5)
    frame(W(38, "seat") + 0.4, dx + 10, dy + 10, SW, SH, zoom=Z * 1.06, rot=0.2, light=(c2, pcy), radius=1700, strength=0.5)
    frame(W(38, "some") + 0.45, dx + 90, dy + 10, SW, SH, zoom=Z * 1.06, rot=0.3, light=(c3, pcy), radius=1700, strength=0.5)
    frame(E(38) - 0.2, dx + 110, dy + 10, SW, SH, zoom=Z * 1.07, rot=0.4, light=(c3, pcy), radius=1700, strength=0.5)

    # ================================================================ E  United's filing: lines 39-42
    ex, ey = ctx.st(3, 2, 0)
    assert F.MP_NOTES + F.MP_LOAN == 6.8e9
    rot = -1.1
    page = add(PaperDoc(ex - 1150, ey + 10, 1320, 1500, rot=rot, t_in=L(39) - 0.5, rows=15, sentence_row=5, sentence_size=64, pin=False,
                        header=(("UNITED AIRLINES HOLDINGS, INC.", 54, "serif"), ("FORM 8-K", 96, "serif"), ("JUNE 15, 2020", 50, "mono")),
                        sentence=F.U1_SENTENCE, seed=12))
    rx = ex - 90                                                             # the right-hand column
    head("UNITED AIRLINES  ·  2020", rx, ey - 650, L(39) + 0.15, align="left")
    note("8-K PAGE TYPESET FOR THIS FILM  ·  THE SENTENCE IS VERBATIM", rx, ey + 760, L(39) + 0.5, align="left", max_w=1850)
    t68 = W(40, "six")
    add(Num(rx, ey - 180, 560, F.MP_NOTES + F.MP_LOAN, t68, dur=0.01, align="left", hit=0.4, spin_from=L(39) + 0.6,          # "$?.?B" from "how valuable is this?"
            fmt=lambda v: bn(F.MP_NOTES + F.MP_LOAN)))
    add(Txt("BORROWED AGAINST MILEAGEPLUS, JULY 2020", rx + 10, ey - 15, 125, W(40, "backed") - 0.1, align="left", track=0.05, max_w=1850))
    add(Txt(f"{bn(F.MP_NOTES)} NOTES  +  {bn(F.MP_LOAN)} LOAN", rx + 10, ey + 140, 120, W(40, "loyalty"), rgb=S.mute, align="left", track=0.06))
    frame(L(39) + 0.45, ex - 60, ey, SW, SH, rot=0.3, light=(ex - 1150, ey - 100), radius=2400)
    frame(W(39, "United") + 0.4, ex - 50, ey, SW, SH, zoom=Z * 1.03, rot=0.1, light=(ex - 600, ey - 200), radius=2500)
    frame(t68 + 0.35, ex - 30, ey - 10, SW, SH, zoom=Z * 1.03, rot=-0.1, light=(rx + 800, ey - 250), radius=2000, strength=0.5)
    frame(E(40) - 0.2, ex - 20, ey - 10, SW, SH, zoom=Z * 1.04, rot=-0.2, light=(rx + 800, ey - 150), radius=2000, strength=0.5)
    # line 41: push in on the page; the highlighter swipes the real sentence
    spans = page.phrase_spans(res, "a MileagePlus valuation of approximately $21.9 billion")
    t_hi = W(41, "valued") - 0.1
    for k, ((hx, hy), hw) in enumerate(spans):
        add(PenMark("highlight", hx, hy - 20, hw + 36, 0, t_in=t_hi + 0.55 * k, dur=0.5, width=84, rot=rot, seed=3 + k))
    (qx, qy), qw = page.phrase_spans(res, "$21.9 billion")[-1]
    add(PenMark("underline", qx, qy + 34, qw + 30, 14, t_in=W(41, "twenty-one") + 0.2, dur=0.4, width=9, seed=6, rot=rot, rgb=RED))
    sx = sum(p[0][0] for p in spans) / len(spans)
    sy = sum(p[0][1] for p in spans) / len(spans)
    cam(W(41, "filing") + 0.35, page.x - 120, sy - 10, 1.68, rot * 0.6, radius=1000, strength=0.5, light=(sx, sy))     # the right column stays out of frame
    cam(W(41, "twenty-one") + 0.5, page.x - 50, sy + 10, 1.82, rot * 0.8, radius=900, strength=0.55, light=(qx - 100, qy))
    cam(E(41) - 0.2, page.x - 40, sy + 10, 1.86, rot * 0.8, radius=900, strength=0.55, light=(qx - 100, qy))
    # line 42: the sum beside the page
    assert abs(F.MP_EBITDA_2019 * F.MP_MULT - F.MP_VALUE) / F.MP_VALUE < 0.02
    ys = ey + 520
    t12, t18b = W(42, "twelve"), W(42, "one")
    parts = [bn(F.MP_EBITDA_2019), f"× {F.MP_MULT}", "≈", bn(F.MP_VALUE)]
    sz = min(280, kit.fit(res, "  ".join(parts), 1820, "cond", 0.04))             # the whole sum fits the column
    xs, x = [], rx
    for txt in parts:
        xs.append(x); x += kit.text_width(res, txt, sz, "cond", 0.04) + sz * 0.3
    add(Num(xs[0], ys, sz, F.MP_EBITDA_2019, t18b, dur=0.01, align="left", hit=0.3, spin_from=L(42) + 0.1, fmt=lambda v: parts[0]))
    add(Txt("2019 EBITDA", xs[0] + 10, ys + 135, 110, t18b + 0.25, rgb=S.mute, align="left", track=0.06))
    add(Txt(parts[1], xs[1], ys, sz, t12, align="left"))
    add(Txt(parts[2], xs[2], ys, sz, L(42) + 0.1, rgb=S.mute, align="left"))
    add(Num(xs[3], ys, sz, F.MP_VALUE, L(42) + 0.1, dur=0.01, align="left", rgb=GOLD, fmt=lambda v: parts[3]))
    frame(L(42) + 0.6, ex - 30, ey + 20, SW, SH, zoom=Z * 1.02, rot=0.2, light=(rx + 1000, ys - 150), radius=2200, strength=0.45)
    frame(t12 + 0.4, ex - 20, ey + 30, SW, SH, zoom=Z * 1.03, rot=0.1, light=(rx + 900, ys - 100), radius=1900, strength=0.5)
    frame(t18b + 0.4, ex - 30, ey + 40, SW, SH, zoom=Z * 1.04, rot=-0.1, light=(rx + 500, ys - 80), radius=1900, strength=0.5)
    frame(E(42) - 0.3, ex - 40, ey + 40, SW, SH, zoom=Z * 1.05, rot=-0.2, light=(rx + 500, ys - 80), radius=1900, strength=0.5)

    # ================================================================ F  34 cents against 18: lines 43-45
    fx, fy = ctx.st(3, 2, 1)
    assert round(F.MP_MARGIN_2019 * 100) == 34 and round(F.EBITDAR_MARGIN_2019 * 100) == 18
    x0, tw, th = fx - 1700, 2500.0, 215                                       # each track is one dollar of revenue
    head("CASH EARNINGS PER $1 OF REVENUE, 2019", x0, fy - 600, L(43) - 0.7, align="left")
    rows = [("MILEAGEPLUS", F.MP_MARGIN_2019, GOLD, GOLD, L(43) - 0.6, W(43, "thirty-four"), fy - 290),
            ("AIRLINE INDUSTRY", F.EBITDAR_MARGIN_2019, S.ink, S.ink, W(43, "whole") - 0.15, W(43, "eighteen"), fy + 135)]
    for label, frac, rgb, nrgb, t0, t, y in rows:
        add(Txt(label, x0, y - th / 2 - 45, 130, t0, align="left", track=0.05))
        add(SplitBar(x0 + tw / 2, y, tw, th, frac, t0, t - 0.25, None, part_rgb=rgb, part_dur=0.9, lift=0, outline=True))
        add(Txt("$1", x0 + tw - 40, y + 50, 135, t0 + 0.15, rgb=S.mute, align="right"))
        add(Num(x0 + tw + 150, y + 115, 400, round(frac * 100), t, dur=0.01, suffix="¢", rgb=nrgb, align="left", hit=0.3, spin_from=t0 + 0.1))
    note("MILEAGEPLUS EBITDA MARGIN VS INDUSTRY EBITDAR MARGIN, 2019  ·  UNITED 8-K EXHIBIT, JUNE 2020; IATA", x0, fy + 365, W(43, "cash"),
         align="left", max_w=3400)
    frame(L(43) + 0.45, fx - 40, fy - 30, SW, SH, rot=0.3, light=(fx - 300, fy - 330), radius=2500)
    frame(W(43, "thirty-four") + 0.4, fx + 60, fy - 30, SW, SH, zoom=Z * 1.04, rot=0.1, light=(fx + 500, fy - 330), radius=2000, strength=0.45)
    frame(W(43, "whole") - 0.1, fx + 70, fy - 20, SW, SH, zoom=Z * 1.05, rot=0.0, light=(fx + 400, fy - 250), radius=2100, strength=0.45)
    frame(W(43, "eighteen") + 0.35, fx + 60, fy, SW, SH, zoom=Z * 1.06, rot=-0.2, light=(fx + 500, fy + 110), radius=2000, strength=0.45)
    # line 44: the line of the chapter
    t_a, t_b = W(44, "not") - 0.1, W(44, "miles")
    one = add(Txt("NOT JUST AN AIRLINE.", x0, fy + 670, 235, t_a, align="left"))
    add(Txt("A MILES BUSINESS.", x0 + one.width(res) + 90, fy + 670, 235, t_b, rgb=GOLD, align="left"))
    film.cue("impact", t_b, 0.35)
    frame(L(44) + 0.5, fx + 20, fy + 20, SW, SH, zoom=Z * 1.02, rot=0.1, light=(fx, fy + 300), radius=2600)
    frame(t_a + 0.4, fx - 30, fy + 40, SW, SH, zoom=Z * 1.04, rot=0.2, light=(fx - 700, fy + 580), radius=2200, strength=0.45)
    frame(t_b + 0.4, fx + 30, fy + 50, SW, SH, zoom=Z * 1.07, rot=0.3, light=(fx + 500, fy + 580), radius=2200, strength=0.45)
    frame(E(44) + 0.2, fx + 40, fy + 50, SW, SH, zoom=Z * 1.08, rot=0.3, light=(fx + 500, fy + 580), radius=2200, strength=0.45)
    # line 45: the route runs on, down to gate 4
    ctx.route_out(3, (fx + 1800, fy + 330), L(45) + 0.1, bend=-0.1)
    frame(W(45, "hidden") + 0.2, fx + 130, fy + 70, SW, SH, zoom=Z * 1.04, rot=0.1, light=(fx + 1300, fy + 500), radius=2600)
    frame(E(45) + 0.3, fx + 220, fy + 130, SW, SH, zoom=Z * 1.01, rot=-0.3, light=(fx + 1600, fy + 700), radius=2800)
