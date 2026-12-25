"""Chapter 2  II · WHERE THE MONEY COMES FROM  (lines 22-34).  Row 2 (y = 2,700), travelled RIGHT -> LEFT: lots 2A..2F at
x = 27,000, 21,600 ... 0.

Lots (ctx.st(2, k), k = 0..5 in visiting order):
    A k=0  lines 22-24  SORTED BY MATERIAL: lot 1F's 26.9 lit blocks arrive as they left 1F (two rows, teal outlines, in
                        their materials); on "three" they fly into three piles on ONE scale (pencil outlines waiting):
                        FRANCHISE FEES (teal rent + basswood royalties + a paler sliver), ITS OWN RESTAURANTS' SALES
                        (white foam), OTHER (grey card, $?.?B until lot B); $16.5B on "sixteen", 62% on "sixty-two",
                        $9.7B on "nine", 36% on "thirty-six"
    B k=1  lines 25-26  OTHER: one pencil block outline, its 0.647 set in grey card on "other" ($0.6B, TECH FEES · BRAND
                        LICENSING · ≈ 2%); a callback of 1C's restaurant models, sorted: 95.5 pencil models turn basswood
                        on "forty-three" (43,317 FRANCHISED · THEY PAY FEES), 4.5 light white with teal rings on "two
                        thousand" (2,039 RUN BY MCDONALD'S · ITS SALES)
    C k=2  lines 27-29  A SLICED MASSING MODEL: the 16.5 fee blocks in one row; a teal laser cuts it on "franchise", the
                        basswood part slides off on "fees"; RENT lights on "Rent", $10.4B on "ten" (FOR THE SITE); ROYALTIES
                        on "Royalties", $6.0B on "six" (A % OF SALES); a small teal ring finds the paler sliver at the end
    D k=3  line 30      DETAIL A: the same bar small; a teal detail ring round its end and a magnifier lens (x9) showing
                        the sliver; INITIAL FEES; $88M on "eighty-eight" (the sliver outlined teal, a ping); LESS THAN
                        1/10 OF ONE BLOCK · ≈ 0.5% OF THE FEES
    E k=4  lines 31-32  TWO SCALE RULES on one scale (1 tick = $1 billion): ALL FRANCHISE FEES $16.5B, its teal rent inlay
                        grows on "about", 63% on "sixty-three"; ALL REVENUE $26.9B divided in tenths, its inlay grows on
                        "nearly", 39% on "four", 3.9 OF EVERY $10 on "ten"
    F k=5  lines 33-34  A HANGING BALANCE: rent's tower (10.4 teal) and its own restaurants' sales (9.7 white) on two pans;
                        the beam tips toward rent on "topped" (+ $0.8B); REVENUE ≠ PROFIT on "isn't"; a teal ? on
                        "keep"; the teal arrow out LEFT along the road, into the turn (U2)
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or are static. Nothing here is keyed after
E(34) + 0.4; scene.py adds the turn (U2, J3).
"""
import kit
from kit import Tag, Txt

from items import (GHOST, INK, MUTE, TEAL, TEAL_DEEP, WOOD_INK, Arrow, Balance, BlockWall, CutBar, LitTxt, Magnifier, Ping,
                   Ring, ScaleRule, ShopGrid, SortBlocks)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note, Land = ctx.add, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731

    # ================================================================ A  sorted by material: lines 22-24
    ax, ay = ctx.st(2, 0)
    t_lay = L(22) - 0.6
    t_3 = W(22, "three")
    t_fees, t_16, t_62 = W(23, "Fees"), W(23, "sixteen"), W(23, "sixty-two")
    t_sales, t_97, t_36 = W(24, "Sales"), W(24, "nine"), W(24, "thirty-six")
    head("MCDONALD'S REVENUE  ·  2025  ·  SORTED BY SOURCE", ax - 1740, ay - 620, t_lay, align="left")
    s, g = 130.0, 10.0
    base = ay + 330
    src = (ax - 1700, base, 15, s, g)                       # as lot 1F left them: two rows of 15, in their materials
    xf, xo, xg = ax - 1700, ax - 450, ax + 1150             # the three piles (5 a row)
    dst_f, dst_o, dst_g = (xf, base, 5, s, g), (xo, base, 5, s, g), (xg, base, 5, s, g)
    rb, wb = F.RENT_BLK, F.ROY_BLK
    segs = [("teal", rb, src, 0.0, dst_f, 0.0),
            ("wood", wb, src, rb, dst_f, rb),
            ("wood_lt", F.INIT_BLK, src, rb + wb, dst_f, rb + wb),
            ("white2", F.CO_BLK, src, F.FR_REV_BLK, dst_o, 0.0),
            ("grey", F.OTHER_BLK, src, F.FR_REV_BLK + F.CO_BLK, dst_g, 0.0)]
    add(SortBlocks(segs, t_lay, t_3 - 0.05, dur=0.7, stagger=1.0, lift=300))
    pitch = s + g
    top_f = base - 3 * pitch - s * 1.3                     # the fee pile has 4 rows, own 2, other 1
    top_o = base - 1 * pitch - s * 1.3
    top_g = base - s * 1.3
    w16 = tw(F.FR_REV_S, 170, 0.03)
    add(Land(xf, top_f - 70, 170, F.REV["franchised"], t_16 - 0.02, fmt=lambda v: F.FR_REV_S, align="left", rgb=TEAL_DEEP,
             spin_from=t_lay))
    add(Land(xf + w16 + 50, top_f - 70, 170, 62, t_62 - 0.02, fmt=lambda v: "· " + F.FR_SHARE_REV_S, align="left",
             rgb=TEAL_DEEP, spin_from=t_lay))
    w97 = tw(F.CO_REV_S, 170, 0.03)
    add(Land(xo, top_o - 70, 170, F.REV["company"], t_97 - 0.02, fmt=lambda v: F.CO_REV_S, align="left", spin_from=t_lay))
    add(Land(xo + w97 + 50, top_o - 70, 170, 36, t_36 - 0.02, fmt=lambda v: "· " + F.CO_SHARE_REV_S, align="left",
             spin_from=t_lay))
    add(Land(xg, top_g - 70, 150, F.REV["other"], 1e9, fmt=lambda v: F.OTHER_S, align="left", spin_from=t_lay, sfx=False))
    add(LitTxt("FRANCHISE FEES", xf, ay + 480, 100, t_lay, t_fees, rgb=INK, align="left", track=0.05))
    add(LitTxt("RENT + ROYALTIES + INITIAL FEES", xf, ay + 575, 84, t_lay, t_fees + 0.15, rgb=MUTE, align="left", track=0.05))
    add(LitTxt("ITS OWN RESTAURANTS' SALES", xo, ay + 480, 100, t_lay, t_sales, rgb=INK, align="left", track=0.05))
    add(LitTxt("'COMPANY-OPERATED' IN THE 10-K", xo, ay + 575, 84, t_lay, t_sales + 0.15, rgb=MUTE, align="left", track=0.05))
    add(LitTxt("OTHER", xg, ay + 480, 100, t_lay, t_3 + 0.9, rgb=INK, align="left", track=0.05))
    add(Txt(F.REV_S, ax + 1780, ay - 400, 170, t_lay, rgb=INK, align="right", track=0.03))
    add(Txt("ALL REVENUE", ax + 1780, ay - 290, 92, t_lay, rgb=INK, align="right", track=0.06))
    add(Txt("THE BLOCKS LIT ON LOT 1F", ax + 1780, ay - 195, 84, t_lay, rgb=MUTE, align="right", track=0.06))
    add(Txt(F.UNIT, ax + 1780, ay + 640, 88, t_lay, rgb=MUTE, align="right", track=0.06))
    note("SOURCE: " + F.SRC_K25 + "  ·  REVENUES, 2025", ax - 1740, ay + 745, t_lay, align="left", max_w=3400)
    frame(L(22) + 0.45, ax + 10, ay, SW, SH, rot=0.1, strength=0.28, light=(ax - 800, ay + 100), radius=2900)
    frame(t_3 + 0.8, ax + 15, ay + 5, SW, SH, zoom=Z * 1.01, rot=0.05, strength=0.28, light=(ax - 300, ay), radius=2900)
    frame(L(23) + 0.4, ax + 20, ay + 5, SW, SH, zoom=Z * 1.018, rot=-0.02, strength=0.28, light=(ax - 1250, ay - 50), radius=2600)
    frame(t_62 + 0.2, ax + 25, ay + 10, SW, SH, zoom=Z * 1.024, rot=-0.06, strength=0.28, light=(ax - 1100, ay), radius=2600)
    frame(L(24) + 0.4, ax + 30, ay + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.28, light=(ax - 100, ay + 50), radius=2600)
    frame(E(24) - 0.1, ax + 35, ay + 10, SW, SH, zoom=Z * 1.036, rot=-0.14, strength=0.28, light=(ax + 100, ay + 100), radius=2800)

    # ================================================================ B  other revenue, and who pays which pile: lines 25-26
    bx, by = ctx.st(2, 1)
    t_lay = L(25) - 0.5
    t_oth, t_tech = W(25, "other"), W(25, "technology")
    t_43, t_2k = W(26, "forty-three"), W(26, "two thousand")
    head("OTHER REVENUE  ·  AND WHO PAYS WHAT  ·  2025", bx - 1740, by - 620, t_lay, align="left")
    gy = by + 140                                           # the front row / block bottoms
    add(ShopGrid(bx - 1700, gy, F.FR_MODELS, 10, 92, t_lay, pitch=120, row_pitch=58,
                 fills=[(t_lay, 0, 100, "dim", 0.0), (t_43 - 0.05, 0, F.FR_MODELS, "wood", 0.7)]))
    x2 = bx + 0
    add(ShopGrid(x2, gy, F.CO_MODELS, 5, 92, t_lay, pitch=120, row_pitch=58,
                 fills=[(t_lay, 0, 5, "dim", 0.0), (t_2k - 0.05, 0, F.CO_MODELS, "ring", 0.3)]))
    os_ = 360.0
    ox = bx + 820
    add(BlockWall(ox, gy, 1, 1, os_, t_lay, rise_t=1e9, sfx=False))           # one pencil block: $1 billion
    add(CutBar(ox, gy, [("grey", 0.0, F.OTHER_BLK)], os_, t_oth - 0.05, sfx=False))
    vy = by + 330
    add(Land(bx - 1700, vy, 170, F.franchised_units, t_43 - 0.02, fmt=lambda v: F.FR_UNITS_S, align="left", rgb=WOOD_INK,
             spin_from=t_lay))
    add(LitTxt("FRANCHISED  ·  THEY PAY FEES", bx - 1700, vy + 110, 92, t_lay, t_43 + 0.1, rgb=INK, align="left",
               track=0.05, max_w=1450))
    add(LitTxt("THEIR FEES: " + F.FR_REV_S, bx - 1700, vy + 205, 84, t_lay, t_43 + 0.25, rgb=MUTE, align="left", track=0.05))
    add(Land(x2, vy, 170, F.UNITS["company"], t_2k - 0.02, fmt=lambda v: F.CO_UNITS_S, align="left", rgb=TEAL_DEEP,
             spin_from=t_lay))
    add(LitTxt("RUN BY MCDONALD'S", x2, vy + 110, 92, t_lay, t_2k + 0.1, rgb=INK, align="left", track=0.05))
    add(LitTxt("ITS SALES: " + F.CO_REV_S, x2, vy + 205, 84, t_lay, t_2k + 0.25, rgb=MUTE, align="left", track=0.05))
    add(Land(ox, vy, 170, F.REV["other"], t_oth + 0.05, fmt=lambda v: F.OTHER_S, align="left", spin_from=t_lay))
    add(LitTxt("OTHER REVENUE", ox, vy + 110, 92, t_lay, t_oth + 0.15, rgb=INK, align="left", track=0.05))
    add(LitTxt("TECH FEES · BRAND LICENSING · " + F.OTHER_SHARE_S, ox, vy + 205, 84, t_lay, t_tech, rgb=MUTE, align="left",
               track=0.05, max_w=940))
    add(Txt("ONE MODEL = 1% OF THE RESTAURANTS  ·  " + F.UNIT, bx - 1740, by + 640, 88, t_lay, rgb=MUTE, align="left",
            track=0.06))
    note("SOURCE: " + F.SRC_K25_S + "  ·  RESTAURANTS AT YEAR END, REVENUES", bx - 1740, by + 745, t_lay, align="left",
         max_w=3400)
    frame(L(25) + 0.45, bx + 10, by, SW, SH, rot=0.1, strength=0.28, light=(bx + 900, by - 50), radius=2600)
    frame(t_tech + 0.3, bx + 15, by + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(bx + 950, by + 100), radius=2600)
    frame(L(26) + 0.4, bx + 20, by + 5, SW, SH, zoom=Z * 1.02, rot=-0.04, strength=0.28, light=(bx - 1000, by), radius=2700)
    frame(t_2k + 0.2, bx + 25, by + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.28, light=(bx - 200, by + 100), radius=2800)
    frame(E(26) - 0.1, bx + 30, by + 10, SW, SH, zoom=Z * 1.035, rot=-0.14, strength=0.28, light=(bx - 400, by + 100), radius=2900)

    # ================================================================ C  the fees, sliced: lines 27-29
    cx, cy = ctx.st(2, 2)
    t_lay = L(27) - 0.5
    t_cut, t_slide = W(27, "franchise"), W(27, "fees")
    t_rent, t_10 = W(28, "Rent"), W(28, "ten")
    t_roy, t_6 = W(29, "Royalties"), W(29, "six")
    head("WHAT FRANCHISEES PAID  ·  2025  ·  " + F.FR_REV_S, cx - 1740, cy - 620, t_lay, align="left")
    cs = 170.0
    ranges = [("teal", 0.0, F.RENT_BLK), ("wood", F.RENT_BLK, F.RENT_BLK + F.ROY_BLK),
              ("wood_lt", F.RENT_BLK + F.ROY_BLK, F.FR_REV_BLK)]
    slide = 300.0
    bar = add(CutBar(cx - 1700, cy + 250, ranges, cs, t_lay, gap=8, cut=F.RENT_BLK, t_cut=t_cut, t_slide=t_slide, slide=slide))
    xr0, xw0 = cx - 1700, bar.x_of(F.RENT_BLK)
    add(LitTxt("RENT", xr0, cy - 300, 110, t_lay, t_rent, rgb=TEAL_DEEP, align="left", track=0.06))
    add(Land(xr0, cy - 90, 220, F.FEES["rent"], t_10 - 0.02, fmt=lambda v: F.RENT_S, align="left", rgb=TEAL_DEEP,
             spin_from=t_lay))
    add(LitTxt("FOR THE SITE", xr0, cy + 410, 92, t_lay, t_rent + 0.2, rgb=MUTE, align="left", track=0.06))
    add(LitTxt("ROYALTIES", xw0, cy - 300, 110, t_lay, t_roy, rgb=WOOD_INK, align="left", track=0.06))
    add(Land(xw0, cy - 90, 220, F.FEES["royalty"], t_6 - 0.02, fmt=lambda v: F.ROY_S, align="left", rgb=WOOD_INK,
             spin_from=t_lay))
    add(LitTxt("A % OF SALES", xw0, cy + 410, 92, t_lay, t_roy + 0.3, rgb=MUTE, align="left", track=0.06))
    xs_end = bar.x_of(F.FR_REV_BLK) - 4
    add(Ring(xs_end, cy + 250 - cs * 0.55, 95, E(29) - 0.75, width=12, rgb=TEAL, dur=0.35))
    add(Txt(F.UNIT, cx + 1780, cy + 640, 88, t_lay, rgb=MUTE, align="right", track=0.06))
    note("SOURCE: " + F.SRC_K25 + "  ·  FRANCHISED REVENUES", cx - 1740, cy + 745, t_lay, align="left", max_w=3000)
    frame(L(27) + 0.35, cx + 10, cy, SW, SH, rot=0.1, strength=0.28, light=(cx - 100, cy + 100), radius=2900)
    frame(L(28) + 0.2, cx + 15, cy + 5, SW, SH, zoom=Z * 1.012, rot=0.04, strength=0.28, light=(cx - 900, cy), radius=2600)
    frame(L(29) + 0.2, cx + 20, cy + 5, SW, SH, zoom=Z * 1.022, rot=-0.04, strength=0.28, light=(cx + 900, cy), radius=2600)
    frame(E(29) - 0.1, cx + 25, cy + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.28, light=(cx + 1200, cy + 150), radius=2700)

    # ================================================================ D  detail A: the initial fees: line 30
    dx, dy = ctx.st(2, 3)
    t_lay = L(30) - 0.5
    t_init, t_88 = W(30, "initial"), W(30, "eighty-eight")
    head("THE FEE BAR  ·  DETAIL A  ·  2025", dx - 1740, dy - 620, t_lay, align="left")
    ds = 95.0
    sbar = add(CutBar(dx - 1700, dy + 430, ranges, ds, t_lay, gap=5, cut=F.RENT_BLK, t_cut=-5.0, t_slide=-5.0, slide=150,
                      outlines=[(t_88 - 0.05, F.RENT_BLK + F.ROY_BLK, F.FR_REV_BLK, TEAL)], sfx=False))
    add(Txt("RENT  " + F.RENT_S, dx - 1700, dy + 270, 92, t_lay, rgb=TEAL_DEEP, align="left", track=0.05))
    add(Txt("ROYALTIES  " + F.ROY_S, sbar.x_of(F.RENT_BLK), dy + 270, 92, t_lay, rgb=WOOD_INK, align="left", track=0.05))
    sx_, sy_ = sbar.x_of(F.RENT_BLK + F.ROY_BLK) + ds * F.INIT_BLK / 2, dy + 430 - ds * 0.5
    add(Magnifier(dx + 860, dy - 110, 560, t_init + 0.25, sbar, sx_, sy_, mag=9.0, bubble=72))
    add(Ping(dx + 860, dy - 110, t_88 + 0.05, r=330, rings=2))
    add(Txt("INITIAL FEES", dx - 1700, dy - 440, 120, t_init, rgb=INK, align="left", track=0.06))
    add(Land(dx - 1700, dy - 170, 260, F.FEES["initial"], t_88 - 0.02, fmt=lambda v: F.INIT_S, align="left", rgb=TEAL_DEEP,
             spin_from=t_lay))
    add(LitTxt("ONE-OFF: NEW RESTAURANTS, NEW FRANCHISES", dx - 1700, dy - 40, 92, t_lay, t_init + 0.4, rgb=INK, align="left",
               track=0.05, max_w=1420))
    add(LitTxt("LESS THAN 1/10 OF ONE BLOCK  ·  " + F.INIT_SHARE_FEES_S + " OF THE FEES", dx - 1700, dy + 70, 84, t_lay,
               t_88 + 0.25, rgb=MUTE, align="left", track=0.05, max_w=1420))
    add(Txt(F.UNIT, dx + 1780, dy + 640, 88, t_lay, rgb=MUTE, align="right", track=0.06))
    note("SOURCE: " + F.SRC_K25 + "  ·  INITIAL FEES $88 MILLION", dx - 1740, dy + 745, t_lay, align="left", max_w=2600)
    frame(L(30) + 0.45, dx + 10, dy, SW, SH, rot=0.1, strength=0.28, light=(dx + 700, dy - 100), radius=2700)
    frame(t_88 - 0.3, dx + 18, dy + 5, SW, SH, zoom=Z * 1.018, rot=0.0, strength=0.28, light=(dx - 600, dy - 150), radius=2600)
    frame(E(30) - 0.1, dx + 25, dy + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.28, light=(dx + 200, dy - 100), radius=2900)

    # ================================================================ E  how big is rent: lines 31-32
    ex, ey = ctx.st(2, 4)
    t_lay = L(31) - 0.5
    t_ab, t_63 = W(31, "about"), W(31, "sixty-three")
    t_near, t_4, t_10b = W(32, "nearly"), W(32, "four"), W(32, "ten")
    head("HOW BIG IS RENT?  ·  2025", ex - 1740, ey - 620, t_lay, align="left")
    U = 100.0                                               # one scale: 100 px = $1 billion
    rx0, th = ex - 1500, 130.0
    r1 = add(ScaleRule(rx0, ey - 270, F.FR_REV_BLK * U, F.FR_REV_BLK, t_lay, fill=F.RENT_BLK, fill_t=t_ab - 0.15, thick=th))
    add(Txt("ALL FRANCHISE FEES  ·  " + F.FR_REV_S, rx0, ey - 345, 92, t_lay, rgb=MUTE, align="left", track=0.06))
    add(Txt("RENT  " + F.RENT_S, rx0 + 40, ey - 270 + th - 26, 84, t_ab + 0.4, rgb=(255, 255, 255), align="left", track=0.06))
    add(Land(r1.ux(F.FR_REV_BLK) + 170, ey - 140, 260, 63, t_63 - 0.02, fmt=lambda v: F.RENT_SHARE_FEES_S, align="left",
             rgb=TEAL_DEEP, spin_from=t_lay))
    r2 = add(ScaleRule(rx0, ey + 160, F.REV_BLK * U, F.REV_BLK, t_lay, fill=F.RENT_BLK, fill_t=t_near - 0.15, thick=th,
                       tenths=True, num_size=84))
    add(Txt("ALL REVENUE  ·  " + F.REV_S, rx0, ey + 85, 92, t_lay, rgb=MUTE, align="left", track=0.06))
    add(Txt("RENT  " + F.RENT_S, rx0 + 40, ey + 160 + th - 26, 84, t_near + 0.4, rgb=(255, 255, 255), align="left", track=0.06))
    add(Land(r2.ux(F.REV_BLK) + 120, ey + 290, 260, 39, t_4 - 0.02, fmt=lambda v: F.RENT_SHARE_TOTAL_S, align="left",
             rgb=TEAL_DEEP, spin_from=t_lay))
    xt = r2.ux(F.RENT_BLK)
    add(Arrow((xt, ey + 160 + th + 250), (xt, ey + 160 + th + 30), t_10b - 0.05, dur=0.3, width=14, head=60, rgb=TEAL))
    add(Txt(F.RENT_TENTHS_S + " OF EVERY $10", xt + 40, ey + 160 + th + 300, 100, t_10b + 0.05, rgb=TEAL_DEEP, align="left",
            track=0.05))
    add(Txt("ONE SCALE: 1 TICK = $1 BILLION", ex + 1780, ey - 345, 84, t_lay, rgb=MUTE, align="right", track=0.06))
    note("SOURCE: " + F.SRC_K25 + "  ·  RENT ÷ FEES, RENT ÷ REVENUE", ex - 1740, ey + 745, t_lay, align="left", max_w=3400)
    frame(L(31) + 0.45, ex + 10, ey, SW, SH, rot=0.1, strength=0.28, light=(ex - 600, ey - 250), radius=2700)
    frame(t_63 + 0.3, ex + 15, ey + 5, SW, SH, zoom=Z * 1.014, rot=0.04, strength=0.28, light=(ex - 300, ey - 200), radius=2600)
    frame(L(32) + 0.3, ex + 20, ey + 5, SW, SH, zoom=Z * 1.022, rot=-0.04, strength=0.28, light=(ex - 300, ey + 250), radius=2700)
    frame(E(32) - 0.1, ex + 25, ey + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.28, light=(ex - 100, ey + 250), radius=2800)

    # ================================================================ F  rent vs its own restaurants' sales: lines 33-34
    fx, fy = ctx.st(2, 5)
    t_lay = L(33) - 0.5
    t_top = W(33, "topped")
    t_isnt, t_keep = W(34, "isn't"), W(34, "keep")
    head("RENT VS ITS OWN RESTAURANTS' SALES  ·  2025", fx - 1740, fy - 620, t_lay, align="left")
    px = fx - 200
    bal = add(Balance(px, fy + 600, fy - 470, 1250, t_lay, (F.RENT_BLK, "teal"), (F.CO_BLK, "white2"), s=75, gap=4, drop=950,
                      t_tip=t_top, angle=2.4))
    add(Txt("RENT", fx - 1300, fy - 280, 110, t_lay, rgb=TEAL_DEEP, align="left", track=0.06))
    add(Txt(F.RENT_S, fx - 1300, fy - 60, 200, t_lay, rgb=TEAL_DEEP, align="left", track=0.03))
    add(Txt("+ " + F.RENT_GT_CO_S, fx - 1300, fy + 80, 120, t_top + 0.55, rgb=TEAL_DEEP, align="left", track=0.04))
    add(Txt("ITS OWN RESTAURANTS' SALES", fx + 900, fy - 280, 92, t_lay, rgb=INK, align="right", track=0.05))
    add(Txt(F.CO_REV_S, fx + 900, fy - 60, 200, t_lay, rgb=INK, align="right", track=0.03))
    add(Tag("REVENUE  ≠  PROFIT", px, fy + 170, 110, t_isnt - 0.05, rgb=TEAL, text_rgb=(255, 255, 255)))
    add(Txt("?", fx + 1500, fy + 200, 400, t_keep - 0.05, rgb=TEAL_DEEP))
    note("ONE SCALE: ONE BLOCK = $1 BILLION  ·  SOURCE: " + F.SRC_K25_S, fx + 1780, fy + 745, t_lay, align="right", max_w=2600)
    vx_, vy_ = ctx.along(2, 5)
    add(Arrow((fx - 1500, fy + 760), (fx - 1500 + vx_ * 560, fy + 760), t_keep + 0.1, dur=0.45, width=20, head=85, rgb=TEAL,
              sfx=True))
    frame(L(33) + 0.3, fx + 10, fy, SW, SH, rot=0.1, strength=0.28, light=(fx - 200, fy - 100), radius=3000)
    frame(t_top + 0.8, fx + 15, fy + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(fx - 700, fy), radius=2900)
    frame(L(34) + 0.3, fx + 20, fy + 5, SW, SH, zoom=Z * 1.02, rot=-0.04, strength=0.28, light=(fx - 200, fy + 150), radius=2800)
    frame(t_keep - 0.4, fx + 25, fy + 10, SW, SH, zoom=Z * 1.028, rot=-0.1, strength=0.28, light=(fx + 600, fy + 150), radius=2900)
    # last key 0.15 s BEFORE the line ends: the camera follows the road out into the turn
    frame(E(34) - 0.15, fx - 30, fy + 20, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.28, light=(fx - 900, fy + 300), radius=2900)
