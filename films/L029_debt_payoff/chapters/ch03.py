"""Chapter 3  III · THE RACE  (lines 29-46).  Row 3 (y = 5,400), travelled LEFT -> RIGHT: panels 3A..3F at x = 0,
5,400 ... 27,000. The race 1B paused at month 5 is run to the end, month by month, from the model's real balances
(F.bal(F.A / F.SN, k, month)); ONE MARK = $1,000 on every panel with tanks.

Panels (ctx.st(3, k), k = 0..5 in visiting order):
    A k=0  lines 29-30  THE TWO RULES: two rigs side by side (as 1B, bigger), full at month 0: AVALANCHE lights on
                        "avalanche", AIM: HIGHEST RATE on "highest" (Card A's lever vermilion, a dashed ring, its 24%
                        vermilion), the order badges 1-4 stuck on the glass light on "first"; SNOWBALL on "snowball",
                        AIM: SMALLEST BALANCE on "smallest" (Card B's lever, $1,500 vermilion), its badges on "first"
    B k=1  lines 31-32  THE ROLL (the snowball's first, months 3 -> 9 on a month dial): every payment as a flow out of its
                        valve into a brass header to the pump, width = dollars (one scale); on "every minimum" every
                        valve opens and the flows run (grey = minimums, vermilion = Card B's minimum + the extra); on
                        "gone" Card B runs dry (month 5: the glass rings clean, its lever closes, its flow stops); on
                        "rolls" a vermilion arrow jumps along the header to the loan, whose lever turns vermilion and
                        whose flow widens from $160 to ≈ $483 a month; on "speed" ×3.0 and the loan drains faster
    C k=2  lines 33-35  THE AVALANCHE, MONTH BY MONTH: one rig with dripping taps runs months 0 -> 30 on the dial (the
                        clock keyed so 21, 23, 25 and 30 land on their words); the vermilion lever moves on each time a
                        tank runs dry (a roll arrow along the manifold) and MONTH 21 / 23 / 25 / 30 land on the plates
    D k=3  lines 36-37  20 MONTHS, NOTHING CROSSED OFF: twenty small cells (months 1-20, the four balances in each, one
                        scale) fill in a sweep on "Notice"; 20 MONTHS on "twenty"; CROSSED OFF: 0 on "crossed";
                        MONTH 20: CARD A STILL OWES $145 with a ring on "single"; the 21st cell (Card A empty, a vermilion
                        tick) shows on "going"
    E k=4  lines 38-40  THE SNOWBALL, MONTH BY MONTH: the same rig runs 0 -> 31 (5, 14, 26, 31 on their words, plates);
                        then a chart recorder draws the interest paid so far, snowball minus avalanche, month by month
                        (F.GAP_CUM) from "While" to "growing"; it flattens on "stops", a ring at month 26 (Card A gone)
    F k=5  lines 41-46  FINAL SCORE: two interest cylinders on one scale: the avalanche's 4.47 marks (30 MONTHS, ≈ $4,470)
                        and the snowball's 5.06 (31 MONTHS, ≈ $5,055) fill on their words; on "five hundred" the
                        snowball's extra 0.59 marks turn vermilion, ≈ $587, AND 1 MONTH; MATH WINNER: AVALANCHE on
                        "wins"; ≈ 13% MORE on "thirteen"; FIRST TANK EMPTY on one month scale: MONTH 5 vs MONTH 21 and a
                        bracket 16 MONTHS on "sixteen" (1B's plates paid off); a vermilion ? on "matter", the tag WHAT
                        RESEARCH SAYS · CHAPTER IV on "Researchers", the arrow out RIGHT
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or on plates at their words; the month
dials are clocks; tank levels and flow widths are the model's month-by-month numbers. Nothing here may be added after
E(46) + 0.4; scene.py adds the turn (U3, J4).
"""
import kit
from kit import Txt

from items import (DEBT, DEBT_INK, INK, MUTE, VERM, VERM_DEEP, Arrow, Badge, Bracket, ChartRecorder, Fitting, FlowPipe,
                   LitTxt, Manifold, MonthCells, MonthDial, Plate, Ring, Tank, TankBand, TimePipe, Rule)

GREY_FLOW = (150, 156, 162)


def piecewise(keys):
    """a clock through (t, month) keys: month 0 before the first key, linear between keys, held after the last"""
    def f(t):
        if t <= keys[0][0]:
            return float(keys[0][1])
        for (t0, m0), (t1, m1) in zip(keys, keys[1:]):
            if t <= t1:
                return m0 + (m1 - m0) * (t - t0) / max(1e-6, t1 - t0)
        return float(keys[-1][1])
    return f


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note, Land = ctx.add, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731

    def tag(text, x, y, t, size=84, left=True):
        tg = kit.Tag(text, 0, 0, size, t, rgb=VERM, text_rgb=(255, 255, 255))
        tg.x = x + (tg.width(res) / 2 if left else 0)
        tg.y = y
        return add(tg)

    def race_rig(xs, base, w, ppm, sim, clock, t_lay, t_go, aims, seed, taps=False):
        """four tanks draining from the real balances on `clock`; aims = [(k, t_on, t_off)] paints the lever
        vermilion while the extra is aimed there; dry rings when each runs dry (returns the dry times)"""
        dry = {}
        for (k, t_on, t_off) in aims:
            dry[k] = t_off
        for k in range(4):
            lev = (lambda k_: (lambda t: F.bal(sim, k_, clock(t))))(k)
            on = next(((a, b) for (kk, a, b) in aims if kk == k), (None, None))

            def opn(t, k_=k, on_=on):
                if t < t_go:
                    return 0.12
                if on_[1] is not None and t >= on_[1]:
                    return 0.0
                return 0.95 if (on_[0] is not None and t >= on_[0]) else 0.38
            drip = (lambda k_: (lambda t: (0.5 + 1.6 * F.TAP_SPEED[k_] / 0.24) if F.bal(sim, k_, clock(t)) > 1 else 0.0))(k)
            add(Tank(xs[k], base, w, ppm, 10_000, lev, t_lay, drip=drip if taps else 0.0, tap=taps, seed=seed + k, open=opn,
                     aim_t=on[0], aim_off=on[1], dry_t=dry.get(k)))
        return dry

    # ================================================================ A  the two rules: lines 29-30
    ax, ay = ctx.st(3, 0)
    t_lay = L(29) - 0.6
    t_av, t_hi, t_f1 = W(29, "avalanche"), W(29, "highest"), W(29, "first")
    t_sn, t_sm, t_f2, t_bal = W(30, "snowball"), W(30, "smallest"), W(30, "first"), W(30, "balance")
    t_rate1 = W(29, "rate")
    ppm_a, tw_a, pitch_a = 44.0, 190.0, 330.0
    base_a = ay + 250
    rigs = ((ax - 900, F.AVAL_POS, F.AVAL[0], "AVALANCHE", "AIM: HIGHEST RATE", t_av, t_hi, t_f1, "rate"),
            (ax + 900, F.SNOW_POS, F.SNOW[0], "SNOWBALL", "AIM: SMALLEST BALANCE", t_sn, t_sm, t_f2, "bal"))
    for (cx_, pos, aim_k, name, rule, t_name, t_aim, t_first, what) in rigs:
        xs = [cx_ - 1.5 * pitch_a + pitch_a * k for k in range(4)]
        add(LitTxt(name, cx_, ay - 590, 150, t_lay, t_name - 0.05, rgb=INK, track=0.08))
        add(Plate(cx_, ay - 440, 820, 112, t_lay, t_aim - 0.05, rule, size=78, align="center"))
        for k in range(4):
            add(Tank(xs[k], base_a, tw_a, ppm_a, 10_000, F.BAL0[k], t_lay, tap=False, seed=50 + k + (4 if what == "bal" else 0),
                     open=(lambda t, a_=(k == aim_k), t_=t_aim: (0.9 if a_ else 0.35) if t > t_ - 0.05 else 0.12),
                     aim_t=t_aim - 0.05 if k == aim_k else None))
            p = pos[k]
            add(Badge(xs[k], base_a - 440 - 34 + 84, 60, t_lay, t_first - 0.05 + 0.13 * (p - 1), str(p), hot=(p == 1)))
            add(Txt(F.SHORT[k], xs[k], base_a + 225, 84, t_lay, rgb=MUTE, track=0.04))
            if what == "rate":
                lab, t_l = F.RATE_S[k], (t_aim if k == aim_k else t_rate1)
            else:
                lab, t_l = F.BAL0_S[k], (t_aim if k == aim_k else t_bal)
            add(LitTxt(lab, xs[k], base_a + 330, 96, t_lay, t_l - 0.05, rgb=VERM_DEEP if k == aim_k else INK, track=0.04))
        add(Manifold(xs[0] - 40, xs[3] + 40, base_a + 140, xs, base_a + 110, t_lay, d=32))
        add(Ring(xs[aim_k], base_a - 230, 150, t_aim + 0.05, width=12, rgb=VERM, dur=0.4, ry=300, dash=(40, 26)))
    add(Txt("VS", ax, ay - 40, 130, t_lay, rgb=(176, 170, 156), track=0.06))
    note(F.EXAMPLE + "  ·  BOTH PAY " + F.BUDGET_S + " A MONTH  ·  " + F.UNIT, ax - 1740, ay + 690, t_lay, align="left",
         max_w=3480)
    note("THE NUMBER ON EACH TANK: THE ORDER IT GETS THE EXTRA", ax - 1740, ay + 780, t_lay, align="left", max_w=3480)
    frame(L(29) + 0.45, ax + 10, ay, SW, SH, rot=0.1, strength=0.28, light=(ax - 900, ay - 200), radius=2600)
    frame(t_hi + 0.3, ax + 15, ay + 5, SW, SH, zoom=Z * 1.01, rot=0.05, strength=0.28, light=(ax - 1000, ay), radius=2400)
    frame(L(30) + 0.3, ax + 20, ay + 5, SW, SH, zoom=Z * 1.018, rot=-0.03, strength=0.28, light=(ax + 900, ay - 100), radius=2400)
    frame(E(30) - 0.15, ax + 25, ay + 8, SW, SH, zoom=Z * 1.026, rot=-0.08, strength=0.28, light=(ax + 600, ay), radius=2900)

    # ================================================================ B  the roll (the snowball's first): lines 31-32
    bx, by = ctx.st(3, 1)
    t_lay = L(31) - 0.6
    t_every = W(31, "every")
    t_gone, t_roll, t_next, t_speed = W(32, "gone"), W(32, "rolls"), W(32, "next"), W(32, "speed")
    clock_b = piecewise([(t_lay, 3.0), (t_every, 3.0), (t_gone, 5.0), (t_roll, 5.0), (t_speed + 0.35, 9.0)])
    head("THE ROLL  ·  THE SNOWBALL'S FIRST, MONTHS 3–9  ·  " + F.EXAMPLE, bx - 1740, by - 660, t_lay, size=84, align="left",
         max_w=3480)
    ppm_b, tw_b = 52.0, 230.0
    base_b = by + 100
    xs_b = [bx - 1540 + 440 * k for k in range(4)]

    def opn_b(k):
        def f(t):
            if t < t_every - 0.05:
                return 0.1
            if k == 1:
                return 0.0 if t >= t_gone else 0.95
            if k == 2:
                return 0.95 if t >= t_roll else 0.4
            return 0.4
        return f
    for k in range(4):
        add(Tank(xs_b[k], base_b, tw_b, ppm_b, 10_000, (lambda k_: (lambda t: F.bal(F.SN, k_, clock_b(t))))(k), t_lay,
                 tap=False, seed=60 + k, open=opn_b(k), aim_t=(t_lay if k == 1 else t_roll if k == 2 else None),
                 aim_off=(t_gone if k == 1 else None), dry_t=(t_gone - 0.02 if k == 1 else None)))
        add(Txt(F.SHORT[k], xs_b[k], base_b - 10_000 / 1000 * ppm_b - 0.18 * tw_b - 70, 84, t_lay, rgb=MUTE, track=0.04))
    hy = by + 500                                       # the brass header to the pump

    def pay_w(k):
        def f(t):
            c = clock_b(t)
            if k == 1:
                if t >= t_gone:
                    return max(0.0, 1 - (t - t_gone) / 0.3) * F.pay(F.SN, 1, 5) * F.FLOW_PX
                return F.pay(F.SN, 1, min(5, int(c) + 1)) * F.FLOW_PX
            if k == 2:
                if t >= t_roll:
                    u = min(1.0, (t - t_roll) / 0.45)
                    return (F.ROLL_L_PAY0 + (F.pay(F.SN, 2, max(6, int(c) + 1)) - F.ROLL_L_PAY0) * u) * F.FLOW_PX
                return F.pay(F.SN, 2, min(5, int(c) + 1)) * F.FLOW_PX if c < 5 else F.ROLL_L_PAY0 * F.FLOW_PX
            return F.pay(F.SN, k, int(c) + 1) * F.FLOW_PX
        return f
    for k in range(4):
        rgb_fn = (lambda t: VERM) if k == 1 else ((lambda t: VERM if t >= t_roll else GREY_FLOW) if k == 2 else None)
        add(FlowPipe([(xs_b[k], base_b + 0.62 * tw_b - 6), (xs_b[k], hy - 40)], pay_w(k), t_lay, GREY_FLOW, fill_t=t_every,
                     dur=0.35, glass=165, rgb_fn=rgb_fn, speed=300, round_ends=False))
    add(Fitting((xs_b[0] - 130 + bx + 1000) / 2, hy, bx + 1000 - xs_b[0] + 130, 110, t_lay))
    add(FlowPipe([(bx + 1000, hy), (bx + 1620, hy)], F.BUDGET * F.FLOW_PX, t_lay, GREY_FLOW, fill_t=t_every + 0.2, dur=0.4,
                 glass=330))
    add(Txt("TO THE PUMP  ·  " + F.BUDGET_S + " A MONTH", bx + 1780, hy - 200, 84, t_lay, rgb=MUTE, align="right", track=0.05))
    # labels beside the flows
    add(Txt(F.ROLL_B_S, xs_b[1], hy + 170, 100, t_every, rgb=VERM_DEEP, track=0.04, t_out=t_gone))
    add(Txt(F.ROLL_L0_S, xs_b[2], hy + 170, 100, t_every, rgb=INK, track=0.04, t_out=t_roll - 0.65))
    add(Land(xs_b[2], hy + 175, 120, F.ROLL_L_PAY1, t_roll + 0.25, fmt=lambda v: F.ROLL_L1_S, rgb=VERM_DEEP))
    add(Txt("A MONTH", xs_b[3] + 420, hy + 170, 84, t_every, rgb=MUTE, align="right", track=0.05))
    add(Plate(xs_b[1], by - 100, 420, 110, t_lay, t_gone, F.FIRST_S_S, size=80, style="enamel", align="center",
              pre="MONTH ?"))
    add(Arrow((xs_b[1] + 30, hy), (xs_b[2] - 40, hy), t_roll - 0.05, dur=0.4, width=20, head=70, rgb=VERM, z=40))
    add(MonthDial(bx + 1230, by - 440, 150, t_lay, clock_b))
    add(Plate(bx + 1230, by - 175, 1000, 112, t_lay, t_every - 0.05, "RULE 1: ALL MINIMUMS PAID", size=78, style="enamel"))
    add(Plate(bx + 1230, by - 30, 1000, 112, t_lay, t_roll - 0.05, "RULE 2: A FREED PAYMENT MOVES ON", size=78,
              style="enamel"))
    add(LitTxt("THE LOAN'S PAYMENT " + F.ROLL_X_S, bx + 1230, by + 190, 104, t_lay, t_speed - 0.1, rgb=VERM_DEEP, track=0.05))
    note(F.UNIT + "  ·  FLOW WIDTH = DOLLARS A MONTH, ONE SCALE  ·  THE AVALANCHE ROLLS THE SAME WAY", bx - 1740, by + 770,
         t_lay, align="left", max_w=3480)
    frame(L(31) + 0.45, bx + 10, by, SW, SH, rot=0.1, strength=0.28, light=(bx - 600, by + 100), radius=2700)
    frame(t_gone + 0.2, bx + 15, by + 5, SW, SH, zoom=Z * 1.01, rot=0.05, strength=0.28, light=(bx - 800, by + 200), radius=2500)
    frame(t_roll + 0.4, bx + 20, by + 5, SW, SH, zoom=Z * 1.018, rot=-0.03, strength=0.28, light=(bx - 500, by + 250), radius=2600)
    frame(E(32) - 0.15, bx + 25, by + 8, SW, SH, zoom=Z * 1.026, rot=-0.08, strength=0.28, light=(bx + 300, by), radius=2900)

    # ================================================================ C  the avalanche, month by month: lines 33-35
    cx, cy = ctx.st(3, 2)
    t_lay = L(33) - 0.6
    t_cardA, t_24 = W(33, "Card A"), W(33, "twenty-four")
    t21, t23, t25, t30 = W(34, "twenty-one"), W(35, "twenty-three"), W(35, "twenty-five"), W(35, "thirty")
    t_go = t_cardA + 0.12
    clock_c = piecewise([(t_go, 0.0), (t21, 21.0), (t23, 23.0), (t25, 25.0), (t30, 30.0)])
    td = {0: t21, 1: t23, 2: t25, 3: t30}
    assert [F.PAID_A[k] for k in range(4)] == [21, 23, 25, 30]
    ppm_c, tw_c, pitch_c = 62.0, 270.0, 500.0
    base_c = cy + 250
    xs_c = [cx - 1560 + pitch_c * k for k in range(4)]
    aims = [(0, t_cardA - 0.05, td[0]), (1, td[0], td[1]), (2, td[1], td[2]), (3, td[2], td[3])]
    race_rig(xs_c, base_c, tw_c, ppm_c, F.A, clock_c, t_lay, t_go, aims, 70, taps=True)
    add(Manifold(xs_c[0] - 40, xs_c[3] + 40, base_c + 0.62 * tw_c + 20, xs_c, base_c + 0.62 * tw_c - 10, t_lay, d=36))
    for k in range(4):
        add(Txt(F.SHORT[k], xs_c[k], base_c + 290, 84, t_lay, rgb=MUTE, track=0.04))
        add(Plate(xs_c[k], base_c + 410, 400, 110, t_lay, td[k] - 0.02, F.PAID_A_S[k], size=80, align="center", pre="MONTH ??"))
    for (k0, k1) in ((0, 1), (1, 2), (2, 3)):
        yA = base_c + 0.62 * tw_c + 20
        add(Arrow((xs_c[k0] + 60, yA), (xs_c[k1] - 60, yA), td[k0] - 0.02, dur=0.35, width=16, head=60, rgb=VERM,
                  t_out=td[k0] + 0.9))
    rx = cx + 1100
    add(LitTxt("AVALANCHE", rx, cy - 560, 160, t_lay, L(33) - 0.1, rgb=INK, track=0.08))
    add(LitTxt("EXTRA AIMED AT: CARD A  ·  " + F.RATE_S[0], rx, cy - 450, 92, t_lay, t_cardA - 0.05, rgb=VERM_DEEP, track=0.05))
    add(MonthDial(rx, cy - 140, 220, t_lay, clock_c))
    add(Txt("VERMILION LEVER: WHERE THE EXTRA IS AIMED", rx, cy + 220, 84, t_lay, rgb=MUTE, track=0.05, max_w=1250))
    add(Txt("EACH PAID-OFF PAYMENT MOVES ON", rx, cy + 315, 84, t_lay, rgb=MUTE, track=0.05, max_w=1250))
    note(F.EXAMPLE, rx, cy + 650, t_lay, max_w=1250)
    note(F.UNIT + "  ·  " + F.BUDGET_S + " A MONTH", rx, cy + 750, t_lay, max_w=1250)
    frame(L(33) + 0.45, cx + 10, cy, SW, SH, rot=0.1, strength=0.28, light=(cx + 900, cy - 300), radius=2600)
    frame(t_go + 0.4, cx + 15, cy + 5, SW, SH, zoom=Z * 1.008, rot=0.05, strength=0.28, light=(cx - 800, cy), radius=2700)
    frame(t21 + 0.3, cx + 20, cy + 5, SW, SH, zoom=Z * 1.016, rot=0.0, strength=0.28, light=(cx - 1200, cy + 100), radius=2600)
    frame(t25, cx + 25, cy + 8, SW, SH, zoom=Z * 1.024, rot=-0.05, strength=0.28, light=(cx - 500, cy + 100), radius=2700)
    frame(E(35) - 0.15, cx + 28, cy + 10, SW, SH, zoom=Z * 1.03, rot=-0.08, strength=0.28, light=(cx - 300, cy + 100), radius=2900)

    # ================================================================ D  twenty months, nothing crossed off: lines 36-37
    dx, dy = ctx.st(3, 3)
    t_lay = L(36) - 0.6
    t_notice, t_20, t_single, t_crossed = W(36, "Notice"), W(36, "twenty"), W(36, "single"), W(36, "crossed")
    t_going = W(37, "going")
    head("THE AVALANCHE, MONTH BY MONTH  ·  EACH CELL: CARD A · CARD B · LOAN · CAR, ONE SCALE  ·  " + F.EXAMPLE,
         dx - 1740, dy - 660, t_lay, size=84, align="left", max_w=3480)
    add(Land(dx - 1740, dy - 370, 230, F.FIRST_A - 1, t_20 - 0.02, fmt=lambda v: F.NONE_MONTHS_S, align="left",
             rgb=VERM_DEEP, spin_from=t_lay))
    add(Land(dx - 1740 + tw(F.NONE_MONTHS_S, 230, 0.03) + 80, dy - 370, 150, 0, t_crossed - 0.02,
             fmt=lambda v: "CROSSED OFF: 0", align="left", rgb=INK, spin_from=t_lay))
    add(LitTxt("MONTH 20: CARD A STILL OWES " + F.A_M20_LEFT_S, dx + 1740, dy - 470, 92, t_lay, t_single - 0.05, rgb=INK,
               align="right", track=0.05))
    pitch_d, cw_d, ch_d = 300.0, 240.0, 250.0
    x0_d = dx - 1500
    cells = []
    for m in range(1, 21):
        row, col = (m - 1) // 10, (m - 1) % 10
        cells.append((x0_d + pitch_d * col, dy - 60 + 390 * row, m, t_notice + 0.03 + 0.042 * m))
    add(MonthCells(cells, F.A, t_lay, F.bal, w=cw_d, h=ch_d, full=200.0, num_size=84))
    add(MonthCells([(x0_d + pitch_d * 10, dy - 60, 0, t_lay)], F.A, t_lay, F.bal, w=cw_d, h=ch_d, full=200.0, num_size=84,
                   names={0: "START"}, sfx=False))
    add(MonthCells([(x0_d + pitch_d * 10, dy + 330, 21, t_going - 0.05)], F.A, t_going - 0.1, F.bal, w=cw_d, h=ch_d,
                   full=200.0, num_size=84, hot=(21,), sfx=False))
    add(Ring(x0_d + pitch_d * 10, dy + 330, 175, t_going + 0.1, width=10, rgb=VERM, dur=0.35))
    # month 20's Card A column, ringed
    c20x = x0_d + pitch_d * 9 - cw_d / 2 + 16 + (cw_d - 52) / 8
    add(Ring(c20x, dy + 330 + ch_d / 2 - 40, 46, t_single, width=9, rgb=VERM, dur=0.3, ry=60))
    note("START = MONTH 0, THE FOUR DEBTS FULL  ·  THE SAME SCALE IN EVERY CELL", dx - 1740, dy + 760, t_lay, align="left",
         max_w=3480)
    frame(L(36) + 0.45, dx + 10, dy, SW, SH, rot=0.1, strength=0.28, light=(dx - 200, dy), radius=2900)
    frame(t_20 + 0.3, dx + 15, dy + 5, SW, SH, zoom=Z * 1.01, rot=0.05, strength=0.28, light=(dx - 900, dy - 200), radius=2700)
    frame(L(37) + 0.2, dx + 20, dy + 5, SW, SH, zoom=Z * 1.02, rot=-0.03, strength=0.28, light=(dx + 600, dy + 100), radius=2700)
    frame(E(37) - 0.15, dx + 25, dy + 8, SW, SH, zoom=Z * 1.026, rot=-0.08, strength=0.28, light=(dx + 900, dy + 200), radius=2800)

    # ================================================================ E  the snowball, month by month; the cost: lines 38-40
    ex, ey = ctx.st(3, 4)
    t_lay = L(38) - 0.6
    t_sn2, t_cb = W(38, "snowball"), W(38, "Card")
    t5, t14, t26, t31 = W(38, "five"), W(39, "fourteen"), W(39, "twenty-six"), W(39, "thirty-one")
    t_cost, t_while, t_waits, t_grow, t_stops = W(40, "cost"), W(40, "While"), W(40, "waits"), W(40, "growing"), W(40, "stops")
    t_go = t_cb - 0.1
    clock_e = piecewise([(t_go, 0.0), (t5, 5.0), (t14, 14.0), (t26, 26.0), (t31, 31.0)])
    tdS = {1: t5, 2: t14, 0: t26, 3: t31}
    assert [F.PAID_S[k] for k in range(4)] == [26, 5, 14, 31]
    ppm_e, tw_e, pitch_e = 50.0, 220.0, 390.0
    base_e = ey + 250
    xs_e = [ex - 1580 + pitch_e * k for k in range(4)]
    aims = [(1, t_sn2 - 0.05, tdS[1]), (2, tdS[1], tdS[2]), (0, tdS[2], tdS[0]), (3, tdS[0], tdS[3])]
    race_rig(xs_e, base_e, tw_e, ppm_e, F.SN, clock_e, t_lay, t_go, aims, 80, taps=False)
    add(Manifold(xs_e[0] - 40, xs_e[3] + 40, base_e + 0.62 * tw_e + 20, xs_e, base_e + 0.62 * tw_e - 10, t_lay, d=32))
    for k in range(4):
        add(Txt(F.SHORT[k], xs_e[k], base_e + 250, 84, t_lay, rgb=MUTE, track=0.04))
        add(Plate(xs_e[k], base_e + 370, 360, 106, t_lay, tdS[k] - 0.02, F.PAID_S_S[k], size=76, align="center",
                  pre="MONTH ??"))
    order = [1, 2, 0, 3]
    for (k0, k1) in zip(order, order[1:]):
        yA = base_e + 0.62 * tw_e + 20
        a_, b_ = sorted((xs_e[k0], xs_e[k1]))
        dirn = 1 if xs_e[k1] > xs_e[k0] else -1
        add(Arrow((xs_e[k0] + 50 * dirn, yA), (xs_e[k1] - 50 * dirn, yA), tdS[k0] - 0.02, dur=0.35, width=16, head=60,
                  rgb=VERM, t_out=tdS[k0] + 0.9))
    add(LitTxt("SNOWBALL", ex - 1740, ey - 570, 150, t_lay, t_sn2 - 0.05, rgb=INK, align="left", track=0.08))
    add(LitTxt("EXTRA AIMED AT: CARD B  ·  " + F.BAL0_S[1], ex - 1740, ey - 465, 84, t_lay, t_sn2, rgb=VERM_DEEP, align="left",
               track=0.05))
    add(MonthDial(ex - 330, ey - 530, 140, t_lay, clock_e))
    # the chart recorder: interest paid so far, snowball minus avalanche, month by month (one $ scale)
    n_m = F.SN["months"]
    keys_u = [(t_while, 0.0), (t_grow + 0.3, 26.0 / n_m), (t_stops + 0.25, 1.0)]
    u_fn = piecewise(keys_u)
    chx, chy, chw, chh = ex + 960, ey - 20, 1330, 640
    ymax = F.GAP_TICKS[-1]
    ch = add(ChartRecorder(chx, chy, chw, chh, F.GAP_CUM, t_lay, t_while, 1.0, 0.0, ymax, width=14, grid=(n_m // 5 + 1, 6),
                           dots=False, u_fn=u_fn))
    for v, s_ in zip(F.GAP_TICKS[:-1], F.GAP_TICK_S[:-1]):         # $0 / $200 / $400 (the top grid line is $600)
        yy = chy + chh / 2 - v / ymax * chh
        add(Txt(s_, chx - chw / 2 + 24, yy - 14, 84, t_lay, rgb=MUTE, align="left", track=0.03))
    for m in (0, 10, 20, n_m):
        px_, _ = ch.pt(m)
        add(Txt(("MONTH " if m == 0 else "") + str(m), px_, chy + chh / 2 + 210, 84, t_lay, rgb=MUTE, track=0.04))
    p26 = ch.pt(F.PAID_S[0])
    add(LitTxt(str(F.PAID_S[0]), p26[0], chy + chh / 2 + 210, 84, t_lay, t_stops - 0.05, rgb=VERM_DEEP, track=0.04,
               dim_rgb=(236, 230, 214)))
    add(LitTxt("INTEREST PAID SO FAR: SNOWBALL MINUS AVALANCHE", chx, chy - chh / 2 - 280, 84, t_lay, t_cost - 0.05,
               rgb=INK, track=0.05, max_w=1500))
    add(LitTxt("UNTIL MONTH " + str(F.PAID_S[0]) + ": CARD A UNPAID, AT " + F.RATE_S[0], chx, chy - chh / 2 - 185, 84, t_lay,
               t_waits - 0.05, rgb=VERM_DEEP, track=0.05, max_w=1500))
    add(Ring(p26[0], p26[1], 44, t_stops - 0.05, width=10, rgb=VERM, dur=0.3))
    note(F.EXAMPLE + "  ·  " + F.UNIT, ex - 1740, ey + 765, t_lay, align="left", max_w=1700)
    frame(L(38) + 0.45, ex + 10, ey, SW, SH, rot=0.1, strength=0.28, light=(ex - 900, ey - 100), radius=2600)
    frame(t14, ex + 15, ey + 5, SW, SH, zoom=Z * 1.008, rot=0.05, strength=0.28, light=(ex - 1000, ey + 100), radius=2400)
    frame(L(40) + 0.3, ex + 20, ey + 5, SW, SH, zoom=Z * 1.016, rot=0.0, strength=0.28, light=(ex + 900, ey - 100), radius=2500)
    frame(t_grow, ex + 25, ey + 8, SW, SH, zoom=Z * 1.024, rot=-0.05, strength=0.28, light=(ex + 1000, ey - 100), radius=2400)
    frame(E(40) - 0.15, ex + 28, ey + 10, SW, SH, zoom=Z * 1.03, rot=-0.08, strength=0.28, light=(ex + 1000, ey), radius=2600)

    # ================================================================ F  the final score: lines 41-46
    fx, fy = ctx.st(3, 5)
    t_lay = L(41) - 0.6
    t_30, t_4470 = W(41, "thirty"), W(41, "four")
    t_31, t_5055 = W(42, "thirty-one"), W(42, "five")
    t_587, t_month = W(43, "five"), W(43, "a month")
    t_wins, t_13 = W(44, "wins"), W(44, "thirteen")
    t_win, t_16 = W(45, "win"), W(45, "sixteen")
    t_matter, t_res = W(46, "matter"), W(46, "Researchers")
    ppm_f, tw_f = 150.0, 300.0
    base_f = fy + 430
    xA, xS = fx - 1480, fx - 930

    def fill_to(v, t0, dur=0.7):
        return lambda t: 0.0 if t <= t0 else v * (1 - (1 - min(1.0, (t - t0) / dur)) ** 3)
    tkA = add(Tank(xA, base_f, tw_f, ppm_f, F.INT_CAP, fill_to(F.A["interest"], t_4470 - 0.15), t_lay, valve=False, tap=False,
                   seed=90))
    tkS = add(Tank(xS, base_f, tw_f, ppm_f, F.INT_CAP, fill_to(F.SN["interest"], t_5055 - 0.15), t_lay, valve=False, tap=False,
                   seed=91))
    for (xx, name, t_nm, mo_s, t_mo, val, val_s, t_v) in ((xA, "AVALANCHE", W(41, "Avalanche"), F.A_MONTHS_S, t_30,
                                                          F.A["interest"], F.A_INT_S, t_4470),
                                                         (xS, "SNOWBALL", W(42, "Snowball"), F.SN_MONTHS_S, t_31,
                                                          F.SN["interest"], F.SN_INT_S, t_5055)):
        add(LitTxt(name, xx, fy - 600, 104, t_lay, t_nm - 0.05, rgb=INK, track=0.06))
        add(Land(xx, fy - 505, 96, int(mo_s.split()[0]), t_mo - 0.02, fmt=lambda v, s_=mo_s: s_, rgb=INK, spin_from=t_lay))
        add(Land(xx, fy + 600, 120, val, t_v - 0.02, fmt=lambda v, s_=val_s: s_, rgb=DEBT_INK, spin_from=t_lay))
    yA_ = base_f - F.A["interest"] / 1000 * ppm_f
    yS_ = base_f - F.SN["interest"] / 1000 * ppm_f
    add(Rule((xA - tw_f * 0.6, yA_), (xS + tw_f * 0.65, yA_), t_587 - 0.3, dur=0.35, width=8, rgb=VERM, dash=(26, 18)))
    add(TankBand(tkS, F.A["interest"], F.SN["interest"], t_587 - 0.05, rgb=VERM, dur=0.4))
    lx = xS + tw_f * 0.75
    add(Land(lx, (yA_ + yS_) / 2 + 60, 170, F.SAVE, t_587 - 0.02, fmt=lambda v: F.SAVE_S, align="left", rgb=VERM_DEEP,
             spin_from=t_lay))
    add(LitTxt(F.MONTH_MORE_S, lx, (yA_ + yS_) / 2 + 175, 104, t_lay, t_month - 0.05, rgb=INK, align="left", track=0.06))
    add(LitTxt("THE AVALANCHE'S SAVING", lx, (yA_ + yS_) / 2 - 150, 84, t_lay, t_587 + 0.05, rgb=MUTE, align="left",
               track=0.05))
    # right: the verdict, the share, the first wins on one month scale, the open question
    rx0 = fx + 60
    add(Plate(rx0 + 600, fy - 590, 1200, 120, t_lay, t_wins - 0.05, "MATH WINNER: AVALANCHE", size=84, style="enamel"))
    add(Land(rx0, fy - 330, 170, F.SAVE / F.A["interest"], t_13 - 0.02, fmt=lambda v: F.MORE_S, align="left", rgb=VERM_DEEP,
             spin_from=t_lay))
    add(LitTxt("INTEREST, SNOWBALL VS AVALANCHE", rx0, fy - 230, 84, t_lay, t_13 + 0.05, rgb=MUTE, align="left", track=0.05))
    add(LitTxt("FIRST TANK EMPTY  ·  MONTHS, ONE SCALE", rx0, fy - 70, 92, t_lay, t_win - 0.05, rgb=INK, align="left",
               track=0.05))
    s0, s1 = rx0 + 480, fx + 1720
    xm = lambda m: s0 + (s1 - s0) * m / F.SN["months"]          # noqa: E731
    rows = ((fy + 60, "SNOWBALL", F.FIRST_S, F.FIRST_EMPTY_S[0]), (fy + 230, "AVALANCHE", F.FIRST_A, F.FIRST_EMPTY_S[1]))
    for (yy, nm, mon, plate_s) in rows:
        add(Txt(nm, rx0, yy + 32, 92, t_lay, rgb=INK, align="left", track=0.06))
        add(TimePipe(s0, s1, yy, 70, t_lay, t_win - 0.1, 0.5, rgb=VERM if mon == F.FIRST_S else DEBT,
                     tick=(s1 - s0) / F.SN["months"] if mon == F.FIRST_A else None, frac=mon / F.SN["months"]))
        add(Txt("MONTH " + str(mon), xm(mon) + 60 if mon == F.FIRST_S else xm(mon) + 60, yy + 32, 84, t_win + 0.35, rgb=INK,
                align="left", track=0.05))
    add(Bracket(xm(F.FIRST_S), xm(F.FIRST_A), fy + 360, t_16 - 0.05, tick=-50, width=12, rgb=VERM))
    add(Land((xm(F.FIRST_S) + xm(F.FIRST_A)) / 2, fy + 480, 130, F.FIRST_A - F.FIRST_S, t_16 - 0.02,
             fmt=lambda v: F.GAP_FIRST_S, rgb=VERM_DEEP, spin_from=t_lay))
    add(Txt("?", fx + 1600, fy + 600, 260, t_matter - 0.05, rgb=VERM_DEEP))
    tag("WHAT RESEARCH SAYS  ·  CHAPTER IV", rx0, fy + 560, t_res - 0.05, size=84)
    note(F.EXAMPLE, fx - 1740, fy + 690, t_lay, align="left", max_w=1780)
    note(F.UNIT + "  ·  BOTH PAY " + F.BUDGET_S + " A MONTH", fx - 1740, fy + 780, t_lay, align="left", max_w=1780)
    add(Arrow((fx + 1820, ctx.seam_y(3) - 460), (fx + 2500, ctx.seam_y(3) - 460), t_res + 0.05, dur=0.45, width=18, head=80,
              rgb=VERM))
    frame(L(41) + 0.45, fx + 10, fy, SW, SH, rot=0.1, strength=0.28, light=(fx - 1200, fy - 100), radius=2600)
    frame(t_4470 + 0.3, fx + 13, fy + 3, SW, SH, zoom=Z * 1.006, rot=0.06, strength=0.28, light=(fx - 1200, fy), radius=2500)
    frame(t_587 + 0.2, fx + 16, fy + 5, SW, SH, zoom=Z * 1.012, rot=0.02, strength=0.28, light=(fx - 900, fy), radius=2600)
    frame(t_13 + 0.2, fx + 19, fy + 6, SW, SH, zoom=Z * 1.018, rot=-0.02, strength=0.28, light=(fx + 700, fy - 300), radius=2600)
    frame(t_16 + 0.2, fx + 22, fy + 8, SW, SH, zoom=Z * 1.024, rot=-0.05, strength=0.28, light=(fx + 900, fy + 250), radius=2600)
    frame(E(46) - 0.15, fx + 25, fy + 10, SW, SH, zoom=Z * 1.03, rot=-0.08, strength=0.28, light=(fx + 900, fy + 300), radius=2800)
