"""Chapter 5  V · GOING PUBLIC, AND THE JORDAN BET  (lines 55-69).  Row 5 (y = 10,800), travelled LEFT -> RIGHT: cards
5A..5F at x = 0, 5400 ... 27,000.

Cards (ctx.st(5, k), k = 0..5 in visiting order):
    A k=0  lines 55-56  DEC 2, 1980 (on "December") · NIKE GOES PUBLIC (on "public") · 2,000,000 SHARES (on "two"; no price
                        per share: left out). 4F's cut piece of THE COMPANY flies to the INVESTORS chip on "offering"; on
                        "shares" four blue studs come back from it (cash in). Two lanes compare: BORROWED (4F's gum studs,
                        an arrow in and a return arrow: MUST BE REPAID) and SHARES (blue studs, an arrow in; the return arc
                        in pencil is struck through on "never": NO REPAYMENT)
    B k=1  lines 57-59  The camera arrives close on the left half: two leather class chips, CLASS A (dark, lit on
                        "control") and CLASS B (on "classes"), CONTROL STAYS WITH KNIGHT; 1977 · $28.7M as a small sheet
                        (28.7 studs, ONE STUD = $1 MILLION). On "fiscal" the camera pulls back and shows the whole card: a
                        big sheet laid out in pencil, set down in black on "four hundred": FISCAL 1981 · $457.7M (457.7
                        studs on the same scale); ×16 IN FOUR YEARS on "sixteen" (a blue arrow from the small sheet to the
                        big one). PROFIT: 1977 1.5 blue studs, $1.5M (on "one point five"); FISCAL 1981 25.9 studs, $25.9M
                        (on "twenty-five")
    C k=2  lines 60-61  Left, 1980: two name plates in plain type, ADIDAS over NIKE; on "passed" NIKE slides up past it to
                        the #1 place; #1 IN U.S. ATHLETIC SHOES · 1980 on "America's" (AP, OCT 2, 1981). Right, 1983 · A
                        RING AND SHARES: 2C's $35 invoice (a RECREATION) and CAROLYN DAVIDSON (on "Carolyn"); a plain gold
                        ring (no emblem) on "gold"; a SHARES chip on "shares" (no share count: left out); REPORTED · CNBC,
                        SEP 5, 2018 on "reports"
    D k=3  lines 62-63  1984 · THE SLUMP: FISCAL 1984 (on "eighty-four"), YEAR ENDING MAY 1984; PROFIT as a picture, ten
                        blue studs = the year before's profit: on "fell" three break off and fall, the strip tips down;
                        ≈ −30% on "thirty". SEP–NOV 1984 · A QUARTERLY LOSS: three cells, a steel punch goes through 2.2 of
                        them on "lost" (ONE STUD = $1 MILLION), −$2.2M on "two"; ≈ 400 LAYOFFS on "four hundred" (plain)
    E k=4  lines 64-66  P06 (an Air Jordan 1, A MODERN REISSUE SHOWN) on the left (its blue tag AIR JORDAN 1 on "Air");
                        the chip 1984 · PROFIT ≈ −30% lights on "slump"; a rookie's swing tag swings in on "bet": THE BET,
                        and MICHAEL JORDAN lands on it in plain type on "Michael"; OCT 1984 · SIGNED on "October" with the
                        caveat THE WIDELY DOCUMENTED DATE · ONE HISTORY SAYS 1985; ROOKIE on "rookie"; APR 1985 · ON SALE
                        in blue on "April" (no contract value, no first-year sales: left out)
    F k=5  lines 67-69  MYTH CHECK, two columns: THE AD SAID (lit on "ad") over a stamp "BANNED" (on "banned"); SNEAKER
                        HISTORIANS (on "historians") · COMPLEX · 2017 (on "Complex") · MOST LIKELY: (on "most") AIR SHIP
                        (in blue on "Air Ship") · AN EARLIER MODEL (on "earlier"). Line 69: the chip NEXT: NIKE TODAY lights
                        on "now", a blue ? on "why", the blue arrow out RIGHT along the seam, into the turn (U5)
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or are static text. Nothing here is added
after E(69) + 0.4; scene.py adds the turn (U5, J6).
"""
import kit
from kit import Txt
from engine import Print

from items import (BLUE, BLUE_DEEP, CHESTNUT, CHESTNUT_HI, FOIL, GHOST, GUM_DK, GUM_INK, INK, MUTE, Arrow, Chip, CurveArrow,
                   FallSheet, GoldRing, InkStamp, Invoice, LeatherTag, LitTxt, Loop, Mount, Ping, Punch, Rule, StudMove,
                   StudSheet, SwapPlates, SwingTag, Tacks)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note, Land = ctx.add, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731

    def photo(key, x, y, w, aspect, t_in, rot):
        h = w / aspect
        add(Mount(x, y, w, h, t_in, rot=rot, pad=36))
        add(Print(key, x, y, w, rot=rot, t_in=t_in, border=0.0, pin=False, sfx=False))
        add(Tacks(x, y, w, h, t_in, rot=rot, inset=8))
        return h

    def tag(text, x, y, t, size=84, left=True):
        tg = kit.Tag(text, 0, 0, size, t, rgb=BLUE, text_rgb=(255, 255, 255))
        tg.x = x + (tg.width(res) / 2 if left else 0)
        tg.y = y
        return add(tg)

    def grid(x, y, cols, n, p):
        return [(x + (i % cols + 0.5) * p, y + (i // cols + 0.5) * p) for i in range(n)]

    # ================================================================ A  going public; shares are never paid back: lines 55-56
    ax, ay = ctx.st(5, 0)
    t_lay = L(55) - 0.6                                  # card A is 5,400 px from J5: laid out before the J hold ends
    t_dec, t_pub, t_off, t_2m, t_sh = W(55, "December"), W(55, "public"), W(55, "offering"), W(55, "two"), W(55, "shares")
    t_mon, t_sell, t_nev = W(56, "Money"), W(56, "selling"), W(56, "never")
    x0 = ax - 1740
    add(Land(x0, ay - 470, 220, 1980, t_dec - 0.02, fmt=lambda v: F.IPO_S, align="left", rgb=INK, spin_from=t_lay))
    add(LitTxt("NIKE GOES PUBLIC", x0, ay - 335, 120, t_lay, t_pub, rgb=INK, align="left", track=0.04))
    add(Land(x0, ay - 165, 150, F.IPO_SHARES, t_2m - 0.02, fmt=lambda v: F.IPO_SHARES_LONG, align="left", rgb=BLUE_DEEP,
             spin_from=t_lay))
    # THE COMPANY with 4F's piece cut round in blue; the piece goes to the investors on "offering"
    pc = 110.0
    csx, csy = ax + 300, ay - 560
    co = grid(csx, csy, 6, 18, pc)
    add(Txt("THE COMPANY", csx, csy - 45, 92, t_lay, rgb=INK, align="left", track=0.06))
    add(StudSheet(csx, csy, 18, 6, pc, t_lay, fills=[(t_lay, 0, 4, "ghost", 0.0), (t_lay, 4, 18, "dim", 0.0)], sfx=False))
    add(Loop(csx - 8, csy - 8, csx + 4 * pc + 8, csy + pc + 8, t_lay, radii=(14, 14, 14, 14), width=12, rgb=BLUE, dur=0.01))
    yc1, yc2 = ay + 60, ay + 420
    chx = ax + 1400
    add(StudMove(co[:4], [(chx - 300, yc2)] * 4, pc, t_lay, t_off - 0.05, style="dim", stagger=0.3, dur=0.55, vanish=True,
                 arc=0.10))
    add(Chip(chx, yc2, 560, 150, t_lay, t_off + 0.4, "INVESTORS", size=92))
    add(Chip(chx, yc1, 560, 150, t_lay, t_mon - 0.05, "BANKS", size=92))
    # lane 1: BORROWED (4F's gum studs): in, and back again
    sx = ax - 1180
    add(LitTxt("BORROWED", x0, yc1 + 40, 110, t_lay, t_mon, rgb=GUM_INK, align="left", track=0.04))
    add(StudSheet(sx, yc1 - 60, 4, 4, 120, t_lay, fills=[(t_lay, 0, 4, "dim", 0.0), (t_mon - 0.05, 0, 4, "gum", 0.25)],
                  sfx=False))
    add(Arrow((chx - 300, yc1 + 25), (sx + 4 * 120 + 40, yc1 + 25), t_mon, dur=0.4, width=12, head=56, rgb=GUM_DK))
    add(CurveArrow((sx + 4 * 120 + 40, yc1 - 45), (chx - 300, yc1 - 45), t_mon + 0.35, bend=-0.12, dur=0.45, width=12, head=56,
                   rgb=GUM_DK))
    lab_x = sx + 4 * 120 + 40 + 0.62 * (chx - 340 - sx - 4 * 120)
    add(LitTxt("MUST BE REPAID", lab_x, yc1 - 175, 92, t_lay, t_mon + 0.5, rgb=GUM_INK,
               track=0.06))
    # lane 2: SHARES: blue studs in from the investors; the way back struck out
    lane2 = grid(sx, yc2 - 60, 4, 4, 120)
    add(LitTxt("SHARES", x0, yc2 + 40, 110, t_lay, t_sell, rgb=BLUE_DEEP, align="left", track=0.04))
    add(StudSheet(sx, yc2 - 60, 4, 4, 120, t_lay, fills=[(t_lay, 0, 4, "ghost", 0.0)], sfx=False))
    add(StudMove([(chx - 320, yc2)] * 4, lane2, 120, t_sh - 0.1, t_sh - 0.05, style="blue", stagger=0.35, dur=0.5,
                 show_src=False, arc=0.08))
    add(Arrow((chx - 300, yc2 + 25), (sx + 4 * 120 + 40, yc2 + 25), t_sh, dur=0.4, width=12, head=56, rgb=BLUE))
    add(CurveArrow((sx + 4 * 120 + 40, yc2 - 45), (chx - 300, yc2 - 45), t_lay, bend=-0.12, dur=0.01, width=10, head=50,
                   rgb=GHOST, dash=(34, 24), strike_t=t_nev - 0.05, strike_s=0.22))
    add(Txt("NO REPAYMENT", lab_x, yc2 - 175, 120, t_nev + 0.1, rgb=BLUE_DEEP, track=0.04))
    note("SOURCES: " + F.SRC_FOOL + " (THE DATE)  ·  " + F.SRC_IDCH + " (THE SHARES)", x0, ay + 745, t_lay, align="left",
         max_w=3480)
    frame(L(55) + 0.45, ax + 10, ay, SW, SH, rot=0.1, strength=0.28, light=(ax - 900, ay - 300), radius=2700)
    frame(t_off + 0.1, ax + 15, ay + 5, SW, SH, zoom=Z * 1.01, rot=0.05, strength=0.28, light=(ax + 600, ay - 150), radius=2700)
    frame(L(56) + 0.2, ax + 20, ay + 5, SW, SH, zoom=Z * 1.018, rot=-0.02, strength=0.28, light=(ax - 100, ay + 200),
          radius=2800)
    frame(E(56) - 0.1, ax + 28, ay + 10, SW, SH, zoom=Z * 1.026, rot=-0.08, strength=0.28, light=(ax, ay + 350), radius=2900)

    # ================================================================ B  control; fiscal 1981 against 1977; profit: lines 57-59
    bx, by = ctx.st(5, 1)
    t_lay = L(57) - 0.5
    t_ctl, t_cls = W(57, "control"), W(57, "classes")
    t_fis, t_457, t_16 = W(58, "fiscal"), W(58, "four"), W(58, "sixteen")
    t_prof, t_15, t_259 = W(59, "Profit"), W(59, "one point five"), W(59, "twenty-five")
    add(LeatherTag(bx - 1360, by - 570, 700, 220, t_lay, t_ctl - 0.05, lines=[("CLASS A", 120)], base=CHESTNUT,
                   hi=CHESTNUT_HI, ink=FOIL))
    add(LeatherTag(bx - 580, by - 570, 700, 220, t_lay, t_cls, lines=[("CLASS B", 120)], base=(196, 150, 104),
                   hi=(228, 196, 150), ink=INK))
    xm = bx - 970                                        # the close-up's centre line (under the two chips)
    add(LitTxt("CONTROL STAYS WITH KNIGHT", xm, by - 350, 92, t_lay, t_ctl + 0.1, rgb=INK, track=0.06))
    p5 = 56.0
    sx77, sy77 = xm - 3 * p5, by - 170
    add(Txt("1977  ·  " + F.S77_S, xm, sy77 - 50, 120, t_lay, rgb=INK, track=0.04))
    add(StudSheet(sx77, sy77, F.S77_STUDS, 6, p5, t_lay, fills=[(t_lay, 0, F.S77_STUDS, "black", 0.0)], sfx=False))
    add(Txt(F.UNIT_M, xm, sy77 + 5 * p5 + 100, 84, t_lay, rgb=MUTE, track=0.06))
    t_rev = t_fis - 0.1                                  # the right half (the big sheet) and the profit block: revealed
                                                         # by the pull-back (laid out as it starts, never cut by the frame)
    bsx, bsy = bx + 250, by - 560
    add(StudSheet(bsx, bsy, F.FY81_STUDS, F.FY81_ROW, p5, t_rev,
                  fills=[(t_rev, 0, 458, "ghost", 0.0), (t_457 - 0.1, 0, F.FY81_STUDS, "black", 1.3)]))
    add(LitTxt("FISCAL 1981", bsx, bsy - 45, 110, t_rev, t_fis + 0.1, rgb=INK, align="left", track=0.04))
    add(Land(bsx + F.FY81_ROW * p5, bsy - 40, 170, F.FY81_SALES, t_457 - 0.02, fmt=lambda v: F.S81_S, align="right", rgb=INK,
             spin_from=t_rev))
    add(Txt(F.UNIT_M + "  ·  ONE SCALE FOR BOTH", bsx + F.FY81_ROW * p5, bsy + 20 * p5 + 90, 84, t_rev, rgb=MUTE,
            align="right", track=0.06))
    ya = sy77 + 2.5 * p5
    add(Arrow((sx77 + 6 * p5 + 40, ya), (bsx - 40, ya), t_16 - 0.1, dur=0.4, width=16, head=70, rgb=BLUE))
    add(Land((sx77 + 6 * p5 + bsx) / 2, ya - 50, 150, F.growth_77_81, t_16 - 0.02, fmt=lambda v: F.X16_S, rgb=BLUE_DEEP))
    # profit, 1977 -> fiscal 1981 (blue: the key figure), same scale
    yp = by + 330
    t_rev = t_fis + 0.6                                  # the profit block: laid out halfway through the pull-back
    add(LitTxt("PROFIT", bx - 1740, yp - 40, 110, t_rev, t_prof, rgb=INK, align="left", track=0.04))
    xs_ = bx - 1250
    add(Txt("1977", bx - 1740, yp + 90, 92, t_rev, rgb=INK, align="left", track=0.04))
    add(StudSheet(xs_, yp + 15, F.NI77_STUDS, 13, p5, t_rev, fills=[(t_rev, 0, 2, "ghost", 0.0), (t_15 - 0.05, 0, F.NI77_STUDS,
                                                                                                    "blue", 0.1)]))
    add(Land(xs_ + 2 * p5 + 50, yp + 90, 120, F.NI_77, t_15 - 0.02, fmt=lambda v: F.NI77_S, align="left", rgb=BLUE_DEEP,
             spin_from=t_rev))
    add(Txt("FISCAL 1981", bx - 1740, yp + 240, 92, t_rev, rgb=INK, align="left", track=0.04))
    add(StudSheet(xs_, yp + 165, F.NI81_STUDS, 13, p5, t_rev, fills=[(t_rev, 0, 26, "ghost", 0.0), (t_259 - 0.05, 0,
                                                                                                     F.NI81_STUDS, "blue", 0.4)]))
    add(Land(xs_ + 13 * p5 + 50, yp + 240, 120, F.NI_81, t_259 - 0.02, fmt=lambda v: F.NI81_S, align="left", rgb=BLUE_DEEP,
             spin_from=t_rev))
    note("SOURCE: " + F.SRC_AP81 + " (1977, FISCAL 1981, THE PROFITS)", bx - 1740, by + 745, t_lay, align="left", max_w=2000)
    # camera: close on the left half (the chips, the small 1977 sheet), then the pull-back reveals the big sheet
    zc = 1.55
    frame(L(57) + 0.45, xm - 5, by - 240, 1800, 900, zoom=zc, rot=0.08, strength=0.28, light=(bx - 1000, by - 450),
          radius=1500)
    frame(t_fis + 0.05, xm + 5, by - 235, 1800, 900, zoom=zc * 1.02, rot=0.02, strength=0.28, light=(bx - 1300, by - 150),
          radius=1500)
    frame(t_457 - 0.25, bx + 10, by, SW, SH, rot=0.0, strength=0.28, light=(bx + 900, by - 100), radius=2700)
    frame(t_16 + 0.2, bx + 15, by + 5, SW, SH, zoom=Z * 1.01, rot=-0.04, strength=0.28, light=(bx + 200, by - 100), radius=2800)
    frame(L(59) + 0.3, bx + 20, by + 8, SW, SH, zoom=Z * 1.018, rot=-0.08, strength=0.28, light=(bx - 900, by + 350),
          radius=2700)
    frame(E(59) - 0.1, bx + 28, by + 10, SW, SH, zoom=Z * 1.026, rot=-0.12, strength=0.28, light=(bx - 700, by + 300),
          radius=2900)

    # ================================================================ C  passing Adidas; the 1983 gift: lines 60-61
    cx, cy = ctx.st(5, 2)
    t_lay = L(60) - 0.5
    t_pass, t_amer = W(60, "passed"), W(60, "America's")
    t_car, t_gold, t_shs, t_rep = W(61, "Carolyn"), W(61, "gold"), W(61, "shares"), W(61, "reports")
    t_83 = W(61, "nineteen")
    head(str(F.ADIDAS_PASS_YEAR), cx - 1740, cy - 620, t_lay, align="left")
    add(Txt("#1", cx - 1740, cy - 270, 240, t_lay, rgb=BLUE_DEEP, align="left", track=0.02))
    add(SwapPlates(cx - 760, cy - 350, 1280, 260, 340, t_lay, t_pass - 0.05, top="ADIDAS", bottom="NIKE", size=140))
    add(LitTxt(F.NO1_S, cx - 1740, cy + 380, 120, t_lay, t_amer, rgb=INK, align="left", track=0.04, max_w=1640))
    note("SOURCE: " + F.SRC_AP81, cx - 1740, cy + 745, t_lay, align="left", max_w=1600)
    add(Rule((cx + 20, cy - 600), (cx + 20, cy + 600), t_lay, dur=0.01, width=8, rgb=GHOST, dash=(30, 22)))
    x1 = cx + 180
    add(LitTxt(f"{F.GIFT_YEAR}  ·  A RING AND SHARES", x1, cy - 560, 130, t_lay, t_83, rgb=INK, align="left", track=0.04))
    add(LitTxt("CAROLYN DAVIDSON", x1, cy - 440, 100, t_lay, t_car, rgb=INK, align="left", track=0.05))
    add(Invoice(cx + 640, cy + 50, 820, 600, t_lay, t_lay, amount=F.SWOOSH_S, rot=-3.0, note=F.RECREATION, sfx=False))
    add(Txt("HER " + F.SWOOSH_S + " INVOICE  ·  " + str(F.SWOOSH_YEAR) + "  ·  " + F.RECREATION, x1, cy + 470, 84, t_lay,
            rgb=MUTE, align="left", track=0.06))
    add(GoldRing(cx + 1420, cy - 110, 190, t_gold - 0.05))
    add(Txt("A PLAIN RING, DRAWN", cx + 1420, cy + 150, 84, t_gold + 0.1, rgb=MUTE, track=0.06))
    add(Chip(cx + 1420, cy + 320, 460, 150, t_lay, t_shs - 0.05, "SHARES", size=92))
    add(LitTxt("REPORTED", x1, cy + 610, 110, t_lay, W(61, "according"), rgb=INK, align="left", track=0.06))
    note("SOURCE: " + F.SRC_CNBC.replace(" · REPORTED", ""), x1, cy + 745, t_lay, align="left", max_w=1500)
    frame(L(60) + 0.45, cx + 10, cy, SW, SH, rot=0.1, strength=0.28, light=(cx - 900, cy - 250), radius=2600)
    frame(t_pass + 0.4, cx + 15, cy + 5, SW, SH, zoom=Z * 1.01, rot=0.05, strength=0.28, light=(cx - 900, cy - 100),
          radius=2600)
    frame(L(61) + 0.3, cx + 20, cy + 5, SW, SH, zoom=Z * 1.018, rot=-0.02, strength=0.28, light=(cx + 900, cy - 300),
          radius=2700)
    frame(t_gold + 0.2, cx + 25, cy + 8, SW, SH, zoom=Z * 1.026, rot=-0.08, strength=0.28, light=(cx + 1000, cy), radius=2800)
    frame(E(61) - 0.1, cx + 30, cy + 10, SW, SH, zoom=Z * 1.032, rot=-0.12, strength=0.28, light=(cx + 700, cy + 250),
          radius=2900)

    # ================================================================ D  the 1984 slump: lines 62-63
    dx, dy = ctx.st(5, 3)
    t_lay = L(62) - 0.5
    t_may, t_84, t_prof2, t_fell, t_30 = W(62, "May"), W(62, "eighty-four"), W(62, "profit"), W(62, "fell"), W(62, "thirty")
    t_nov, t_lost, t_22, t_400 = W(63, "November"), W(63, "lost"), W(63, "two"), W(63, "four")
    head("1984  ·  THE SLUMP", dx - 1740, dy - 620, t_lay, align="left")
    add(LitTxt("FISCAL 1984", dx - 1740, dy - 430, 150, t_lay, t_84, rgb=INK, align="left", track=0.03))
    add(LitTxt("YEAR ENDING MAY 1984", dx - 1740, dy - 325, 92, t_lay, t_may, rgb=INK, align="left", track=0.06))
    add(LitTxt("PROFIT", dx - 1740, dy - 160, 110, t_lay, t_prof2, rgb=INK, align="left", track=0.04))
    n0, n1 = F.PROFIT84_PIC
    pp = 140.0
    add(FallSheet(dx - 1740, dy - 100, n0, n0, pp, t_lay, n0 - n1, t_fell - 0.02, style="blue", tilt=4.0, drop=560, drift=330))
    add(Land(dx - 1740, dy + 300, 220, F.FY84_PROFIT_DROP, t_30 - 0.02, fmt=lambda v: F.PROFIT84_S, align="left", rgb=BLUE_DEEP,
             spin_from=t_lay))
    add(Txt("A PICTURE: 10 STUDS = THE YEAR BEFORE'S PROFIT", dx - 1740, dy + 420, 84, t_lay, rgb=MUTE, align="left", track=0.06))
    x1 = dx + 300
    add(LitTxt("SEP–NOV 1984", x1, dy - 430, 150, t_lay, t_nov, rgb=INK, align="left", track=0.03))
    add(LitTxt("A QUARTERLY LOSS", x1, dy - 325, 92, t_lay, t_lost, rgb=INK, align="left", track=0.06))
    pq = 190.0
    qy = dy - 230
    qc = grid(x1, qy, 3, 3, pq)
    add(StudSheet(x1, qy, 3, 3, pq, t_lay, sfx=False, fills=[(t_lay, 0, 3, "ghost", 0.0), (t_lost - 0.02, 0, 1, "hole", 0.02),
                                                  (t_lost + 0.1, 1, 2, "hole", 0.02), (t_lost + 0.22, 2, F.QLOSS84_STUDS, "hole", 0.02)]))
    add(Punch(qc, [t_lost - 0.02, t_lost + 0.1, t_lost + 0.22], pq))
    add(Land(x1 + 3 * pq + 70, qy + pq - 20, 200, F.Q_LOSS_84, t_22 - 0.02, fmt=lambda v: F.QLOSS84_S, align="left",
             rgb=BLUE_DEEP, spin_from=t_lay))
    add(Txt(F.UNIT_M, x1, qy + pq + 110, 84, t_lay, rgb=MUTE, align="left", track=0.06))
    add(Land(x1, dy + 330, 170, F.LAYOFFS_84, t_400 - 0.02, fmt=lambda v: F.LAYOFFS_LONG_S, align="left", rgb=INK,
             spin_from=t_lay))
    add(Txt("1984", x1, dy + 440, 92, t_lay, rgb=MUTE, align="left", track=0.06))
    note("SOURCE: " + F.SRC_IDCH + " (FISCAL 1984, THE QUARTER TO NOV 1984, THE LAYOFFS)", dx - 1740, dy + 745, t_lay,
         align="left", max_w=3480)
    frame(L(62) + 0.45, dx + 10, dy, SW, SH, rot=0.1, strength=0.28, light=(dx - 900, dy - 250), radius=2600)
    frame(t_fell + 0.2, dx + 15, dy + 5, SW, SH, zoom=Z * 1.01, rot=0.05, strength=0.28, light=(dx - 900, dy + 50), radius=2600)
    frame(L(63) + 0.3, dx + 20, dy + 5, SW, SH, zoom=Z * 1.018, rot=-0.02, strength=0.28, light=(dx + 800, dy - 200),
          radius=2700)
    frame(t_400 + 0.1, dx + 25, dy + 8, SW, SH, zoom=Z * 1.026, rot=-0.08, strength=0.28, light=(dx + 800, dy + 250),
          radius=2800)
    frame(E(63) - 0.1, dx + 30, dy + 10, SW, SH, zoom=Z * 1.032, rot=-0.12, strength=0.28, light=(dx + 300, dy + 200),
          radius=2900)

    # ================================================================ E  the bet on a rookie: lines 64-66
    ex, ey = ctx.st(5, 4)
    t_lay = L(64) - 0.5
    t_slump, t_bet = W(64, "slump"), W(64, "bet")
    t_oct, t_rook, t_mich = W(65, "October"), W(65, "rookie"), W(65, "Michael")
    t_apr, t_air = W(66, "April"), W(66, "Air")
    pw = 1180
    asp = 1024 / 844
    px_, py_ = ex - 1780 + 70 + pw / 2, ey + 0
    ph = photo("P06", px_, py_, pw, asp, t_lay, -0.7)
    tag("AIR JORDAN 1", px_ - pw / 2 + 20, py_ - ph / 2 - 125, t_air - 0.05, size=92)
    note("PHOTO: AN AIR JORDAN 1  ·  " + F.MODERN_REISSUE, ex - 1740, py_ + ph / 2 + 140, t_lay, align="left", max_w=1400)
    add(Chip(ex + 900, ey - 640, 1500, 150, t_lay, t_slump - 0.05, "1984  ·  PROFIT " + F.PROFIT84_S + "  ·  THE SLUMP", size=88))
    add(SwingTag(ex + 330, ey - 470, 800, 640, t_bet - 0.05, lines=[("THE BET", 100, MUTE)], hand="MICHAEL JORDAN",
                 hand_t=t_mich - 0.02, hand_size=130, rot0=-3.0, amp=12.0, hand_font="cond"))
    xr = ex + 850
    add(LitTxt(F.JORDAN_SIGNED_S + "  ·  SIGNED", xr, ey - 300, 130, t_lay, t_oct, rgb=INK, align="left", track=0.04))
    add(LitTxt("THE WIDELY DOCUMENTED DATE", xr, ey - 195, 84, t_lay, t_oct + 0.2, rgb=MUTE, align="left", track=0.06))
    add(LitTxt("ONE HISTORY SAYS 1985", xr, ey - 105, 84, t_lay, t_oct + 0.3, rgb=MUTE, align="left", track=0.06))
    add(LitTxt("ROOKIE", xr, ey + 60, 130, t_lay, t_rook, rgb=INK, align="left", track=0.06))
    add(LitTxt(F.JORDAN_SALE_S + "  ·  ON SALE", ex - 20, ey + 380, 150, t_lay, t_apr, rgb=BLUE_DEEP, align="left", track=0.04))
    note("SOURCES: " + F.SRC_CPX + " AND THE SNEAKER PRESS (THE DATES)  ·  " + F.SRC_IDCH + " (SIGNED 1985)", ex - 1740,
         ey + 745, t_lay, align="left", max_w=3480)
    frame(L(64) + 0.45, ex + 10, ey, SW, SH, rot=0.1, strength=0.28, light=(ex + 800, ey - 450), radius=2600)
    frame(t_bet + 0.3, ex + 15, ey + 5, SW, SH, zoom=Z * 1.01, rot=0.05, strength=0.28, light=(ex + 400, ey - 250), radius=2600)
    frame(L(65) + 0.3, ex + 20, ey + 5, SW, SH, zoom=Z * 1.018, rot=-0.02, strength=0.28, light=(ex + 900, ey - 200),
          radius=2700)
    frame(t_mich + 0.2, ex + 25, ey + 8, SW, SH, zoom=Z * 1.024, rot=-0.06, strength=0.28, light=(ex + 500, ey - 200),
          radius=2700)
    frame(L(66) + 0.3, ex + 28, ey + 8, SW, SH, zoom=Z * 1.028, rot=-0.1, strength=0.28, light=(ex - 900, ey), radius=2800)
    frame(E(66) - 0.1, ex + 32, ey + 10, SW, SH, zoom=Z * 1.034, rot=-0.13, strength=0.28, light=(ex - 300, ey + 200),
          radius=2900)

    # ================================================================ F  myth check; what next: lines 67-69
    fx, fy = ctx.st(5, 5)
    t_lay = L(67) - 0.5
    t_ban, t_fam = W(67, "banned"), W(67, "famous")
    t_hist, t_cpx, t_most, t_earl, t_ship = W(68, "historians"), W(68, "Complex"), W(68, "most"), W(68, "earlier"), W(68, "Air Ship")
    t_now, t_why, t_bets = W(69, "now"), W(69, "why"), W(69, "bets")
    head("MYTH CHECK", fx - 1740, fy - 620, t_lay, align="left", size=120)
    add(Rule((fx, fy - 560), (fx, fy + 300), t_lay, dur=0.01, width=8, rgb=GHOST, dash=(30, 22)))
    xl = fx - 1740
    add(LitTxt("THE AD SAID", xl, fy - 420, 130, t_lay, t_fam, rgb=INK, align="left", track=0.04))
    add(InkStamp(fx - 880, fy - 130, '"BANNED"', 230, t_ban - 0.02, rot=-6.0, rgb=INK, alpha=0.85, seed=5))
    add(LitTxt("WHAT NIKE'S AD CLAIMED", xl, fy + 150, 84, t_lay, t_fam + 0.2, rgb=MUTE, align="left", track=0.06))
    xr = fx + 180
    add(LitTxt("SNEAKER HISTORIANS", xr, fy - 420, 130, t_lay, t_hist, rgb=INK, align="left", track=0.04))
    add(LitTxt(F.SRC_CPX, xr, fy - 310, 92, t_lay, t_cpx, rgb=MUTE, align="left", track=0.06))
    add(LitTxt("MOST LIKELY:", xr, fy - 130, 110, t_lay, t_most, rgb=INK, align="left", track=0.05))
    add(Txt("AIR SHIP", xr, fy + 70, 230, t_ship - 0.02, rgb=BLUE_DEEP, align="left", track=0.03))
    add(LitTxt("AN EARLIER MODEL", xr, fy + 180, 92, t_lay, t_earl, rgb=INK, align="left", track=0.06))
    add(Chip(fx - 900, fy + 470, 1680, 160, t_lay, t_now - 0.05, "NEXT: NIKE TODAY  ·  FISCAL 2017–2026", size=92))
    add(Txt("?", fx + 1200, fy + 560, 340, t_why - 0.03, rgb=BLUE_DEEP))
    add(Ping(fx + 1200, fy + 440, t_bets - 0.05, r=220))
    note("SOURCE: " + F.SRC_CPX + "  ·  'THE TRUE STORY BEHIND THE BANNED AIR JORDAN'", fx - 1740, fy + 745, t_lay,
         align="left", max_w=2900)
    vx_, vy_ = ctx.along(5, 5)
    add(Arrow((fx + 1250, fy + 760), (fx + 1250 + vx_ * 520, fy + 760), t_bets + 0.05, dur=0.4, width=20, head=85, rgb=BLUE,
              sfx=True))
    frame(L(67) + 0.45, fx + 10, fy, SW, SH, rot=0.1, strength=0.28, light=(fx - 900, fy - 250), radius=2600)
    frame(t_fam + 0.2, fx + 15, fy + 5, SW, SH, zoom=Z * 1.01, rot=0.05, strength=0.28, light=(fx - 900, fy - 150), radius=2600)
    frame(L(68) + 0.4, fx + 20, fy + 5, SW, SH, zoom=Z * 1.018, rot=-0.02, strength=0.28, light=(fx + 900, fy - 250),
          radius=2700)
    frame(t_ship + 0.2, fx + 25, fy + 8, SW, SH, zoom=Z * 1.024, rot=-0.06, strength=0.28, light=(fx + 800, fy), radius=2800)
    frame(L(69) + 0.4, fx + 28, fy + 10, SW, SH, zoom=Z * 1.028, rot=-0.1, strength=0.28, light=(fx, fy + 300), radius=2900)
    # last key 0.15 s BEFORE the line ends: the camera follows the seam out into the turn
    frame(E(69) - 0.15, fx + 60, fy + 20, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.28, light=(fx + 900, fy + 300),
          radius=2900)
