"""Chapter 3  III · GONE OR KEPT  (lines 36-53).  Row 3 (y = 5,400), travelled LEFT -> RIGHT: stations 3A..3F at
x = 0, 5,400 ... 27,000 (A next to J3; the arrow out points RIGHT to U3).

GREY = money gone for good (interest, tax, insurance, repairs, the lost return); TERRACOTTA = the buyer's money kept
(principal = equity; the home's growth); INDIGO = the renter. ONE BUTTON = $1,000 (a missing button = gone).

Stations (ctx.st(3, k), k = 0..5 in visiting order):
    A k=0  lines 36-39  ONE PAYMENT, SPLIT: payment 1 of 360 ($2,309.35) as one big terracotta patch; a seam is sewn on
                        "split"; the left 88.7 % turns grey on "interest" (INTEREST $2,047.62 · TO THE BANK · GONE), the
                        principal sliver is picked out on "principal" ($261.73 · KEPT); right: YEAR ONE · 12 PAYMENTS as
                        12 stacked strips that sew in on "year one", $27,712 PAID on "twenty-seven"; their interest parts
                        turn grey on "twenty-four" ($24,465); the principal slivers light on "three thousand" ($3,248,
                        ≈ 12%)
    B k=1  lines 40-41  THIRTY YEARS: 30 tall year-patches, each split grey (interest) over terracotta (principal) by that
                        year's sums; they fill year by year from "slowly" (the split moving); on "twenty-one" year 21 is
                        framed in marigold, YEAR 21 lands and the half line is re-sewn in marigold; on "savings" a glint
                        runs over every terracotta part and 3.2 terracotta buttons (year one's $3,248) are sewn under the
                        buyer's house; EQUITY · KEPT on "belongs"
    C k=2  lines 42-43  YEAR ONE IN BUTTONS: KEPT (3.2 terracotta, principal) dims on "fair" (NOT COUNTED); four rows of
                        chalk rings fill with horn buttons on "gone", then go MISSING row by row on "Interest" ($24,465),
                        "tax" ($3,797), "insurance" ($2,564), "repairs" ($4,219); $35,045 A YEAR lands, UNRECOVERABLE on
                        "unrecoverable"
    D k=3  lines 44-45  THE HIDDEN COST: P08 (PHOTO: U.S. $100 BILLS (ILLUSTRATIVE)); day one's 97 buttons as 1F left them
                        (84.4 terracotta + 12.7 missing, a callback); $97,037 lands on "ninety-seven"; × 6% A YEAR ·
                        ASSUMPTION on "six" (5.8 chalk rings appear); = $5,822 on "five thousand", the 5.8 buttons flash
                        marigold and go missing: LOST RETURN · YEAR ONE
    E k=4  lines 46-49  GONE EACH MONTH on one scale: the buyer's five grey pieces (INTEREST $2,039, $316, $214, $352,
                        $485) sew on from "about", $3,406 A MONTH on "three thousand", GONE FOR GOOD on "gone"; the
                        renter's indigo strip on "rent is", $2,243 on "two thousand"; a third row: THE HOME'S VALUE (house
                        lit on "grow"), +3% A YEAR · ASSUMPTION on "three percent", $12,657 on "twelve", and a terracotta
                        piece ≈ $1,055 A MONTH under the gone bar's end
    F k=5  lines 50-53  HOME PRICES, ONE YEAR: ASSUMED +3% vs ACTUAL +0.4% (NAR, OCT 2025 – OCT 2026) on one scale, +0.4%
                        on "zero"; $3,406 − $1,055 on "Take", = $2,351 on "two thousand" (OWNING · NET OF GROWTH strip);
                        RENTING $2,243 on "two thousand"; a marigold loop and CLOSE on "Close" ($108 A MONTH APART); right:
                        two doors, IN / OUT, pale; WHY ≈ 20 YEARS? on "twenty", ? on both on "fees", IN opens on "get in",
                        OUT on "get out"; the arrow out RIGHT
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or are static. Nothing here may be added after
E(53) + 0.4; scene.py adds the turn (U3, J4).
"""
import kit
from kit import Txt
from engine import Item, Print

from items import (ACCENT, ACCENT_DEEP, ACCENT_HI, GHOST, GONE, INDIGO, INK, MUTE, TERRA, TERRA_HI, Arrow, ButtonGrid, Door, Glint,
                   House, LitTxt, Loop, MonthGrid, Patch, Piece, Ping, Ring, Rule, SplitColumns, draw_button)

GREYS = [GONE, (124, 118, 110), (172, 166, 158), (138, 132, 124), (110, 104, 98)]   # interest, tax, ins, repairs, lost


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note, Land = ctx.add, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731
    CREAM = (242, 234, 216)

    # ================================================================ A  one payment, split; year one: lines 36-39
    ax, ay = ctx.st(3, 0)
    t_lay = L(36) - 0.6                                  # 3A is 5,400 px from J3: not in the J hold
    t_split, t_int, t_prin = W(36, "split"), W(36, "interest"), W(36, "principal")
    t_y1, t_27, t_24, t_32 = W(37, "year one"), W(37, "twenty-seven"), W(38, "twenty-four"), W(39, "three thousand")
    head("PAYMENT 1 OF 360  ·  " + F.PMT_C, ax - 1740, ay - 620, t_lay, align="left")
    px0, px1, py0, py1 = ax - 1740, ax - 380, ay - 470, ay + 250
    xs = px0 + (px1 - px0) * F.INT_M1_FRAC
    add(Piece(px0, py0, px1, py1, t_lay, rgb=TERRA, dur=0.01, sfx=False))
    add(Rule((xs, py0 - 30), (xs, py1 + 30), t_split - 0.05, dur=0.35, width=12, rgb=INK, dash=(34, 20), sfx=True))
    add(Piece(px0, py0, xs, py1, t_int - 0.05, rgb=GONE, dur=0.45))
    add(Txt("INTEREST", px0 + 90, ay - 270, 150, t_int + 0.05, rgb=INK, align="left", track=0.05))
    add(Txt(F.INT_M1_C, px0 + 90, ay - 50, 200, t_int + 0.15, rgb=INK, align="left", track=0.03))
    add(Txt("TO THE BANK  ·  GONE", px0 + 90, ay + 80, 100, t_int + 0.25, rgb=INK, align="left", track=0.06))
    add(Piece(xs, py0, px1, py1, t_prin - 0.05, rgb=TERRA_HI, dur=0.3, outline_t=t_prin))
    add(Glint(xs, py0, px1, py1, t_prin + 0.1, dur=0.6, n=2, every=0.8))
    lx = px1 + 60
    add(Txt("PRINCIPAL", lx, ay - 270, 120, t_prin + 0.05, rgb=TERRA, align="left", track=0.05))
    add(Txt(F.PRIN_M1_C, lx, ay - 80, 170, t_prin + 0.15, rgb=TERRA, align="left", track=0.03))
    add(Txt("KEPT", lx, ay + 50, 120, t_prin + 0.25, rgb=TERRA, align="left", track=0.1))
    add(Txt("INTEREST = " + F.RATE_S + " ÷ 12 × WHAT IS STILL OWED", px0, ay + 360, 84, t_lay, rgb=MUTE, align="left",
            track=0.05))
    # right: year one, 12 payments as 12 stacked strips, each split the same way
    rx0, rw = ax + 380, 700
    head("YEAR ONE  ·  12 PAYMENTS", rx0, ay - 620, t_lay, align="left")
    g = add(MonthGrid(rx0, ay - 500, 12, 1, rw, 46, 16, t_lay, TERRA, t_y1, fill_dur=0.6, splits=F.SPLIT_M12,
                      split_a=(GONE, t_24 - 0.05, 0.03), split_b=(TERRA_HI, t_32 - 0.05, 0.03), outline_b=False))
    add(Glint(rx0 + rw * 0.87, ay - 500, rx0 + rw, ay - 500 + g.height(), t_32 + 0.4, dur=0.7, n=1))
    cx_ = rx0 + rw + 90
    add(LitTxt("PAID", cx_, ay - 440, 92, t_lay, t_27, rgb=INK, align="left", track=0.06))
    add(Land(cx_, ay - 300, 160, F.paid_y1, t_27 - 0.02, fmt=lambda v: F.PAID_Y1_S, align="left", spin_from=t_lay))
    add(LitTxt("INTEREST  ·  " + F.INT_SHARE_S, cx_, ay - 180, 92, t_lay, t_24 + 0.1, rgb=INK, align="left", track=0.05))
    add(Land(cx_, ay - 40, 160, F.int_y1, t_24 - 0.02, fmt=lambda v: F.INT_Y1_S, align="left", rgb=(96, 92, 86),
             spin_from=t_lay))
    add(LitTxt("PRINCIPAL  ·  " + F.PRIN_SHARE_S, cx_, ay + 80, 92, t_lay, t_32 + 0.1, rgb=TERRA, align="left", track=0.05))
    add(Land(cx_, ay + 220, 160, F.prin_y1, t_32 - 0.02, fmt=lambda v: F.PRIN_Y1_S, align="left", rgb=TERRA,
             spin_from=t_lay))
    add(LitTxt("GREY = INTEREST  ·  TERRACOTTA = PRINCIPAL", rx0, ay + 330, 84, t_lay, t_24 + 0.3, rgb=MUTE, align="left",
               track=0.05))
    note("THE SAME LOAN: " + F.LOAN_S + " AT " + F.RATE_S + ", 30-YEAR FIXED  ·  " + F.PMT_S + " A MONTH  ·  YEAR-ONE "
         "FIGURES EACH ROUNDED", ax, ay + 700, t_lay, max_w=3480)
    frame(L(36) + 0.5, ax + 10, ay, SW, SH, rot=0.1, strength=0.28, light=(ax - 1000, ay - 100), radius=2700)
    frame(t_prin + 0.3, ax + 15, ay + 5, SW, SH, zoom=Z * 1.01, rot=0.05, strength=0.28, light=(ax - 600, ay - 100),
          radius=2600)
    frame(L(37) + 0.3, ax + 20, ay + 5, SW, SH, zoom=Z * 1.018, rot=-0.03, strength=0.28, light=(ax + 900, ay - 200),
          radius=2600)
    frame(L(38) + 0.3, ax + 25, ay + 8, SW, SH, zoom=Z * 1.026, rot=-0.08, strength=0.28, light=(ax + 900, ay - 100),
          radius=2600)
    frame(L(39) + 0.3, ax + 30, ay + 10, SW, SH, zoom=Z * 1.034, rot=-0.12, strength=0.28, light=(ax + 1100, ay + 100),
          radius=2600)
    frame(E(39) - 0.1, ax + 35, ay + 10, SW, SH, zoom=Z * 1.04, rot=-0.16, strength=0.28, light=(ax + 900, ay + 100),
          radius=2800)

    # ================================================================ B  thirty years, the split moving: lines 40-41
    bx, by = ctx.st(3, 1)
    t_lay = L(40) - 0.5
    t_slow, t_21 = W(40, "slowly"), W(40, "twenty-one")
    t_sav, t_bel = W(41, "savings"), W(41, "belongs")
    head("30 YEARS  ·  ONE PATCH = A YEAR OF PAYMENTS", bx - 1740, by - 620, t_lay, align="left")
    cy0, cy1, pitch, cw = by - 500, by + 290, 80, 64
    sc = add(SplitColumns(bx - 1740, cy0, cy1, F.YEAR_PRIN_SHARE, pitch, cw, t_lay, t_slow, dur=2.0,
                          mark=(F.CROSS_Y - 1, t_21 - 0.05)))
    xh0, xh1, yh = bx - 1770, bx - 1740 + 29 * pitch + cw + 30, (cy0 + cy1) / 2
    add(Rule((xh0, yh), (xh1, yh), t_lay, dur=0.01, width=8, rgb=GHOST, dash=(26, 18)))
    add(Rule((xh0, yh), (xh1, yh), t_21 + 0.1, dur=0.6, width=12, rgb=ACCENT, dash=(26, 18), z=40))
    add(LitTxt("HALF", xh1 + 30, yh + 30, 84, t_lay, t_21 + 0.3, rgb=ACCENT_DEEP, align="left", track=0.08))
    add(Txt("YEAR 1", bx - 1740, cy1 + 100, 84, t_lay, rgb=MUTE, align="left", track=0.06))
    add(Txt("YEAR 30", bx - 1740 + 29 * pitch + cw, cy1 + 100, 84, t_lay, rgb=MUTE, align="right", track=0.06))
    x21 = sc.col_x(F.CROSS_Y - 1)
    add(Land(x21, cy1 + 130, 120, F.CROSS_Y, t_21 - 0.02, fmt=lambda v: F.CROSS_YEAR_S, rgb=ACCENT_DEEP,
             spin_from=t_lay))
    add(LitTxt("MORE PRINCIPAL THAN INTEREST", x21, cy1 + 225, 84, t_lay, t_21 + 0.2, rgb=INK, track=0.05))
    # every terracotta part glints on "savings" (a wave, year by year)
    for i in range(F.YEARS):
        add(Glint(bx - 1740 + i * pitch, sc.split_y(i), bx - 1740 + i * pitch + cw, cy1, t_sav + 0.025 * i, dur=0.5,
                  alpha=0.8))
    # right: the legend, and the buyer's house with year one's principal sewn under it (3.2 buttons)
    lgx = bx + 820
    for j, (rgb, txt) in enumerate(((GONE, "INTEREST  ·  GONE"), (TERRA, "PRINCIPAL  ·  KEPT"))):
        yy = by - 520 + j * 120
        add(Piece(lgx, yy, lgx + 80, yy + 60, t_lay, rgb=rgb, dur=0.01, sfx=False, stitch=False))
        add(LitTxt(txt, lgx + 120, yy + 52, 92, t_lay, t_sav if j else t_lay, rgb=INK if j == 0 else TERRA,
                   dim_rgb=INK if j == 0 else (190, 140, 118), align="left", track=0.06))
    hx_, hb_ = bx + 1290, by + 250
    add(House(hx_, hb_, 560, t_lay, rgb=TERRA, lit_t=t_bel - 0.05, key=True, key_t=t_bel + 0.05, sfx=True))
    d_, g_ = 80, 18
    add(ButtonGrid(hx_ - (4 * d_ + 3 * g_) / 2, hb_ + 50, 4, d_, t_lay, F.PRIN_BTN, gap=g_,
                   fills=[(t_lay, 0, F.PRIN_BTN, "ghost", 0.0), (t_sav, 0, F.PRIN_BTN, "buyer", 0.5)]))
    add(LitTxt("EQUITY  ·  KEPT", hx_, hb_ + 260, 120, t_lay, t_bel, rgb=TERRA, track=0.08))
    add(LitTxt("YEAR ONE: " + F.PRIN_Y1_S + " = " + F.PRIN_BTN_S + " BUTTONS", hx_, hb_ + 360, 84, t_lay, t_sav + 0.3, rgb=INK, track=0.05))
    note("EACH PATCH: ONE YEAR'S 12 PAYMENTS, SPLIT BY THEIR SUMS", bx - 1740, by + 740, t_lay, align="left",
         max_w=2400)
    frame(L(40) + 0.45, bx + 10, by, SW, SH, rot=0.1, strength=0.28, light=(bx - 900, by - 100), radius=2900)
    frame(t_slow + 0.9, bx + 15, by + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(bx - 500, by - 100),
          radius=2800)
    frame(t_21 + 0.2, bx + 20, by + 5, SW, SH, zoom=Z * 1.02, rot=-0.05, strength=0.28, light=(bx - 200, by + 100),
          radius=2700)
    frame(L(41) + 0.3, bx + 28, by + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.28, light=(bx + 300, by + 200),
          radius=2900)
    frame(E(41) - 0.1, bx + 35, by + 10, SW, SH, zoom=Z * 1.04, rot=-0.16, strength=0.28, light=(bx + 900, by + 300),
          radius=2800)

    # ================================================================ C  year one in buttons: kept vs gone: lines 42-43
    cx, cy = ctx.st(3, 2)
    t_lay = L(42) - 0.5
    t_fair, t_gone = W(42, "fair"), W(42, "gone")
    t_words = [W(43, "Interest"), W(43, "tax"), W(43, "insurance"), W(43, "repairs")]
    t_unrec = W(43, "unrecoverable")
    head("YEAR ONE  ·  ONE BUTTON = $1,000", cx - 1740, cy - 620, t_lay, align="left")
    d_, g_ = 86, 18
    bx0, lab_r = cx - 880, cx - 940
    # KEPT: principal (3.2 terracotta), dimmed on "fair"
    ky = cy - 530
    add(Txt("PRINCIPAL", cx - 1740, ky + 78, 100, t_lay, rgb=TERRA, align="left", track=0.05))
    add(Txt(F.PRIN_Y1_S, lab_r, ky + 78, 100, t_lay, rgb=TERRA, align="right", track=0.03))
    add(ButtonGrid(bx0, ky, 30, d_, t_lay, F.PRIN_BTN, gap=g_, sfx=False,
                   fills=[(t_lay, 0, F.PRIN_BTN, "buyer", 0.0), (t_fair, 0, F.PRIN_BTN, "dim", 0.3)]))
    add(LitTxt("KEPT  ·  NOT COUNTED", bx0 + 4 * (d_ + g_) + 60, ky + 76, 96, t_lay, t_fair + 0.1, rgb=TERRA,
               dim_rgb=(196, 150, 124), align="left", track=0.06))
    add(Rule((cx - 1740, cy - 400), (cx + 1740, cy - 400), t_lay, dur=0.01, width=8, rgb=GHOST, dash=(26, 18)))
    # GONE: four rows of buttons (horn on "gone", then missing on each word)
    add(LitTxt("GONE", cx - 1740, cy - 300, 110, t_lay, t_gone, rgb=INK, align="left", track=0.12))
    rows_y = [cy - 250, cy - 70, cy + 110, cy + 290]
    names = ["INTEREST", "PROPERTY TAX", "INSURANCE", "REPAIRS"]
    for j, ((nm, v), vs) in enumerate(zip(F.GONE_Y1, F.GONE_Y1_S)):
        ry_ = rows_y[j]
        nb = v / F.BUTTON
        add(LitTxt(names[j], cx - 1740, ry_ + 76, 96, t_lay, t_words[j], rgb=INK, align="left", track=0.05))
        add(LitTxt(vs, lab_r, ry_ + 76, 96, t_lay, t_words[j], rgb=INK, align="right", track=0.03))
        add(ButtonGrid(bx0, ry_, 30, d_, t_lay, nb, gap=g_, sfx=(j == 0),
                       fills=[(t_lay, 0, nb, "ghost", 0.0), (t_gone - 0.05, 0, nb, "horn", 0.5),
                              (t_words[j] - 0.05, 0, nb, "gone", 0.25 + 0.02 * nb)]))
    add(Land(cx + 1740, cy + 130, 190, F.GONE_Y1_TOT, t_words[3] + 0.35, fmt=lambda v: "= " + F.GONE_Y1_TOT_S,
             align="right", spin_from=t_lay))
    add(LitTxt("A YEAR", cx + 1740, cy + 230, 96, t_lay, t_words[3] + 0.45, rgb=INK, align="right", track=0.08))
    add(Txt("UNRECOVERABLE", cx + 1740, cy + 400, 170, t_unrec - 0.05, rgb=ACCENT_DEEP, align="right", track=0.05))
    note("YEAR ONE  ·  TAX 0.9% (ATTOM)  ·  INSURANCE (NERDWALLET)  ·  REPAIRS 1% (ASSUMPTION)  ·  A MISSING BUTTON = "
         "$1,000 GONE", cx, cy + 690, t_lay, max_w=3480)
    frame(L(42) + 0.45, cx + 10, cy, SW, SH, rot=0.1, strength=0.28, light=(cx - 900, cy - 400), radius=2800)
    frame(t_gone + 0.3, cx + 15, cy + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(cx - 300, cy),
          radius=2800)
    frame(L(43) + 0.3, cx + 22, cy + 5, SW, SH, zoom=Z * 1.022, rot=-0.05, strength=0.28, light=(cx, cy - 100),
          radius=2800)
    frame(t_unrec + 0.3, cx + 30, cy + 10, SW, SH, zoom=Z * 1.034, rot=-0.12, strength=0.28, light=(cx + 900, cy + 250),
          radius=2800)
    frame(E(43) - 0.1, cx + 35, cy + 10, SW, SH, zoom=Z * 1.04, rot=-0.16, strength=0.28, light=(cx + 700, cy + 200),
          radius=2900)

    # ================================================================ D  the lost return on day one's cash: lines 44-45
    dx, dy = ctx.st(3, 3)
    t_lay = L(44) - 0.5
    t_miss, t_97 = W(44, "miss"), W(44, "ninety-seven")
    t_6, t_58 = W(45, "six"), W(45, "five thousand")
    head("THE HIDDEN COST  ·  YEAR ONE", dx - 1740, dy - 620, t_lay, align="left")
    pw = 900
    ph = pw * 683 / 1024
    px_, py_ = dx - 1740 + 40 + pw / 2, dy - 200
    add(Patch(px_, py_, pw, ph, t_lay, rot=0.9, pad=50))
    add(Print("P08", px_, py_, pw, rot=0.9, t_in=t_lay, border=0.0, pin=False))
    note("PHOTO: U.S. $100 BILLS", dx - 1740, dy + 240, t_lay, align="left")
    note("(ILLUSTRATIVE)", dx - 1740, dy + 335, t_lay, align="left")
    d_, g_ = 72, 16
    gx0, gy0 = dx - 640, dy - 520
    tot = F.CASH_BTN
    add(ButtonGrid(gx0, gy0, 10, d_, t_lay, tot, gap=g_, sfx=False,
                   fills=[(t_lay, 0, F.DOWN_BTN, "buyer", 0.0), (t_lay, F.DOWN_BTN, tot, "gone", 0.0)]))
    add(ButtonGrid(gx0, gy0, 10, d_, t_lay, tot + F.LOST_BTN, gap=g_,
                   fills=[(t_6 - 0.05, tot, tot + F.LOST_BTN, "ghost", 0.3), (t_58 - 0.05, tot, tot + F.LOST_BTN, "lit", 0.4),
                          (t_58 + 0.75, tot, tot + F.LOST_BTN, "lost", 0.3)]))
    add(Ping(gx0 + 5 * (d_ + g_), gy0 + 5 * (d_ + g_), t_97 + 0.05, r=420))
    rx = dx + 470
    add(LitTxt("DAY-ONE CASH", rx, dy - 470, 92, t_lay, t_97, rgb=INK, align="left", track=0.06))
    add(Land(rx, dy - 300, 210, F.cash, t_97 - 0.02, fmt=lambda v: F.CASH_S, align="left", spin_from=t_lay))
    add(LitTxt("× 6% A YEAR", rx, dy - 160, 120, t_lay, t_6, rgb=INK, align="left", track=0.05))
    add(LitTxt("ASSUMPTION", rx + tw("× 6% A YEAR", 120, 0.05) + 40, dy - 160, 92, t_lay, t_6 + 0.1, rgb=ACCENT_DEEP,
               align="left", track=0.1))
    add(Rule((rx, dy - 90), (rx + 1200, dy - 90), t_lay, dur=0.01, width=8, rgb=GHOST))
    add(Land(rx, dy + 130, 240, F.lost_return_y1, t_58 - 0.02, fmt=lambda v: "= " + F.LOST_S, align="left",
             rgb=ACCENT_DEEP, spin_from=t_lay))
    add(LitTxt("LOST RETURN  ·  YEAR ONE", rx, dy + 250, 110, t_lay, t_58 + 0.1, rgb=INK, align="left", track=0.05))
    add(LitTxt(F.LOST_BTN_S + " BUTTONS, NEVER SEWN", rx, dy + 360, 92, t_lay, t_58 + 0.8, rgb=MUTE, align="left", track=0.06))
    note("DAY ONE (CHAPTER I): " + F.DOWN_S + " DOWN + " + F.CLOSE_S + " CLOSING = " + F.CASH_S + "  ·  6% A YEAR: THIS FILM'S "
         "ASSUMPTION FOR INVESTMENTS", dx, dy + 700, t_lay, max_w=3480)
    frame(L(44) + 0.45, dx + 10, dy, SW, SH, rot=0.1, strength=0.28, light=(dx - 300, dy - 100), radius=2900)
    frame(t_97 + 0.25, dx + 15, dy + 5, SW, SH, zoom=Z * 1.014, rot=0.05, strength=0.28, light=(dx, dy - 100),
          radius=2800)
    frame(L(45) + 0.3, dx + 22, dy + 5, SW, SH, zoom=Z * 1.024, rot=-0.05, strength=0.28, light=(dx + 700, dy - 100),
          radius=2700)
    frame(t_58 + 0.3, dx + 30, dy + 10, SW, SH, zoom=Z * 1.034, rot=-0.12, strength=0.28, light=(dx + 600, dy + 100),
          radius=2800)
    frame(E(45) - 0.1, dx + 35, dy + 10, SW, SH, zoom=Z * 1.04, rot=-0.16, strength=0.28, light=(dx + 500, dy + 100),
          radius=2900)

    # ================================================================ E  gone each month vs the rent; the home's growth: 46-49
    ex, ey = ctx.st(3, 4)
    t_lay = L(46) - 0.5
    t_about, t_3406, t_gone = W(46, "about"), W(46, "three thousand"), W(46, "gone")
    t_sew = min(t_about, L(46) + 0.4)                  # the five pieces sew on from the arrival ("up")
    t_rent, t_2243 = W(47, "rent is"), W(47, "two thousand")
    t_house, t_grow, t_3p, t_12 = W(48, "house"), W(48, "grow"), W(49, "three percent"), W(49, "twelve")
    k_ = 0.85                                           # one scale: 0.85 world px = $1
    head("GONE EACH MONTH  ·  YEAR ONE  ·  ONE SCALE", ex, ey - 620, t_lay)
    ex0 = ex - 1430
    r1, r2, r3 = (ey - 400, ey - 260), (ey - 40, ey + 100), (ey + 300, ey + 440)
    add(House(ex - 1615, r1[1], 280, t_lay, rgb=TERRA, key=True))
    add(House(ex - 1615, r2[1], 280, t_lay, rgb=INDIGO, lit_t=t_rent))
    add(House(ex - 1615, r3[1], 280, t_lay, rgb=TERRA, lit_t=t_grow - 0.05, key=True, sfx=True))
    xk = ex0
    for j, ((nm, v), vs) in enumerate(zip(F.GONE_M_PARTS, F.GONE_M_PARTS_S)):
        x1k = xk + v * k_
        add(Piece(xk, r1[0], x1k, r1[1], t_sew + 0.12 * j, rgb=GREYS[j], dur=0.3, ghost_t=t_lay, sfx=(j == 0)))
        txt = "INTEREST  " + vs if j == 0 else vs
        add(Txt(txt, (xk + x1k) / 2, r1[1] - 46, 84, t_sew + 0.12 * j + 0.2, rgb=INK if j in (0, 2) else CREAM,
                track=0.03))
        xk = x1k
    x_gone = xk
    add(Txt("THE BUYER", ex0, r1[0] - 60, 110, t_lay, rgb=TERRA, align="left", track=0.06))
    add(LitTxt("·  GONE FOR GOOD", ex0 + tw("THE BUYER", 110, 0.06) + 30, r1[0] - 60, 96, t_lay, t_gone - 0.05,
               rgb=ACCENT_DEEP, align="left", track=0.06))
    wm = tw("A MONTH", 96, 0.05)
    add(LitTxt("A MONTH", x_gone, r1[0] - 60, 96, t_lay, t_3406 + 0.1, rgb=INK, align="right", track=0.05))
    add(Land(x_gone - wm - 36, r1[0] - 52, 180, F.gone_m, t_3406 - 0.02, fmt=lambda v: F.GONE_M_S, align="right",
             spin_from=t_lay))
    xr = ex0 + F.RENT * k_
    add(Piece(ex0, r2[0], xr, r2[1], t_rent - 0.05, rgb=INDIGO, dur=0.55, ghost_t=t_lay))
    add(Txt("RENT  ·  GONE TOO", ex0 + 60, r2[1] - 46, 84, t_rent + 0.3, rgb=CREAM, align="left", track=0.06))
    add(Txt("THE RENTER", ex0, r2[0] - 60, 110, t_lay, rgb=INDIGO, align="left", track=0.06))
    add(LitTxt("A MONTH", xr, r2[0] - 60, 96, t_lay, t_2243 + 0.1, rgb=INK, align="right", track=0.05))
    add(Land(xr - wm - 36, r2[0] - 52, 180, F.RENT, t_2243 - 0.02, fmt=lambda v: F.RENT_S, align="right", rgb=INDIGO,
             spin_from=t_lay))
    # the third row: the home's value grows (+3% a year, an assumption): ≈ $1,055 a month, under the gone bar's end
    add(LitTxt("THE HOME'S VALUE", ex0, r3[0] - 60, 110, t_lay, t_house, rgb=TERRA, align="left", track=0.06))
    add(LitTxt(F.GROWTH_S + " YEARLY  ·  ASSUMPTION", ex0 + tw("THE HOME'S VALUE", 110, 0.06) + 40, r3[0] - 60, 96, t_lay,
               t_3p, rgb=ACCENT_DEEP, align="left", track=0.06))
    add(Land(ex0, r3[1] - 10, 170, F.apprec_y1, t_12 - 0.02, fmt=lambda v: F.APPREC_S, align="left", rgb=TERRA,
             spin_from=t_lay))
    add(LitTxt("A YEAR  ÷ 12  =", ex0 + tw(F.APPREC_S, 170, 0.03) + 40, r3[1] - 20, 104, t_lay, t_12 + 0.2, rgb=INK,
               align="left", track=0.05))
    xg0 = x_gone - F.apprec_y1 / 12 * k_
    t_g = t_12 + 0.45
    add(Piece(xg0, r3[0], x_gone, r3[1], t_g, rgb=TERRA, dur=0.4, ghost_t=t_lay, outline_t=t_g + 0.4))
    add(Land((xg0 + x_gone) / 2, r3[1] - 40, 110, F.apprec_y1 / 12, t_g + 0.2, fmt=lambda v: "≈ " + F.APPREC_M_S + " A MONTH",
             rgb=CREAM, spin_from=t_g + 0.05))
    add(Rule((x_gone, r1[1] + 10), (x_gone, r3[0] - 10), t_g + 0.3, dur=0.35, width=10, rgb=ACCENT, dash=(26, 18)))
    note("GONE = INTEREST + TAX + INSURANCE + REPAIRS + LOST RETURN, YEAR ONE ÷ 12  ·  RENT: " + F.SRC_Z_S + "  ·  "
         + F.GROWTH_S + " YEARLY: ASSUMED", ex, ey + 700, t_lay, max_w=3480)
    frame(L(46) + 0.45, ex + 10, ey, SW, SH, rot=0.1, strength=0.28, light=(ex, ey - 300), radius=2900)
    frame(t_3406 + 0.3, ex + 14, ey + 4, SW, SH, zoom=Z * 1.01, rot=0.05, strength=0.28, light=(ex + 300, ey - 300),
          radius=2800)
    frame(L(47) + 0.3, ex + 18, ey + 5, SW, SH, zoom=Z * 1.017, rot=0.0, strength=0.28, light=(ex - 300, ey + 0),
          radius=2800)
    frame(L(48) + 0.3, ex + 24, ey + 8, SW, SH, zoom=Z * 1.025, rot=-0.06, strength=0.28, light=(ex - 600, ey + 300),
          radius=2800)
    frame(t_12 + 0.4, ex + 30, ey + 10, SW, SH, zoom=Z * 1.033, rot=-0.11, strength=0.28, light=(ex + 400, ey + 250),
          radius=2800)
    frame(E(49) - 0.1, ex + 35, ey + 10, SW, SH, zoom=Z * 1.04, rot=-0.16, strength=0.28, light=(ex + 600, ey + 100),
          radius=2900)

    # ================================================================ F  prices, net cost, close; two fees: lines 50-53
    fx, fy = ctx.st(3, 5)
    t_lay = L(50) - 0.5
    t_zero, t_take, t_2351 = W(50, "zero"), W(51, "Take"), W(51, "two thousand")
    t_2243b, t_close = W(52, "two thousand"), W(52, "Close")
    t_20, t_fees, t_in, t_out = W(53, "twenty"), W(53, "fees"), W(53, "get in"), W(53, "get out")
    head("HOME PRICES, ONE YEAR", fx - 1740, fy - 620, t_lay, align="left")
    s0, sk = fx - 1740, 1500 / 0.03                      # 0 .. 3 % on one scale
    add(Txt("ASSUMED", s0, fy - 480, 96, t_lay, rgb=TERRA, align="left", track=0.08))
    add(Txt(F.GROWTH_S + " A YEAR", s0 + tw("ASSUMED", 96, 0.08) + 40, fy - 480, 130, t_lay, rgb=TERRA, align="left",
            track=0.04))
    add(Piece(s0, fy - 445, s0 + sk * F.GROWTH, fy - 380, t_lay, rgb=TERRA, dur=0.01, sfx=False, stitch=False))
    lab_b = "ACTUAL  ·  " + F.D_YOY
    add(LitTxt(lab_b, s0, fy - 280, 96, t_lay, t_zero, rgb=INK, align="left", track=0.06))
    add(Land(s0 + tw(lab_b, 96, 0.06) + 40, fy - 280, 130, F.PRICE_YOY * 100, t_zero - 0.02, fmt=lambda v: F.PRICE_YOY_S,
             align="left", rgb=ACCENT_DEEP, spin_from=t_lay))
    add(Piece(s0, fy - 245, s0 + sk * F.PRICE_YOY, fy - 180, t_zero - 0.05, rgb=ACCENT, dur=0.3, ghost_t=t_lay,
              stitch=False))
    add(LitTxt("NAR  ·  MEDIAN PRICE, ALL HOME TYPES", s0 + sk * F.PRICE_YOY + 60, fy - 185, 84, t_lay, t_zero + 0.2,
               rgb=MUTE, align="left", track=0.05))
    # the net monthly cost against the rent
    eq_y = fy + 30
    t1_ = LitTxt(F.GONE_M_S, s0, eq_y, 150, t_lay, t_take,
                 rgb=(96, 92, 86), align="left", track=0.03)
    add(t1_)
    x_ = s0 + tw(t1_.text, 150, 0.03) + 40
    add(LitTxt("−  " + F.APPREC_M_S, x_, eq_y, 150, t_lay, W(51, "off"), rgb=TERRA, align="left", track=0.03))
    x_ += tw("−  " + F.APPREC_M_S, 150, 0.03) + 40
    add(Land(x_, eq_y, 150, F.net_gone_m, t_2351 - 0.02, fmt=lambda v: "=  " + F.NET_GONE_M_S, align="left",
             spin_from=t_lay))
    bk = 0.5
    b1, b2 = (fy + 140, fy + 250), (fy + 330, fy + 440)
    xo, xr = s0 + F.net_gone_m * bk, s0 + F.RENT * bk
    add(Piece(s0, b1[0], xo, b1[1], t_2351 + 0.1, rgb=GONE, dur=0.45, ghost_t=t_lay))
    add(Txt("OWNING  ·  NET OF GROWTH", s0 + 50, b1[1] - 34, 84, t_2351 + 0.4, rgb=INK, align="left", track=0.05))
    add(Piece(s0, b2[0], xr, b2[1], t_2243b - 0.05, rgb=INDIGO, dur=0.45, ghost_t=t_lay))
    add(Txt("RENTING", s0 + 50, b2[1] - 34, 84, t_2243b + 0.25, rgb=CREAM, align="left", track=0.06))
    add(Land(xo + 40, b1[1] - 20, 120, F.net_gone_m, t_2351 + 0.4, fmt=lambda v: F.NET_GONE_M_S, align="left",
             spin_from=t_lay))
    add(Land(xo + 40, b2[1] - 20, 120, F.RENT, t_2243b - 0.02, fmt=lambda v: F.RENT_S, align="left", rgb=INDIGO,
             spin_from=t_lay))
    lx0, lx1 = xo - 90, xo + 40 + tw(F.NET_GONE_M_S, 120, 0.03) + 50
    add(Loop(lx0, b1[0] - 40, lx1, b2[1] + 40, t_close - 0.1, radii=(60, 60, 60, 60), width=14, rgb=ACCENT, dur=0.45,
             dash=(40, 22)))
    add(Txt("CLOSE", lx1 + 60, fy + 360, 190, t_close - 0.02, rgb=ACCENT_DEEP, align="left", track=0.05))
    add(LitTxt(F.CLOSE_GAP_S + " A MONTH APART", lx1 + 60, fy + 460, 84, t_lay, t_close + 0.2, rgb=INK, align="left",
               track=0.05))
    # right: two doors, the fees to get IN and OUT
    dxi, dxo, dyb, dw, dh = fx + 960, fx + 1480, fy + 400, 400, 620
    add(LitTxt("WHY ≈ 20 YEARS?", (dxi + dxo) / 2, fy - 470, 140, t_lay, t_20, rgb=ACCENT_DEEP, track=0.05))
    add(Door(dxi, dyb, dw, dh, t_lay, rgb=TERRA, lit_t=t_in - 0.05, hinge="left"))
    add(Door(dxo, dyb, dw, dh, t_lay, rgb=TERRA, lit_t=t_out - 0.05, hinge="right"))
    add(LitTxt("IN", dxi, dyb - dh - 50, 140, t_lay, t_in, rgb=INK, track=0.1))
    add(LitTxt("OUT", dxo, dyb - dh - 50, 140, t_lay, t_out, rgb=INK, track=0.1))
    add(Txt("?", dxi, dyb - dh * 0.32, 240, t_fees - 0.05, rgb=ACCENT_HI))
    add(Txt("?", dxo, dyb - dh * 0.32, 240, t_fees + 0.05, rgb=ACCENT_HI))
    add(LitTxt("TO BUY  ·  TO SELL", (dxi + dxo) / 2, dyb + 110, 92, t_lay, t_fees + 0.1, rgb=INK, track=0.08))
    note(F.PRICE_YOY_S + ": NAR, MEDIAN PRICE, ALL HOME TYPES, " + F.D_YOY + "  ·  " + F.GROWTH_S + " A YEAR: THIS FILM'S "
         "ASSUMPTION  ·  AN EXAMPLE, NOT A FORECAST", fx, fy + 700, t_lay, max_w=3480)
    vx_, vy_ = ctx.along(3, 5)
    add(Arrow((fx + 1500, fy + 760), (fx + 1500 + vx_ * 560, fy + 760), t_out + 0.05, dur=0.45, width=20, head=85,
              rgb=ACCENT, sfx=True))
    frame(L(50) + 0.45, fx + 10, fy, SW, SH, rot=0.1, strength=0.28, light=(fx - 900, fy - 350), radius=2700)
    frame(t_zero + 0.3, fx + 14, fy + 4, SW, SH, zoom=Z * 1.01, rot=0.05, strength=0.28, light=(fx - 800, fy - 300),
          radius=2600)
    frame(L(51) + 0.3, fx + 18, fy + 5, SW, SH, zoom=Z * 1.016, rot=0.0, strength=0.28, light=(fx - 700, fy + 150),
          radius=2600)
    frame(L(52) + 0.3, fx + 22, fy + 6, SW, SH, zoom=Z * 1.022, rot=-0.04, strength=0.28, light=(fx - 500, fy + 300),
          radius=2600)
    frame(L(53) + 0.3, fx + 26, fy + 8, SW, SH, zoom=Z * 1.028, rot=-0.08, strength=0.28, light=(fx + 900, fy),
          radius=2800)
    frame(t_fees + 0.3, fx + 30, fy + 9, SW, SH, zoom=Z * 1.034, rot=-0.11, strength=0.28, light=(fx + 1200, fy),
          radius=2800)
    # last key 0.15 s BEFORE the line ends: the camera follows the thread out (right) into the turn
    frame(E(53) - 0.15, fx + 60, fy + 20, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.28, light=(fx + 1300, fy + 200),
          radius=2900)
