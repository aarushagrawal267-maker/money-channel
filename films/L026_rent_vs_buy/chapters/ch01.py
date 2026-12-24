"""Chapter 1  I · TWO HOMES, ONE STREET  (lines 1-20).  Row 1 (y = 0), travelled LEFT -> RIGHT: stations 1A..1F at
x = 0, 5400 ... 27,000.

Stations (ctx.st(1, k), k = 0..5 in visiting order):
    A k=0  lines 1-5    FRAME 0, the hook: 5 YEARS / OR 20? (left; OR 20? marigold) over UNTIL BUYING BEATS RENTING;
                        right: two terracotta house blocks with their prices, $421,900 (MEDIAN PRICE · OCT 2026) and
                        $322,992 (12 × A YEAR'S RENT), each over a chalked run of year stitches on ONE scale (20 and 5)
                        and its ≈ YEARS label. All on screen at t = 0 (fade_in 0). The 20 stitches sew in on "twenty",
                        the 5 on "five"; a marigold thread loop round both prices on "biggest" + THE BIGGEST NUMBER ·
                        CHAPTER VI (a tease); the sources row stitches in on "sourced"
    B k=1  lines 6-7    two big house blocks on one street strip, laid out pale on arrival: THE RENTER (indigo) and
                        THE BUYER (terracotta) light on "households"; RENTS on "rents", BUYS + a brass key on "buys";
                        a 30-stitch ruler YEAR 0 ... YEAR 30 sews in on "Thirty"; NET WORTH / YEAR 30 and a big
                        marigold ? between the houses on "more"
    C k=2  lines 8-11   P01 (a single-family home, a photo) left; right, THE HOUSE: $421,900 lands on "four", OCT 2026
                        SALES · HALF SOLD FOR MORE, HALF FOR LESS on "median", SOURCE: NAR on "National"; THE RENT:
                        $2,243 A MONTH (indigo) lands on "two thousand", +3.2% IN A YEAR · ZILLOW on "Zillow's"; on
                        "match" a marigold ≈ joins the two figures (DIFFERENT HOMES · A FAIR PAIR)
    D k=3  lines 12-15  THE PRICE $421,900 as one long fabric strip (laid out on arrival): its first 20 % turns
                        terracotta on "twenty" (20% DOWN, $84,380 on "eighty"), the rest is stitched as THE LOAN on
                        "borrows" ($337,520 on "three hundred", 30-YEAR FIXED on "thirty"); right: 7.28% (marigold)
                        on "seven", FREDDIE MAC · NOV 19, 2026, and two rate strips on one scale (NOV 19, 2026 7.28%,
                        NOV 2025 6.26% on "six")
    E k=4  lines 16-17  P03 (house keys on dollar bills, a photo) left; right CLOSING COSTS: a tape measure of 0-6 %
                        (laid out on arrival), its 2 %-5 % band shaded on "two to five" (USUALLY · REDFIN), a marigold
                        pin at 3% on "three" (3% · ASSUMPTION), $12,657 lands on "thirteen"
    F k=5  lines 18-20  DAY ONE, ONE BUTTON = $1,000: two grids of 98 chalk rings (THE BUYER left, THE RENTER right);
                        on "ninety" $84,380 + $12,657 = $97,037 lands and the buyer's 97 buttons sew on (84.4
                        terracotta: DOWN PAYMENT, then 12.7 go MISSING: CLOSING COSTS, GONE); on "keeps" the renter's
                        97 horn buttons, indigo on "invests" (INVESTED · 6% A YEAR · ASSUMPTION); EACH MONTH? on
                        "month"; the thread's arrow out to the right on "mortgage"
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or are static at frame 0. Nothing here may
be added after E(20) + 0.4; scene.py adds the turn (U1, J2).
"""
import kit
from kit import Txt
from engine import Item, Print

from items import (ACCENT, ACCENT_DEEP, GHOST, GONE, HORN, INDIGO, INK, MUTE, TERRA, Arrow, ButtonGrid, House, LitTxt,
                   Loop, Patch, Ring, Rule, StitchRun, Strip, draw_button)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, cam, frame, head, note, Land = ctx.add, ctx.cam, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731

    # ================================================================ A  the hook (frame 0): lines 1-5
    ax, ay = ctx.st(1, 0)
    qx = ax - 1740
    add(Txt(F.HOOK_Q[0], qx, ay - 330, 330, -1.0, align="left", track=0.03))
    add(Txt(F.HOOK_Q[1], qx, ay + 10, 330, -1.0, rgb=ACCENT_DEEP, align="left", track=0.03))
    add(Txt(F.HOOK_KICK, qx, ay + 170, 118, -1.0, align="left", track=0.05, max_w=1640))
    add(Txt("SAME RENT " + F.RENT_S + "  ·  SAME RATE " + F.RATE_S, qx, ay + 290, 92, -1.0, rgb=MUTE, align="left",
            track=0.06, max_w=1640))
    t_20, t_5, t_big, t_src = W(2, "twenty"), W(3, "five"), W(4, "biggest"), W(5, "sourced")
    add(Txt("THE BIGGEST NUMBER  ·  CHAPTER VI", qx, ay + 420, 96, t_big + 0.1, rgb=ACCENT_DEEP, align="left", track=0.06,
            max_w=1640))
    # right: the two prices, each over its years on ONE scale (one stitch = one year)
    rx = ax + 520
    pitch = 60.0                                       # one year
    rows = ((ay - 400, F.PRICE_S, "MEDIAN PRICE  ·  OCT 2026", F.BE_BASE - 1, F.BE_BASE_S, t_20),
            (ay + 200, F.PRICE_LOW_S, F.RATIO_LOW_S, F.BE_LOW, F.BE_LOW_S, t_5))
    for (yb, price, sub, n_years, years_s, t_sew) in rows:
        add(House(ax + 240, yb + 235, 400, -1.0, rgb=TERRA))
        add(Txt(price, rx, yb, 200, -1.0, align="left", track=0.02))
        add(Txt(sub, rx, yb + 100, 88, -1.0, rgb=MUTE, align="left", track=0.06))
        add(StitchRun(rx, rx + pitch * n_years, yb + 200, n_years, -1.0, sew_t=t_sew - 0.05, dur=0.15 + 0.03 * n_years,
                      width=32))
        add(LitTxt(years_s, ax + 1760, yb, 140, -1.0, t_sew, rgb=ACCENT_DEEP, dim_rgb=(196, 180, 150), align="right", track=0.04))
    assert F.BE_BASE - 1 == 20                          # the lines cross between year 20 and 21: "about twenty years"
    add(Txt("ONE STITCH = ONE YEAR", ax + 1760, ay + 200 + 220, 88, -1.0, rgb=MUTE, align="right", track=0.06))
    # on "biggest": a marigold thread loop round both prices (stage 2: a rounded loop round the whole price panel, so it
    # crosses no label: it clears MEDIAN PRICE / 12 x A YEAR'S RENT, the ≈ YEARS labels and ONE STITCH = ONE YEAR)
    add(Loop(rx - 50, ay - 620, ax + 1786, ay + 329, t_big - 0.05, radii=(110, 100, 100, 60), width=16, rgb=ACCENT,
             dur=0.5, dash=(46, 26)))
    # the sources row, stitched in on "sourced"
    src = "SOURCES:  NAR  ·  ZILLOW  ·  FREDDIE MAC  ·  ATTOM  ·  NERDWALLET  ·  REDFIN  ·  CLEVER REAL ESTATE  ·  IRS"
    add(LitTxt(src, ax, ay + 615, 88, -1.0, t_src, rgb=INK, dim_rgb=(186, 172, 146), track=0.06, max_w=3480))
    add(StitchRun(ax - 1700, ax + 1700, ay + 662, 46, -1.0, sew_t=t_src + 0.05, dur=0.6, width=14, chalk=False))
    add(Txt("EVERY FIGURE CARRIES ITS DATE  ·  " + F.MODEL_NOTE, ax, ay + 735, 84, -1.0, rgb=MUTE, track=0.05, max_w=3480))
    # camera: a tight, nearly still hold at frame 0 (the thumbnail's frame); the lamp walks question -> 20 -> 5 -> loop
    zt = 0.975
    frame(0.0, ax - 6, ay - 10, 3500, 1500, zoom=zt, rot=-0.1, strength=0.22, radius=3300)
    frame(0.8, ax - 6, ay - 10, 3500, 1500, zoom=zt * 0.999, rot=-0.1, strength=0.22, radius=3300)
    frame(t_20 + 0.2, ax - 4, ay - 8, 3500, 1500, zoom=zt * 0.997, rot=-0.06, strength=0.24, radius=3000,
          light=(ax + 900, ay - 250))
    frame(t_5 + 0.2, ax - 2, ay - 6, 3500, 1500, zoom=zt * 0.995, rot=-0.03, strength=0.24, radius=3000,
          light=(ax + 800, ay + 250))
    frame(t_big + 0.3, ax, ay - 4, 3500, 1500, zoom=zt * 0.992, rot=0.0, strength=0.22, radius=3200, light=(ax + 300, ay))
    frame(E(5) - 0.1, ax + 25, ay + 5, SW, SH, zoom=0.94, rot=0.12, strength=0.24, radius=3000, light=(ax, ay + 300))

    # ================================================================ B  two households, one street: lines 6-7
    bx, by = ctx.st(1, 1)
    t_lay = L(6) - 0.5
    t_hh, t_rents, t_buys, t_30, t_more = W(6, "households"), W(7, "rents"), W(7, "buys"), W(7, "Thirty"), W(7, "more")
    hw = 760
    hxr, hxb = bx - 1020, bx + 1020
    base = by + 200
    add(Strip(bx - 1780, base, bx + 1780, base + 70, t_lay, rgb=(150, 138, 120), dur=0.01, print_=False))
    add(House(hxr, base, hw, t_lay, rgb=INDIGO, lit_t=t_rents, sfx=True))
    add(House(hxb, base, hw, t_lay, rgb=TERRA, lit_t=t_buys, key=True, key_t=t_buys + 0.1, sfx=True))
    head("ONE STREET  ·  TWO HOUSEHOLDS", bx, by - 620, t_lay, align="center")
    add(LitTxt(F.RENTER, hxr, base + 220, 140, t_lay, t_hh, rgb=INDIGO, track=0.05))
    add(LitTxt(F.BUYER, hxb, base + 220, 140, t_lay, t_hh + 0.15, rgb=TERRA, track=0.05))
    add(LitTxt("RENTS", hxr, base + 330, 104, t_lay, t_rents, rgb=INK, track=0.12))
    add(LitTxt("BUYS", hxb, base + 330, 104, t_lay, t_buys, rgb=INK, track=0.12))
    # the 30-year ruler: one stitch a year, sewn on "Thirty"
    ry_ = by + 650
    sr = add(StitchRun(bx - 1500, bx + 1500, ry_, 30, t_lay, sew_t=t_30 - 0.05, dur=0.9, width=24))
    add(Txt("YEAR 0", bx - 1560, ry_ + 28, 84, t_lay, rgb=MUTE, align="right", track=0.06))
    add(Txt("YEAR 30", bx + 1560, ry_ + 28, 84, t_lay, rgb=MUTE, align="left", track=0.06))
    # between the houses: who has more after 30 years?
    add(LitTxt("NET WORTH", bx, by - 330, 104, t_lay, t_30 + 0.3, rgb=INK, track=0.08))
    add(LitTxt("IN YEAR 30", bx, by - 225, 92, t_lay, t_30 + 0.3, rgb=MUTE, track=0.08))
    add(Txt("?", bx, by + 120, 460, t_more - 0.05, rgb=ACCENT_DEEP))
    frame(L(6) + 0.45, bx + 10, by, SW, SH, rot=0.1, strength=0.28, light=(bx, by - 100), radius=2900)
    frame(t_hh + 0.3, bx + 15, by + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(bx, by - 50), radius=2800)
    frame(L(7) + 0.3, bx + 20, by + 5, SW, SH, zoom=Z * 1.02, rot=-0.05, strength=0.28, light=(hxr + 300, by), radius=2700)
    frame(t_30 + 0.2, bx + 25, by + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.28, light=(bx, by + 300), radius=2800)
    frame(E(7) - 0.1, bx + 30, by + 10, SW, SH, zoom=Z * 1.035, rot=-0.14, strength=0.28, light=(bx, by), radius=2800)

    # ================================================================ C  the house and the rent: lines 8-11
    cx, cy = ctx.st(1, 2)
    t_lay = L(8) - 0.5
    pw = 1220
    ph = pw * 768 / 1024
    px_, py_ = cx - 1780 + 60 + pw / 2, cy - 110
    add(Patch(px_, py_, pw, ph, t_lay, rot=-0.8, pad=55))
    add(Print("P01", px_, py_, pw, rot=-0.8, t_in=t_lay, border=0.0, pin=False))
    note("PHOTO: A DETACHED HOUSE (ILLUSTRATIVE)", cx - 1740, cy + 560, t_lay, align="left", max_w=1300)
    t_4, t_med, t_oct, t_nar = W(8, "four"), W(9, "median"), W(9, "October"), W(9, "National")
    t_2k, t_zil, t_match = W(10, "two thousand"), W(10, "Zillow"), W(11, "match")
    vx = cx - 300
    head("THE HOUSE", vx, cy - 620, t_lay, align="left")
    add(Land(vx, cy - 350, 250, F.PRICE, t_4 - 0.02, fmt=lambda v: F.PRICE_S, align="left", spin_from=t_lay))
    add(LitTxt("OCT 2026  ·  HALF SOLD FOR MORE, HALF FOR LESS", vx, cy - 235, 84, t_lay, t_med, rgb=INK,
               align="left", track=0.05, max_w=1500))
    add(LitTxt("SOURCE: NAR  ·  NOV 12, 2026", vx, cy - 140, 84, t_lay, t_nar, rgb=MUTE, align="left", track=0.05,
               max_w=1500))
    head("THE RENT", vx, cy + 30, t_lay, align="left")
    add(Land(vx, cy + 300, 250, F.RENT, t_2k - 0.02, fmt=lambda v: F.RENT_S, align="left", rgb=INDIGO, spin_from=t_lay))
    add(LitTxt("A MONTH", vx + tw(F.RENT_S, 250, 0.04) + 50, cy + 290, 120, t_lay, t_2k + 0.1, rgb=INDIGO, align="left",
               track=0.05))
    add(LitTxt(F.RENT_YOY_S + "  ·  ZILLOW RENT INDEX  ·  OCT 2026", vx, cy + 415, 84, t_lay, t_zil, rgb=MUTE,
               align="left", track=0.05, max_w=1500))
    # the two homes (the buyer's price, the renter's rent); on "match" a marigold approx sign joins them
    mx = cx + 1500
    add(House(mx, cy - 170, 400, t_lay, rgb=TERRA, lit_t=t_4))
    add(House(mx, cy + 430, 400, t_lay, rgb=INDIGO, lit_t=t_2k))
    add(Txt("≈", mx, cy + 10, 210, t_match - 0.02, rgb=ACCENT_DEEP))
    add(Txt("DIFFERENT HOMES  ·  A FAIR PAIR", vx, cy + 560, 92, t_match + 0.05, rgb=ACCENT_DEEP, align="left", track=0.06,
            max_w=2050))
    frame(L(8) + 0.45, cx + 10, cy, SW, SH, rot=0.1, strength=0.28, light=(cx + 300, cy - 250), radius=2600)
    frame(t_4 + 0.3, cx + 15, cy + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(cx + 200, cy - 250), radius=2500)
    frame(L(9) + 0.3, cx + 20, cy + 5, SW, SH, zoom=Z * 1.02, rot=-0.05, strength=0.28, light=(cx - 700, cy - 100), radius=2700)
    frame(L(10) + 0.3, cx + 25, cy + 10, SW, SH, zoom=Z * 1.028, rot=-0.1, strength=0.28, light=(cx + 300, cy + 250), radius=2600)
    frame(t_match + 0.1, cx + 30, cy + 10, SW, SH, zoom=Z * 1.035, rot=-0.14, strength=0.28, light=(cx + 600, cy), radius=2800)
    frame(E(11) - 0.1, cx + 35, cy + 10, SW, SH, zoom=Z * 1.04, rot=-0.16, strength=0.28, light=(cx + 600, cy), radius=2800)

    # ================================================================ D  20% down, the loan, the rate: lines 12-15
    dx, dy = ctx.st(1, 3)
    t_lay = L(12) - 0.5
    t_20d, t_84, t_bor = W(12, "twenty"), W(12, "eighty"), W(13, "borrows")
    t_337, t_30y = W(13, "three hundred"), W(13, "for thirty")
    t_728, t_fm, t_626 = W(14, "seven"), W(14, "Freddie"), W(15, "six")
    sx0, sx1 = dx - 1740, dx + 640
    s_len = sx1 - sx0
    d_frac = F.DOWN
    xd = sx0 + s_len * d_frac
    head("THE PRICE  ·  " + F.PRICE_S, sx0, dy - 620, t_lay, align="left")
    add(Strip(sx0, dy - 470, sx1, dy - 140, t_lay, rgb=(196, 182, 156), dur=0.01,
              parts=[(0.0, d_frac, TERRA, t_20d - 0.05), (d_frac, 1.0, (104, 96, 88), t_bor - 0.05)], sfx=True))
    add(Rule((xd, dy - 520), (xd, dy - 90), t_lay, dur=0.01, width=10, rgb=GHOST, dash=(22, 16)))
    add(LitTxt("20% DOWN", sx0, dy + 40, 120, t_lay, t_20d, rgb=TERRA, align="left", track=0.05))
    add(Land(sx0, dy + 280, 220, F.down, t_84 - 0.02, fmt=lambda v: F.DOWN_S, align="left", rgb=TERRA, spin_from=t_lay))
    lx_ = max(xd + 160, sx0 + tw(F.DOWN_S, 220, 0.03) + 130)
    add(LitTxt("THE LOAN", lx_, dy + 40, 120, t_lay, t_bor, rgb=INK, align="left", track=0.05))
    add(Land(lx_, dy + 280, 220, F.loan, t_337 - 0.02, fmt=lambda v: F.LOAN_S, align="left", spin_from=t_lay))
    add(LitTxt("30-YEAR FIXED  ·  BORROWED", lx_, dy + 400, 96, t_lay, t_30y, rgb=MUTE, align="left", track=0.06))
    note("AN EXAMPLE  ·  20% DOWN IS THIS FILM'S ASSUMPTION  ·  NO PMI", sx0, dy + 640, t_lay, align="left", max_w=2380)
    # right: the rate
    rx0, rx1 = dx + 900, dx + 1760
    add(Land(rx1, dy - 330, 250, F.RATE * 100, t_728 - 0.02, fmt=lambda v: F.RATE_S, align="right", rgb=ACCENT_DEEP,
             spin_from=t_lay))
    add(LitTxt("FREDDIE MAC  ·  30-YEAR FIXED", rx1, dy - 220, 84, t_lay, t_fm, rgb=INK, align="right", track=0.05))
    add(LitTxt("WEEKLY AVERAGE  ·  NOV 19, 2026", rx1, dy - 130, 84, t_lay, t_fm + 0.1, rgb=MUTE, align="right", track=0.05))
    scale = (rx1 - rx0) / 0.08                           # 0 .. 8 % on one honest scale
    add(Txt("NOV 19, 2026  ·  " + F.RATE_S, rx0, dy + 40, 84, t_lay, rgb=MUTE, align="left", track=0.05))
    add(Strip(rx0, dy + 70, rx0 + scale * F.RATE, dy + 170, t_728 - 0.02, rgb=ACCENT, dur=0.45, print_=True))
    add(Strip(rx0, dy + 70, rx0 + scale * F.RATE, dy + 170, t_lay, ghost=True))
    add(LitTxt(F.D_RATE_YR_AGO + "  ·  " + F.RATE_YR_AGO_S, rx0, dy + 300, 84, t_lay, t_626, rgb=INK, align="left", track=0.05))
    add(Strip(rx0, dy + 330, rx0 + scale * F.RATE_YR_AGO, dy + 430, t_626 - 0.02, rgb=(176, 164, 140), dur=0.45))
    add(Strip(rx0, dy + 330, rx0 + scale * F.RATE_YR_AGO, dy + 430, t_lay, ghost=True))
    note("ONE SCALE, 0–8%", rx0, dy + 540, t_lay, align="left")
    frame(L(12) + 0.45, dx + 10, dy, SW, SH, rot=0.1, strength=0.28, light=(dx - 700, dy - 200), radius=2600)
    frame(t_84 + 0.2, dx + 15, dy + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(dx - 1100, dy), radius=2500)
    frame(L(13) + 0.3, dx + 20, dy + 5, SW, SH, zoom=Z * 1.02, rot=-0.05, strength=0.28, light=(dx - 300, dy), radius=2600)
    frame(L(14) + 0.3, dx + 25, dy + 10, SW, SH, zoom=Z * 1.028, rot=-0.1, strength=0.28, light=(dx + 1300, dy - 200), radius=2500)
    frame(t_626 + 0.2, dx + 30, dy + 10, SW, SH, zoom=Z * 1.035, rot=-0.14, strength=0.28, light=(dx + 1300, dy + 200), radius=2500)
    frame(E(15) - 0.1, dx + 35, dy + 10, SW, SH, zoom=Z * 1.04, rot=-0.16, strength=0.28, light=(dx + 800, dy + 100), radius=2800)

    # ================================================================ E  closing costs: lines 16-17
    ex, ey = ctx.st(1, 4)
    t_lay = L(16) - 0.5
    t_cl, t_rf, t_25 = W(16, "closing"), W(16, "Redfin"), W(16, "two to five")
    t_3, t_13 = W(17, "three"), W(17, "thirteen")
    pw = 1220
    ph = pw * 768 / 1024
    px_, py_ = ex - 1780 + 60 + pw / 2, ey - 110
    add(Patch(px_, py_, pw, ph, t_lay, rot=0.8, pad=55))
    add(Print("P03", px_, py_, pw, rot=0.8, t_in=t_lay, border=0.0, pin=False))
    note("PHOTO: HOUSE KEYS ON DOLLAR BILLS (ILLUSTRATIVE)", ex - 1740, ey + 560, t_lay, align="left", max_w=1300)
    tx0, tx1 = ex - 260, ex + 1700
    per = (tx1 - tx0) / 6.0                              # one percent of the price
    head("CLOSING COSTS  ·  PAID TO BUY", tx0, ey - 620, t_lay, align="left")
    ty = ey - 300
    # the tape measure: a linen tape 0-6 %, laid out on arrival
    add(Strip(tx0 - 40, ty - 60, tx1 + 40, ty + 60, t_lay, rgb=(232, 214, 160), dur=0.01, print_=False))
    for k in range(7):
        xk = tx0 + per * k
        add(Rule((xk, ty - 60), (xk, ty + 10), t_lay, dur=0.01, width=10, rgb=INK))
        add(Txt(f"{k}%", xk, ty + 150, 96, t_lay, rgb=INK, track=0.02))
        if k < 6:
            for j in range(1, 4):
                xj = xk + per * j / 4
                add(Rule((xj, ty - 60), (xj, ty - 25), t_lay, dur=0.01, width=6, rgb=MUTE))
    add(Strip(tx0 + per * 2, ty - 60, tx0 + per * 5, ty + 60, t_25 - 0.05, rgb=(222, 168, 90), dur=0.5, print_=True,
              alpha=0.55, z=23))
    add(Txt("USUALLY: " + F.CLOSE_RANGE_S + "  ·  REDFIN", tx0 + per * 3.5, ty - 110, 100, t_25 + 0.1, rgb=INK, track=0.05))
    # the marigold pin at 3 %
    x3 = tx0 + per * 3
    add(Rule((x3, ty - 80), (x3, ty + 200), t_3 - 0.05, dur=0.25, width=16, rgb=ACCENT))
    add(Txt("3%  ·  ASSUMPTION", x3, ty + 300, 110, t_3 + 0.05, rgb=ACCENT_DEEP, track=0.05))
    add(Land(tx0, ey + 330, 240, F.closing, t_13 - 0.02, fmt=lambda v: F.CLOSE_S, align="left", spin_from=t_lay))
    add(LitTxt("= 3% × " + F.PRICE_S, tx0 + tw(F.CLOSE_S, 240, 0.04) + 70, ey + 310, 110, t_lay, t_13 + 0.1, rgb=INK,
               align="left", track=0.05))
    note(F.SRC_RF, tx0, ey + 640, t_lay, align="left", max_w=1960)
    frame(L(16) + 0.45, ex + 10, ey, SW, SH, rot=0.1, strength=0.28, light=(ex + 600, ey - 250), radius=2600)
    frame(t_25 + 0.2, ex + 15, ey + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.28, light=(ex + 700, ey - 250), radius=2500)
    frame(L(17) + 0.3, ex + 20, ey + 5, SW, SH, zoom=Z * 1.025, rot=-0.05, strength=0.28, light=(ex + 600, ey + 100), radius=2500)
    frame(E(17) - 0.1, ex + 30, ey + 10, SW, SH, zoom=Z * 1.035, rot=-0.12, strength=0.28, light=(ex + 500, ey + 200), radius=2700)

    # ================================================================ F  day one: 97 buttons: lines 18-20
    fx, fy = ctx.st(1, 5)
    t_lay = L(18) - 0.5
    t_97, t_keep, t_inv = W(18, "ninety"), W(19, "keeps"), W(19, "invests")
    t_month, t_mort = W(20, "each month"), W(20, "mortgage")
    d, gap = 86, 20
    gw = 10 * d + 9 * gap
    gy = fy - 470
    gxb, gxr = fx - 1740, fx + 1740 - gw
    tot = F.CASH_BTN
    add(LitTxt(F.BUYER, gxb, fy - 560, 120, t_lay, t_97, rgb=TERRA, align="left", track=0.05))
    add(LitTxt(F.RENTER, gxr + gw, fy - 560, 120, t_lay, t_keep, rgb=INDIGO, align="right", track=0.05))
    add(ButtonGrid(gxb, gy, 10, d, t_lay, tot, gap=gap,
                   fills=[(t_lay, 0, tot, "ghost", 0.0), (t_97 - 0.05, 0, tot, "horn", 0.55),
                          (t_97 + 0.9, 0, F.DOWN_BTN, "buyer", 0.45), (t_97 + 1.45, F.DOWN_BTN, tot, "missing", 0.3)]))
    add(ButtonGrid(gxr, gy, 10, d, t_lay, tot, gap=gap,
                   fills=[(t_lay, 0, tot, "ghost", 0.0), (t_keep - 0.05, 0, tot, "horn", 0.55),
                          (t_inv - 0.05, 0, tot, "renter", 0.5)]))
    add(LitTxt("84.4 IN THE HOUSE  ·  12.7 GONE", gxb, fy + 650, 84, t_lay, t_97 + 1.5, rgb=INK, align="left", track=0.05))
    add(LitTxt("INVESTED  ·  6% A YEAR, ASSUMED", gxr + gw, fy + 650, 84, t_lay, t_inv, rgb=INDIGO, align="right", track=0.05))
    # the middle: the unit and the sum
    mx = fx
    add(_Button(mx - 330, fy - 600, 96, t_lay))
    add(Txt("= $1,000", mx - 210, fy - 525, 104, t_lay, rgb=INK, align="left", track=0.04))
    add(LitTxt(F.DOWN_S, mx, fy - 330, 130, t_lay, t_97 + 0.9, rgb=TERRA, track=0.03))
    add(LitTxt("DOWN PAYMENT", mx, fy - 240, 84, t_lay, t_97 + 0.9, rgb=INK, track=0.06))
    add(LitTxt("+ " + F.CLOSE_S, mx, fy - 100, 130, t_lay, t_97 + 1.45, rgb=(120, 112, 104), track=0.03))
    add(LitTxt("CLOSING COSTS  ·  GONE", mx, fy - 10, 84, t_lay, t_97 + 1.45, rgb=INK, track=0.06))
    add(Rule((mx - 330, fy + 50), (mx + 330, fy + 50), t_lay, dur=0.01, width=8, rgb=GHOST))
    add(Land(mx, fy + 260, 190, F.cash, t_97 - 0.02, fmt=lambda v: "= " + F.CASH_S, spin_from=t_lay))
    add(LitTxt("DAY-ONE CASH", mx, fy + 360, 84, t_lay, t_97 + 0.1, rgb=INK, track=0.06))
    add(Txt("EACH MONTH?", mx, fy + 560, 130, t_month - 0.05, rgb=ACCENT_DEEP, track=0.05))
    vx_, vy_ = ctx.along(1, 5)
    add(Arrow((fx + 1500, fy + 760), (fx + 1500 + vx_ * 560, fy + 760), t_mort + 0.05, dur=0.45, width=20, head=85,
              rgb=ACCENT, sfx=True))
    frame(L(18) + 0.45, fx + 10, fy, SW, SH, rot=0.1, strength=0.28, light=(fx, fy - 100), radius=2900)
    frame(t_97 + 0.3, fx + 15, fy + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(fx - 600, fy), radius=2700)
    frame(L(19) + 0.3, fx + 20, fy + 5, SW, SH, zoom=Z * 1.02, rot=-0.05, strength=0.28, light=(fx + 600, fy), radius=2700)
    frame(L(20) + 0.2, fx + 25, fy + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.28, light=(fx, fy + 300), radius=2800)
    # last key 0.15 s BEFORE the line ends: the camera follows the thread out into the turn
    frame(E(20) - 0.15, fx + 60, fy + 20, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.28, light=(fx + 900, fy + 300), radius=2900)


class _Button(Item):
    """One horn button drawn at (x, y) (top-left), diameter d: the unit's legend."""
    z = 30

    def __init__(self, x, y, d, t_in):
        super().__init__(t_in, None, None, False)
        self.x, self.y, self.d = x, y, d

    def bounds(self, res):
        import skia
        return skia.Rect.MakeXYWH(self.x - 50, self.y - 50, self.d + 100, self.d + 100)

    def draw(self, c, res, t):
        draw_button(c, self.x, self.y, self.d, "horn", self.fade(t))
