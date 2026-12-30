"""Chapter 5  V · INDIA  (lines 72-86: prices rose about 6.1% a year in India vs 2.6% in the US (World Bank, 2000-2024);
ILLUSTRATION: a bill rising a steady 6% turns ₹50,000 a month into ≈ ₹2.7 lakh by year 30, one rising 3% turns $40,000 a
year into ≈ $94,000 (separate example households); the ₹ example drawn down (steady 7% return, 6% inflation, no tax or
fees): ₹1.5 crore at 4% is empty in year 29 (age 88), ₹2 crore at 3% still holds ≈ ₹3.2 crore at 90 (≈ ₹56 lakh at today's
prices); Ravi Saraogi's working paper (2022): 4% emptied too soon in nearly 1 in 3 simulated cases; Rajan Raju & Ravi
Saraogi (2024): 3-3.5% = ≈ 29-33× -> OPEN QUESTION B answered; life at 60 ≈ 18 more years on average (SRS 2016-20) but 26 in
100 pass 85, a couple ≈ 45 in 100 (computed, independent lives assumed); EPS-95: 60% of 8.15 million pensioners got under
₹1,500 a month (31 Mar 2025); save more?). Shelf 5 (y = 12,000), travelled LEFT -> RIGHT: 5A..5F at x = 0, 5400 ... 27,000.

Stations (ctx.st(5, k), k = 0..5 in visiting order):
    A k=0  lines 72-75  PRICES: two thermometers (pale columns, no red) rise: INDIA ≈ 6.1% on "one", US ≈ 2.6% on "six"
                        (average a year, World Bank 2000-2024); two rows of 30 measuring tubes on ONE scale (year 1 = the
                        same height): the ₹ bill at a steady 6% fills in a wave from "fifty" (YEAR 1: ₹50,000 / MONTH) and
                        ≈ ₹2.7 LAKH / MONTH lands on "two point seven"; the $ bill at 3% from "forty" and ≈ $94,000 / YEAR
                        lands on "ninety-four". ILLUSTRATION · NOT A FORECAST; $ and ₹ separate examples.
    B k=1  lines 76-77  THE ₹ POT, YEAR BY YEAR: two pots as racks of glasses (1 glass = 1 year's spending at that year's
                        prices), each under an AGE ruler 60-90 whose notches light in step with the pot: ₹1.5 crore at 4%
                        (25 glasses) drains from "one point five" and is empty on "twenty-nine" (EMPTY IN YEAR 29 · AGE 88
                        lands "?" -> figure); ₹2 crore at 3% (33⅓) drains to ≈ 9.4 glasses at 90: ≈ ₹3.2 CRORE on "three point
                        two", AT 90 on "ninety", ≈ ₹56 LAKH AT TODAY'S PRICES on "fifty-six".
    C k=2  lines 78-81  BELOW 4%: TWO STUDIES FOR INDIA (lit on "lower"): RAVI SARAOGI · WORKING PAPER, 2022: a schematic tray
                        of 30 simulated cases at a 4% start fills on "found", 9 drain on "nearly" and NEARLY 1 IN 3 / EMPTIED
                        TOO SOON lands on "third"; RAJAN RAJU & RAVI SARAOGI · WORKING PAPER, 2024: 3–3.5% on "three"; a row
                        of 33⅓ glasses (1A's row B: 25 lit, a dashed 4%: 25× line) whose glasses 26-33⅓ fill on
                        "twenty-nine" under a bracket (glasses 28.6-33.3) and ≈ 29–33× lands; OPEN QUESTION B: a NEW lying
                        glass B stands up on "thirty-three", ringed: ANSWERED: HIGHER INFLATION.
    D k=3  lines 82-84  TIME: THE AVERAGE AND THE TAIL (SRS 2016-20): an AGE ruler 60-100, a gold bar of 18.3 years drawn on
                        "eighteen" (≈ 18 MORE YEARS · AN AVERAGE · 18.3 AT 60); 100 brass tokens (100 WHO REACH 60) appear on
                        "reaches", and on "one in four" 74 fade and 26 glow (26 IN 100 / PASS 85; the 85 mark on the ruler);
                        a couple: a brass coin is tossed on "coin" and a share tube fills to 45 beside a dashed 50 (COIN
                        FLIP: 50): ≈ 45 IN 100 / ONE OR BOTH PASS 85 · COMPUTED · INDEPENDENT LIVES ASSUMED.
    E k=4  line 85      EPS-95 PENSIONS (31 Mar 2025, Labour Ministry data via PTI): a share tube of 8.15 MILLION PENSIONERS
                        fills past a dashed HALF on "half"; 60% lands on "half", GOT UNDER ₹1,500 / MONTH on "fifteen",
                        ≈ 4.9 MILLION OF 8.15 MILLION. A dated fact; no comment on the scheme.
    F k=5  line 86      SAVE MORE? / THE ONLY LEVER?: 1A's 25 glasses with 8⅓ dashed empty slots drawn on "save" (THE GAP: ₹50
                        LAKH); NEXT: VI · THE LEVERS and the gold arrow out RIGHT.
Every number comes from ctx.F (facts.py, the STAGE-3 BLOCK and the blocks above it); facts land at once (Land with "?"
until spoken, or lit Paint/Card); sand, glasses, tubes, tokens and the coin move as pictures; the pots' ruler notches move
in step with the glasses. Nothing here is keyed after E(86) + 0.4; scene.py adds the turn (U5, J6).
"""
import kit
from kit import Txt

from items import (CMUTE, CREAM, INK, SAND_DEEP, SAND_LT, Arrow, Bracket, Card, CoinFlip, DashSlots, FracTxt, GlassRow,
                   HTube, LyingGlass, OakLedge, Paint, Ping, PotRack, Ring, Rule, Thermometer, TokenGrid, TrialGrid, TubeRow,
                   Veil, YearRuler)


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    res = doc.res()
    Z = 0.885
    SY = ctx.SHELF_Y

    def hold(t_a, t_b, x, y, z=Z, strength=0.26, light=None, dz=0.006, dx=10.0):
        """arrive on (x, y) at t_a and drift slowly (RIGHT, the chapter's way) until t_b"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light)
        if t_b > t_a + 0.15:
            ctx.frame(t_b, x + dx, y - 6, zoom=z + dz, strength=strength, light=light)

    def tw(s, size, font="cond", track=0.04):
        return kit.text_width(res, s, size, font, track)

    def land(x, y, size, text, t, spin_from, font="fig", rgb=SAND_LT, align="left", **k):
        return add(ctx.Land(x, y, size, 0, t, fmt=lambda v, s_=text: s_, spin_from=spin_from, font=font, rgb=rgb,
                            align=align, track=0.01, **k))

    def lit(text, x, y, size, t, rgb=CREAM, font="cond", align="left", track=0.04, ghost=False, t_in=None):
        """sign-writing that appears on its word (hidden before; ghost=True: a faint ghost before, for words only)"""
        return add(Paint(text, x, y, size, (t - 0.2) if t_in is None else t_in, lit_t=t, rgb=rgb, font=font, align=align,
                         track=track, ghost=ghost))

    # ================================================================== 5A  lines 72-75: prices; the bills over 30 years
    x, y = ctx.st(5, 0)
    tin = L(72) - 0.8
    add(Txt(F.S5_HEAD_A, x - 1830, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    add(Txt(F.S5_BILL_NOTE, x - 1830, y - 560, 80, tin, rgb=CMUTE, align="left", track=0.03))
    t_pr, t_61 = W(72, "prices") - 0.05, W(72, "one") - 0.05
    t_us, t_26 = W(73, "US") - 0.05, W(73, "six") - 0.05
    thx = [x - 1700, x - 1150]
    tvals = [(t_pr, t_61, F.S5_TH_VAL[0]), (t_us, t_26, F.S5_TH_VAL[1])]
    for k, (ta, tb, v) in enumerate(tvals):
        add(Thermometer(thx[k], y + SY, 860, 8, tin, keys=[(tin, 0.0), (ta, 0.0), (tb, v)], labels=dict(F.S5_TH_TICKS),
                        minor=1, mark=(v, tb)))
        cxk = thx[k] + 105
        add(Txt(F.S5_TH_LAB[k], cxk, y - 420, 90, tin, rgb=CREAM, track=0.08))
        land(cxk, y - 300, 110, F.S5_TH_FIG[k], tb, tin, align="center")
    add(Txt(F.S5_TH_SUB.replace(", ON AVERAGE", "") + ", AVERAGE", (thx[0] + thx[1]) / 2 + 105, y - 200, 80, tin, rgb=CMUTE,
            track=0.04))
    add(Txt(F.S5_NOTE_A.replace("WORLD BANK · CONSUMER PRICES · ", "WORLD BANK · "), (thx[0] + thx[1]) / 2 + 105, y - 115, 80,
            tin, rgb=CMUTE, track=0.04))
    # the bills: two rows of 30 tubes on ONE scale (year 1 = the same height)
    K, X0, PT = 70.0, x - 600.0, 80.0
    t_50, t_27 = W(74, "fifty") - 0.05, W(74, "seven") - 0.05
    t_40, t_94 = W(75, "forty") - 0.05, W(75, "ninety") - 0.05
    yi = y + 120.0
    add(OakLedge(X0 - 110, X0 + 29 * PT + 110, yi, tin))
    add(TubeRow(X0, yi, [("full", v) for v in F.S5_BILL_IN], tin, t_50 + 0.1, w=46, pitch=PT, px_per_year=K, cap=5.6,
                stagger=(t_27 - t_50 - 0.55) / 29, fill_dur=0.5))
    add(TubeRow(X0, y + SY, [("full", v) for v in F.S5_BILL_US], tin, t_40 + 0.1, w=46, pitch=PT, px_per_year=K, cap=2.6,
                stagger=(t_94 - t_40 - 0.55) / 29, fill_dur=0.5))
    rx = x + 1830
    lit(F.S5_ROW_IN[1], X0 - 50, y - 390, 84, t_50, rgb=CREAM, track=0.04)
    lit(F.S5_ROW_IN[2], rx, y - 480, 84, t_27, rgb=CREAM, align="right", track=0.05)
    land(rx, y - 390, 110, F.S5_ROW_IN[3], t_27, t_50 - 0.3, align="right")
    add(Txt(F.S5_SEP, X0 - 50, y + 330, 80, tin, rgb=CMUTE, align="left", track=0.03))
    lit(F.S5_ROW_US[1], X0 - 50, y + 440, 84, t_40, rgb=CREAM, track=0.04)
    lit(F.S5_ROW_US[2], rx - tw(F.S5_ROW_US[3], 110, "fig", 0.01) - 40, y + 460, 84, t_94, rgb=CREAM, align="right",
        track=0.05)
    land(rx, y + 460, 110, F.S5_ROW_US[3], t_94, t_40 - 0.3, align="right")
    add(Ping(X0 + 29 * PT, yi - 30 - F.S5_BILL_IN[-1] * K, t_27 + 0.45, r=180))
    add(Ping(X0 + 29 * PT, y + SY - 30 - F.S5_BILL_US[-1] * K, t_94 + 0.45, r=160))
    hold(L(72) + 0.5, E(72), x, y, strength=0.26, light=(x - 1300, y + 100), dz=0.004)
    ctx.frame(W(73, "US") + 0.1, x + 10, y, zoom=0.888, strength=0.26, light=(x - 1000, y + 150))
    ctx.frame(W(74, "fifty") + 0.1, x + 10, y, zoom=0.888, strength=0.26, light=(x + 600, y - 150))
    hold(W(75, "forty") + 0.05, E(75) - 0.1, x + 10, y, z=0.888, strength=0.26, light=(x + 600, y + 450), dz=0.002)

    # ================================================================== 5B  lines 76-77: the ₹ pot drawn down (ILLUSTRATION)
    x, y = ctx.st(5, 1)
    tin = L(76) - 0.8
    add(Txt(F.S5_HEAD_B, x - 1830, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    add(Txt(F.S5_NOTE_B, x - 1830, y - 560, 80, tin, rgb=CMUTE, align="left", track=0.03))
    add(Txt(F.S5_UNIT_B, x - 1830, y - 480, 80, tin, rgb=CREAM, align="left", track=0.03))
    P, GW, GH = 76.0, 64.0, 140.0
    gx0 = x - 1750.0
    rx0, rx1 = x - 1600.0, x + 350.0
    ages = {k: v for k, v in F.S5_AGES.items()}
    # row A: ₹1.5 crore at 4% (25 glasses), years 1..29
    nA = len(F.S5_LV_A)                                     # 29: the pot cannot pay year 29 in full
    ta0, t29, t88 = W(76, "one") - 0.05, W(76, "twenty") - 0.05, W(76, "eighty") - 0.05
    TA = [tin] + [ta0 + (t29 - 0.15 - ta0) * (k - 1) / (nA - 2) for k in range(1, nA)]   # notch k (age 60 + k) at TA[k]
    pathA = [(tin, F.S5_LV_A[0])] + [(TA[k], F.S5_LV_A[k]) for k in range(1, nA)] + [(t29, 0.0)]
    ya_r = y - 400.0
    add(YearRuler(rx0, rx1, ya_r, 31, tin, [tin] + TA[1:] + [None] * 2, labels=ages, label_size=80))
    add(Txt(F.S5_AGE_S, x - 1830, ya_r + 190, 80, tin, rgb=CMUTE, align="left", track=0.05))
    yA = y + 40.0
    add(OakLedge(gx0 - 70, gx0 + 24 * P + 70, yA, tin))
    add(PotRack(gx0, yA, 25, 25, tin, pathA, w=GW, h=GH, pitch=P, step=0.12))
    # row B: ₹2 crore at 3% (33⅓ glasses), years 1..30 -> 90
    tb0, t32, t90, t56 = L(77) + 0.10, W(77, "two", 1) - 0.05, W(77, "ninety") - 0.05, W(77, "fifty") - 0.05
    tb1 = W(77, "three", 1) - 0.05
    TB = [tin] + [tb0 + (tb1 - tb0) * (k - 1) / 29.0 for k in range(1, 31)]
    pathB = [(tin, F.S5_LV_B[0])] + [(TB[k], F.S5_LV_B[k]) for k in range(1, 31)]
    yb_r = y + 220.0
    add(YearRuler(rx0, rx1, yb_r, 31, tin, TB, labels=ages, label_size=80))
    add(Txt(F.S5_AGE_S, x - 1830, yb_r + 190, 80, tin, rgb=CMUTE, align="left", track=0.05))
    add(PotRack(gx0, y + SY, 34, 34, tin, pathB, w=GW, h=GH, pitch=P, step=0.08))
    # the results (right column)
    cx_ = x + 520
    add(Txt(F.S5_ROW_A[0], cx_, y - 360, 110, tin, rgb=SAND_LT, font="fig", align="left", track=0.0))
    add(Txt(F.S5_ROW_A[1], cx_, y - 270, 80, tin, rgb=CMUTE, align="left", track=0.04))
    add(Txt(F.S5_EMPTY[0], cx_, y - 70, 100, tin, rgb=CREAM, align="left", track=0.05))
    land(cx_ + tw(F.S5_EMPTY[0], 100, track=0.05) + 40, y - 70, 240, F.S5_EMPTY[1], t29, tin)
    add(Txt(F.S5_EMPTY[2], cx_, y + 40, 100, tin, rgb=CREAM, align="left", track=0.05))
    land(cx_ + tw(F.S5_EMPTY[2], 100, track=0.05) + 40, y + 40, 130, F.S5_EMPTY[3], t88, tin, rgb=CREAM)
    add(Ping(cx_ + 900, y - 150, t29 + 0.05, r=200))
    bx_ = x + 1830
    add(Txt(F.S5_ROW_B[0], cx_, y + 200, 110, tin, rgb=SAND_LT, font="fig", align="left", track=0.0))
    add(FracTxt(F.S5_ROW_B[1][0], F.S5_ROW_B[1][1], cx_, y + 290, 80, tin, rgb=CMUTE, font="cond"))
    add(Txt(F.S5_ROW_B[2], cx_ + tw("33⅓0", 80) + 10, y + 290, 80, tin, rgb=CMUTE, align="left", track=0.04))
    land(cx_ + tw(F.S5_AT90[1], 150, "fig", 0.01) + 40, y + 440, 100, F.S5_AT90[0].rstrip(":"), t90, tin, font="cond",
         rgb=CREAM)
    land(cx_, y + 440, 150, F.S5_AT90[1], t32, tin, align="left")
    land(cx_, y + 545, 84, F.S5_AT90[2], t56, tin, font="cond", rgb=CREAM, align="left")
    lit(F.S5_AT90[3], cx_, y + 630, 80, t56 + 0.25, rgb=CMUTE, track=0.04)
    hold(L(76) + 0.45, E(76), x + 10, y, strength=0.26, light=(x - 600, y - 150), dz=0.004)
    ctx.frame(W(76, "twenty") + 0.1, x + 10, y, zoom=0.888, strength=0.26, light=(x + 700, y - 150))
    ctx.frame(L(77) + 0.2, x + 10, y, zoom=0.888, strength=0.26, light=(x - 400, y + 450))
    hold(W(77, "three", 1) + 0.1, E(77) - 0.1, x + 10, y, z=0.889, strength=0.26, light=(x + 900, y + 400), dz=0.002)

    # ================================================================== 5C  lines 78-81: the Indian studies; loop B answered
    x, y = ctx.st(5, 2)
    tin = L(78) - 0.8
    lit(F.S5_HEAD_C, x - 1830, y - 640, 112, W(78, "lower") - 0.05, rgb=CREAM, track=0.10, ghost=True, t_in=tin)
    add(Txt(F.S5_NOTE_C, x - 1830, y - 560, 80, tin, rgb=CMUTE, align="left", track=0.03))
    t_ravi, t_found, t_nearly, t_third = W(79, "Ravi") - 0.05, W(79, "found") - 0.05, W(79, "nearly") - 0.05, W(79, "third") - 0.05
    lit(F.S5_SAR[0], x - 1830, y - 430, 84, t_ravi, rgb=CREAM, track=0.04)
    lit(F.S5_SAR[1], x - 1830, y - 345, 80, t_ravi + 0.1, rgb=CMUTE, track=0.03)
    nT, nF = F.S5_TRIALS
    cols, rows, cw, chh = 10, 3, 92.0, 130.0
    gx, gy = x - 1745.0, y - 170.0
    failed = [1, 5, 8, 12, 16, 19, 23, 26, 28]
    assert len(failed) == nF and cols * rows == nT
    add(TrialGrid(gx, gy, cols, rows, cw, chh, tin, t_found, failed=failed, fail_t=t_nearly, tray=(x - 1830, gy - 105,
                                                                                                 gx + 9 * cw + 85, gy + 2 * chh + 105)))
    sx_ = x - 780
    land(sx_, y - 90, 120, F.S5_SAR_FIG, t_third, t_ravi, align="left")
    lit(F.S5_SAR_SUB, sx_, y + 10, 84, t_third, rgb=CREAM, track=0.04)
    # Raju & Saraogi 2024: 3-3.5% -> ≈ 29-33×, on a row of 33⅓ glasses (1A's row B)
    t_rajan, t_3, t_29, t_33 = W(80, "Rajan") - 0.05, W(80, "three") - 0.05, W(81, "twenty") - 0.05, W(81, "thirty") - 0.05
    lit(F.S5_RAJU, x - 1830, y + 290, 84, t_rajan, rgb=CREAM, track=0.04)
    land(x - 1830, y + 450, 130, F.S5_RANGE, t_3, t_rajan, align="left")
    rq = x - 1830 + tw(F.S5_RANGE, 130, "fig", 0.01) + 90
    land(rq, y + 450, 130, F.S5_RANGE_X, t_29, t_rajan, align="left")
    P, GW, GH = 66.0, 56.0, 130.0
    g0 = x - 1790.0
    add(GlassRow(g0, y + SY, F.GLASSES_B, tin, tin, w=GW, h=GH, pitch=P, ghost_after=25, ghost_lit_t=t_29, stagger=0.05,
                 glow_t=t_29 + 0.4))
    x25 = g0 + 24.5 * P
    add(Rule((x25, y + SY - GH - 70), (x25, y + SY), tin, dur=0.01, width=6, rgb=CREAM, dash=(18, 12)))
    add(Txt(F.S5_TICKS[2], x25 - 20, y + SY - GH - 95, 80, tin, rgb=CREAM, align="right", track=0.03))
    xb0, xb1 = g0 + (F.GLASSES_B_TOP - 0.5) * P, g0 + (F.GLASSES_B - 0.5) * P
    add(Bracket(xb0, xb1, y + SY - GH - 40, t_29, tick=24, width=10))
    add(Txt(F.S5_UNIT_C, x - 1830, y + SY - GH - 95, 80, tin, rgb=CMUTE, align="left", track=0.03))
    # OPEN QUESTION B: a NEW lying glass stands up (1B's stays lying) and is ringed
    gxB = x + 1300
    add(LyingGlass(gxB, y + SY, 380, 800, tin, F.S5_LOOP_B[0][-1], lit_t=tin, stand_t=t_33))
    add(Ring(gxB, y + SY - 410, 290, t_33 + 0.75, width=12, ry=420))
    add(Ping(gxB, y + SY - 470, t_33 + 0.8, r=250))
    add(Card(x + 250, y - 300, 1580, 430, tin, t_33 + 0.2, F.S5_LOOP_B[0], list(F.S5_LOOP_B[1:]), size=96, sub_size=84,
             title_rgb=SAND_DEEP, sub_rgb=INK))
    hold(L(78) + 0.45, E(78), x + 10, y, strength=0.26, light=(x - 600, y - 450), dz=0.004)
    ctx.frame(W(79, "found") + 0.1, x + 10, y, zoom=0.888, strength=0.26, light=(x - 900, y - 100))
    ctx.frame(W(80, "Rajan") + 0.1, x + 10, y, zoom=0.888, strength=0.26, light=(x - 800, y + 450))
    ctx.frame(W(81, "twenty") + 0.1, x + 10, y, zoom=0.889, strength=0.26, light=(x - 100, y + 400))
    hold(t_33 + 0.3, E(81) - 0.1, x + 15, y, z=0.889, strength=0.26, light=(x + 1000, y + 100), dz=0.002)

    # ================================================================== 5D  lines 82-84: the average and the tail (SRS 2016-20)
    x, y = ctx.st(5, 3)
    tin = L(82) - 0.8
    t_hd_out, t_hd_in = E(82) - 0.25, W(84, "couple") + 0.35      # the head / note sit out the push-in (they would be cut)
    for t_a, t_b in ((tin, t_hd_out), (t_hd_in, None)):
        add(Txt(F.S5_HEAD_D, x - 1830, y - 640, 112, t_a, rgb=CMUTE, align="left", track=0.10, t_out=t_b))
        add(Txt(F.S5_NOTE_D, x - 1830, y - 560, 80, t_a, rgb=CMUTE, align="left", track=0.03, t_out=t_b))
    a0, a1 = x - 1500.0, x + 1700.0                         # the age ruler: 60 .. 100

    def xa(age):
        return a0 + (a1 - a0) * (age - 60) / 40.0

    t_reach, t_18, t_avg = W(82, "reaches") - 0.05, W(82, "eighteen") - 0.05, W(82, "average") - 0.05
    t_one, t_four, t_85 = W(83, "one") - 0.05, W(83, "four") - 0.05, W(83, "eighty") - 0.05
    yr_ = y - 470.0
    add(YearRuler(a0, a1, yr_, 41, tin, [None] * 41, labels={k - 60: v for k, v in F.S5_AGE_TICKS.items()}, label_size=80))
    add(Txt(F.S5_AGE_S, a0 - 80, yr_ + 190, 80, tin, rgb=CMUTE, align="right", track=0.05))
    yg = y - 190.0
    add(Rule((xa(60), yg), (xa(60 + F.E60_S), yg), t_18, dur=0.6, width=30, rgb=(238, 178, 62)))
    add(Rule((xa(60), yg - 40), (xa(60), yg + 40), t_18, dur=0.01, width=8, rgb=SAND_LT))
    add(Rule((xa(60 + F.E60_S), yg - 40), (xa(60 + F.E60_S), yg + 40), t_18 + 0.55, dur=0.01, width=8, rgb=SAND_LT))
    land(x - 1830, y - 50, 120, F.S5_E60_FIG, t_18, tin, align="left")
    lit(F.S5_E60_SUB, x - 1830, y + 40, 84, t_avg, rgb=CREAM, track=0.04)
    add(Rule((xa(85), yr_ + 215), (xa(85), yg + 60), t_85, dur=0.4, width=8, rgb=SAND_LT, dash=(20, 12)))
    lit("85", xa(85), yr_ + 190, 80, t_85, rgb=SAND_LT, align="center", track=0.02)
    # 100 tokens: 26 pass 85
    pitch = 64.0
    tk0x, tk0y = x - 1765.0, y + 175.0
    lit_ids = list(range(F.TAIL_S))
    add(TokenGrid(tk0x, tk0y, 10, 10, pitch, tin, t_reach, lit=lit_ids, dim_t=t_one, r=24,
                  tray=(x - 1830, tk0y - 65, tk0x + 9 * pitch + 65, tk0y + 9 * pitch + 50)))
    tx_ = x - 1050
    lit(F.S5_TOK_HEAD, tx_, y + 250, 84, t_reach, rgb=CREAM, track=0.04)
    land(tx_, y + 450, 140, F.S5_TAIL_FIG, t_four, t_reach, align="left")
    lit(F.S5_TAIL_SUB, tx_, y + 560, 96, t_85, rgb=CREAM, track=0.05)
    # a couple: a coin is tossed; the share tube fills to 45 beside a dashed 50
    t_cpl, t_coin, t_flip, t_least = W(84, "couple") - 0.05, W(84, "coin") - 0.05, W(84, "flip") - 0.05, W(84, "least") - 0.05
    cxl = x + 230
    lit(F.S5_COUPLE[0], cxl, y + 200, 84, t_cpl + 0.6, rgb=CREAM, track=0.04)
    lit(F.S5_COUPLE[3], cxl, y + 285, 80, t_cpl + 0.75, rgb=CMUTE, track=0.03)
    add(CoinFlip(x + 420, y + SY, 110, tin, t_coin, dur=0.9, height=300))
    hx0 = x + 720
    add(HTube(hx0, y + 450, 100, 100, 10.5, tin, keys=[(tin, 0.0), (t_flip - 0.1, 0.0), (t_flip + 0.5, F.COUPLE_S)],
              minor=10, major=50, chocks="clips", goal=50, glow_t=t_flip + 0.5))
    lit(F.S5_COIN, hx0 + 50 * 10.5, y + 380, 80, t_coin, rgb=CREAM, align="center", track=0.03)
    land(hx0, y + 630, 130, F.S5_COUPLE[1], t_flip, t_cpl + 0.6, align="left")
    lit(F.S5_COUPLE[2], hx0, y + 730, 84, t_least, rgb=CREAM, track=0.04)
    hold(L(82) + 0.45, E(82), x + 10, y, strength=0.26, light=(x - 900, y - 250), dz=0.004)
    # push in on the 100 tokens for "one in four" (the couple's labels wait off-frame), pull back on "couple"
    px_, py_ = x - 450, y + 190
    ctx.frame(W(83, "plan") + 0.1, px_, py_, zoom=1.15, strength=0.30, radius=1500, light=(x - 1250, y + 380))
    ctx.frame(W(84, "couple") - 0.05, px_ + 10, py_, zoom=1.162, strength=0.30, radius=1500, light=(x - 1250, y + 380))
    ctx.frame(W(84, "couple") + 0.75, x + 10, y, zoom=0.886, strength=0.26, light=(x + 900, y + 400))
    hold(W(84, "coin") + 0.3, E(84) - 0.1, x + 15, y, z=0.887, strength=0.26, light=(x + 900, y + 400), dz=0.002)

    # ================================================================== 5E  line 85: EPS-95 (31 Mar 2025)
    x, y = ctx.st(5, 4)
    tin = L(85) - 0.8
    add(Txt(F.S5_HEAD_E, x - 1830, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    add(Txt(F.S5_NOTE_E, x - 1830, y - 560, 80, tin, rgb=CMUTE, align="left", track=0.03))
    t_more, t_half, t_15 = W(85, "more") - 0.05, W(85, "half") - 0.05, W(85, "fifteen") - 0.05
    hx0, ppu = x - 1560.0, 31.0
    yc = y + 60.0
    add(Txt(F.S5_EPS_N, hx0 - 40, y - 230, 100, tin, rgb=CREAM, font="fig", align="left", track=0.0))
    add(HTube(hx0, yc, 190, 100, ppu, tin, keys=[(tin, 0.0), (t_more, 0.0), (t_half + 0.25, F.S5_EPS_FILL)], minor=10,
              major=50, chocks="clips", goal=50, glow_t=t_half + 0.3))
    add(Txt(F.S5_HALF, hx0 + 50 * ppu, yc - 175, 84, tin, rgb=CREAM, track=0.08))
    land(hx0 - 40, y + 470, 230, F.S5_EPS_FIG, t_half, tin, align="left")
    land(hx0 - 40 + tw(F.S5_EPS_FIG, 230, "fig", 0.01) + 80, y + 470, 110, F.S5_EPS_SUB, t_15, tin, align="left", rgb=CREAM)
    lit(F.S5_EPS_CT, hx0 - 40, y + 600, 84, t_15 + 0.3, rgb=CMUTE, track=0.04)
    add(Ping(hx0 + F.S5_EPS_FILL * ppu, yc, t_half + 0.3, r=220))
    hold(L(85) + 0.45, E(85) - 0.1, x + 10, y, strength=0.26, light=(x - 300, y + 200), dz=0.004)

    # ================================================================== 5F  line 86: save more? NEXT and out RIGHT
    x, y = ctx.st(5, 5)
    tin = L(86) - 0.9
    t_only, t_save, t_more = W(86, "only") - 0.05, W(86, "save") - 0.05, W(86, "more") - 0.05
    lit(F.S5_SAVE, x - 1830, y - 300, 260, W(86, "answer") - 0.05, rgb=SAND_LT, font="fig", track=0.0, ghost=True, t_in=tin)
    lit(F.S5_SAVE_SUB, x - 1830, y - 130, 110, t_only, rgb=CREAM, track=0.05, ghost=True, t_in=tin)
    P, GW, GH = 104.0, 90.0, 230.0
    g0 = x - 1770.0
    add(GlassRow(g0, y + SY, 25, tin, tin, w=GW, h=GH, pitch=P))
    xs_ = [g0 + k * P for k in range(25, 34)]
    add(DashSlots(xs_, y + SY, GW, GH, t_save, stagger=0.05))
    add(Txt(F.UNIT_S, x - 1830, y + SY - GH - 70, 80, tin, rgb=CMUTE, align="left", track=0.03))
    lit(F.S5_GAP_S, (xs_[0] + xs_[-1]) / 2, y + SY - GH - 60, 96, t_more, rgb=SAND_LT, align="center", track=0.05)
    t_next = t_save - 0.3
    add(Paint(F.NEXT_VI[0] + " · " + F.NEXT_VI[1], x + 1830, y - 640, 96, t_next - 0.2, lit_t=t_next, rgb=SAND_LT,
              align="right", track=0.05))
    add(Arrow((x + 900, y - 560), (x + 1830, y - 560), t_next, dur=0.5, width=16, head=80, rgb=SAND_LT))
    hold(L(86) + 0.45, E(86) - 0.15, x + 10, y, strength=0.26, light=(x - 300, y + 100), dz=0.004)
    add(Veil(ctx.board, x - 2400, y - 1000, x + 2400, y + 1000, E(86) + 0.1, strength=0.30))
