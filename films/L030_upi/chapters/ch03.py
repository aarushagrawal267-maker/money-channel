"""Chapter 3  III · THE SHOCK AND THE SPARK  (lines 36-48: 8 Nov 2016, the jump, the zero-fee rule).  Row 3 (y = 5,400),
travelled LEFT -> RIGHT: positions 3A..3F at x = 0, 5,400 ... 27,000 (3A sits 5,400 px right of the J3 sign).
NO POLITICS: demonetisation is a dated fact with the RBI's figure; no politician, party or verdict.

Positions (ctx.st(3, k), k = 0..5 in visiting order):
    A k=0  lines 36-37  THE SHOCK: 1D's ivory "cash" lamps return as a 10 x 10 block (ONE LAMP = 1% OF ALL NOTES, BY VALUE);
                        on "eighty-six" a breaker on the fuse panel trips (ON -> OFF) and 86 lamps go dark at once; ≈ 86%
                        lands (OF ALL NOTES, BY VALUE · NO LONGER LEGAL TENDER, RBI ANNUAL REPORT 2016-17); the board's glow
                        takes a visible step up just after; DEMONETISATION as a plain label on its word
    B k=1  line 38      1B's field returns, the same scale (ONE LAMP = 1 LAKH, pitch 17): 15.9 lamps light in its corner on
                        "fifteen" (15.9 LAKH CARD MACHINES · NOV 2016), ringed; the whole field = 88.6 crore QR codes (Sep
                        2026) on a plate; P02 (a card at a terminal, CC0); a mild push (not 1B's deep push-in)
    C k=2  lines 39-40  the IMF's own words on two typed cards (RECREATIONS): the note's sentence on the shock, highlighted
                        line by line from "shock"; the note's title, "The Value of Interoperability" highlighted on "worked";
                        the research's summary in plain type (SAMPLED USERS INCREASINGLY CHOSE INTEROPERABLE UPI) on "chose"
    D k=3  lines 41-43  THE JUMP (ONE LAMP = 1 LAKH PAYMENTS A MONTH, REPORTED, APPROXIMATE): three lamp columns of one scale,
                        ≈ 3 LAKH (NOV 2016) on "three", ≈ 20 LAKH (DEC) on "twenty", ≈ 42 LAKH (JAN 2017) on "forty-two";
                        BHIM APP · LAUNCHED DEC 2016 (plain strip, no logo) on "Bheem"; the board's glow rising with each
    E k=4  line 44      THE SPARK: three strips light on their words (callbacks): CHEAP DATA · −90% (2F's lamps), A PHONE ·
                        TWO FACTORS (2C's phone), ONE ADDRESS · ANY APP, ANY BANK (2A's card)
    F k=5  lines 45-48  THE RULE: the fee a shop pays (MDR): BEFORE 2020 plates UPI ≤ ?% / DEBIT CARDS ≤ ?% and FROM 1 JAN
                        2020 plates UPI · ? / RUPAY DEBIT · ?; ZERO lands on "zero" (the law, PIB); the old caps land
                        on "point three" / "point nine" (UPI's struck through; other debit cards keep their cap: NPCI 2026);
                        PAYER ₹0 and SHOP ₹0 with green ticks on "pay" / "accept"; a green ? and IV · THE CURVE on "grow";
                        the green arrow out RIGHT along the trunk line, into the turn (U3, J4)
Every number comes from ctx.F (facts.py, stage-2 block). Facts land on their word (no roll); lamp sweeps are pictures.
"""
import kit
from kit import Txt
from engine import Print

from items import (CORD, GHOST, INK, IVORY, LAMP, MUTE, PRINT, Arrow, Bezel, Breaker, Check, DirCard, Glint, LampField,
                   LitTxt, Loop, PhoneOutline, Ping, Plate, QuoteCard, Rule, Strip)
import items as I

CASH = (214, 206, 186)                 # neutral ivory lamps (cash, not an accent)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note = ctx.add, ctx.frame, ctx.head, ctx.note

    def Land(*a, **k):
        return add(ctx.Land(*a, **k))
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731

    def photo(key, x, y, w, aspect, t_in):
        h = w / aspect
        add(Bezel(x, y, w, h, t_in, pad=44))
        add(Print(key, x, y, w, t_in=t_in, border=0.0, pin=False, sfx=False))
        add(Glint(x, y, w, h, t_in))
        return h

    def tag(text, x, y, t, size=86):
        """a green tag (TOP-LEFT at x, y), dark type"""
        tg = kit.Tag(text, 0, 0, size, t, rgb=LAMP, text_rgb=PRINT)
        tg.x = x + tg.width(res) / 2
        tg.y = y
        return add(tg)

    # ================================================================ A  the shock: lines 36-37
    ax, ay = ctx.st(3, 0)
    t_lay = L(36) - 0.8
    t_86 = W(36, "eighty-six") + 0.15
    t_legal = W(36, "legal")
    t_dem = W(37, "demonetisation")
    head("THE SHOCK  ·  ALL NOTES, BY VALUE", ax - 1730, ay - 650, t_lay, size=100, align="left")
    add(Breaker(ax - 1470, ay - 40, 760, t_lay, t_86))
    add(LampField(ax - 1000, ay - 470, 10, 10, 100.0, t_lay, r=34, order="up", rgb=CASH,
                  lit=lambda t: 100.0 if t < t_86 else 100.0 - F.SBN_LAMPS))
    note("ONE LAMP = 1% OF ALL NOTES, BY VALUE", ax - 1060, ay + 570, t_lay, align="left")
    add(Txt(F.DEMON_S, ax + 200, ay - 430, 180, t_lay, rgb=INK, align="left", track=0.03))
    Land(ax + 200, ay - 110, 320, F.SBN_SHARE * 100, t_86, fmt=lambda v: F.SBN_S, align="left", rgb=LAMP,
         spin_from=t_lay)
    add(LitTxt("OF ALL NOTES, BY VALUE", ax + 200, ay + 20, 110, t_lay, t_86, align="left", track=0.05))
    add(LitTxt("NO LONGER LEGAL TENDER", ax + 200, ay + 140, 110, t_lay, t_legal, align="left", track=0.05))
    note(F.SRC_RBI_AR17, ax + 200, ay + 260, t_lay, align="left")
    add(LitTxt("DEMONETISATION", ax + 200, ay + 460, 150, t_lay, t_dem, align="left", track=0.06, rgb=INK))
    ctx.glow_keys += [(t_86 + 0.3, 0.02), (t_86 + 0.9, 0.05)]       # the exchange gets busier just after the shock
    frame(L(36) + 0.5, ax, ay, zoom=Z, strength=0.3, light=(ax - 700, ay - 50))
    frame(t_86 + 0.35, ax + 4, ay, zoom=Z * 1.01, rot=-0.03, strength=0.28, light=(ax - 300, ay - 100))
    frame(t_legal + 0.2, ax + 8, ay + 2, zoom=Z * 1.016, rot=0.0, strength=0.28, light=(ax + 500, ay - 50))
    frame(t_dem + 0.2, ax + 11, ay + 4, zoom=Z * 1.022, rot=0.03, strength=0.28, light=(ax + 400, ay + 300))
    frame(E(37) - 0.15, ax + 14, ay + 5, zoom=Z * 1.025, rot=0.05, strength=0.28, light=(ax + 300, ay + 300))

    # ================================================================ B  card machines that month, on 1B's scale: line 38
    bx, by = ctx.st(3, 1)
    t_lay = L(38) - 0.7
    t_15 = W(38, "fifteen")
    p = 17.0
    gx, gy = bx - 150, by - 590                                   # the field's top-left lamp (as in 1B)
    cols, rows = F.QR_GRID
    add(LampField(gx, gy, cols, rows, p, t_lay, r=6.2, order="rows", glow=False,
                  lit=lambda t: F.POS_NOV16_LAMPS if t >= t_15 else 0.0))
    add(Loop(gx - 28, gy - 28, gx + 15 * p + 28, gy + 28, t_15 + 0.05, radii=(26, 26, 26, 26), width=9, dur=0.35))
    add(Arrow((gx - 260, gy + 40), (gx - 50, gy + 6), t_15 + 0.1, dur=0.3, width=10, head=40, rgb=LAMP))
    head(F.UNIT_QR + "  ·  THE SAME SCALE", bx - 1730, by - 650, t_lay, size=100, align="left", rgb=LAMP)
    Land(bx - 1730, by - 450, 210, F.POS_NOV16_LAMPS, t_15 - 0.05, fmt=lambda v: F.POS_NOV16_S, align="left",
         spin_from=t_lay)
    add(LitTxt("CARD MACHINES · NOV 2016", bx - 1730, by - 350, 96, t_lay, t_15, align="left", track=0.05))
    note("RBI BULLETIN · 10 JAN 2017", bx - 1730, by - 262, t_lay, align="left")
    ph = photo("P02", bx - 1330, by + 120, 700, 1024 / 683, t_lay)
    for k_, s_ in enumerate(("A CARD AT A TERMINAL", "PHOTO: RAWPIXEL.COM", "CC0")):
        note(s_, bx - 930, by + 210 + 88 * k_, t_lay, align="left")
    fcx, fcy = gx + (cols - 1) * p / 2, gy + (rows - 1) * p * 0.55
    add(Plate(fcx, fcy, 1560, 190, t_lay, None, "THE WHOLE FIELD: " + F.QR_S + " QR CODES · SEP 2026", size=96,
              align="center", sfx=False))
    frame(L(38) + 0.45, bx, by, zoom=Z, strength=0.3, light=(bx - 600, by - 300))
    frame(t_15 + 0.3, bx - 40, by - 20, zoom=Z * 1.03, rot=-0.03, strength=0.32, light=(gx + 100, gy + 60))
    frame(E(38) - 0.15, bx - 46, by - 22, zoom=Z * 1.04, rot=-0.01, strength=0.32, light=(gx + 100, gy + 60))

    # ================================================================ C  the IMF's words: lines 39-40
    cx, cy = ctx.st(3, 2)
    t_lay = L(39) - 0.7
    t_shock = W(39, "shock")
    t_chose, t_worked = W(40, "chose"), W(40, "worked")
    head("IN THE IMF'S OWN WORDS", cx - 1730, cy - 650, t_lay, size=100, align="left")
    q1 = ['"The November 2016', "demonetization shock", "sharply increased demand", 'for non-cash payment forms"']
    assert " ".join(q1).strip('"') == F.IMF_SHOCK_Q
    add(QuoteCard(cx - 760, cy - 30, 1960, 1000, t_lay, q1, size=100, header="IMF FINTECH NOTE 2025/004",
                  footer=F.RECREATION + " · 25 JUN 2025", rot=-0.8,
                  hi=[(0, t_shock - 0.25), (1, t_shock + 0.05), (2, t_shock + 0.35), (3, t_shock + 0.65)]))
    q2 = ['"Growing Retail', "Digital Payments:", "The Value of", 'Interoperability"']
    assert " ".join(q2).strip('"') == F.IMF_TITLE
    add(QuoteCard(cx + 960, cy + 15, 1460, 1030, t_lay, q2, size=100, header="THE NOTE'S TITLE",
                  footer=F.RECREATION + " · 25 JUN 2025", rot=1.0, hi=[(2, t_worked), (3, t_worked + 0.3)]))
    add(LitTxt("IMF, IN SUMMARY: " + F.IMF_CHOSE.upper(), cx, cy + 660, 100, t_lay, t_chose, track=0.05))
    frame(L(39) + 0.45, cx, cy, zoom=Z, strength=0.3, light=(cx - 760, cy - 30))
    frame(t_shock + 0.3, cx + 4, cy, zoom=Z * 1.01, rot=-0.03, strength=0.3, light=(cx - 700, cy + 50))
    frame(t_chose + 0.1, cx + 8, cy + 2, zoom=Z * 1.016, rot=0.0, strength=0.28, light=(cx + 500, cy + 300))
    frame(t_worked + 0.2, cx + 11, cy + 4, zoom=Z * 1.022, rot=0.03, strength=0.28, light=(cx + 950, cy + 150))
    frame(E(40) - 0.15, cx + 14, cy + 5, zoom=Z * 1.025, rot=0.05, strength=0.28, light=(cx + 900, cy + 150))

    # ================================================================ D  the jump: lines 41-43
    dx, dy = ctx.st(3, 3)
    t_lay = L(41) - 0.7
    t3, t20 = W(41, "three"), W(41, "twenty")
    t_bhim = W(42, "Bheem")
    t42 = W(43, "forty-two")
    pitch = 72.0
    ncol, nrow = F.EARLY_COL
    col_x = [dx - 1590, dx - 990, dx - 390]
    top = dy - 560
    for k, (key, n_k, t_k) in enumerate(zip(F.EARLY_KEYS, F.EARLY_LAMPS, (t3, t20, t42))):
        add(LampField(col_x[k], top, ncol, nrow, pitch, t_lay, r=25, order="up",
                      lit=(lambda t, n=n_k, tk=t_k: n * kit.clamp((t - tk) / (0.2 + 0.012 * n)) if t >= tk else 0.0)))
        xc = col_x[k] + pitch * (ncol - 1) / 2
        Land(xc, dy - 640, 120, n_k, t_k, fmt=(lambda v, s=F.EARLY_S[key]: s), rgb=LAMP, spin_from=t_lay)
        add(LitTxt(F.EARLY_DATES[k], xc, dy + 520, 100, t_lay, t_k, track=0.05))
    note("ONE LAMP = 1 LAKH PAYMENTS A MONTH", col_x[0] - 45, dy + 625, t_lay, align="left")
    note("ONE SCALE · REPORTED, APPROXIMATE", col_x[0] - 45, dy + 715, t_lay, align="left")
    head("THE JUMP  ·  UPI PAYMENTS A MONTH", dx + 100, dy - 650, t_lay, size=100, align="left")
    pl = add(Plate(dx + 925, dy - 410, 1650, 200, t_lay, t3, "REPORTED · APPROXIMATE", size=120, align="center"))
    note("PRESS REPORTS OF JAN-FEB 2017", dx + 100, dy - 215, t_lay, align="left")
    note("CITING NPCI AND RBI DATA · OUTLETS DIFFER", dx + 100, dy - 125, t_lay, align="left")
    add(Strip(dx + 100, dy + 260, 1650, 190, t_lay, t_bhim, F.BHIM_S, size=110, pre="BHIM APP"))
    note(F.SRC_PIB26 + " · PLAIN TYPE, NO LOGO", dx + 100, dy + 435, t_lay, align="left")
    ctx.glow_keys += [(t3, 0.06), (t20 + 0.3, 0.075), (t42 + 0.4, 0.10)]
    frame(L(41) + 0.45, dx, dy, zoom=Z, strength=0.3, light=(dx - 1300, dy))
    frame(t3 + 0.3, dx + 4, dy, zoom=Z * 1.008, rot=-0.03, strength=0.3, light=(dx - 1300, dy + 100))
    frame(t20 + 0.3, dx + 7, dy + 2, zoom=Z * 1.013, rot=-0.01, strength=0.28, light=(dx - 900, dy))
    frame(t_bhim + 0.2, dx + 9, dy + 3, zoom=Z * 1.017, rot=0.01, strength=0.28, light=(dx + 900, dy + 250))
    frame(t42 + 0.25, dx + 11, dy + 4, zoom=Z * 1.021, rot=0.03, strength=0.28, light=(dx - 500, dy - 100))
    frame(E(43) - 0.05, dx + 13, dy + 5, zoom=Z * 1.024, rot=0.05, strength=0.28, light=(dx - 450, dy - 150))

    # ================================================================ E  the spark: line 44
    ex, ey = ctx.st(3, 4)
    t_lay = L(44) - 1.0
    t_data, t_phone, t_addr = W(44, "data"), W(44, "phone"), W(44, "address")
    head("THE SPARK  ·  2016", ex - 1730, ey - 650, t_lay, size=100, align="left")
    ys = [ey - 360, ey - 40, ey + 280]
    texts = ["CHEAP DATA  ·  " + F.DATA_FALL_NEG_S + " (IMF)", "A PHONE  ·  TWO FACTORS", "ONE ADDRESS  ·  ANY APP, ANY BANK"]
    for y_, s_, t_ in zip(ys, texts, (t_data, t_phone, t_addr)):
        add(Strip(ex - 1100, y_, 2800, 230, t_lay, t_, s_, size=130))
    add(LampField(ex - 1690, ys[0], 10, 1, 46, t_lay, r=16, rgb=CASH, lit=lambda t: 10.0 if t < t_data else 1.0))
    add(PhoneOutline(ex - 1480, ys[1], 150, 260, t_lay, lit_t=t_phone))
    add(DirCard(ex - 1480, ys[2], 560, 200, t_lay, None, F.VPA_EXAMPLE, t_lay - 2.0, t_lay - 1.9, green_from=len(F.VPA_NAME),
                green_t=t_addr, size=86, rows=0, holder=False, lift=0))
    note("FROM CHAPTER II  ·  " + F.SRC_IMF23, ex - 1100, ey + 560, t_lay, align="left")
    frame(L(44) + 0.25, ex, ey, zoom=Z, strength=0.3, light=(ex - 300, ey - 360))
    frame(t_phone + 0.2, ex + 4, ey + 2, zoom=Z * 1.01, rot=-0.02, strength=0.28, light=(ex - 300, ey - 40))
    frame(t_addr + 0.3, ex + 8, ey + 3, zoom=Z * 1.016, rot=0.02, strength=0.28, light=(ex - 300, ey + 200))
    frame(E(44) - 0.15, ex + 10, ey + 4, zoom=Z * 1.02, rot=0.04, strength=0.28, light=(ex - 200, ey + 100))

    # ================================================================ F  the rule: zero fee for shops: lines 45-48
    fx, fy = ctx.st(3, 5)
    t_lay = L(45) - 0.7
    t_jan, t_law, t_zero = W(46, "January"), W(46, "law"), W(46, "zero")
    t_mdr, t_03, t_09 = W(47, "M-D-R"), W(47, "three"), W(47, "nine")
    t_pay, t_acc, t_grow = W(48, "pay"), W(48, "accept"), W(48, "grow")
    add(LitTxt("THE RULE  ·  THE FEE A SHOP PAYS (MDR)", fx - 1730, fy - 650, 100, t_lay, W(45, "rule"), dim_rgb=MUTE,
               align="left", track=0.07))
    add(LitTxt("BEFORE 2020", fx - 1730, fy - 460, 110, t_lay, t_mdr, align="left", track=0.05))
    add(LitTxt(F.ZERO_FROM_S, fx + 80, fy - 460, 110, t_lay, t_jan, rgb=LAMP, align="left", track=0.05))
    add(Plate(fx - 1000, fy - 290, 1460, 200, t_lay, t_03, F.OLD_UPI_PLATE, size=120, pre="UPI  ≤ ?%"))
    add(Plate(fx - 1000, fy - 50, 1460, 200, t_lay, t_09, F.OLD_DEBIT_PLATE, size=120, pre="DEBIT CARDS  ≤ ?%"))
    add(Rule((fx - 1690, fy - 290), (fx - 330, fy - 290), t_03 + 0.5, dur=0.35, width=14, rgb=PRINT))
    add(Plate(fx + 800, fy - 290, 1440, 200, t_lay, t_zero, "UPI  ·  ZERO", size=120, style="green", pre="UPI  ·  ?"))
    add(Plate(fx + 800, fy - 50, 1440, 200, t_lay, t_zero + 0.12, "RUPAY DEBIT  ·  ZERO", size=120, style="green",
              pre="RUPAY DEBIT  ·  ?"))
    for yy in (fy - 290, fy - 50):
        add(Arrow((fx - 240, yy), (fx + 50, yy), t_zero - 0.25, dur=0.3, width=12, head=46, rgb=LAMP))
    add(LitTxt("BY LAW: " + F.LAW_S, fx - 1730, fy + 175, 90, t_lay, t_law, align="left", track=0.05))
    note(F.SRC_PIB25, fx - 1730, fy + 270, t_lay, align="left")
    note("OTHER DEBIT CARDS: STILL UP TO " + F.DEBIT_MDR_S + " · NPCI, 2026", fx + 80, fy + 270, t_lay, align="left")
    # free to pay, free to accept
    add(Txt("PAYER", fx - 1730, fy + 520, 110, t_lay, rgb=INK, align="left", track=0.05))
    add(LitTxt(F.FREE_S, fx - 1390, fy + 560, 220, t_lay, t_pay, rgb=LAMP, align="left", track=0.02))
    add(Check(fx - 1060, fy + 480, 150, t_pay + 0.05))
    add(Txt("SHOP", fx - 800, fy + 520, 110, t_lay, rgb=INK, align="left", track=0.05))
    add(LitTxt(F.FREE_S, fx - 510, fy + 560, 220, t_lay, t_acc, rgb=LAMP, align="left", track=0.02))
    add(Check(fx - 180, fy + 480, 150, t_acc + 0.05))
    note("PAYER: PAYMENTS COUNCIL OF INDIA · 7 AUG 2026", fx - 1730, fy + 690, t_lay, align="left")
    add(LitTxt("?", fx + 1240, fy + 640, 420, t_lay, t_grow, rgb=LAMP, dim_rgb=GHOST, track=0.0))
    add(Ping(fx + 1240, fy + 500, t_grow + 0.03, r=190))
    tag("IV · THE CURVE", fx + 300, fy + 420, W(48, "fast"), size=90)
    add(Arrow((fx + 1430, fy + 770), (fx + 1860, fy + 770), t_grow + 0.08, dur=0.35, width=16, head=60, rgb=LAMP))
    frame(L(45) + 0.45, fx, fy, zoom=Z, strength=0.3, light=(fx - 300, fy - 250))
    frame(t_zero + 0.3, fx + 4, fy, zoom=Z * 1.008, rot=-0.03, strength=0.3, light=(fx + 750, fy - 170))
    frame(t_03 + 0.4, fx + 7, fy + 2, zoom=Z * 1.012, rot=-0.01, strength=0.28, light=(fx - 900, fy - 200))
    frame(t_09 + 0.45, fx + 9, fy + 3, zoom=Z * 1.016, rot=0.01, strength=0.28, light=(fx - 600, fy - 100))
    frame(t_pay + 0.1, fx + 11, fy + 4, zoom=Z * 1.019, rot=0.03, strength=0.28, light=(fx - 900, fy + 450))
    frame(t_grow + 0.05, fx + 13, fy + 5, zoom=Z * 1.022, rot=0.04, strength=0.3, light=(fx + 700, fy + 450))
    frame(E(48) - 0.15, fx + 14, fy + 6, zoom=Z * 1.024, rot=0.05, strength=0.3, light=(fx + 900, fy + 450))
