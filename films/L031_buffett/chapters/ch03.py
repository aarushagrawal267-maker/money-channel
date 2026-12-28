"""Chapter 3  III · THE FIRST BUYS  (lines 34-45: See's, GEICO, the float, the mill closes, Ajit Jain, Coca-Cola).
Storey 3 (y = -5,400), travelled LEFT -> RIGHT: looms 3A..3F at x = 0, 5,400 ... 27,000 (3A sits 5,400 px right of J3).

THIS STOREY IS A WORKING TEXTILE FLOOR until line 41: MillBoard.machines[y] makes its belts stream and its floor machines
move along the whole storey (the gaps beside 3D are set to a loom and a spinning frame); on "looms" they coast to rest
and stay still for the rest of the film. The line shaft keeps running behind the camera (the insurance engine).

Looms (ctx.st(3, k), k = 0..5 in visiting order):
    A k=0  line 34      1972 · A CANDY COMPANY: a plain box of chocolates (ILLUSTRATION: plain shapes, no brand); SEE'S
                        CANDIES lights on "See's", WITH CHARLIE MUNGER on "Charlie", $25 MILLION on "twenty-five" (THE
                        PRICE; THE SELLERS ASKED $30 MILLION follows); BOUGHT THROUGH BLUE CHIP STAMPS, LATER MERGED INTO
                        BERKSHIRE; 2014 letter
    B k=1  lines 35-37  SEE'S ON ONE SCALE, ONE BOBBIN = $25 MILLION (said on screen): the price = 1 bobbin (ink); 76 bobbins
                        wind cobalt and $1.9 BILLION lands on "billion" (PRE-TAX EARNINGS 1972-2014, 76 BOBBINS); 1.6
                        bobbins (ink) and $40 MILLION on "forty" (ADDED INVESTMENT); 76× lands on "seventy-six"
                        (EARNINGS ÷ PRICE); the 2014 letter slip "(Envision rabbits breeding.)" slides on, highlighted on
                        "envision"
    C k=2  lines 38-39  GEICO on "Geico"; an oak timeline beam with brass date plates: 1951 (screen only) lights on "most":
                        HIS OWN MONEY, a bar 65% cobalt, MORE THAN 65% OF HIS NET WORTH, 350 SHARES FOR $10,282; 1976 on
                        "seventy-six": BERKSHIRE BUYS IN (SECOND HALF OF 1976); 1980 on "eighty": a pie, 33.3% OF GEICO on
                        "third", $45.7 MILLION on "forty-five", BY END-1980
    D k=3  lines 40-41  ONE BOBBIN = $1 BILLION again: FLOAT · 1980, the bobbin winds to 0.237 and $237 MILLION lands on
                        "two hundred"; right, 1D's mill icon (big): 1985 · TEXTILES on "eighty-five", its windows go dark
                        and CLOSED lands on "closed"; the camera pulls back to the whole bay (the windows at dawn, the loom
                        and the spinning frame on the floor, their belts) and on "looms" every machine on this storey
                        coasts to a stop: THE TURNING PICTURE. The camera stays still through "quiet".
    E k=4  lines 42-43  1986: an engraved brass name plate AJIT JAIN, dull until "Ajit", then polished (a sweep, a cobalt
                        rule); NEW TO INSURANCE on "insurance", FROM INDIA on "India" (no flags); the 2016 letter page
                        (RECREATION: Q_AJIT exactly) highlighted as read, "Make the trade!" underlined in cobalt on "Make"
    F k=5  lines 44-45  COCA-COLA (plain type, a callback: Short 150): 1988-1994, COST $1.3 BILLION (bar) on "one point
                        three"; DIVIDEND · 2025 $816 MILLION (a cobalt bar on the same scale) on "dividend"; 63% OF THE COST
                        on "sixty-three"; right, THE FLOAT SO FAR on one scale (ONE BOBBIN = $1 BILLION): 1967 $19M, 1970
                        $39M, 1980 $237M, then 1990 winds 1.63 bobbins and $1,632 MILLION (the table's figure) lands on "one point six";
                        on "bigger" the cobalt arrow out RIGHT and the loom sinks back; then scene.py's turn (U3, J4).
Every number comes from ctx.F (facts.py: stage 1's FILM BLOCK + the stage-2 block). Facts land with Land (no roll);
windings, bars and the pie are pictures. Nothing is added after E(45) + 0.4; scene.py adds the turn.
Rule 4: no typed string repeats 3+ spoken words (the quotes are on their typed pages only).
"""
import kit
from kit import Donut, Txt

from items import (COBALT, COBALT_DEEP, INK, MUTE, Arrow, Bar, Bobbins, BrassPlate, CandyBox, DateBeam, LetterPage,
                   LitTxt, MillIcons, Ping, Rule, Veil, wrap_words)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note = ctx.add, ctx.frame, ctx.head, ctx.note

    def Land(*a, **k):
        return add(ctx.Land(*a, **k))
    SW, SH = ctx.SW, ctx.SH
    res = doc.res()
    tw = lambda s_, size, font="cond", track=0.04: kit.text_width(res, s_, size, font, track)     # noqa: E731
    GREY = (92, 86, 84)                 # neutral thread / bars (money paid, not at work)

    # ---------------------------------------------------------------- the working floor (until "looms" in line 41)
    zy = ctx.row_y(3)
    dx_, _ = ctx.st(3, 3)
    ctx.board.set_gap_kind(dx_ - 2700, zy, "loom")
    ctx.board.set_gap_kind(dx_ + 2700, zy, "spinning")
    ctx.board.machines[zy] = (W(41, "looms") - 0.05, 0.9)

    # ================================================================ A  See's Candies, 1972: line 34
    ax, ay = ctx.st(3, 0)
    t_lay = L(34) - 0.6
    t_72, t_ch, t_sees, t_25 = W(34, "seventy-two"), W(34, "Charlie"), W(34, "See's"), W(34, "twenty-five")
    head("1972  ·  A CANDY COMPANY", ax - 1760, ay - 650, t_lay, align="left")
    add(CandyBox(ax - 990, ay + 30, 5, 4, 250, t_lay, stagger=0.025))
    note(F.ILLUSTRATION + "  ·  PLAIN SHAPES, NO BRAND", ax - 1660, ay + 700, t_lay, align="left", size=72)
    x0 = ax - 60
    add(LitTxt(F.SEES_NAME, x0, ay - 390, 190, t_lay, t_sees - 0.05, align="left", track=0.02, font="slab", max_w=1800))
    add(LitTxt(F.SEES_WITH_S, x0, ay - 240, 110, t_lay, t_ch - 0.05, align="left", track=0.06))
    Land(x0, ay + 70, 230, F.SEES["price"] / 1e6, t_25 - 0.05, fmt=lambda v: F.SEES_PRICE_S, align="left",
         rgb=COBALT_DEEP, font="slab", spin_from=t_lay, max_w=1780, track=0.01)
    add(LitTxt("THE PRICE", x0, ay + 190, 100, t_lay, t_25, align="left", track=0.08))
    add(Txt(F.SEES_ASK_S, x0 + tw("THE PRICE", 100, "cond", 0.08) + 60, ay + 190, 84, t_25 + 0.45, rgb=MUTE,
            align="left", track=0.05))
    note(F.SEES_VIA_S[0], x0, ay + 400, t_lay, align="left", size=78)
    note(F.SEES_VIA_S[1], x0, ay + 495, t_lay, align="left", size=78)
    note("BERKSHIRE HATHAWAY 2014 LETTER", x0, ay + 600, t_lay, align="left", size=74)
    frame(L(34) + 0.45, ax - 6, ay + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.26, radius=3200, light=(ax - 1000, ay))
    frame(t_sees + 0.2, ax - 2, ay + 2, SW, SH, zoom=0.895, rot=-0.01, strength=0.27, radius=3200, light=(ax + 800, ay - 300))
    frame(E(34) - 0.15, ax + 3, ay, SW, SH, zoom=0.90, rot=0.02, strength=0.27, radius=3100, light=(ax + 800, ay + 100))

    # ================================================================ B  See's on one scale: lines 35-37
    bx, by = ctx.st(3, 1)
    t_lay = L(35) - 0.6
    t_bil, t_40, t_76 = W(35, "billion"), W(36, "forty"), W(36, "seventy-six")
    t_words, t_env = W(37, "In his words"), W(37, "envision")
    lx = bx - 1760
    head("SEE'S CANDIES  ·  " + F.SEES_YEARS_S, lx, by - 650, t_lay, align="left")
    note(F.UNIT_SEES, bx + 1760, by - 650, t_lay, align="right", size=96, rgb=COBALT_DEEP)
    bw_, bh_, pxb, pyb = 58, 100, 80, 120
    bx0 = bx - 900
    # the price: one bobbin
    add(Txt("THE PRICE, 1972", lx, by - 405, 92, t_lay, rgb=INK, align="left", track=0.05))
    add(Bobbins(bx0, by - 430, 1, 1, pxb, pyb, bw_, bh_, t_lay, lit=1.0, rgb=GREY))
    add(Txt(F.SEES_PRICE_S, bx0 + 90, by - 405, 92, t_lay, rgb=INK, align="left", track=0.04))
    # the pre-tax earnings 1972-2014: 76 bobbins (19 x 4), wound cobalt on "billion"
    add(LitTxt("PRE-TAX EARNINGS", lx, by - 150, 88, t_lay, t_bil, align="left", track=0.04))
    add(LitTxt(F.SEES_YEARS_S, lx, by - 55, 84, t_lay, t_bil, align="left", track=0.05))
    n76 = F.SEES_BOB_EARNED
    add(Bobbins(bx0, by - 210, 19, 4, pxb, pyb, bw_, bh_, t_lay,
                lit=lambda t, a_=t_bil: n76 * kit.clamp((t - a_ + 0.25) / 1.0)))
    rx = bx + 640
    Land(rx, by - 290, 360, round(n76), t_76 - 0.05, fmt=lambda v: F.SEES_MULT_S, align="left", rgb=COBALT_DEEP,
         font="slab", spin_from=t_lay, track=0.0)
    ex_ = rx + tw(F.SEES_MULT_S, 360, "slab", 0.0) + 50
    add(LitTxt("EARNINGS", ex_, by - 420, 84, t_lay, t_76 + 0.1, align="left", track=0.06))
    add(LitTxt("÷ PRICE", ex_, by - 320, 84, t_lay, t_76 + 0.1, align="left", track=0.06))
    Land(rx, by - 60, 180, F.SEES["cum_pretax_2014"] / 1e9, t_bil - 0.05, fmt=lambda v: F.SEES_EARNED_S, align="left",
         rgb=COBALT_DEEP, font="slab", spin_from=t_lay, max_w=1110, track=0.01)
    Land(rx, by + 45, 84, n76, t_bil + 0.35, fmt=lambda v: F.SEES_BOB_S[0], align="left", rgb=INK, spin_from=t_lay,
         track=0.06)
    # the added investment: 1.6 bobbins (ink), on "forty"
    add(LitTxt("ADDED INVESTMENT", lx, by + 330, 88, t_lay, t_40, align="left", track=0.04))
    add(LitTxt("TO 2014", lx, by + 425, 84, t_lay, t_40, align="left", track=0.05))
    add(Bobbins(bx0, by + 320, 2, 1, pxb, pyb, bw_, bh_, t_lay, rgb=GREY,
                lit=lambda t, a_=t_40: F.SEES_BOB_ADDED * kit.clamp((t - a_ + 0.1) / 0.4)))
    Land(rx, by + 330, 150, F.SEES["added_2014"] / 1e6, t_40 - 0.05, fmt=lambda v: F.SEES_ADDED_S, align="left",
         rgb=INK, spin_from=t_lay, max_w=1110)
    Land(rx, by + 425, 84, F.SEES_BOB_ADDED, t_40 + 0.3, fmt=lambda v: F.SEES_BOB_S[1], align="left", rgb=INK,
         spin_from=t_lay, track=0.06)
    note("BERKSHIRE HATHAWAY 2014 LETTER", lx, by + 600, t_lay, align="left", size=74)
    slip = add(LetterPage(bx + 920, by + 650, 1500, 230, t_words - 0.1, [F.RABBITS_WORDS], size=84, hi=[(0, t_env - 0.1)],
                          at=0, rows=1, rot=-1.0, hsize=40, lead=1.0))
    slip.row_y = lambda i, _s=slip: 26.0
    note("2014 LETTER · RECREATION", bx + 1650, by + 525, t_words - 0.1, size=70, align="right")
    frame(L(35) + 0.45, bx - 6, by + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.26, radius=3200, light=(bx - 500, by - 200))
    frame(t_bil + 0.3, bx - 3, by + 2, SW, SH, zoom=0.895, rot=-0.02, strength=0.27, radius=3200, light=(bx + 300, by - 150))
    frame(t_40 + 0.2, bx - 1, by + 1, SW, SH, zoom=0.898, rot=0.0, strength=0.27, radius=3200, light=(bx - 300, by + 250))
    frame(t_76 + 0.2, bx + 1, by, SW, SH, zoom=0.90, rot=0.01, strength=0.28, radius=3100, light=(bx + 1000, by - 300))
    frame(t_env, bx + 4, by + 6, SW, SH, zoom=0.903, rot=0.03, strength=0.28, radius=3100, light=(bx + 900, by + 550))
    frame(E(37) - 0.15, bx + 6, by + 8, SW, SH, zoom=0.905, rot=0.04, strength=0.28, radius=3100, light=(bx + 900, by + 550))

    # ================================================================ C  GEICO: lines 38-39
    cx, cy = ctx.st(3, 2)
    t_lay = L(38) - 0.6
    t_gei, t_most = W(38, "Geico"), W(38, "most")
    t_76b, t_brk, t_bin = W(39, "seventy-six"), W(39, "Berkshire"), W(39, "bought in")
    t_80, t_third, t_457 = W(39, "eighty"), W(39, "third"), W(39, "forty-five")
    add(LitTxt(F.GEICO_NAME, cx - 1760, cy - 470, 250, t_lay, t_gei - 0.05, align="left", track=0.03, font="slab"))
    add(Ping(cx - 1760 + tw(F.GEICO_NAME, 250, "slab", 0.03) / 2, cy - 560, t_gei, r=300, sfx=False))
    p1, p2, p3 = cx - 1150, cx + 80, cx + 1170
    add(DateBeam(cx - 1760, cx + 1760, cy - 170, t_lay, [(p1, "1951", t_most - 0.3), (p2, str(F.GEICO_BUY_YEAR), t_76b - 0.05),
                                                         (p3, "1980", t_80 - 0.05)], size=96))
    # 1951: his own money
    b1 = cx - 1720
    add(LitTxt("HIS OWN MONEY", b1, cy + 20, 92, t_lay, t_most - 0.2, align="left", track=0.06))
    add(Bar(b1, cy + 105, 1120, 100, t_lay, t_lay, rgb=(206, 198, 178), dur=0.3))
    add(Bar(b1, cy + 105, 1120 * F.GEICO_1951["share_of_net_worth"], 100, t_lay, t_most - 0.1, rgb=COBALT, track=False, dur=0.6))
    Land(b1, cy + 330, 150, F.GEICO_1951["share_of_net_worth"], t_most - 0.05,
         fmt=lambda v: F.GEICO_1951_S[1][:F.GEICO_1951_S[1].index(" OF ")], align="left", rgb=COBALT_DEEP,
         spin_from=t_lay, track=0.03)
    add(LitTxt(F.GEICO_1951_S[1][F.GEICO_1951_S[1].index(" OF ") + 1:], b1, cy + 430, 92, t_lay, t_most, align="left",
               track=0.06))
    add(Txt(F.GEICO_1951_S[0], b1, cy + 530, 84, t_most + 0.3, align="left", track=0.05, rgb=MUTE))
    # 1976: Berkshire buys in
    add(LitTxt(F.GEICO_1976_S[0], p2, cy + 140, 150, t_lay, t_brk - 0.05, track=0.02, font="slab"))
    add(LitTxt(F.GEICO_1976_S[1], p2, cy + 300, 130, t_lay, t_bin - 0.05, track=0.06))
    note("SECOND HALF OF 1976", p2, cy + 410, t_lay, size=78)
    # 1980: a third for $45.7 million
    pie_x, pie_y = cx + 820, cy + 260
    add(Donut(pie_x, pie_y, 110, F.GEICO_STAKE_1980, t_lay, t_third - 0.05, width=220, dur=0.5, rgb=COBALT,
              rest=(200, 192, 172)))
    r3 = cx + 1090
    Land(r3, cy + 200, 150, F.GEICO_STAKE_1980 * 100, t_third - 0.05, fmt=lambda v: F.GEICO_1980_PCT_S, align="left",
         rgb=COBALT_DEEP, spin_from=t_lay)
    add(LitTxt("OF GEICO", r3, cy + 300, 90, t_lay, t_third, align="left", track=0.06))
    Land(r3 - 340, cy + 540, 130, F.GEICO_BRK_BY_1980 / 1e6, t_457 - 0.05, fmt=lambda v: F.GEICO_1980_S, align="left",
         rgb=INK, spin_from=t_lay, max_w=1000)
    note("BY END-1980", r3 - 340, cy + 640, t_lay, align="left", size=78)
    note("BERKSHIRE HATHAWAY 1995 LETTER", cx - 1760, cy + 680, t_lay, align="left", size=74)
    frame(L(38) + 0.45, cx - 6, cy + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.26, radius=3200, light=(cx - 1200, cy - 400))
    frame(t_most + 0.25, cx - 3, cy + 2, SW, SH, zoom=0.895, rot=-0.02, strength=0.27, radius=3200, light=(cx - 1150, cy + 250))
    frame(t_76b + 0.3, cx, cy, SW, SH, zoom=0.898, rot=0.0, strength=0.27, radius=3200, light=(cx + 80, cy + 150))
    frame(t_third + 0.2, cx + 3, cy, SW, SH, zoom=0.90, rot=0.02, strength=0.28, radius=3100, light=(cx + 1150, cy + 250))
    frame(E(39) - 0.15, cx + 6, cy - 2, SW, SH, zoom=0.905, rot=0.04, strength=0.28, radius=3100, light=(cx + 1100, cy + 400))

    # ================================================================ D  the float in 1980; the mill closes: lines 40-41
    dx, dy = ctx.st(3, 3)
    t_lay = L(40) - 0.6
    t_237 = W(40, "two hundred")
    t_85, t_closed, t_looms, t_quiet = W(41, "eighty-five"), W(41, "closed"), W(41, "looms"), W(41, "quiet")
    head(F.UNIT_BILLION, dx - 1760, dy - 650, t_lay, align="left", rgb=COBALT_DEEP, size=104)
    fbx, fby, fbw, fbh = dx - 1380, dy + 60, 440, 980
    add(Bobbins(fbx, fby, 1, 1, 0, 0, fbw, fbh, t_lay,
                lit=lambda t, a_=t_237: F.FLOAT_BOB[1970] + (F.FLOAT_BOB[1980] - F.FLOAT_BOB[1970]) *
                kit.clamp((t - a_ + 0.2) / 0.7)))
    t_fd = t_closed + 0.25                     # the small notes fade as the camera pulls back (they would be too small)
    note("ONE BOBBIN", fbx, fby + fbh / 2 + 110, t_lay, size=76, t_out=t_fd)
    r0 = dx - 980
    add(LitTxt("FLOAT  ·  1980", r0, dy - 330, 110, t_lay, L(40) + 0.3, align="left", track=0.06))
    Land(r0, dy - 150, 170, F.FLOAT[1980] / 1e6, t_237 - 0.05, fmt=lambda v: F.FLOAT_1980_S, align="left", rgb=COBALT_DEEP,
         spin_from=t_lay, max_w=1000)
    Land(r0, dy - 40, 84, F.FLOAT_BOB[1980], t_237 + 0.25, fmt=lambda v: F.FLOAT_BOB_S[1980], align="left", rgb=INK,
         spin_from=t_lay, track=0.05, t_out=t_fd)
    note("BERKSHIRE HATHAWAY 2014 LETTER", r0, dy + 70, t_lay, align="left", size=74, t_out=t_fd)
    mx = dx + 980
    add(MillIcons(mx, dy + 250, 1, 0, 820, t_lay, dark=[t_closed - 0.05]))
    add(LitTxt(F.TEXTILE_S[0], mx, dy + 450, 130, t_lay, t_85 - 0.05, track=0.05))
    add(LitTxt(F.TEXTILE_S[1], mx, dy + 650, 190, t_lay, t_closed - 0.05, track=0.08))
    frame(L(40) + 0.45, dx - 6, dy + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.26, radius=3200, light=(dx - 1100, dy))
    frame(t_237 + 0.25, dx - 3, dy + 2, SW, SH, zoom=0.895, rot=-0.02, strength=0.27, radius=3200, light=(dx - 900, dy - 100))
    frame(t_closed - 0.25, dx, dy, SW, SH, zoom=0.90, rot=0.0, strength=0.27, radius=3200, light=(dx + 900, dy + 200))
    # the pull-back: the whole bay (loom 3D, the windows, the machines on the floor), then stillness on "quiet"
    ctx.cam(t_closed + 0.8, dx + 110, dy - 200, 0.60, 0.0, radius=5200, strength=0.16, light=(dx + 300, dy + 300))
    ctx.cam(t_looms - 0.15, dx + 100, dy - 280, 0.505, 0.0, radius=6200, strength=0.13, light=(dx, dy + 400))
    ctx.cam(t_quiet + 0.1, dx + 99, dy - 280, 0.503, 0.0, radius=6200, strength=0.13, light=(dx, dy + 400))
    ctx.cam(E(41) + 0.3, dx + 98, dy - 280, 0.502, 0.0, radius=6200, strength=0.13, light=(dx, dy + 400))

    # ================================================================ E  Ajit Jain, 1986: lines 42-43
    ex, ey = ctx.st(3, 4)
    t_lay = L(42) - 0.6
    t_86, t_ins, t_ajit, t_india = W(42, "eighty-six"), W(42, "insurance"), W(42, "Ajit"), W(42, "India")
    t_if, t_swap, t_hes, t_make = W(43, "if you"), W(43, "swap"), W(43, "hesitate"), W(43, "Make")
    add(LitTxt(str(F.AJIT_JOINED), ex - 1760, ey - 640, 130, t_lay, t_86 - 0.05, align="left", track=0.05))
    note("JOINED BERKSHIRE'S INSURANCE BUSINESS", ex - 1760 + tw("1986", 130, "cond", 0.05) + 50, ey - 650, t_lay,
         align="left", size=80)
    plx, ply = ex - 880, ey - 150
    add(BrassPlate(plx, ply, 1740, 720, t_lay, t_ajit - 0.05, [(F.AJIT_NAME, 250, "slab", 85)]))
    add(Ping(plx, ply, t_ajit + 0.05, r=520, sfx=False))
    add(LitTxt(F.AJIT_S[1], ex - 1750, ey + 430, 120, t_lay, t_ins - 0.05, align="left", track=0.05))
    add(LitTxt(F.AJIT_S[0], ex - 1750, ey + 590, 150, t_lay, t_india - 0.05, align="left", track=0.05, rgb=COBALT_DEEP))
    note(F.SRC_AJIT, ex - 1750, ey + 700, t_lay, align="left", size=72, max_w=1600)
    pw, ph_ = 1400, 1300
    alines = wrap_words(res, F.Q_AJIT, 76, pw * 0.82)
    apx, apy = ex + 1040, ey + 20
    ahi = [(i, th) for i, th in ((len(alines) - 3, t_if - 0.1), (len(alines) - 2, t_swap - 0.1), (len(alines) - 1, t_hes - 0.1))
           if i >= 0]
    pg = add(LetterPage(apx, apy, pw, ph_, t_lay, alines, size=76, header="BERKSHIRE · 2016 LETTER · 25 FEB 2017",
                        footer="RECREATION · ONLY THE PUBLISHED WORDS", hi=ahi, at=3, rows=11, rot=0.7, hsize=70))
    last = alines[-1]
    k_ = last.index("Make")
    lx0, ly0 = pg.line_xy(len(alines) - 1)
    u0 = kit.text_width(res, last[:k_], 76, "mono", 0.0)
    u1 = kit.text_width(res, last, 76, "mono", 0.0)
    add(Rule((lx0 + u0, ly0 + 26), (lx0 + u1, ly0 + 26 + (u1 - u0) * 0.012), t_make - 0.05, dur=0.35, width=14, rgb=COBALT))
    frame(L(42) + 0.45, ex - 6, ey + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.26, radius=3200, light=(ex - 900, ey - 200))
    frame(t_ajit + 0.15, ex - 3, ey + 2, SW, SH, zoom=0.897, rot=-0.02, strength=0.28, radius=3000, light=(ex - 880, ey - 150))
    frame(t_india + 0.2, ex - 1, ey + 2, SW, SH, zoom=0.90, rot=0.0, strength=0.28, radius=3000, light=(ex - 900, ey + 300))
    frame(L(43) + 0.4, ex + 2, ey, SW, SH, zoom=0.90, rot=0.02, strength=0.28, radius=3100, light=(ex + 1000, ey))
    frame(E(43) - 0.15, ex + 5, ey - 2, SW, SH, zoom=0.905, rot=0.04, strength=0.28, radius=3100, light=(ex + 1000, ey + 200))

    # ================================================================ F  Coca-Cola (callback) and the float in 1990: 44-45
    fx, fy = ctx.st(3, 5)
    t_lay = L(44) - 0.6
    t_88, t_coke, t_13 = W(44, "eighty-eight"), W(44, "Coca-Cola"), W(44, "one point three")
    t_div, t_63 = W(44, "dividend"), W(44, "sixty-three")
    t_90, t_16, t_big = W(45, "ninety"), W(45, "one point six"), W(45, "bigger")
    lx = fx - 1760
    add(LitTxt(F.COKE_NAME, lx, fy - 440, 200, t_lay, t_coke - 0.05, align="left", track=0.02, font="slab"))
    add(LitTxt(F.COKE_YEARS_S, lx, fy - 300, 110, t_lay, t_88 - 0.05, align="left", track=0.05))
    blen = 1180
    add(LitTxt("COST", lx, fy - 140, 92, t_lay, t_13, align="left", track=0.08))
    add(Bar(lx, fy - 60, blen, 110, t_lay, t_13 - 0.1, rgb=GREY, dur=0.5))
    Land(lx + blen + 40, fy - 22, 120, F.COKE["total_cost"] / 1e9, t_13 - 0.05, fmt=lambda v: F.COKE_COST_S, align="left",
         rgb=INK, spin_from=t_lay, max_w=640)
    add(LitTxt("DIVIDEND  ·  " + F.COKE_DIV_2025_S.split(" · ")[1], lx, fy + 120, 92, t_lay, t_div, align="left",
               track=0.06))
    add(Bar(lx, fy + 200, blen * F.COKE_DIV_FRAC, 110, t_lay, t_div - 0.05, rgb=COBALT, dur=0.5))
    Land(lx + blen * F.COKE_DIV_FRAC + 40, fy + 238, 120, F.COKE["div_2025"] / 1e6, t_div - 0.05,
         fmt=lambda v: F.COKE_DIV_S, align="left", rgb=COBALT_DEEP, spin_from=t_lay, max_w=640)
    Land(lx, fy + 560, 260, round(F.COKE_DIV_FRAC * 100), t_63 - 0.05, fmt=lambda v: F.COKE_PCT_S, align="left",
         rgb=COBALT_DEEP, font="slab", spin_from=t_lay, track=0.0)
    add(LitTxt("OF THE COST", lx + tw(F.COKE_PCT_S, 260, "slab", 0.0) + 50, fy + 520, 110, t_lay, t_63, align="left",
               track=0.06))
    note(F.SRC_COKE, lx, fy + 680, t_lay, align="left", size=72)
    # the float so far, one scale
    rx = fx + 250
    head("THE FLOAT SO FAR", rx, fy - 650, t_lay, align="left", size=96)
    note(F.UNIT_BILLION, rx, fy - 555, t_lay, align="left", size=84, rgb=COBALT_DEEP)
    cols = [(1967, fx + 440), (1970, fx + 760), (1980, fx + 1080), (1990, fx + 1470)]
    for (yr, cx_) in cols:
        v_ = F.FLOAT_BOB[yr]
        if yr == 1990:
            add(Bobbins(cx_, fy - 120, 1, 2, 0, 350, 170, 330, t_lay, order="up",
                        lit=lambda t, a_=t_16, v=v_: v * kit.clamp((t - a_ + 0.3) / 0.8)))
            add(LitTxt(str(yr), cx_, fy + 500, 92, t_lay, t_90 - 0.05, track=0.05))
        else:
            add(Bobbins(cx_, fy + 230, 1, 1, 0, 0, 170, 330, t_lay, lit=v_))
            add(Txt(str(yr), cx_, fy + 500, 92, t_lay, rgb=INK, track=0.05))
            add(Txt(F.FLOAT_LADDER_S[yr], cx_, fy + 590, 76, t_lay, rgb=MUTE, track=0.04))
    Land(fx + 1760, fy - 360, 110, F.FLOAT[1990] / 1e6, t_16 - 0.05, fmt=lambda v: F.FLOAT_1990_EXACT_S, align="right",
         rgb=COBALT_DEEP, spin_from=t_lay)
    add(Arrow((fx + 1250, fy + 770), (fx + 1900, fy + 770), t_big - 0.1, dur=0.45, width=20, head=80, rgb=COBALT))
    add(Veil(ctx.board, fx - 1900, fy - 880, fx + 1900, fy + 560, t_big + 0.15, strength=0.35, dur=0.5))
    frame(L(44) + 0.45, fx - 6, fy + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.26, radius=3200, light=(fx - 1000, fy - 300))
    frame(t_13 + 0.2, fx - 3, fy + 2, SW, SH, zoom=0.895, rot=-0.02, strength=0.27, radius=3200, light=(fx - 900, fy))
    frame(t_63 + 0.2, fx - 1, fy + 2, SW, SH, zoom=0.898, rot=0.0, strength=0.27, radius=3200, light=(fx - 1000, fy + 400))
    frame(L(45) + 0.35, fx + 1, fy, SW, SH, zoom=0.90, rot=0.01, strength=0.28, radius=3100, light=(fx + 950, fy))
    frame(t_16 + 0.2, fx + 3, fy, SW, SH, zoom=0.90, rot=0.02, strength=0.28, radius=3100, light=(fx + 1100, fy + 100))
    frame(E(45) - 0.15, fx + 60, fy + 6, SW, SH, zoom=0.90, rot=0.05, strength=0.26, radius=3400, light=(fx + 800, fy + 300))
