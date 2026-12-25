"""Chapter 3  III · WHAT IT KEEPS  (lines 35-51).  Row 3 (y = 5,400), travelled LEFT -> RIGHT: lots 3A..3F at
x = 0, 5,400 ... 27,000.

Lots (ctx.st(3, k), k = 0..5 in visiting order):
    A k=0  lines 35-37  A MODEL TOWER CRANE: its own restaurants' sales as one tower of 9.7 white foam blocks ($9.7B on
                        "nine"); the crane's hook lifts FOOD & PAPER (3.0 blocks off the top) on "Minus" and sets them
                        down to the side (−$3.0B on "three"), then STAFF (−$2.9B on "two"); pencil outlines stay where
                        they stood
    B k=1  lines 38-40  A RECREATION of the 10-K's lines for the restaurants it runs ($ millions; food and staff already
                        marked, occupancy marked on "two", the margin on "one"); the tower as 3A left it (outlines); the
                        OCCUPANCY & OTHER blocks lift off on "Minus" (−$2.4B on "point"); LEFT $1.4B · 14.7% on "one" (a
                        teal loop round what stays); ≈ 15¢ OF EACH $1 OF SALES on "fifteen"
    C k=2  lines 41-43  P04 (a burger in its box) with a teal ring on "burger"; the thin slab (LEFT $1.4B OF $9.7B) flashes
                        teal on "thin"; three grey-card weights drop onto it on "war", "wages", "beef" and press it
                        thinner; a teal pulse runs along it on "here"; 'U.S. COMPANY-OPERATED MARGINS' (the filing's own
                        term): 2024 $417M, 2025 $360M as two slabs on one scale, grown on "year"; −14% on "fourteen"
    D k=3  lines 44-46  the franchise side: the 16.5 fee blocks as a wall (basswood royalties under teal rent); $16.5B on
                        "sixteen"; the 2.6 blocks of occupancy lift off the top on "two" (−$2.6B · OCCUPANCY: LEASES,
                        DEPRECIATION), outlines left; KITCHEN COSTS: NONE ON ITS SIDE: a food icon struck through on
                        "food", a crew figure on "crew"; THE FRANCHISEES PAY THEIR OWN FOOD AND CREW
    E k=4  lines 47-48  TWO ACRYLIC COLUMNS on one scale (each = $1 of its own revenue): RUN BY MCDONALD'S filled 15 %
                        (white foam: $1.4B of $9.7B); FRANCHISED fills to 84 % (basswood) on "thirteen", $13.9B lands
                        then, 84% on "eighty-four"; on "Same" the same plain restaurant model drops onto both columns;
                        teal pings at both levels on "different"
    F k=5  lines 49-51  TWO 100 % BARS: REVENUE $26.9B (FROM FRANCHISEES 62% on "sixty-two", ITS OWN RESTAURANTS 36%,
                        OTHER) and RESTAURANT MARGIN $15.4B (≈ 90% on "ninety", a teal loop; ≈ 9%); the 10-K's own words;
                        MARGIN NOTE; a teal ? on "question"; a restaurant on a teal site plate lights on "rent"; the teal
                        arrow out RIGHT along the road, into the turn (U3)
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or are static. Nothing here is keyed after
E(51) + 0.4; scene.py adds the turn (U3, J4).
"""
import math

import kit
from kit import Txt
from engine import Print
from items import (INK, MUTE, TEAL, TEAL_DEEP, WOOD_INK, Arrow, BlockWall, Column, CostStack, LitTxt, Loop, Mount,
                   PaperTable, Parcel, Ping, Ring, SitePlate, SortBlocks, Squeeze, StackBar, StruckIcon, Tape)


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

    # the tower of its own restaurants' sales (3A, 3B): one block = $1 billion, 70 px, one column
    ts_, tg_ = 100.0, 5.0
    tp_ = ts_ + tg_

    def bottom(base, u):
        """the y of position u (in blocks) inside a one-column tower standing on `base`"""
        i = math.floor(u + 1e-9)
        return base - i * tp_ - (u - i) * ts_

    # ================================================================ A  a crane takes the costs off: lines 35-37
    ax, ay = ctx.st(3, 0)
    t_lay = L(35) - 0.6
    t_97 = W(35, "nine")
    t_m1, t_3 = W(36, "Minus"), W(36, "three")
    t_m2, t_29 = W(37, "Minus"), W(37, "two")
    tx0, base = ax - 1100, ay + 530
    xf_, xs_ = ax - 420, ax + 400                           # where food & paper and staff are set down
    lifts = [(t_m1, F.CO_FOOD_AT, F.CO_TOP, xf_ - tx0, base - bottom(base, F.CO_FOOD_AT), False),
             (t_m2, F.CO_STAFF_AT, F.CO_FOOD_AT, xs_ - tx0, base - bottom(base, F.CO_STAFF_AT), False)]
    crane = dict(mast_x=ax + 1400, jib_y=ay - 730, x0=ax - 1500, x1=ax + 1760, cw_x=ax + 1640, base=ay + 530)
    add(CostStack(tx0, base, F.CO_BLK, 1, ts_, t_lay, [("white2", 0.0, F.CO_BLK)], lifts=lifts, gap=tg_, crane=crane,
                  dur=1.1, lift=90))
    add(Txt("ITS OWN 2,039", ax - 1740, ay - 460, 100, t_lay, rgb=MUTE, align="left", track=0.07))
    add(Txt("RESTAURANTS", ax - 1740, ay - 350, 100, t_lay, rgb=MUTE, align="left", track=0.07))
    add(Land(ax - 1740, ay - 60, 220, F.REV["company"], t_97 - 0.02, fmt=lambda v: F.CO_REV_S, align="left", spin_from=t_lay))
    add(LitTxt("SALES  ·  2025", ax - 1740, ay + 60, 100, t_lay, t_97 + 0.1, rgb=INK, align="left", track=0.06))
    for (xd, t_v, val, lab) in ((xf_, t_3, F.CO_FOOD_S, "FOOD & PAPER"), (xs_, t_29, F.CO_STAFF_S, "STAFF")):
        add(Land(xd + 200, ay + 380, 150, 1.0, t_v - 0.02, fmt=(lambda s__: (lambda v: "−" + s__))(val), align="left",
                 spin_from=t_lay))
        add(LitTxt(lab, xd + 200, ay + 485, 92, t_lay, t_v, rgb=INK, align="left", track=0.05))
    add(Txt(F.UNIT, ax - 1740, ay + 640, 88, t_lay, rgb=MUTE, align="left", track=0.06))
    note("SOURCE: " + F.SRC_K25 + "  ·  COMPANY-OPERATED RESTAURANTS", ax - 1740, ay + 745, t_lay, align="left", max_w=3000)
    frame(L(35) + 0.5, ax + 10, ay, SW, SH, rot=0.1, strength=0.28, light=(ax - 1100, ay), radius=2800)
    frame(t_97 + 0.4, ax + 15, ay + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(ax - 900, ay - 50), radius=2700)
    frame(L(36) + 0.5, ax + 20, ay + 5, SW, SH, zoom=Z * 1.02, rot=-0.02, strength=0.28, light=(ax - 500, ay), radius=2800)
    frame(L(37) + 0.4, ax + 25, ay + 10, SW, SH, zoom=Z * 1.028, rot=-0.08, strength=0.28, light=(ax, ay + 50), radius=2800)
    frame(E(37) - 0.1, ax + 30, ay + 10, SW, SH, zoom=Z * 1.034, rot=-0.12, strength=0.28, light=(ax + 300, ay + 100), radius=2900)

    # ================================================================ B  occupancy off, what is left: lines 38-40
    bx, by = ctx.st(3, 1)
    t_lay = L(38) - 0.5
    t_m3, t_24 = W(38, "Minus"), W(38, "point")
    t_14, t_15 = W(39, "one"), W(40, "fifteen")
    rows = [("SALES", F.N(F.REV["company"]), True), ("FOOD & PAPER", "−" + F.N(F.CO_COSTS["food"]), False),
            ("PAYROLL & BENEFITS", "−" + F.N(F.CO_COSTS["payroll"]), False),
            ("OCCUPANCY & OTHER", "−" + F.N(F.CO_COSTS["occupancy"]), False),
            ("RESTAURANT MARGIN", F.N(F.CO_MARGIN), True)]
    hl = [(t_lay, 1, t_24 - 0.15), (t_lay, 2, t_24 - 0.15), (W(38, "two") - 0.05, 3), (t_14 - 0.05, 4)]
    add(PaperTable(bx - 930, by - 690, 1540, t_lay, "FROM THE 10-K FOR 2025  ·  " + F.RECREATION,
                   "RESTAURANTS RUN BY MCDONALD'S  ·  $ MILLIONS", rows, row_h=112, size=72, hl=hl, rot=-0.5))
    tx0, base = bx + 150, by + 530
    xo_ = bx + 700
    lifts = [(-10.0, F.CO_FOOD_AT, F.CO_TOP, 0.0, -200.0, True), (-10.0, F.CO_STAFF_AT, F.CO_FOOD_AT, 0.0, -200.0, True),
             (t_m3 + 0.05, F.CO_OCC_AT, F.CO_STAFF_AT, xo_ - tx0, base - bottom(base, F.CO_OCC_AT), False)]
    tower = add(CostStack(tx0, base, F.CO_BLK, 1, ts_, t_lay, [("white2", 0.0, F.CO_BLK)], lifts=lifts, gap=tg_, dur=1.0,
                          lift=130))
    add(Land(xo_ + 200, by + 380, 150, 1.0, t_24 - 0.02, fmt=lambda v: "−" + F.CO_OCC_S, align="left", spin_from=t_lay))
    add(LitTxt("OCCUPANCY & OTHER", xo_ + 200, by + 485, 92, t_lay, t_24, rgb=INK, align="left", track=0.05))
    lx = bx + 500
    add(LitTxt("LEFT", lx, by - 470, 110, t_lay, t_14 - 0.1, rgb=INK, align="left", track=0.08))
    add(Land(lx, by - 240, 240, F.CO_MARGIN, t_14 - 0.02, fmt=lambda v: F.CO_MARGIN_S, align="left", rgb=TEAL_DEEP,
             spin_from=t_lay))
    w14 = tw(F.CO_MARGIN_S, 240, 0.03)
    add(Land(lx + w14 + 50, by - 240, 150, 14.7, t_14 + 0.15, fmt=lambda v: "· " + F.CO_MARGIN_PCT_S, align="left",
             spin_from=t_lay))
    add(Land(lx, by - 40, 170, 15, t_15 - 0.02, fmt=lambda v: F.CO_CENTS_S, align="left", rgb=TEAL_DEEP, spin_from=t_lay))
    add(LitTxt("OF EACH $1 OF SALES", lx + tw(F.CO_CENTS_S, 170, 0.03) + 45, by - 45, 92, t_lay, t_15 + 0.1, rgb=INK,
               align="left", track=0.05))
    ytop = tower.top_y(0.0, F.CO_OCC_AT)
    add(Loop(tx0 - 35, ytop - 30, tx0 + ts_ * 1.34 + 35, base + 30, t_14 + 0.1, radii=(40, 40, 40, 40), width=14, rgb=TEAL,
             dur=0.4))
    note(F.CO_ROUND_NOTE, bx - 1740, by + 640, t_lay, align="left", max_w=3400)
    note(F.MARGIN_NOTE_NP, bx - 1740, by + 745, t_lay, align="left", max_w=3400)
    frame(L(38) + 0.3, bx + 10, by, SW, SH, rot=0.1, strength=0.28, light=(bx + 300, by + 100), radius=2800)
    frame(t_24 + 0.8, bx + 15, by + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(bx - 400, by + 50), radius=2800)
    frame(L(39) + 0.3, bx + 20, by + 5, SW, SH, zoom=Z * 1.02, rot=-0.02, strength=0.28, light=(bx + 700, by - 200), radius=2600)
    frame(L(40) + 0.2, bx + 25, by + 10, SW, SH, zoom=Z * 1.028, rot=-0.08, strength=0.28, light=(bx + 900, by - 50), radius=2700)
    frame(E(40) - 0.1, bx + 30, by + 10, SW, SH, zoom=Z * 1.034, rot=-0.12, strength=0.28, light=(bx + 600, by), radius=2800)

    # ================================================================ C  the thin part, under pressure: lines 41-43
    cx, cy = ctx.st(3, 2)
    t_lay = L(41) - 0.5
    t_burg, t_thin = W(41, "burger"), W(41, "thin")
    t_war, t_wag, t_beef, t_here = W(42, "war"), W(42, "wages"), W(42, "beef"), W(42, "here")
    t_yr, t_14p = W(43, "year"), W(43, "fourteen")
    pw = 1250
    px_, py_ = cx - 1780 + 60 + pw / 2, cy - 150
    ph = photo("P04", px_, py_, pw, 1024 / 683, t_lay, -0.7)
    add(Ring(px_, py_ - ph * 0.03, 430, t_burg - 0.05, width=14, rgb=TEAL, dur=0.5, ry=290))
    sx0, sy0, sl = cx - 300, cy - 30, 1450.0
    wts = [("PRICE WAR", sx0 + 235, 450, 240, t_war - 0.05), ("WAGES", sx0 + 725, 450, 240, t_wag - 0.05),
           ("BEEF", sx0 + 1215, 450, 240, t_beef - 0.05)]
    add(Squeeze(sx0, sy0, sl, 80, t_lay, wts, ping_t=t_here - 0.1, label_size=100, lit_t=t_thin - 0.05))
    add(Txt("LEFT: " + F.CO_MARGIN_S + " OF " + F.CO_REV_S + "  ·  " + F.CO_MARGIN_PCT_S, sx0, cy + 100, 92, t_lay, rgb=INK,
            align="left", track=0.05))
    add(Txt("'U.S. COMPANY-OPERATED MARGINS'", cx - 350, cy + 270, 92, t_lay, rgb=MUTE, align="left", track=0.06))
    k_ = 1100.0 / F.US_CO_MARGIN[2024]                     # one scale: px per $ million
    for (yr, yy, tg) in ((2024, cy + 400, t_yr - 0.05), (2025, cy + 520, t_yr + 0.2)):
        ln = F.US_CO_MARGIN[yr] * k_
        add(Txt(str(yr), cx - 350, yy, 92, t_lay, rgb=INK, align="left", track=0.05))
        add(Parcel(cx - 150, yy, ln, 46, t_lay, mat="white2", grow_t=tg, dur=0.5))
        add(LitTxt(F.US_CO_M_S[yr], cx - 150 + ln + 90, yy, 92, t_lay, tg + 0.3, rgb=INK, align="left", track=0.05))
    add(Land(cx + 1400, cy + 520, 190, -14, t_14p - 0.02, fmt=lambda v: F.US_CO_DROP_S, align="left", rgb=TEAL_DEEP,
             spin_from=t_lay))
    note("PHOTO: A BURGER IN ITS BOX (ILLUSTRATIVE)", cx - 1740, cy + 640, t_lay, align="left", max_w=1700)
    note(F.MARGIN_NOTE_NP + "  ·  " + F.SRC_K25_S + " (2024 VS 2025)", cx - 1740, cy + 745, t_lay, align="left", max_w=3450)
    frame(L(41) + 0.45, cx + 10, cy, SW, SH, rot=0.1, strength=0.28, light=(cx - 1100, cy - 150), radius=2600)
    frame(t_thin + 0.2, cx + 15, cy + 5, SW, SH, zoom=Z * 1.01, rot=0.05, strength=0.28, light=(cx + 200, cy - 100), radius=2700)
    frame(L(42) + 0.4, cx + 20, cy + 5, SW, SH, zoom=Z * 1.018, rot=0.0, strength=0.28, light=(cx + 400, cy - 150), radius=2700)
    frame(t_here + 0.2, cx + 25, cy + 10, SW, SH, zoom=Z * 1.024, rot=-0.05, strength=0.28, light=(cx + 450, cy - 50), radius=2800)
    frame(t_14p + 0.2, cx + 30, cy + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.28, light=(cx + 600, cy + 400), radius=2700)
    frame(E(43) - 0.1, cx + 35, cy + 10, SW, SH, zoom=Z * 1.036, rot=-0.14, strength=0.28, light=(cx + 300, cy + 250), radius=2900)

    # ================================================================ D  the franchise side: lines 44-46
    dx, dy = ctx.st(3, 3)
    t_lay = L(44) - 0.5
    t_165 = W(44, "sixteen")
    t_26 = W(45, "two")
    t_food, t_crew = W(46, "food"), W(46, "crew")
    head("WHAT THE FEES COST MCDONALD'S  ·  2025", dx - 1740, dy - 620, t_lay, align="left")
    ds, dg = 130.0, 10.0                                    # the same pile as lot 2A (5 a row), rent on top
    wl = (dx - 1700, dy + 450, 5, ds, dg)
    add(BlockWall(dx - 1700, dy + 450, F.FR_MARGIN_BLK, 5, ds, t_lay, rise_t=t_lay - 2.0, mat="teal", gap=dg,
                  lits=[(t_lay - 2.0, 0.0, F.FR_WOOD_BLK, "wood")], sfx=False))
    xo_ = dx - 850
    add(SortBlocks([("teal", F.FR_OCC_BLK, wl, F.FR_MARGIN_BLK, (xo_, dy + 450, 5, ds, dg), 0.0)], t_lay, t_26 - 0.3, dur=0.8,
                   stagger=0.35, lift=150, src_outline=False, dst_ghost=False, src_ghost=True))
    add(Txt("FRANCHISE FEES", dx - 1700, dy - 460, 100, t_lay, rgb=INK, align="left", track=0.06))
    add(Land(dx - 1700, dy - 250, 220, F.REV["franchised"], t_165 - 0.02, fmt=lambda v: F.FR_REV_S, align="left",
             rgb=TEAL_DEEP, spin_from=t_lay))
    add(Land(xo_ + 480, dy + 300, 170, F.FR_OCC, t_26 - 0.02, fmt=lambda v: "−" + F.FR_OCC_S, align="left", spin_from=t_lay))
    add(LitTxt("OCCUPANCY", xo_ + 480, dy + 410, 100, t_lay, t_26 + 0.1, rgb=INK, align="left", track=0.05))
    add(LitTxt("LEASES  ·  DEPRECIATION", xo_ + 480, dy + 505, 84, t_lay, t_26 + 0.2, rgb=MUTE, align="left", track=0.05))
    add(LitTxt("KITCHEN COSTS: NONE ON ITS SIDE", dx + 405, dy - 460, 100, t_lay, t_food - 0.1, rgb=INK, align="left",
               track=0.05, max_w=1290))
    ix1, ix2, iy = dx + 640, dx + 1270, dy - 150
    add(StruckIcon(ix1, iy, 470, "food", t_lay, t_food))
    add(StruckIcon(ix2, iy, 470, "crew", t_lay, t_crew))
    add(LitTxt("FOOD & PAPER", ix1, dy + 195, 92, t_lay, t_food, rgb=INK, track=0.05))
    add(LitTxt("STAFF", ix2, dy + 195, 92, t_lay, t_crew, rgb=INK, track=0.05))
    add(LitTxt("THE FRANCHISEES PAY THEIR OWN FOOD AND CREW", dx + 1780, dy + 310, 84, t_lay, t_crew + 0.25, rgb=WOOD_INK,
               align="right", track=0.05, max_w=1500))
    add(Txt(F.UNIT, dx - 1740, dy + 640, 88, t_lay, rgb=MUTE, align="left", track=0.06))
    note(F.MARGIN_NOTE_NP + "  ·  " + F.SRC_K25_S, dx - 1740, dy + 745, t_lay, align="left", max_w=3400)
    frame(L(44) + 0.45, dx + 10, dy, SW, SH, rot=0.1, strength=0.28, light=(dx - 1200, dy - 100), radius=2700)
    frame(t_165 + 0.4, dx + 15, dy + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(dx - 1100, dy), radius=2700)
    frame(L(45) + 0.4, dx + 20, dy + 5, SW, SH, zoom=Z * 1.02, rot=-0.02, strength=0.28, light=(dx - 900, dy + 150), radius=2700)
    frame(L(46) + 0.2, dx + 25, dy + 10, SW, SH, zoom=Z * 1.028, rot=-0.08, strength=0.28, light=(dx + 1000, dy - 50), radius=2700)
    frame(E(46) - 0.1, dx + 30, dy + 10, SW, SH, zoom=Z * 1.034, rot=-0.12, strength=0.28, light=(dx + 900, dy + 50), radius=2900)

    # ================================================================ E  what each side keeps of $1: lines 47-48
    ex, ey = ctx.st(3, 4)
    t_lay = L(47) - 0.5
    t_139, t_84 = W(47, "thirteen"), W(47, "eighty-four")
    t_same, t_diff = W(48, "Same"), W(48, "different")
    head("WHAT EACH SIDE KEEPS OF $1  ·  2025", ex - 1740, ey - 620, t_lay, align="left")
    cb, cw, chh = ey + 520, 380.0, 900.0
    xl_, xr_ = ex - 250, ex + 650
    c1 = add(Column(xl_, cb, cw, chh, t_lay, F.co_margin_pct, "white2", fill_t=t_lay - 1.0, model_t=t_same - 0.05))
    c2 = add(Column(xr_, cb, cw, chh, t_lay, F.fr_margin_pct, "wood", fill_t=t_139 - 0.1, model_t=t_same + 0.08, dur=1.0))
    rx_ = ex - 520                                          # the left labels (right-aligned)
    add(Txt("RUN BY MCDONALD'S", rx_, ey - 400, 100, t_lay, rgb=INK, align="right", track=0.05))
    add(Txt(F.CO_MARGIN_S, rx_, ey - 210, 170, t_lay, rgb=INK, align="right", track=0.03))
    add(Txt("OF " + F.CO_REV_S + " IN SALES", rx_, ey - 110, 84, t_lay, rgb=MUTE, align="right", track=0.05))
    add(Txt(F.CO_PCT_ROUND_S, rx_, ey + 150, 260, t_lay, rgb=INK, align="right", track=0.03))
    add(Txt("OF EACH $1 KEPT", rx_, ey + 260, 84, t_lay, rgb=MUTE, align="right", track=0.05))
    lx_ = ex + 1010                                         # the right labels
    add(Txt("FRANCHISED", lx_, ey - 400, 100, t_lay, rgb=INK, align="left", track=0.05))
    add(Land(lx_, ey - 210, 170, F.FR_MARGIN, t_139 - 0.02, fmt=lambda v: F.FR_MARGIN_S, align="left", rgb=TEAL_DEEP,
             spin_from=t_lay))
    add(LitTxt("OF " + F.FR_REV_S + " IN FEES", lx_, ey - 110, 84, t_lay, t_139 + 0.1, rgb=MUTE, align="left", track=0.05))
    add(Land(lx_, ey + 150, 260, 84, t_84 - 0.02, fmt=lambda v: F.FR_MARGIN_PCT_S, align="left", rgb=TEAL_DEEP,
             spin_from=t_lay))
    add(LitTxt("OF EACH $1 KEPT", lx_, ey + 260, 84, t_lay, t_84 + 0.1, rgb=MUTE, align="left", track=0.05))
    add(Ping(xl_, c1.level_y(), t_diff - 0.05, r=140, rings=2))
    add(Ping(xr_, c2.level_y(), t_diff + 0.05, r=140, rings=2))
    note("ONE SCALE: EACH COLUMN = $1 OF ITS OWN REVENUE", ex - 1740, ey + 640, t_lay, align="left", max_w=3400)
    note(F.MARGIN_NOTE_NP + "  ·  " + F.SRC_K25_S, ex - 1740, ey + 745, t_lay, align="left", max_w=3400)
    frame(L(47) + 0.45, ex + 10, ey, SW, SH, rot=0.1, strength=0.28, light=(ex + 700, ey - 100), radius=2700)
    frame(t_84 + 0.2, ex + 15, ey + 5, SW, SH, zoom=Z * 1.014, rot=0.04, strength=0.28, light=(ex + 900, ey), radius=2700)
    frame(L(48) + 0.3, ex + 20, ey + 5, SW, SH, zoom=Z * 1.024, rot=-0.04, strength=0.28, light=(ex + 200, ey - 100), radius=2900)
    frame(E(48) - 0.1, ex + 25, ey + 10, SW, SH, zoom=Z * 1.032, rot=-0.1, strength=0.28, light=(ex + 200, ey), radius=3000)

    # ================================================================ F  62% of revenue, ≈ 90% of margin: lines 49-51
    fx, fy = ctx.st(3, 5)
    t_lay = L(49) - 0.5
    t_62 = W(49, "sixty-two")
    t_90 = W(50, "ninety")
    t_q, t_rent, t_for = W(51, "question"), W(51, "rent"), W(51, "for")
    head("SHARE OF REVENUE VS SHARE OF MARGIN  ·  2025", fx - 1740, fy - 620, t_lay, align="left")
    bw_, bh_ = 2850.0, 170.0
    bx0 = fx - 1700
    b1 = add(StackBar(bx0, fy - 330, bw_, bh_, [(F.fr_share_rev, "wood", t_62 - 0.1), (F.co_share_rev, "white2", t_lay),
                                               (F.OTHER_SHARE, "grey", t_lay)], t_lay))
    add(Txt("REVENUE  ·  " + F.REV_S, bx0, fy - 400, 92, t_lay, rgb=MUTE, align="left", track=0.06))
    s0, s1 = b1.seg_x(0), b1.seg_x(1)
    add(Land(s0[0] + 50, fy - 330 + 133, 150, 62, t_62 - 0.02, fmt=lambda v: F.FR_SHARE_REV_S, align="left", spin_from=t_lay))
    add(Txt(F.CO_SHARE_REV_S, s1[0] + 45, fy - 330 + 133, 150, t_lay, rgb=INK, align="left", track=0.03))
    add(LitTxt("FROM FRANCHISEES", s0[0], fy - 70, 92, t_lay, t_62, rgb=WOOD_INK, align="left", track=0.05))
    add(Txt("ITS OWN RESTAURANTS", s1[0], fy - 70, 92, t_lay, rgb=INK, align="left", track=0.05))
    add(Txt("OTHER", bx0 + bw_, fy - 70, 84, t_lay, rgb=MUTE, align="right", track=0.05))
    b2 = add(StackBar(bx0, fy + 140, bw_, bh_, [(F.fr_share_margin, "wood", t_90 - 0.1),
                                               (1 - F.fr_share_margin, "white2", t_lay)], t_lay))
    add(Txt("RESTAURANT MARGIN  ·  " + F.TOTAL_MARGIN_S, bx0, fy + 70, 92, t_lay, rgb=MUTE, align="left", track=0.06))
    m0, m1 = b2.seg_x(0), b2.seg_x(1)
    add(Land(m0[0] + 50, fy + 140 + 133, 150, 90, t_90 - 0.02, fmt=lambda v: F.FR_SHARE_MARGIN_S, align="left",
             spin_from=t_lay))
    add(Txt(F.CO_SHARE_MARGIN_S, m1[0] + 22, fy + 140 + 118, 110, t_lay, rgb=INK, align="left", track=0.03))
    add(LitTxt("FROM FRANCHISEES", m0[0], fy + 400, 92, t_lay, t_90, rgb=WOOD_INK, align="left", track=0.05))
    add(Txt("ITS OWN RESTAURANTS", bx0 + bw_, fy + 400, 92, t_lay, rgb=INK, align="right", track=0.05))
    add(Loop(m0[0] - 28, fy + 140 - bh_ * 0.24 - 28, m0[1] + 40, fy + 140 + bh_ + 28, t_90 + 0.25, radii=(36, 36, 36, 36),
             width=14, rgb=TEAL, dur=0.5))
    add(Txt("?", fx + 1530, fy + 60, 380, t_q - 0.05, rgb=TEAL_DEEP))
    add(SitePlate(fx + 1330, fy + 430, 330, t_lay, mat="teal", lit_t=t_rent - 0.05))
    note("THE 10-K'S OWN WORDS: 'APPROXIMATELY 90%'", fx - 1740, fy + 640, t_lay, align="left", max_w=3000)
    note(F.MARGIN_NOTE_NP + "  ·  " + F.SRC_K25_S, fx - 1740, fy + 745, t_lay, align="left", max_w=3100)
    vx_, vy_ = ctx.along(3, 5)
    add(Arrow((fx + 1500, fy + 760), (fx + 1500 + vx_ * 560, fy + 760), t_for + 0.05, dur=0.45, width=20, head=85, rgb=TEAL,
              sfx=True))
    frame(L(49) + 0.45, fx + 10, fy, SW, SH, rot=0.1, strength=0.28, light=(fx - 700, fy - 250), radius=2800)
    frame(t_62 + 0.3, fx + 15, fy + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(fx - 900, fy - 200), radius=2700)
    frame(L(50) + 0.3, fx + 20, fy + 5, SW, SH, zoom=Z * 1.02, rot=-0.02, strength=0.28, light=(fx - 600, fy + 200), radius=2700)
    frame(L(51) + 0.3, fx + 25, fy + 10, SW, SH, zoom=Z * 1.026, rot=-0.08, strength=0.28, light=(fx + 900, fy + 100), radius=2800)
    # last key 0.15 s BEFORE the line ends: the camera follows the road out into the turn
    frame(E(51) - 0.15, fx + 60, fy + 20, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.28, light=(fx + 1200, fy + 300), radius=2900)
