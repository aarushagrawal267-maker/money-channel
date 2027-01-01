"""Chapter II · AVERAGING, HONESTLY (lines 25-40; row 2, aisle 2, running LEFT; stations 2A..2F at x = 27,000 ... 0, y = 3,000).

2A (25-29) FIVE MONTHS · FIVE PRICES (ILLUSTRATION · MADE-UP PRICES on every frame of 2A-2C): five chalked price slates (₹?
           until each price is said), five SAME ₹10,000 sacks drop into their places on "ten thousand"; line 26: each sack pours
           into a heap whose AREA is true to the units it buys: 1,000 lands on "thousand", ≈ 833 / ≈ 667 / 500 follow as their
           heaps pour, 400 on "four"; line 27: a bracket, 5 SACKS = ₹50,000 on "fifty", 3,400 UNITS on "three"; line 28: a ₹ ruler
           (₹0-25, the five prices marked), the red chalk line AVERAGE COST ₹14.71 on "fourteen" and the white one AVERAGE PRICE
           ₹16.40 on "sixteen" (both COMPUTED, with their sums); line 29: the two cheap heaps ringed, LOW PRICE · MORE GRAIN.
2B (30-32) PRICES REVERSED · ₹25 → ₹10: the same five columns (slate, heap, count) laid out in 2A's order; on "backwards" they
           swap places along arcs (₹25 ends in month 1, ₹10 in month 5); STILL 3,400 UNITS on "three"; AVERAGE COST ₹14.71 ·
           UNCHANGED on "cost"; a bin on one ₹ scale fills with five bands of jute (₹50,000 put in); line 32: the last slate
           (₹10) ringed on "ten"; on "worth" the top of the jute drains into an empty hatched band: WORTH ₹34,000 on
           "thirty-four" (3,400 UNITS × ₹10 · COMPUTED); the red chalk line at PUT IN: ₹50,000 on "fifty"; SHORT BY ₹16,000.
2C (33)    SAME UNITS · SAME COST · TWO RESULTS: two bins on the same scale (₹10 → ₹25: ₹85,000, wheat above the red line;
           ₹25 → ₹10: ₹34,000, the hatched loss below it); ANSWER B: a NEW small slate (B · ANSWERED / AVERAGING: WHAT IT REALLY
           DOES / IT SETS THE AVERAGE COST with a vermilion tick on "costs" / NOT THE RESULT on "result" / THE LAST PRICE DECIDES
           THAT).
2D (34-35) 24 MONTHS · JAN 2008 – DEC 2009 (PAST · SRC_TRI · INDEX LEVEL RESCALED TO ₹10 ON 1 JAN 2008 · MECHANICS, NOT A FUND NAV
           on every frame): CHAPTER II's REVEALING MOVE: the camera arrives pushed in (zoom 1.25) on the 2008 row's start; the
           Jan 2008 heap pours on "first", 1,000 UNITS on "thousand"; on "Eleven" the camera pulls back while the 2008 heaps
           pour month by month (UNITS_2008: every heap a research value, area true to its units); 11 MONTHS LATER; the Dec 2008
           heap (the biggest) pours and is ringed, ≈ 2,270 UNITS on "two"; the 2009 heaps follow.
2E (36-37) LUMP SUM OR 12 MONTHLY SACKS? (PAST · SRC_TRI on every frame): all 319 past 12-month windows as chalk tally marks in a
           calendar (a row per start year, a column per start month; LUMP_LIST: the model's own method, window by window);
           from "hand" a sweep turns the 223 lump-sum windows vermilion (the rest chalk white); 223 OF 319 and ≈ 7 IN 10 ·
           COMPUTED on "seven", always with its condition (ALL ₹1.2 LAKH READY ON DAY 1 · THE WAITING CASH EARNS NOTHING); IF IT
           EARNED 6% A YEAR: 195 OF 319 · ≈ 61% · COMPUTED.
2F (38-40) FINRA · AND A SALARY: FINRA's words on a RECREATION card (19 May 2026), marked on "lower"; the flip side: PAY ARRIVES
           MONTH BY MONTH lit on "earned", twelve sacks drop into their slots on "salary" (1C's twelve sacks), the card's second
           quote marked, NO LUMP SUM IN HAND / NOT A CHOICE AGAINST ONE; line 40: NEXT: III · THE MATHS OF TIME and the arrow out
           LEFT; the station sinks back.
Facts from ctx.F only (the FILM BLOCK and the STAGE-2 BLOCK); every figure lands at once on its word ("?" before, or hidden).
Pictures move (sacks drop and pour, heaps grow, columns swap, the bin drains, marks light).
"""
import math

import kit

from items import (ACC, FINK, FMUTE, GHOST, GRAIN, ChalkLine, Arrow, Bracket, Flash, GrainBin, GrainHeap, Inlay, PriceColumn,
                   RecCard, Ring, Rule, SackRow, Slate, TallyGrid, TickMark, Veil)

Q_RGB = (150, 150, 146)


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    Z = 0.9105
    res = doc.res()

    def hold(t_a, t_b, x, y, z=Z, dz=0.006, light=None, strength=0.22, radius=None):
        """two keys (a slow drift in; even rows drift LEFT) that hold a station from t_a to t_b"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light, radius=radius)
        if t_b - t_a > 0.15:
            ctx.frame(t_b, x - 6, y + 3, zoom=z + dz, strength=strength, light=light, radius=radius)

    def txt(text, x, y, size, t_in, rgb=FMUTE, font="condb", align="left", **k):
        return add(kit.Txt(text, x, y, size, t_in, rgb=rgb, font=font, align=align, track=k.pop("track", 0.03), **k))

    def chalk(text, x, y, size, t_in, lit_t=None, **k):
        return add(Inlay(text, x, y, size, t_in, lit_t=lit_t, **k))

    def land(x, y, size, text, t, q_from=None, rgb=FINK, align="left", font="fig", **k):
        """a fact that lands at once on its word ("?" for each digit from q_from)"""
        return add(ctx.Land(x, y, size, 1.0, t, fmt=lambda v, s=text: s, align=align, rgb=rgb, font=font,
                            spin_from=q_from, spin_rgb=k.pop("spin_rgb", Q_RGB), **k))

    def tw(s, size, font="condb"):
        return kit.text_width(res, s, size, font, 0.03)

    # ======================================================================== 2A · FIVE MONTHS · FIVE PRICES (lines 25-29)
    x, y = ctx.st(2, 0)
    tA = L(25) - 0.8
    chalk(F.S2A_HEAD, x - 1830, y - 690, 104, tA, lit_t=L(25) + 0.1, ghost=True, font="head", align="left")
    txt(F.S2A_TAG, x - 1830, y - 600, 72, tA, rgb=ACC)
    t_drop = W(25, "thousand")
    txt(F.S2A_SAME, x - 640, y - 600, 72, t_drop, rgb=FMUTE)
    t25p = [W(25, "ten", nth=1), W(25, "twelve"), W(25, "fifteen"), W(25, "twenty"), W(25, "twenty-five")]
    t26a, t26k, t26b, t26f = W(26, "ten"), W(26, "thousand"), W(26, "twenty-five"), W(26, "four")
    R0 = 185.0                                                # the 1,000-unit heap's radius (area true to the units)
    YH = y + 180
    pours = [t26a - 0.05, t26k + 0.20, t26k + 0.45, t26k + 0.70, t26b - 0.05]
    counts = [t26k, pours[1] + 0.45, pours[2] + 0.45, pours[3] + 0.45, t26f]
    colx = [x - 1610 + 440 * i for i in range(5)]
    for i in range(5):
        r = R0 * math.sqrt(F.units_up[i] / F.units_up[0])
        txt(F.S2A_MONTHS[i], colx[i], y - 510, 72, tA, rgb=FMUTE, align="center")
        add(PriceColumn(colx[i], YH, tA, F.S2A_PRICES[i], r, F.S2A_UNITS[i], lit_t=t25p[i], drop_t=t_drop + 0.12 * i,
                        pour_t=pours[i], pour_dur=0.55, count_t=counts[i], q_from=L(26), slate_dy=-540, sack_dy=-285,
                        count_dy=290, sack_w=155, sack_h=180, seed=0.13 + 0.19 * i, spot=R0 * 0.82))
    # line 27: a bracket under the five counts; the sacks and the units add up
    t27a, t27f, t27t = W(27, "all"), W(27, "fifty"), W(27, "three")
    add(Bracket(x - 1790, x + 330, y + 600, t27a, tick=-40, rgb=FMUTE, width=10))
    txt(F.S2A_IN, x - 1790, y + 710, 84, t27f, rgb=FINK, font="head")
    iw = tw(F.S2A_IN, 84, "head")
    add(Arrow((x - 1790 + iw + 40, y + 680), (x - 1790 + iw + 220, y + 680), t27t - 0.15, dur=0.3, width=12, head=44, rgb=FMUTE))
    land(x - 1790 + iw + 270, y + 710, 110, F.S2A_TOTAL, t27t, q_from=t27a, rgb=FINK)
    # line 28: a ₹ ruler (₹ per unit, from ₹0) with the five prices marked; the two averages as chalk lines
    AXX, RB, PPR = x + 620, y + 450, 36.0                      # the ruler's x, its ₹0, world px per ₹1
    yv = lambda v: RB - v * PPR                                # noqa: E731
    add(Rule((AXX, RB), (AXX, yv(26)), tA, dur=0.01, width=10, rgb=FMUTE))
    for v, s in F.S2A_TICKS:
        add(Rule((AXX - 18, yv(v)), (AXX, yv(v)), tA, dur=0.01, width=6, rgb=FMUTE))
        txt(s, AXX - 36, yv(v) + 26, 72, tA, rgb=FMUTE, align="right")
    txt(F.S2A_AXIS, AXX, y - 560, 72, tA, rgb=FMUTE, align="center")
    for i, p in enumerate(F.NAVS_UP):                          # the five prices: rungs right of the ruler, chalked as said
        add(Rule((AXX + 14, yv(p)), (AXX + 120, yv(p)), t25p[i], dur=0.2, width=16, rgb=FINK))
    t28c, t28p = W(28, "fourteen"), W(28, "sixteen")
    XR1 = x + 1830
    add(ChalkLine((AXX, yv(F.avg_cost)), (XR1, yv(F.avg_cost)), t28c - 0.05, dur=0.35, width=14))
    land(AXX + 170, yv(F.avg_cost) + 95, 110, F.S2A_COST[1], t28c, q_from=L(28), rgb=ACC)
    chalk(F.S2A_COST[0], AXX + 170, yv(F.avg_cost) + 190, 80, tA, lit_t=t28c + 0.1, ghost=True, font="head", align="left")
    txt(F.S2A_COST_SUB[0], AXX + 170, yv(F.avg_cost) + 280, 72, t28c + 0.3, rgb=FMUTE)
    txt(F.S2A_COST_SUB[1], AXX + 170, yv(F.avg_cost) + 365, 72, t28c + 0.3, rgb=FMUTE)
    add(Rule((AXX, yv(F.avg_nav)), (XR1, yv(F.avg_nav)), t28p - 0.05, dur=0.35, width=12, rgb=FINK, dash=(60, 36)))
    land(AXX + 170, yv(F.avg_nav) - 25, 110, F.S2A_PRICE[1], t28p, q_from=L(28), rgb=FINK)
    chalk(F.S2A_PRICE[0], AXX + 170, yv(F.avg_nav) - 150, 80, tA, lit_t=t28p + 0.1, ghost=True, font="head", align="left")
    txt(F.S2A_PRICE_SUB[0], AXX + 170, yv(F.avg_nav) - 245, 72, t28p + 0.3, rgb=FMUTE)
    txt(F.S2A_PRICE_SUB[1], AXX + 170, yv(F.avg_nav) - 330, 72, t28p + 0.3, rgb=FMUTE)
    txt(F.S2A_HEAP_NOTE, AXX + 170, y + 710, 72, t26k + 0.3, rgb=FMUTE)
    # line 29: more grain when the price is low (never type the method's spoken name here)
    t29m, t29c = W(29, "more"), W(29, "cheap")
    for i, tt in ((0, t29m - 0.05), (1, t29c - 0.2)):
        r = R0 * math.sqrt(F.units_up[i] / F.units_up[0])
        add(Ring(colx[i], YH, r + 34, tt, width=14, rgb=ACC, dur=0.4))
        add(Rule((colx[i] - 90, y - 250), (colx[i] + 90, y - 250), tt, dur=0.3, width=12, rgb=ACC))
    txt(F.S2A_CHEAP, AXX + 170, y + 590, 76, t29m, rgb=ACC, font="head")
    hold(L(25) + 0.40, E(25) - 0.1, x + 30, y, light=(x - 700, y - 250))
    hold(L(26) + 0.30, E(26) - 0.05, x + 20, y + 5, light=(x - 700, y + 150))
    hold(L(27) + 0.30, E(27) - 0.05, x + 10, y + 10, light=(x - 700, y + 450))
    hold(L(28) + 0.30, E(28) - 0.05, x - 20, y + 5, light=(x + 1100, y - 100))
    hold(L(29) + 0.25, E(29) - 0.10, x - 30, y + 10, light=(x - 1000, y + 100))

    # ======================================================================== 2B · PRICES REVERSED (lines 30-32)
    x, y = ctx.st(2, 1)
    tB = L(30) - 0.8
    txt(F.S2B_HEAD, x - 1830, y - 690, 104, L(30) + 0.1, rgb=FINK, font="head")
    txt(F.S2A_TAG, x - 1830, y - 600, 72, tB, rgb=ACC)
    t30b = W(30, "backwards")
    posx = [x - 1680 + 400 * k for k in range(5)]
    YH2 = y + 60
    # the outer pair swaps first, then the inner pair; each slate glides along an arc DOWN (through the drained heaps'
    # places: the right-mover deeper than the left-mover, so no two slates meet); the heaps drain and re-form in reverse
    arcs = [620.0, 620.0, 0.0, 310.0, 310.0]
    mv_t = [(t30b + 0.05, t30b + 0.95), (t30b + 0.95, t30b + 1.85), (None, None), (t30b + 0.95, t30b + 1.85),
            (t30b + 0.05, t30b + 0.95)]
    for k in range(5):
        txt(F.S2A_MONTHS[k], posx[k], y - 525, 72, tB, rgb=FMUTE, align="center")
    for i in range(5):                                         # column i (price NAVS_UP[i]) moves from month i to month 5 - i
        r = R0 * math.sqrt(F.units_up[i] / F.units_up[0])
        x0_, x1_ = posx[i], posx[4 - i]
        xs = [(mv_t[i][0], x0_), (mv_t[i][1], x1_)] if mv_t[i][0] is not None else None
        add(PriceColumn(x0_, YH2, tB, F.S2A_PRICES[i], r, F.S2A_UNITS[i], heap_full=True, sack=False, slate_dy=-420,
                        count_dy=300, xs=xs, arc=arcs[i], reform=True, seed=0.13 + 0.19 * i))
    assert [F.S2A_PRICES[4 - k] for k in range(5)] == list(F.S2B_PRICES) and [F.S2A_UNITS[4 - k] for k in range(5)] == list(F.S2B_UNITS)
    t31t, t31c = W(31, "three"), W(31, "cost")
    add(Bracket(x - 1820, x + 120, y + 495, t31t - 0.3, tick=-40, rgb=FMUTE, width=10))
    land(x - 1790, y + 605, 110, F.S2B_TOTAL, t31t, q_from=L(31), rgb=FINK)
    txt(F.S2B_COST, x - 1790, y + 712, 84, t31c, rgb=ACC, font="head")
    # the bin: ₹ on one linear scale from ₹0 (the same scale as 2C); jute = the money put in, five bands = five sacks
    PPRB = 0.011                                               # world px per ₹1
    BX, BB = x + 760, y + 470
    t32t, t32w, t32k, t32f = W(32, "ten"), W(32, "worth"), W(32, "thirty-four"), W(32, "fifty")
    fill0, fill1 = t30b + 1.90, t30b + 3.10                     # the five sacks' money goes in once the prices have run
    binR = add(GrainBin(BX, BB, 380, PPRB, F.S2B_BIN_TOP, tB, below=True, bands=F.SIP,
                        put=[(tB, 0.0), (fill0, 0.0), (fill1, F.rca["put_in"])],
                        total=[(tB, 0.0), (fill0, 0.0), (fill1, F.rca["put_in"]), (t32w - 0.35, F.rca["put_in"]),
                               (t32k - 0.05, F.rca["down_end"])]))
    AX = x + 480
    add(Rule((AX, BB), (AX, binR.top_y(F.S2B_BIN_TOP)), tB, dur=0.01, width=10, rgb=FMUTE))
    for v, s in F.S2B_TICKS:
        yy = binR.top_y(v)
        add(Rule((AX - 20, yy), (BX + 230, yy), tB, dur=0.01, width=4, rgb=(120, 120, 116), dash=(18, 26), z=25))
        txt(s, AX - 36, yy + 26, 72, tB, rgb=FMUTE, align="right")
    # line 32: the last price (₹10) ringed; the value drains below the money put in
    add(Ring(posx[4], YH2 - 420, 250, t32t - 0.05, width=14, rgb=ACC, ry=170, dur=0.4))
    XL2 = BX + 260
    y50, y34 = binR.top_y(F.rca["put_in"]), binR.top_y(F.rca["down_end"])
    txt(F.S2B_WORTH[0], XL2, y34 + 95, 76, t32k, rgb=FINK)
    land(XL2, y34 + 210, 120, F.S2B_WORTH[1], t32k, q_from=L(32), rgb=FINK)
    txt(F.S2B_WORTH_SUB, BX, BB + 110, 72, t32k + 0.3, rgb=FMUTE, align="center")
    add(ChalkLine((AX - 20, y50), (BX + 240, y50), t32f - 0.05, dur=0.35, width=16))
    txt(F.S2B_PUT, XL2, y50 - 20, 76, t32f + 0.1, rgb=ACC, font="head")
    txt(F.S2B_SHORT, XL2, y50 + 75, 72, t32f + 0.25, rgb=FINK)
    txt(F.S2B_SHORT_SUB, XL2, y50 + 155, 72, t32f + 0.35, rgb=FMUTE)
    hold(L(30) + 0.35, E(30) - 0.10, x + 30, y, light=(x - 700, y - 200))
    hold(L(31) + 0.30, E(31) - 0.10, x + 10, y + 10, light=(x - 300, y + 250))
    hold(L(32) + 0.30, E(32) + 0.10, x - 20, y + 5, light=(x + 900, y))

    # ======================================================================== 2C · TWO RESULTS · ANSWER B (line 33)
    x, y = ctx.st(2, 2)
    tC = L(33) - 0.8
    chalk(F.S2C_HEAD, x - 1830, y - 690, 104, tC, lit_t=L(33) + 0.1, ghost=True, font="head", align="left")
    txt(F.S2A_TAG, x - 1830, y - 600, 72, tC, rgb=ACC)
    txt(F.S2C_NOTE, x - 640, y - 600, 72, tC, rgb=FMUTE)
    BB2 = y + 520
    BXA, BXB, AX2 = x - 1250, x - 650, x - 1560
    binA = add(GrainBin(BXA, BB2, 380, PPRB, F.BIN2_TOP, tC, put=[(tC, F.rca["put_in"])], total=[(tC, F.rca["up_end"])],
                        bands=F.SIP, sfx=False))
    add(GrainBin(BXB, BB2, 380, PPRB, F.BIN2_TOP, tC, below=True, put=[(tC, F.rca["put_in"])], total=[(tC, F.rca["down_end"])],
                 bands=F.SIP, sfx=False))
    add(Rule((AX2, BB2), (AX2, binA.top_y(F.BIN2_TOP)), tC, dur=0.01, width=10, rgb=FMUTE))
    for v, s in F.S2C_TICKS:
        yy = binA.top_y(v)
        add(Rule((AX2 - 20, yy), (BXB + 230, yy), tC, dur=0.01, width=4, rgb=(120, 120, 116), dash=(18, 26), z=25))
        txt(s, AX2 - 36, yy + 26, 72, tC, rgb=FMUTE, align="right")
    y50c = binA.top_y(F.rca["put_in"])
    add(ChalkLine((AX2 - 20, y50c), (BXB + 250, y50c), tC + 0.05, dur=0.01, width=16, sfx=False))
    txt(F.S2B_PUT, BXB + 260, y50c - 20, 76, tC, rgb=ACC, font="head")
    for cx_, (lab, val, sub) in ((BXA, F.S2C_BINS[0]), (BXB, F.S2C_BINS[1])):
        txt(lab, cx_, BB2 + 100, 80, tC, rgb=FINK, font="head", align="center")
        txt(sub, cx_, BB2 + 190, 72, tC, rgb=FMUTE, align="center")
    txt(F.S2C_BINS[0][1], BXA, binA.top_y(F.rca["up_end"]) - 40, 110, tC, rgb=FINK, font="fig", align="center")
    txt(F.S2C_BINS[1][1], BXB + 260, binA.top_y(F.rca["down_end"]) + 40, 110, tC, rgb=FINK, font="fig")
    txt(F.S2B_SHORT, BXB + 260, y50c + 80, 72, tC, rgb=FMUTE)
    t33c, t33r = W(33, "costs"), W(33, "result")
    SX, SY, SWB = x + 1050, y + 30, 1500
    sl = add(Slate(SX, SY, SWB, 1000, tC, [
        (F.S2C_B[0], 130, "fig", ACC, t33c),
        (F.S2C_B[1], 80, "condb", FMUTE, None),
        (F.S2C_B[2], 92, "head", FINK, t33c),
        (F.S2C_B[3], 92, "head", FINK, t33r),
        (F.S2C_B[4], 76, "condb", FMUTE, t33r + 0.25)], pad=170, gap=1.32))
    add(TickMark(SX - SWB / 2 + 92, sl.row_y(res, 2) - 4, 78, t33c + 0.05))
    add(Flash(SX, SY, SWB + 80, 1080, t33c - 0.05, shake=False, flash=0.10, sfx=False))
    hold(L(33) + 0.35, E(33) + 0.25, x + 20, y, light=(x - 300, y))

    # ======================================================================== 2D · THE REAL PATH, 2008-2009 (lines 34-35)
    x, y = ctx.st(2, 3)
    tD = L(34) - 0.8
    t34t, t34f, t34k = W(34, "ten"), W(34, "first"), W(34, "thousand")
    t35e, t35c, t35t = W(35, "Eleven"), W(35, "crash"), W(35, "two")
    t_back = t35e + 1.35                                       # the camera has pulled back to the whole station
    txt(F.S2D_HEAD, x - 1830, y - 690, 104, tD, rgb=FINK, font="head")
    r1, r2 = F.S2D_RESCALE.split(" · ")
    assert r1 + " · " + r2 == F.S2D_RESCALE
    txt(r1, x - 1830, y - 605, 72, tD, rgb=FMUTE)
    txt(r2, x - 1830, y - 520, 72, tD, rgb=FMUTE)
    txt(F.S2D_PAST, x - 1830, y - 435, 72, tD, rgb=FMUTE)
    txt(F.S2D_SRC, x - 1830, y - 350, 72, tD, rgb=FMUTE)
    txt(F.S2D_NOTE, x + 1830, y + 730, 72, t_back, rgb=FMUTE, align="right")
    H0, PH = x - 1480, 270.0                                  # the first heap's x; pitch
    ROW = (y - 150, y + 440)
    RH = 84.0                                                  # radius of a 1,000-unit heap (area true to the units)
    txt(F.S2D_ROWS[0], x - 1830, ROW[0] + 30, 84, tD, rgb=FINK, font="head")
    txt(F.S2D_ROWS[1], x - 1830, ROW[1] + 30, 84, t_back, rgb=FINK, font="head")
    g0 = t34k + 0.5                                            # Feb .. Nov 2008 pour one after another
    gt = []
    for k, (d, lvl, u) in enumerate(F.S2D_HEAPS):
        row, col = divmod(k, 12)
        if k == 0:
            tg = t34f - 0.05
        elif k < 11:
            tg = g0 + (t35c + 0.2 - g0) * (k - 1) / 9
        elif k == 11:
            tg = t35t - 0.55
        else:
            tg = t35t + 0.35 + 0.11 * (k - 12)
        gt.append(tg)
        hx = H0 + PH * col
        add(GrainHeap(hx, ROW[row], RH * math.sqrt(u / 1000.0), tD, grow_t=tg, dur=0.45 if k else 0.6, spot=RH))
        txt(F.S2D_MON[col], hx, ROW[row] + 200, 72, tD if row == 0 else t_back, rgb=FMUTE, align="center")
    # the two heaps the voice counts: Jan 2008 and Dec 2008 (the biggest)
    txt(F.S2D_FIRST[0], H0 - 120, ROW[0] + 300, 72, t34t, rgb=FMUTE)
    land(H0 - 120, ROW[0] + 400, 96, F.S2D_FIRST[1], t34k, q_from=L(34), rgb=FINK, font="head")
    xd = H0 + PH * 11
    add(Ring(xd, ROW[0], RH * math.sqrt(F.units_most[2] / 1000.0) + 30, t35t - 0.05, width=14, rgb=ACC, dur=0.4))
    txt(F.S2D_MOST[0], xd + 130, ROW[0] + 300, 72, t35t - 0.1, rgb=FMUTE, align="right")
    land(xd + 130, ROW[0] + 405, 110, F.S2D_MOST[1], t35t, q_from=t35e, rgb=ACC, align="right")
    txt(F.S2D_LATER, x - 60, ROW[0] + 310, 84, t35e + 0.05, rgb=ACC, font="head", align="center")
    add(Arrow((x - 560, ROW[0] + 350), (x + 450, ROW[0] + 350), t35e + 0.15, dur=0.6, width=12, head=46, rgb=ACC))
    # the camera: arrives pushed in on the row's start (the tags, Jan 2008 and its count in frame), pulls back on "Eleven"
    ctx.frame(L(34) + 0.40, x - 620, y - 188, zoom=1.25, strength=0.20, light=(x - 1300, y - 150))
    ctx.frame(t35e - 0.05, x - 612, y - 185, zoom=1.262, strength=0.20, light=(x - 1100, y - 150))
    ctx.frame(t_back, x + 10, y + 5, zoom=Z, strength=0.22, light=(x + 700, y - 100))
    ctx.frame(E(35) - 0.10, x + 4, y + 8, zoom=Z + 0.006, strength=0.22, light=(x + 900, y))

    # ======================================================================== 2E · LUMP SUM OR 12 SACKS? (lines 36-37)
    x, y = ctx.st(2, 4)
    tE = L(36) - 0.8
    chalk(F.S2E_HEAD, x - 1830, y - 690, 104, tE, lit_t=L(36) + 0.1, ghost=True, font="head", align="left")
    txt(F.S2E_SUB[0], x - 1830, y - 600, 72, tE, rgb=FMUTE)
    txt(F.S2E_SUB[1], x - 1830, y - 515, 72, tE, rgb=FMUTE)
    t37h, t37s, t37p = W(37, "hand"), W(37, "seven"), W(37, "past")
    GX, GY, GPX, GPY = x - 1500, y - 390, 76.0, 37.0
    cells = [((yy - 1999, mm - 1), flag) for (yy, mm), flag in F.LUMP_LIST]
    grid = add(TallyGrid(GX, GY, GPX, GPY, cells, tE, sweep=(t37h + 0.1, t37s - 0.12), mark=(30.0, 14.0), width=12.0))
    for yy, s in F.S2E_YEARS:
        txt(s, GX - 45, GY + (yy - 1999) * GPY + 24, 72, tE, rgb=FMUTE, align="right")
    txt(F.S2E_MON[0], GX, GY - 45, 72, tE, rgb=FMUTE, align="center")
    txt(F.S2E_MON[1], GX + 11 * GPX, GY - 45, 72, tE, rgb=FMUTE, align="center")
    XC = x - 440
    land(XC, y - 330, 170, F.S2E_COUNT, t37s, q_from=L(36) + 0.2, rgb=ACC)
    txt(F.S2E_SHARE, XC, y - 215, 84, t37s + 0.15, rgb=FINK, font="head")
    txt(F.S2E_COND[0], XC, y - 115, 76, t37h, rgb=FINK)
    txt(F.S2E_COND[1], XC, y - 30, 76, t37h + 0.3, rgb=FINK)
    txt(F.S2E_CASH6, XC, y + 80, 72, t37p, rgb=FMUTE)
    for k, (lab, rgb) in enumerate(((F.S2E_LEG[0], ACC), (F.S2E_LEG[1], FINK))):
        ly = y + 250 + 95 * k
        add(Rule((XC + 20, ly + 2), (XC + 44, ly - 40), tE, dur=0.01, width=11, rgb=rgb))
        txt(lab, XC + 90, ly, 72, tE, rgb=FMUTE)
    txt(F.S2E_NOTE, XC, y + 450, 72, tE, rgb=FMUTE)
    txt(F.S2E_PAST, XC, y + 560, 72, tE, rgb=FMUTE)
    txt(F.S2E_SRC, XC, y + 650, 72, tE, rgb=FMUTE)
    assert grid.cells[0][0] == (0, 6) and grid.cells[-1][0] == (27, 0)
    hold(L(36) + 0.35, E(36) - 0.10, x + 20, y, light=(x - 1100, y + 100))
    hold(L(37) + 0.30, E(37) - 0.05, x - 10, y + 5, light=(x + 200, y - 100))

    # ======================================================================== 2F · FINRA · AND A SALARY (lines 38-40)
    x, y = ctx.st(2, 5)
    tF = L(38) - 0.8
    chalk(F.S2F_HEAD, x - 1830, y - 690, 104, tF, lit_t=L(38) + 0.1, ghost=True, font="head", align="left")
    t38l, t39e, t39s, t39c, t39a = W(38, "lower"), W(39, "earned"), W(39, "salary"), W(39, "comparison"), W(39, "apply")
    ch_ = RecCard.need_h(len(F.S2F_CARD), size=76, hs=72)
    add(RecCard(x - 830, y + 60, 1900, ch_, tF, F.S2F_CARD, header=F.S2F_CARD_HEAD, footer=F.S2F_CARD_FOOT, size=76,
                hi=[(1, t38l - 0.1), (6, t39e - 0.05), (4, t39a - 0.1)], align="left", rot=-0.6))
    chalk(F.S2F_SALARY[0], x + 300, y - 560, 84, tF, lit_t=t39e, ghost=True, font="head", align="left")
    add(SackRow(x + 420, y - 300, 250, 6, 2, tF, times=[t39s + 0.08 * i for i in range(12)], w=170, h=200,
                labels=F.S2F_MONTHS, label_size=72, pitch_y=330, slots=True, label_dy=150))
    chalk(F.S2F_SALARY[1], x + 300, y + 340, 96, tF, lit_t=t39c, ghost=True, font="head", align="left", rgb=ACC)
    chalk(F.S2F_SALARY[2], x + 300, y + 450, 80, tF, lit_t=t39a, ghost=True, font="head", align="left")
    t40 = W(40, "itself")
    txt(F.S2F_NEXT, x - 1450, y + 700, 80, L(40) + 0.3, rgb=ACC, font="head")
    add(Arrow((x - 1490, y + 672), (x - 1800, y + 672), t40, dur=0.35, width=16, head=60, rgb=ACC))
    hold(L(38) + 0.35, E(38) - 0.10, x + 20, y, light=(x - 830, y))
    hold(L(39) + 0.30, E(39) - 0.10, x, y + 5, light=(x + 1000, y - 100))
    hold(L(40) + 0.25, E(40) - 0.15, x - 20, y + 10, light=(x - 800, y + 400))
    add(Veil(ctx.board, x - 1900, y - 860, x + 1900, y + 840, E(40) + 0.1, strength=0.30))
