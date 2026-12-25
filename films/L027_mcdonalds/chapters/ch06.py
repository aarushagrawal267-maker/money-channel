"""Chapter 6  VI · WHEN SALES FALL  (lines 91-114).  Row 6 (y = 13,500), travelled RIGHT -> LEFT: lots 6A..6F at
x = 27,000, 21,600 ... 0. The longest chapter (24 lines, 103.5 s): the pandemic year and the two lessons it teaches
about a landlord, then the three lessons, split over two lots (lesson one on E; lessons two and three on F, one half
each, with half-lot close-ups).

Lots (ctx.st(6, k), k = 0..5 in visiting order):
    A k=0  lines 91-95   2020 VS 2019 (the voice says "the pandemic year"), answering ch5's "?" at once: five ROWS of
                         blocks on ONE scale (ONE BLOCK = $1 BILLION), each a figure in 2019 whose 2020 loss lifts off on
                         "fell" and leaves its pencil outline: SALES · RESTAURANTS IT RUNS −14% ("fourteen"), RENT PAID BY
                         FRANCHISEES −9% ("nine"), MARGIN · RESTAURANTS IT RUNS −30% ("thirty"), MARGIN · FRANCHISED
                         RESTAURANTS −10% ("ten"), OCCUPANCY · FRANCHISED SITES: BARELY MOVED ("barely", $2.20B -> $2.21B)
    B k=1  lines 96-98   RENT BY YEAR: a skyline of teal towers 2019-2025 on one scale (2019 and 2020 standing as A left
                         them; 2021-2025 set down one by one on "climbed", $10.4B on "ten"); the FLOOR: a dashed teal line
                         at three blocks on "floor" (4A / 4F's teal site band returns as a ground plate under 2026-2027), 2026 and 2027's minimum rents set in pale teal on "minimum", ≈ $3B A
                         YEAR on "three"; $31.5B on "Thirty" (IN ALL · ALREADY SIGNED)
    C k=2  lines 99-102  the 10-K's risk factor on a page (a RECREATION: grey rows, the quoted words typeset and
                         highlighted on "report"), TENANTS = FRANCHISEES on "tenants"; THE VALUE MENU · BOTH SIDES: a
                         timeline of four entries lit on their words: THE FRANCHISEES WARN (basswood, CNBC MAY 21, 2024),
                         VALUE MEALS BACK: 15%+ OFF (FORTUNE), MCDONALD'S PAYS HALF THE DISCOUNT, SMALLER SUPPORT, THEN
                         NONE (Q3 2025 CALL)
    D k=3  lines 103-105 ONE SALE, TWO SIDES: P07 (drive-thru menu boards, CC0); a column of one sale (ILLUSTRATIVE, no
                         figures): COSTS, MCDONALD'S CUT · % OF SALES (lit on "sales"), OWNER'S MARGIN · WHAT'S LEFT (on
                         "profit"); WITH A DISCOUNT the column grows on "customers" and the margin thins on "squeezing";
                         MCDONALD'S SIDE: THE CEO · Q3 2025, FEWER VISITS FROM LOW-INCOME DINERS (on "reason" / "visits")
    E k=4  lines 106-109 THREE LESSONS: three small acrylic plates (1 MARGIN, NOT REVENUE · 2 YOUR FLOOR · 3 EVERY %) set on
                         "Three", 1 lit on "One"; two discs (each = 100%): REVENUE $26.9B with its white 36% on
                         "thirty-six", RESTAURANT MARGIN $15.4B with its white ≈ 9% on "nine" (the 2,039 restaurants it
                         runs); MARGIN FIRST on "check"
    F k=5  lines 110-114 two half-lot close-ups. Right half (110-111): 2 YOUR FLOOR: an example year of 12 basswood months
                         (no figures), BEST MONTH ("best"), a dashed teal floor at the lowest month ("floor"), the lowest
                         ringed ("lowest"), RENT / BILLS / DEBT slid in under the floor on their words. Left half (112-114):
                         3 EVERY %: four grey chips stack on "Franchises" / "delivery" / "payment" / "fund"; lot 5D's car park
                         of the $4M example repainted: 16 basswood ("royalty"), 40 teal ("rent"), 16 grey ("advertising");
                         18% on "eighteen" (72 OF 400 SPACES); the camera pulls back to the whole lot and the teal arrow points
                         out LEFT on "bought", into the turn (U6)
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or are static. Nothing here is keyed after
E(114) + 0.4; chapters/finale.py adds the turn onto U6 and the lift-off.
"""
import kit
from kit import Tag, Txt
from engine import Print

from items import (INK, MUTE, TEAL, TEAL_DEEP, WOOD_INK, Arrow, BlockTower, CarPark, Chip, CostSlabs, Disc, DropBar,
                   FilingPage, GroundPlate, LessonTab, LitTxt, MonthBars, Mount, Ping, Ring, Rule, SaleColumn, Tape)

NEVER = 1e9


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

    # ================================================================ A  2020 VS 2019: lines 91-95
    ax, ay = ctx.st(6, 0)
    t_lay = L(91) - 0.6                                     # lot A is 5,400 px from J6: laid out before the turn ends
    t_lock = W(91, "Lockdowns")
    add(Txt("2020", ax - 1740, ay - 540, 220, t_lay, rgb=TEAL_DEEP, align="left", track=0.03))
    add(Txt("VS 2019", ax - 1740 + tw("2020", 220, 0.03) + 50, ay - 540, 150, t_lay, rgb=INK, align="left", track=0.05))
    add(LitTxt("LOCKDOWNS · DINING ROOMS CLOSED", ax + 1740, ay - 590, 92, t_lay, t_lock - 0.05, rgb=INK, align="right",
               track=0.05))
    add(Txt("PENCIL = 2019 · BLOCKS = 2020 · ONE BLOCK = $1 BILLION", ax + 1740, ay - 480, 84, t_lay, rgb=MUTE, align="right",
            track=0.05))
    s_a = 100.0
    bx0 = ax - 620
    rows_a = [  # key, label, mat, y (bar bottom), label lit, drop t, land t, colour of the % / note
        ("sales", "SALES · RESTAURANTS IT RUNS", "white2", ay - 250, L(92) + 0.1, W(92, "fell"), W(92, "fourteen"), INK),
        ("rent", "RENT PAID BY FRANCHISEES", "teal", ay - 70, L(93) + 0.1, W(93, "fell"), W(93, "nine"), TEAL_DEEP),
        ("co_m", "MARGIN · RESTAURANTS IT RUNS", "white2", ay + 160, W(94, "Margins"), W(94, "fell"), W(94, "thirty"), INK),
        ("fr_m", "MARGIN · FRANCHISED RESTAURANTS", "wood", ay + 340, L(95) + 0.05, W(95, "fell"), W(95, "ten"), WOOD_INK),
        ("occ", "OCCUPANCY · FRANCHISED SITES", "grey", ay + 520, W(95, "landlord"), W(95, "barely"), W(95, "barely"), TEAL_DEEP),
    ]
    px = ax + 480                                            # the % column
    for (k, lab, mat, yb, t_lab, t_drop, t_land, col) in rows_a:
        n0, n1 = F.Y20_BLK[k]
        bar = add(DropBar(bx0, yb, n0, n1, s_a, t_lay, mat, drop_t=t_drop - 0.03))
        add(LitTxt(lab, ax - 1740, yb - s_a / 2 + 32, 88, t_lay, t_lab, rgb=INK, align="left", track=0.04, max_w=1060))
        v0, v1 = F.Y20_S[k]
        if k == "occ":
            add(LitTxt("BARELY MOVED", px, yb - s_a / 2 + 40, 110, t_lay, t_land - 0.03, rgb=TEAL_DEEP, align="left", track=0.05))
            add(Ping(bar.end_x(n1) + 20, yb - s_a * 0.55, t_land, r=110, rings=2))
            vx = px + tw("BARELY MOVED", 110, 0.05) + 50
        else:
            pct = F.Y20_DROP_S[k]
            add(Land(px, yb - s_a / 2 + 50, 140, -float(pct.strip("−%")), t_land - 0.02, fmt=(lambda s__: (lambda v: s__))(pct),
                     align="left", rgb=col, spin_from=t_lay))
            vx = px + tw("−30%", 140, 0.03) + 60
        add(Txt(v0 + " TO " + v1, vx, yb - s_a / 2 + 30, 84, t_land + 0.15, rgb=MUTE, align="left", track=0.04))
    note("SOURCE: " + F.SRC_K20 + " · 2019 VS 2020 · " + F.FR_REV_20_NOTE, ax - 1740, ay + 645, t_lay, align="left", max_w=3480)
    note(F.MARGIN_NOTE_NP, ax - 1740, ay + 750, t_lay, align="left", max_w=3480)
    frame(L(91) + 0.45, ax + 10, ay, SW, SH, rot=0.1, strength=0.28, light=(ax - 1100, ay - 500), radius=2800)
    frame(L(92) + 0.3, ax + 15, ay + 5, SW, SH, zoom=Z * 1.01, rot=0.05, strength=0.28, light=(ax - 400, ay - 280), radius=2800)
    frame(L(93) + 0.3, ax + 20, ay + 5, SW, SH, zoom=Z * 1.018, rot=0.0, strength=0.28, light=(ax - 300, ay - 100), radius=2800)
    frame(L(94) + 0.3, ax + 25, ay + 10, SW, SH, zoom=Z * 1.024, rot=-0.05, strength=0.28, light=(ax - 500, ay + 150), radius=2800)
    frame(L(95) + 0.3, ax + 30, ay + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.28, light=(ax - 200, ay + 400), radius=2900)
    frame(E(95) - 0.1, ax + 35, ay + 10, SW, SH, zoom=Z * 1.036, rot=-0.14, strength=0.28, light=(ax + 300, ay + 450), radius=2900)

    # ================================================================ B  the rent skyline and the floor: lines 96-98
    bx, by = ctx.st(6, 1)
    t_lay = min(L(96) - 0.5, E(95) - 0.2)
    t_climb, t_ten = W(96, "climbed"), W(96, "ten")
    t_floor, t_min, t_3 = W(97, "floor"), W(97, "minimum"), W(97, "three")
    t_31 = W(98, "Thirty")
    head("RENT BY YEAR · 2019–2025", bx - 1740, by - 620, t_lay, align="left")
    s_b, pitch_b = 74.0, 285.0
    base_b = by + 330
    years = list(range(2019, 2028))
    gap_b = s_b * 0.05
    tw_b = s_b * (1 + 0.34)
    for i, yr in enumerate(years):
        x_ = bx - 1700 + i * pitch_b
        if yr <= 2025:
            n = F.RENT_YR_BLK[yr]
            t_f = t_lay if yr <= 2020 else t_climb - 0.05 + 0.22 * (yr - 2021)
            tower = add(BlockTower(x_, base_b, n, s_b, t_lay, mat="teal", fill_t=t_f, dur=0.45, gap=gap_b))
            top = tower.top_xy()[1] - abs(-0.30) * s_b
            if yr == 2025:
                add(Land(x_ + tw_b / 2, top - 45, 120, F.RENT_BLK, t_ten - 0.02, fmt=lambda v: F.RENTS_S[2025], rgb=TEAL_DEEP,
                         spin_from=t_lay))
                add(Ping(x_ + s_b / 2, top + 20, t_ten, r=130, rings=2))
            else:
                add(Txt(F.RENTS_S[yr], x_ + tw_b / 2, top - 40, 84, t_f + 0.45 if yr > 2020 else t_lay, rgb=INK, track=0.03))
            add(Txt(str(yr), x_ + tw_b / 2, base_b + 100, 88, t_lay, rgb=INK, track=0.04))
        else:
            n = F.MIN_RENT_BLK[yr]
            tower = add(BlockTower(x_, base_b, n, s_b, t_lay, mat="teal_lt", fill_t=t_min - 0.05 + 0.2 * (yr - 2026), dur=0.4,
                                   gap=gap_b))
            top = tower.top_xy()[1] - 0.30 * s_b
            add(Txt(F.MIN_RENT_YR[yr], x_ + tw_b / 2, top - 40, 84, t_min + 0.4 + 0.2 * (yr - 2026), rgb=TEAL_DEEP, track=0.03))
            add(Txt(str(yr), x_ + tw_b / 2, base_b + 100, 88, t_lay, rgb=MUTE, track=0.04))
    x_26 = bx - 1700 + 7 * pitch_b
    # the land under the signed rents: 4A / 4F's teal site band comes back as a ground plate under 2026-2027, lit on "floor"
    add(GroundPlate(x_26 - 45, base_b + 22, pitch_b + tw_b + 90, 110, t_lay, style="teal", lit_t=t_floor - 0.05, th=20.0))
    add(LitTxt("MINIMUM DUE", x_26 + (pitch_b + tw_b) / 2, base_b + 195, 84, t_lay, t_min, rgb=TEAL_DEEP, track=0.05))
    y_floor = base_b - F.FLOOR_BLK * (s_b + gap_b)
    add(Rule((bx - 1770, y_floor), (bx + 880, y_floor), t_floor - 0.05, dur=0.8, width=14, rgb=TEAL, dash=(46, 26), sfx=True))
    rx = bx + 950
    add(Land(rx, by - 420, 150, F.MIN_RENT_2026, t_3 - 0.02, fmt=lambda v: F.MIN_RENT_YR_S, align="left", rgb=TEAL_DEEP,
             spin_from=t_lay, max_w=800))
    add(LitTxt("MINIMUM RENT DUE", rx, by - 310, 92, t_lay, t_min, rgb=INK, align="left", track=0.05))
    add(LitTxt("2026 " + F.MIN_RENT_YR[2026] + " · 2027 " + F.MIN_RENT_YR[2027], rx, by - 215, 84, t_lay, t_min + 0.3, rgb=MUTE,
               align="left", track=0.05))
    add(LitTxt("FLOOR", rx, y_floor + 36, 110, t_lay, t_floor + 0.3, rgb=TEAL_DEEP, align="left", track=0.08))
    add(Land(rx, by + 420, 180, F.MIN_RENT_TOTAL, t_31 - 0.02, fmt=lambda v: F.MIN_RENT_TOTAL_S, align="left", rgb=INK,
             spin_from=t_lay))
    add(LitTxt("IN ALL · ALREADY SIGNED", rx, by + 520, 84, t_lay, t_31 + 0.3, rgb=INK, align="left", track=0.05, max_w=790))
    note("MINIMUM RENTS DUE UNDER EXISTING CONVENTIONAL FRANCHISE DEALS · " + F.SRC_K25, bx - 1740, by + 645, t_lay, align="left",
         max_w=3480)
    note("RENTS 2019-2025: MCDONALD'S 10-K FOR 2020, 2022 AND 2025 · ONE BLOCK = $1 BILLION", bx - 1740, by + 750, t_lay,
         align="left", max_w=3480)
    frame(L(96) + 0.45, bx + 10, by, SW, SH, rot=0.1, strength=0.28, light=(bx - 1100, by - 100), radius=2900)
    frame(t_climb + 0.3, bx + 15, by + 5, SW, SH, zoom=Z * 1.012, rot=0.04, strength=0.28, light=(bx - 300, by - 250), radius=2900)
    frame(L(97) + 0.3, bx + 20, by + 5, SW, SH, zoom=Z * 1.02, rot=-0.02, strength=0.28, light=(bx + 300, by + 100), radius=2900)
    frame(t_3 + 0.2, bx + 25, by + 10, SW, SH, zoom=Z * 1.026, rot=-0.06, strength=0.28, light=(bx + 1200, by - 250), radius=2800)
    frame(L(98) + 0.2, bx + 30, by + 10, SW, SH, zoom=Z * 1.032, rot=-0.1, strength=0.28, light=(bx + 1250, by + 350), radius=2800)
    frame(E(98) - 0.1, bx + 35, by + 10, SW, SH, zoom=Z * 1.036, rot=-0.14, strength=0.28, light=(bx + 900, by + 300), radius=2900)

    # ================================================================ C  the risk factor and the value menu: lines 99-102
    cx, cy = ctx.st(6, 2)
    t_lay = min(L(99) - 0.5, E(98) - 0.2)                  # line 98's 0.6 s pause: laid out before the glide starts
    t_ten2, t_rep = W(99, "tenants"), W(99, "report")
    q = F.RISK_QUOTE.lower()
    words = q.split()
    qlines = ["\u201c\u2026" + " ".join(words[:5]), " ".join(words[5:9]), " ".join(words[9:12]), " ".join(words[12:]) + ".\u201d"]
    add(FilingPage(cx - 1030, cy - 720, 1400, 1270, t_lay, "MCDONALD'S 10-K FOR 2025 · RISK FACTORS",
                   F.RECREATION + " · QUOTED: THE FILING'S OWN WORDS", qlines, t_rep - 0.05, rot=-0.6, size=86))
    add(Tag("TENANTS = FRANCHISEES", cx - 1640, cy + 330, 100, t_ten2 - 0.05, rgb=TEAL, text_rgb=(255, 255, 255), align="left"))
    head("THE VALUE MENU · BOTH SIDES", cx - 170, cy - 630, t_lay, align="left")
    spine_x = cx - 215
    add(Rule((spine_x, cy - 560), (spine_x, cy + 470), t_lay, dur=0.01, width=8, rgb=(200, 202, 200)))
    ent = F.VM_TIMELINE
    tx = cx + 340
    e_ys = [cy - 500, cy - 212, cy + 76, cy + 364]
    t_ent = [(W(100, "five") - 0.05, W(100, "warned") - 0.05, W(100, "without")),
             (W(101, "Extra") - 0.05, W(101, "fifteen") - 0.05, W(101, "fifteen") + 0.3),
             (W(102, "half") - 0.1, W(102, "half") - 0.05, W(102, "half") + 0.3),
             (W(102, "Smaller") - 0.1, W(102, "Smaller") - 0.05, W(102, "Smaller") + 0.3)]
    for i, ((date, title, sub, src, side), ey_, (t_c, t_t, t_s)) in enumerate(zip(ent, e_ys, t_ent)):
        add(Chip(cx - 170, ey_ - 80, 460, 110, t_lay, side, date, t_c, size=84))
        add(Ping(spine_x, ey_ - 25, t_c + 0.02, r=70, rings=1, sfx=False))
        add(LitTxt(title, tx, ey_, 96, t_lay, t_t, rgb=WOOD_INK if side == "wood" else INK, align="left", track=0.04, max_w=1400))
        add(LitTxt(sub, tx, ey_ + 92, 84, t_lay, t_s, rgb=INK, align="left", track=0.03, max_w=1400))
        add(Txt(src, tx, ey_ + 176, 84, t_lay, rgb=MUTE, align="left", track=0.03, max_w=1400))
    note("THE PAGE IS A RECREATION; THE WORDS ARE THE 10-K'S · " + F.SRC_K25, cx - 1740, cy + 645, t_lay, align="left",
         max_w=3480)
    note("BOTH SIDES: " + F.SRC_CNBC + " · " + F.SRC_FORTUNE + " · " + F.SRC_Q325, cx - 1740, cy + 750, t_lay, align="left",
         max_w=3480)
    frame(L(99) + 0.45, cx + 10, cy, SW, SH, rot=0.1, strength=0.28, light=(cx - 1100, cy - 150), radius=2800)
    frame(t_rep + 0.2, cx + 15, cy + 5, SW, SH, zoom=Z * 1.01, rot=0.05, strength=0.28, light=(cx - 1000, cy + 50), radius=2800)
    frame(L(100) + 0.3, cx + 20, cy + 5, SW, SH, zoom=Z * 1.016, rot=0.0, strength=0.28, light=(cx + 700, cy - 420), radius=2700)
    frame(L(101) + 0.3, cx + 25, cy + 10, SW, SH, zoom=Z * 1.022, rot=-0.04, strength=0.28, light=(cx + 700, cy - 140), radius=2700)
    frame(L(102) + 0.3, cx + 30, cy + 10, SW, SH, zoom=Z * 1.028, rot=-0.08, strength=0.28, light=(cx + 700, cy + 120), radius=2700)
    frame(W(102, "Smaller") + 0.2, cx + 35, cy + 10, SW, SH, zoom=Z * 1.033, rot=-0.12, strength=0.28, light=(cx + 700, cy + 380),
          radius=2800)
    frame(E(102) - 0.1, cx + 40, cy + 10, SW, SH, zoom=Z * 1.036, rot=-0.14, strength=0.28, light=(cx + 500, cy + 300), radius=2900)

    # ================================================================ D  one sale, two sides: lines 103-105
    dx, dy = ctx.st(6, 3)
    t_lay = min(L(103) - 0.5, E(102) - 0.2)
    t_sales, t_prof = W(103, "sales"), W(103, "profit")
    t_disc, t_cust, t_sq = W(104, "discount"), W(104, "customers"), W(104, "squeezing")
    t_rea, t_chief, t_vis, t_down = W(105, "reason"), W(105, "chief"), W(105, "visits"), W(105, "down")
    head("ONE SALE, TWO SIDES", dx - 1740, dy - 620, t_lay, align="left")
    pw = 960
    ph = photo("P07", dx - 1260, dy - 90, pw, 1024 / 769, t_lay, -0.8)
    note("PHOTO: DRIVE-THRU MENU BOARDS (ILLUSTRATIVE)", dx - 1740, dy - 90 + ph / 2 + 125, t_lay, align="left", max_w=1250)
    col_x, col_base = dx - 520, dy + 380
    add(SaleColumn(col_x, col_base, 300, t_lay,
                   [("grey", "COSTS · FOOD, CREW, MORE", t_lay), ("teal", "MCDONALD'S CUT · % OF SALES", t_sales - 0.05),
                    ("wood", "OWNER'S MARGIN · WHAT'S LEFT", t_prof - 0.05)],
                   [(t_lay, [500.0, 110.0, 170.0]), (t_cust - 0.05, [600.0, 128.0, 150.0]), (t_sq - 0.05, [640.0, 128.0, 110.0])],
                   size=88))
    add(Tag("WITH A DISCOUNT", col_x - 40, dy - 700, 92, t_disc - 0.05, rgb=TEAL, text_rgb=(255, 255, 255), align="left"))
    add(LitTxt("MORE CUSTOMERS · SALES UP", col_x - 40 + tw("WITH A DISCOUNT", 92, 0.06) + 92 * 0.9 + 50, dy - 625, 88, t_lay,
               t_cust, rgb=INK, align="left", track=0.04))
    add(Ping(col_x + 150, col_base - 878 + 55, t_sq, r=120, rings=2))
    kx = dx + 1050
    add(LitTxt("MCDONALD'S SIDE", kx, dy - 470, 100, t_lay, t_rea - 0.05, rgb=INK, align="left", track=0.06))
    add(Chip(kx, dy - 390, 640, 120, t_lay, "white2", "THE CEO · Q3 2025", t_chief - 0.05, size=88))
    add(LitTxt("FEWER VISITS FROM", kx, dy - 100, 104, t_lay, t_vis - 0.05, rgb=INK, align="left", track=0.04, max_w=690))
    add(LitTxt("LOW-INCOME DINERS", kx, dy + 15, 104, t_lay, t_vis + 0.1, rgb=INK, align="left", track=0.04, max_w=690))
    add(Arrow((kx + 560, dy + 110), (kx + 560, dy + 330), t_down - 0.05, dur=0.4, width=20, head=80, rgb=TEAL, sfx=True))
    add(LitTxt("INDUSTRY", kx, dy + 200, 92, t_lay, t_down, rgb=MUTE, align="left", track=0.05))
    add(LitTxt("TRAFFIC", kx, dy + 295, 92, t_lay, t_down, rgb=MUTE, align="left", track=0.05))
    note("THE COLUMN IS ILLUSTRATIVE: NO REAL FIGURES · FRANCHISEES PAY THEIR OWN COSTS", dx - 1740, dy + 645, t_lay, align="left",
         max_w=3480)
    note("THE CEO: " + F.SRC_Q325 + " · " + F.CEO_LINE.split(": ")[1] + " (QUICK-SERVICE INDUSTRY)", dx - 1740, dy + 750, t_lay,
         align="left", max_w=3480)
    frame(L(103) + 0.45, dx + 10, dy, SW, SH, rot=0.1, strength=0.28, light=(dx - 900, dy - 150), radius=2800)
    frame(t_sales + 0.2, dx + 15, dy + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(dx - 100, dy - 250), radius=2700)
    frame(L(104) + 0.3, dx + 20, dy + 5, SW, SH, zoom=Z * 1.02, rot=-0.02, strength=0.28, light=(dx - 200, dy - 400), radius=2700)
    frame(t_sq + 0.2, dx + 25, dy + 10, SW, SH, zoom=Z * 1.026, rot=-0.06, strength=0.28, light=(dx - 250, dy - 350), radius=2700)
    frame(L(105) + 0.3, dx + 30, dy + 10, SW, SH, zoom=Z * 1.032, rot=-0.1, strength=0.28, light=(dx + 1300, dy - 250), radius=2700)
    frame(E(105) - 0.1, dx + 35, dy + 10, SW, SH, zoom=Z * 1.036, rot=-0.14, strength=0.28, light=(dx + 1300, dy + 50), radius=2800)

    # ================================================================ E  three lessons; lesson one: lines 106-109
    ex, ey = ctx.st(6, 4)
    t_lay = min(L(106) - 0.5, E(105) - 0.2)                # line 105's 0.7 s pause
    t_three, t_one, t_keep, t_comes = W(106, "Three"), W(107, "One"), W(107, "keep"), W(107, "comes")
    t_36, t_9, t_chk = W(108, "thirty-six"), W(108, "nine"), W(109, "check")
    head("THREE LESSONS · GENERAL, NOT ADVICE", ex - 1740, ey - 620, t_lay, align="left")
    tabs = [("1", "MARGIN, NOT REVENUE", t_one - 0.05), ("2", "YOUR FLOOR", NEVER), ("3", "EVERY %", NEVER)]
    for k, (num, title, lt) in enumerate(tabs):
        add(LessonTab(ex - 1740, ey - 470 + k * 290, 1000, 220, t_lay, num, title, t_three - 0.05 + 0.15 * k, lt,
                      sfx=(k == 0)))
    d1x, d2x, d_y, d_r = ex - 280, ex + 700, ey - 10, 330
    add(Disc(d1x, d_y, d_r, t_lay, F.L1_REV_FRAC, t_36 - 0.05))
    add(Disc(d2x, d_y, d_r, t_lay, F.L1_MARGIN_FRAC, t_9 - 0.05))
    add(LitTxt("REVENUE · " + F.REV_S, d1x, ey - 420, 92, t_lay, t_comes - 0.05, rgb=INK, track=0.05))
    add(LitTxt("RESTAURANT MARGIN · " + F.TOTAL_MARGIN_S, d2x, ey - 420, 92, t_lay, t_keep - 0.05, rgb=INK, track=0.05))
    add(Land(d1x, ey + 520, 180, F.L1_REV_FRAC, t_36 - 0.02, fmt=lambda v: F.L1_S[0], spin_from=t_lay))
    add(Land(d2x, ey + 520, 180, F.L1_MARGIN_FRAC, t_9 - 0.02, fmt=lambda v: F.L1_S[1], rgb=TEAL_DEEP, spin_from=t_lay))
    add(Tag("MARGIN FIRST", ex + 1740, ey - 300, 100, t_chk - 0.05, rgb=TEAL, text_rgb=(255, 255, 255), align="right"))
    add(LitTxt("FOR ANY SIDE", ex + 1740, ey - 50, 88, t_lay, t_chk + 0.15, rgb=INK, align="right", track=0.05))
    add(LitTxt("INCOME, TOO", ex + 1740, ey + 45, 88, t_lay, t_chk + 0.15, rgb=INK, align="right", track=0.05))
    note("EACH DISC = 100% · WHITE = THE " + F.CO_UNITS_S + " RESTAURANTS IT RUNS · " + F.SRC_K25_S + " · MARGIN AS DEFINED IN THE 10-K",
         ex - 1740, ey + 645, t_lay, align="left", max_w=3480)
    note("LOT 3F SHOWED THE OTHER SIDE: " + F.FR_SHARE_REV_S + " OF REVENUE, " + F.FR_SHARE_MARGIN_S + " OF THE MARGIN · "
         + " · ".join(F.NOT_ADVICE.split(" · ")[:2]), ex - 1740, ey + 750, t_lay, align="left", max_w=3480)
    frame(L(106) + 0.45, ex + 10, ey, SW, SH, rot=0.1, strength=0.28, light=(ex - 1200, ey - 150), radius=2900)
    frame(L(107) + 0.3, ex + 15, ey + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(ex - 1200, ey - 350), radius=2800)
    frame(t_keep + 0.2, ex + 20, ey + 5, SW, SH, zoom=Z * 1.018, rot=0.0, strength=0.28, light=(ex + 250, ey - 200), radius=2800)
    frame(L(108) + 0.3, ex + 25, ey + 10, SW, SH, zoom=Z * 1.024, rot=-0.04, strength=0.28, light=(ex + 50, ey + 50), radius=2800)
    frame(t_9 + 0.1, ex + 30, ey + 10, SW, SH, zoom=Z * 1.03, rot=-0.08, strength=0.28, light=(ex + 600, ey + 50), radius=2800)
    frame(L(109) + 0.3, ex + 35, ey + 10, SW, SH, zoom=Z * 1.034, rot=-0.11, strength=0.28, light=(ex + 1300, ey - 200), radius=2800)
    frame(E(109) - 0.1, ex + 40, ey + 10, SW, SH, zoom=Z * 1.036, rot=-0.14, strength=0.28, light=(ex + 1000, ey), radius=2900)

    # ================================================================ F  lessons two and three, half-lot close-ups: 110-114
    fx, fy = ctx.st(6, 5)
    t_lay = min(L(110) - 0.5, E(109) - 0.2)                # line 109's 0.6 s pause
    t_two, t_fl, t_best = W(110, "Two"), W(110, "floor"), W(110, "best")
    t_low, t_r, t_b, t_d = W(111, "lowest"), W(111, "rent"), W(111, "bills"), W(111, "debt")
    t_3x = W(112, "Three")
    chip_t = [W(113, "Franchises"), W(113, "delivery"), W(113, "payment"), W(113, "fund")]
    t_stack = W(113, "stack")
    t_roy, t_rent, t_adv, t_18, t_bought = W(114, "royalty"), W(114, "rent"), W(114, "advertising"), W(114, "eighteen"), \
        W(114, "bought")
    disc_s = " · ".join(F.NOT_ADVICE.split(" · ")[:2])
    # each half is a block from y_t to y_b (a short block: a close-up at about zoom 1.75 fills the frame); the close-ups
    # keep the other half out of frame (asserted below)
    y_t, y_b = fy - 745, fy + 110
    # ---- the right half (visited first): lesson two, YOUR FLOOR (an example year, no figures)
    r0, r1 = fx + 220, fx + 1780
    add(LessonTab(r0, fy - 700, 540, 130, t_lay, "2", "YOUR FLOOR", t_lay, t_two - 0.05))
    add(Txt("FOR EDUCATION ONLY", r1, fy - 640, 84, t_lay, rgb=MUTE, align="right", track=0.05))
    add(Txt("NOT INVESTMENT ADVICE", r1, fy - 555, 84, t_lay, rgb=MUTE, align="right", track=0.05))
    add(Txt("AN EXAMPLE YEAR · NO REAL FIGURES", r0, fy - 470, 84, t_lay, rgb=MUTE, align="left", track=0.05))
    hs = [270, 240, 275, 300, 285, 310, 325, 340, 305, 280, 295, 320]      # an example year (illustrative, no figures)
    base_f, mw, mp = fy + 10, 58.0, 86.0
    mb = add(MonthBars(r0 + 20, base_f, mw, mp, hs, t_lay, t_lay + 0.2))
    for i, m_ in enumerate("JFMAMJJASOND"):
        add(Txt(m_, mb.top(i)[0], base_f + 85, 84, t_lay, rgb=MUTE, track=0.0))
    ib, il = hs.index(max(hs)), hs.index(min(hs))
    bxm, bym = mb.top(ib)
    add(LitTxt("BEST MONTH", bxm, bym - 45, 84, t_lay, t_best - 0.05, rgb=MUTE, track=0.05))
    lxm, lym = mb.top(il)
    y_fl = lym
    add(Rule((r0 - 30, y_fl), (fx + 1560, y_fl), t_fl - 0.05, dur=0.7, width=12, rgb=TEAL, dash=(36, 22), sfx=True))
    add(LitTxt("FLOOR", fx + 1580, y_fl - 28, 92, t_lay, t_fl + 0.3, rgb=TEAL_DEEP, align="left", track=0.06))
    add(Ring(lxm + 10, lym - 22, 82, t_low - 0.05, width=12, rgb=TEAL, dur=0.4))
    add(LitTxt("LOWEST", lxm + 10, lym - 128, 84, t_lay, t_low, rgb=TEAL_DEEP, track=0.05))
    floor_h = min(hs)
    slabs = [("RENT", floor_h * 0.40, t_r - 0.05), ("BILLS", floor_h * 0.31, t_b - 0.05), ("DEBT", floor_h * 0.25, t_d - 0.05)]
    add(CostSlabs(fx + 1330, base_f, 150, t_lay, slabs, size=72, side=True))
    add(Txt("FIXED COSTS", r1, base_f + 85, 84, t_lay, rgb=INK, align="right", track=0.05))
    # ---- the left half: lesson three, EVERY % (lot 5D's car park of the $4M example, repainted)
    l0, l1 = fx - 1780, fx - 220
    add(LessonTab(l0, fy - 700, 500, 130, t_lay, "3", "EVERY %", t_lay, t_3x - 0.05))
    add(Txt("FOR EDUCATION ONLY", l1, fy - 640, 84, t_lay, rgb=MUTE, align="right", track=0.05))
    add(Txt("NOT INVESTMENT ADVICE", l1, fy - 555, 84, t_lay, rgb=MUTE, align="right", track=0.05))
    add(LitTxt("ROYALTY " + F.ROY_OLD_S + " + RENT " + F.RENT_RATE_S + " + ADS " + F.AD_S + " · THE " + F.EX_SALES_S + " EXAMPLE", l0,
               fy - 470, 84, t_lay, t_roy, rgb=INK, align="left", track=0.04, max_w=l1 - l0))
    N_ = F.EX_N
    r_a, r_b, r_c = N_["royalty"], N_["royalty"] + N_["rent"], N_["royalty"] + N_["rent"] + N_["ads"]
    add(CarPark(l0, fy - 390, N_["sales"], 10, 22.0, 26.0, t_lay, lines_t=t_lay - 2.0, aisle=18.0, sweep=0.5,
                paints=[(t_roy - 0.05, 0, r_a, "wood"), (t_rent - 0.05, r_a, r_b, "teal"), (t_adv - 0.05, r_b, r_c, "grey")]))
    chips = [("FRANCHISE FEES", chip_t[0]), ("DELIVERY APPS", chip_t[1]), ("PAYMENT FEES", chip_t[2]), ("FUND FEES", chip_t[3])]
    for k, (lab, t_) in enumerate(chips):
        add(Chip(fx - 800, fy - 390 + k * 92, 540, 80, t_lay, "grey", lab, t_ - 0.05, size=84))
    add(Ping(fx - 530, fy - 390, t_stack, r=110, rings=2, sfx=False))   # silent: a pop here blurred "stack" (Whisper on the mix)
    add(Land(l0, fy + 105, 140, F.ex_stack, t_18 - 0.02, fmt=lambda v: F.EX_STACK_S, align="left", rgb=TEAL_DEEP, spin_from=t_lay))
    sx_ = l0 + tw(F.EX_STACK_S, 140, 0.03) + 55
    add(LitTxt("OF SALES, OFF THE TOP · " + F.L3_S, sx_, fy + 100, 84, t_lay, t_18 + 0.15, rgb=TEAL_DEEP, align="left",
               track=0.04, max_w=l1 - sx_))
    note("LESSON 2: AN EXAMPLE YEAR, NO REAL FIGURES · LESSON 3: THE ILLUSTRATIVE " + F.EX_SALES_S + " RESTAURANT OF CHAPTER V, "
         "RENT " + F.RENT_RATE_S + " AN ESTIMATE", fx - 1740, fy + 645, t_lay, align="left", max_w=3480)
    note(F.NOT_ADVICE, fx - 1740, fy + 750, t_lay, align="left", max_w=3480)
    vx_, vy_ = ctx.along(6, 5)
    add(Arrow((fx - 1500, fy + 760), (fx - 1500 + vx_ * 560, fy + 760), t_bought - 0.25, dur=0.4, width=20, head=85, rgb=TEAL,
              sfx=True))
    # the camera: a close-up on each half (the other half stays out of frame), then the whole lot for the arrow out
    bh_ = y_b - y_t
    c2x, c3x, cyc = (r0 + r1) / 2, (l0 + l1) / 2, (y_t + y_b) / 2
    z2 = ctx.fit(r1 - r0, bh_)
    frame(L(110) + 0.45, c2x, cyc, r1 - r0, bh_, strength=0.28, light=(fx + 1000, fy - 250), radius=1900)
    frame(L(111) + 0.3, c2x + 5, cyc + 5, r1 - r0, bh_, zoom=z2 * 1.008, strength=0.28, light=(fx + 900, fy - 50), radius=1900)
    frame(E(111) - 0.1, c2x + 10, cyc + 8, r1 - r0, bh_, zoom=z2 * 1.016, strength=0.28, light=(fx + 1450, fy + 50), radius=1900)
    frame(L(112) + 0.35, c3x, cyc, l1 - l0, bh_, zoom=z2, strength=0.28, light=(fx - 1450, fy - 450), radius=1900)
    frame(L(113) + 0.3, c3x + 5, cyc + 5, l1 - l0, bh_, zoom=z2 * 1.006, strength=0.28, light=(fx - 600, fy - 250), radius=1900)
    frame(L(114) + 0.3, c3x + 10, cyc + 8, l1 - l0, bh_, zoom=z2 * 1.012, strength=0.28, light=(fx - 1300, fy - 200), radius=2000)
    frame(t_18 + 0.35, c3x + 15, cyc + 10, l1 - l0, bh_, zoom=z2 * 1.018, strength=0.28, light=(fx - 1250, fy + 100), radius=2000)
    # the other half never enters a close-up (asserted with the zoom's visible width)
    half_w = kit.FW / z2 / 2
    assert c2x - half_w > l1 + 20 and c3x + half_w < r0 - 20, (c2x - half_w, l1, c3x + half_w, r0)
    # last key 0.15 s BEFORE the line ends: the whole lot (both lessons), the arrow out left; then the finale's turn
    frame(E(114) - 0.15, fx - 40, fy + 10, SW, SH, zoom=Z * 1.0, rot=0.0, strength=0.28, light=(fx - 600, fy + 100), radius=3200)
