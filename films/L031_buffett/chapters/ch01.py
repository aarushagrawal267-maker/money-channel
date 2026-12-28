"""Chapter 1  I · THE CIGAR BUTT  (lines 1-20: the hook, then the dying mill, 1954-1965).  Storey 1 (the ground floor,
y = 0), travelled LEFT -> RIGHT: looms 1A..1F at x = 0, 5400 ... 27,000.

Looms (ctx.st(1, k), k = 0..5 in visiting order):
    A k=0  lines 1-4    FRAME 0, the hook: 12.5¢ (huge, cobalt) / THE GAP, A SHARE · MAY 1964 beside Berkshire's tender
                        letter (RECREATION: only "for $11.375 per share"), AGREED $11.50 / OFFERED $11.375 laid out faint
                        and lit on their words, and the teaser WHAT IT BECAME: $1.2 TRILLION · AS OF 18 DEC 2026, all on
                        screen at t = 0; the letter's line is highlighted on "three-eighths", 12.5¢ ringed on "twelve";
                        on "didn't sell" the offer is struck through, on "control" the tag CONTROL · MAY 1965 lights
    B k=1  lines 5-6    P01 (Warren Buffett, clipped to the cloth, credit beside it); BERKSHIRE HATHAWAY lands on its name
                        (his words are spoken; the screen shows only the source CNBC · 18 OCT 2010); on "one point two
                        trillion" $1.2 TRILLION lands (cobalt) / MARKET VALUE · AS OF 18 DEC 2026 and the computation
    C k=2  lines 7-9    IN THIS FILM: six woven chapter tapes (I THE CIGAR BUTT ... VI WHAT YOU CAN COPY) laid out pale,
                        lit as the voice names them; right, the open loop: INCOME TAX PAID · 1965 $0 (on "no income
                        tax") · 2024 $ ? BILLION (on "biggest") · ANSWERED IN CHAPTER V (chapter V pays it off)
    D k=3  lines 10-12  the board minutes of 29 Jul 1954 (RECREATION, the real sentence highlighted on "dying"); 1955 ·
                        THE MERGER: 14 mill icons (ONE MILL = ONE PLANT) on "fourteen plants", 10,000 WORKERS; on "Nine
                        plants closed" nine go dark; 7 YEARS OF LOSSES; NET WORTH −37% on "more than a third"
    E k=4  lines 13-15  DECEMBER 1962 · ONE BOBBIN = $1 A SHARE: PRICE PAID $7.50 (7.5 bobbins wound cobalt on "seven
                        dollars fifty") vs WORKING CAPITAL $10.25 (10.25 wound in ink on "working capital"), one scale;
                        the 2014 letter (RECREATION) with the cigar-butt sentence highlighted (push-in); a slip with
                        "That was a monumentally stupid decision." slides on and is highlighted on "monumentally"
    F k=5  lines 16-20  APRIL 1965 · ONE BOBBIN = 1% OF THE SHARES: 100 bobbins, 38.6 wound on "thirty-nine", 38.6%;
                        MAY 1965 · CONTROL on "control", AGED 34 on "thirty-four"; MORE THAN 25% OF HIS PARTNERSHIP'S
                        MONEY (a quarter ring) on "quarter"; the letter slip "I became the dog who caught the car."
                        highlighted on "dog"; on "drive" the cobalt arrow out right along the storey, into the turn
Every number comes from ctx.F (facts.py). Facts land with Land (no roll) or are static; bobbin windings are pictures of
the unit. Nothing here may be added after E(20) + 0.4; scene.py adds the turn (U1, J2).
"""
import kit
from kit import Donut, Txt
from engine import Print

from items import (COBALT, COBALT_DEEP, DIMTXT, INK, MUTE, Arrow, Bobbins, Clips, ClothTag, LetterPage, LitTxt,
                   MillIcons, Ping, Ring, Strike, Veil)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note = ctx.add, ctx.frame, ctx.head, ctx.note

    def Land(*a, **k):
        return add(ctx.Land(*a, **k))
    SW, SH = ctx.SW, ctx.SH
    res = doc.res()
    tw = lambda s_, size, font="cond", track=0.04: kit.text_width(res, s_, size, font, track)     # noqa: E731

    def photo(key, x, y, w, aspect, t_in, rot=0.0):
        h = w / aspect
        add(Print(key, x, y, w, rot=rot, t_in=t_in, border=0.03, pin=False, sfx=False))
        add(Clips(x, y - h / 2 - w * 0.03, w, t_in, rot=rot))
        return h

    def tag(text, x, y, t, size=84, rgb=COBALT):
        """a cobalt tag (TOP-LEFT at x, y), light type"""
        tg = kit.Tag(text, 0, 0, size, t, rgb=rgb, text_rgb=(248, 246, 238))
        tg.x = x + tg.width(res) / 2
        tg.y = y
        return add(tg)

    # ================================================================ A  the hook (frame 0): lines 1-4
    ax, ay = ctx.st(1, 0)
    t_agree, t_offer = W(2, "eleven and a half"), W(2, "three-eighths")
    t_gap, t_sell, t_ctrl = W(3, "twelve"), W(4, "didn't sell"), W(4, "control")
    # left: the tender letter (RECREATION), slightly turned, clipped to the cloth
    lp = add(LetterPage(ax - 1130, ay + 40, 1180, 1420, -1.0, [F.TENDER_WORDS], size=86,
                        header="BERKSHIRE · 6 MAY 1964", footer="RECREATION · 2014 LETTER",
                        hi=[(0, t_offer)], at=4, rows=10, rot=-1.4, hsize=72, sfx=False))
    add(Clips(ax - 1130, ay + 40 - 710, 1180, -1.0, rot=-1.4))
    sx_, sy_ = lp.line_xy(0)
    add(Strike(sx_ - 10, sx_ + tw(F.TENDER_WORDS, 86, "mono", 0.0) + 20, sy_ - 28, t_sell, width=12, rgb=INK))
    # right: one share, two prices; the gap; what it became
    rx = ax - 300
    head("MAY 1964  ·  ONE SHARE, TWO PRICES", rx, ay - 650, -1.0, size=96, align="left")
    add(LitTxt("AGREED", rx, ay - 455, 96, -1.0, t_agree, align="left", track=0.08, rgb=MUTE))
    add(LitTxt(F.AGREED_S, rx + 520, ay - 440, 190, -1.0, t_agree - 0.05, align="left", track=0.02))
    add(LitTxt("OFFERED", rx, ay - 235, 96, -1.0, t_offer, align="left", track=0.08, rgb=MUTE))
    add(LitTxt(F.OFFERED_S, rx + 520, ay - 220, 190, -1.0, t_offer - 0.05, align="left", track=0.02))
    add(Txt(F.GAP_S, rx - 20, ay + 300, 560, -1.0, rgb=COBALT_DEEP, align="left", track=0.0, font="slab"))
    gx_ = rx + tw(F.GAP_S, 560, "slab", 0.0) + 60
    add(Txt("THE GAP,", gx_, ay + 120, 110, -1.0, rgb=INK, align="left", track=0.06))
    add(Txt("A SHARE", gx_, ay + 250, 110, -1.0, rgb=INK, align="left", track=0.06))
    add(Ring(rx + tw(F.GAP_S, 560, "slab", 0.0) / 2 - 20, ay + 118, tw(F.GAP_S, 560, "slab", 0.0) / 2 + 90, t_gap,
             width=14, dur=0.4, ry=270))
    note("WHAT IT BECAME:", rx, ay + 560, -1.0, size=84, rgb=MUTE, align="left", track=0.07)
    wx_ = rx + tw("WHAT IT BECAME:", 84, "cond", 0.07) + 40
    add(Txt(F.MCAP_S, wx_, ay + 568, 130, -1.0, rgb=INK, align="left", track=0.03))
    note("MARKET VALUE  ·  AS OF 18 DEC 2026", rx, ay + 680, -1.0, align="left")
    tag(F.CONTROL_S, rx + 1350, ay - 520, t_ctrl, size=80)
    # camera: frame 0 a little wide (the looms and the dark windows round 1A), easing in; the light walks
    frame(0.0, ax, ay + 20, SW, SH, zoom=0.74, rot=-0.10, strength=0.14, radius=4200)
    frame(1.8, ax - 4, ay + 14, SW, SH, zoom=0.79, rot=-0.07, strength=0.18, radius=3800, light=(ax - 900, ay))
    frame(t_agree + 0.2, ax + 2, ay + 4, SW, SH, zoom=0.875, rot=-0.03, strength=0.22, radius=3400, light=(ax + 300, ay - 300))
    frame(t_gap + 0.25, ax + 6, ay + 2, SW, SH, zoom=0.89, rot=0.02, strength=0.24, radius=3300, light=(ax + 200, ay + 150))
    frame(E(4) - 0.15, ax + 9, ay, SW, SH, zoom=0.895, rot=0.05, strength=0.24, radius=3300, light=(ax + 300, ay))

    # ================================================================ B  the dumbest stock; what it became: lines 5-6
    bx, by = ctx.st(1, 1)
    t_lay = L(5) - 0.6
    t_name, t_tril = W(5, "Berkshire"), W(6, "one point two")
    ph = photo("P01", bx - 1180, by - 90, 1080, 494 / 365, t_lay, rot=-0.8)
    note("WARREN BUFFETT", bx - 1720, by + 400, t_lay, align="left", size=80, rgb=INK)
    note("PHOTO: AARON FRIEDMAN", bx - 1720, by + 495, t_lay, align="left")
    note("CC BY 2.0", bx - 1720, by + 585, t_lay, align="left")
    cx_ = bx - 430
    head("HIS VERDICT, DECADES LATER", cx_, by - 650, t_lay, align="left")
    add(LitTxt(F.NAME_S, cx_, by - 400, 200, t_lay, t_name - 0.05, align="left", track=0.02, font="slab",
               dim_rgb=DIMTXT, max_w=2180))
    note(F.DUMBEST_SRC, cx_, by - 270, t_lay, align="left")
    add(Ping(cx_ + 1090, by - 470, t_name + 0.05, r=300, sfx=False))
    Land(cx_, by + 170, 330, F.MCAP / 1e12, t_tril - 0.05, fmt=lambda v: F.MCAP_S, align="left", rgb=COBALT_DEEP,
         spin_from=t_lay, max_w=2200)
    add(LitTxt(F.MCAP_NOTE, cx_, by + 300, 104, t_lay, t_tril, align="left", track=0.06))
    note(F.MCAP_CALC[:F.MCAP_CALC.index(" = ")], cx_, by + 420, t_lay, align="left", size=72, max_w=2150)
    note(F.MCAP_CALC[F.MCAP_CALC.index(" = ") + 1:], cx_, by + 510, t_lay, align="left", size=72, max_w=2150)
    note(F.MCAP_CNBC, cx_, by + 600, t_lay, align="left", size=72, max_w=2150)
    frame(L(5) + 0.45, bx - 4, by + 4, SW, SH, zoom=0.89, rot=-0.05, strength=0.26, radius=3200, light=(bx - 900, by - 100))
    frame(t_name + 0.3, bx, by + 2, SW, SH, zoom=0.90, rot=-0.02, strength=0.27, radius=3100, light=(bx + 400, by - 380))
    frame(t_tril + 0.3, bx + 4, by, SW, SH, zoom=0.905, rot=0.02, strength=0.28, radius=3100, light=(bx + 450, by + 200))
    frame(E(6) - 0.15, bx + 7, by - 2, SW, SH, zoom=0.91, rot=0.04, strength=0.28, radius=3100, light=(bx + 450, by + 200))

    # ================================================================ C  the promise and the open loop: lines 7-9
    cx, cy = ctx.st(1, 2)
    t_lay = L(7) - 0.6
    names = {1: W(7, "failing mill"), 2: W(8, "engine"), 3: W(8, "big buys"), 4: W(8, "big buys") + 0.25,
             5: W(8, "record"), 6: W(8, "copy")}
    head("IN THIS FILM", cx - 1760, cy - 650, t_lay, align="left")
    for ch in range(1, 7):
        num, title, sub = F.CHAPTERS[ch]
        add(ClothTag(cx - 900, cy - 460 + (ch - 1) * 218, 1720, 170, t_lay, names[ch], f"{num}   {title}", size=92,
                     sfx=ch > 1))
    t_tax0, t_tax1 = W(9, "no income tax"), W(9, "biggest")
    ox = cx + 180
    head("INCOME TAX PAID", ox, cy - 650, t_lay, align="left")
    add(LitTxt("1965", ox, cy - 330, 150, t_lay, t_tax0, align="left", track=0.03))
    Land(ox + 520, cy - 330, 230, 0, t_tax0 - 0.05, fmt=lambda v: "$0", align="left", rgb=INK, spin_from=t_lay)
    note("WHEN HE TOOK OVER", ox, cy - 220, t_lay, align="left")
    add(LitTxt("2024", ox, cy + 70, 150, t_lay, t_tax1, align="left", track=0.03))
    add(LitTxt("$ ? BILLION", ox + 520, cy + 70, 230, t_lay, t_tax1 - 0.05, align="left", track=0.02, rgb=COBALT_DEEP))
    note("A RECORD FOR ANY COMPANY?", ox, cy + 180, t_lay, align="left")
    tag("ANSWERED IN CHAPTER V", ox, cy + 330, t_tax1 + 0.35, size=84)
    frame(L(7) + 0.45, cx - 6, cy + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.26, radius=3200, light=(cx - 900, cy - 300))
    frame(W(8, "big buys") + 0.2, cx - 2, cy + 2, SW, SH, zoom=0.895, rot=-0.01, strength=0.27, radius=3200,
          light=(cx - 900, cy + 100))
    frame(t_tax0 + 0.2, cx + 2, cy, SW, SH, zoom=0.90, rot=0.02, strength=0.28, radius=3100, light=(cx + 900, cy - 250))
    frame(E(9) - 0.15, cx + 6, cy - 2, SW, SH, zoom=0.905, rot=0.04, strength=0.28, radius=3100, light=(cx + 900, cy + 100))
    frame(E(9) + 0.30, cx + 7, cy - 2, SW, SH, zoom=0.906, rot=0.045, strength=0.28, radius=3100, light=(cx + 900, cy + 100))

    # ================================================================ D  the dying industry, 1954-1962: lines 10-12
    dx, dy = ctx.st(1, 3)
    t_lay = L(10) - 0.6
    t_dying, t_14, t_10k = W(10, "dying"), W(11, "fourteen"), W(11, "ten thousand")
    t_7, t_9, t_third = W(12, "Seven years"), W(12, "Nine of its"), W(12, "more than a third")
    mins = ["The textile industry in New", "England started going out of", "business forty years ago."]
    add(LetterPage(dx - 1120, dy + 30, 1300, 1480, t_lay, mins, size=80, header="MINUTES · 29 JUL 1954",
                   footer="RECREATION · 2014 LETTER", hi=[(0, t_dying - 0.1), (1, t_dying + 0.15),
                                                                          (2, t_dying + 0.4)], at=3, rows=11, rot=1.1, hsize=72))
    add(Clips(dx - 1120, dy + 30 - 740, 1300, t_lay, rot=1.1))
    mx = dx - 300
    head("1955  ·  THE MERGER", mx, dy - 650, t_lay, align="left")
    note(F.UNIT_PLANT, mx + 1180, dy - 650, t_lay, align="left", rgb=COBALT_DEEP)
    dark = [None] * 14
    for i in range(9):
        dark[13 - i] = t_9 + 0.06 * i
    add(MillIcons(mx + 120, dy - 300, 7, 300, 210, t_lay, dark=dark[:7]))
    add(MillIcons(mx + 120, dy - 20, 7, 300, 210, t_lay, dark=dark[7:]))
    add(LitTxt("14 PLANTS", mx, dy + 180, 150, t_lay, t_14 - 0.05, align="left", track=0.03))
    add(LitTxt(F.WORKERS_S, mx + 780, dy + 180, 150, t_lay, t_10k - 0.05, align="left", track=0.03))
    add(LitTxt("LOSSES FOR 7 YEARS", mx, dy + 390, 110, t_lay, t_7, align="left", track=0.05))
    add(LitTxt("9 OF 14 SHUT", mx + 1250, dy + 390, 110, t_lay, t_9, align="left", track=0.05, rgb=INK))
    add(LitTxt("NET WORTH", mx, dy + 600, 110, t_lay, t_third, align="left", track=0.05))
    Land(mx + 580, dy + 610, 190, -37, t_third - 0.05, fmt=lambda v: F.SHRINK_S, align="left", rgb=INK, spin_from=t_lay)
    note("1955-1962  ·  BERKSHIRE HATHAWAY 2014 LETTER", mx, dy + 700, t_lay, align="left", size=72, max_w=2000)
    frame(L(10) + 0.45, dx - 6, dy + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.26, radius=3200, light=(dx - 1100, dy))
    frame(t_dying + 0.4, dx - 2, dy + 2, SW, SH, zoom=0.895, rot=-0.02, strength=0.27, radius=3200, light=(dx - 1000, dy - 100))
    frame(t_14 + 0.3, dx + 2, dy, SW, SH, zoom=0.90, rot=0.01, strength=0.28, radius=3100, light=(dx + 700, dy - 200))
    frame(E(12) - 0.15, dx + 6, dy - 2, SW, SH, zoom=0.905, rot=0.04, strength=0.28, radius=3100, light=(dx + 700, dy + 300))

    # ================================================================ E  December 1962: the cigar butt: lines 13-15
    ex, ey = ctx.st(1, 4)
    t_lay = L(13) - 0.6
    t_750, t_wc = W(13, "seven dollars"), W(13, "working capital")
    t_cigar, t_stupid = W(14, "discarded"), W(15, "monumentally")
    lx = ex - 1760
    head("DECEMBER 1962", lx, ey - 650, t_lay, align="left")
    note(F.UNIT_SHARE_DOLLAR, lx, ey - 545, t_lay, align="left", rgb=COBALT_DEEP)
    pb, bw_, bh_ = 104.0, 78.0, 150.0
    bx0 = lx + 60
    add(LitTxt("PRICE PAID", lx, ey - 330, 100, t_lay, t_750, align="left", track=0.06))
    Land(lx + 920, ey - 322, 140, F.FIRST_BUY_PRICE, t_750 - 0.05, fmt=lambda v: F.PRICE_1962_S, align="left",
         rgb=COBALT_DEEP, spin_from=t_lay)
    add(Bobbins(bx0, ey - 160, 11, 1, pb, 0, bw_, bh_, t_lay,
                lit=lambda t, t0_=t_750: 0.0 if t < t0_ - 0.1 else F.FIRST_BUY_PRICE * kit.clamp((t - t0_ + 0.1) / 0.7)))
    add(LitTxt("WORKING CAPITAL", lx, ey + 90, 100, t_lay, t_wc, align="left", track=0.06))
    Land(lx + 920, ey + 98, 140, F.WORKING_CAPITAL_PS_1962, t_wc - 0.05, fmt=lambda v: F.WC_1962_S, align="left",
         rgb=INK, spin_from=t_lay)
    add(Bobbins(bx0, ey + 260, 11, 1, pb, 0, bw_, bh_, t_lay, rgb=(70, 64, 62),
                lit=lambda t, t0_=t_wc: 0.0 if t < t0_ - 0.1 else F.WORKING_CAPITAL_PS_1962 * kit.clamp((t - t0_ + 0.1) / 0.8)))
    note("BOOK VALUE: " + F.BOOK_1962_S + " A SHARE", lx, ey + 480, t_lay, align="left", size=72)
    note("BERKSHIRE HATHAWAY 2014 LETTER", lx, ey + 570, t_lay, align="left", size=72)
    cig = ["Buying the stock at that price", "was like picking up a discarded", "cigar butt that had one puff",
           "remaining in it."]
    pg = add(LetterPage(ex + 980, ey - 90, 1560, 1000, t_lay, cig, size=78, header="2014 LETTER · 27 FEB 2015",
                        footer="RECREATION", hi=[(1, t_cigar - 0.15), (2, t_cigar + 0.25), (3, t_cigar + 0.65)],
                        at=2, rows=7, rot=0.8, hsize=70))
    add(Clips(ex + 980, ey - 90 - 500, 1560, t_lay, rot=0.8))
    slip = add(LetterPage(ex + 930, ey + 650, 1640, 260, W(15, "Turning") - 0.1, ["That was a monumentally stupid decision."],
                          size=72, hi=[(0, t_stupid - 0.1)], at=0, rows=1, rot=-1.2, hsize=40, lead=1.0))
    slip.row_y = lambda i, _s=slip: 22.0
    frame(L(13) + 0.45, ex - 6, ey + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.26, radius=3200, light=(ex - 900, ey - 200))
    frame(t_wc + 0.3, ex - 3, ey + 2, SW, SH, zoom=0.895, rot=-0.02, strength=0.27, radius=3200, light=(ex - 900, ey + 150))
    frame(max(t_wc + 0.9, E(13) + 0.1, t_cigar - 1.25), ex - 1, ey + 2, SW, SH, zoom=0.898, rot=-0.01, strength=0.27, radius=3200,
          light=(ex - 900, ey + 150))
    qx, qy = ex + 1190, ey - 90
    ctx.cam(t_cigar - 0.3, qx, qy + 50, 1.21, 0.3, radius=1800, strength=0.3)
    ctx.cam(E(14) - 0.1, qx + 8, qy + 50, 1.22, 0.4, radius=1800, strength=0.3)
    frame(t_stupid - 0.25, ex + 4, ey + 20, SW, SH, zoom=0.90, rot=0.02, strength=0.27, radius=3100, light=(ex + 900, ey + 450))
    frame(E(15) - 0.15, ex + 7, ey + 18, SW, SH, zoom=0.905, rot=0.04, strength=0.28, radius=3100, light=(ex + 900, ey + 450))

    # ================================================================ F  control, April-May 1965: lines 16-20
    fx, fy = ctx.st(1, 5)
    t_lay = L(16) - 0.6
    t_39, t_34, t_ctl = W(16, "thirty-nine"), W(17, "thirty-four"), W(17, "control")
    t_q, t_dog, t_drive = W(18, "quarter"), W(19, "dog"), W(20, "drive")
    lx = fx - 1760
    head("APRIL 1965", lx, fy - 650, t_lay, align="left")
    note(F.UNIT_PCT, lx, fy - 545, t_lay, align="left", rgb=COBALT_DEEP)
    pb = 98.0
    add(Bobbins(lx + 50, fy - 380, 10, 10, pb, 90, 64, 80, t_lay, order="up",
                lit=lambda t, t0_=t_39: 0.0 if t < t0_ - 0.5 else F.STAKE * 100 * kit.clamp((t - t0_ + 0.5) / 0.9)))
    rx2 = lx + 1080
    Land(rx2, fy - 250, 250, F.STAKE * 100, t_39 - 0.05, fmt=lambda v: F.STAKE_S, align="left", rgb=COBALT_DEEP,
         spin_from=t_lay)
    add(LitTxt("OF THE SHARES", rx2, fy - 120, 100, t_lay, t_39, align="left", track=0.06))
    note(F.STAKE_SHARES_S[:F.STAKE_SHARES_S.index(" · ")], rx2, fy - 20, t_lay, align="left", size=74)
    note("HELD BY HIS PARTNERSHIP (BPL)", rx2, fy + 70, t_lay, align="left", size=74)
    tag(F.CONTROL_S, rx2, fy + 190, t_ctl, size=96)
    Land(rx2 + 1060, fy + 290, 130, F.AGE_AT_CONTROL, t_34 - 0.05, fmt=lambda v: F.AGE_S, align="left", rgb=INK,
         spin_from=t_lay)
    dnx, dny = fx + 1360, fy - 300
    add(Donut(dnx, dny, 270, 0.25, t_lay, t_q - 0.05, dur=0.5, width=70, rgb=COBALT, rest=(200, 192, 172)))
    Land(dnx, dny + 40, 110, 25, t_q - 0.05, fmt=lambda v: "25%+", rgb=COBALT_DEEP)
    add(LitTxt("OF BPL'S", dnx, dny + 400, 76, t_lay, t_q, track=0.05))
    add(LitTxt("CAPITAL, IN", dnx, dny + 480, 76, t_lay, t_q, track=0.05))
    add(LitTxt("BERKSHIRE", dnx, dny + 560, 76, t_lay, t_q, track=0.05))
    slip2 = add(LetterPage(fx + 200, fy + 640, 2200, 280, W(19, "In his words") - 0.1, ["I became the dog who caught the car."],
                           size=86, hi=[(0, t_dog - 0.1)], at=0, rows=1, rot=-0.9, hsize=40, lead=1.0,
                           footer=""))
    slip2.row_y = lambda i, _s=slip2: 28.0
    note("2014 LETTER · RECREATION", fx + 1290, fy + 455, W(19, "In his words") - 0.1, size=70, align="right")
    # the turn: the cobalt arrow out right, the loom's figures sink back
    add(Arrow((fx + 1250, fy + 760), (fx + 1900, fy + 760), t_drive - 0.1, dur=0.45, width=20, head=80, rgb=COBALT))
    add(Veil(ctx.board, fx - 1900, fy - 880, fx + 1900, fy + 520, t_drive + 0.15, strength=0.35, dur=0.5))
    frame(L(16) + 0.45, fx - 6, fy + 4, SW, SH, zoom=0.89, rot=-0.04, strength=0.26, radius=3200, light=(fx - 1250, fy - 50))
    frame(t_39 + 0.4, fx - 3, fy + 2, SW, SH, zoom=0.895, rot=-0.02, strength=0.27, radius=3200, light=(fx - 600, fy - 150))
    frame(t_ctl + 0.25, fx, fy, SW, SH, zoom=0.90, rot=0.0, strength=0.27, radius=3200, light=(fx + 200, fy + 200))
    frame(t_q + 0.25, fx + 3, fy, SW, SH, zoom=0.90, rot=0.02, strength=0.28, radius=3100, light=(fx + 1200, fy - 150))
    frame(t_dog + 0.1, fx + 5, fy + 8, SW, SH, zoom=0.905, rot=0.03, strength=0.28, radius=3100, light=(fx + 300, fy + 500))
    frame(E(20) - 0.15, fx + 60, fy + 6, SW, SH, zoom=0.90, rot=0.05, strength=0.26, radius=3400, light=(fx + 800, fy + 300))
