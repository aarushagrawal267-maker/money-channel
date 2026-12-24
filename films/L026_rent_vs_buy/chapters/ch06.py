"""Chapter 6  VI · CHANGE ONE NUMBER  (lines 86-106).  Row 6 (y = 13,500), travelled RIGHT -> LEFT: stations 6A..6F at
x = 27,000, 21,600 ... 0 (A next to J6; the arrow out points LEFT to U6, where the finale takes over).

The longest chapter (21 lines, 92 s). Its eight closing lines are split over two stations: the five questions on E
(99-104), what the math leaves out on F (105-106); the cities share C with Zillow's national estimate (one source).

Stations (ctx.st(6, k), k = 0..5 in visiting order):
    A k=0  lines 86-87  THE BIGGEST NUMBER (1A's tease, paid off at once): PRICE ÷ (RENT × 12) lit word by word ("price",
                        "divided", "year"); $421,900 on "four", $26,916 on "twenty-seven", 15.7 on "fifteen" + PRICE-TO-RENT
                        RATIO; below, the price as one terracotta strip and, from "over", 15.7 indigo patches of a year's rent
                        sewn under it on one scale
    B k=1  lines 88-90  SAME RENT, ANOTHER PRICE (frame 0's picture again): five rows, each a house block, the price as a
                        multiple of a year's rent, the price, a run of year stitches on one scale and its break-even:
                        15.7 × (this example, ≈ 20 YEARS) sewn on "same"; 12 × on "twelve" (≈ 5 on "five"), 10 × on "ten"
                        (≈ 3 on "three"), 14 × on "fourteen" (≈ 10 on "ten"), 18 × on "eighteen": 30 grey stitches, NOT
                        WITHIN 30 YEARS on "thirty"
    C k=2  lines 91-94  BREAK-EVEN ON ONE TAPE: a tape measure of years (0-30, then 30+); Zillow's estimates pinned ABOVE it
                        (THE U.S. ≈ 6 YEARS on "six" with ITS ASSUMPTIONS ARE NOT GIVEN on "assumptions"; COLUMBUS, OH 4.1 on
                        "four"; SAN DIEGO 23.3 on "twenty-three"; SAN FRANCISCO · SAN JOSE / AND NEW ORLEANS: NEVER on
                        "never"), this film's model BELOW it (THIS FILM'S EXAMPLE ≈ 20 AT $421,900 on "spread"; AT $364,812
                        on "lower", ≈ 9 YEARS on "nine")
    D k=3  lines 95-98  OTHER DIALS: three sewing-machine dials (MORTGAGE RATE 7.28% -> 6% on "six", ≈ 9 YEARS on "nine";
                        HOME PRICES +3% -> +2% on "two", ≈ 30 YEARS on "thirty" (+4%: ≈ 10); INVESTMENTS 6% -> 7% on
                        "seven", RENTER AHEAD on "ahead" (IN ALL 30 YEARS; 5%: ≈ 14)); the range as 30 year stitches sewn on
                        "From" with ≈ 3 YEARS on "three" and 30+ YEARS on "thirty"; a terracotta house at the short end
                        (BUYING, lit on "buying") and an indigo one at the long end (RENTING, on "renting"); EITHER CAN WIN ·
                        THE NUMBERS DECIDE on "math"
    E k=4  lines 99-104 FIVE QUESTIONS (a big linen sampler, five rows laid out dim; the numerals light on "five"; each row's
                        ring is sewn and its question lit on its line, with a callback on the right): 1 HOW LONG YOU STAY:
                        42.9 indigo buttons (5B's lead), −$43K on "forty-three"; 2 PRICE ÷ A YEAR'S RENT, LOCALLY: A's strip
                        and patches, 15.7 HERE; 3 THE WHOLE COST, EACH MONTH: 3E's five grey pieces sewn on "interest",
                        "tax", "insurance", "repairs", "earn", = $3,406; 4 THE FEES, IN AND OUT: two door blocks 3% (on "buy")
                        and 6% (on "sell"), = $42K IF SOLD IN YEAR 5; 5 RENTING? INVEST THE GAP: indigo buttons drop into a
                        pocket from "invest", ONLY IF INVESTED (5F)
    F k=5  lines 105-106 NOT IN THE NUMBERS: P07 (row houses) with a terracotta house: OWNING, STABILITY on "stability",
                        CONTROL on "control"; P06 (an apartment building) with an indigo house: RENTING, FLEXIBILITY,
                        NO ROOF BILLS on "roof" (a marigold patch is sewn on the indigo house's roof); the arrow out LEFT
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or are static. The chapter's last key is at
E(106) − 0.15; chapters/finale.py owns everything after (the turn onto U6, the lift-off, the end screen).
"""
import kit
from kit import Txt
from engine import Print

from items import (ACCENT, ACCENT_DEEP, GHOST, GONE, INDIGO, INK, MUTE, TERRA, Arrow, ButtonDrop, ButtonGrid, Dial, Door,
                   House, LitTxt, Loop, MendPatch, Patch, Piece, Pin, Ping, Pocket, Ring, Rule, Sampler, StitchRun, Strip,
                   Bracket)

YEAR_PX_B = 46.0          # 6B: one year stitch (30 years = 1,380 world px)
YEAR_PX_C = 3100.0 / 30   # 6C: one year on the tape
YEAR_PX_D = 2600.0 / 30   # 6D: one year on the range


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note, Land = ctx.add, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731
    DIM = (196, 182, 156)                                  # a laid-out label, before its word (lighter than GHOST)

    # ================================================================ A  the biggest number: lines 86-87
    ax, ay = ctx.st(6, 0)
    t_lay = L(86) - 0.6                                    # 6A is 5,400 px from J6: not in the J hold
    t_price, t_div, t_year = W(86, "the price", nth=1), W(86, "divided"), W(86, "year")
    t_4, t_over, t_27, t_157 = W(87, "four"), W(87, "over"), W(87, "twenty-seven"), W(87, "fifteen")
    add(LitTxt("THE BIGGEST NUMBER", ax - 1740, ay - 590, 130, t_lay, L(86) + 0.1, rgb=ACCENT_DEEP, dim_rgb=DIM,
               align="left", track=0.06))
    add(Txt("FROM THE START:  5 YEARS OR 20?", ax + 1740, ay - 598, 92, t_lay, rgb=MUTE, align="right", track=0.06))
    add(Loop(ax - 1790, ay - 715, ax - 1740 + tw("THE BIGGEST NUMBER", 130, 0.06) + 50, ay - 545, L(86) + 0.35,
             radii=(60, 60, 60, 60), width=12, rgb=ACCENT, dur=0.45, dash=(40, 24)))
    # the formula (row 1) over its numbers (row 2), in shared columns
    fs, ns, rs = 190, 230, 300
    w1 = max(tw("PRICE", fs, 0.04), tw(F.PRICE_S, ns, 0.03))
    w2 = max(tw("(RENT × 12)", fs, 0.04), tw(F.YEAR_RENT_S, ns, 0.03))
    x1 = ax - 1740
    xd = x1 + w1 + 120                                     # the ÷ column (centre)
    x2 = xd + 120
    xe = x2 + w2 + 120                                     # the = column (centre)
    x3 = xe + 120
    assert x3 + tw(F.RATIO_V, rs, 0.03) < ax + 1000, x3 - ax
    yf, yn = ay - 250, ay + 70
    add(LitTxt("PRICE", x1, yf, fs, t_lay, t_price, rgb=TERRA, dim_rgb=DIM, align="left", track=0.04))
    add(LitTxt("÷", xd, yf, fs, t_lay, t_div, rgb=INK, dim_rgb=DIM, track=0.0))
    add(LitTxt("(RENT × 12)", x2, yf, fs, t_lay, t_year, rgb=INDIGO, dim_rgb=DIM, align="left", track=0.04))
    add(LitTxt("=", xe, yf, fs, t_lay, t_year + 0.2, rgb=INK, dim_rgb=DIM, track=0.0))
    add(Land(x1, yn, ns, F.PRICE, t_4 - 0.02, fmt=lambda v: F.PRICE_S, align="left", rgb=TERRA, spin_from=t_lay))
    add(LitTxt("÷", xd, yn, ns, t_lay, t_4, rgb=INK, dim_rgb=DIM, track=0.0))
    add(Land(x2, yn, ns, F.YEAR_RENT, t_27 - 0.02, fmt=lambda v: F.YEAR_RENT_S, align="left", rgb=INDIGO, spin_from=t_lay))
    add(LitTxt("=", xe, yn, ns, t_lay, t_27, rgb=INK, dim_rgb=DIM, track=0.0))
    add(Land(x3, yn + 20, rs, F.RATIO_PATCHES, t_157 - 0.02, fmt=lambda v: F.RATIO_V, align="left", rgb=ACCENT_DEEP,
             spin_from=t_lay))
    add(Ping(x3 + tw(F.RATIO_V, rs, 0.03) / 2, yn - 90, t_157 + 0.05, r=320))
    xr_lab = x3 + tw(F.RATIO_V, rs, 0.03) + 70
    add(Txt("PRICE-TO-RENT", xr_lab, yn - 110, 110, t_157 + 0.1, rgb=INK, align="left", track=0.06))
    add(Txt("RATIO", xr_lab, yn + 10, 110, t_157 + 0.18, rgb=INK, align="left", track=0.06))
    assert xr_lab + tw("PRICE-TO-RENT", 110, 0.06) < ax + 1760
    # the price as one strip, and the years of rent it holds (one scale)
    sx0, sx1 = ax - 1150, ax + 1700
    kp = (sx1 - sx0) / F.PRICE
    pw_ = F.YEAR_RENT * kp
    add(LitTxt("THE PRICE", ax - 1740, ay + 345, 96, t_lay, t_4, rgb=TERRA, dim_rgb=DIM, align="left", track=0.06))
    add(Piece(sx0, ay + 265, sx1, ay + 355, t_4 - 0.05, rgb=TERRA, dur=0.5, ghost_t=t_lay, sfx=False))
    add(LitTxt("A YEAR'S RENT", ax - 1740, ay + 465, 96, t_lay, t_over, rgb=INDIGO, dim_rgb=DIM, align="left", track=0.06))
    n_full = int(F.RATIO_PATCHES)
    t_p0, t_p1 = t_over + 0.05, t_27 + 0.55
    for i in range(n_full + 1):
        x0_ = sx0 + i * pw_
        x1_ = min(sx1, x0_ + pw_)
        if x1_ - x0_ < 5:
            break
        tp = t_p0 + (t_p1 - t_p0) * i / n_full
        add(Piece(x0_ + 4, ay + 385, x1_ - 4, ay + 475, tp, rgb=INDIGO, dur=0.12, ghost_t=t_lay if i == 0 else None,
                  sfx=(i == 0)))
    for k in (5, 10):
        add(Txt(str(k), sx0 + k * pw_, ay + 560, 84, t_p0 + (t_p1 - t_p0) * k / n_full, rgb=MUTE, track=0.02))
    add(Txt("× " + F.RATIO_V, sx1, ay + 560, 96, t_157 + 0.05, rgb=ACCENT_DEEP, align="right", track=0.04))
    note("PRICE: NAR MEDIAN, OCT 2026  ·  RENT: ZILLOW, OCT 2026, " + F.RENT_S + " × 12 = " + F.YEAR_RENT_S +
         "  ·  ONE SCALE", ax, ay + 700, t_lay, max_w=3480)
    frame(L(86) + 0.5, ax + 10, ay, SW, SH, rot=0.1, strength=0.28, light=(ax - 1000, ay - 450), radius=2800)
    frame(t_div + 0.2, ax + 15, ay + 4, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(ax - 700, ay - 250),
          radius=2700)
    frame(L(87) + 0.3, ax + 22, ay + 6, SW, SH, zoom=Z * 1.024, rot=-0.02, strength=0.28, light=(ax - 900, ay + 80),
          radius=2700)
    frame(t_27 + 0.3, ax + 28, ay + 8, SW, SH, zoom=Z * 1.032, rot=-0.06, strength=0.28, light=(ax - 100, ay + 250),
          radius=2800)
    frame(E(87) - 0.1, ax + 34, ay + 10, SW, SH, zoom=Z * 1.038, rot=-0.1, strength=0.28, light=(ax + 500, ay + 60),
          radius=2900)

    # ================================================================ B  the same rent, another price: lines 88-90
    bx, by = ctx.st(6, 1)
    t_lay = L(88) - 0.5
    t_same, t_pr = W(88, "same"), W(88, "price")
    t_12, t_5, t_10x, t_3 = W(89, "twelve"), W(89, "five"), W(89, "ten"), W(89, "three")
    t_14, t_10, t_18, t_30 = W(90, "fourteen"), W(90, "ten"), W(90, "eighteen"), W(90, "thirty")
    head("SAME RENT  ·  " + F.RENT_S + " A MONTH  ·  ANOTHER PRICE", bx - 1740, by - 620, t_lay, align="left")
    cx_ratio, cx_price, sx_b = bx - 1560, bx - 1000, bx - 540
    add(Txt("RATIO", cx_ratio, by - 480, 84, t_lay, rgb=MUTE, align="left", track=0.06))
    add(LitTxt("THE PRICE", cx_price + 40, by - 480, 84, t_lay, t_pr, rgb=TERRA, dim_rgb=GHOST, align="left", track=0.06))
    add(Txt("BREAK-EVEN  ·  ONE STITCH = ONE YEAR", sx_b, by - 480, 84, t_lay, rgb=MUTE, align="left", track=0.06))
    rows_y = [by - 330 + 200 * i for i in range(5)]
    hits = {0: (t_10x, t_3), 1: (t_12, t_5), 2: (t_14, t_10), 3: (t_same, t_same + 0.45), 4: (t_18, t_30)}
    for i, ((rlab, price, be_s, n_sew, this), yr) in enumerate(zip(F.RATIO_ROWS, rows_y)):
        t_row, t_be = hits[i]
        add(House(bx - 1680, yr + 12, 118, t_lay, rgb=TERRA, lit_t=t_row - 0.05))
        add(LitTxt(rlab, cx_ratio, yr, 150, t_lay, t_row, rgb=ACCENT_DEEP if this else INK, dim_rgb=DIM, align="left",
                   track=0.03))
        add(LitTxt(price, cx_price + 40, yr - 6, 92, t_lay, t_row, rgb=INK, dim_rgb=DIM, align="left", track=0.03))
        ys = yr - 44
        if n_sew:
            sew_dur = 0.12 + 0.035 * n_sew
            sew_t = t_be - sew_dur if not this else t_row + 0.1
            run = add(StitchRun(sx_b, sx_b + YEAR_PX_B * 30, ys, 30, t_lay, sew_t=sew_t, dur=sew_dur, width=24, count=n_sew))
            xl = sx_b + YEAR_PX_B * n_sew + 50
            lab = add(LitTxt(be_s, xl, yr - 8, 120, t_lay, t_be, rgb=ACCENT_DEEP, dim_rgb=DIM, align="left", track=0.04))
            if this:
                xt = xl + tw(be_s, 120, 0.04) + 40
                add(LitTxt("·  THIS EXAMPLE", xt, yr - 12, 96, t_lay, t_be, rgb=ACCENT_DEEP, dim_rgb=DIM, align="left",
                           track=0.06))
                assert xt + tw("·  THIS EXAMPLE", 96, 0.06) < bx + 1760
        else:                                              # 18 x: thirty years go by, and the buyer is still behind
            add(StitchRun(sx_b, sx_b + YEAR_PX_B * 30, ys, 30, t_lay, sew_t=t_row + 0.05, dur=t_be - t_row - 0.12,
                          width=24, rgb=GONE))
            xl = sx_b + YEAR_PX_B * 30 + 50
            sz = min(110, kit.fit(res, be_s, bx + 1750 - xl, "cond", 0.04))
            add(LitTxt(be_s, xl, yr - 8, sz, t_lay, t_be, rgb=ACCENT_DEEP, dim_rgb=DIM, align="left", track=0.04))
            assert sz >= 96, sz
    add(Loop(bx - 1770, rows_y[3] - 150, bx + 1770, rows_y[3] + 50, t_same + 0.3, radii=(70, 70, 70, 70), width=12,
             rgb=ACCENT, dur=0.45, dash=(40, 24)))
    note("THIS FILM'S MODEL  ·  THE RENT, RATE AND EVERY OTHER ASSUMPTION AS BEFORE  ·  BREAK-EVEN = THE YEAR THE BUYER "
         "PULLS AHEAD", bx, by + 700, t_lay, max_w=3480)
    frame(L(88) + 0.45, bx + 10, by, SW, SH, rot=0.1, strength=0.28, light=(bx - 200, by + 230), radius=2800)
    frame(t_12 + 0.1, bx + 14, by + 3, SW, SH, zoom=Z * 1.01, rot=0.06, strength=0.28, light=(bx - 600, by - 130),
          radius=2600)
    frame(t_10x + 0.1, bx + 18, by + 5, SW, SH, zoom=Z * 1.018, rot=0.02, strength=0.28, light=(bx - 800, by - 330),
          radius=2600)
    frame(t_14 + 0.1, bx + 24, by + 7, SW, SH, zoom=Z * 1.026, rot=-0.02, strength=0.28, light=(bx - 400, by + 70),
          radius=2600)
    frame(t_18 + 0.2, bx + 30, by + 9, SW, SH, zoom=Z * 1.032, rot=-0.06, strength=0.28, light=(bx + 200, by + 470),
          radius=2700)
    frame(E(90) - 0.1, bx + 34, by + 10, SW, SH, zoom=Z * 1.036, rot=-0.1, strength=0.28, light=(bx + 600, by + 400),
          radius=2900)

    # ================================================================ C  break-even on one tape: lines 91-94
    cx, cy = ctx.st(6, 2)
    t_lay = L(91) - 0.5
    t_spread, t_zil, t_6 = W(91, "spread"), W(91, "Zillow"), W(91, "six")
    t_ass, t_low = W(92, "assumptions"), W(92, "lower")
    t_mod, t_9 = W(93, "model"), W(93, "nine")
    t_col, t_4c, t_sd, t_23 = W(94, "Columbus"), W(94, "four"), W(94, "Diego"), W(94, "twenty-three")
    t_sf, t_nev = W(94, "Francisco"), W(94, "never")
    head("BREAK-EVEN ON ONE TAPE  ·  ZILLOW  ·  RENT OR BUY  ·  JUN 4, 2026", cx - 1740, cy - 620, t_lay, align="left")
    tx = lambda yrs: cx - 1700 + yrs * YEAR_PX_C            # noqa: E731
    ty0, ty1 = cy + 130, cy + 250
    tape = (232, 214, 160)
    add(Strip(cx - 1740, ty0, tx(30) + 20, ty1, t_lay, rgb=tape, dur=0.01, print_=False, sfx=False))
    add(Strip(tx(30) + 20, ty0, cx + 1600, ty1, t_lay, rgb=(212, 196, 150), dur=0.01, print_=False, sfx=False))
    add(Rule((tx(30) + 20, ty0 - 10), (tx(30) + 20, ty1 + 10), t_lay, dur=0.01, width=8, rgb=INK, dash=(16, 12)))
    for yv in range(31):
        major = yv % 5 == 0
        add(Rule((tx(yv), ty0), (tx(yv), ty0 + (44 if major else 22)), t_lay, dur=0.01, width=7 if major else 5,
                 rgb=INK if major else MUTE))
        if major:
            add(Txt(str(yv), tx(yv), ty1 - 26, 76, t_lay, rgb=INK, track=0.02))
    add(Txt("30+", (tx(30) + cx + 1600) / 2 + 10, ty1 - 26, 76, t_lay, rgb=INK, track=0.02))
    add(Txt("ABOVE: ZILLOW", cx - 1740, ty1 + 150, 84, t_lay, rgb=MUTE, align="left", track=0.06))
    add(Txt("BELOW: THIS FILM", cx - 1740, ty1 + 245, 84, t_lay, rgb=MUTE, align="left", track=0.06))
    # Zillow's estimates, ABOVE the tape: (name, figure, x of the callout's centre, align, pin year, name lit, figure lit)
    ny, fy_, sy = cy - 470, cy - 315, cy - 225
    up = [("COLUMBUS, OH", F.ZILLOW_S["COLUMBUS, OH"], F.ZILLOW_COLUMBUS, cx - 1450, "center", t_col, t_4c),
          ("THE U.S.", F.ZILLOW_S["US"], F.ZILLOW_BE, cx - 690, "center", t_zil, t_6),
          ("SAN DIEGO", F.ZILLOW_S["SAN DIEGO"], F.ZILLOW_SD, cx + 300, "center", t_sd, t_23),
          ("SAN FRANCISCO  ·  SAN JOSE", "NEVER", None, cx + 1740, "right", t_sf, t_nev)]
    for (nm, fig, yv, xc_, al, t_n, t_f) in up:
        px_ = tx(yv) if yv is not None else (tx(30) + cx + 1600) / 2 + 10
        add(LitTxt(nm, xc_, ny, 100, t_lay, t_n, rgb=INK, dim_rgb=DIM, align=al, track=0.05))
        add(Land(xc_, fy_, 150, yv or 31, t_f - 0.02, fmt=lambda v, s_=fig: s_, align=al, rgb=ACCENT_DEEP, spin_from=t_lay))
        ax_ = xc_ if al == "center" else xc_ - tw(fig, 150, 0.04) / 2
        add(Pin(px_, ty0 + 6, t_f, up=True, length=150))
        add(Rule((ax_, cy - 180), (px_, ty0 - 150 - 44), t_f + 0.12, dur=0.3, width=8, rgb=ACCENT, dash=(20, 14)))
    add(LitTxt("ITS ASSUMPTIONS ARE NOT GIVEN", cx - 690, sy, 84, t_lay, t_ass, rgb=INK, dim_rgb=DIM, track=0.05))
    add(LitTxt("AND NEW ORLEANS", cx + 1740, sy, 84, t_lay, t_nev, rgb=INK, dim_rgb=DIM, align="right", track=0.05))
    assert cx - 690 - tw("ITS ASSUMPTIONS ARE NOT GIVEN", 84, 0.05) / 2 > cx - 1450 + tw("COLUMBUS, OH", 100, 0.05) / 2 - 300
    assert cx + 1740 - tw("SAN FRANCISCO  ·  SAN JOSE", 100, 0.05) > cx + 300 + tw("SAN DIEGO", 100, 0.05) / 2 + 250
    # this film's model, BELOW the tape: the example ($421,900, ≈ 20) and Zillow's typical value ($364,812, ≈ 9)
    for (nm, sub, fig, yv, t_n, t_s, t_f) in (
            ("THIS FILM'S MODEL", "AT " + F.ZHVI_S + ", ZILLOW'S VALUE", F.BE_ZHVI_S, F.BE_ZHVI, t_mod, t_low, t_9),
            ("THIS FILM'S EXAMPLE", "AT " + F.PRICE_S + ", NAR'S MEDIAN", F.BE_BASE_S, F.BE_BASE - 1, t_spread, t_spread,
             t_spread)):
        px_ = tx(yv)
        add(Pin(px_, ty1 - 6, t_f, up=False, length=120))
        xl = px_ + 70
        add(LitTxt(nm, xl, cy + 400, 92, t_lay, t_n, rgb=INK, dim_rgb=DIM, align="left", track=0.05))
        add(Land(xl, cy + 530, 140, yv, t_f - 0.02, fmt=lambda v, s_=fig: s_, align="left", rgb=ACCENT_DEEP,
                 spin_from=t_lay))
        add(LitTxt(sub, xl, cy + 612, 84, t_lay, t_s, rgb=INK, dim_rgb=DIM, align="left", track=0.05))
        assert xl + tw(sub, 84, 0.05) < cx + 1760
    assert tx(F.BE_ZHVI) + 70 + tw("AT " + F.ZHVI_S + ", ZILLOW'S VALUE", 84, 0.05) < tx(F.BE_BASE - 1) + 40
    note("$364,812: " + F.SRC_ZV + "  ·  THE CITIES: ZILLOW'S METRO ESTIMATES, SAME RELEASE", cx, cy + 718, t_lay,
         max_w=3480)
    frame(L(91) + 0.45, cx + 10, cy, SW, SH, rot=0.1, strength=0.28, light=(cx + 300, cy + 300), radius=2900)
    frame(t_6 + 0.2, cx + 14, cy + 3, SW, SH, zoom=Z * 1.008, rot=0.06, strength=0.28, light=(cx - 800, cy - 250),
          radius=2600)
    frame(t_low + 0.1, cx + 18, cy + 5, SW, SH, zoom=Z * 1.016, rot=0.03, strength=0.28, light=(cx - 500, cy + 350),
          radius=2600)
    frame(t_9 + 0.2, cx + 22, cy + 6, SW, SH, zoom=Z * 1.022, rot=0.0, strength=0.28, light=(cx - 500, cy + 300),
          radius=2600)
    frame(t_4c + 0.1, cx + 26, cy + 8, SW, SH, zoom=Z * 1.028, rot=-0.03, strength=0.28, light=(cx - 1200, cy - 200),
          radius=2600)
    frame(t_23 + 0.1, cx + 30, cy + 9, SW, SH, zoom=Z * 1.032, rot=-0.06, strength=0.28, light=(cx + 500, cy - 200),
          radius=2600)
    frame(E(94) - 0.1, cx + 34, cy + 10, SW, SH, zoom=Z * 1.036, rot=-0.1, strength=0.28, light=(cx + 1300, cy - 150),
          radius=2800)

    # ================================================================ D  the other dials; the range: lines 95-98
    dx, dy = ctx.st(6, 3)
    t_lay = L(95) - 0.5
    t_dials, t_six, t_nine = W(95, "dials"), W(95, "six"), W(95, "nine")
    t_pri, t_two, t_thirty = W(96, "Prices"), W(96, "two"), W(96, "thirty")
    t_inv, t_seven, t_ahead = W(96, "Investments"), W(96, "seven"), W(96, "ahead")
    t_from, t_three, t_30p = W(97, "From"), W(97, "three"), W(97, "thirty")
    t_renting, t_buying, t_math = W(98, "renting"), W(98, "buying"), W(98, "math")
    head("OTHER DIALS  ·  BREAK-EVEN IF ONE CHANGES  ·  THIS FILM'S MODEL", dx - 1740, dy - 620, t_lay, align="left")
    ds = F.DIAL_SET
    cells = [
        (dx - 1250, "MORTGAGE RATE", ds["rate"], ((7.28 - 5) / 4, (6 - 5) / 4), t_six, t_nine, F.DIAL_BE_S["rate"],
         [("THIS FILM: " + F.RATE_S + "  ·  " + F.BE_BASE_S, t_lay)]),
        (dx - 50, "HOME PRICES", ds["g2"], (3 / 6, 2 / 6), t_two, t_thirty, F.DIAL_BE_S["g2"],
         [(ds["g4"][1] + ": " + F.DIAL_BE_S["g4"], t_thirty + 0.35)]),
        (dx + 1150, "INVESTMENTS", ds["r7"], ((6 - 3) / 6, (7 - 3) / 6), t_seven, t_ahead, F.DIAL_BE_S["r7"],
         [("IN ALL 30 YEARS", t_ahead + 0.15), (ds["r5"][1] + ": " + F.DIAL_BE_S["r5"], t_ahead + 0.45)]),
    ]
    name_t = {"MORTGAGE RATE": t_six, "HOME PRICES": t_pri, "INVESTMENTS": t_inv}
    for (xc_, nm, (base_s, new_s, _), (bf, nf), t_turn, t_res, res_s, alts) in cells:
        add(Dial(xc_ - 310, dy - 300, 180, t_lay, bf, nf, t_turn - 0.05, base_s, new_s, size=104, lit_t=t_dials))
        xt = xc_ - 80
        add(LitTxt(nm, xt, dy - 420, 100, t_lay, name_t[nm], rgb=INK, dim_rgb=DIM, align="left", track=0.05))
        add(Txt("THIS FILM: " + base_s, xt, dy - 335, 84, t_lay, rgb=MUTE, align="left", track=0.05))
        add(Land(xt, dy - 190, 130, 0, t_res - 0.02, fmt=lambda v, s_=res_s: s_, align="left", rgb=ACCENT_DEEP,
                 spin_from=t_lay))
        for j, (s_, t_a) in enumerate(alts):
            if s_.startswith("THIS FILM"):
                continue
            add(LitTxt(s_, xt, dy - 100 + 80 * j, 84, t_lay, t_a, rgb=INK, dim_rgb=DIM, align="left", track=0.05))
        assert xt + max(tw(res_s, 130, 0.04), tw(nm, 100, 0.05), tw("THIS FILM: " + base_s, 84, 0.05)) < min(
            dx + 1765, xc_ + 1200 - 310 - 205), nm
    # the range: every break-even of this chapter on one run of 30 year stitches
    rx0, rx1 = dx - 1300, dx + 1300
    ry = dy + 285
    add(StitchRun(rx0, rx1, ry, 30, t_lay, sew_t=t_from - 0.05, dur=0.9, width=26))
    add(Arrow((rx1 + 10, ry), (rx1 + 125, ry), t_30p - 0.05, dur=0.3, width=16, head=56, rgb=ACCENT_DEEP))
    xlo = rx0 + F.RANGE_LO * YEAR_PX_D
    add(Bracket(xlo, rx1 + 105, ry - 80, t_three + 0.05, tick=50, dur=0.9, width=12, rgb=ACCENT))
    add(Land(xlo, ry - 120, 110, F.RANGE_LO, t_three - 0.02, fmt=lambda v: F.RANGE_LO_S, rgb=ACCENT_DEEP,
             spin_from=t_lay))
    add(Land(rx1 + 125, ry - 120, 110, 31, t_30p - 0.02, fmt=lambda v: F.RANGE_HI_S, align="right", rgb=ACCENT_DEEP,
             spin_from=t_lay))
    add(Txt("BREAK-EVEN, ACROSS THIS CHAPTER  ·  ONE STITCH = ONE YEAR", dx, ry + 120, 84, t_lay, rgb=MUTE, track=0.06))
    add(House(dx - 1590, ry + 70, 230, t_lay, rgb=TERRA, lit_t=t_buying - 0.05, key=True, sfx=True))
    add(LitTxt("BUYING", dx - 1590, ry + 175, 96, t_lay, t_buying, rgb=TERRA, dim_rgb=DIM, track=0.08))
    add(House(dx + 1610, ry + 70, 230, t_lay, rgb=INDIGO, lit_t=t_renting - 0.05, sfx=True))
    add(LitTxt("RENTING", dx + 1610, ry + 175, 96, t_lay, t_renting, rgb=INDIGO, dim_rgb=DIM, track=0.08))
    add(Txt("EITHER CAN WIN  ·  THE NUMBERS DECIDE", dx, dy + 575, 124, t_math - 0.03, rgb=ACCENT_DEEP, track=0.06))
    note("ONE INPUT CHANGED AT A TIME, ALL ELSE AS IN CHAPTERS I–V  ·  BREAK-EVEN = THE YEAR THE BUYER PULLS AHEAD", dx,
         dy + 705, t_lay, max_w=3480)
    frame(L(95) + 0.45, dx + 10, dy, SW, SH, rot=0.1, strength=0.28, light=(dx - 1300, dy - 250), radius=2800)
    frame(t_nine + 0.2, dx + 14, dy + 3, SW, SH, zoom=Z * 1.008, rot=0.06, strength=0.28, light=(dx - 1200, dy - 250),
          radius=2600)
    frame(L(96) + 0.3, dx + 18, dy + 5, SW, SH, zoom=Z * 1.016, rot=0.03, strength=0.28, light=(dx, dy - 250),
          radius=2600)
    frame(t_inv + 0.2, dx + 22, dy + 6, SW, SH, zoom=Z * 1.022, rot=0.0, strength=0.28, light=(dx + 1200, dy - 250),
          radius=2600)
    frame(L(97) + 0.2, dx + 26, dy + 7, SW, SH, zoom=Z * 1.028, rot=-0.03, strength=0.28, light=(dx, dy + 250),
          radius=2800)
    frame(L(98) + 0.4, dx + 30, dy + 8, SW, SH, zoom=Z * 1.032, rot=-0.06, strength=0.28, light=(dx + 1000, dy + 300),
          radius=2800)
    frame(t_buying + 0.1, dx + 32, dy + 9, SW, SH, zoom=Z * 1.034, rot=-0.08, strength=0.28, light=(dx - 900, dy + 300),
          radius=2800)
    frame(E(98) - 0.1, dx + 34, dy + 10, SW, SH, zoom=Z * 1.036, rot=-0.1, strength=0.28, light=(dx, dy + 450),
          radius=3000)

    # ================================================================ E  five questions: lines 99-104
    ex, ey = ctx.st(6, 4)
    t_lay = L(99) - 0.5
    t_five = W(99, "five")
    head("FIVE QUESTIONS  ·  GENERAL, NOT ADVICE", ex - 1740, ey - 620, t_lay, align="left")
    add(Sampler(ex, ey + 12, 3540, 1150, t_lay))
    rows = [ey - 395 + 205 * i for i in range(5)]
    starts = [L(100), L(101), L(102), L(103), L(104)]
    qx, nx_ = ex - 1480, ex - 1615
    for i, (q, yr, t_q) in enumerate(zip(F.QUESTIONS, rows, starts)):
        add(Ring(nx_, yr - 40, 64, t_lay, width=8, rgb=GHOST, dash=(16, 12)))
        add(Ring(nx_, yr - 40, 64, t_q - 0.05, width=12, rgb=ACCENT, dur=0.35))
        add(LitTxt(str(i + 1), nx_, yr, 104, t_lay, t_five + 0.09 * i, rgb=ACCENT_DEEP, dim_rgb=DIM, track=0.0))
        add(LitTxt(q, qx, yr, 110, t_lay, t_q, rgb=INK, dim_rgb=DIM, align="left", track=0.05))
        assert qx + tw(q, 110, 0.05) < ex + 160, q
    px0 = ex + 230                                         # the pictures' column
    # 1  how long you stay: the renter's lead if sold in year 5 (5B's buttons), the buyer behind
    y1 = rows[0]
    t_s5, t_43 = W(100, "five"), W(100, "forty-three")
    d1, g1, c1 = 36, 7, 11
    add(ButtonGrid(px0, y1 - 122, c1, d1, t_lay, F.GAP5_BTN, gap=g1,
                   fills=[(t_lay, 0, F.GAP5_BTN, "ghost", 0.0), (t_s5 - 0.05, 0, F.GAP5_BTN, "renter", 0.7)]))
    x1t = px0 + c1 * d1 + (c1 - 1) * g1 + 80
    add(Land(x1t, y1 - 15, 150, -F.gap[5], t_43 - 0.02, fmt=lambda v: F.Q1_S, align="left", rgb=TERRA, spin_from=t_lay))
    add(LitTxt("THE BUYER, SOLD IN YEAR 5", x1t, y1 + 62, 84, t_lay, t_s5, rgb=INK, dim_rgb=DIM, align="left",
               track=0.05))
    assert x1t + tw("THE BUYER, SOLD IN YEAR 5", 84, 0.05) < ex + 1730
    # 2  the ratio where you live: A's strip and patches, 15.7 here
    y2 = rows[1]
    t_r2 = W(101, "ratio")
    s2x0, s2x1 = px0, px0 + 760
    k2 = (s2x1 - s2x0) / F.PRICE
    add(Piece(s2x0, y2 - 120, s2x1, y2 - 72, L(101) + 0.1, rgb=TERRA, dur=0.3, ghost_t=t_lay, sfx=False))
    for i in range(int(F.RATIO_PATCHES) + 1):
        a_ = s2x0 + i * F.YEAR_RENT * k2
        b_ = min(s2x1, a_ + F.YEAR_RENT * k2)
        if b_ - a_ < 3:
            break
        add(Piece(a_ + 2, y2 - 62, b_ - 2, y2 - 14, L(101) + 0.3 + 0.04 * i, rgb=INDIGO, dur=0.08,
                  ghost_t=t_lay if i == 0 else None, sfx=False))
    x2t = s2x1 + 90
    add(Land(x2t, y2 - 10, 150, F.RATIO_PATCHES, t_r2 - 0.02, fmt=lambda v: F.RATIO_V, align="left", rgb=ACCENT_DEEP,
             spin_from=t_lay))
    add(LitTxt("HERE", x2t + tw(F.RATIO_V, 150, 0.03) + 50, y2 - 22, 96, t_lay, t_r2 + 0.15, rgb=INK, dim_rgb=DIM,
               align="left", track=0.05))
    add(LitTxt("THIS FILM'S EXAMPLE", x2t, y2 + 62, 84, t_lay, t_r2 + 0.25, rgb=INK, dim_rgb=DIM, align="left", track=0.05))
    assert x2t + tw("THIS FILM'S EXAMPLE", 84, 0.05) < ex + 1730
    # 3  the whole cost each month: 3E's five pieces gone, sewn on their words
    y3 = rows[2]
    k3 = 0.17
    words3 = [W(102, "interest"), W(102, "tax"), W(102, "insurance"), W(102, "repairs"), W(102, "earn")]
    shades = [GONE, (166, 158, 148), (138, 132, 124), (176, 168, 156), (156, 140, 120)]
    xa = px0
    for (nm, v), t_w, rgb in zip(F.GONE_M_PARTS, words3, shades):
        xb = xa + v * k3
        add(Piece(xa, y3 - 108, xb, y3 - 28, t_w - 0.05, rgb=rgb, dur=0.25, ghost_t=t_lay, sfx=False))
        xa = xb + 6
    add(Land(xa + 70, y3 - 10, 150, F.gone_m, words3[-1] + 0.12, fmt=lambda v: "= " + F.GONE_M_S, align="left", rgb=INK,
             spin_from=t_lay))
    add(LitTxt("GONE A MONTH  ·  YEAR ONE", xa + 70, y3 + 70, 84, t_lay, words3[-1] + 0.25, rgb=INK, dim_rgb=DIM,
               align="left", track=0.05))
    assert xa + 70 + tw("GONE A MONTH  ·  YEAR ONE", 84, 0.05) < ex + 1730
    # 4  the fees in and out: two door blocks (3F / 4A), = $42K if sold in year 5
    y4 = rows[3]
    t_buy4, t_sell4 = W(103, "buy"), W(103, "sell")
    add(Door(px0 + 70, y4 + 70, 140, 200, t_lay, rgb=TERRA, lit_t=t_buy4 - 0.05))
    add(LitTxt("IN " + F.BUY_PCT_S, px0 + 170, y4 - 12, 110, t_lay, t_buy4, rgb=INK, dim_rgb=DIM, align="left", track=0.04))
    add(Door(px0 + 500, y4 + 70, 140, 200, t_lay, rgb=TERRA, lit_t=t_sell4 - 0.05, hinge="right"))
    add(LitTxt("OUT " + F.SELL_PCT_S, px0 + 600, y4 - 12, 110, t_lay, t_sell4, rgb=INK, dim_rgb=DIM, align="left",
               track=0.04))
    x4t = px0 + 940
    add(Land(x4t, y4 - 12, 150, F.fees_5, t_sell4 + 0.25, fmt=lambda v: "= " + F.FEES_5_S, align="left", rgb=INK,
             spin_from=t_lay))
    add(LitTxt("IF SOLD IN YEAR 5", x4t, y4 + 66, 84, t_lay, t_sell4 + 0.35, rgb=INK, dim_rgb=DIM, align="left",
               track=0.05))
    assert x4t + tw("IF SOLD IN YEAR 5", 84, 0.05) < ex + 1730 and px0 + 600 + tw("OUT 6%", 110, 0.04) < x4t - 40
    # 5  renting? invest the gap: indigo buttons drop into a pocket (5F), only if invested
    y5 = rows[4]
    t_inv5, t_real = W(104, "invest"), W(104, "really")
    pcx, pcy, pw5, ph5 = px0 + 200, y5 - 30, 380, 150
    d5, g5 = 40, 10
    gw5 = 6 * d5 + 5 * g5
    add(Pocket(pcx, pcy, pw5, ph5, t_lay, part="front", rgb=INDIGO, z=20))
    slots = [(pcx - gw5 / 2 + (i % 6) * (d5 + g5), pcy - 18 + (i // 6) * (d5 + 4)) for i in range(12)]
    add(ButtonDrop(slots, d5, pcx - d5 / 2, pcy - 150, t_inv5 - 0.1, 0.05, style="renter"))
    add(Txt("ONLY IF INVESTED", px0 + 520, y5 - 10, 130, t_real - 0.02, rgb=ACCENT_DEEP, align="left", track=0.05))
    add(LitTxt("THE GAP, EVERY MONTH", px0 + 520, y5 + 62, 84, t_lay, t_inv5 + 0.2, rgb=INK, dim_rgb=DIM, align="left",
               track=0.05))
    note("THE OLD QUESTIONS, ASKED OF THIS EXAMPLE  ·  NO LENDER, AGENT OR PRODUCT IS RECOMMENDED", ex, ey + 712, t_lay,
         max_w=3480)
    frame(L(99) + 0.45, ex + 10, ey, SW, SH, rot=0.1, strength=0.28, light=(ex - 800, ey - 100), radius=3000)
    frame(L(100) + 0.3, ex + 14, ey - 6, SW, SH, zoom=Z * 1.012, rot=0.06, strength=0.28, light=(ex - 200, rows[0] - 60),
          radius=2500)
    frame(L(101) + 0.2, ex + 18, ey - 2, SW, SH, zoom=Z * 1.02, rot=0.03, strength=0.28, light=(ex - 200, rows[1] - 60),
          radius=2500)
    frame(L(102) + 0.3, ex + 22, ey + 3, SW, SH, zoom=Z * 1.026, rot=0.0, strength=0.28, light=(ex - 100, rows[2] - 60),
          radius=2500)
    frame(L(103) + 0.25, ex + 26, ey + 8, SW, SH, zoom=Z * 1.03, rot=-0.03, strength=0.28, light=(ex - 200, rows[3] - 60),
          radius=2500)
    frame(L(104) + 0.25, ex + 30, ey + 12, SW, SH, zoom=Z * 1.034, rot=-0.06, strength=0.28, light=(ex - 200, rows[4] - 60),
          radius=2500)
    frame(E(104) - 0.1, ex + 34, ey + 12, SW, SH, zoom=Z * 1.036, rot=-0.1, strength=0.28, light=(ex, ey + 200),
          radius=2900)

    # ================================================================ F  not in the numbers: lines 105-106
    fx, fy = ctx.st(6, 5)
    t_lay = L(105) - 0.5
    t_own, t_stab, t_ctrl = W(105, "Owning"), W(105, "stability"), W(105, "control")
    t_rent, t_flex, t_new, t_roof = W(106, "Renting"), W(106, "flexibility"), W(106, "new"), W(106, "roof")
    head("NOT IN THE NUMBERS", fx - 1740, fy - 620, t_lay, align="left")
    lx, rx = fx - 880, fx + 900
    w7, w6 = 1060, 830
    h7, h6 = w7 * 683 / 1024, w6 * 882 / 1024
    py = fy - 160
    add(Patch(lx, py, w7, h7, t_lay, rot=-0.7, pad=50))
    add(Print("P07", lx, py, w7, rot=-0.7, t_in=t_lay, border=0.0, pin=False))
    add(Patch(rx, py, w6, h6, t_lay, rot=0.7, pad=50))
    add(Print("P06", rx, py, w6, rot=0.7, t_in=t_lay, border=0.0, pin=False))
    hl, hr = fx - 1615, fx + 1600
    add(House(hl, fy + 120, 230, t_lay, rgb=TERRA, lit_t=t_own - 0.05, key=True, sfx=True))
    add(House(hr, fy + 120, 230, t_lay, rgb=INDIGO, lit_t=t_rent - 0.05, sfx=True))
    add(MendPatch(hr + 40, fy + 120 - 230 * 0.98 - 70, 80, t_new - 0.05, dur=0.45, rot=8))
    add(LitTxt("OWNING", lx, fy + 330, 140, t_lay, t_own, rgb=TERRA, dim_rgb=DIM, track=0.08))
    add(LitTxt("STABILITY", lx, fy + 448, 104, t_lay, t_stab, rgb=INK, dim_rgb=DIM, track=0.08))
    add(LitTxt("CONTROL", lx, fy + 553, 104, t_lay, t_ctrl, rgb=INK, dim_rgb=DIM, track=0.08))
    add(LitTxt("RENTING", rx, fy + 330, 140, t_lay, t_rent, rgb=INDIGO, dim_rgb=DIM, track=0.08))
    add(LitTxt("FLEXIBILITY", rx, fy + 448, 104, t_lay, t_flex, rgb=INK, dim_rgb=DIM, track=0.08))
    add(LitTxt("NO ROOF BILLS", rx, fy + 553, 104, t_lay, t_roof - 0.05, rgb=INK, dim_rgb=DIM, track=0.08))
    note("PHOTO: ROW HOUSES, WASHINGTON, DC (ILLUSTRATIVE)", lx, fy + 690, t_lay, max_w=1700)
    note("PHOTO: AN APARTMENT BUILDING (ILLUSTRATIVE)", rx, fy + 690, t_lay, max_w=1700)
    vx_, vy_ = ctx.along(6, 5)
    add(Arrow((fx - 1500, fy + 760), (fx - 1500 + vx_ * 560, fy + 760), t_roof - 0.12, dur=0.4, width=20, head=85,
              rgb=ACCENT, sfx=True))
    frame(L(105) + 0.45, fx + 10, fy, SW, SH, rot=0.1, strength=0.28, light=(fx - 900, fy + 100), radius=2800)
    frame(t_stab + 0.2, fx + 16, fy + 4, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(fx - 1000, fy + 250),
          radius=2600)
    frame(L(106) + 0.2, fx + 22, fy + 6, SW, SH, zoom=Z * 1.022, rot=0.0, strength=0.28, light=(fx + 900, fy + 150),
          radius=2600)
    frame(t_flex + 0.4, fx + 26, fy + 8, SW, SH, zoom=Z * 1.028, rot=-0.04, strength=0.28, light=(fx + 1000, fy + 250),
          radius=2700)
    # last key 0.15 s BEFORE the line ends: the camera follows the thread out (left) into the finale's turn onto U6
    frame(E(106) - 0.15, fx - 40, fy + 20, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.28, light=(fx - 900, fy + 300),
          radius=2900)
