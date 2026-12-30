"""Chapter 3  III · THE ORDER OF RETURNS  (lines 41-58: two retirees with $1M each, $40,000 in year one then +3% a year,
the same 30 yearly returns averaging 6% in opposite order (ILLUSTRATION · NOT REAL DATA): bad years first -> empty in year
23; bad years last -> ≈ $1.8M; why: withdrawals sell while prices are down; Bengen's "logical fallacy" (Oct 1994);
Morningstar's simulations (3 Dec 2025): nearly 70% of failures were down by year 5, about 4% after five good years; the
worst start year (1966): prices up more than 25% in five years, yet 4% lasted 33 years -> OPEN QUESTION A answered).
Shelf 3 (y = 6,000), travelled LEFT -> RIGHT: stations 3A..3F at x = 0, 5400 ... 27,000.

Stations (ctx.st(3, k), k = 0..5 in visiting order):
    A k=0  lines 41-44  TWO RETIREES: two oak ledges, RETIREE A above, RETIREE B below, each with a strip of 30 return
                        cards lying face down; on "million" 25 glasses fill ($1M EACH = 25 GLASSES OF $40,000); on "forty"
                        the first withdrawal glass ($40,000 IN YEAR 1), on "three" two more that grow (+3%: $41,200 /
                        $42,436); on "thirty" both strips turn face up (gold bars up for gains, pale bars down for losses:
                        no figures yet); AVERAGE: 6% A YEAR on "averaging"; on "order" B's cards slide end for end.
    B k=1  lines 45-47  RETIREE A: A's strip over A's pot (25 glasses of $40,000); the three loss cards light and get their
                        figures on "twenty" / "ten" / "six" while the pot drains a year at a time; +8% × 27 on "eight"; the
                        year cursor runs on along the cards, the pot draining in step, to card 23: YEAR 23 · THE POT IS
                        EMPTY on "twenty-three" (cards 24-30 dim).
    C k=2  lines 48-49  RETIREE B: B's strip (losses last) over B's pot (a rack of 78): the pot rises through the good
                        years, then three losses on "bad years last"; ≈ $1.8 MILLION and ≈ 46 GLASSES on "one point
                        eight"; A: EMPTY IN YEAR 23 beside it; three cards RETURNS: SAME · AVERAGE: SAME · ORDER: REVERSED
                        lit on their words.
    D k=3  lines 50-51  WHY THE ORDER MATTERS: six glasses lose a fifth of their sand (PRICES −20%); on "sell" glass 1
                        and a quarter of glass 2 go into the one-year measure (1¼ GLASSES SOLD); on "never" the rest
                        recover, the sold glass stays a dashed outline; then the camera pushes in on Bengen's sentence
                        (RECREATION, Oct 1994), highlighted on "averages" and "logical".
    E k=4  lines 52-54  MORNINGSTAR · DEC 2025 · SIMULATIONS: 1,000 thin tubes fill (one per trial; pass = at least 900 end
                        with money left), 100 run dry and turn pale on "same"; two share tubes on brass clips: THE TRIALS
                        THAT RAN OUT: NEARLY 70% (on "seventy") INVESTMENTS DOWN BY YEAR 5; GAINS IN THE FIRST 5 YEARS:
                        ABOUT 4% (on "four") LATER RAN OUT.
    F k=5  lines 55-58  WHEN PRICES JUMP EARLY: a thermometer of prices rises from "Inflation"; 1966 · BENGEN'S WORST START
                        YEAR on "worst"; MORE THAN +25% on "twenty-five" (Morningstar, Dec 2025); 1E's tube at 33 years
                        over the 30-year goal: EVEN SO: 4% LASTED 33 YEARS (Bengen) on "thirty-three"; a NEW lying glass A
                        stands up on "almost" and is ringed: QUESTION A · ANSWERED; NEXT: IV and the gold arrow out RIGHT.
Every number comes from ctx.F (the STAGE-2 BLOCK); facts land at once (Land with "?" until spoken, or lit Paint/Card);
glasses, sand and tubes move as pictures, and the pots' year cursors move in step with the cards. Nothing here is keyed
after E(58) + 0.4; scene.py adds the turn (U3, J4).
"""
import kit
from kit import Txt

from items import (CMUTE, CREAM, INK, SAND_DEEP, SAND_LT, Arrow, Card, GlassRow, HTube, KeyGlasses, LyingGlass, OakLedge,
                   Paint, Ping, PotRack, RecPage, ReturnStrip, Ring, Rule, SandTube, TrialGrid, TubeRow, Thermometer, Veil,
                   wrap_words)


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

    # the 30 return cards: 3 wide loss cards (ids 0-2) and 27 narrow gain cards (ids 3-29), A's order = ids 0..29
    NC = len(F.S3_RET)
    CW = [215.0] * 3 + [84.0] * (NC - 3)
    CH, CG = 200.0, 8.0
    SX = 1350.0                                            # a strip starts at x - SX (the plate sits left of it)
    labels = [F.S3_RET_S[i] if i < 3 else "" for i in range(NC)]
    REV = list(range(NC))[::-1]

    def plate(x, yl, letter, tin, lit_t=None):
        add(Txt(F.S3_WHO[0], x - 1830, yl - 150, 80, tin, rgb=CMUTE, align="left", track=0.08))
        add(Paint(letter, x - 1830, yl - 20, 170, tin, lit_t=lit_t, ghost=lit_t is not None, rgb=CREAM, font="fig",
                  align="left", track=0.0))

    # ================================================================== 3A  lines 41-44: two retirees, the same 30 cards
    x, y = ctx.st(3, 0)
    tin = L(41) - 0.8
    add(Txt(F.S3_HEAD_A, x - 1830, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    add(Txt(F.S3_NOTE, x - 1830, y - 560, 80, tin, rgb=CMUTE, align="left", track=0.03))
    t_who = W(41, "retirees") + 0.2
    t_face, t_avg, t_ord = W(43, "thirty") - 0.05, W(43, "averaging") - 0.05, W(44, "order") - 0.05
    ya, yb = y - 200.0, y + 170.0
    for (yl, letter, ok, tf) in ((ya, F.S3_WHO[1], [], t_face), (yb, F.S3_WHO[2], [(t_ord, REV)], t_face + 0.18)):
        add(OakLedge(x - SX - 40, x + 1830, yl, tin))
        add(ReturnStrip(x - SX, yl, F.S3_RET, CW, CH, tin, gap=CG, face_t=tf, order_keys=ok, swap_dur=0.75, lift=70))
        plate(x, yl, letter, tin, lit_t=t_who)
    add(Paint(F.S3_AVG_S, x + 1830, y - 440, 100, t_avg - 0.3, lit_t=t_avg, rgb=SAND_LT, font="fig", align="right",
              track=0.0))
    # the money: $1M each = 25 glasses of $40,000; the withdrawals grow 3% a year
    t_mil, t_40, t_3 = W(41, "million") - 0.05, W(42, "forty") - 0.05, W(42, "three") - 0.05
    add(Paint(F.S3_POT_S, x - 1830, y + 560, 84, t_mil - 0.2, lit_t=t_mil, rgb=CREAM, align="left", track=0.03))
    add(GlassRow(x - 1790, y + SY, 25, tin, t_mil, w=80, h=170, pitch=92, stagger=0.02, glow_t=t_mil + 0.25))
    gx = [x + 760, x + 1160, x + 1560]
    gh = [200.0 * (1 + F.INFL_US) ** k for k in range(3)]
    add(Paint(F.S3_SPEND[0], x + 560, y + 330, 88, t_40 - 0.2, lit_t=t_40, rgb=CREAM, align="left", track=0.03))
    add(Paint(F.S3_SPEND[1], x + 560, y + 430, 88, t_3 - 0.2, lit_t=t_3, rgb=SAND_LT, align="left", track=0.03))
    for k in range(3):
        add(GlassRow(gx[k], y + SY, 1, tin, t_40 if k == 0 else t_3 + 0.15 * k, w=100, h=gh[k], pitch=100,
                     glow_t=(t_40 if k == 0 else t_3 + 0.15 * k) + 0.2))
        add(Paint(F.S3_SPEND_W[k], gx[k], y + 560, 80, (t_40 if k == 0 else t_3) - 0.2,
                  lit_t=t_40 if k == 0 else t_3 + 0.15 * k, rgb=CREAM if k == 0 else SAND_LT, track=0.02))
        if k:
            mx = (gx[k - 1] + gx[k]) / 2
            add(Txt(F.S3_STEP, mx, y + 680, 80, t_3 + 0.1 * k, rgb=SAND_LT, track=0.02))
            add(Arrow((mx - 90, y + 715), (mx + 90, y + 715), t_3 + 0.1 * k, dur=0.3, width=9, head=40, rgb=SAND_LT))
    hold(L(41) + 0.45, E(41), x + 10, y, strength=0.26, light=(x - 600, y + 300), dz=0.004)
    ctx.frame(W(42, "forty") + 0.15, x + 10, y, zoom=0.888, strength=0.26, light=(x + 900, y + 450))
    ctx.frame(W(43, "thirty") + 0.1, x, y, zoom=0.888, strength=0.26, light=(x + 200, y - 50))
    hold(W(44, "order") + 0.05, E(44) + 0.15, x + 10, y, z=0.889, strength=0.26, light=(x + 200, y + 50), dz=0.002)

    # ================================================================== 3B  lines 45-47: retiree A, the losses first
    x, y = ctx.st(3, 1)
    tin = L(45) - 0.8
    add(Txt(F.S3_HEAD_B, x - 1830, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    add(Txt(F.S3_NOTE, x - 1830, y - 560, 80, tin, rgb=CMUTE, align="left", track=0.03))
    ty = [W(45, "twenty") - 0.05, W(45, "ten") - 0.05, W(45, "six") - 0.05]
    t8, t27, t23 = W(46, "eight") - 0.05, W(46, "twenty") - 0.05, W(47, "twenty") - 0.05
    nA = F.SEQ_A_EMPTY_YEAR                                # 23
    for k in range(3, nA):                                 # years 4 .. 23: in step, from "twenty-seven" to "twenty-three"
        ty.append(t27 + 0.25 + (t23 - t27 - 0.25) * (k - 3) / (nA - 4))
    assert abs(ty[nA - 1] - t23) < 1e-6
    ya = y - 200.0
    add(OakLedge(x - SX - 40, x + 1830, ya, tin))
    add(ReturnStrip(x - SX, ya, F.S3_RET, CW, CH, tin, gap=CG, labels=labels, lab_t=ty[:3] + [1e9] * (NC - 3),
                    cursor=[(ty[k], k) for k in range(nA)], dim=[(t23 + 0.2, k) for k in range(nA, NC)],
                    run=(F.S3_RUN_S, t8, list(range(3, NC)))))
    plate(x, ya, F.S3_WHO[1], tin)
    path = [(tin, 25.0)] + [(ty[k], F.S3_POT_A[k]) for k in range(nA)]
    add(PotRack(x - 1440, y + SY, 25, 25, tin, path, w=100, h=210, pitch=120, step=0.28))
    add(Txt(F.S3_GLASS_S, x - 1830, y + 520, 84, tin, rgb=CREAM, align="left", track=0.04))
    add(Txt(F.S3_WITHDRAW_S, x - 1830, y + 110, 84, tin, rgb=CMUTE, align="left", track=0.03))
    add(Txt(F.S3_A_YEAR_S[0], x + 860, y + 300, 112, tin, rgb=CREAM, align="left", track=0.06))
    land(x + 860 + tw(F.S3_A_YEAR_S[0], 112, track=0.06) + 50, y + 300, 300, F.S3_A_YEAR, t23, tin)
    add(Paint(F.S3_A_YEAR_S[1], x + 860, y + 420, 96, t23 - 0.2, lit_t=t23, rgb=SAND_LT, align="left", track=0.05))
    hold(L(45) + 0.45, E(45), x + 10, y, strength=0.26, light=(x - 900, y), dz=0.004)
    ctx.frame(W(46, "Then") + 0.1, x + 10, y, zoom=0.888, strength=0.26, light=(x + 300, y + 200))
    hold(W(47, "Retiree") + 0.1, E(47) - 0.1, x + 10, y, z=0.889, strength=0.26, light=(x + 700, y + 300), dz=0.002)

    # ================================================================== 3C  lines 48-49: retiree B, the losses last
    x, y = ctx.st(3, 2)
    tin = L(48) - 0.8
    add(Txt(F.S3_HEAD_C, x - 1830, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    add(Txt(F.S3_NOTE, x - 1830, y - 560, 80, tin, rgb=CMUTE, align="left", track=0.03))
    tb0, tb1 = L(48) + 0.40, L(48) + 1.00
    tyb = [tb0 + (tb1 - tb0) * k / 26.0 for k in range(27)] + [W(48, "bad") + 0.02, W(48, "years") + 0.02,
                                                              W(48, "last") + 0.02]
    t18 = W(48, "one") - 0.05
    ya = y - 200.0
    add(OakLedge(x - SX - 40, x + 1830, ya, tin))
    add(ReturnStrip(x - SX, ya, F.S3_RET, CW, CH, tin, gap=CG, labels=labels, order=REV,
                    cursor=[(tyb[k], REV[k]) for k in range(NC)], run=(F.S3_RUN_S, tin, list(range(3, NC)))))
    plate(x, ya, F.S3_WHO[2], tin)
    path = [(tin, 25.0)] + [(tyb[k], F.S3_POT_B[k]) for k in range(NC)]
    add(PotRack(x - 1780, y + SY, 78, 26, tin, path, w=74, h=150, pitch=88, row_pitch=180, step=0.22))
    land(x + 1830, y + 430, 140, F.S3_B_END, t18, tin, align="right")
    add(Paint(F.S3_B_GL_S, x + 1830, y + 530, 84, t18 - 0.2, lit_t=t18 + 0.1, rgb=CREAM, align="right", track=0.03))
    add(Paint(F.COMPUTED, x + 1830, y + 620, 80, t18 - 0.2, lit_t=t18 + 0.1, rgb=CMUTE, align="right", track=0.06))
    add(Txt(F.S3_A_SHORT, x + 1830, y + 740, 84, tin, rgb=CMUTE, align="right", track=0.04))
    add(Ping(x + 1300, y + 380, t18 + 0.05, r=220))
    tsame = [W(49, "returns") - 0.05, W(49, "average") - 0.05, W(49, "order") - 0.05]
    for k, s_ in enumerate(F.S3_SAME):
        add(Card(x - 1830 + k * 1230, y + 90, 1150, 190, tin, tsame[k], s_, [], size=96, title_rgb=INK if k < 2 else SAND_DEEP))
    hold(L(48) + 0.33, E(48), x + 10, y, strength=0.26, light=(x - 600, y + 450), dz=0.004)
    ctx.frame(W(48, "ends") + 0.1, x + 10, y, zoom=0.888, strength=0.26, light=(x + 900, y + 450))
    hold(W(49, "Same") + 0.1, E(49) - 0.1, x + 10, y, z=0.889, strength=0.26, light=(x, y + 100), dz=0.002)

    # ================================================================== 3D  lines 50-51: selling low; Bengen's warning (push-in)
    x, y = ctx.st(3, 3)
    tin = L(50) - 0.8
    add(Txt(F.S3_HEAD_D, x - 1830, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10, t_out=L(51) - 0.45))
    add(Txt(F.S3_NOTE_D, x - 1830, y - 560, 80, tin, rgb=CMUTE, align="left", track=0.03, t_out=L(51) - 0.45))
    qsz = 64
    pw, ph = 1640.0, 1180.0
    qlines = wrap_words(res, F.S3_FALLACY_Q, qsz, pw * 0.84, "serif")
    k_avg = next(i for i, s_ in enumerate(qlines) if "average" in s_)
    add(RecPage(x - 990, y + 110, pw, ph, tin, qlines, size=qsz, header=F.S3_FALLACY_HEAD, footer=F.S3_FALLACY_FOOT,
                hi=[(k_avg, W(51, "averages") - 0.05), (0, W(51, "logical") - 0.05)], at=0, rows=10, rot=-0.6, hsize=74,
                lead=1.45))
    t_drop, t_sell, t_rec = W(50, "hurt") + 0.15, W(50, "sell") - 0.05, W(50, "never") - 0.05
    gxs = [x + 230 + 205 * k for k in range(6)]
    fall = 1 + F.S3_FALL                                   # 0.8: what a full glass is worth after the fall
    keys = []
    for k in range(6):
        ks = [(tin, 1.0), (t_drop, 1.0), (t_drop + 0.5, fall)]
        if k == 0:
            ks += [(t_sell, fall), (t_sell + 0.6, 0.0)]
        elif k == 1:
            rest = fall - (F.S3_SELL_GL - 1) * fall       # a quarter of its sand (worth 0.2) is sold too: 0.8 -> 0.6
            ks += [(t_sell + 0.3, fall), (t_sell + 0.9, rest), (t_rec, rest), (t_rec + 0.6, rest / fall)]
        else:
            ks += [(t_rec, fall), (t_rec + 0.6, 1.0)]
        keys.append(ks)
    add(KeyGlasses(gxs, y + SY, 165, 350, tin, keys, sold=[(t_sell + 0.6, 0)]))
    add(SandTube(x + 1600, y + SY, 190, 430, tin, keys=[(tin, 0.0), (t_sell + 0.05, 0.0), (t_sell + 1.0, 1.0)], ticks=4,
                 major=4, glow_t=t_sell + 1.0))
    add(Txt("1 YEAR", x + 1600, y + 320, 84, tin, rgb=CREAM, track=0.05))
    add(Arrow((x + 260, y + 380), (x + 1400, y + 380), t_sell, dur=0.6, width=12, head=56, rgb=SAND_LT))
    lx = x + 720
    add(Paint(F.S3_PRICES_DOWN, lx, y - 400, 120, t_drop - 0.2, lit_t=t_drop, rgb=CREAM, font="fig", align="left",
              track=0.0))
    add(Paint(F.S3_SOLD_S[0], lx, y - 220, 110, t_sell - 0.2, lit_t=t_sell, rgb=SAND_LT, font="fig", align="left",
              track=0.0))
    add(Paint(F.S3_SOLD_S[1], lx, y - 120, 84, t_sell - 0.2, lit_t=t_sell, rgb=CREAM, align="left", track=0.03))
    add(Paint(F.S3_RECOVER_S[0], lx, y + 60, 110, t_rec - 0.2, lit_t=t_rec, rgb=CREAM, font="fig", align="left",
              track=0.0))
    add(Paint(F.S3_RECOVER_S[1], lx, y + 160, 84, t_rec - 0.2, lit_t=t_rec + 0.3, rgb=SAND_LT, align="left", track=0.03))
    hold(L(50) + 0.45, E(50), x + 10, y, strength=0.26, light=(x + 900, y + 100), dz=0.004)
    ctx.frame(L(51) + 0.35, x - 990, y + 110, w=1700, h=1240, zoom=1.15, strength=0.32, light=(x - 990, y + 50))
    ctx.frame(E(51) - 0.1, x - 980, y + 110, w=1700, h=1240, zoom=1.165, strength=0.32, light=(x - 990, y + 50))

    # ================================================================== 3E  lines 52-54: Morningstar's simulations (3 Dec 2025)
    x, y = ctx.st(3, 4)
    tin = L(52) - 0.8
    add(Txt(F.S3_HEAD_E, x - 1830, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    add(Txt(F.S3_NOTE_E, x - 1830, y - 560, 80, tin, rgb=CMUTE, align="left", track=0.03))
    cols, rows, cw, chh = 40, 25, 38.0, 38.0
    gx0, gy0 = x - 1745.0, y - 170.0
    t_sim, t_same = W(52, "simulations") - 0.05, W(52, "same") - 0.05
    failed = [i for i in range(1000) if ((i * 7919 + 13) % 1000) < 100]          # 100 of the 1,000 (scattered)
    assert len(failed) == F.MSTAR_TRIALS - F.MSTAR_SUCCESS_MIN
    add(TrialGrid(gx0, gy0, cols, rows, cw, chh, tin, t_sim, failed=failed, fail_t=t_same,
                  tray=(x - 1830, gy0 - 70, x - 170, y + SY)))
    add(Paint(F.S3_TRIALS_S[0], x - 1830, y - 400, 88, t_sim - 0.2, lit_t=t_sim, rgb=CREAM, align="left", track=0.04))
    add(Paint(F.S3_TRIALS_S[1], x - 1830, y - 310, 80, t_sim - 0.2, lit_t=t_sim + 0.2, rgb=CMUTE, align="left", track=0.03))
    t70, t_lost = W(53, "seventy") - 0.05, W(53, "lost") - 0.05
    t_aft, t_later, t4 = W(54, "After") - 0.05, W(54, "later") - 0.05, W(54, "four") - 0.05
    rx = x - 40.0
    PPU = 17.5
    add(Paint(F.S3_FAILED_HEAD, rx, y - 420, 88, tin, lit_t=L(53) - 0.05, ghost=True, rgb=CREAM, align="left", track=0.04))
    add(HTube(rx + 40, y - 310, 90, 100, PPU, tin, keys=[(t70 - 0.1, 0.0), (t70 + 0.6, 100 * F.S3_FAIL_FILL)], minor=10,
              major=50, chocks="clips", glow_t=t70 + 0.6))
    land(rx, y - 90, 150, F.S3_FAIL_FIG, t70, tin, align="left")
    add(Paint(F.S3_FAIL_SUB, rx, y + 10, 84, t_lost - 0.2, lit_t=t_lost, rgb=CREAM, align="left", track=0.03))
    add(Paint(F.S3_GOOD_HEAD, rx, y + 180, 88, t_aft - 0.2, lit_t=t_aft, rgb=CREAM, align="left", track=0.04))
    add(HTube(rx + 40, y + 290, 90, 100, PPU, tin, keys=[(t4 - 0.1, 0.0), (t4 + 0.4, 100 * F.S3_GOOD_FILL)], minor=10,
              major=50, chocks="clips", glow_t=t4 + 0.4))
    land(rx, y + 510, 150, F.S3_GOOD_FIG, t4, tin, align="left")
    add(Paint(F.S3_GOOD_SUB, rx, y + 610, 84, t_later - 0.2, lit_t=t_later, rgb=CREAM, align="left", track=0.03))
    hold(L(52) + 0.45, E(52), x + 10, y, strength=0.26, light=(x - 900, y + 200), dz=0.004)
    ctx.frame(W(53, "seventy") + 0.1, x + 10, y, zoom=0.888, strength=0.26, light=(x + 800, y - 200))
    hold(W(54, "After") + 0.1, E(54) - 0.1, x + 10, y, z=0.889, strength=0.26, light=(x + 800, y + 350), dz=0.002)

    # ================================================================== 3F  lines 55-58: inflation early; 1966; loop A answered
    x, y = ctx.st(3, 5)
    tin = L(55) - 0.8
    add(Txt(F.S3_HEAD_F, x - 1830, y - 640, 112, tin, rgb=CMUTE, align="left", track=0.10))
    t_inf, t_worst, t_25, t_first = W(55, "Inflation") + 0.1, W(56, "worst") - 0.05, W(56, "twenty") - 0.05, W(56, "first") - 0.05
    t_even, t_33 = W(57, "Even") - 0.05, W(57, "thirty") - 0.05
    t_stand, t_next = W(58, "almost") - 0.05, W(58, "today") - 0.45
    add(Thermometer(x - 1650, y + SY, 1150, 30, tin, keys=[(t_inf, 0.0), (t_25, 26.0)], labels=dict(F.S3_THERMO_TICKS),
                    minor=5, mark=(25.0, t_25)))
    add(Txt(F.S3_THERMO_S, x - 1545, y - 410, 84, tin, rgb=CREAM, track=0.06))
    cx1 = x - 1240
    add(Paint(F.S3_1966_SUB, cx1, y - 400, 80, t_worst - 0.2, lit_t=t_worst, rgb=CMUTE, align="left", track=0.04))
    add(Paint(F.S3_1966, cx1, y - 250, 150, t_worst - 0.2, lit_t=t_worst, rgb=SAND_LT, font="fig", align="left",
              track=0.0))
    land(cx1, y - 70, 110, F.S3_INFL_FIG, t_25, tin, align="left")
    add(Paint(F.S3_INFL_SUB, cx1, y + 30, 84, t_first - 0.2, lit_t=t_first, rgb=CREAM, align="left", track=0.04))
    add(Paint(F.S3_INFL_SRC.split(" (")[0], cx1, y + 120, 80, t_25 - 0.2, lit_t=t_25 + 0.1, rgb=CMUTE, align="left",
              track=0.04))
    # 1E's tube, at 22 px a year: 33 years over the 30-year goal
    txx = x + 250.0
    tr = add(TubeRow(txx, y + SY, [("short", F.BENGEN_SHORTEST_50_50)], tin, t_33 - 0.7, w=70, pitch=60,
                     px_per_year=22.0, cap=40, fill_dur=0.7, sfx=True))
    gy = tr.y_of(30)
    add(Rule((txx - 120, gy), (txx + 120, gy), tin, dur=0.01, width=7, rgb=(236, 232, 216), dash=(24, 16)))
    add(Txt(F.S3_GOAL_S, txx + 70, gy + 100, 80, tin, rgb=CREAM, align="left", track=0.03))
    add(Paint(F.S3_EVENSO_FIG, txx, tr.y_of(33) - 60, 96, t_33 - 0.2, lit_t=t_33, rgb=SAND_LT, font="fig", track=0.0))
    add(Paint(F.S3_EVENSO[0], cx1, y + 330, 84, t_even - 0.2, lit_t=t_even, rgb=CREAM, align="left", track=0.04))
    land(cx1, y + 480, 150, F.S3_EVENSO[1], t_33, tin, align="left")
    add(Paint(F.S3_EVENSO_SRC, cx1, y + 580, 80, t_33 - 0.2, lit_t=t_33 + 0.1, rgb=CMUTE, align="left", track=0.04))
    # OPEN QUESTION A: a NEW lying glass stands up (1B's stays lying) and is ringed
    gxA = x + 1080
    add(LyingGlass(gxA, y + SY, 400, 860, tin, F.S3_LOOP_A[0][-1], lit_t=tin, stand_t=t_stand))
    add(Ring(gxA, y + SY - 430, 330, t_stand + 0.75, width=12, ry=520))
    add(Ping(gxA, y + SY - 500, t_stand + 0.8, r=260))
    add(Card(x + 310, y - 300, 1520, 340, tin, t_stand + 0.2, F.S3_LOOP_A[0], list(F.S3_LOOP_A[1:]), size=96, sub_size=84,
             title_rgb=SAND_DEEP, sub_rgb=INK))
    add(Paint(F.NEXT_IV[0] + " · " + F.NEXT_IV[1], x + 1830, y - 640, 96, t_next - 0.2, lit_t=t_next, rgb=SAND_LT,
              align="right", track=0.05))
    add(Arrow((x + 900, y - 560), (x + 1830, y - 560), t_next, dur=0.5, width=16, head=80, rgb=SAND_LT))
    hold(L(55) + 0.45, E(55), x + 10, y, strength=0.26, light=(x - 1300, y + 100), dz=0.003)
    ctx.frame(W(56, "worst") + 0.1, x + 10, y, zoom=0.888, strength=0.26, light=(x - 1000, y - 100))
    ctx.frame(W(57, "Even") + 0.1, x + 10, y, zoom=0.888, strength=0.26, light=(x - 600, y + 350))
    ctx.frame(W(58, "almost") + 0.2, x + 10, y, zoom=0.889, strength=0.26, light=(x + 1000, y + 100))
    hold(W(58, "So") + 0.1, E(58) - 0.15, x + 15, y, z=0.890, strength=0.26, light=(x + 900, y - 150), dz=0.002)
    add(Veil(ctx.board, x - 2400, y - 1000, x + 2400, y + 1000, E(58) + 0.1, strength=0.30))
