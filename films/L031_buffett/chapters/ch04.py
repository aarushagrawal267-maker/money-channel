"""Chapter 4  IV · GOING BIG  (lines 46-58: GEICO's other half, the float, the bet, 2008, BNSF, Apple, 1995-2018).
Storey 4 (y = -8,100), travelled RIGHT -> LEFT: looms 4A..4F at x = 27,000, 21,600 ... 0 (4A sits 5,400 px left of J4).

Looms (ctx.st(4, k), k = 0..5 in visiting order):
    A k=0  line 46      1995 · GEICO: two cloth swatches with pinked edges: ALREADY OWNED (about half, via GEICO's buybacks;
                        a cobalt edge) and THE OTHER HALF (pale, dashed) whose $2.3 BILLION lands on "two point three" (the
                        swatch turns solid); on "half" a cobalt zig-zag stitch sews the seam and WHOLLY OWNED · 2 JAN 1996
                        is tagged on "Geico"
    B k=1  line 47      THE FLOAT, ONE BOBBIN = $1 BILLION: the camera arrives pushed in (zoom 1.15) on 1990's 1.6 bobbins
                        (the end of 3F's ladder) with the bare bobbins of a 7 x 4 grid at the edge of the frame; on
                        "twenty-seven" it pulls back to the whole loom as 27.9 bobbins wind and $27.9 BILLION lands; a cobalt
                        arrow joins the two, ×17 IN TEN YEARS · COMPUTED (the jump is felt by the camera)
    C k=2  lines 48-50  THE BET · 19 DEC 2007 (on "December"): two EMPTY bobbin creels side by side (OPEN LOOP B: chapter VI
                        fills them; items.Creel, 6 x 4 pegs each, ONE BOBBIN = $100,000 there): INDEX FUND (S&P 500, HIS
                        PICK) vs 5 FUNDS-OF-FUNDS (200+ HEDGE FUNDS INSIDE, PICKED BY PROTÉGÉ PARTNERS, lit on "Protégé");
                        2008-2017 on "ten years"; THE PRIZE $1,000,000 lands on "million", TO CHARITY on "charity", and the
                        tag THE RESULT: CHAPTER VI
    D k=3  line 51      2008: P04 (the NYSE floor, credited as an earlier archive photo, NOT 2008); two drop gauges on one
                        scale (0 .. −50%): S&P 500 falls to −37.0% on "thirty-seven", BERKSHIRE (cobalt) to −31.8% past the
                        dashed 1/3 tick on "nearly"; the table's row, 2025 letter
    E k=4  lines 52-55  2009 · BNSF (on "BNSF"), 3 NOV 2009, THE 77.4% NOT YET OWNED · $100 A SHARE; a plain train of 11
                        flatcars (ILLUSTRATION, no livery, no lettering) rolls in from the right on "railroad" carrying 44
                        bare bobbins, which wind on "forty-four" (34 cobalt + 10 GREY = the debt): ≈ $44 BILLION, INCL. $10
                        BILLION OF BNSF DEBT, LARGEST IN BERKSHIRE'S HISTORY (on "biggest"); the release page (RECREATION:
                        Q_BNSF) highlighted as read; $4.4 BILLION · 2025 lands on "four billion" (5-YEAR AVERAGE $4.1 BILLION)
    F k=5  lines 56-58  APPLE (on "Apple") FROM LATE 2016, P03 (Apple's former HQ, credited); 1 BILLION+ SHARES BY JULY 2018
                        (split-adjusted) on "billion shares"; 36 bobbins wind and ≈ $36 BILLION (cost at end-2018) lands on
                        "thirty-six"; FLOAT · 2018: 123 bobbins (a wall) wind and $123 BILLION lands on "one hundred" (one
                        scale, ONE BOBBIN = $1 BILLION); on "old mill" the camera pulls back to the whole bay and the
                        storey SPINS UP: its line shaft, every belt and the floor machines run at full speed by "machine"
                        (MillBoard.spinup; they keep running for the rest of the film); the cobalt arrow out LEFT.
Every number comes from ctx.F (facts.py: stage 1's FILM BLOCK + the stage 2 and 3 blocks). Facts land with Land (no
roll); windings, swatches, gauges and the train are pictures. Nothing is added after E(58) + 0.4; scene.py adds the turn.
Rule 4: no typed string repeats 3+ spoken words (the quote is on its typed page only).
"""
import kit
from kit import Txt
from engine import Print

from items import (COBALT, COBALT_DEEP, INK, MUTE, Arrow, Bobbins, Clips, Creel, DropGauge, LetterPage, LitTxt, Ping,
                   Swatches, Train, Veil, wrap_words)

GREY = (92, 86, 84)                 # neutral thread / fills (money paid, not at work)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note = ctx.add, ctx.frame, ctx.head, ctx.note

    def Land(*a, **k):
        return add(ctx.Land(*a, **k))
    SW, SH = ctx.SW, ctx.SH
    res = doc.res()
    tw = lambda s_, size, font="cond", track=0.04: kit.text_width(res, s_, size, font, track)     # noqa: E731

    def tag(text, x, y, t, size=84, rgb=COBALT):
        """a cobalt tag (TOP-LEFT at x, y), light type"""
        tg = kit.Tag(text, 0, 0, size, t, rgb=rgb, text_rgb=(248, 246, 238))
        tg.x = x + tg.width(res) / 2
        tg.y = y
        return add(tg)

    def photo(key, x, y, w, aspect, t_in, rot=0.0):
        h = w / aspect
        add(Print(key, x, y, w, rot=rot, t_in=t_in, border=0.03, pin=False, sfx=False))
        add(Clips(x, y - h / 2 - w * 0.03, w, t_in, rot=rot))
        return h

    def spread(lines, t_a, t_b):
        """highlight times for typed lines, spread over t_a .. t_b by their character offsets"""
        n = sum(len(s_) + 1 for s_ in lines)
        out, k = [], 0
        for i, s_ in enumerate(lines):
            out.append((i, t_a + (t_b - t_a) * k / n))
            k += len(s_) + 1
        return out

    zy = ctx.row_y(4)

    # ================================================================ A  GEICO's other half, 1995: line 46
    ax, ay = ctx.st(4, 0)
    t_lay = L(46) - 0.6
    t_95, t_23, t_half, t_gei = W(46, "nineteen ninety"), W(46, "two point"), W(46, "half"), W(46, "Geico")
    head("1995", ax - 1760, ay - 650, t_lay, align="left")
    add(Txt(F.GEICO_NAME, ax - 1760, ay - 380, 230, t_lay, rgb=INK, align="left", track=0.03, font="slab"))
    sx_, sy_, swd, sht = ax + 120, ay + 190, 1500, 820
    add(Swatches(sx_, sy_, swd, sht, t_lay, t_23 - 0.05, t_half - 0.1, gap=80))
    lc, rc = sx_ - 40 - swd / 2, sx_ + 40 + swd / 2            # the two swatches' centres
    add(Txt(F.GEICO_OWNED_S[0], lc, sy_ + 10, 120, t_lay, rgb=INK, track=0.06))
    note(F.GEICO_OWNED_S[1], lc, sy_ + 125, t_lay, size=78)
    add(Txt("BERKSHIRE'S HALF", lc, sy_ + 225, 84, t_lay, rgb=COBALT_DEEP, track=0.06))
    add(LitTxt(F.GEICO_OTHER_S[0], rc, sy_ - 120, 120, t_lay, t_23 - 0.1, track=0.06))
    Land(rc, sy_ + 150, 230, F.GEICO_HALF_PRICE / 1e9, t_23 - 0.05, fmt=lambda v: F.GEICO_HALF_S, rgb=COBALT_DEEP,
         font="slab", spin_from=t_lay, max_w=1300, track=0.01)
    add(LitTxt(F.GEICO_OTHER_S[1], rc, sy_ + 270, 84, t_lay, t_95, track=0.06))
    tag(F.GEICO_WHOLLY_S, rc - swd / 2 + 10, ay - 445, t_gei - 0.05, size=84)
    note(F.SRC_GEICO95, ax - 1760, ay + 735, t_lay, align="left", size=74)
    frame(L(46) + 0.45, ax - 6, ay + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.26, radius=3200, light=(ax - 600, ay))
    frame(t_23 + 0.25, ax - 2, ay + 2, SW, SH, zoom=0.895, rot=-0.01, strength=0.27, radius=3200, light=(ax + 900, ay + 150))
    frame(E(46) - 0.15, ax + 3, ay, SW, SH, zoom=0.90, rot=0.02, strength=0.27, radius=3100, light=(ax + 200, ay + 100))

    # ================================================================ B  the float in 2000, ONE BOBBIN = $1 BILLION: 47
    bx, by = ctx.st(4, 1)
    t_lay = L(47) - 0.6
    t_2000, t_flt, t_279 = W(47, "two thousand"), W(47, "float"), W(47, "twenty-seven")
    head("THE FLOAT", bx - 1760, by - 650, t_lay, align="left")
    note(F.UNIT_BILLION, bx + 1760, by - 650, t_lay, align="right", size=96, rgb=COBALT_DEEP)
    bw_, bh_, pxb, pyb = 120, 230, 165, 270
    # 1990: 1.6 bobbins (the end of 3F's ladder)
    b90 = bx - 1600
    add(Txt("1990", b90 - 60, by - 140, 130, t_lay, rgb=INK, align="left", track=0.03, font="slab"))
    add(Bobbins(b90, by + 160, 2, 1, pxb, pyb, bw_, bh_, t_lay, lit=F.FLOAT_BOB[1990]))
    add(Txt(F.FLOAT_1990_S, b90 + pxb / 2, by + 390, 84, t_lay, rgb=INK, track=0.04))
    note(F.FLOAT_1990_BOB_S, b90 + pxb / 2, by + 480, t_lay, size=76)
    # 2000: 27.9 bobbins in a 7 x 4 grid, wound on "twenty-seven"
    g0x, g0y = bx - 700, by - 275
    n00 = F.FLOAT_BOB_2000
    add(Bobbins(g0x, g0y, 7, 4, pxb, pyb, bw_, bh_, t_lay, order="up",
                lit=lambda t, a_=t_279: n00 * kit.clamp((t - a_ + 0.15) / 1.1)))
    add(Arrow((b90 + pxb + 110, by + 160), (g0x - 110, by + 160), t_279 - 0.05, dur=0.4, width=16, head=60, rgb=COBALT))
    rx = bx + 640
    add(LitTxt("2000", rx, by - 330, 130, t_lay, t_2000 - 0.05, align="left", track=0.03, font="slab"))
    Land(rx, by + 20, 330, n00, t_279 - 0.05, fmt=lambda v: F.FLOAT_2000_S.split(" ")[0], align="left",
         rgb=COBALT_DEEP, font="slab", spin_from=t_lay, track=0.0)
    add(LitTxt("BILLION", rx, by + 190, 130, t_lay, t_279, align="left", track=0.06))
    Land(rx, by + 300, 84, n00, t_279 + 0.3, fmt=lambda v: F.FLOAT_BOB_2000_S, align="left", rgb=INK, spin_from=t_lay,
         track=0.05)
    Land(rx, by + 435, 84, F.FLOAT_JUMP, t_279 + 0.6, fmt=lambda v: F.FLOAT_JUMP_S, align="left", rgb=COBALT_DEEP,
         spin_from=t_lay, track=0.04, max_w=1100)
    note("2014 LETTER, FLOAT TABLE", rx, by + 600, t_lay, align="left", size=74)
    # camera: arrive pushed in on 1990 (the end of the old ladder); pull back on "twenty-seven" to feel the jump
    ctx.cam(L(47) + 0.45, bx - 1100, by - 120, 1.15, -0.05, radius=1700, strength=0.26, light=(bx - 1500, by + 100))
    ctx.cam(t_279 - 0.1, bx - 1080, by - 118, 1.155, -0.03, radius=1700, strength=0.26, light=(bx - 1400, by + 100))
    frame(t_279 + 0.75, bx - 4, by + 2, SW, SH, zoom=0.89, rot=0.0, strength=0.24, radius=3400, light=(bx + 100, by + 50))
    frame(E(47) - 0.15, bx + 2, by, SW, SH, zoom=0.90, rot=0.02, strength=0.27, radius=3200, light=(bx + 600, by))

    # ================================================================ C  THE BET (open loop B): lines 48-50
    cx, cy = ctx.st(4, 2)
    t_lay = L(48) - 0.6
    t_dec, t_bet, t_pro = W(48, "December"), W(48, "bet"), W(48, "Protégé")
    t_10y, t_idx, t_5f = W(49, "ten years"), W(49, "index"), W(49, "five funds")
    t_prize, t_mil, t_char = W(50, "prize"), W(50, "million"), W(50, "charity")
    head("THE BET", cx - 1760, cy - 650, t_lay, align="left")
    add(LitTxt(F.BET_MADE_S, cx - 1760 + tw("THE BET", 104, "cond", 0.07) + 60, cy - 650, 104, t_lay, t_dec - 0.05,
               align="left", track=0.05))
    add(LitTxt(F.BET_YEARS_S, cx + 1760, cy - 650, 104, t_lay, t_10y - 0.05, align="right", track=0.05))
    note(F.SRC_BET, cx + 1760, cy - 560, t_lay, align="right", size=72)
    cols, rows = F.BET_RACK
    rk_w, rk_h, rk_y = 1150, 720, cy - 25
    for k_, (rxx, (nm, sub), sub2, t_nm, t_sub) in enumerate((
            (cx - 950, F.BET_SIDES_S[0], "HIS PICK", t_idx, t_bet),
            (cx + 950, F.BET_SIDES_S[1], F.BET_PICKED_S, t_5f, t_pro))):
        add(Creel(rxx, rk_y, rk_w, rk_h, cols, rows, t_lay, lit=0.0))
        add(LitTxt(nm, rxx, cy - 440, 130, t_lay, t_nm - 0.05, track=0.02, font="slab"))
        add(LitTxt(sub, rxx, cy + 450, 84, t_lay, t_nm + 0.1, track=0.05))
        add(LitTxt(sub2, rxx, cy + 545, 84, t_lay, t_sub - 0.05, track=0.05,
                   rgb=COBALT_DEEP if k_ == 1 else INK))
    add(Txt("VS", cx, cy + 40, 150, t_lay, rgb=MUTE, track=0.04, font="slab"))
    py_ = cy + 725
    add(LitTxt("THE PRIZE", cx - 1760, py_, 92, t_lay, t_prize - 0.05, align="left", track=0.08))
    px_ = cx - 1760 + tw("THE PRIZE", 92, "cond", 0.08) + 50
    Land(px_, py_, 170, F.BET["prize"], t_mil - 0.05, fmt=lambda v: F.BET_PRIZE_S, align="left", rgb=COBALT_DEEP,
         font="slab", spin_from=t_lay, track=0.01)
    add(LitTxt(F.BET_CHARITY_S, px_ + tw(F.BET_PRIZE_S, 170, "slab", 0.01) + 50, py_, 110, t_lay, t_char - 0.05,
               align="left", track=0.06))
    tag(F.BET_LOOP_S, cx + 920, cy + 625, t_mil + 0.55, size=80)
    frame(L(48) + 0.45, cx - 6, cy + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.26, radius=3300, light=(cx - 800, cy - 400))
    frame(t_pro + 0.2, cx - 3, cy + 2, SW, SH, zoom=0.895, rot=-0.02, strength=0.26, radius=3300, light=(cx + 950, cy + 300))
    frame(t_idx + 0.1, cx - 1, cy + 1, SW, SH, zoom=0.897, rot=0.0, strength=0.26, radius=3300, light=(cx - 950, cy - 100))
    frame(t_5f + 0.3, cx + 1, cy, SW, SH, zoom=0.90, rot=0.01, strength=0.26, radius=3400, light=(cx + 950, cy - 100))
    frame(t_mil + 0.25, cx + 3, cy - 1, SW, SH, zoom=0.903, rot=0.03, strength=0.27, radius=3200, light=(cx - 800, cy + 500))
    frame(E(50) - 0.15, cx + 5, cy - 2, SW, SH, zoom=0.905, rot=0.04, strength=0.26, radius=3400, light=(cx, cy + 300))

    # ================================================================ D  2008: line 51
    dx, dy = ctx.st(4, 3)
    t_lay = L(51) - 0.6
    t_08, t_37, t_brk, t_nearly = W(51, "two thousand eight"), W(51, "thirty-seven"), W(51, "Berkshire"), W(51, "nearly")
    phw = 1560
    phh = photo("P04", dx - 880, dy - 90, phw, 1024 / 695, t_lay, rot=-0.6)
    note(F.PHOTO_NYSE_S[0], dx - 1660, dy - 90 + phh / 2 + 120, t_lay, align="left", size=74, rgb=INK)
    note(F.PHOTO_NYSE_S[1], dx - 1660, dy - 90 + phh / 2 + 210, t_lay, align="left", size=72)
    gx0 = dx + 160
    add(LitTxt("2008", gx0, dy - 640, 130, t_lay, t_08 - 0.05, align="left", track=0.03, font="slab"))
    note(F.SRC_CRASH, gx0, dy - 545, t_lay, align="left", size=72, max_w=1600)
    g_top, g_h = dy - 330, 860
    gs, gb = dx + 600, dx + 1330
    add(DropGauge(gs, g_top, g_h, -F.TABLE[2008][1], t_lay, t_37 - 0.15, vmax=50, rgb=GREY, labels=True))
    add(DropGauge(gb, g_top, g_h, -F.TABLE[2008][0], t_lay, t_brk + 0.25, vmax=50, rgb=COBALT, labels=False, third=True,
                  dur=0.9))
    add(LitTxt("S&P 500", gs, dy - 420, 100, t_lay, t_37 - 0.1, track=0.05))
    add(LitTxt("BERKSHIRE", gb, dy - 420, 100, t_lay, t_brk - 0.05, track=0.05))
    third_y = g_top + g_h * (100 / 3) / 50
    add(Txt(F.CRASH_THIRD_S, gb + 160, third_y + 30, 84, t_lay, rgb=INK, align="left", track=0.02))
    Land(gs, dy + 700, 160, F.TABLE[2008][1], t_37 - 0.05, fmt=lambda v: F.CRASH_SP_S, rgb=INK, font="slab",
         spin_from=t_lay, track=0.0)
    Land(gb, dy + 700, 160, F.TABLE[2008][0], t_nearly - 0.05, fmt=lambda v: F.CRASH_BRK_S, rgb=COBALT_DEEP, font="slab",
         spin_from=t_lay, track=0.0)
    frame(L(51) + 0.45, dx - 6, dy + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.26, radius=3200, light=(dx - 900, dy - 100))
    frame(t_37 + 0.2, dx - 2, dy + 2, SW, SH, zoom=0.895, rot=-0.01, strength=0.27, radius=3200, light=(dx + 600, dy + 100))
    frame(t_nearly + 0.2, dx + 2, dy, SW, SH, zoom=0.90, rot=0.02, strength=0.28, radius=3100, light=(dx + 1300, dy + 150))
    frame(E(51) - 0.15, dx + 5, dy - 2, SW, SH, zoom=0.903, rot=0.04, strength=0.28, radius=3100, light=(dx + 1000, dy + 200))

    # ================================================================ E  BNSF: lines 52-55
    ex, ey = ctx.st(4, 4)
    t_lay = L(52) - 0.6
    t_09, t_rest, t_rail, t_bnsf = W(52, "two thousand nine"), W(52, "rest"), W(52, "railroad"), W(52, "BNSF")
    t_44, t_debt, t_big = W(53, "forty-four"), W(53, "debt"), W(53, "biggest")
    t_all, t_econ, t_fut, t_us = W(54, "all-in"), W(54, "economic"), W(54, "future"), W(54, "United")
    t_pays, t_4b = W(55, "pays"), W(55, "four billion")
    lx = ex - 1760
    head("2009  ·  A RAILROAD", lx, ey - 650, t_lay, align="left")
    add(LitTxt(F.BNSF_NAME, lx, ey - 330, 300, t_lay, t_bnsf - 0.05, align="left", track=0.02, font="slab"))
    nx_ = lx + tw(F.BNSF_NAME, 300, "slab", 0.02) + 70
    add(LitTxt(F.BNSF_DATE_S, nx_, ey - 440, 104, t_lay, t_09 - 0.05, align="left", track=0.05))
    add(Txt(F.BNSF_REST_S, nx_, ey - 345, 80, t_rest - 0.05, rgb=INK, align="left", track=0.04, max_w=1250))
    Land(lx, ey - 40, 210, F.BNSF["deal_value"] / 1e9, t_44 - 0.05, fmt=lambda v: F.BNSF_DEAL_S, align="left",
         rgb=COBALT_DEEP, font="slab", spin_from=t_lay, track=0.01, max_w=1700)
    add(Txt(F.BNSF_DEBT_S, lx, ey + 70, 92, t_debt - 0.05, rgb=INK, align="left", track=0.05))
    add(LitTxt(F.BNSF_BIGGEST_S, lx, ey + 180, 92, t_lay, t_big - 0.05, align="left", track=0.05))
    add(LitTxt(F.UNIT_BILLION + "  ·  GREY = DEBT", lx, ey + 330, 80, t_lay, t_44, align="left", track=0.05,
               rgb=COBALT_DEEP))
    note(F.ILLUSTRATION + " (THE TRAIN)", lx, ey + 425, t_lay, align="left", size=72)
    # the release page (RECREATION: only the published words)
    pw, ph_ = 1240, 820
    qlines = wrap_words(res, F.Q_BNSF, 80, pw * 0.80)
    qpx, qpy = ex + 1130, ey - 300
    qhi = spread(qlines, t_all - 0.15, t_us - 0.1)
    add(LetterPage(qpx, qpy, pw, ph_, t_lay, qlines, size=80, header="BERKSHIRE / BNSF · 3 NOV 2009",
                   footer="RECREATION · PUBLISHED WORDS", hi=qhi, at=1, rows=8, rot=0.8, hsize=62))
    add(Clips(qpx, qpy - ph_ / 2, pw, t_lay, rot=0.8))
    # the dividend (line 55)
    dvx = ex + 420
    add(LitTxt("2025 DIVIDEND TO BERKSHIRE", dvx, ey + 225, 84, t_lay, t_pays, align="left", track=0.05))
    Land(dvx, ey + 375, 150, F.BNSF["div_2025"] / 1e9, t_4b - 0.05, fmt=lambda v: F.BNSF_DIV_S, align="left",
         rgb=COBALT_DEEP, font="slab", spin_from=t_lay, track=0.01, max_w=1150)
    note(F.BNSF_AVG_S + "  ·  2025 LETTER", dvx, ey + 455, t_4b + 0.3, align="left", size=72, max_w=1300)
    # the train: 11 flatcars x 4 bobbins rolls in on "railroad"; 34 wind cobalt + 10 grey (the debt) on "forty-four"
    nb = sum(F.BNSF_BOB)
    add(Train(ex - 1700, ex + 1700, ey + 745, 11, 4, t_lay, t_rail - 0.5, 1.3,
              lit=lambda t, a_=t_44: nb * kit.clamp((t - a_ + 0.1) / 0.9), grey_from=F.BNSF_BOB[0], bh=100,
              dx_from=1500, clip=(ex - 1890, ey - 880, ex + 1890, ey + 880), track_x=(ex - 1890, ex + 1890)))
    frame(L(52) + 0.45, ex - 6, ey + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.25, radius=3300, light=(ex - 1000, ey - 300))
    frame(t_rail + 0.2, ex - 4, ey + 3, SW, SH, zoom=0.893, rot=-0.02, strength=0.25, radius=3400, light=(ex - 300, ey + 300))
    frame(t_44 + 0.3, ex - 2, ey + 2, SW, SH, zoom=0.896, rot=-0.01, strength=0.26, radius=3300, light=(ex - 800, ey + 200))
    frame(L(54) + 0.3, ex, ey, SW, SH, zoom=0.90, rot=0.01, strength=0.27, radius=3000, light=(ex + 1150, ey - 250))
    frame(t_fut + 0.2, ex + 2, ey, SW, SH, zoom=0.902, rot=0.02, strength=0.27, radius=3000, light=(ex + 1150, ey - 250))
    frame(t_4b + 0.25, ex + 4, ey - 1, SW, SH, zoom=0.904, rot=0.03, strength=0.27, radius=3200, light=(ex + 1100, ey + 350))
    frame(E(55) - 0.15, ex + 6, ey - 2, SW, SH, zoom=0.905, rot=0.04, strength=0.27, radius=3300, light=(ex + 600, ey + 400))

    # ================================================================ F  Apple; float 2018; the mill becomes a machine: 56-58
    fx, fy = ctx.st(4, 5)
    t_lay = L(56) - 0.6
    t_16, t_apple = W(56, "twenty sixteen"), W(56, "Apple")
    t_18, t_bns, t_36 = W(57, "twenty eighteen"), W(57, "billion shares"), W(57, "thirty-six")
    t_flt, t_123, t_mill, t_mach = W(58, "float"), W(58, "one hundred"), W(58, "old mill"), W(58, "machine")
    t_fd = t_mill + 0.3                          # small notes fade as the camera pulls back (they would be too small)
    # the storey spins up: shaft, belts and floor machines at full speed by "machine" (stage 4: belts' sound)
    ctx.board.set_gap_kind(fx - 2700, zy, "loom")
    ctx.board.set_gap_kind(fx + 2700, zy, "spinning")
    ctx.board.spinup[zy] = (t_mill + 0.15, 0.75, 2.2)
    c1 = fx - 1760
    head("2016-2018", c1, fy - 650, t_lay, align="left", t_out=t_fd)
    add(LitTxt(F.APPLE_NAME, c1, fy - 440, 200, t_lay, t_apple - 0.05, align="left", track=0.03, font="slab"))
    add(LitTxt("FROM " + F.APPLE_START_S, c1, fy - 320, 100, t_lay, t_16 - 0.05, align="left", track=0.05))
    php = photo("P03", fx - 1310, fy + 170, 900, 1024 / 768, t_lay, rot=-0.5)
    note(F.PHOTO_APPLE_S[0], c1, fy + 170 + php / 2 + 105, t_lay, align="left", size=76, rgb=INK, t_out=t_fd)
    note(F.PHOTO_APPLE_S[1], c1, fy + 170 + php / 2 + 190, t_lay, align="left", size=72, t_out=t_fd)
    # Apple's cost: 36 bobbins (6 x 6), one scale with the float wall
    bw2, bh2, px2, py2 = 54, 100, 84, 112
    c2 = fx - 700
    add(LitTxt(F.APPLE_BN_S.split(" BY ")[0], c2, fy - 440, 110, t_lay, t_bns - 0.05, align="left", track=0.05))
    note("BY JULY 2018 · " + F.APPLE_SPLIT_S.split(" · ")[0], c2, fy - 350, t_lay, align="left", size=72, t_out=t_fd)
    na = F.APPLE_BOB
    add(Bobbins(c2 + 60, fy - 200, 6, 6, px2, py2, bw2, bh2, t_lay, order="up",
                lit=lambda t, a_=t_36: na * kit.clamp((t - a_ + 0.15) / 0.8)))
    Land(c2, fy + 555, 140, na, t_36 - 0.05, fmt=lambda v: F.APPLE_COST_DISP, align="left", rgb=COBALT_DEEP,
         font="slab", spin_from=t_lay, track=0.01, max_w=1000)
    note(F.APPLE_COST_NOTE, c2, fy + 645, t_lay, align="left", size=72, t_out=t_fd)
    # the float in 2018: a wall of 123 bobbins (14 x 9, the last 3 bare)
    c3 = fx + 470
    note(F.UNIT_BILLION, fx + 1760, fy - 650, t_lay, align="right", size=92, rgb=COBALT_DEEP)
    add(LitTxt("FLOAT  ·  2018", c3, fy - 540, 100, t_lay, t_flt - 0.05, align="left", track=0.05))
    Land(c3, fy - 390, 170, F.FLOAT[2018] / 1e9, t_123 - 0.05, fmt=lambda v: F.FLOAT_2018_S, align="left",
         rgb=COBALT_DEEP, font="slab", spin_from=t_lay, track=0.01, max_w=1290)
    n18 = F.FLOAT_BOB_2018
    add(Bobbins(c3 + 57, fy - 270, 14, 9, px2, py2, bw2, bh2, t_lay,
                lit=lambda t, a_=t_123: n18 * kit.clamp((t - a_ + 0.1) / 1.0)))
    note(F.SRC_FLOAT_2018, fx + 1760, fy + 770, t_lay, align="right", size=72, t_out=t_fd)
    add(Arrow((fx - 1250, fy + 770), (fx - 1900, fy + 770), t_mach - 0.1, dur=0.45, width=20, head=80, rgb=COBALT))
    add(Veil(ctx.board, fx - 1900, fy - 880, fx + 1900, fy + 560, t_mach + 0.1, strength=0.35, dur=0.5))
    frame(L(56) + 0.45, fx + 6, fy + 4, SW, SH, zoom=0.89, rot=0.04, strength=0.26, radius=3200, light=(fx - 1200, fy - 200))
    frame(t_apple + 0.2, fx + 3, fy + 2, SW, SH, zoom=0.893, rot=0.02, strength=0.26, radius=3200, light=(fx - 1200, fy))
    frame(t_36 + 0.25, fx, fy, SW, SH, zoom=0.897, rot=0.0, strength=0.27, radius=3200, light=(fx - 450, fy + 150))
    frame(t_123 + 0.35, fx - 2, fy, SW, SH, zoom=0.90, rot=-0.01, strength=0.27, radius=3300, light=(fx + 1100, fy + 100))
    frame(t_mill - 0.1, fx - 3, fy - 1, SW, SH, zoom=0.902, rot=-0.02, strength=0.26, radius=3400, light=(fx + 900, fy + 100))
    # the pull-back: the whole bay (the loom, the windows at sunrise, the floor machines, the shaft and belts at full speed)
    ctx.cam(t_mach + 0.05, fx - 80, fy - 260, 0.53, 0.0, radius=6000, strength=0.13, light=(fx, fy + 300))
    ctx.cam(E(58) - 0.15, fx - 85, fy - 270, 0.515, 0.0, radius=6200, strength=0.12, light=(fx, fy + 300))
