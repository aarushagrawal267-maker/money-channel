"""Chapter 1  I · A CASH COUNTRY  (lines 1-17: the hook, then India before UPI).  Row 1 (y = 0), travelled LEFT -> RIGHT:
positions 1A..1F at x = 0, 5400 ... 27,000.

Positions (ctx.st(1, k), k = 0..5 in visiting order):
    A k=0  lines 1-3    FRAME 0, the hook: 9,500 (huge) / PAYMENTS EVERY SECOND / ON AVERAGE · NOVEMBER 2026, a call
                        meter counting payments since frame 0 at that average rate (a clock), the whole board's lamps
                        blazing; right: a 10 x 10 lamp square, 87 lamps light on "one system" and 87% lands on "U-P-I"
                        (UPI vs all digital payments, by count, Sep 2026); ₹0 / FEE FOR THE PERSON PAYING lights on "free"
    B k=1  lines 4-6    ONE LAMP = 1 LAKH, one scale: a field of 115 x 77 lamp caps; on "thirteen" its first 13.86 lamps
                        light (the 13.9 lakh card machines of March 2016, P01 a card machine beside them), ringed; on
                        "eighty-eight" the whole field sweeps on (88.6 crore UPI QR codes, Sep 2026); ×639 on "six hundred"
    C k=2  lines 7-9    the promise: a rail of ten year-lamps 2016 -> 2026 fills on "ten years"; the film's route as five
                        ivory designation strips (II THE IDEA ... VI THE CRACKS) whose lamps light as the voice names
                        them; THE BILL · CHAPTER V with ₹ ? CRORE A YEAR (the open loop) on "bill"
    D k=3  lines 10-12  ten years ago (the board's lamps go nearly dark on "Ten"): P05 an Indian vegetable market; ONE LAMP = 10 CRORE:
                        807 crore ATM withdrawals vs 117 crore shop payments (2015-16), 87% / 13% on "nine"; card
                        transactions per person, India 6.7 vs China 14.4 lamps (one lamp = one), lit on their words
    E k=4  lines 13-15  two 24-hour exchange clocks: NEFT (batch dots inside bank hours, an ILLUSTRATION) on "batches";
                        IMPS 22 CRORE on "twenty-two"; the UPI day: a green sector of 6.4 hours sweeps on "six and a half"
    F k=5  lines 16-17  the exchange: NPCI (non-profit, since Dec 2008) as a hub; on "connect" patch cords run from five
                        generic APP plugs into it and six generic BANK jacks light on "every bank"; on "trickle" everything
                        dims but one faint flickering lamp; the green arrow out right along the trunk line, into the turn
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or are static; lamp sweeps are pictures
of the unit. Nothing here may be added after E(17) + 0.4; scene.py adds the turn (U1, J2).
"""
import kit
from kit import Txt
from engine import Print

from items import (CORD, CORD2, INK, IVORY, LAMP, LAMP_DEEP, MUTE, PRINT, Arrow, Bezel, CallMeter, CardBlank, Cord,
                   Dial24, Glint, Jack, LampField, LitTxt, Loop, Ping, Plate, Ring, Strip, draw_lamp)
import items as I


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note = ctx.add, ctx.frame, ctx.head, ctx.note

    def Land(*a, **k):
        return add(ctx.Land(*a, **k))
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731

    def photo(key, x, y, w, aspect, t_in, rot=0.0):
        h = w / aspect
        add(Bezel(x, y, w, h, t_in, rot=rot, pad=44))
        add(Print(key, x, y, w, rot=rot, t_in=t_in, border=0.0, pin=False, sfx=False))
        add(Glint(x, y, w, h, t_in))
        return h

    def tag(text, x, y, t, size=86):
        """a green tag (TOP-LEFT at x, y), dark type"""
        tg = kit.Tag(text, 0, 0, size, t, rgb=LAMP, text_rgb=PRINT)
        tg.x = x + tg.width(res) / 2
        tg.y = y
        return add(tg)

    # ================================================================ A  the hook (frame 0): lines 1-3
    ax, ay = ctx.st(1, 0)
    x0 = ax - 1730
    t_one, t_upi, t_free = W(2, "one system"), W(2, "U-P-I"), W(3, "free")
    head("UPI IN INDIA  ·  NOVEMBER 2026", x0, ay - 650, -1.0, size=100, align="left")
    add(Txt(F.PER_SEC_S, x0 - 10, ay - 85, 600, -1.0, rgb=INK, align="left", track=0.02))
    add(Txt("PAYMENTS EVERY SECOND", x0, ay + 95, 150, -1.0, rgb=INK, align="left", track=0.05))
    add(Txt(F.PER_SEC_NOTE, x0, ay + 200, 100, -1.0, rgb=LAMP, align="left", track=0.08))
    note("NPCI DATA, AS REPORTED · 1 DEC 2026", x0, ay + 292, -1.0, align="left")
    add(CallMeter(x0 + 650, ay + 590, 1300, -1.0, lambda t: F.METER_RATE * max(0.0, t), digits=9,
                  label="SINCE THIS FILM BEGAN, AT THAT RATE"))
    # right: UPI's share of digital payments, 100 lamps (87 lit) + the fee for the payer
    rx = ax + 90
    pitch = 80.0
    fld = add(LampField(rx + 43, ay - 575, 10, 10, pitch, -1.0,
                        lit=lambda t: 87.0 * kit.clamp((t - (t_one - 0.25)) / 0.75) if t > t_one - 0.25 else 0.0,
                        order="up", r=30))
    lx = rx + 43 + 9 * pitch + 140
    Land(lx, ay - 250, 320, F.SHARE_DIG * 100, t_upi - 0.05, fmt=lambda v: F.SHARE_S, rgb=LAMP, align="left",
         spin_from=-1.0)
    add(LitTxt("OF ALL DIGITAL", lx, ay - 110, 100, -1.0, t_upi, align="left", track=0.05))
    add(LitTxt("PAYMENTS, BY COUNT", lx, ay - 10, 100, -1.0, t_upi, align="left", track=0.05))
    note("RBI · SEPTEMBER 2026", lx, ay + 90, -1.0, align="left")
    note("ONE LAMP = 1% OF THEM", lx, ay + 190, -1.0, align="left")
    add(LitTxt(F.FREE_S, rx + 20, ay + 590, 300, -1.0, t_free - 0.05, rgb=LAMP, align="left", track=0.02))
    fx_ = rx + 20 + tw(F.FREE_S, 300, 0.02) + 70
    add(LitTxt(F.FREE_SUB, fx_, ay + 480, 104, -1.0, t_free, align="left", track=0.05))
    note("PAYMENTS COUNCIL OF INDIA · 7 AUG 2026", fx_, ay + 580, -1.0, align="left")
    note("NPCI MDR FAQ · 15 SEP 2026", fx_, ay + 675, -1.0, align="left")
    # camera: frame 0 a little wide (the blazing switchboard round the position), easing in; the lamp walks
    frame(0.0, ax, ay + 10, 3600, 1500, zoom=0.80, rot=-0.08, strength=0.16, radius=3800)
    frame(1.6, ax - 4, ay + 8, 3600, 1500, zoom=0.815, rot=-0.06, strength=0.18, radius=3700, light=(ax - 900, ay))
    frame(t_one + 0.3, ax + 2, ay + 4, 3600, 1500, zoom=0.86, rot=-0.02, strength=0.22, radius=3400,
          light=(ax + 700, ay - 150))
    frame(t_free + 0.2, ax + 6, ay, 3600, 1500, zoom=0.88, rot=0.03, strength=0.24, radius=3300, light=(ax + 500, ay + 300))
    frame(E(3) - 0.15, ax + 8, ay - 2, 3600, 1500, zoom=0.885, rot=0.05, strength=0.24, radius=3300, light=(ax + 300, ay + 150))
    # (stage 4) the hook holds still through line 3's pause (the thumbnail, meta.json thumb_t = E(3) + 0.3: everything lit,
    # no motion blur), then glides to 1B (about 1.0 s, arriving at L(4) + 0.45 as before)
    frame(E(3) + 0.15, ax + 8.5, ay - 2, 3600, 1500, zoom=0.8855, rot=0.052, strength=0.24, radius=3300, light=(ax + 300, ay + 150))
    frame(E(3) + 0.42, ax + 9, ay - 2, 3600, 1500, zoom=0.886, rot=0.054, strength=0.24, radius=3300, light=(ax + 300, ay + 150))

    # ================================================================ B  card machines vs QR codes, one scale: lines 4-6
    bx, by = ctx.st(1, 1)
    t_lay = L(4) - 0.6
    t_13, t_88, t_600 = W(4, "thirteen"), W(5, "eighty-eight"), W(6, "six hundred")
    p = 17.0
    gx, gy = bx - 150, by - 590                                   # the field's top-left lamp
    cols, rows = F.QR_GRID
    add(LampField(gx, gy, cols, rows, p, t_lay, r=6.2, order="rows", glow=False,
                  lit=lambda t: (F.POS_LAMPS if t >= t_13 else 0.0) if t < t_88 else
                  F.POS_LAMPS + (F.QR_LAMPS - F.POS_LAMPS) * kit.clamp((t - t_88) / 1.3) ** 1.6))
    add(Loop(gx - 28, gy - 28, gx + 14 * p + 10, gy + 28, t_13 + 0.05, radii=(26, 26, 26, 26), width=9, dur=0.35))
    add(Arrow((gx - 260, gy + 40), (gx - 50, gy + 6), t_13 + 0.1, dur=0.3, width=10, head=40, rgb=LAMP))
    head(F.UNIT_QR + "  ·  ONE SCALE", bx - 1730, by - 650, t_lay, size=100, align="left", rgb=LAMP)
    Land(bx - 1730, by - 450, 210, F.POS_LAMPS, t_13 - 0.05, fmt=lambda v: F.POS_S, align="left", spin_from=t_lay)
    add(LitTxt("CARD MACHINES · MARCH 2016", bx - 1730, by - 350, 96, t_lay, t_13, align="left", track=0.05))
    ph = photo("P01", bx - 1300, by + 5, 760, 1023 / 720, t_lay)
    for k_, s_ in enumerate(("A CARD MACHINE", "PHOTO: JEEPERSMEDIA", "CC BY 2.0")):
        note(s_, bx - 860, by + 110 + 88 * k_, t_lay, align="left")
    Land(bx - 1730, by + 600, 230, F.QR_LAMPS, t_88 - 0.05, fmt=lambda v: F.QR_S, align="left", rgb=LAMP)
    add(LitTxt(F.QR_LABEL, bx - 1730, by + 715, 96, t_lay, t_88, align="left", track=0.05, max_w=1420))
    note("RBI: STATIC QR CODES ONLY  ·  CARD MACHINES, MARCH 2016", gx, gy + (rows - 1) * p + 92, t_lay, align="left",
         max_w=cols * p)
    ratio = add(Plate(gx + (cols - 1) * p / 2, gy + (rows - 1) * p * 0.52, 760, 330, t_600 - 0.02, t_600 - 0.02,
                      F.RATIO_S, size=270, align="center"))
    ratio.sfx = True
    add(Txt("QR CODES FOR EACH 2016 CARD MACHINE", gx + (cols - 1) * p / 2, gy + (rows - 1) * p * 0.52 + 290, 92,
            t_600 + 0.1, rgb=INK, track=0.05))
    frame(L(4) + 0.45, bx, by, zoom=Z, strength=0.3)
    ctx.cam(t_13 + 0.25, bx - 820, gy + 420, 1.13, -0.05, radius=1700, strength=0.3, light=(gx + 60, gy))
    ctx.cam(t_88 - 0.25, bx - 830, gy + 430, 1.12, -0.02, radius=1700, strength=0.3, light=(gx + 60, gy))
    frame(t_88 + 0.75, bx, by, zoom=Z * 1.0, rot=0.04, strength=0.26, light=(gx + 900, by))
    frame(t_600 + 0.2, bx + 10, by, zoom=Z * 1.012, rot=0.08, strength=0.26, light=(gx + 900, by))
    frame(E(6) - 0.15, bx + 14, by + 2, zoom=Z * 1.02, rot=0.1, strength=0.26, light=(gx + 900, by + 100))

    # ================================================================ C  the promise and the open loop: lines 7-9
    cx, cy = ctx.st(1, 2)
    t_lay = L(7) - 0.6
    t_ten = W(7, "ten years")
    t_works, t_took, t_crack, t_bill = W(8, "works"), W(8, "took"), W(8, "crack"), W(9, "bill")
    head("IN THIS FILM", cx + 60, cy - 650, t_lay, size=100, align="left")
    # left: ten year-lamps on a rail, 2016 -> 2026
    yr_x0, yr_y = cx - 1600, cy - 250
    add(LampField(yr_x0, yr_y, 11, 1, 150.0, t_lay, r=40, order="rows",
                  lit=lambda t: 11.0 * kit.clamp((t - (t_ten - 0.6)) / 0.9) if t > t_ten - 0.6 else 0.0))
    add(Txt("2016", yr_x0 - 20, yr_y - 130, 200, t_lay, rgb=INK, align="left", track=0.03))
    add(Txt("2026", yr_x0 + 10 * 150 + 20, yr_y - 130, 200, t_lay, rgb=LAMP, align="right", track=0.03))
    add(LitTxt("A CASH COUNTRY", yr_x0 - 20, yr_y + 180, 96, t_lay, t_ten - 0.6, align="left", track=0.05))
    add(LitTxt(F.PER_SEC_S + " A SECOND", yr_x0 + 10 * 150 + 20, yr_y + 180, 96, t_lay, t_ten + 0.2, align="right",
               track=0.05))
    # left, lower: the open loop: the bill
    t_who = W(9, "who")
    tag("THE BILL  ·  CHAPTER V", cx - 1620, cy + 260, t_who - 0.1, size=90)
    add(Plate(cx - 1620 + 640, cy + 560, 1280, 210, t_lay, t_bill - 0.1, "₹ ?  CRORE A YEAR", size=150, align="center"))
    # right: the film's route, five designation strips (their lamps light as the voice names them)
    sx, sy0, sp = cx + 60, cy - 470, 250
    strips = [("II  ·  THE IDEA", t_works), ("III  ·  THE SHOCK", t_took), ("IV  ·  THE CURVE", t_took + 0.18),
              ("V  ·  THE BILL", t_bill + 0.05), ("VI  ·  THE CRACKS", t_crack)]
    for i, (s_, tl) in enumerate(strips):
        add(Strip(sx, sy0 + i * sp, 1640, 170, t_lay, tl, s_, size=104))
    note("THE CHAPTERS AHEAD", sx, sy0 + 4 * sp + 190, t_lay, align="left")
    frame(L(7) + 0.45, cx, cy, zoom=Z, strength=0.3, light=(cx - 900, cy - 250))
    frame(t_ten + 0.4, cx - 6, cy + 2, zoom=Z * 1.01, rot=-0.05, strength=0.28, light=(cx - 900, cy - 250))
    frame(t_works + 0.1, cx - 2, cy, zoom=Z * 1.015, rot=-0.02, strength=0.26, light=(cx + 850, cy - 150))
    frame(t_who + 0.1, cx + 2, cy + 4, zoom=Z * 1.02, rot=0.02, strength=0.26, light=(cx - 900, cy + 400))
    frame(E(9) + 0.3, cx + 6, cy + 6, zoom=Z * 1.028, rot=0.05, strength=0.26, light=(cx - 800, cy + 420))   # hold through
    # the beat after "bill" (line 9's 1.1 s gap): the open loop is read before the glide to D

    # ================================================================ D  ten years ago: a cash country: lines 10-12
    dx, dy = ctx.st(1, 3)
    t_lay = L(10) - 0.6
    t_ago = W(10, "Ten")
    t_nine, t_atm = W(11, "nine"), W(11, "ATMs")
    t_in67, t_cn = W(12, "six point"), W(12, "fourteen")
    head("2015-16  ·  DEBIT CARDS", dx - 1730, dy - 650, t_lay, size=100, align="left")
    ph5 = photo("P05", dx - 1280, dy - 185, 860, 1024 / 768, t_lay)
    note("AN INDIAN VEGETABLE MARKET", dx - 1710, dy - 185 + ph5 / 2 + 128, t_lay, align="left")
    note("PHOTO: SHANKAR S., CC BY 2.0", dx - 1710, dy - 185 + ph5 / 2 + 213, t_lay, align="left")
    # ONE LAMP = 10 CRORE: ATM withdrawals vs shop payments, one scale
    pp = 62.0
    ax0, ay0 = dx - 520, dy - 560
    n_atm = F.DEBIT_ATM_FY16 / F.CRORE / 10              # 80.7 lamps
    n_pos = F.DEBIT_POS_FY16 / F.CRORE / 10              # 11.7 lamps
    add(LampField(ax0, ay0, 10, 9, pp, t_lay, r=21, order="rows", n=81, rgb=(214, 206, 186),
                  lit=lambda t: n_atm * kit.clamp((t - (t_nine - 0.2)) / 0.6) if t > t_nine - 0.2 else 0.0))
    px0 = ax0 + 10 * pp + 260
    add(LampField(px0, ay0, 10, 2, pp, t_lay, r=21, order="rows", n=12,
                  lit=lambda t: n_pos * kit.clamp((t - (t_nine + 0.1)) / 0.3) if t > t_nine + 0.1 else 0.0))
    Land(ax0 - 10, ay0 + 9 * pp + 210, 220, F.ATM_SHARE * 100, t_nine + 0.05, fmt=lambda v: F.ATM_S, align="left",
         spin_from=t_lay)
    add(LitTxt("AT ATMS: " + F.ATM_N_S, ax0 + tw(F.ATM_S, 220, 0.03) + 40, ay0 + 9 * pp + 210, 96, t_lay, t_atm,
               align="left", track=0.05))
    Land(px0 - 30, ay0 + 2 * pp + 210, 220, (1 - F.ATM_SHARE) * 100, t_nine + 0.35, fmt=lambda v: F.POSUSE_S,
         align="left", rgb=LAMP, spin_from=t_lay)
    add(LitTxt("AT SHOPS:", px0 + tw(F.POSUSE_S, 220, 0.03) + 40, ay0 + 2 * pp + 130, 96, t_lay, t_nine + 0.35,
               align="left", track=0.05))
    add(LitTxt(F.POSUSE_N_S, px0 + tw(F.POSUSE_S, 220, 0.03) + 40, ay0 + 2 * pp + 225, 96, t_lay, t_nine + 0.35,
               align="left", track=0.05))
    note("ONE LAMP = 10 CRORE · DEBIT CARDS", px0 - 30, ay0 + 2 * pp + 330, t_lay, align="left", max_w=1200)
    note(F.SRC_RBI_JAN17, px0 - 30, ay0 + 2 * pp + 425, t_lay, align="left", max_w=1200)
    # card transactions per person, India vs China (one lamp = one), lit on their words
    ry0 = dy + 420
    add(LitTxt("INDIA", dx - 1730, ry0 + 36, 110, t_lay, t_in67, align="left", track=0.05))
    add(LampField(dx - 1330, ry0, 15, 1, 96.0, t_lay, r=32, n=7,
                  lit=lambda t: 6.7 if t >= t_in67 else 0.0))
    Land(dx - 1330 + 7 * 96 + 40, ry0 + 40, 140, F.CARD_TXNS_PER_PERSON, t_in67, fmt=lambda v: F.CARD_IN_S,
         align="left", spin_from=t_lay)
    add(LitTxt("CHINA", dx - 1730, ry0 + 186, 110, t_lay, t_cn, align="left", track=0.05))
    add(LampField(dx - 1330, ry0 + 150, 15, 1, 96.0, t_lay, r=32, n=15, rgb=(214, 206, 186),
                  lit=lambda t: F.CARD_CN if t >= t_cn else 0.0))
    Land(dx - 1330 + 15 * 96 + 40, ry0 + 190, 140, F.CARD_CN, t_cn, fmt=lambda v: F.CARD_CN_S, align="left",
         spin_from=t_lay)
    note("CARD TRANSACTIONS A PERSON  ·  ONE LAMP = ONE  ·  " + F.SRC_RBI_CP16, dx - 1730, ry0 + 330, t_lay,
         align="left", max_w=3450)
    frame(L(10) + 0.45, dx, dy, zoom=Z, strength=0.34, light=(dx - 1100, dy - 200))
    frame(t_nine + 0.3, dx + 4, dy - 2, zoom=Z * 1.01, rot=-0.04, strength=0.3, light=(dx + 100, dy - 250))
    frame(t_in67 + 0.1, dx + 8, dy + 2, zoom=Z * 1.016, rot=0.0, strength=0.28, light=(dx - 600, dy + 450))
    frame(E(12) - 0.15, dx + 12, dy + 6, zoom=Z * 1.024, rot=0.05, strength=0.28, light=(dx - 300, dy + 450))

    # ================================================================ E  slow rails, fast rails: lines 13-15
    ex, ey = ctx.st(1, 4)
    t_lay = L(13) - 0.6
    t_batch, t_22, t_six = W(13, "batches"), W(14, "twenty-two"), W(15, "six and")
    head("BEFORE UPI  ·  TWO RAILS BETWEEN BANKS", ex - 1730, ey - 650, t_lay, size=100, align="left")
    r = 440
    d1x, d1y = ex - 1230, ey - 90
    add(Dial24(d1x, d1y, r, t_lay, sectors=[(10, 17, (206, 196, 170), t_batch - 0.3, 0.01)],
               batches=[10, 11, 12, 13, 14, 15, 16], batch_t=t_batch))
    add(Txt("NEFT", d1x, d1y + r + 190, 140, t_lay, rgb=INK, track=0.05))
    add(LitTxt("IN BATCHES · " + F.NEFT_NOTE, d1x, d1y + r + 285, 92, t_lay, t_batch, track=0.05))
    note("ILLUSTRATION · RBI, 6 DEC 2019", d1x, d1y + r + 375, t_lay, max_w=1150)
    mx = ex - 230
    add(Txt("IMPS", mx, ey - 330, 140, t_lay, rgb=INK, track=0.05))
    Land(mx, ey - 110, 250, F.IMPS_CR, t_22 - 0.05, fmt=lambda v: F.IMPS_S, spin_from=t_lay)
    add(LitTxt("TRANSFERS, ALL OF 2015-16", mx, ey + 0, 92, t_lay, t_22, track=0.05))
    add(Arrow((mx + 200, ey + 120), (ex + 600, ey + 120), t_six - 0.3, dur=0.4, width=14, head=56, rgb=LAMP))
    d2x, d2y = ex + 1180, ey - 90
    add(Dial24(d2x, d2y, r, t_lay, sectors=[(0, F.IMPS_HOURS, LAMP, t_six - 0.1, 0.7)]))
    add(Txt("ONE UPI DAY, NOV 2026", d2x, d2y + r + 190, 104, t_lay, rgb=INK, track=0.05))
    Land(d2x, d2y + r + 330, 150, F.IMPS_HOURS, t_six + 0.6, fmt=lambda v: F.IMPS_HOURS_S, rgb=LAMP, spin_from=t_lay)
    note("RBI BULLETIN · 10 JAN 2017", mx, ey + 105, t_lay)
    note("YEAR 2015-16", mx, ey + 192, t_lay)
    frame(L(13) + 0.45, ex, ey, zoom=Z, strength=0.32, light=(d1x, d1y))
    frame(t_22 + 0.2, ex + 4, ey, zoom=Z * 1.012, rot=-0.04, strength=0.3, light=(mx, ey - 100))
    frame(t_six + 0.4, ex + 8, ey + 2, zoom=Z * 1.02, rot=0.02, strength=0.28, light=(d2x, d2y))
    frame(E(15) - 0.15, ex + 12, ey + 4, zoom=Z * 1.028, rot=0.05, strength=0.28, light=(d2x - 200, d2y))

    # ================================================================ F  the exchange: NPCI, apps and banks: lines 16-17
    fx, fy = ctx.st(1, 5)
    t_lay = L(16) - 0.6
    t_npci, t_conn, t_bank = W(16, "N-P-C-I"), W(17, "connect"), W(17, "every bank")
    t_trick = W(17, "At first") + 0.1          # the board dims on "At first", the faint lamp flickers through "trickle"
    head("THE BANKS' SHARED SWITCH", fx - 1730, fy - 650, t_lay, size=100, align="left")
    # the hub
    hx, hy = fx - 200, fy - 140
    add(Ring(hx, hy, 300, t_lay, width=26, rgb=I.CHROME_DK))
    add(Ring(hx, hy, 300, t_npci, width=16, rgb=LAMP, dur=0.4))
    add(Txt(F.NPCI_S, hx, hy + 60, 200, t_lay, rgb=INK, track=0.03))
    add(LitTxt(F.NPCI_SUB, hx, hy + 430, 104, t_lay, t_npci + 0.1, track=0.05))
    note(F.NPCI_NOTE, hx, hy + 530, t_lay, max_w=1750)
    note(F.SRC_RBI_PP19, hx, hy + 620, t_lay, max_w=1750)
    # left: five generic app plugs; right: six generic bank jacks
    apps = [(fx - 1550, fy - 560 + i * 200) for i in range(5)]
    for i, (px_, py_) in enumerate(apps):
        add(Txt("APP", px_ - 70, py_ + 30, 90, t_lay, rgb=MUTE, align="right", track=0.06))
        add(Cord((px_, py_), (hx - 300, hy - 120 + i * 60), t_conn - 0.1 + 0.08 * i, dur=0.55, sag=120, width=24,
                 rgb=CORD if i % 2 else CORD2, plug=120, sfx=(i == 0)))
    banks = [(fx + 1050, fy - 560 + i * 190) for i in range(6)]
    for i, (jx_, jy_) in enumerate(banks):
        add(Jack(jx_, jy_, 34, t_lay, label="BANK", lit_t=t_bank + 0.07 * i, size=86, unlit_t=t_trick - 0.1))
        add(Arrow((hx + 310, hy - 60 + i * 24), (jx_ - 70, jy_), t_bank - 0.15 + 0.05 * i, dur=0.35, width=8, head=34,
                  rgb=LAMP, t_out=t_trick - 0.2))
    note("GENERIC APPS AND BANKS", fx + 980, fy + 690, t_lay, align="left")
    # the trickle: one faint lamp flickering
    add(_Trickle(fx + 700, fy + 420, t_trick - 0.1))
    add(Txt("THE FIRST MONTHS: A TRICKLE", fx + 700, fy + 600, 92, t_trick + 0.1, rgb=MUTE, track=0.05))
    frame(L(16) + 0.45, fx, fy, zoom=Z, strength=0.3, light=(hx, hy))
    frame(t_conn + 0.3, fx + 4, fy, zoom=Z * 1.01, rot=-0.03, strength=0.28, light=(fx - 600, fy - 200))
    frame(t_bank + 0.4, fx + 8, fy + 2, zoom=Z * 1.018, rot=0.02, strength=0.28, light=(fx + 700, fy - 200))
    frame(E(17) - 0.15, fx + 14, fy + 4, zoom=Z * 1.025, rot=0.06, strength=0.34, light=(fx + 700, fy + 420))
    # the arrow out right along the trunk line (into the turn: U1, then J2)
    sy = ctx.seam_y(1)
    add(Arrow((fx + 1430, fy + 770), (fx + 1860, fy + 770), t_trick + 0.15, dur=0.4, width=16, head=60, rgb=LAMP))


class _Trickle(I.Item):
    """one lamp cap, flickering faintly (the first months of UPI: barely a trickle)"""
    z = 30

    def __init__(self, x, y, t_in):
        super().__init__(t_in, None, None, False)
        self.x, self.y = x, y

    def bounds(self, res):
        return I.skia.Rect.MakeXYWH(self.x - 300, self.y - 300, 600, 600)

    def draw(self, c, res, t):
        a = I.ramp(t, self.t_in, 0.3)
        if a <= 0:
            return
        import math
        v = 0.25 + 0.25 * max(0.0, math.sin(t * 7.3) * math.sin(t * 2.1 + 1.0))
        draw_lamp(c, self.x, self.y, 52, v * a, a, True)
