"""Chapter 3  PRICES ON PURPOSE  (lines 28-38, 1:56-2:48).  Aisle 3; the cart travels DOWN it.

Stations (ctx.st(3, k), k in visiting order, top to bottom):
    A k=0  lines 28-30  the food-court photo; its menu board enlarged beside it (a lens), rings spreading from the
                        1.50: FREE ADVERTISING; a door in white line with the price on it; A MISTAKE? struck: THE MARKETING
    B k=1  lines 31-32  two price bars on one scale: COST + a capped markup, 14 % (most brands) and 15 % (Kirkland
                        Signature, with the bottles photo); REPORTED on screen the whole time
    C k=2  lines 33-34  one dollar of sales as a shelf of 100 cartons: 89 grey (the products), 11 white (gross margin)
    D k=3  lines 35-36  recreation R1: the one quoted phrase of the annual report on a paper slip, highlighted line by
                        line with the voice; red stamp ON PURPOSE
    E k=4  line 37      the 11 cartons again, large: nine go dark (running costs), two are left: about 2¢
    F k=5  line 38      2¢, huge and white (the hook's number, now explained); a red arrow to the door and the card
Every number comes from ctx.F (facts.py). Nothing here may be added after E(38) + 0.4; scene.py adds the U-turn.
"""
import kit
from kit import Num, Tag, Txt
from engine import PenMark, Print, Stamp

from items import PAPER_INK, Arrow, Block, Boxes, Cartons, MemberCard, Ping, PriceTag, QuoteSlip, Rule, Sketch, door


def build(film, doc, ctx):
    L, E, W, S, F = ctx.L, ctx.E, ctx.W, ctx.S, ctx.F
    add, cam, frame, head, note = ctx.add, ctx.cam, ctx.frame, ctx.head, ctx.note
    RED, WHITE = ctx.RED, ctx.WHITE
    SW, SH = ctx.SW, ctx.SH
    GREY = S.mute
    G1, G2, G3 = (196, 194, 190), (150, 150, 156), (104, 104, 110)              # neutral greys (LAYOUT.md)
    Z = ctx.fit(SW, SH)
    res = doc.res()
    X = ctx.ax(3)
    price = f"${F.HOT_DOG_PRICE:.2f}"

    # ================================================================ A  the price is the advert: lines 28-30
    ax, ay = ctx.st(3, 0)
    t_hot, t_150, t_free = W(28, "hot"), W(28, "dollar"), W(28, "free")
    p3x, p3y, p3w = X - 1040, ay - 30, 1480
    p3 = add(Print("P03", p3x, p3y, p3w, rot=0.0, t_in=L(28) - 0.6, pin=False, border=0.02))
    p3h = p3.size_from(doc.meta)[1]
    note("A COSTCO FOOD COURT  ·  UNDATED PHOTO", p3x - p3w / 2, p3y - p3h / 2 - 50, L(28) - 0.3, align="left")
    crop = (0.5, 0.2, 0.98, 0.5)                                                # photos.json P09 = this part of P03
    kl, kt = p3x - p3w / 2 + crop[0] * p3w, p3y - p3h / 2 + crop[1] * p3h
    kr, kb = p3x - p3w / 2 + crop[2] * p3w, p3y - p3h / 2 + crop[3] * p3h
    p9x, p9y, p9w = X + 440, ay - 340, 1320
    p9 = add(Print("P09", p9x, p9y, p9w, rot=0.0, t_in=t_hot - 0.35, pin=False, border=0.02))
    p9h = p9.size_from(doc.meta)[1]
    add(Block(kl, kt, kr, kb, t_hot - 0.6, rgb=WHITE, dash=(26, 18), width=8, radius=4))
    add(Rule((kr, kt), (p9x - p9w / 2 - 14, p9y - p9h / 2), t_hot - 0.5, dur=0.35, width=7, rgb=GREY, dash=(26, 20)))
    add(Rule((kr, kb), (p9x - p9w / 2 - 14, p9y + p9h / 2), t_hot - 0.5, dur=0.35, width=7, rgb=GREY, dash=(26, 20)))
    qx, qy = p9x + 0.005 * p9w, p9y + 0.24 * p9h                                 # the 1.50 on the menu board
    add(PenMark("ellipse", qx, qy, 330, 250, t_in=t_150 - 0.1, dur=0.45, width=13, seed=5, rot=-2, rgb=RED))
    add(Ping(qx, qy, 760, t_150 + 0.25, n=3, dur=1.5, width=20, rgb=WHITE, hold=False))
    add(Ping(qx, qy, 760, t_free - 0.1, n=2, dur=1.4, width=20, rgb=WHITE, hold=False, sfx=False))
    add(Tag("FREE ADVERTISING", p9x, p9y + p9h / 2 + 70, 135, t_free - 0.05, rgb=WHITE))
    # line 29: what the price says at the door
    dx_, dy_, dw, dh = X + 1500, ay - 60, 520, 1000
    add(Sketch(door(dx_, dy_, dw, dh), L(29) - 0.1, dur=0.9, width=13, rgb=WHITE))
    add(PriceTag(dx_ - 10, dy_ - 170, 430, 330, W(29, "walk") - 0.15, big=price, rot=-4, z=40))
    add(Txt("FAIR PRICES", dx_, dy_ + dh / 2 + 150, 125, W(29, "fair") - 0.05, track=0.07))
    note("ILLUSTRATION", dx_, dy_ + dh / 2 + 265, W(29, "walk") + 0.2)
    # line 30: not a mistake
    t_not, t_mk = W(30, "not"), W(30, "marketing")
    mx_ = p9x - 20
    add(Tag("A MISTAKE?", mx_ - 330, ay + 250, 130, L(30) + 0.05, rot=-1.5, rgb=G1))
    add(PenMark("strike", mx_ - 330, ay + 332, 760, 70, t_in=t_not + 0.15, dur=0.3, width=18, seed=3, rot=-3, rgb=RED, z=80))
    mk = add(Txt("THE MARKETING", mx_, ay + 650, 235, t_mk - 0.05, track=0.05))
    add(PenMark("underline", mx_, ay + 700, mk.width(res) + 40, 30, t_in=t_mk + 0.2, dur=0.35, width=15, seed=8, rgb=RED))
    # line 28 is framed closer (the photo and its detail fill the frame); the pull-back to the station brings in the door
    frame(L(28) + 0.5, X - 600, ay - 40, SW, SH, zoom=Z * 1.2, rot=0.2, light=(p3x, p3y), radius=1900)
    frame(t_hot + 0.3, X - 520, ay - 50, SW, SH, zoom=Z * 1.24, rot=0.0, light=(p9x - 300, p9y), radius=2000)
    frame(t_150 + 0.5, X - 440, ay - 60, SW, SH, zoom=Z * 1.26, rot=-0.2, light=(qx, qy), radius=1500, strength=0.45)
    frame(E(28) - 0.2, X - 430, ay - 60, SW, SH, zoom=Z * 1.27, rot=-0.3, light=(qx, qy + 150), radius=1700, strength=0.45)
    frame(L(29) + 0.6, X + 90, ay, SW, SH, zoom=Z * 1.01, rot=0.1, light=(dx_ - 150, dy_), radius=2000, strength=0.45)
    frame(E(29) - 0.2, X + 110, ay, SW, SH, zoom=Z * 1.03, rot=0.2, light=(dx_ - 150, dy_), radius=2000, strength=0.45)
    frame(t_not + 0.5, X + 60, ay + 30, SW, SH, zoom=Z * 1.04, rot=0.0, light=(mx_ - 200, ay + 350), radius=2000, strength=0.45)
    frame(t_mk + 0.35, X + 70, ay + 40, SW, SH, zoom=Z * 1.07, rot=-0.2, light=(mx_, ay + 520), radius=2000, strength=0.45)
    frame(E(30) - 0.3, X + 80, ay + 40, SW, SH, zoom=Z * 1.08, rot=-0.3, light=(mx_, ay + 520), radius=2000, strength=0.45)

    # ================================================================ B  the markup caps (reported): lines 31-32
    bx, by = ctx.st(3, 1)
    assert (round(F.MARKUP_CAP * 100), round(F.MARKUP_CAP_KIRKLAND * 100)) == (14, 15)
    t_rep, t_caps, t14 = W(31, "reportedly"), W(31, "caps"), W(31, "fourteen")
    head("WHAT COSTCO ADDS TO WHAT IT PAYS", X - 1750, by - 660, L(31) - 0.1, align="left")
    add(Tag("REPORTED", X + 1750, by - 775, 115, t_rep - 0.05, rgb=WHITE, align="right"))
    note(F.REPORTED, X, by + 745, t_rep + 0.2, size=92, max_w=3400)
    bx0, CL, bh = X - 1130, 1560, 230
    nx = bx0 + CL + 14 + CL * F.MARKUP_CAP_KIRKLAND + 150                       # the two numbers share a left edge
    rows = [(by - 250, "MOST BRANDS", F.MARKUP_CAP, t_caps - 0.25, t14, t_rep - 0.05, L(31) + 0.4),
            (by + 330, "KIRKLAND SIGNATURE  ·  COSTCO'S OWN BRAND", F.MARKUP_CAP_KIRKLAND, L(32) + 0.25, W(32, "fifteen"), W(32, "cap") - 0.3,
             W(32, "Kirkland") - 0.05)]
    for yc, label, cap, t_bar, t_num, t_q, t_lab in rows:
        y0, y1 = yc - bh / 2, yc + bh / 2
        mw = CL * cap
        add(Txt(label, bx0, y0 - 55, 135, t_lab, align="left", track=0.05))
        add(Block(bx0, y0, bx0 + CL, y1, L(31) - 0.3, rgb=GREY, dash=(34, 26), width=8, radius=10, t_out=t_bar + 0.3))
        add(Block(bx0, y0, bx0 + CL, y1, t_bar, dur=0.7, rgb=G2, radius=10, glow=False))
        add(Txt("COST", bx0 + 70, y1 - 60, 165, t_bar + 0.3, rgb=PAPER_INK, align="left", shadow=False, track=0.08))
        add(Block(bx0 + CL + 14, y0, bx0 + CL + 14 + mw, y1, t_num - 0.2, dur=0.3, rgb=WHITE, radius=8))
        add(Rule((bx0 + CL + 14 + mw + 16, y0 - 70), (bx0 + CL + 14 + mw + 16, y1 + 70), t_q, dur=0.3, width=9, rgb=RED, dash=(30, 20)))   # the cap
        add(Txt("MARKUP", bx0 + CL + 14 + mw, y1 + 125, 105, t_num + 0.2, rgb=GREY, align="right", track=0.06))
        add(Num(nx, y1 + 30, 430, cap * 100, t_num, dur=0.01, suffix="%", align="left", hit=0.3, spin_from=t_q))
        add(Txt("AT MOST", nx + 650, y1 + 30, 115, t_num + 0.25, rgb=GREY, align="left", track=0.07))
    add(Boxes(X - 1490, by - 150, 6, cols=3, box_w=150, box_h=110, gap=14, t_in=L(31) + 0.2, dur=0.5, rgb=WHITE, sfx=False))
    add(Print("P05", X - 1490, by + 330, 580, rot=-1.5, t_in=W(32, "Kirkland") - 0.3, pin=False, border=0.025))
    note("BARS TO SCALE: MARKUP AS A SHARE OF COST", bx0, by + 590, t14 + 0.4, align="left")
    frame(L(31) + 0.5, X - 40, by, SW, SH, rot=-0.2, light=(X - 700, by - 250), radius=2600)
    frame(t_caps + 0.3, X - 20, by, SW, SH, zoom=Z * 1.02, rot=-0.1, light=(X - 200, by - 250), radius=2500)
    frame(t14 + 0.35, X + 60, by - 10, SW, SH, zoom=Z * 1.05, rot=0.1, light=(nx - 100, by - 250), radius=1900, strength=0.45)
    frame(E(31) - 0.1, X + 70, by - 10, SW, SH, zoom=Z * 1.06, rot=0.2, light=(nx - 100, by - 250), radius=1900, strength=0.45)
    frame(W(32, "Kirkland") + 0.4, X - 40, by + 20, SW, SH, zoom=Z * 1.03, rot=-0.1, light=(X - 900, by + 320), radius=2100, strength=0.45)
    frame(W(32, "fifteen") + 0.35, X + 60, by + 30, SW, SH, zoom=Z * 1.06, rot=0.1, light=(nx - 100, by + 330), radius=1900, strength=0.45)
    frame(E(32) - 0.3, X + 70, by + 30, SW, SH, zoom=Z * 1.07, rot=0.2, light=(nx - 100, by + 330), radius=1900, strength=0.45)

    # ================================================================ C  one dollar as a hundred cartons: lines 33-34
    cx, cy = ctx.st(3, 2)
    cost_c = round((1 - F.gross_margin) * 100)
    kept_c = 100 - cost_c
    assert (cost_c, kept_c) == (89, 11)
    t_ev, t89, t11 = W(33, "every"), W(33, "eighty-nine"), W(34, "eleven")
    head(f"$1 OF SALES AS 100 CARTONS  ·  {F.FY}  ·  {F.SRC_R}", X, cy - 690, L(33) - 0.1, max_w=3400)
    gy = cy + 270
    grid = add(Cartons(X, gy, 100, 20, L(33) - 0.6, box_w=150, box_h=105, gap=18, steps=[
        dict(a=0, b=100, rgb=G1, t=t_ev - 0.2, dur=0.8),
        dict(a=0, b=cost_c, rgb=G3, t=t89 - 0.35, dur=1.0),
        dict(a=cost_c, b=100, rgb=WHITE, t=t11 - 0.2, dur=0.3, glow=True)]))
    add(Rule((X - grid.w / 2 - 40, gy + grid.h / 2 + 26), (X + grid.w / 2 + 40, gy + grid.h / 2 + 26), L(33) - 0.6, dur=0.6, width=10, rgb=GREY))
    xl, xr, yn = X - grid.w / 2, X + grid.w / 2, cy - 180
    n89 = add(Num(xl, yn, 420, cost_c, t89, dur=0.01, suffix="¢", rgb=G2, align="left", hit=0.25, spin_from=t_ev))
    add(Txt("PAID FOR THE PRODUCTS", xl + n89.width(res) + 80, yn, 135, W(33, "buy") - 0.1, rgb=GREY, align="left", track=0.06))
    n11 = add(Num(xr, yn, 480, kept_c, t11, dur=0.01, suffix="¢", align="right", hit=0.35, spin_from=L(34) - 0.2))
    add(Txt("GROSS MARGIN", xr - n11.width(res) - 80, yn, 135, W(34, "run") - 0.1, align="right", track=0.06))
    wl, wt, wr, wb = grid.span(cost_c, 100)
    add(PenMark("ellipse", (grid.span(90, 100)[0] + wr) / 2 - 60, gy, (wr - grid.span(90, 100)[0]) + 330, grid.h + 170, t_in=t11 + 0.35, dur=0.5,
                width=14, seed=6, rot=-1, rgb=RED))
    frame(L(33) + 0.5, X, cy, SW, SH, rot=0.2, light=(X, gy - 100), radius=2800)
    frame(t89 + 0.4, X - 60, cy, SW, SH, zoom=Z * 1.03, rot=0.0, light=(X - 700, cy + 50), radius=2400)
    frame(E(33) - 0.1, X - 50, cy, SW, SH, zoom=Z * 1.04, rot=-0.1, light=(X - 700, cy + 50), radius=2400)
    frame(t11 + 0.4, X + 80, cy + 10, SW, SH, zoom=Z * 1.07, rot=0.2, light=(xr - 300, cy + 100), radius=1800, strength=0.45)
    frame(E(34) - 0.3, X + 90, cy + 10, SW, SH, zoom=Z * 1.09, rot=0.3, light=(xr - 300, cy + 100), radius=1800, strength=0.45)

    # ================================================================ D  the annual report's own words: lines 35-36
    dx, dy = ctx.st(3, 3)
    words = F.Q_MARGINS.split()
    lines = [" ".join(words[0:2]), " ".join(words[2:5]), " ".join(words[5:])]
    assert " ".join(lines) == F.Q_MARGINS and len(lines[2].split()) == 3
    rot = -0.8
    slip = add(QuoteSlip(X, dy - 110, 2500, 1300, L(35) - 0.5, lines=lines, source="COSTCO FY2026 ANNUAL REPORT (FORM 10-K)", size=235, rot=rot))
    note("VERBATIM WORDS  ·  TYPESET FOR THIS FILM", X - 1250, dy + 665, L(35) + 0.3, align="left")
    sp = slip.spans(res)
    for k, (word, ((hx, hy), hw)) in enumerate(zip(("significantly", "gross", "most"), sp)):
        add(PenMark("highlight", hx, hy, hw + 50, 0, t_in=W(35, word) - 0.1, dur=0.6, width=215, rot=rot, seed=3 + k))
    t_st = W(36, "strategy")
    add(Stamp("ON PURPOSE", X + 700, dy + 475, 160, rot=-7, t_in=t_st - 0.05, rgb=RED))
    frame(L(35) + 0.5, X, dy, SW, SH, rot=-0.2, light=(X, dy - 100), radius=2400)
    frame(W(35, "significantly") + 0.4, X - 80, dy - 40, SW, SH, zoom=Z * 1.12, rot=-0.4, light=(sp[0][0][0], sp[0][0][1]), radius=1700, strength=0.45)
    frame(W(35, "most") + 0.6, X + 20, dy - 40, SW, SH, zoom=Z * 1.16, rot=-0.5, light=(sp[2][0][0], sp[2][0][1]), radius=1700, strength=0.45)
    frame(L(36) + 0.5, X + 40, dy - 30, SW, SH, zoom=Z * 1.15, rot=-0.4, light=(X + 200, dy + 100), radius=1900, strength=0.45)
    frame(t_st + 0.4, X + 90, dy + 10, SW, SH, zoom=Z * 1.1, rot=-0.1, light=(X + 620, dy + 380), radius=1800, strength=0.45)
    frame(E(36) - 0.3, X + 100, dy + 10, SW, SH, zoom=Z * 1.09, rot=0.0, light=(X + 620, dy + 380), radius=1800, strength=0.45)

    # ================================================================ E  what is left of the eleven cents: line 37
    ex, ey = ctx.st(3, 4)
    left_c = round(F.merch_margin * 100)
    assert left_c == 2 and kept_c - left_c == 9
    t_sf, t_sh, t2 = W(37, "staff"), W(37, "shipping"), W(37, "two")
    head(f"THE {kept_c}¢ OF GROSS MARGIN  ·  PER $1 OF PRODUCTS  ·  {F.FY}", X, ey - 690, L(37) - 0.1, max_w=3400)
    ry = ey - 210
    row = add(Cartons(X, ry, kept_c, kept_c, L(37) - 0.6, box_w=250, box_h=190, gap=30, steps=[
        dict(a=0, b=kept_c, rgb=WHITE, t=L(37) - 0.55, dur=0.3, sfx=False),
        dict(a=0, b=kept_c - left_c, dark=True, t=t_sf - 0.1, dur=t_sh + 0.25 - t_sf)]))
    add(Rule((X - row.w / 2 - 40, ry + row.h / 2 + 30), (X + row.w / 2 + 40, ry + row.h / 2 + 30), L(37) - 0.6, dur=0.6, width=10, rgb=GREY))
    nl, _, nr, _ = row.span(0, kept_c - left_c)
    yk = ry + row.h / 2 + 130
    add(Rule((nl, yk), (nr, yk), t_sf - 0.1, dur=t_sh + 0.4 - t_sf, width=10, rgb=GREY))
    for xx in (nl, nr):
        add(Rule((xx, yk), (xx, yk - 50), t_sf - 0.1 if xx == nl else t_sh + 0.2, dur=0.15, width=10, rgb=GREY))
    add(Txt("RUNNING COSTS", (nl + nr) / 2, yk + 190, 165, W(37, "buildings") - 0.05, rgb=GREY, track=0.07))
    ll, _, lr, _ = row.span(kept_c - left_c, kept_c)
    lx_ = (ll + lr) / 2
    add(PenMark("ellipse", lx_, ry, (lr - ll) + 190, row.h + 200, t_in=t2 + 0.3, dur=0.5, width=15, seed=4, rot=-1, rgb=RED))
    add(Num(lr + 20, yk + 370, 430, left_c, t2, dur=0.01, prefix="≈ ", suffix="¢", align="right", hit=0.35, spin_from=t_sh + 0.3))
    add(Txt("OPERATING PROFIT", lr + 20, yk + 530, 125, W(37, "operating") - 0.05, align="right", track=0.06))
    note(f"MEMBERSHIP FEES EXCLUDED  ·  {F.SRC_R}", X - row.w / 2, ey + 600, t2 + 0.4, align="left")
    frame(L(37) + 0.5, X, ey, SW, SH, rot=0.2, light=(X, ry), radius=2700)
    frame(W(37, "buildings") + 0.3, X - 60, ey, SW, SH, zoom=Z * 1.03, rot=0.1, light=(X - 500, ry + 150), radius=2400)
    frame(t2 + 0.4, X + 170, ey + 20, SW, SH, zoom=Z * 1.1, rot=-0.2, light=(lx_ - 150, ey + 150), radius=1800, strength=0.45)
    frame(E(37) - 0.3, X + 190, ey + 20, SW, SH, zoom=Z * 1.12, rot=-0.3, light=(lx_ - 150, ey + 150), radius=1800, strength=0.45)

    # ================================================================ F  two cents, so: the door. line 38
    fx, fy = ctx.st(3, 5)
    t_two, t_real, t_door = W(38, "Two"), W(38, "real"), W(38, "door")
    nxc = X - 880
    n2 = add(Num(nxc, fy + 330, 950, left_c, L(38) - 0.15, dur=0.01, suffix="¢", sfx=False))
    film.cue("boom", L(38) - 0.15, 0.5)                                         # the film's ONE boom: the hook's number, explained (final stage)
    film.shake(L(38) - 0.12, 10, 0.35)
    add(PenMark("ellipse", nxc, fy, n2.width(res) + 330, 900, t_in=t_two + 0.45, dur=0.5, width=17, seed=7, rot=-2, rgb=WHITE))
    add(Txt("PER $1 OF PRODUCTS SOLD", nxc, fy + 620, 135, L(38) + 0.1, rgb=GREY, track=0.06))
    note(f"OPERATING PROFIT, FEES EXCLUDED  ·  {F.FY}", nxc, fy + 745, L(38) + 0.3)
    ddx, ddy, ddw, ddh = X + 1330, fy + 10, 540, 1000
    add(Sketch(door(ddx, ddy, ddw, ddh), L(38) + 0.2, dur=0.9, width=14, rgb=WHITE))
    add(Arrow((nxc + n2.width(res) / 2 + 260, fy), (ddx - ddw / 2 - 150, fy), t_real - 0.15, dur=0.6, width=20, head=100, rgb=RED))
    add(Tag("THE DOOR", ddx, ddy - ddh / 2 - 210, 130, t_door - 0.1, rgb=RED))
    add(MemberCard(ddx + 10, ddy + 40, 470, W(38, "come") - 0.05, rot=5, z=40))
    note("ILLUSTRATION OF A CARD", ddx, ddy + ddh / 2 + 140, W(38, "come") + 0.3)
    frame(L(38) + 0.5, X - 100, fy, SW, SH, rot=-0.2, light=(nxc, fy), radius=2300)
    frame(t_real + 0.4, X + 30, fy, SW, SH, zoom=Z * 1.03, rot=0.0, light=(X + 200, fy), radius=2400)
    frame(E(38) + 0.1, X + 130, fy, SW, SH, zoom=Z * 1.06, rot=0.2, light=(ddx - 150, fy), radius=2000, strength=0.45)
