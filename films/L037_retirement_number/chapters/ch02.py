"""Chapter 2  II · THE 25× SHORTCUT  (lines 26-40: turn 4% over and you get 25; 29× at 3.5%, 33⅓× at 3%; the hidden
assumption (returns = inflation: 25 glasses last exactly 25 years, not 30); growth on what is not yet spent stretches it
(+1.3% a year above inflation fills years 26-30; the $ twin: 28.5 / 33.6 years); the rule spends capital; 3% lasts 30 years
even at -0.7% real; real years are uneven; order can matter more than the average). Shelf 2 (y = 3,000), travelled
RIGHT -> LEFT: stations 2A..2F at x = 27,000, 21,600 ... 0.

Stations (ctx.st(2, k), k = 0..5 in visiting order):
    A k=0  lines 26-28  FROM A RATE TO A MULTIPLE: a heavy brass block engraved 4 over 100 stands on an oak ledge; on
                        "upside down" it rolls over (the figures stay upright and swap: 100 over 4) and 1 ÷ 0.04 = 25 lands
                        on "twenty-five"; three racks of glasses on ONE scale, laid out as ghosts: 25 (4%) fill on
                        "shortcut", 28.6 (3.5%) on "twenty-nine", 33⅓ (3%) on "thirty-three"; a dashed line at glass 25.
    B k=1  lines 29-32  HOW LONG 25 GLASSES LAST: the camera arrives pushed in on a card lying face down; on "assumption"
                        it turns over: THE HIDDEN ASSUMPTION / RETURNS = INFLATION (lit on "keeps"); the pull-back reveals
                        25 full glasses over a year ruler 1-30 and "?? YEARS"; glass 1 runs on "twenty-fifth" (ONE GLASS =
                        1/25 OF THE POT AT THE START), glasses 2-25 run one a year on "keeps up" (the ruler's notches
                        light with them); on "Not thirty" five dashed EMPTY slots for years 26-30 and NOT 30; 25 lands.
    C k=2  lines 33-36  WHAT GROWTH ADDS: the same row (25 glasses + 5 dashed slots) on a ledge under a brass sand rail;
                        on "keeps earning" growth sand trickles into the glasses, then fills the five slots one by one;
                        ≈ +1.3% A YEAR ABOVE INFLATION lands on "one point three"; below, on the SAME year scale, two $1M
                        tubes lying in chocks fill: 1 POINT ABOVE ≈ 28.5 YEARS, 2 POINTS ABOVE ≈ 33.6 YEARS.
    D k=3  lines 37-38  CAPITAL, NOT JUST GROWTH: the 4% rule's 30 glasses (25 + 5 from growth) all run down on "capital"
                        (EMPTIED TO ZERO), the five growth glasses bracketed on "growth"; below, 3% = 33⅓ glasses (lit on
                        "three"), the 30-year line on "thirty", and on "trail" the last 3⅓ dim: ≈ −0.7% REAL A YEAR ·
                        STILL 30 YEARS.
    E k=4  line 39      REAL YEARS ARE UNEVEN: twelve tall return cards all at the steady height (the dashed STEADY
                        ASSUMPTION), on "not" their bars jump to uneven heights (a shape: ILLUSTRATION · NOT DATA).
    F k=5  line 40      SAME CARDS, ANOTHER ORDER: the uneven cards twice; the lower strip turns end for end; ORDER >
                        AVERAGE on "matter", AVERAGE: UNCHANGED on "average"; NEXT: III and the gold arrow out LEFT.
Every number comes from ctx.F (facts.py, the STAGE-2 BLOCK and stage 1's FILM BLOCK); facts land at once (Land with "?"
until spoken, or lit Paint); sand, glasses and tubes move as pictures. Nothing here is keyed after E(40) + 0.4; scene.py
adds the turn (U2, J3).
"""
import kit
from kit import Txt

from items import (CMUTE, CREAM, INK, SAND_DEEP, SAND_LT, Arrow, BrassWeight, Bracket, DashSlots, FlipCard, FracTxt,
                   GlassRow, HTube, OakLedge, Paint, Ping, Pour, ReturnStrip, Ring, Rule, SandRail, Veil, YearRuler)


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    res = doc.res()
    Z = 0.885
    SY = ctx.SHELF_Y

    def hold(t_a, t_b, x, y, z=Z, strength=0.26, light=None, dz=0.006, dx=-10.0):
        """arrive on (x, y) at t_a and drift slowly (LEFT, the chapter's way) until t_b"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light)
        if t_b > t_a + 0.15:
            ctx.frame(t_b, x + dx, y - 6, zoom=z + dz, strength=strength, light=light)

    def tw(s, size, font="cond", track=0.04):
        return kit.text_width(res, s, size, font, track)

    def land(x, y, size, text, t, spin_from, font="fig", rgb=SAND_LT, align="left", **k):
        return add(ctx.Land(x, y, size, 0, t, fmt=lambda v, s_=text: s_, spin_from=spin_from, font=font, rgb=rgb,
                            align=align, track=0.01, **k))

    # ================================================================== 2A  lines 26-28: turn the rate over; three racks
    x, y = ctx.st(2, 0)
    tin = L(26) - 0.8
    add(Txt(F.S2_HEAD_A, x - 1830, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    add(Txt(F.S2_NOTE_A, x - 1830, y - 560, 80, tin, rgb=CMUTE, align="left", track=0.04))
    add(Txt(F.S2_UNIT_ALT, x - 1830, y - 480, 84, tin, rgb=CREAM, align="left", track=0.04))
    P, GW, GH = 84.0, 72.0, 150.0
    x0 = x - 960.0                                         # the first glass's centre (all three racks)
    ybs = [y + 160.0, y + 480.0, y + SY]
    for yb_ in ybs[:2]:
        add(OakLedge(x - 1030, x + 1830, yb_, tin))
    t_turn, t_25 = W(26, "upside") - 0.05, W(26, "twenty") - 0.05
    t_row = [W(27, "shortcut") - 0.05, W(28, "twenty") - 0.1, W(28, "thirty") - 0.1]
    t_rate = [W(27, "shortcut") - 0.05, W(28, "Three") - 0.05, W(28, "Three", 1) - 0.05]
    for k, (n_, yb_) in enumerate(zip(F.S2_ROW_N, ybs)):
        add(GlassRow(x0, yb_, n_, tin, t_row[k], w=GW, h=GH, pitch=P, stagger=0.018, glow_t=t_row[k] + 0.2))
        rate, mult = F.S2_ROWS[k]
        if k == 0:
            add(Paint(rate, x - 1830, yb_ - 45, 96, tin, lit_t=t_rate[k], ghost=True, rgb=CREAM, align="left", track=0.04))
        else:
            land(x - 1830, yb_ - 45, 96, rate, t_rate[k], tin, font="cond", rgb=CREAM)
        mx_ = x - 1830 + tw("3.5%", 96) + 50
        if isinstance(mult, tuple):
            land(mx_, yb_ - 45, 130, mult[0], t_row[k], tin)
            add(FracTxt("", mult[1], mx_ + tw(mult[0], 130, "fig", 0.01) + 6, yb_ - 45, 130, t_row[k], rgb=SAND_LT))
        elif k == 0:
            add(Paint(mult, mx_, yb_ - 45, 130, tin, lit_t=t_row[k], ghost=True, rgb=SAND_LT, font="fig", align="left",
                      track=0.01))
        else:
            land(mx_, yb_ - 45, 130, mult, t_row[k], tin)
    x25 = x0 + 24.5 * P                                    # the end of glass 25 on the shared scale
    add(Rule((x25, y - 10), (x25, y + SY), t_row[1] - 0.1, dur=0.5, width=8, rgb=SAND_LT, dash=(26, 18)))
    # the brass weight on row 1's ledge, and the sum beside it
    bx = x + 1480
    add(BrassWeight(bx, ybs[0], 520, 430, tin, F.S2_FRAC[0], F.S2_FRAC[1], turn_t=t_turn, dur=0.75, size=150,
                    glow_t=t_25))
    fx = x + 1100
    add(Txt(F.S2_RATE_EQ, fx, y - 360, 100, tin, rgb=CREAM, align="right", track=0.04))
    n25 = str(F.S2_FLIP_N)
    land(fx, y - 130, 200, n25, t_25, tin, align="right")
    add(Paint(F.S2_FLIP_EQ, fx - tw(n25, 200, "fig", 0.01) - 50, y - 130, 200, tin, lit_t=t_turn + 0.3, ghost=True,
              rgb=CREAM, font="fig", align="right", track=0.01))
    add(Ping(fx - 110, y - 200, t_25 + 0.05, r=200))
    hold(L(26) + 0.45, E(26), x + 20, y, strength=0.24, light=(x + 900, y - 150), dz=0.004)
    ctx.frame(W(27, "shortcut") + 0.25, x + 10, y, zoom=0.888, strength=0.26, light=(x - 300, y + 100))
    ctx.frame(W(28, "twenty") + 0.2, x, y, zoom=0.889, strength=0.26, light=(x - 200, y + 380))
    hold(W(28, "thirty") + 0.2, E(28) - 0.1, x - 10, y, z=0.890, strength=0.26, light=(x - 100, y + 650), dz=0.002)

    # ================================================================== 2B  lines 29-32: the hidden assumption
    x, y = ctx.st(2, 1)
    tin = L(29) - 0.9
    add(Txt(F.S2_HEAD_B, x - 1830, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    add(Txt(F.S2_NOTE_B, x - 1830, y - 560, 80, tin, rgb=CMUTE, align="left", track=0.04))
    t_flip, t_keeps = W(29, "assumption") - 0.1, W(31, "keeps") - 0.05
    add(FlipCard(x - 1830, y - 300, 1600, 380, tin, t_flip, F.S2_HIDDEN, list(F.S2_HIDDEN_SUB), lit_t=t_keeps, size=104,
                 sub_size=84, title_rgb=SAND_DEEP, sub_rgb=INK, title_lit=True))
    P, GW, GH = 116.0, 100.0, 210.0
    x0 = x - 1690.0
    t1 = W(30, "twenty") - 0.05
    t_a, t_b = t_keeps + 0.1, W(31, "twenty") - 0.05     # glasses 2..25 run between these
    run_t = [t1] + [t_a + (t_b - t_a) * (k - 1) / 23.0 for k in range(1, 25)]
    runs = [(0, t1, 0.7)] + [(k, run_t[k], 0.35) for k in range(1, 25)]
    add(GlassRow(x0, y + SY, F.GLASSES_A, tin, tin, w=GW, h=GH, pitch=P, runs=runs))
    add(YearRuler(x0, x0 + 29 * P, y + 300, 30, tin, [run_t[k] + 0.25 for k in range(25)],
                  labels={0: "YEAR 1", 4: "5", 9: "10", 14: "15", 19: "20", 24: "25", 29: "30"}, label_size=80))
    t_not = W(32, "Not") - 0.05
    add(DashSlots([x0 + k * P for k in range(25, 30)], y + SY, GW, GH, t_not, stagger=0.07))
    add(Paint(F.S2_EACH[0], x - 1830, y + 90, 84, t1 - 0.2, lit_t=t1, rgb=CREAM, align="left", track=0.03))
    add(Paint(F.S2_EACH[1], x - 1830, y + 180, 80, t1 - 0.2, lit_t=W(30, "today") - 0.05, rgb=CMUTE, align="left", track=0.03))
    add(Paint(F.S2_SLOTS_S, x + 1830, y + 180, 84, t_not - 0.2, lit_t=t_not, rgb=SAND_LT, align="right", track=0.03))
    # the answer: ?? YEARS, then NOT 30 and 25
    t25 = W(32, "Twenty") - 0.05
    land(x + 600, y - 150, 320, str(F.S2_YEARS), t25, tin)
    add(Txt(F.S2_YEARS_S, x + 1060, y - 270, 112, tin, rgb=CREAM, align="left", track=0.06))
    add(Paint(F.S2_NOT30, x + 1060, y - 150, 100, t_not - 0.2, lit_t=t_not, rgb=SAND_LT, align="left", track=0.06))
    add(Ping(x + 790, y - 260, t25 + 0.05, r=220))
    # arrive pushed in on the face-down card; it turns over on "assumption"; pull back as glass 1 runs
    ctx.frame(L(29) + 0.45, x - 1150, y - 290, zoom=1.22, strength=0.30, light=(x - 1030, y - 300))
    ctx.frame(W(30, "Each") + 0.05, x - 1140, y - 285, zoom=1.235, strength=0.30, light=(x - 1030, y - 300))
    hold(W(30, "twenty") + 0.35, E(30), x, y, strength=0.26, light=(x - 1200, y + 250), dz=0.004)
    ctx.frame(W(31, "keeps") + 0.2, x, y, zoom=0.889, strength=0.26, light=(x - 300, y + 350))
    hold(W(32, "Not") + 0.1, E(32) - 0.1, x + 10, y, z=0.890, strength=0.26, light=(x + 900, y + 100), dz=0.003)

    # ================================================================== 2C  lines 33-36: growth stretches it (one year scale)
    x, y = ctx.st(2, 2)
    tin = L(33) - 0.8
    add(Txt(F.S2_HEAD_C, x - 1830, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    add(Txt(F.S2_NOTE_C, x - 1830, y - 560, 80, tin, rgb=CMUTE, align="left", track=0.03))
    K, XA = 80.0, x - 1060.0                               # one year = 80 px, for the glasses AND the tubes
    X = lambda yr: XA + yr * K                             # noqa: E731
    GW, GH = 68.0, 150.0
    yg = y - 60.0                                          # the glass row's ledge
    add(OakLedge(X(0) - 70, X(30) + 70, yg, tin))
    t_earn = W(33, "keeps") - 0.05
    t_slots = [W(34, "last") + 0.2 + k * 0.52 for k in range(5)]       # slots 26..30 fill one after another
    t_13 = W(34, "one") - 0.05
    add(GlassRow(X(0.5), yg, 25, tin, tin, w=GW, h=GH, pitch=K))
    add(GlassRow(X(25.5), yg, 5, tin, t_slots[0], w=GW, h=GH, pitch=K, stagger=0.52, fill_dur=0.5, glow_t=t_13))
    for k in range(5):
        add(DashSlots([X(25 + k + 0.5)], yg, GW, GH, tin, t_out=t_slots[k] + 0.1, alpha=0.8, sfx=False))
    yr = y - 330.0
    add(SandRail(X(0) - 20, X(30) + 20, yr, tin, nozzles=[X(k + 0.5) for k in range(30)]))
    for k in range(25):
        add(Pour((X(k + 0.5), yr + 30), (X(k + 0.5), yg - GH + 6), t_earn + 0.035 * k, dur=0.5, width=6,
                 sfx=(k == 0)))
    for k in range(5):
        add(Pour((X(25 + k + 0.5), yr + 30), (X(25 + k + 0.5), yg - GH + 6), t_slots[k] - 0.15, dur=0.6, width=8, sfx=False))
    add(Txt(F.S2_GLASSES_25, x - 1830, y - 110, 84, tin, rgb=CREAM, align="left", track=0.04))
    add(Paint(F.S2_GROWTH, x - 1830, y - 440, 88, t_earn - 0.2, lit_t=t_earn, rgb=SAND_LT, align="left", track=0.03))
    add(Paint(F.S2_REAL_S, x + 1830, y - 440, 104, t_13 - 0.3, lit_t=t_13, rgb=SAND_LT, font="fig", align="right",
              track=0.0))
    add(Ping(X(28), yg - GH - 60, t_13 + 0.05, r=220))
    # the shared year axis, under the glass row: year boundaries for the glasses above AND the tubes below
    ya = y + 70.0
    for v in F.S2_AXIS:
        add(Txt(str(v), X(v), ya, 80, tin, rgb=CREAM, track=0.02))
    add(Txt(F.S2_AXIS_HEAD, x - 1830, ya, 80, tin, rgb=CMUTE, align="left", track=0.06))
    add(Rule((X(30), yg - GH - 30), (X(30), y + 770), tin, dur=0.01, width=6, rgb=SAND_LT, dash=(20, 14)))
    # the $ twin: two tubes lying in chocks on the same year scale
    add(Txt(F.S2_US_HEAD, x - 1830, y + 185, 80, tin, rgb=CMUTE, align="left", track=0.03))
    yt1, yt2 = y + 300.0, y + 720.0
    add(OakLedge(X(0) - 90, x + 1830, yt1 + 95, tin))
    t_1p, t_28 = W(35, "one") - 0.05, W(35, "twenty") - 0.05
    t_2p, t_33 = W(36, "Two") - 0.05, W(36, "thirty") - 0.05
    add(HTube(X(0), yt1, 90, 35, K, tin, keys=[(t_1p + 0.2, 0.0), (t_28, F.US_1PT)], minor=1, major=5, chocks=False,
              glow_t=t_28))
    add(HTube(X(0), yt2, 90, 35, K, tin, keys=[(t_2p + 0.05, 0.0), (t_33, F.US_2PT)], minor=1, major=5, glow_t=t_33))
    for k, (yt, tl, tf) in enumerate(((yt1, t_1p, t_28), (yt2, t_2p, t_33))):
        add(Paint(F.S2_TUBE_LAB[k], x - 1830, yt - 20 - (0 if k == 0 else 80), 84, tl - 0.2, lit_t=tl, rgb=CREAM, align="left",
                  track=0.03))
        land(x - 1830, yt + 90 - (0 if k == 0 else 80), 100, F.S2_TUBE_FIG[k], tf, tin, align="left")
    hold(L(33) + 0.45, E(33), x - 20, y, strength=0.26, light=(x - 200, y - 150), dz=0.004)
    ctx.frame(W(34, "last") + 0.2, x - 10, y, zoom=0.888, strength=0.26, light=(x + 700, y - 150))
    ctx.frame(W(35, "With") + 0.2, x, y, zoom=0.888, strength=0.26, light=(x - 300, y + 350))
    hold(W(36, "Two") + 0.1, E(36) - 0.1, x + 10, y, z=0.889, strength=0.26, light=(x, y + 550), dz=0.003)

    # ================================================================== 2D  lines 37-38: capital, not just growth; 3% at -0.7% real
    x, y = ctx.st(2, 3)
    tin = L(37) - 0.8
    add(Txt(F.S2_HEAD_D, x - 1830, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    add(Txt(F.S2_NOTE_D, x - 1830, y - 560, 80, tin, rgb=CMUTE, align="left", track=0.04))
    P, GW, GH = 104.0, 92.0, 236.0
    x0 = x - 1740.0
    yt = y - 60.0
    add(OakLedge(x - 1830, x + 1830, yt, tin))
    t_cap, t_gro = W(37, "capital") - 0.1, W(37, "growth") - 0.05
    add(GlassRow(x0, yt, 30, tin, tin, w=GW, h=GH, pitch=P, runs=[(k, t_cap + 0.035 * k, 0.45) for k in range(30)]))
    lx_ = x - 1830
    t_3, t_30, t_tr = W(38, "three") - 0.05, W(38, "thirty") - 0.05, W(38, "trail") - 0.05
    add(Txt(F.S2_TOP_FIG, lx_, y - 360, 120, tin, rgb=SAND_LT, font="fig", align="left", track=0.01))
    add(Paint(F.S2_TOP_SUB, lx_ + tw(F.S2_TOP_FIG, 120, "fig", 0.01) + 40, y - 360, 90, t_gro - 0.2, lit_t=t_gro, rgb=CREAM,
              align="left", track=0.04))
    add(Paint(F.S2_EMPTY_FIG, x + 1830, y - 360, 120, t_cap - 0.2, lit_t=t_cap, rgb=CREAM, font="fig", align="right",
              track=0.01))
    g0, g1 = x0 + 24.5 * P, x0 + 29.5 * P
    add(Bracket(g0 + 8, g1 - 8, yt + 70, t_gro, tick=-34, width=10))
    add(Paint(F.S2_FROM_GROWTH, (g0 + g1) / 2, yt + 170, 88, t_gro - 0.2, lit_t=t_gro, rgb=SAND_LT, track=0.04))
    t_3, t_30, t_tr = W(38, "three") - 0.05, W(38, "thirty") - 0.05, W(38, "trail") - 0.05
    add(GlassRow(x0, y + SY, F.GLASSES_B, tin, t_3, w=GW, h=GH, pitch=P, stagger=0.02, dim_after=(t_tr, 30)))
    yl = y + 480.0
    add(Paint(F.S2_BOT_FIG, lx_, yl, 120, t_3 - 0.2, lit_t=t_3, rgb=SAND_LT, font="fig", align="left", track=0.01))
    nx_ = lx_ + tw(F.S2_BOT_FIG, 120, "fig", 0.01) + 60
    add(FracTxt(F.S2_BOT_N[0], F.S2_BOT_N[1], nx_, yl, 120, t_3, rgb=SAND_LT))
    add(Paint(F.S2_BOT_SUB, nx_ + tw("33⅓0", 120, "fig", 0.01), yl, 90, t_3 - 0.2, lit_t=t_3, rgb=CREAM, align="left",
              track=0.04))
    add(Rule((g1, yt - GH - 40), (g1, y + SY), t_30, dur=0.45, width=7, rgb=SAND_LT, dash=(22, 14)))
    add(Bracket(g1 + 10, x0 + 33 * P + GW / 2 - 6, y + SY - GH - 34, t_tr, tick=24, width=10))
    add(Paint(F.S2_REAL3_S, g1 - 50, yl - 130, 104, t_tr - 0.2, lit_t=t_tr, rgb=SAND_LT, font="fig", align="right",
              track=0.0))
    add(Paint(F.S2_MARK30, g1 - 50, yl, 96, t_30 - 0.2, lit_t=t_30, rgb=CREAM, align="right", track=0.05))
    still = F.S2_STILL30.replace(" " + F.S2_MARK30, "")
    add(Paint(still, g1 - 50 - tw(F.S2_MARK30, 96, track=0.05) - 30, yl, 96, t_tr - 0.2, lit_t=t_tr + 0.25, rgb=SAND_LT,
              align="right", track=0.05))
    hold(L(37) + 0.45, E(37), x - 10, y, strength=0.26, light=(x + 200, y - 250), dz=0.004)
    ctx.frame(W(38, "three") + 0.15, x, y, zoom=0.888, strength=0.26, light=(x - 300, y + 500))
    hold(W(38, "trail") + 0.1, E(38) - 0.1, x + 10, y, z=0.889, strength=0.26, light=(x + 900, y + 450), dz=0.002)

    # ================================================================== 2E  line 39: real years are uneven
    x, y = ctx.st(2, 4)
    tin = L(39) - 0.9
    add(Txt(F.S2_HEAD_E, x - 1830, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    add(Txt(F.S2_NOTE_E, x - 1830, y - 560, 80, tin, rgb=CMUTE, align="left", track=0.04))
    n_ = len(F.S2_UNEVEN)
    cw, gap, chh = 250.0, 28.0, 900.0
    sx0 = x - (n_ * (cw + gap) - gap) / 2
    t_jump = W(39, "not") - 0.05
    add(ReturnStrip(sx0, y + 790, [F.S2_STEADY] * n_, [cw] * n_, chh, tin, gap=gap, bar_k=0.42 * chh, mid=0.50,
                    values2=(t_jump, F.S2_UNEVEN), steady=(F.S2_STEADY, tin)))
    add(Txt(F.S2_STEADY_S, sx0, y - 160, 84, tin, rgb=CREAM, align="left", track=0.04))
    add(Rule((sx0 + tw(F.S2_STEADY_S, 84) + 40, y - 188), (sx0 + tw(F.S2_STEADY_S, 84) + 260, y - 188), tin, dur=0.01,
             width=6, rgb=CREAM, dash=(18, 12)))
    hold(L(39) + 0.40, E(39) - 0.15, x - 10, y, strength=0.26, light=(x, y + 300), dz=0.004)

    # ================================================================== 2F  line 40: same cards, another order; NEXT and out LEFT
    x, y = ctx.st(2, 5)
    tin = L(40) - 1.0
    add(Txt(F.S2_HEAD_F, x + 1830, y - 640, 112, tin, rgb=CMUTE, align="right", track=0.10))
    cw, gap, chh = 196.0, 24.0, 300.0
    sx0 = x - 1200.0
    perm = list(range(n_))[::-1]
    t_sw = L(40) + 0.55
    for k, (yb_, lab) in enumerate(((y - 110, F.S2_ROW_LAB[0]), (y + 790, F.S2_ROW_LAB[1]))):
        ok = [(t_sw, perm)] if k == 1 else []
        add(ReturnStrip(sx0, yb_, F.S2_UNEVEN, [cw] * n_, chh, tin, gap=gap, bar_k=0.40 * chh, mid=0.5, order_keys=ok,
                        swap_dur=0.9, lift=90))
        add(Txt(lab, x - 1830, yb_ - chh / 2 + 30, 90, tin, rgb=CREAM, align="left", track=0.06))
    if True:
        add(OakLedge(sx0 - 60, sx0 + n_ * (cw + gap) + 40, y - 110, tin))
    t_mat, t_avg = W(40, "matter") - 0.05, W(40, "average") - 0.05
    add(Paint(F.S2_ORDER_S, x + 150, y + 300, 220, t_mat - 0.25, lit_t=t_mat, rgb=SAND_LT, font="fig", track=0.0))
    add(Paint(F.S2_AVG_S, x + 150, y + 410, 88, t_avg - 0.25, lit_t=t_avg, rgb=CREAM, track=0.06))
    add(Paint(F.NEXT_III[0] + " · " + F.NEXT_III[1], x - 1830, y - 640, 96, t_avg - 0.45, lit_t=t_avg - 0.25,
              rgb=SAND_LT, align="left", track=0.05))
    add(Arrow((x - 900, y - 560), (x - 1830, y - 560), t_avg - 0.25, dur=0.5, width=16, head=80, rgb=SAND_LT))
    hold(L(40) + 0.48, E(40) - 0.15, x + 10, y, strength=0.26, light=(x + 100, y + 150), dz=0.004)
    add(Veil(ctx.board, x - 2400, y - 1000, x + 2400, y + 1000, E(40) + 0.1, strength=0.30))
