"""Chapter 1  I · WHO RUNS THE RESTAURANTS  (lines 1-21).  Row 1 (y = 0), travelled LEFT -> RIGHT: lots 1A..1F at
x = 0, 5400 ... 27,000.

Lots (ctx.st(1, k), k = 0..5 in visiting order):
    A k=0  lines 1-3    FRAME 0, the hook: $10.4 BILLION (teal) / IN RENT (left, huge) over COLLECTED BY MCDONALD'S IN
                        2025; right: two towers of massing blocks on ONE scale (ONE BLOCK = $1 BILLION): ROYALTIES (six
                        pencil outlines waiting) and RENT (10.4 teal acrylic blocks, $10.4B). All on screen at t = 0
                        (fade_in 0). On "royalties" six basswood blocks drop into the royalties tower and $6.0B lands;
                        a teal dashed level runs from its top to the rent tower and a bracket marks + $4.4B; BURGER
                        COMPANY · OR LANDLORD? (laid out dim) lights on "burger" / "landlord"
    B k=1  lines 4-6    P01 (a McDonald's on its lot, a photo) left; right a RECREATION of the 10-K's 2025 revenue table
                        ($ millions), its rows highlighted in turn on "line by line"; on "ground" a teal dashed property
                        line round the photo's lot and THE SITE · CHAPTER IV; on "fifteen" a teal ticket drops in:
                        ≈ $1,500 A DAY · ONE EXAMPLE RESTAURANT · CHAPTER V (the tease)
    C k=2  lines 7-9    100 tiny restaurant models (ONE MODEL = 1% ≈ 454 RESTAURANTS), pencil outlines on arrival, set
                        down on "forty-five" (45,356 lands); 95.5 turn basswood on "franchised" (≈ 95% FRANCHISED ·
                        43,317); 4.5 light white with a teal ring on "two thousand" (2,039 RUN BY MCDONALD'S)
    D k=3  lines 10-12  P02 (a McDonald's counter, a photo) left, a teal ring round the counter + WHO EMPLOYS THEM? on
                        "work"; right two rows of scale figures (ONE FIGURE = 100,000 PEOPLE): 20 basswood figures stand
                        up on "million" (2,000,000+ AT FRANCHISEES' RESTAURANTS), 1.5 white ones on "hundred" (150,000+
                        MCDONALD'S EMPLOYEES · INCL. OFFICES)
    E k=4  lines 13-17  THREE KINDS OF FRANCHISE: three rows laid out (pale site plates, pencil parcels on one scale);
                        CONVENTIONAL (a model on a TEAL plate = McDonald's land) lights on "Conventional", 22,570 on
                        "twenty-two"; DEVELOPMENTAL LICENSE (basswood plate) 9,675 on "Developmental"; AFFILIATES 11,072
                        on "affiliates"; P03 (Tokyo, a photo) right; on "cut" a teal loop gathers the three plates:
                        ALL THREE: A % OF SALES TO MCDONALD'S
    F k=5  lines 18-21  a field of 139.4 foam massing blocks set down in a wave on "hundred" ($139.4B ALL SALES lands);
                        26.9 of them lift with a teal outline on "twenty-seven" ($26.9B MCDONALD'S REVENUE); 19¢ OF EACH
                        $1 on "nineteen"; a teal ? over the lifted blocks on "where"; the teal arrow out right along
                        the road on "from", into the turn (U1)
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or are static at frame 0. Nothing here may
be added after E(21) + 0.4; scene.py adds the turn (U1, J2).
"""
import kit
from kit import Txt
from engine import Print

from items import (DEPTH, GHOST, INK, MUTE, TEAL, TEAL_DEEP, WOOD_INK, Arrow, BlockTower, BlockWall, Bracket, FigureRow,
                   LitTxt, Loop, Mount, PaperTable, Parcel, Ping, Ring, Rule, ShopGrid, SitePlate, Tape, Ticket)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note, Land = ctx.add, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731

    def photo(key, x, y, w, aspect, t_in, rot):
        h = w / aspect
        add(Mount(x, y, w, h, t_in, rot=rot, pad=40))
        add(Print(key, x, y, w, rot=rot, t_in=t_in, border=0.0, pin=False, sfx=False))
        add(Tape(x, y, w, h, t_in, rot=rot))
        return h

    # ================================================================ A  the hook (frame 0): lines 1-3
    ax, ay = ctx.st(1, 0)
    qx = ax - 1740
    t_roy, t_burg, t_land = W(2, "royalties"), W(3, "burger"), W(3, "landlord")
    add(Txt(F.HOOK_BIG, qx, ay - 300, 300, -1.0, rgb=TEAL_DEEP, align="left", track=0.03))
    add(Txt(F.HOOK_IN, qx, ay + 40, 300, -1.0, align="left", track=0.03))
    add(Txt(F.HOOK_KICK, qx, ay + 190, 110, -1.0, align="left", track=0.05, max_w=1700))
    add(LitTxt("BURGER COMPANY", qx, ay + 400, 130, -1.0, t_burg, rgb=INK, align="left", track=0.04))
    add(LitTxt("·  OR LANDLORD?", qx + tw("BURGER COMPANY", 130) + 40, ay + 400, 130, -1.0, t_land, rgb=TEAL_DEEP,
               align="left", track=0.04))
    # right: the two towers on ONE scale (one block = $1 billion)
    s = 110.0
    gap = 6.0
    base = ay + 520
    xr_, xk_ = ax + 300, ax + 860                      # royalties tower, rent tower (front-face left x)
    step = s + gap
    rent = add(BlockTower(xk_, base, F.RENT_BLK, s, -1.0, mat="teal", fill_t=-1.0, dur=0.01, gap=gap, sfx=False))
    roy = add(BlockTower(xr_, base, F.ROY_BLK, s, -1.0, mat="wood", fill_t=t_roy - 0.05, dur=0.55, gap=gap))
    y_rent_top = rent.top_xy()[1]
    y_roy_top = roy.top_xy()[1]
    add(Txt("RENT", xk_ + s * 0.67, base + 110, 100, -1.0, rgb=TEAL_DEEP, track=0.08))
    add(Txt("ROYALTIES", xr_ + s * 0.67, base + 110, 100, -1.0, rgb=WOOD_INK, track=0.08))
    add(Txt(F.RENT_S, xk_ + s * (1 + DEPTH[0]) + 70, y_rent_top + 140, 190, -1.0, rgb=TEAL_DEEP, align="left", track=0.02))
    add(Land(xr_ + s * 0.67, y_roy_top - 70, 150, F.FEES["royalty"], t_roy + 0.45, fmt=lambda v: F.ROY_S, rgb=WOOD_INK,
             spin_from=-1.0))
    # the gap: a teal dashed level from the royalties' top to the rent tower, a bracket, + $4.4B
    t_gap = t_roy + 0.95
    add(Rule((xr_ + s * 1.2, y_roy_top), (xk_ + s * (1 + DEPTH[0]) + 40, y_roy_top), t_gap, dur=0.35, width=10, rgb=TEAL,
             dash=(30, 20)))
    bx_ = xk_ + s * (1 + DEPTH[0]) + 70
    add(Rule((bx_, y_roy_top), (bx_, y_rent_top + 10), t_gap + 0.25, dur=0.35, width=12, rgb=TEAL))
    add(Rule((bx_ - 30, y_rent_top + 10), (bx_ + 30, y_rent_top + 10), t_gap + 0.55, dur=0.1, width=12, rgb=TEAL))
    add(Txt("+ " + F.B(F.RENT_GT_ROY), bx_ + 60, (y_roy_top + y_rent_top) / 2 + 120, 130, t_gap + 0.5, rgb=TEAL_DEEP,
            align="left", track=0.03))
    add(Txt("ONE BLOCK", xk_ + s * (1 + DEPTH[0]) + 90, base - 110, 92, -1.0, rgb=MUTE, align="left", track=0.06))
    add(Txt("= $1 BILLION", xk_ + s * (1 + DEPTH[0]) + 90, base - 10, 92, -1.0, rgb=MUTE, align="left", track=0.06))
    note("SOURCE: " + F.SRC_K25 + "  ·  RENT AND ROYALTIES PAID BY ITS FRANCHISEES", qx, ay + 745, -1.0, align="left",
         max_w=3480)
    # camera: a tight, nearly still hold at frame 0 (the thumbnail's frame); the lamp walks number -> towers -> question
    zt = 0.95
    frame(0.0, ax - 10, ay - 10, 3600, 1500, zoom=zt, rot=-0.1, strength=0.22, radius=3300)
    frame(0.8, ax - 10, ay - 10, 3600, 1500, zoom=zt * 0.999, rot=-0.1, strength=0.22, radius=3300)
    frame(t_roy + 0.3, ax - 6, ay - 8, 3600, 1500, zoom=zt * 0.996, rot=-0.06, strength=0.24, radius=3000,
          light=(ax + 900, ay - 200))
    frame(t_burg + 0.2, ax - 2, ay - 4, 3600, 1500, zoom=zt * 0.993, rot=0.0, strength=0.24, radius=3100,
          light=(ax - 500, ay + 200))
    frame(E(3) - 0.1, ax + 20, ay + 5, SW, SH, zoom=zt * 0.985, rot=0.12, strength=0.24, radius=3100, light=(ax, ay + 100))

    # ================================================================ B  the annual report, the ground, the tease: lines 4-6
    bx, by = ctx.st(1, 1)
    t_lay = L(4) - 0.5
    t_line, t_gr, t_15 = W(4, "line by"), W(5, "ground"), W(6, "fifteen")
    pw = 1500
    px_, py_ = bx - 1780 + 60 + pw / 2, by - 90
    ph = photo("P01", px_, py_, pw, 1024 / 768, t_lay, -0.8)
    note("PHOTO: A MCDONALD'S AND ITS LOT (ILLUSTRATIVE)", bx - 1740, by + 590, t_lay, align="left", max_w=1500)
    # on "ground": a teal dashed property line round the lot in the photo (its lower part: the building, the parking lot)
    add(Loop(px_ - pw * 0.49, py_ - ph * 0.02, px_ + pw * 0.49, py_ + ph * 0.48, t_gr - 0.05, radii=(60, 60, 60, 60),
             width=16, rgb=TEAL, dur=0.6, dash=(46, 26)))
    tag = kit.Tag("THE SITE  ·  CHAPTER IV", 0, 0, 84, t_gr + 0.25, rgb=TEAL, text_rgb=(255, 255, 255))
    tag.x = px_ - pw * 0.49 + 30 + tag.width(res) / 2
    tag.y = py_ - ph * 0.02 - 60
    add(tag)
    rows = [("RENTS", F.N(F.FEES["rent"]), False), ("ROYALTIES", F.N(F.FEES["royalty"]), False),
            ("INITIAL FEES", F.N(F.FEES["initial"]), False), ("FRANCHISED RESTAURANTS", F.N(F.REV["franchised"]), True),
            ("COMPANY-OPERATED SALES", F.N(F.REV["company"]), False), ("OTHER REVENUES", F.N(F.REV["other"]), False),
            ("TOTAL REVENUES", F.N(F.REV["total"]), True)]
    # the highlight sweeps down the table and passes (each row fades again just after it lit); only RENTS stays
    hl = [(t_line - 0.1 + 0.12 * i, i) + (() if i == 0 else (t_line - 0.1 + 0.12 * i + 0.28,)) for i in range(len(rows))]
    add(PaperTable(bx + 960, by - 770, 1560, t_lay, "FROM THE 10-K FOR 2025  ·  " + F.RECREATION,
                   "REVENUES, $ MILLIONS  ·  MCDONALD'S CORPORATION", rows, row_h=116, size=74, hl=hl, rot=0.6))
    add(Ticket(bx + 980, by + 590, 1360, 300, t_15 - 0.05, F.TEASE_DAY_S, "ONE EXAMPLE RESTAURANT  ·  CHAPTER V", rot=-2.5))
    frame(L(4) + 0.45, bx + 10, by, SW, SH, rot=0.1, strength=0.28, light=(bx + 900, by - 100), radius=2600)
    frame(t_line + 0.6, bx + 15, by + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(bx + 900, by), radius=2500)
    frame(L(5) + 0.3, bx + 20, by + 5, SW, SH, zoom=Z * 1.02, rot=-0.05, strength=0.28, light=(bx - 900, by + 100), radius=2600)
    frame(L(6) + 0.2, bx + 25, by + 10, SW, SH, zoom=Z * 1.028, rot=-0.1, strength=0.28, light=(bx - 200, by + 300), radius=2700)
    frame(E(6) - 0.1, bx + 30, by + 10, SW, SH, zoom=Z * 1.035, rot=-0.14, strength=0.28, light=(bx, by + 200), radius=2800)

    # ================================================================ C  45,356 restaurants: lines 7-9
    cx, cy = ctx.st(1, 2)
    t_lay = L(7) - 0.5
    t_45, t_fr, t_2k = W(7, "forty"), W(8, "franchised"), W(9, "two thousand")
    head("MCDONALD'S RESTAURANTS  ·  YEAR-END 2025", cx - 1740, cy - 620, t_lay, align="left")
    sgs = 118.0
    grid = add(ShopGrid(cx - 1720, cy + 450, 100, 10, sgs, t_lay, pitch=160, row_pitch=70,
                        fills=[(t_lay, 0, 100, "ghost", 0.0), (t_45 - 0.05, 0, 100, "dim", 0.7),
                               (t_fr - 0.05, F.CO_MODELS, 100, "wood", 0.6), (t_2k - 0.05, 0, F.CO_MODELS, "ring", 0.2)]))
    note("ONE MODEL = 1% ≈ 454 RESTAURANTS", cx - 1740, cy + 640, t_lay,
         align="left", max_w=1900)
    vx = cx + 330
    add(Land(vx, cy - 330, 260, F.UNITS_TOTAL, t_45 - 0.02, fmt=lambda v: F.UNITS_TOTAL_S, align="left", spin_from=t_lay))
    add(LitTxt("RESTAURANTS  ·  YEAR-END 2025", vx, cy - 215, 92, t_lay, t_45 + 0.1, rgb=INK, align="left", track=0.06))
    add(Land(vx, cy + 50, 190, 95, t_fr - 0.02, fmt=lambda v: F.FR_SHARE_S + " FRANCHISED", align="left", rgb=WOOD_INK,
             spin_from=t_lay, max_w=1430))
    add(LitTxt(F.FR_UNITS_S + " RUN BY FRANCHISEES AND PARTNERS", vx, cy + 150, 84, t_lay, t_fr + 0.1, rgb=MUTE,
               align="left", track=0.05, max_w=1430))
    add(Land(vx, cy + 400, 190, F.UNITS["company"], t_2k - 0.02, fmt=lambda v: F.CO_UNITS_S, align="left", rgb=TEAL_DEEP,
             spin_from=t_lay))
    add(LitTxt("RUN BY MCDONALD'S", vx + tw(F.CO_UNITS_S, 190, 0.04) + 50, cy + 390, 110, t_lay, t_2k + 0.1, rgb=INK,
               align="left", track=0.05))
    note("SOURCE: " + F.SRC_K25_S + "  ·  RESTAURANTS AT YEAR END", cx - 1740, cy + 745, t_lay, align="left", max_w=3480)
    frame(L(7) + 0.45, cx + 10, cy, SW, SH, rot=0.1, strength=0.28, light=(cx - 600, cy), radius=2700)
    frame(t_45 + 0.3, cx + 15, cy + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(cx + 200, cy - 200), radius=2600)
    frame(L(8) + 0.3, cx + 20, cy + 5, SW, SH, zoom=Z * 1.02, rot=-0.05, strength=0.28, light=(cx - 400, cy + 100), radius=2700)
    frame(t_2k + 0.2, cx + 25, cy + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.28, light=(cx + 300, cy + 300), radius=2700)
    frame(E(9) - 0.1, cx + 30, cy + 10, SW, SH, zoom=Z * 1.035, rot=-0.14, strength=0.28, light=(cx, cy + 100), radius=2800)

    # ================================================================ D  who works there: lines 10-12
    dx, dy = ctx.st(1, 3)
    t_lay = L(10) - 0.5
    t_wk, t_2m, t_150 = W(10, "work"), W(11, "million"), W(12, "hundred")
    pw = 1420
    px_, py_ = dx - 1780 + 60 + pw / 2, dy - 90
    ph = photo("P02", px_, py_, pw, 1024 / 768, t_lay, 0.7)
    note("PHOTO: A MCDONALD'S COUNTER (ILLUSTRATIVE)", dx - 1740, dy + 590, t_lay, align="left", max_w=1460)
    add(Ring(px_ - pw * 0.03, py_ + ph * 0.03, 300, t_wk - 0.05, width=14, rgb=TEAL, dur=0.5, ry=190))
    vx = dx + 220
    add(Txt("WHO EMPLOYS THEM?", vx, dy - 620, 110, t_wk + 0.05, rgb=TEAL_DEEP, align="left", track=0.06))
    add(Land(vx, dy - 400, 170, F.FR_WORKERS, t_2m - 0.02, fmt=lambda v: F.FR_WORKERS_S, align="left", rgb=WOOD_INK,
             spin_from=t_lay))
    add(LitTxt("AT FRANCHISEES' RESTAURANTS", vx + tw(F.FR_WORKERS_S, 170, 0.04) + 50, dy - 405, 92, t_lay, t_2m + 0.1,
               rgb=INK, align="left", track=0.05, max_w=1560 - tw(F.FR_WORKERS_S, 170, 0.04) - 50))
    fh = 250.0
    add(FigureRow(vx + 40, dy - 80, F.FR_FIG, fh, t_lay, mat="wood", stand_t=t_2m - 0.05, dur=0.8, pitch=76))
    add(Land(vx, dy + 160, 150, F.EMPLOYEES, t_150 - 0.02, fmt=lambda v: F.EMPLOYEES_S, align="left", spin_from=t_lay))
    add(LitTxt("MCDONALD'S EMPLOYEES  ·  INCL. OFFICES", vx + tw(F.EMPLOYEES_S, 150, 0.04) + 50, dy + 155, 92, t_lay,
               t_150 + 0.1, rgb=INK, align="left", track=0.05, max_w=1560 - tw(F.EMPLOYEES_S, 150, 0.04) - 50))
    add(FigureRow(vx + 40, dy + 470, F.CO_FIG, fh, t_lay, mat="white", stand_t=t_150 - 0.05, dur=0.3, pitch=76))
    add(Txt("ONE FIGURE = 100,000 PEOPLE", dx + 1780, dy + 640, 88, t_lay, rgb=MUTE, align="right", track=0.06))
    note("SOURCE: " + F.SRC_K25_S + "  ·  BOTH 'OVER' IN THE 10-K", dx + 1780, dy + 745, t_lay, align="right", max_w=1700)
    frame(L(10) + 0.45, dx + 10, dy, SW, SH, rot=0.1, strength=0.28, light=(dx - 800, dy - 100), radius=2700)
    frame(t_wk + 0.3, dx + 15, dy + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(dx - 600, dy - 100), radius=2600)
    frame(L(11) + 0.3, dx + 20, dy + 5, SW, SH, zoom=Z * 1.02, rot=-0.05, strength=0.28, light=(dx + 900, dy - 250), radius=2600)
    frame(t_150 + 0.2, dx + 25, dy + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.28, light=(dx + 800, dy + 250), radius=2700)
    frame(E(12) - 0.1, dx + 30, dy + 10, SW, SH, zoom=Z * 1.035, rot=-0.14, strength=0.28, light=(dx + 400, dy + 100), radius=2800)

    # ================================================================ E  three kinds of franchise: lines 13-17
    ex, ey = ctx.st(1, 4)
    t_lay = L(13) - 0.5
    t_3, t_conv, t_22 = W(13, "three"), W(14, "Conventional"), W(14, "twenty-two")
    t_dev, t_aff, t_cut = W(15, "Developmental"), W(16, "affiliates"), W(17, "cut")
    head("THREE KINDS OF FRANCHISE  ·  YEAR-END 2025", ex - 1740, ey - 620, t_lay, align="left")
    pw = 1120
    px_, py_ = ex + 1780 - 50 - pw / 2, ey - 120
    ph = photo("P03", px_, py_, pw, 1024 / 768, t_lay, 0.9)
    note("PHOTO: A MCDONALD'S IN TOKYO (ILLUSTRATIVE)", px_ - pw / 2, py_ + ph / 2 + 120, t_lay, align="left", max_w=1150)
    scale = 1450.0 / F.UNITS["conventional"]           # one scale: px per restaurant
    kinds = [("CONVENTIONAL", F.CONV_S, F.UNITS["conventional"], "teal", "SITE: MCDONALD'S  ·  PAYS RENT + ROYALTY", t_conv, t_22),
             ("DEVELOPMENTAL LICENSE", F.DEV_S, F.UNITS["developmental"], "wood", "OWN SITE  ·  MAINLY ROYALTY", t_dev, t_dev + 0.35),
             ("AFFILIATES", F.AFF_S, F.UNITS["affiliate"], "wood", "MOSTLY CHINA, JAPAN  ·  MAINLY ROYALTY", t_aff, t_aff + 0.3)]
    lx = ex - 1270
    for j, (lab, num, cnt, mat, sub, t_l, t_n) in enumerate(kinds):
        y0 = ey - 440 + j * 350
        add(SitePlate(ex - 1745, y0 + 110, 300, t_lay, mat=mat, lit_t=t_l - 0.05))
        add(LitTxt(lab, lx, y0, 112, t_lay, t_l, rgb=TEAL_DEEP if mat == "teal" else WOOD_INK, align="left", track=0.05))
        add(Land(lx + 1450 + 40, y0, 130, cnt, t_n - 0.02, fmt=(lambda n_: (lambda v: n_))(num), align="right",
                 rgb=INK, spin_from=t_lay))
        add(Parcel(lx, y0 + 100, cnt * scale, 46, t_lay, mat=mat, grow_t=t_n - 0.05, dur=0.45))
        add(LitTxt(sub, lx, y0 + 215, 84, t_lay, t_l + 0.15, rgb=MUTE, align="left", track=0.05, max_w=1500))
    add(Loop(ex - 1785, ey - 570, ex - 1335, ey + 430, t_cut - 0.05, radii=(80, 80, 80, 80), width=16, rgb=TEAL,
             dur=0.5))
    add(Txt("ALL THREE: A % OF SALES TO MCDONALD'S", ex - 1740, ey + 600, 100, t_cut + 0.2, rgb=TEAL_DEEP, align="left",
            track=0.05, max_w=2200))
    note("SOURCE: " + F.SRC_K25_S + "  ·  ONE SCALE: RESTAURANTS PER KIND", ex - 1740, ey + 745, t_lay, align="left", max_w=2200)
    frame(L(13) + 0.45, ex + 10, ey, SW, SH, rot=0.1, strength=0.28, light=(ex - 400, ey - 200), radius=2800)
    frame(t_conv + 0.2, ex + 15, ey + 5, SW, SH, zoom=Z * 1.01, rot=0.05, strength=0.28, light=(ex - 700, ey - 350), radius=2600)
    frame(L(15) + 0.3, ex + 20, ey + 5, SW, SH, zoom=Z * 1.018, rot=-0.02, strength=0.28, light=(ex - 700, ey - 50), radius=2600)
    frame(L(16) + 0.3, ex + 25, ey + 10, SW, SH, zoom=Z * 1.026, rot=-0.08, strength=0.28, light=(ex + 300, ey + 100), radius=2800)
    frame(t_cut + 0.2, ex + 30, ey + 10, SW, SH, zoom=Z * 1.032, rot=-0.12, strength=0.28, light=(ex - 600, ey + 200), radius=2900)
    frame(E(17) - 0.1, ex + 35, ey + 10, SW, SH, zoom=Z * 1.036, rot=-0.14, strength=0.28, light=(ex - 400, ey + 100), radius=2900)

    # ================================================================ F  $139 billion spent, $26.9 billion kept: lines 18-21
    fx, fy = ctx.st(1, 5)
    t_lay = L(18) - 0.5
    t_139, t_27, t_19 = W(18, "hundred"), W(19, "twenty-seven"), W(20, "nineteen")
    t_wh, t_from = W(21, "where"), W(21, "from")
    head("ALL SALES, ALL 45,356 RESTAURANTS  ·  2025", fx - 1740, fy - 620, t_lay, align="left")
    bs = 96.0
    field = add(BlockWall(fx - 1700, fy + 530, F.SYS_BLK, 15, bs, t_lay, rise_t=t_139 - 0.05, rise_dur=0.8, mat="foam", dim_a=0.7, gap=10,
                          lits=[(t_27 - 0.05, 0, F.RENT_BLK, "lit:teal"),
                                (t_27 + 0.05, F.RENT_BLK, F.RENT_BLK + F.ROY_BLK + F.INIT_BLK, "lit:wood"),
                                (t_27 + 0.15, F.FR_REV_BLK, F.FR_REV_BLK + F.CO_BLK, "lit:white"),
                                (t_27 + 0.25, F.FR_REV_BLK + F.CO_BLK, F.REV_BLK, "lit:grey"),
                                (t_27 + 0.15, F.REV_BLK, 200, "dim")]))
    vx = fx + 960
    add(Land(vx, fy - 360, 210, F.systemwide, t_139 - 0.02, fmt=lambda v: F.SYS_S, align="left", spin_from=t_lay))
    add(LitTxt("ALL SALES", vx, fy - 255, 92, t_lay, t_139 + 0.1, rgb=INK, align="left", track=0.08))
    add(Land(vx, fy + 30, 210, F.REV["total"], t_27 - 0.02, fmt=lambda v: F.REV_S, align="left", rgb=TEAL_DEEP,
             spin_from=t_lay))
    add(LitTxt("MCDONALD'S REVENUE", vx, fy + 135, 92, t_lay, t_27 + 0.1, rgb=INK, align="left", track=0.06))
    add(Land(vx, fy + 420, 200, 19, t_19 - 0.02, fmt=lambda v: F.CENTS_S, align="left", rgb=TEAL_DEEP, spin_from=t_lay))
    add(LitTxt("OF EACH $1 SPENT", vx + tw(F.CENTS_S, 200, 0.04) + 40, fy + 405, 92, t_lay, t_19 + 0.1, rgb=INK,
               align="left", track=0.06))
    add(Txt("?", field.right_x() + 230, fy + 420, 330, t_wh - 0.05, rgb=TEAL_DEEP))
    add(Txt(F.UNIT, fx - 1740, fy + 640, 88, t_lay, rgb=MUTE, align="left", track=0.06))
    note("SOURCE: " + F.SRC_K25_S + "  ·  " + F.SYS_NOTE, fx - 1740, fy + 745, t_lay, align="left", max_w=3480)
    vx_, vy_ = ctx.along(1, 5)
    add(Arrow((fx + 1500, fy + 760), (fx + 1500 + vx_ * 560, fy + 760), t_from + 0.05, dur=0.45, width=20, head=85,
              rgb=TEAL, sfx=True))
    frame(L(18) + 0.45, fx + 10, fy, SW, SH, rot=0.1, strength=0.28, light=(fx - 400, fy), radius=2900)
    frame(t_139 + 0.4, fx + 15, fy + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(fx - 500, fy - 100), radius=2800)
    frame(L(19) + 0.3, fx + 20, fy + 5, SW, SH, zoom=Z * 1.02, rot=-0.05, strength=0.28, light=(fx - 600, fy + 100), radius=2700)
    frame(L(20) + 0.2, fx + 25, fy + 10, SW, SH, zoom=Z * 1.028, rot=-0.1, strength=0.28, light=(fx + 900, fy + 250), radius=2700)
    frame(L(21) + 0.2, fx + 30, fy + 10, SW, SH, zoom=Z * 1.032, rot=-0.12, strength=0.28, light=(fx - 600, fy - 100), radius=2800)
    # last key 0.15 s BEFORE the line ends: the camera follows the road out into the turn
    frame(E(21) - 0.15, fx + 60, fy + 20, SW, SH, zoom=Z * 1.032, rot=0.0, strength=0.28, light=(fx + 900, fy + 300), radius=2900)
