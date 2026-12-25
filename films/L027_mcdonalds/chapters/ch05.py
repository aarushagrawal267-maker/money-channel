"""Chapter 5  V · ONE RESTAURANT'S CHECKS  (lines 70-90).  Row 5 (y = 10,800), travelled LEFT -> RIGHT: lots 5A..5F at
x = 0, 5,400 ... 27,000.

Lots (ctx.st(5, k), k = 0..5 in visiting order):
    A k=0  lines 70-72  AN ILLUSTRATIVE EXAMPLE (a teal tag on "example"); P06 (a burger meal, a photo); $4M on "four",
                        OF SALES A YEAR; ≈ $3.99M on "average" (US FRANCHISED AVERAGE; how it is worked out in the note);
                        the restaurant's car park of 400 spaces: its stall lines are painted on on "million" (400 SPACES =
                        $4M OF SALES · ONE SPACE = $10,000 OF SALES)
    B k=1  lines 73-76  THE TERM SHEET, a RECREATION (PaperTable as a form filled in on the words): TERM 20 YEARS on
                        "document", ROYALTY 4% on "four", 5% IF NEW (FROM JAN 1, 2024) on "Five", ADVERTISING NOT LESS
                        THAN 4% on "four", INITIAL FEE $45,000 on "forty-five", RENT A % OF SALES on "Rent"; right three
                        material chips set in on their words: ROYALTY 4% (basswood), ADVERTISING 4%+ (grey), RENT ?%
                        (teal) and VARIES BY SITE on "varies". The sources appear after line 73 (rule 5)
    C k=2  lines 77-80  AN ADDING-MACHINE TAPE prints the estimate line by line: US FRANCHISED REVENUES $7.37B ÷ US
                        FRANCHISEE SALES $51.9B = 14.2% ("fourteen"), − ROYALTY 4% ("four"), RENT ≈ 10% ("ten"); then the
                        check: RENT, ALL MARKETS $10.4B ÷ SALES, CONVENTIONAL FRANCHISES $93.8B = ≈ 11% ("eleven"); right
                        TYPICAL RENT? on "typical", ≈ 10% on "ten" with an ESTIMATE tag on "estimate", A CHECK ≈ 11%
    D k=3  lines 81-84  THE 400 SPACES PAINTED (5A's car park, big): 16 basswood on "royalty" ($160K on "sixty"), 40 teal on
                        "rent" ($400K on "four"), 16 grey on "advertising" ($160K on "sixty", FUNDS MARKETING), the other
                        328 marked fresh white on "leaves" ($3.28M on "three"); a legend stall per row
    E k=4  lines 85-86  WHAT IT PAYS MCDONALD'S: $560K A YEAR on "five" (a wall planner's 12 months get their teal-and-
                        basswood strips on "year"), ÷ 12 = $46,667 A MONTH on "forty-seven" (one month lifts out), ÷ 365 =
                        $1,534 A DAY on "fifteen" (one day lights on "every"); 1B's teal ticket ≈ $1,500 A DAY is back on
                        arrival and is PUNCHED on "fifteen" (CHECKED: $1,534)
    F k=5  lines 87-90  THE FRANCHISEE'S OWN COSTS on a model tray (plain costs, no judgement): FOOD, CREW, UTILITIES,
                        EQUIPMENT, PROPERTY TAXES, INSURANCE, UPKEEP, LOANS set down on their words; ITS CUT: 14% OF SALES
                        on "sales", TAKEN BEFORE ANY COSTS on "profit"; COSTS UP (an arrow) on "rise"; ITS 14%: UNCHANGED
                        on "shrink"; a teal ? on "happens"; the teal arrow out RIGHT along the road, into the turn (U5)
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or are static. Nothing here is keyed after
E(90) + 0.4; scene.py adds the turn (U5, J6).
"""
import kit
from kit import Tag, Txt
from engine import Print

from items import (INK, MUTE, TEAL, TEAL_DEEP, WOOD_INK, Arrow, CarPark, Check, Chip, CostTray, LitTxt, Mount, PaperTable, Ping,
                   PunchTicket, Receipt, Tape, YearPlanner)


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

    N_ = F.EX_N

    # ================================================================ A  an illustrative example: lines 70-72
    ax, ay = ctx.st(5, 0)
    t_lay = L(70) - 0.6                                     # lot A is 5,400 px from J5: laid out before the turn ends
    t_ex = W(70, "example")
    t_4, t_mil, t_food = W(71, "four"), W(71, "million"), W(71, "food")
    t_avg = W(72, "average")
    add(Tag("AN ILLUSTRATIVE EXAMPLE", ax - 1740, ay - 720, 110, t_ex - 0.05, rgb=TEAL, text_rgb=(255, 255, 255), align="left"))
    pw = 1000
    ph = photo("P06", ax - 1230, ay - 95, pw, 1024 / 768, t_lay, -0.8)
    note("PHOTO: A BURGER MEAL (ILLUSTRATIVE)", ax - 1740, ay - 95 + ph / 2 + 125, t_lay, align="left", max_w=1100)
    mx = ax - 560
    add(Land(mx, ay - 230, 300, F.EX_SALES, t_4 - 0.02, fmt=lambda v: F.EX_SALES_S, align="left", spin_from=t_lay))
    add(LitTxt("OF SALES A YEAR", mx, ay - 95, 110, t_lay, t_food - 0.1, rgb=INK, align="left", track=0.05))
    add(Land(mx, ay + 175, 190, F.us_avg_sales, t_avg - 0.02, fmt=lambda v: "≈ " + F.US_AVG_S, align="left", spin_from=t_lay))
    add(LitTxt("US FRANCHISED AVERAGE", mx, ay + 275, 92, t_lay, t_avg + 0.1, rgb=INK, align="left", track=0.05))
    cp = add(CarPark(ax + 470, ay - 620, N_["sales"], 10, 31.0, 54.0, t_lay, lines_t=t_mil - 0.1, aisle=30.0, building=True))
    add(LitTxt(str(N_["sales"]) + " SPACES = " + F.EX_SALES_S + " OF SALES", ax + 470, cp.y + cp.height() + 160, 110, t_lay,
               t_mil + 0.4, rgb=INK, align="left", track=0.05, max_w=1300))
    add(LitTxt(F.SPACE_S, ax + 470, cp.y + cp.height() + 260, 92, t_lay, t_mil + 0.6, rgb=MUTE, align="left", track=0.05,
               max_w=1300))
    note("AVERAGE: US FRANCHISEE SALES " + F.US_FR_SALES_S + " ÷ " + F.US_FR_SHARE_S + " OF " + F.US_REST_S
         + " US RESTAURANTS  ·  " + F.SRC_K25_S, ax - 1740, ay + 645, t_lay, align="left", max_w=3480)
    note(F.EXAMPLE_NOTE, ax - 1740, ay + 750, E(70) + 0.05, align="left", max_w=3480)      # after line 70 (rule 5)
    frame(L(70) + 0.45, ax + 10, ay, SW, SH, rot=0.1, strength=0.28, light=(ax - 1200, ay - 300), radius=2800)
    frame(L(71) + 0.3, ax + 15, ay + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(ax - 200, ay - 150), radius=2800)
    frame(t_mil + 0.5, ax + 20, ay + 5, SW, SH, zoom=Z * 1.02, rot=-0.02, strength=0.28, light=(ax + 700, ay - 100), radius=2900)
    frame(L(72) + 0.3, ax + 25, ay + 10, SW, SH, zoom=Z * 1.028, rot=-0.08, strength=0.28, light=(ax - 300, ay + 150), radius=2800)
    frame(E(72) - 0.1, ax + 30, ay + 10, SW, SH, zoom=Z * 1.034, rot=-0.12, strength=0.28, light=(ax, ay + 200), radius=2900)

    # ================================================================ B  the term sheet: lines 73-76
    bx, by = ctx.st(5, 1)
    t_lay = L(73) - 0.5
    t_doc = W(73, "document")
    t_roy, t_r4, t_5 = W(74, "royalty"), W(74, "four"), W(74, "Five")
    t_a4, t_adv, t_45 = W(75, "four"), W(75, "advertising"), W(75, "forty-five")
    t_rent, t_var = W(76, "Rent"), W(76, "varies")
    t_src = E(73) + 0.05                                    # the sources (they name the document) after line 73: rule 5
    rows = [("TERM", F.TERM_S, True), ("ROYALTY", F.ROY_OLD_S, True),
            ("IF NEW, FROM " + F.ROY_NEW_FROM, F.ROY_NEW_S + " ROYALTY", False), ("ADVERTISING", F.AD_FDD_S, True),
            ("INITIAL FEE", F.INITIAL_FEE_S, True), ("RENT", "A % OF SALES", True)]
    vals = [t_doc - 0.05, t_r4 - 0.05, t_5 - 0.05, t_a4 - 0.05, t_45 - 0.05, t_rent + 0.05]
    hl = [(v_, i, v_ + 1.3) for i, v_ in enumerate(vals[:-1])] + [(vals[-1], len(rows) - 1)]
    add(PaperTable(bx - 640, by - 760, 2200, t_lay, "FRANCHISE TERMS, US  ·  " + F.RECREATION, "AS SUMMARISED  ·  SOURCES BELOW",
                   rows, row_h=132, size=80, hl=hl, rot=-0.5, vals=vals))
    chx, chw, chh = bx + 820, 900.0, 210.0
    add(Txt("EACH A % OF SALES", chx, by - 640, 92, t_lay, rgb=MUTE, align="left", track=0.06))
    add(Chip(chx, by - 540, chw, chh, t_lay, "wood", "ROYALTY  " + F.ROY_OLD_S, t_roy - 0.05))
    add(Chip(chx, by - 200, chw, chh, t_lay, "grey", "ADVERTISING  " + F.AD_S + "+", t_adv - 0.05))
    add(Chip(chx, by + 140, chw, chh, t_lay, "teal", "RENT  ?%", t_rent - 0.05))
    add(LitTxt("VARIES BY SITE", chx, by + 500, 110, t_lay, t_var - 0.05, rgb=TEAL_DEEP, align="left", track=0.06))
    fdd1, fdd2 = F.SRC_FDD.split("SUMMARISED BY ")
    note("SOURCE: " + fdd1 + "SUMMARISED BY", bx - 1740, by + 645, t_src, align="left", max_w=3480)
    note(fdd2 + "  ·  5%: " + F.SRC_RD, bx - 1740, by + 750, t_src, align="left", max_w=3480)
    frame(L(73) + 0.45, bx + 10, by, SW, SH, rot=0.1, strength=0.28, light=(bx - 600, by - 300), radius=2900)
    frame(L(74) + 0.3, bx + 15, by + 5, SW, SH, zoom=Z * 1.01, rot=0.05, strength=0.28, light=(bx - 500, by - 150), radius=2900)
    frame(t_5 + 0.3, bx + 20, by + 5, SW, SH, zoom=Z * 1.018, rot=0.0, strength=0.28, light=(bx - 300, by - 50), radius=2900)
    frame(L(75) + 0.3, bx + 25, by + 10, SW, SH, zoom=Z * 1.024, rot=-0.05, strength=0.28, light=(bx + 100, by + 50), radius=2900)
    frame(L(76) + 0.2, bx + 30, by + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.28, light=(bx + 900, by + 200), radius=2800)
    frame(E(76) - 0.1, bx + 35, by + 10, SW, SH, zoom=Z * 1.036, rot=-0.14, strength=0.28, light=(bx + 600, by + 250), radius=2900)

    # ================================================================ C  the estimate on a tape: lines 77-80
    cx, cy = ctx.st(5, 2)
    t_lay = L(77) - 0.5
    t_typ = W(77, "typical")
    t_ev, t_came, t_14 = W(78, "everything"), W(78, "came"), W(78, "fourteen")
    t_c4, t_10, t_est = W(79, "four"), W(79, "ten"), W(79, "estimate")
    t_cross, t_rw, t_was, t_11 = W(80, "cross"), W(80, "rent"), W(80, "was"), W(80, "eleven")
    lines = [("TYPICAL RENT, ESTIMATED  ·  US, 2025", "", t_lay, "head"),
             ("US FRANCHISED REVENUES", F.US_FR_REV_S, t_ev - 0.05, "plain"),
             ("÷ US FRANCHISEE SALES", F.US_FR_SALES_S, t_came - 0.05, "plain"),
             ("= FEES, AS A % OF SALES", F.US_FEE_S, t_14 - 0.05, "sum"),
             ("− ROYALTY", F.ROY_OLD_S, t_c4 - 0.05, "plain"),
             ("= RENT", F.RENT_RATE_S, t_10 - 0.05, "key"),
             ("", "", t_cross - 0.1, "rule"),
             ("CHECK  ·  RENT, ALL MARKETS", F.RENT_S, t_rw - 0.05, "plain"),
             ("÷ SALES, CONVENTIONAL FRANCHISES", F.CONV_SALES_S, t_was - 0.05, "plain"),
             ("= RENT, AS A % OF THOSE SALES", F.CONV_RENT_S, t_11 - 0.05, "sum")]
    add(Receipt(cx - 990, cy - 700, 1480, t_lay, lines, row_h=104, size=84))
    rx = cx - 60
    add(LitTxt("TYPICAL RENT?", rx, cy - 450, 120, t_lay, t_typ - 0.05, rgb=TEAL_DEEP, align="left", track=0.05))
    add(Land(rx, cy - 140, 320, F.EX_RENT_RATE, t_10 - 0.02, fmt=lambda v: F.RENT_RATE_S, align="left", rgb=TEAL_DEEP,
             spin_from=t_lay))
    add(LitTxt("RENT AS A % OF SALES", rx, cy - 20, 100, t_lay, t_10 + 0.1, rgb=INK, align="left", track=0.05))
    add(Tag("ESTIMATE", rx + tw(F.RENT_RATE_S, 320, 0.03) + 70, cy - 300, 110, t_est - 0.05, rgb=TEAL, text_rgb=(255, 255, 255),
            align="left"))
    add(LitTxt("A CHECK", rx, cy + 230, 110, t_lay, t_cross, rgb=INK, align="left", track=0.06))
    add(Land(rx, cy + 470, 230, F.conv_rent_rate, t_11 - 0.02, fmt=lambda v: F.CONV_RENT_S, align="left", spin_from=t_lay))
    add(LitTxt("WORLDWIDE, 2025", rx + tw(F.CONV_RENT_S, 230, 0.03) + 60, cy + 465, 100, t_lay, t_11 + 0.1, rgb=MUTE,
               align="left", track=0.05))
    note(F.RENT_EST_NOTE, cx - 1740, cy + 645, t_lay, align="left", max_w=3480)
    note("SOURCE: " + F.SRC_K25 + "  ·  US FRANCHISED REVENUES AND SALES, RENTS", cx - 1740, cy + 750, t_lay, align="left",
         max_w=3480)
    frame(L(77) + 0.45, cx + 10, cy, SW, SH, rot=0.1, strength=0.28, light=(cx + 600, cy - 350), radius=2700)
    frame(L(78) + 0.3, cx + 15, cy + 5, SW, SH, zoom=Z * 1.01, rot=0.05, strength=0.28, light=(cx - 1000, cy - 300), radius=2800)
    frame(L(79) + 0.3, cx + 20, cy + 5, SW, SH, zoom=Z * 1.018, rot=0.0, strength=0.28, light=(cx - 700, cy - 50), radius=2800)
    frame(t_10 + 0.3, cx + 25, cy + 10, SW, SH, zoom=Z * 1.024, rot=-0.05, strength=0.28, light=(cx + 500, cy - 150), radius=2800)
    frame(L(80) + 0.3, cx + 30, cy + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.28, light=(cx - 500, cy + 250), radius=2900)
    frame(E(80) - 0.1, cx + 35, cy + 10, SW, SH, zoom=Z * 1.036, rot=-0.14, strength=0.28, light=(cx + 300, cy + 300), radius=2900)

    # ================================================================ D  the 400 spaces painted: lines 81-84
    dx, dy = ctx.st(5, 3)
    t_lay = L(81) - 0.5
    t_roy2, t_160a = W(81, "royalty"), W(81, "sixty")
    t_rent2, t_400 = W(82, "rent"), W(82, "four")
    t_adv2, t_160b = W(83, "advertising"), W(83, "sixty")
    t_lv, t_328 = W(84, "leaves"), W(84, "three")
    head("THE " + F.EX_SALES_S + " RESTAURANT  ·  " + F.SPACE_S, dx - 1740, dy - 620, t_lay, align="left")
    r0, r1, r2 = N_["royalty"], N_["royalty"] + N_["rent"], N_["royalty"] + N_["rent"] + N_["ads"]
    add(CarPark(dx - 1720, dy - 470, N_["sales"], 10, 45.0, 76.0, t_lay, lines_t=t_lay - 2.0, aisle=44.0, sweep=0.6,
                paints=[(t_roy2 - 0.05, 0, r0, "wood"), (t_rent2 - 0.05, r0, r1, "teal"), (t_adv2 - 0.05, r1, r2, "grey"),
                        (t_lv - 0.05, r2, N_["sales"], "plain")]))
    lx, vx = dx + 300, dx + 460
    rows_d = [(-380, "wood", t_roy2, t_160a, F.ex_royalty, F.EX_ROY_S, WOOD_INK, "ROYALTY " + F.ROY_OLD_S, N_["royalty"], ""),
              (-100, "teal", t_rent2, t_400, F.ex_rent, F.EX_RENT_S, TEAL_DEEP, "RENT " + F.RENT_RATE_S, N_["rent"], ""),
              (180, "grey", t_adv2, t_160b, F.ex_ads, F.EX_ADS_S, INK, "ADVERTISING " + F.AD_S, N_["ads"], "FUNDS MARKETING"),
              (460, "plain", t_lv, t_328, F.ex_left, F.EX_LEFT_S, INK, "LEFT", N_["left"], "")]
    for (yy, mat, t_p, t_v, val, val_s, col, lab, n_, extra) in rows_d:
        add(CarPark(lx, dy + yy - 150, 1, 1, 70.0, 120.0, t_lay, lines_t=t_lay - 2.0, paints=[(t_p - 0.05, 0, 1, mat)], sfx=False))
        add(Land(vx, dy + yy, 170, val, t_v - 0.02, fmt=(lambda s__: (lambda v: s__))(val_s), align="left", rgb=col,
                 spin_from=t_lay))
        add(LitTxt(lab + "  ·  " + str(n_) + " SPACES", vx, dy + yy + 95, 92, t_lay, t_p, rgb=INK, align="left", track=0.05,
                   max_w=1300))
        if extra:
            add(LitTxt(extra, dx + 1780, dy + yy, 92, t_lay, t_v + 0.4, rgb=MUTE, align="right", track=0.05))
    note(F.EXAMPLE_NOTE + "  ·  RENT " + F.RENT_RATE_S + " IS AN ESTIMATE", dx - 1740, dy + 645, t_lay, align="left",
         max_w=3480)
    note("ONE SPACE = 1/" + str(N_["sales"]) + " OF " + F.EX_SALES_LONG_S + " IN SALES  ·  TERMS: FDD SUMMARIES (ENTREPRENEUR, "
         "FRANCHISE CHATTER)", dx - 1740, dy + 750, t_lay, align="left", max_w=3480)
    frame(L(81) + 0.45, dx + 10, dy, SW, SH, rot=0.1, strength=0.28, light=(dx - 800, dy - 100), radius=2900)
    frame(t_160a + 0.2, dx + 15, dy + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(dx + 200, dy - 250), radius=2900)
    frame(L(82) + 0.2, dx + 20, dy + 5, SW, SH, zoom=Z * 1.02, rot=-0.02, strength=0.28, light=(dx - 100, dy - 100), radius=2900)
    frame(L(83) + 0.3, dx + 25, dy + 10, SW, SH, zoom=Z * 1.026, rot=-0.06, strength=0.28, light=(dx + 300, dy + 100), radius=2900)
    frame(L(84) + 0.2, dx + 30, dy + 10, SW, SH, zoom=Z * 1.032, rot=-0.1, strength=0.28, light=(dx, dy + 200), radius=3000)
    frame(E(84) - 0.1, dx + 35, dy + 10, SW, SH, zoom=Z * 1.036, rot=-0.14, strength=0.28, light=(dx + 400, dy + 250), radius=3000)

    # ================================================================ E  a year, a month, a day: lines 85-86
    ex, ey = ctx.st(5, 4)
    t_lay = L(85) - 0.5
    t_560, t_yr = W(85, "five"), W(85, "year")
    t_47, t_mo, t_15, t_every = W(86, "forty-seven"), W(86, "month"), W(86, "fifteen"), W(86, "every")
    head("WHAT THE " + F.EX_SALES_S + " RESTAURANT PAYS MCDONALD'S  ·  ROYALTY + RENT", ex - 1740, ey - 620, t_lay, align="left")
    add(Land(ex - 1740, ey - 300, 250, F.ex_to_mcd, t_560 - 0.02, fmt=lambda v: F.EX_TO_MCD_S, align="left", rgb=TEAL_DEEP,
             spin_from=t_lay))
    add(LitTxt("A YEAR", ex - 1740 + tw(F.EX_TO_MCD_S, 250, 0.03) + 45, ey - 300, 120, t_lay, t_560 + 0.1, rgb=INK, align="left",
               track=0.05))
    vx2 = ex - 1490
    add(Txt("÷ " + str(F.MONTHS), ex - 1740, ey - 40, 100, t_lay, rgb=MUTE, align="left", track=0.04))
    add(Land(vx2, ey - 40, 190, F.ex_month, t_47 - 0.02, fmt=lambda v: F.EX_MONTH_S, align="left", spin_from=t_lay))
    add(LitTxt("A MONTH", vx2 + tw(F.EX_MONTH_S, 190, 0.03) + 40, ey - 40, 110, t_lay, t_47 + 0.1, rgb=INK, align="left",
               track=0.05))
    add(Txt("÷ " + str(F.DAYS), ex - 1740, ey + 270, 100, t_lay, rgb=MUTE, align="left", track=0.04))
    add(Land(vx2, ey + 270, 250, F.ex_day, t_15 - 0.02, fmt=lambda v: F.EX_DAY_S, align="left", rgb=TEAL_DEEP, spin_from=t_lay))
    add(LitTxt("A DAY", vx2 + tw(F.EX_DAY_S, 250, 0.03) + 45, ey + 270, 120, t_lay, t_15 + 0.1, rgb=INK, align="left",
               track=0.05))
    yp = add(YearPlanner(ex - 390, ey - 430, 4, 3, 200.0, 165.0, t_lay, t_yr - 0.1, t_mo - 0.05, t_every - 0.05,
                         split=F.ex_rent / F.ex_to_mcd, gap=24.0))
    add(Ping(*yp.day_xy(), t_every, r=120, rings=2))
    add(Txt("TEAL = RENT", ex - 390, ey + 240, 84, t_lay, rgb=MUTE, align="left", track=0.05))
    add(Txt("BASSWOOD = ROYALTY", ex - 390, ey + 335, 84, t_lay, rgb=MUTE, align="left", track=0.05))
    add(PunchTicket(ex + 1170, ey - 190, 1120, 280, t_lay, F.TEASE_DAY_S, "ONE EXAMPLE RESTAURANT  ·  CHAPTER V", t_15 + 0.05,
                    rot=-2.5, sfx=True))
    add(Txt("THE TICKET FROM LOT 1B", ex + 1170, ey + 120, 92, t_lay, rgb=MUTE, track=0.06))
    ck = "CHECKED: " + F.EX_DAY_S + " A DAY"
    add(LitTxt(ck, ex + 1130, ey + 300, 110, t_lay, t_15 + 0.3, rgb=TEAL_DEEP, track=0.05))
    add(Check(ex + 1130 + tw(ck, 110, 0.05) / 2 + 85, ey + 262, 120, t_15 + 0.3, rgb=TEAL_DEEP, sfx=False))
    note(F.EXAMPLE_NOTE, ex - 1740, ey + 645, t_lay, align="left", max_w=3480)
    note(F.RENT_EST_NOTE, ex - 1740, ey + 750, t_lay, align="left", max_w=3480)
    frame(L(85) + 0.45, ex + 10, ey, SW, SH, rot=0.1, strength=0.28, light=(ex - 900, ey - 250), radius=2800)
    frame(t_560 + 0.3, ex + 15, ey + 5, SW, SH, zoom=Z * 1.014, rot=0.04, strength=0.28, light=(ex - 500, ey - 200), radius=2800)
    frame(L(86) + 0.3, ex + 20, ey + 5, SW, SH, zoom=Z * 1.022, rot=-0.02, strength=0.28, light=(ex - 600, ey), radius=2800)
    frame(t_15 + 0.3, ex + 25, ey + 10, SW, SH, zoom=Z * 1.03, rot=-0.08, strength=0.28, light=(ex + 500, ey + 50), radius=2900)
    frame(E(86) - 0.1, ex + 30, ey + 10, SW, SH, zoom=Z * 1.034, rot=-0.12, strength=0.28, light=(ex + 300, ey + 100), radius=3000)

    # ================================================================ F  the franchisee's own costs: lines 87-90
    fx, fy = ctx.st(5, 5)
    t_lay = E(86) - 0.2                                    # line 86's 0.9 s pause: laid out before the glide starts
    ic = [("food", W(87, "food")), ("crew", W(87, "crew")), ("power", W(87, "utilities")), ("fryer", W(87, "equipment")),
          ("tax", W(88, "property")), ("shield", W(88, "insurance")), ("wrench", W(88, "upkeep")), ("loan", W(88, "loans"))]
    labs = ["FOOD", "CREW", "UTILITIES", "EQUIPMENT", "PROPERTY TAXES", "INSURANCE", "UPKEEP", "LOANS"]
    t_sales, t_prof = W(89, "sales"), W(89, "profit")
    t_rise, t_shr, t_hap, t_fall = W(90, "rise"), W(90, "shrink"), W(90, "happens"), W(90, "fall")
    head("THE FRANCHISEE'S OWN COSTS  ·  FROM THE " + F.EX_LEFT_S + " LEFT", fx - 1740, fy - 620, t_lay, align="left")
    tray = add(CostTray(fx - 1740, fy - 520, 2150, 1000, t_lay, [(k_, t_ - 0.05) for (k_, t_) in ic], cols=4, icon=290.0))
    for k, (lab, (k_, t_)) in enumerate(zip(labs, ic)):
        x_, _ = tray.cell_xy(k)
        add(LitTxt(lab, x_, tray.label_y(k), 92, t_lay, t_, rgb=INK, track=0.05, max_w=tray.cw - 40))
    rx2 = fx + 580
    add(Txt("ITS CUT", rx2, fy - 460, 110, t_lay, rgb=MUTE, align="left", track=0.08))
    add(Land(rx2, fy - 250, 170, F.EX_CUT, t_sales - 0.02, fmt=lambda v: F.EX_CUT_S + " OF SALES", align="left", rgb=TEAL_DEEP,
             spin_from=t_lay))
    add(LitTxt("TAKEN BEFORE ANY COSTS", rx2, fy - 130, 92, t_lay, t_prof, rgb=INK, align="left", track=0.05))
    add(Arrow((fx + 490, fy + 330), (fx + 490, fy + 20), t_rise - 0.05, dur=0.4, width=18, head=70, rgb=MUTE, sfx=True))
    add(LitTxt("COSTS UP", rx2, fy + 230, 110, t_lay, t_rise, rgb=INK, align="left", track=0.06))
    add(LitTxt("ITS " + F.EX_CUT_S + ": UNCHANGED", rx2, fy + 420, 110, t_lay, t_shr - 0.05, rgb=TEAL_DEEP, align="left",
               track=0.05))
    add(Ping(rx2 + tw(F.EX_CUT_S, 170, 0.03) / 2, fy - 310, t_shr - 0.05, r=170, rings=2))
    add(Txt("?", fx + 1580, fy + 560, 360, t_hap - 0.05, rgb=TEAL_DEEP))
    note("THE 10-K: FRANCHISEES GENERALLY COVER A SITE'S TAXES, INSURANCE, UPKEEP", fx - 1740, fy + 645, t_lay, align="left",
         max_w=3000)
    note("AN ILLUSTRATIVE EXAMPLE  ·  " + "  ·  ".join(F.NOT_ADVICE.split(" · ")[:2]), fx - 1740, fy + 750, t_lay,
         align="left", max_w=3000)
    vx_, vy_ = ctx.along(5, 5)
    add(Arrow((fx + 1500, fy + 760), (fx + 1500 + vx_ * 560, fy + 760), t_fall + 0.05, dur=0.4, width=20, head=85, rgb=TEAL,
              sfx=True))
    frame(L(87) + 0.45, fx + 10, fy, SW, SH, rot=0.1, strength=0.28, light=(fx - 900, fy - 250), radius=2800)
    frame(L(88) + 0.3, fx + 15, fy + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(fx - 700, fy + 200), radius=2800)
    frame(L(89) + 0.3, fx + 20, fy + 5, SW, SH, zoom=Z * 1.02, rot=-0.02, strength=0.28, light=(fx + 900, fy - 250), radius=2700)
    frame(L(90) + 0.3, fx + 25, fy + 10, SW, SH, zoom=Z * 1.026, rot=-0.08, strength=0.28, light=(fx + 700, fy + 200), radius=2800)
    # last key 0.15 s BEFORE the line ends: the camera follows the road out into the turn
    frame(E(90) - 0.15, fx + 60, fy + 20, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.28, light=(fx + 1200, fy + 300), radius=2900)
