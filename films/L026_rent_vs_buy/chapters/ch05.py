"""Chapter 5  V · THIRTY YEARS  (lines 72-85).  Row 5 (y = 10,800), travelled LEFT -> RIGHT: stations 5A..5F at
x = 0, 5,400 ... 27,000 (A next to J5; the arrow out points RIGHT to U5).

THE RACE is ONE chart sewn across the whole row (items.RaceThreads): two embroidery threads, one stitch a year, year j
at x = 720 j (year 0 at 5A's centre, year 30 at 5E's centre), sewn as the camera travels (the gutters between the
blocks carry the threads over the patchwork). The RENTER's thread (indigo) is kept LEVEL; the BUYER's (terracotta)
sits below it by the renter's lead, crosses it at ≈ year 20 and climbs above it: the distance between the two threads
is the gap in net worth (if each cashed out), on ONE scale (6 world px = $1,000) everywhere. F.LEAD_Y.

Stations (ctx.st(5, k), k = 0..5 in visiting order):
    A k=0  lines 72-74  THE RACE · NET WORTH IF EACH CASHED OUT: a legend (TWO THREADS · ONE SCALE: THE RENTER · KEPT LEVEL /
                        THE BUYER · ABOVE IT = AHEAD) lit on line 72; DAY ONE as two button grids (1F's callback): the
                        renter's 97 indigo on "Day one", $97K on "cash"; the buyer's 59.1 terracotta on "buyer", $59K
                        (IF SOLD AT ONCE) on "behind", the other 38 go missing on "fees" (12.7 to buy + 25.3 to sell at
                        once); a marigold bracket between the two thread knots and $38K (THE FEES); the race starts to
                        sew after "fees"
    B k=1  lines 75-76  THE RENTER'S LEAD: the threads sewn to year 5 on "five", a bracket at year 5, 42.9 indigo buttons and
                        +$43K on "forty-three" (NET WORTH $184K VS $141K); sewn to year 10 on "ten", +$41K on "forty-one"
                        ($282K VS $241K)
    C k=2  lines 77-78  WHY THE BUYER CATCHES UP: years 12-18 sewn slowly with a dashed GAP bracket riding behind the head;
                        four sampler patches (years 10-20) lit on their words: RENT +3% A YEAR (bars rise, "Rent"), THE
                        PAYMENT $2,309 · FIXED (flat bars, "mortgage" / "doesn't"), PRINCIPAL (split patches, "pays"),
                        THE HOUSE'S VALUE +3% A YEAR (bars rise, "growing")
    D k=3  lines 79-80  THE CROSSING: sewn to year 20 on "twenty", ≈ YEAR 20 lands; a marigold cross-stitch X where the
                        threads cross on "cross" (THE THREADS CROSS); year 20 a month: RENT $3,933 on "rent", OWNING $3,855
                        on "owning" (one scale; the rent's overhang ringed); BUYER AHEAD on "pulls" as the buyer's thread
                        climbs to year 25
    E k=4  lines 81-82  YEAR 30: sewn to 30 on "thirty"; the buyer's house: LOAN: $0 OWED on "paid off"; a bracket on
                        "ahead" and +$126K on "twenty-six" (BUYER AHEAD); right: NET WORTH IN YEAR 30 (1B's question):
                        THE BUYER $1.03M on "one point", THE RENTER $908K on "nine", two strips on one scale
    F k=5  lines 83-85  THE CATCH: the renter's pocket fills with indigo buttons from "invests", ONLY IF INVESTED on
                        "only"; on "don't" they are lifted out (IF SPENT INSTEAD, an illustration); the buyer's pocket
                        fills on "mortgage", FORCED SAVING on "forces", the pocket sewn shut on "save"; A CHOICE on
                        "Renting"; a big ? on "deal"; THE BIGGEST NUMBER · CHAPTER VI (1A's tease) on "number"; the arrow
                        out RIGHT on "does"
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or are static. Nothing here may be added after
E(85) + 0.4; scene.py adds the turn (U5, J6).
"""
import kit
from kit import Txt

from items import (ACCENT, ACCENT_DEEP, GHOST, GONE, INDIGO, INK, MUTE, TERRA, TERRA_HI, Arrow, ButtonDrop, ButtonGrid,
                   HeadGap, House, LitTxt, Loop, Piece, Ping, Pocket, RaceThreads, Rule, Sampler, SewnCurve, SplitColumns,
                   VBracket, XStitch, YearBars)

PX_YEAR = 720.0            # world px per year along the row (year 0 at 5A's centre, year 30 at 5E's centre)
K_GAP = 6.0 / 1000         # world px per $ of the gap between the threads
LEVEL = 261.0              # the renter's level thread: this far below the row's centre line


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note, Land = ctx.add, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731
    CREAM = (242, 234, 216)

    ax, ay = ctx.st(5, 0)
    assert ctx.st(5, 4)[0] - ax == 30 * PX_YEAR
    y_r = ay + LEVEL
    keys = [(W(74, "fees") + 0.15, 0.0), (W(75, "five"), 5.0), (W(76, "ten"), 10.0), (E(76) - 0.1, 10.0),
            (L(77) + 0.45, 12.4), (E(78) - 0.5, 17.6), (W(79, "twenty"), 20.0), (W(79, "cross"), 20.35),
            (E(80) - 0.2, 25.3), (W(81, "thirty"), 30.0)]
    race = add(RaceThreads(ax, PX_YEAR, y_r, K_GAP, F.LEAD_Y, L(72) - 0.6, keys, width=26))
    yb = race.yb                                         # the buyer's thread y at a year

    # ================================================================ A  the race; day one: lines 72-74
    t_lay = L(72) - 0.6                                  # 5A is 5,400 px from J5: not in the J hold
    t_ahead = W(72, "ahead")
    t_day, t_rntr, t_cash = W(73, "Day"), W(73, "renter"), W(73, "cash")
    t_buyr, t_behind, t_fees = W(74, "buyer"), W(74, "behind"), W(74, "fees")
    head("THE RACE  ·  NET WORTH IF EACH CASHED OUT", ax - 1740, ay - 620, t_lay, align="left")
    d_, g_ = 46, 10
    gw = 10 * d_ + 9 * g_
    gxr, gxb, gy0 = ax - 1740, ax - 1080, ay - 420
    tot = F.CASH_BTN
    add(LitTxt(F.RENTER, gxr, ay - 460, 96, t_lay, t_rntr, rgb=INDIGO, align="left", track=0.06))
    add(LitTxt(F.BUYER, gxb, ay - 460, 96, t_lay, t_buyr, rgb=TERRA, align="left", track=0.06))
    add(ButtonGrid(gxr, gy0, 10, d_, t_lay, tot, gap=g_,
                   fills=[(t_lay, 0, tot, "ghost", 0.0), (t_day - 0.05, 0, tot, "renter", 0.5)]))
    b_keep = F.NW0_B_BTN
    add(ButtonGrid(gxb, gy0, 10, d_, t_lay, tot, gap=g_,
                   fills=[(t_lay, 0, tot, "ghost", 0.0), (t_buyr - 0.05, 0, b_keep, "buyer", 0.45),
                          (t_fees - 0.05, b_keep, tot, "gone", 0.3)]))
    add(Land(gxr, ay + 300, 170, F.NW[0][1], t_cash - 0.02, fmt=lambda v: F.NW0_R_K, align="left", rgb=INDIGO,
             spin_from=t_lay))
    add(LitTxt("INVESTED", gxr, ay + 390, 84, t_lay, t_cash + 0.1, rgb=INK, align="left", track=0.05))
    add(Land(gxb, ay + 300, 170, F.NW[0][0], t_behind - 0.02, fmt=lambda v: F.NW0_B_K, align="left", rgb=TERRA,
             spin_from=t_lay))
    add(LitTxt("IF SOLD AT ONCE", gxb, ay + 390, 84, t_lay, t_behind + 0.1, rgb=INK, align="left", track=0.05))
    # the bracket between the two knots at year 0: the fees
    add(VBracket(ax - 60, y_r + 18, yb(0) - 18, t_behind + 0.1, tick=46, side=1))
    add(Land(ax - 130, ay + 425, 150, F.GAP0, t_behind + 0.1, fmt=lambda v: F.GAP0_S, align="right", rgb=ACCENT_DEEP,
             spin_from=t_lay))
    add(LitTxt("THE FEES", ax - 130, ay + 515, 84, t_lay, t_fees + 0.05, rgb=INK, align="right", track=0.08))
    add(Txt("YEAR 0", ax + 50, y_r - 70, 84, t_lay, rgb=MUTE, align="left", track=0.06))
    # the legend: two threads, one scale
    lx = ax + 140
    add(Txt("TWO THREADS  ·  ONE SCALE", lx, ay - 460, 96, t_lay, rgb=MUTE, align="left", track=0.1))
    add(SewnCurve([(lx, ay - 320), (lx + 420, ay - 320)], t_lay, sew_t=L(72) + 0.7, dur=0.4, rgb=INDIGO, width=26,
                  needle=False, sfx=False))
    add(LitTxt("THE RENTER  ·  KEPT LEVEL", lx + 500, ay - 285, 100, t_lay, L(72) + 0.8, rgb=INDIGO, align="left",
               track=0.05))
    add(SewnCurve([(lx, ay - 150), (lx + 420, ay - 150)], t_lay, sew_t=t_ahead + 0.6, dur=0.4, rgb=TERRA, width=26,
                  needle=False, sfx=False))
    add(LitTxt("THE BUYER  ·  ABOVE IT = AHEAD", lx + 500, ay - 115, 100, t_lay, t_ahead + 0.7, rgb=TERRA, align="left",
               track=0.05))
    add(LitTxt("THE DISTANCE BETWEEN THEM = THE GAP IN NET WORTH, TO SCALE", lx, ay + 20, 84, t_lay, t_ahead + 1.4,
               rgb=INK, align="left", track=0.05, max_w=ax + 1740 - lx))
    note("THIS FILM'S MODEL  ·  AN EXAMPLE, NOT A FORECAST  ·  NET WORTH = WHAT EACH WOULD KEEP AFTER SELLING COSTS AND TAX",
         ax, ay + 700, t_lay, max_w=3480)
    frame(L(72) + 0.5, ax + 10, ay, SW, SH, rot=0.1, strength=0.28, light=(ax + 800, ay - 250), radius=2800)
    frame(L(73) + 0.2, ax + 15, ay + 4, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(ax - 1300, ay - 150),
          radius=2700)
    frame(L(74) + 0.25, ax + 22, ay + 6, SW, SH, zoom=Z * 1.024, rot=-0.02, strength=0.28, light=(ax - 700, ay),
          radius=2700)
    frame(E(74) - 0.1, ax + 30, ay + 10, SW, SH, zoom=Z * 1.034, rot=-0.1, strength=0.28, light=(ax - 200, ay + 200),
          radius=2900)

    # ================================================================ B  the renter's lead at 5 and 10: lines 75-76
    bx, by = ctx.st(5, 1)
    t_lay = L(75) - 0.5
    t_5, t_43, t_10, t_41 = W(75, "five"), W(75, "forty-three"), W(76, "ten"), W(76, "forty-one")
    head("THE RENTER'S LEAD  ·  ONE BUTTON = $1,000", bx - 1740, by - 620, t_lay, align="left")
    d_, g_ = 60, 12
    gw = 9 * d_ + 8 * g_
    x5, x10 = ax + 5 * PX_YEAR, ax + 10 * PX_YEAR
    for (xg, nb, t_y, t_v, ylab, vs, nw, side) in (
            (bx - 1700, F.GAP5_BTN, t_5, t_43, "YEAR 5", F.GAP5_S, F.NW5_S, 1),
            (bx + 1700 - gw, F.GAP10_BTN, t_10, t_41, "YEAR 10", F.GAP10_S, F.NW10_S, -1)):
        add(ButtonGrid(xg, by - 470, 9, d_, t_lay, nb, gap=g_,
                       fills=[(t_lay, 0, nb, "ghost", 0.0), (t_v - 0.3, 0, nb, "renter", 0.4)]))
        tx_ = xg + gw + 80 if side > 0 else xg - 80
        al = "left" if side > 0 else "right"
        add(LitTxt(ylab, tx_, by - 400, 110, t_lay, t_y, rgb=INK, align=al, track=0.06))
        add(Land(tx_, by - 190, 230, nb, t_v - 0.02, fmt=lambda v, s_=vs: "+" + s_, align=al, rgb=INDIGO, spin_from=t_lay))
        add(LitTxt("NET WORTH " + nw[0] + " VS " + nw[1], tx_, by - 95, 84, t_lay, t_v + 0.2, rgb=MUTE, align=al,
                   track=0.05))
        xb = x5 if side > 0 else x10
        add(Rule((xb + 12 * side, by - 110), (xb + 12 * side, y_r - 40), t_v - 0.1, dur=0.4, width=10, rgb=ACCENT,
                 dash=(22, 16)))
        add(VBracket(xb, y_r + 18, yb(5 if side > 0 else 10) - 18, t_v - 0.1, tick=46, side=side))
    note("THE RENTER'S LEAD = THE RENTER'S NET WORTH MINUS THE BUYER'S, IF EACH CASHED OUT  ·  THIS FILM'S MODEL", bx,
         by + 700, t_lay, max_w=3480)
    frame(L(75) + 0.45, bx + 10, by, SW, SH, rot=0.1, strength=0.28, light=(bx - 1000, by - 100), radius=2800)
    frame(t_43 + 0.3, bx + 15, by + 4, SW, SH, zoom=Z * 1.014, rot=0.05, strength=0.28, light=(bx - 900, by),
          radius=2700)
    frame(L(76) + 0.2, bx + 22, by + 6, SW, SH, zoom=Z * 1.026, rot=-0.02, strength=0.28, light=(bx + 900, by - 100),
          radius=2700)
    frame(E(76) - 0.1, bx + 30, by + 10, SW, SH, zoom=Z * 1.036, rot=-0.1, strength=0.28, light=(bx + 900, by + 100),
          radius=2900)

    # ================================================================ C  why the buyer catches up: lines 77-78
    cx, cy = ctx.st(5, 2)
    t_lay = L(77) - 0.5
    t_rent, t_mort, t_dnt = W(77, "Rent"), W(77, "mortgage"), W(77, "doesn't")
    t_pays, t_grow = W(78, "pays"), W(78, "growing")
    head("WHY THE BUYER CATCHES UP", cx - 1740, cy - 620, t_lay, align="left")
    add(HeadGap(race, L(77) + 0.45, E(78) - 0.05, 12.6, 17.6, lag=0.55, label="GAP"))
    add(Txt("YEAR 15", cx, y_r - 70, 84, t_lay, rgb=MUTE, track=0.06))
    sw_, sh_ = 800, 560
    yrs = list(range(10, 21))                             # years 10 .. 20 in each patch
    pitch, bw = 56, 38
    base = cy + 10
    kb = 0.06                                            # $ a month -> px, patches 1 and 2 (one scale)
    for i in range(4):
        sx = cx - 1740 + sw_ / 2 + i * 880
        add(Sampler(sx, cy - 190, sw_, 600, t_lay))
    titles = [("RENT", INDIGO, F.GROWTH_S + " A YEAR", t_rent), ("THE PAYMENT", TERRA, F.PMT_S + "  ·  FIXED", t_mort),
              ("PRINCIPAL", TERRA, "A BIGGER SHARE EACH YEAR", t_pays), ("THE HOUSE'S VALUE", TERRA, F.GROWTH_S + " A YEAR", t_grow)]
    for i, (tt, rgb, sub, t_w) in enumerate(titles):
        sx = cx - 1740 + sw_ / 2 + i * 880
        add(LitTxt(tt, sx, cy - 360, 92, t_lay, t_w - 0.05, rgb=rgb, track=0.05, max_w=sw_ - 140))
        add(LitTxt(sub, sx, cy + 30, 84, t_lay, (t_dnt if i == 1 else t_w) + 0.15, rgb=ACCENT_DEEP if i != 2 else INK,
                   track=0.05, max_w=sw_ - 120))
    x0s = [cx - 1740 + i * 880 + (sw_ - (len(yrs) - 1) * pitch - bw) / 2 for i in range(4)]
    base = cy - 70
    add(YearBars(x0s[0], base, pitch, bw, [F.RENT_Y[y - 1] * kb for y in yrs], t_lay, t_rent - 0.05, dur=0.7, rgb=INDIGO))
    add(YearBars(x0s[1], base, pitch, bw, [F.pmt * kb for _ in yrs], t_lay, t_mort - 0.05, dur=0.5, rgb=TERRA))
    add(SplitColumns(x0s[2], base - 240, base, [F.YEAR_PRIN_SHARE[y - 1] for y in yrs], pitch, bw, t_lay, t_pays - 0.05,
                     dur=0.7))
    kv = 240 / F.VALUE_Y[20]
    add(YearBars(x0s[3], base, pitch, bw, [F.VALUE_Y[y] * kv for y in yrs], t_lay, t_grow - 0.15, dur=0.4, rgb=TERRA_HI))
    note("BARS: YEARS 10 TO 20  ·  RENT AND PAYMENT ON ONE SCALE  ·  " + F.GROWTH_S + " A YEAR: THIS FILM'S ASSUMPTION  ·  "
         "PRINCIPAL: THE SAME LOAN'S SCHEDULE", cx, cy + 700, t_lay, max_w=3480)
    frame(L(77) + 0.45, cx + 10, cy, SW, SH, rot=0.1, strength=0.28, light=(cx, cy + 200), radius=2900)
    frame(t_rent + 0.2, cx + 14, cy + 3, SW, SH, zoom=Z * 1.01, rot=0.06, strength=0.28, light=(cx - 1100, cy - 200),
          radius=2700)
    frame(t_mort + 0.2, cx + 18, cy + 5, SW, SH, zoom=Z * 1.018, rot=0.02, strength=0.28, light=(cx - 400, cy - 200),
          radius=2700)
    frame(L(78) + 0.4, cx + 22, cy + 6, SW, SH, zoom=Z * 1.024, rot=-0.02, strength=0.28, light=(cx + 200, cy),
          radius=2700)
    frame(t_pays + 0.2, cx + 26, cy + 8, SW, SH, zoom=Z * 1.03, rot=-0.06, strength=0.28, light=(cx + 500, cy - 200),
          radius=2700)
    frame(E(78) - 0.1, cx + 32, cy + 10, SW, SH, zoom=Z * 1.036, rot=-0.1, strength=0.28, light=(cx + 1200, cy - 100),
          radius=2900)

    # ================================================================ D  the crossing; year 20 a month: lines 79-80
    dx, dy = ctx.st(5, 3)
    t_lay = L(79) - 0.5
    t_20, t_cross = W(79, "twenty"), W(79, "cross")
    t_rent2, t_own, t_pull = W(80, "rent"), W(80, "owning"), W(80, "pulls")
    head("THE CROSSING", dx - 1740, dy - 620, t_lay, align="left")
    xc = ax + F.CROSS_X * PX_YEAR
    add(XStitch(xc, y_r, 190, t_cross - 0.05, width=36))
    add(Ping(xc, y_r, t_cross + 0.3, r=300))
    add(Land(dx - 1700, dy - 250, 220, 20, t_20 - 0.02, fmt=lambda v: F.CROSS_S, align="left", rgb=ACCENT_DEEP,
             spin_from=t_lay))
    add(LitTxt("THE THREADS CROSS", dx - 1700, dy - 120, 110, t_lay, t_cross, rgb=INK, align="left", track=0.06))
    add(Rule((xc + 70, dy - 80), (xc + 20, y_r - 120), t_cross + 0.1, dur=0.35, width=10, rgb=ACCENT, dash=(22, 16)))
    add(LitTxt("BUYER AHEAD", dx + 1740, dy - 230, 150, t_lay, t_pull - 0.05, rgb=TERRA, align="right", track=0.06))
    # year 20, a month: rent vs owning (one scale: 0.45 px = $1)
    kd = 0.45
    s0 = dx - 760
    r1, r2 = (dy + 375, dy + 455), (dy + 505, dy + 585)
    xr_, xo_ = s0 + F.ROWS[20][1] * kd, s0 + F.ROWS[20][0] * kd
    add(Piece(s0, r1[0], xr_, r1[1], t_rent2 - 0.05, rgb=INDIGO, dur=0.45, ghost_t=t_lay))
    add(Piece(s0, r2[0], xo_, r2[1], t_own - 0.05, rgb=TERRA, dur=0.45, ghost_t=t_lay))
    add(LitTxt("RENT", s0 - 40, r1[1] - 4, 110, t_lay, t_rent2, rgb=INDIGO, align="right", track=0.06))
    add(LitTxt("OWNING", s0 - 40, r2[1] - 4, 110, t_lay, t_own, rgb=TERRA, align="right", track=0.06))
    add(Txt("YEAR 20  ·  A MONTH", s0 + 40, r1[1] - 22, 84, t_rent2 + 0.4, rgb=CREAM, align="left", track=0.06))
    vx = xr_ + 50
    add(Land(vx, r1[1] - 4, 130, F.ROWS[20][1], t_rent2 - 0.02, fmt=lambda v: F.RENT20_S, align="left", rgb=INDIGO,
             spin_from=t_lay))
    add(Land(vx, r2[1] - 4, 130, F.ROWS[20][0], t_own - 0.02, fmt=lambda v: F.OWN20_S, align="left", rgb=TERRA,
             spin_from=t_lay))
    add(Loop(xo_ - 24, r1[0] - 22, xr_ + 22, r1[1] + 22, t_own + 0.35, radii=(18, 18, 18, 18), width=12, rgb=ACCENT,
             dur=0.35))
    note("OWNING = PAYMENT + TAX, INSURANCE, REPAIRS IN YEAR 20  ·  RENT " + F.RENT_S + " + 3% A YEAR  ·  THIS FILM'S MODEL",
         dx, dy + 700, t_lay, max_w=3480)
    frame(L(79) + 0.45, dx + 10, dy, SW, SH, rot=0.1, strength=0.28, light=(dx - 1300, dy), radius=2700)
    frame(t_cross + 0.3, dx + 15, dy + 4, SW, SH, zoom=Z * 1.014, rot=0.05, strength=0.28, light=(dx - 1300, dy + 100),
          radius=2600)
    frame(L(80) + 0.3, dx + 22, dy + 6, SW, SH, zoom=Z * 1.026, rot=-0.02, strength=0.28, light=(dx + 300, dy + 400),
          radius=2700)
    frame(E(80) - 0.1, dx + 30, dy + 10, SW, SH, zoom=Z * 1.036, rot=-0.1, strength=0.28, light=(dx + 1000, dy),
          radius=2900)

    # ================================================================ E  year 30: the payoff: lines 81-82
    ex, ey = ctx.st(5, 4)
    t_lay = L(81) - 0.5
    t_30, t_paid, t_ah, t_126 = W(81, "thirty"), W(81, "paid off"), W(81, "ahead"), W(81, "twenty-six")
    t_103, t_908 = W(82, "one point"), W(82, "nine")
    head("YEAR 30  ·  360 OF 360 PAYMENTS MADE", ex - 1740, ey - 620, t_lay, align="left")
    x30 = ax + 30 * PX_YEAR
    add(VBracket(x30 + 90, y_r - 18, yb(30) + 18, t_ah - 0.05, tick=50, side=-1, dur=0.5))
    add(Land(x30 - 110, ey + 80, 230, -F.LEAD_Y[30], t_126 - 0.02, fmt=lambda v: "+" + F.GAP30_S, align="right",
             rgb=ACCENT_DEEP, spin_from=t_lay))
    add(LitTxt("BUYER AHEAD", x30 - 110, ey + 180, 104, t_lay, t_ah, rgb=TERRA, align="right", track=0.06))
    add(House(ex - 1450, ey + 590, 260, t_lay, rgb=TERRA, lit_t=t_paid - 0.05, key=True, sfx=True))
    add(LitTxt("LOAN: $0 OWED", ex - 1260, ey + 520, 120, t_lay, t_paid + 0.05, rgb=INK, align="left", track=0.05))
    # right: NET WORTH IN YEAR 30 (chapter I's question, 1B), two strips on one scale
    nx = ex + 250
    kn = 1.4 / 1000
    add(LitTxt("NET WORTH IN YEAR 30", nx, ey - 480, 110, t_lay, t_30, rgb=INK, align="left", track=0.06))
    add(LitTxt(F.BUYER, nx, ey - 340, 96, t_lay, t_103, rgb=TERRA, align="left", track=0.06))
    add(Land(ex + 1740, ey - 330, 190, F.ROWS[30][2], t_103 - 0.02, fmt=lambda v: F.NW30_B_S, align="right", rgb=TERRA,
             spin_from=t_lay))
    xb_ = nx + F.ROWS[30][2] * kn
    add(Piece(nx, ey - 290, xb_, ey - 190, t_103 - 0.1, rgb=TERRA, dur=0.5, ghost_t=t_lay))
    add(LitTxt(F.RENTER, nx, ey - 50, 96, t_lay, t_908, rgb=INDIGO, align="left", track=0.06))
    add(Land(ex + 1740, ey - 40, 190, F.ROWS[30][3], t_908 - 0.02, fmt=lambda v: F.NW30_R_K, align="right", rgb=INDIGO,
             spin_from=t_lay))
    xr2 = nx + F.ROWS[30][3] * kn
    add(Piece(nx, ey, xr2, ey + 100, t_908 - 0.1, rgb=INDIGO, dur=0.5, ghost_t=t_lay))
    add(Rule((xr2, ey - 300), (xr2, ey + 110), t_908 + 0.35, dur=0.3, width=10, rgb=ACCENT, dash=(22, 16)))
    add(Loop(xr2 - 16, ey - 306, xb_ + 16, ey - 174, t_908 + 0.45, radii=(16, 16, 16, 16), width=12, rgb=ACCENT, dur=0.35))
    note("BOTH CASHED OUT: THE HOME SOLD (6% TO SELL), THE RENTER'S GAINS TAXED 15%  ·  THIS FILM'S MODEL, AN EXAMPLE",
         ex, ey + 700, t_lay, max_w=3480)
    frame(L(81) + 0.45, ex + 10, ey, SW, SH, rot=0.1, strength=0.28, light=(ex - 800, ey + 200), radius=2800)
    frame(t_paid + 0.3, ex + 14, ey + 3, SW, SH, zoom=Z * 1.01, rot=0.06, strength=0.28, light=(ex - 900, ey + 300),
          radius=2700)
    frame(t_126 + 0.2, ex + 19, ey + 5, SW, SH, zoom=Z * 1.02, rot=0.02, strength=0.28, light=(ex - 300, ey - 100),
          radius=2700)
    frame(L(82) + 0.3, ex + 25, ey + 7, SW, SH, zoom=Z * 1.028, rot=-0.03, strength=0.28, light=(ex + 900, ey - 250),
          radius=2700)
    frame(E(82) - 0.1, ex + 32, ey + 10, SW, SH, zoom=Z * 1.036, rot=-0.1, strength=0.28, light=(ex + 900, ey - 100),
          radius=2900)

    # ================================================================ F  only if invested; forced saving: lines 83-85
    fx, fy = ctx.st(5, 5)
    t_lay = L(83) - 0.5
    t_only, t_rntr2, t_inv = W(83, "only"), W(83, "renter"), W(83, "invests")
    t_dont, t_mort2, t_forc, t_save, t_rent3 = W(84, "don't"), W(84, "mortgage"), W(84, "forces"), W(84, "save"), W(84, "Renting")
    t_deal, t_num, t_does = W(85, "deal"), W(85, "number"), W(85, "does")
    head("THE CATCH", fx - 1740, fy - 620, t_lay, align="left")
    pw_, ph_ = 640, 440
    d_, g_ = 64, 14
    gw = 7 * d_ + 6 * g_
    for (sgn, rgb, who, t_h, key_) in ((-1, INDIGO, F.RENTER, t_rntr2, False), (1, TERRA, F.BUYER, t_mort2, True)):
        hx_ = fx + sgn * 1560
        add(House(hx_, fy - 100, 300, t_lay, rgb=rgb, lit_t=t_h - 0.05, key=key_))
        add(LitTxt(who, hx_, fy + 40, 100, t_lay, t_h, rgb=rgb, track=0.06))
        pcx = fx + sgn * 800
        add(Pocket(pcx, fy - 170, pw_, ph_, t_lay, part="front", rgb=rgb, z=20,
                   sewn_t=(t_save + 0.25) if sgn > 0 else None))
    slots = lambda pcx: [(pcx - gw / 2 + (i % 7) * (d_ + g_), fy - 300 + (i // 7) * (d_ + g_)) for i in range(28)]  # noqa: E731
    for pcx in (fx - 800, fx + 800):                    # chalk rings: the slots waiting in each pocket
        add(ButtonGrid(pcx - gw / 2, fy - 300, 7, d_, t_lay, 28, gap=g_, sfx=False, z=25,
                       fills=[(t_lay, 0, 28, "ghost", 0.0)]))
    add(ButtonDrop(slots(fx - 800), d_, fx - 800 - d_ / 2, fy - 470, t_inv - 0.1, 0.09, style="renter", out_t=t_dont,
                   out_every=0.035))
    add(ButtonDrop(slots(fx + 800), d_, fx + 800 - d_ / 2, fy - 470, t_mort2, 0.03, style="buyer"))
    add(Txt("ONLY IF INVESTED", fx - 760, fy + 230, 150, t_only - 0.02, rgb=ACCENT_DEEP, track=0.05))
    add(LitTxt("IF SPENT: THE POCKET EMPTIES", fx - 760, fy + 340, 92, t_lay, t_dont, rgb=INK, track=0.05))
    add(LitTxt("A CHOICE", fx - 1560, fy + 165, 110, t_lay, t_rent3, rgb=INDIGO, track=0.08))
    add(Txt("FORCED SAVING", fx + 760, fy + 230, 150, t_forc - 0.02, rgb=ACCENT_DEEP, track=0.05))
    add(LitTxt("EQUITY, BUILT INTO EACH PAYMENT", fx + 760, fy + 340, 92, t_lay, t_save, rgb=INK, track=0.05))
    add(Txt("?", fx, fy - 40, 420, t_deal - 0.05, rgb=ACCENT_DEEP))
    add(Txt("THE BIGGEST NUMBER  ·  CHAPTER VI", fx, fy + 540, 110, t_num - 0.05, rgb=ACCENT_DEEP, track=0.06))
    note("AN ILLUSTRATION  ·  IN THIS FILM'S MODEL THE RENTER INVESTS EVERY MONTHLY GAP AT 6% A YEAR", fx, fy + 700, t_lay,
         max_w=3480)
    vx_, vy_ = ctx.along(5, 5)
    add(Arrow((fx + 1500, fy + 760), (fx + 1500 + vx_ * 560, fy + 760), t_does - 0.15, dur=0.45, width=20, head=85,
              rgb=ACCENT, sfx=True))
    frame(L(83) + 0.45, fx + 10, fy, SW, SH, rot=0.1, strength=0.28, light=(fx - 900, fy - 100), radius=2800)
    frame(t_inv + 0.6, fx + 14, fy + 3, SW, SH, zoom=Z * 1.01, rot=0.06, strength=0.28, light=(fx - 900, fy), radius=2700)
    frame(L(84) + 0.4, fx + 18, fy + 5, SW, SH, zoom=Z * 1.018, rot=0.02, strength=0.28, light=(fx - 700, fy), radius=2700)
    frame(t_forc + 0.3, fx + 22, fy + 6, SW, SH, zoom=Z * 1.024, rot=-0.02, strength=0.28, light=(fx + 800, fy),
          radius=2700)
    frame(L(85) + 0.3, fx + 26, fy + 8, SW, SH, zoom=Z * 1.03, rot=-0.06, strength=0.28, light=(fx, fy), radius=2800)
    frame(t_deal + 0.4, fx + 30, fy + 9, SW, SH, zoom=Z * 1.034, rot=-0.08, strength=0.28, light=(fx, fy + 150),
          radius=2900)
    # last key 0.15 s BEFORE the line ends: the camera follows the thread out (right) into the turn
    frame(E(85) - 0.15, fx + 60, fy + 20, SW, SH, zoom=Z * 1.03, rot=0.0, strength=0.28, light=(fx + 900, fy + 300),
          radius=2900)
