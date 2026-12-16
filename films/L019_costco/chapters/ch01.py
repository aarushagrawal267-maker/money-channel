"""Chapter 1  THE TWO-CENT STORE  (lines 1-17, 0:00-1:12).  Aisle 1, the left-hand aisle; the cart travels DOWN it.

Stations (ctx.st(1, k), k in visiting order, top to bottom):
    A k=0  lines 1-3    the hook (frame 0): storefront photo, the question, ABOUT 2¢; then, under it, everything Costco
                        sold as 30 cartons (one = $10 billion) and the year's net profit as less than one carton
    B k=1  lines 4-5    the membership card drops into an empty outline; a half ring: 51 % of operating profit
    C k=2  lines 6-7    COMING UP: the aisle (how it works), the hot dog (why still $1.50?), the card (worth it?)
    D k=3  lines 8-12   the receipt prints (revenue, products, running costs, operating profit) beside one tall column
                        on the same scale; push in on the sliver left at the top: 3.9¢ of every $1
    E k=4  lines 13-14  the revenue bar with the fees as a red sliver (1.9 %); its end opens like a lens into the
                        operating profit: half of it is red
    F k=5  lines 15-17  a thought experiment on two pallets (one carton = $1 billion): the fee pallet is lifted away;
                        then the same floor shows what Costco really sells: the cart struck out, the card
Every number comes from ctx.F (facts.py). Nothing here may be added after E(17) + 0.4; scene.py adds the U-turn.
"""
import kit
from kit import Donut, Num, Tag, Txt, hook
from engine import PenMark, Print

from items import PAPER_INK, Arrow, Block, Boxes, Cart, MemberCard, Panel, PriceTag, Receipt, Rule


def build(film, doc, ctx):
    L, E, W, S, F = ctx.L, ctx.E, ctx.W, ctx.S, ctx.F
    add, cam, frame, head, note = ctx.add, ctx.cam, ctx.frame, ctx.head, ctx.note
    RED, WHITE = ctx.RED, ctx.WHITE
    SW, SH = ctx.SW, ctx.SH
    GREY = S.mute
    bn = lambda v: f"${v / 1e9:.1f}B"                                           # noqa: E731

    # ================================================================ A  the hook (frame 0), lines 1-3
    ax, ay = ctx.st(1, 0)
    assert round(F.merch_margin * 100) == 2
    hk = hook(film, doc, "HOW DOES COSTCO|REALLY MAKE MONEY?", x=ax, y=ay - 800, w=3500, photo="P01", fmt="long", accent=RED,
              kicker="ITS PROFIT ON EVERY $1 OF PRODUCTS SOLD", payoff=dict(value=2, prefix="ABOUT ", suffix="¢"),
              source="OPERATING PROFIT, FEES EXCLUDED  ·  FISCAL 2026")
    num = hk.payoff
    frame(0.0, ax, hk.cy, 3500, hk.h, rot=-0.4, strength=0.3, radius=3200)
    film.cue("impact", 0.42, 0.4)
    res = doc.res()
    tw = lambda s_, size, track=0.03: kit.text_width(res, s_, size, "cond", track)     # noqa: E731
    w_all, w_2c = tw("ABOUT 2¢", num.size), tw("2¢", num.size)
    add(PenMark("ellipse", num.x + w_all / 2 - w_2c / 2, num.y - num.size * 0.36, w_2c * 1.45, num.size * 1.12, t_in=W(1, "cents") + 0.3, dur=0.5,
                width=15, seed=7, rot=-2, rgb=WHITE))
    cam(W(1, "Costco") + 0.3, ax + 60, hk.cy + 20, 0.99, 0.3, radius=2700, strength=0.4, at=0.37, light=(ax - 300, hk.cy))
    cam(E(1) + 0.1, ax + 90, hk.cy + 20, 1.02, 0.5, radius=2700, strength=0.4, at=0.37, light=(num.x - 200, hk.cy))
    # line 2: everything it sold, as cartons on one scale; line 3: the year's net profit on the same scale
    unit = 10e9
    bw, bh, gp, cols = 190, 150, 20, 15
    yn = hk.bottom + 640                                                       # baseline of the two numbers
    yb = yn + 470                                                       # the floor the cartons stand on
    x0 = ax - 1750
    row_w = cols * bw + (cols - 1) * gp
    t_sold = W(2, "three hundred")
    t_go = E(3) - 0.25                                                         # this block fades as the camera leaves (it would show in B's frame)
    add(Boxes(x0 + row_w / 2, yb, F.NET_SALES / unit, cols=cols, box_w=bw, box_h=bh, gap=gp, t_in=L(2) + 0.15, dur=t_sold - L(2) + 0.5,
              rgb=WHITE, pallet=False, t_out=t_go))
    add(Rule((x0 - 20, yb + 6), (ax + 1750, yb + 6), L(2), dur=0.6, width=10, rgb=GREY, t_out=t_go))
    add(Num(x0, yn, 300, round(F.NET_SALES / 1e9), t_sold, dur=0.01, prefix="$", suffix="B", align="left", hit=0.3, t_out=t_go))
    add(Txt("OF PRODUCTS SOLD", x0 + tw("$297B", 300) + 70, yn, 130, t_sold + 0.25, rgb=GREY, align="left", track=0.06, t_out=t_go))
    note(f"ONE BOX = $10 BILLION  ·  {F.FY}  ·  {F.SRC_R}", x0, yb + 150, t_sold + 0.5, align="left", t_out=t_go)
    t_net = W(3, "nine")
    px = ax + 1750 - bw / 2
    add(Boxes(px, yb, F.NET_INC / unit, cols=1, box_w=bw, box_h=bh, gap=gp, t_in=t_net - 0.15, dur=0.2, rgb=WHITE, pallet=False, t_out=t_go))
    add(Num(ax + 1750, yn, 300, F.NET_INC / 1e9, t_net, dur=0.01, decimals=1, prefix="$", suffix="B", align="right", hit=0.3, t_out=t_go))
    add(Txt("NET PROFIT", ax + 1750 - tw("$9.2B", 300) - 70, yn, 130, t_net + 0.25, rgb=GREY, align="right", track=0.06, t_out=t_go))
    add(PenMark("ellipse", px, yb - bh / 2 - gp, 380, 330, t_in=W(3, "profit") - 0.1, dur=0.45, width=13, seed=3, rot=4, rgb=RED, t_out=t_go))
    ym = hk.bottom + 930                                                       # the frame top sits just under the hook
    cam(L(2) + 0.6, ax, ym, 0.98, 0.3, radius=2900, light=(ax - 600, ym))
    cam(t_sold + 0.6, ax - 60, ym, 1.0, 0.1, radius=2900, light=(ax - 300, ym))
    cam(t_net + 0.35, ax + 120, ym, 1.02, -0.2, radius=2600, light=(ax + 900, ym))
    cam(E(3) - 0.3, ax + 150, ym, 1.04, -0.3, radius=2600, light=(ax + 900, ym))

    # ================================================================ B  the card: lines 4-5
    bx, by = ctx.st(1, 1)
    cx_, cw = bx - 820, 1640
    ch_ = cw / 1.586
    t_card = W(5, "membership")
    head(f"WHERE COSTCO'S OPERATING PROFIT COMES FROM  ·  {F.FY}", bx, by - 690, L(4) - 0.1, max_w=3300)
    add(Panel(cx_, by + 30, cw, ch_, L(4) - 0.6, rgb=GREY, dash=(46, 34), fill=False, stroke=10, t_out=t_card - 0.1, sfx=False))
    add(Txt("?", cx_, by + 250, 640, L(4) - 0.6, rgb=GREY, t_out=t_card - 0.25))
    card = add(MemberCard(cx_, by + 30, cw, t_card, rot=-2.0))
    note("ILLUSTRATION OF A CARD", cx_, by + 30 + ch_ / 2 + 150, t_card + 0.4)
    rx, ry, rr = bx + 1060, by - 150, 430
    t_half = W(5, "half")
    assert round(F.fee_share_op * 100) == 51
    add(Donut(rx, ry, rr, F.fee_share_op, L(4) - 0.6, t_half - 0.25, dur=0.8, rgb=RED))
    add(Num(rx + 10, ry + 95, 300, F.fee_share_op * 100, t_half + 0.3, dur=0.01, suffix="%", hit=0.3, spin_from=L(4) - 0.6))
    add(Txt("OF OPERATING PROFIT", rx, ry + rr + 250, 135, W(5, "operating"), track=0.06))
    add(Txt("MEMBERSHIP FEES", rx, ry + rr + 400, 120, t_card + 0.2, rgb=RED, track=0.06))
    add(Arrow((cx_ + cw / 2 + 60, by + 30), (rx - rr - 190, by + 30), W(5, "comes") - 0.1, dur=0.45, width=18, head=90, rgb=RED))
    frame(L(4) + 0.55, bx, by, SW, SH, rot=0.2)
    frame(t_half + 0.2, bx + 60, by, SW, SH, zoom=ctx.fit(SW, SH) * 1.03, rot=0.3, light=(rx, ry), radius=2300)
    frame(t_card + 0.45, bx - 60, by, SW, SH, zoom=ctx.fit(SW, SH) * 1.06, rot=-0.2, light=(cx_, by), radius=2300)
    frame(E(5) - 0.05, bx - 80, by + 10, SW, SH, zoom=ctx.fit(SW, SH) * 1.08, rot=-0.3, light=(cx_, by), radius=2300)

    # ================================================================ C  coming up: lines 6-7
    cx, cy = ctx.st(1, 2)
    add(Tag("COMING UP", cx - 1750, cy - 780, 110, L(6) - 0.5, rgb=RED, align="left", sfx=False))
    t1_, t2_, t3_ = W(6, "works") - 0.25, W(6, "hot") - 0.15, W(7, "card") - 0.2
    pw = 1080
    p1 = add(Print("P02", cx - 1200, cy + 40, pw, rot=-1.4, t_in=t1_, pin=False, border=0.02))
    add(Tag("THE BUSINESS MODEL", cx - 1200, cy + 40 + p1.size_from(doc.meta)[1] / 2 + 80, 112, t1_ + 0.25, rot=-1.4, rgb=WHITE))
    p2 = add(Print("P04", cx, cy + 20, pw, rot=1.0, t_in=t2_, pin=False, border=0.02))
    add(PriceTag(cx + 330, cy - 300, 540, 400, W(6, "dollar") - 0.1, big="$1.50", rot=5))
    add(Tag("WHY STILL $1.50?", cx, cy + 20 + p2.size_from(doc.meta)[1] / 2 + 80, 112, W(6, "dollar") + 0.3, rot=1.0, rgb=WHITE))
    c3 = add(MemberCard(cx + 1200, cy + 30, 1020, t3_, rot=-1.2))
    add(Tag("WORTH IT FOR YOU?", cx + 1200, cy + 30 + c3.h / 2 + 100, 112, W(7, "worth") - 0.1, rot=-1.2, rgb=RED))
    note("PRICE SIGN AND CARD: ILLUSTRATIONS", cx + 1750, cy + 745, W(6, "dollar") + 0.4, align="right")
    frame(L(6) + 0.5, cx - 150, cy, SW, SH, rot=-0.2, light=(cx - 900, cy), radius=2400)
    frame(W(6, "dollar") + 0.3, cx, cy, SW, SH, zoom=ctx.fit(SW, SH) * 1.02, rot=0.1, light=(cx, cy), radius=2400)
    frame(t3_ + 0.5, cx + 40, cy, SW, SH, zoom=ctx.fit(SW, SH) * 1.04, rot=0.3, light=(cx + 1100, cy), radius=2400)
    frame(E(7) + 0.1, cx + 50, cy + 10, SW, SH, zoom=ctx.fit(SW, SH) * 1.06, rot=0.4, light=(cx + 1100, cy), radius=2400)

    # ================================================================ D  the receipt and the column: lines 8-12
    dx, dy = ctx.st(1, 3)
    t_rev, t_cost, t_run, t_op = W(8, "three hundred"), W(9, "paid"), W(10, "running"), W(11, "eleven")
    rcx, rw = dx - 880, 1560
    rc = add(Receipt(rcx, dy - 800, rw, L(8) - 0.7, header=(f"COSTCO  ·  {F.FY}", "ILLUSTRATION OF A RECEIPT"), size=112, rot=-0.8, rows=[
        dict(label="REVENUE", value=bn(F.REVENUE), t=t_rev),
        dict(label="PRODUCTS", value="−" + bn(F.MERCH_COSTS), t=t_cost),
        dict(label="RUNNING COSTS", value="−" + bn(F.SGA), t=t_run),
        dict(kind="rule", t=W(11, "left") - 0.15),
        dict(label="OPERATING PROFIT", value=bn(F.OP_INC), t=t_op, kind="total"),
    ]))
    assert (bn(F.REVENUE), bn(F.MERCH_COSTS), bn(F.SGA), bn(F.OP_INC)) == ("$303.2B", "$264.3B", "$27.2B", "$11.7B")
    note(f"52 WEEKS ENDED AUG 30, 2026  ·  {F.SRC_R}", rcx, dy + 745, L(8) + 0.4, max_w=1700)
    # the same sums as one tall column on one scale: what is left at the top is the operating profit
    kx0, kx1, ktop, kbot = dx + 560, dx + 990, dy - 600, dy + 700
    KH = kbot - ktop
    y_cost = kbot - KH * F.MERCH_COSTS / F.REVENUE
    y_run = y_cost - KH * F.SGA / F.REVENUE
    head("EVERY $1 THAT COMES IN", kx0 - 40, ktop - 120, L(8) - 0.3, align="left")
    add(Block(kx0, ktop, kx1, kbot, L(8) - 0.3, rgb=GREY, dash=(40, 30), width=9, radius=10))
    add(Block(kx0, ktop, kx1, kbot, t_rev - 0.2, dur=0.9, rgb=WHITE, grow="up", radius=10, alpha=0.16, glow=False))
    add(Block(kx0, y_cost, kx1, kbot, t_cost - 0.1, dur=1.3, rgb=(104, 104, 110), grow="up", radius=10, glow=False))
    add(Block(kx0, y_run, kx1, y_cost - 10, t_run - 0.1, dur=0.8, rgb=(150, 150, 156), grow="up", radius=6, glow=False))
    add(Block(kx0, ktop, kx1, y_run - 10, t_op - 0.2, dur=0.4, rgb=WHITE, grow="up", radius=6))
    lx = kx1 + 90
    add(Txt("PRODUCTS", lx, (y_cost + kbot) / 2 + 20, 150, t_cost + 0.5, align="left", rgb=GREY, t_out=L(12) - 0.2))
    add(Txt(f"{F.MERCH_COSTS / F.REVENUE * 100:.0f}¢", lx, (y_cost + kbot) / 2 + 210, 190, t_cost + 0.7, align="left", rgb=GREY, t_out=L(12) - 0.2))
    add(Txt("RUNNING COSTS", lx, y_run + 140, 120, t_run + 0.4, align="left", rgb=GREY, t_out=L(12) - 0.2))
    assert round(F.MERCH_COSTS / F.REVENUE * 100) == 87 and f"{F.op_margin * 100:.1f}" == "3.9"
    frame(L(8) + 0.45, dx - 100, dy, SW, SH, rot=-0.3, light=(rcx, dy - 300), radius=2500)
    frame(t_cost + 0.3, dx - 60, dy, SW, SH, zoom=ctx.fit(SW, SH) * 1.02, rot=-0.1, light=(rcx + 400, dy - 100), radius=2600)
    frame(t_run + 0.3, dx - 20, dy + 10, SW, SH, zoom=ctx.fit(SW, SH) * 1.035, rot=0.1, light=(rcx + 500, dy), radius=2600)
    frame(t_op + 0.3, dx + 20, dy + 10, SW, SH, zoom=ctx.fit(SW, SH) * 1.05, rot=0.2, light=(rcx + 300, rc.row_y(4)), radius=2300)
    add(PenMark("ellipse", rc.value_x - 195, rc.row_y(4) - 62, 520, 270, t_in=t_op + 0.3, dur=0.45, width=13, seed=4, rot=-1, rgb=RED))
    frame(E(11) - 0.1, dx + 40, dy + 10, SW, SH, zoom=ctx.fit(SW, SH) * 1.06, rot=0.2, light=(rcx + 300, rc.row_y(4)), radius=2300)
    # line 12: push in on what is left at the top of the column
    t4 = W(12, "four")
    add(Rule((kx1 + 40, (ktop + y_run) / 2 - 5), (kx1 + 200, (ktop + y_run) / 2 - 5), t4 - 0.3, dur=0.3, width=10, rgb=WHITE))
    add(Num(kx1 + 250, ktop + 270, 420, F.op_margin * 100, t4, dur=0.01, decimals=1, suffix="¢", align="left", hit=0.35))
    add(Txt("OPERATING PROFIT", kx1 + 250, ktop + 440, 125, t4 + 0.3, align="left", track=0.06))
    add(PenMark("ellipse", (kx0 + kx1) / 2, (ktop + y_run) / 2 - 5, 640, 230, t_in=t4 + 0.35, dur=0.45, width=12, seed=9, rot=2, rgb=RED))
    zc = 1.4                                                                    # the frame's left edge stays right of the receipt
    cam(L(12) + 0.55, rcx + rw / 2 + 60 + kit.FW / zc / 2, ktop + 330, zc, 0.3, radius=1900, strength=0.45, light=(kx1 + 100, ktop + 200))
    cam(E(12) - 0.3, rcx + rw / 2 + 90 + kit.FW / zc / 2, ktop + 330, zc * 1.03, 0.5, radius=1900, strength=0.45, light=(kx1 + 100, ktop + 200))

    # ================================================================ E  fees: a sliver of revenue, half the profit: lines 13-14
    ex, ey = ctx.st(1, 4)
    x0, x1 = ex - 1700, ex + 1700
    BW = x1 - x0
    fw = BW * F.fee_share_rev                                                   # the fees on the bar's scale
    ow = BW * F.op_margin                                                       # the operating profit on the bar's scale
    yt, yb2 = ey - 330, ey - 110
    t59, t2p = W(13, "five"), W(13, "two percent")
    head(f"COSTCO'S REVENUE  ·  {F.FY}", x0, ey - 690, L(13) - 0.6, align="left")
    add(Block(x0, yt, x1 - fw - 12, yb2, L(13) - 0.5, dur=1.0, rgb=(196, 194, 190), radius=14, glow=False))
    add(Txt(bn(F.REVENUE), x0 + 60, yb2 - 60, 150, L(13) - 0.1, rgb=PAPER_INK, align="left", shadow=False))
    add(Block(x1 - fw, yt - 70, x1, yb2, t59 - 0.15, dur=0.3, rgb=RED, grow="up", radius=6))
    add(Txt("MEMBERSHIP FEES", x1, yt - 345, 130, L(13) + 0.5, align="right", track=0.06))
    add(Num(x1, yt - 110, 250, F.FEES / 1e9, t59, dur=0.01, decimals=1, prefix="$", suffix="B", rgb=RED, align="right", hit=0.3))
    add(Num(x1 - tw("$5.9B", 250) - 110, yt - 110, 160, F.fee_share_rev * 100, t2p, dur=0.01, decimals=1, suffix="% OF REVENUE  =", align="right"))
    assert f"{F.fee_share_rev * 100:.1f}" == "1.9"
    frame(L(13) + 0.5, ex, ey, SW, SH, rot=0.2, light=(ex + 400, ey - 300), radius=2700)
    frame(t59 + 0.5, ex + 40, ey - 20, SW, SH, zoom=ctx.fit(SW, SH) * 1.07, rot=0.4, light=(x1 - 500, ey - 350), radius=1900, strength=0.45)
    frame(E(13) - 0.1, ex + 50, ey - 20, SW, SH, zoom=ctx.fit(SW, SH) * 1.09, rot=0.5, light=(x1 - 500, ey - 350), radius=1900, strength=0.45)
    # line 14, the twist: the end of the bar, enlarged: the operating profit; half of it is fees
    lx0, lx1, ly0, ly1 = ex - 450, x1, ey + 230, ey + 590
    LW = lx1 - lx0
    t_tw, t_half = W(14, "twist"), W(14, "half")
    add(Rule((x1 - ow, yb2 + 14), (lx0, ly0 - 14), t_tw - 0.1, dur=0.45, width=8, rgb=GREY, dash=(30, 22)))
    add(Rule((x1, yb2 + 14), (lx1, ly0 - 14), t_tw - 0.1, dur=0.45, width=8, rgb=GREY, dash=(30, 22)))
    add(Rule((x1 - ow, yt - 20), (x1 - ow, yb2 + 14), t_tw - 0.2, dur=0.25, width=8, rgb=GREY))
    split = lx1 - LW * F.fee_share_op
    add(Block(lx0, ly0, split - 14, ly1, t_tw + 0.25, dur=0.5, rgb=(196, 194, 190), radius=14, glow=False))
    add(Block(split, ly0, lx1, ly1, W(14, "fees") - 0.1, dur=0.5, rgb=RED, radius=14))
    add(Txt("FROM PRODUCTS", (lx0 + split) / 2, ly0 + 235, 135, t_tw + 0.6, rgb=PAPER_INK, shadow=False))
    add(Txt("MEMBERSHIP FEES", (split + lx1) / 2, ly0 + 150, 110, W(14, "fees") + 0.25, track=0.05))
    add(Num((split + lx1) / 2, ly1 - 40, 210, F.fee_share_op * 100, t_half, dur=0.01, suffix="%", hit=0.35, prefix="≈ "))
    add(Txt("OPERATING PROFIT", x0, ly0 + 110, 135, W(14, "operating") - 0.6, align="left", track=0.06))
    add(Num(x0, ly0 + 370, 260, F.OP_INC / 1e9, W(14, "operating") - 0.5, dur=0.01, decimals=1, prefix="$", suffix="B", align="left"))
    note(f"THE LAST {F.op_margin * 100:.1f}% OF THE BAR, ENLARGED  ·  {F.SRC_R}", ex, ey + 750, t_tw + 0.8, max_w=3300)
    frame(L(14) + 0.5, ex, ey + 30, SW, SH, rot=-0.2, light=(ex + 600, ey), radius=2700)
    frame(t_half + 0.3, ex + 50, ey + 40, SW, SH, zoom=ctx.fit(SW, SH) * 1.04, rot=0.1, light=(ex + 800, ey + 350), radius=2300, strength=0.45)
    frame(E(14) - 0.3, ex + 70, ey + 40, SW, SH, zoom=ctx.fit(SW, SH) * 1.06, rot=0.2, light=(ex + 800, ey + 350), radius=2300, strength=0.45)

    # ================================================================ F  the thought experiment, then what Costco sells: lines 15-17
    fx, fy = ctx.st(1, 5)
    t_swap = L(16) - 0.25                                                       # the pallets leave, the cart and the card arrive
    base = fy + 400
    xa, xb = fx - 1250, fx - 380
    t_stop, t_six = W(15, "stopped"), W(15, "six")
    hd = head(f"A THOUGHT EXPERIMENT  ·  ONE BOX = $1 BILLION OF OPERATING PROFIT  ·  {F.FY}", fx, fy - 700, L(15) - 0.6, max_w=3400)
    hd.t_out = t_swap
    pa = add(Boxes(xa, base, F.op_without_fees / 1e9, cols=2, box_w=300, box_h=220, gap=22, t_in=L(15) - 0.5, dur=0.5, rgb=WHITE, t_out=t_swap, sfx=False))
    pb = add(Boxes(xb, base, F.FEES / 1e9, cols=2, box_w=300, box_h=220, gap=22, t_in=L(15) - 0.4, dur=0.5, rgb=RED, t_lift=t_stop + 0.1, t_out=t_swap))
    for x, lab, val, rgb in ((xa, "FROM PRODUCTS", F.op_without_fees, WHITE), (xb, "FROM FEES", F.FEES, RED)):
        add(Txt(lab, x, pa.top_y - 90, 105, L(15) - 0.3, rgb=GREY, track=0.05, t_out=t_swap))
        add(Num(x, base + 290, 170, val / 1e9, L(15) - 0.2, dur=0.01, decimals=1, prefix="$", suffix="B", rgb=rgb, t_out=t_swap, sfx=False))
    add(PenMark("strike", xb, base + 235, 470, 60, t_in=t_stop + 0.5, dur=0.3, width=13, seed=6, rgb=WHITE, t_out=t_swap))
    nx = fx + 1000
    add(Txt("WITH FEES", nx, fy - 380, 125, L(15) - 0.2, rgb=GREY, track=0.07, t_out=t_swap))
    add(Num(nx, fy - 60, 380, F.OP_INC / 1e9, L(15) - 0.1, dur=0.01, decimals=1, prefix="$", suffix="B", t_out=t_swap, sfx=False))
    add(Txt("WITHOUT FEES", nx, fy + 200, 125, W(15, "fall") - 0.2, rgb=GREY, track=0.07, t_out=t_swap))
    add(Num(nx, fy + 560, 420, F.op_without_fees / 1e9, t_six, dur=0.01, decimals=1, prefix="$", suffix="B", hit=0.4, spin_from=W(15, "fall") - 0.2,
            t_out=t_swap))
    add(PenMark("strike", nx, fy - 190, 900, 80, t_in=W(15, "fall"), dur=0.3, width=16, seed=2, rgb=RED, t_out=t_swap))
    note("IF NOTHING ELSE CHANGED", nx, fy + 700, t_six + 0.3, t_out=t_swap)
    assert bn(F.op_without_fees) == "$5.8B"
    frame(L(15) + 0.5, fx, fy, SW, SH, rot=0.2, light=(fx - 800, fy), radius=2600)
    frame(t_stop + 0.5, fx - 40, fy, SW, SH, zoom=ctx.fit(SW, SH) * 1.03, rot=0.0, light=(xb, fy - 100), radius=2200, strength=0.45)
    frame(t_six + 0.3, fx + 40, fy + 10, SW, SH, zoom=ctx.fit(SW, SH) * 1.05, rot=-0.2, light=(nx, fy + 250), radius=2200, strength=0.45)
    frame(E(15) - 0.15, fx + 60, fy + 10, SW, SH, zoom=ctx.fit(SW, SH) * 1.06, rot=-0.3, light=(nx, fy + 250), radius=2200, strength=0.45)
    # line 16: not the grocery business; line 17: the card
    t_not, t_mem = W(16, "not"), W(16, "membership")
    head("WHAT COSTCO REALLY SELLS", fx, fy - 700, t_swap + 0.3)
    kx, ky = fx - 1000, fy - 60
    add(Cart(kx, ky, 900, t_swap + 0.35, dur=0.6, rgb=WHITE, width=18))
    add(Txt("GROCERIES", kx - 50, ky + 640, 170, t_swap + 0.6, rgb=GREY, track=0.07))
    add(PenMark("strike", kx - 40, ky + 30, 1250, 220, t_in=t_not + 0.15, dur=0.35, width=22, seed=8, rot=-14, rgb=RED))
    add(PenMark("strike", kx - 50, ky + 585, 640, 50, t_in=t_not + 0.4, dur=0.25, width=14, seed=5, rgb=RED))
    mx, mw = fx + 760, 1560
    add(Panel(mx, fy - 40, mw, mw / 1.586, t_swap + 0.45, rgb=GREY, dash=(46, 34), fill=False, stroke=10, t_out=t_mem - 0.2, sfx=False))
    add(Txt("?", mx, fy + 190, 620, t_swap + 0.45, rgb=GREY, t_out=t_mem - 0.35))
    card2 = add(MemberCard(mx, fy - 40, mw, t_mem - 0.1, rot=1.6))
    add(Arrow((kx + 640, fy - 40), (mx - mw / 2 - 90, fy - 40), t_mem - 0.5, dur=0.4, width=18, head=90, rgb=RED))
    add(Tag("A MEMBERSHIP", mx, fy - 40 + card2.h / 2 - 50, 125, t_mem + 0.3, rot=1.6, rgb=RED))
    note("ILLUSTRATIONS", mx + 440, fy - 40 + card2.h / 2 + 95, t_mem + 0.45, align="left")
    add(PriceTag(mx + 640, fy - 300, 640, 540, L(17) + 0.15, big=f"${F.GOLD}", small="A YEAR", top="GOLD STAR  ·  US", rot=6))
    frame(L(16) + 0.35, fx - 120, fy, SW, SH, zoom=ctx.fit(SW, SH) * 1.02, rot=0.2, light=(kx, fy), radius=2300)
    frame(t_not + 0.6, fx - 80, fy, SW, SH, zoom=ctx.fit(SW, SH) * 1.03, rot=0.1, light=(kx, fy), radius=2300)
    frame(t_mem + 0.4, fx + 80, fy, SW, SH, zoom=ctx.fit(SW, SH) * 1.05, rot=-0.2, light=(mx, fy), radius=2300)
    zf = 1.28                                                                   # the cart stays out of this frame
    cam(L(17) + 0.7, fx - 420 + kit.FW / zf / 2, fy - 40, zf, -0.4, radius=2000, strength=0.45, at=0.36, light=(mx + 200, fy - 100))
    cam(E(17) + 0.1, fx - 400 + kit.FW / zf / 2, fy - 40, zf * 1.03, -0.5, radius=2000, strength=0.45, at=0.36, light=(mx + 200, fy - 100))
