"""Chapter 6  VI · THE MINIMUM TRAP, AND YOUR PLAN  (lines 77-96).  Row 6 (y = 13,500), travelled RIGHT -> LEFT: panels
6A..6F at x = 27,000, 21,600 ... 0. 5F ended on the tag THE MINIMUM TRAP · CHAPTER VI; 6A answers it at once (the tag is
back, top left). The 20 lines are cut into six panels, the longest (6E, 26 s) as two half-panel close-ups:
A 77-78 (7.9 s) · B 79-81 (11.8 s) · C 82-84 (18.0 s) · D 85-86 (10.5 s) · E 87-92 (26.0 s) · F 93-96 (16.1 s).

Panels (ctx.st(6, k), k = 0..5 in visiting order):
    A k=0  lines 77-78  THE TRAP ON ONE TIME SCALE (1A's two pipes + 1D's chart recorder, one x scale): the tag back;
                        A FIXED $1,000 A MONTH (a short pipe) and MINIMUMS ONLY (a long one, ONE TICK = ONE YEAR) over a
                        chart of the balance left (all four debts, $0-$25,000) on the SAME month scale; MINIMUMS ONLY lights
                        on "minimums"; $25,000 · THE SAME FOUR DEBTS and a ring at the traces' shared start on "household";
                        one clock (a month dial) drives both pipes and both traces: the plan's pipe and its vermilion trace
                        stop at month 30 (30 MONTHS on "thirty"), the minimums' crawl on to month 259 (259 MONTHS at the
                        pipe's end on "fifty-nine"; the ink arrives and 21+ YEARS lands on "twenty-one")
    B k=1  lines 79-81  WHY: CARD A, MINIMUMS ONLY (5D's minimum-only tank, 2F's width = dollars, 1D's chart recorder): Card
                        A's tank drains from the real minimum-only balances on a month dial, months 0 -> 60, from "minimum"
                        to "years"; its drain flow (WIDTH = DOLLARS) narrows with the minimum while the pen draws Card A's
                        minimum due ($270 -> ≈ $148); AFTER 60 MONTHS on "Five", ≈ $4,900 on "four", ≈ $148 on "one"
                        (WAS $270 IN MONTH 1); CARD A RUNS DRY IN MONTH 259 on "longer"
    C k=2  lines 82-84  IN TOTAL, AND THE FIX: four glass cylinders on one scale (ONE MARK = $1,000): INTEREST ≈ $19,600 on
                        "nineteen", BORROWED $25,000 on "twenty-five", IN ALL ≈ $44,600 on "forty-four" (the interest a paler
                        band on top); right: 2E's pump dial: the dark needle (the minimums due, minimums only) sinks from
                        "fix", NO BIGGER BUDGET on "budget", the vermilion needle up at month 1's total on "never" and the
                        lock pin on "shrink"; ≈ $728 (KEPT FROM MONTH 1) on "seven"; two pipes on one time scale: 47 MONTHS
                        (vermilion) on "forty-seven" vs MINIMUMS ONLY · 259 MONTHS; the fourth cylinder ≈ $8,500 under a
                        dashed HALF line on "half"
    D k=3  lines 85-86  THE STATEMENT, AND HELP: an example card statement (a RECREATION: grey rows, no bank) with the
                        minimum payment warning box (Regulation Z; its words not shown): US CARD STATEMENTS on "statements",
                        A REQUIRED BOX on "show", the box outlined in vermilion on "how long", HOW LONG, MINIMUM ONLY, a pen
                        ring on "warning"; right: P09 (a conversation, nobody identifiable), MISSED PAYMENTS? on "missing",
                        MINIMUMS TOO HIGH? on "fit", NONPROFIT / CREDIT COUNSELING on "counselor"
    E k=4  lines 87-92  two half-panel close-ups (RIGHT half first, then LEFT, the camera moving on toward 6F):
                        right 87-89: NFCC.ORG on "National" (A US NETWORK OF NONPROFIT AGENCIES); FTC · WHAT A COUNSELOR
                        CAN DO on "F-T-C": YOUR FINANCES, REVIEWED ("reviews"), SET UP A DMP ("management"); 48+ MONTHS on
                        "forty-eight", UNSECURED DEBTS on "unsecured"; left 90-92: BEFORE YOU SIGN UP (the FTC's cautions,
                        as cautions): four rows, each a warning triangle on its word: FEES? / NONPROFIT ISN'T A PROMISE OF
                        FREE · DEBT SETTLEMENT / NO FEE UNTIL A DEBT IS SETTLED · LAWSUITS / SUED DURING THE WAIT:
                        POSSIBLE · TAXES / FORGIVEN DEBT: POSSIBLY TAXABLE
    F k=5  lines 93-96  YOUR PLAN: one glass pipe through four valves, filling vermilion step by step, each valve opened on its
                        number: 1 a gate valve (HandWheel) over a clipboard (THE LIST · BALANCE · RATE · MINIMUM); 2 a
                        gate valve over a little dial locked by a pin (ONE FIXED NUMBER · LOCKED, EVERY MONTH); 3 4D's
                        three-way valve, its lever to the left on "avalanche", right on "snowball", down on "aim", one of
                        three small tanks gets the vermilion lever on "one debt" (AIM THE EXTRA · AVALANCHE / SNOWBALL); 4 a
                        gate valve over 3B's roll: a small tank runs dry on "gone" and its payment moves on to the next on
                        "roll" (ROLL IT ON · A FREED PAYMENT MOVES ON); FOR EDUCATION ONLY · NOT FINANCIAL ADVICE · WE DON'T
                        RECOMMEND ANY LENDER, CARD OR COMPANY; the vermilion arrow out LEFT
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or as lit type on their words; tank levels,
pipes, traces and dials are the model's month-by-month values driven by a clock (pictures, fine to move). Nothing here
may be added after E(96) + 0.4; chapters/finale.py adds the turn onto U6 and the lift-off.
"""
import kit
from kit import Txt
from engine import Print

from items import (DEBT, DEBT_HI, DEBT_INK, INK, MUTE, VERM, VERM_DEEP, Arrow, Badge, Bezel, ChartRecorder, Fitting,
                   FlowPipe, Glint, HandWheel, LitTxt, MonthDial, Plate, Pump, Ring, Rule, StatementSheet, StepIcon, Tank,
                   TankBand, TimePipe, TwoWayValve, Warn)


def piecewise(keys):
    """a clock through (t, value) keys: the first value before the first key, linear between keys, held after the last"""
    def f(t):
        if t <= keys[0][0]:
            return float(keys[0][1])
        for (t0, m0), (t1, m1) in zip(keys, keys[1:]):
            if t <= t1:
                return m0 + (m1 - m0) * (t - t0) / max(1e-6, t1 - t0)
        return float(keys[-1][1])
    return f


def interp(series, m):
    """a month-by-month series at a fractional month (a picture between month ends; facts land at whole months)"""
    m = max(0.0, min(float(m), len(series) - 1))
    i = int(m)
    if i >= len(series) - 1:
        return series[-1]
    return series[i] + (series[i + 1] - series[i]) * (m - i)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note, Land = ctx.add, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731

    def photo(key, x, y, w, aspect, t_in, rot=0.0):
        h = w / aspect
        add(Bezel(x, y, w, h, t_in, rot=rot, pad=56))
        add(Print(key, x, y, w, rot=rot, t_in=t_in, border=0.0, pin=False, sfx=False))
        add(Glint(x, y, w, h, t_in))
        return h

    def tag(text, x, y, t, size=84, left=True):
        tg = kit.Tag(text, 0, 0, size, t, rgb=VERM, text_rgb=(255, 255, 255))
        tg.x = x + (tg.width(res) / 2 if left else -tg.width(res) / 2)
        tg.y = y
        return add(tg)

    def fill_to(v, t0, dur=0.7):
        return lambda t: 0.0 if t <= t0 else v * (1 - (1 - min(1.0, (t - t0) / dur)) ** 3)

    # ================================================================ A  the trap on one time scale: lines 77-78
    ax, ay = ctx.st(6, 0)
    t_lay = L(77) - 0.6
    t_minS, t_house = W(77, "minimums"), W(77, "household")
    t_30, t_259, t_21 = W(78, "thirty"), W(78, "fifty-nine"), W(78, "twenty-one")
    tag("THE MINIMUM TRAP  ·  CHAPTER VI", ax - 1740, ay - 735, t_lay, size=84)
    head(F.EXAMPLE, ax + 1740, ay - 650, t_lay, size=84, align="right", track=0.05)
    L259 = 2500.0
    x0 = ax - 1700
    pxm = L259 / F.MO["months"]                                   # world px a month (ONE TICK = ONE YEAR)
    L30 = pxm * F.A["months"]
    y1, y2, dp = ay - 480, ay - 262, 80
    # one clock drives both pipes, both traces and the dial: months 0 -> 259 at one speed, month 30 just after "thirty",
    # month 259 on "twenty-one"
    t_a, t_b = t_30 - 0.30, t_21 - 0.05
    clk = lambda t: F.MO["months"] * min(1.0, max(0.0, (t - t_a) / (t_b - t_a)))      # noqa: E731
    assert t_a + F.A["months"] / F.MO["months"] * (t_b - t_a) < t_30 + 0.12
    add(TimePipe(x0, x0 + L30, y1, dp, t_lay, t_a, 0.3, rgb=VERM, fill_fn=lambda t: min(clk(t), F.A["months"]) / F.A["months"]))
    add(Land(x0 + L30 + 80, y1 + 60, 170, F.A["months"], t_30 - 0.02, fmt=lambda v: F.PLAN_MONTHS_S, align="left",
             rgb=VERM_DEEP, spin_from=t_lay))
    add(LitTxt(F.PLAN_LABEL, x0 + L30 + 80 + tw(F.PLAN_MONTHS_S, 170, 0.04) + 70, y1 + 40, 84, t_lay, t_30 - 0.1, rgb=INK,
               align="left", track=0.05))
    add(LitTxt("MINIMUMS ONLY", x0, y2 - 66, 92, t_lay, t_minS - 0.05, rgb=INK, align="left", track=0.06))
    add(TimePipe(x0, x0 + L259, y2, dp, t_lay, t_a, 0.3, rgb=DEBT, tick=pxm * 12, fill_fn=lambda t: clk(t) / F.MO["months"]))
    add(Land(x0 + L259, y2 - 66, 110, F.MO["months"], t_259 - 0.02, fmt=lambda v: F.MO_MONTHS_S, align="right", rgb=INK,
             spin_from=t_lay))
    add(Land(x0 + L259 + 90, y2 + 63, 180, F.MO["months"] / 12, t_21 - 0.02, fmt=lambda v: F.MO_YEARS_S, align="left",
             rgb=DEBT_INK, spin_from=t_lay))
    for yr in (5, 10, 15, 20):
        add(Txt(str(yr), x0 + yr * 12 * pxm, y2 + 150, 84, t_lay, rgb=MUTE, track=0.02))
    add(Txt("YEARS", x0 + 20 * 12 * pxm + 70, y2 + 150, 84, t_lay, rgb=MUTE, align="left", track=0.05))
    # the chart recorder under the pipes, on the SAME month scale: the balance left, all four debts
    ch_y, ch_h = ay + 250, 380
    add(ChartRecorder(x0 + L259 / 2, ch_y, L259, ch_h, F.MO["total"], t_lay, t_a, 1.0, 0.0, F.CHART_MAX * 1.04, rgb=DEBT,
                      width=14, grid=(5, 2), dots=False, u_fn=lambda t: clk(t) / F.MO["months"],
                      traces=[dict(values=F.A["total"], xs=[m / F.MO["months"] for m in range(F.A["months"] + 1)], rgb=VERM,
                                   width=16, u_fn=lambda t: min(clk(t), F.A["months"]) / F.A["months"])]))
    sx_, sy_ = x0, ch_y + ch_h / 2 - F.CHART_MAX / (F.CHART_MAX * 1.04) * ch_h
    add(Ring(sx_, sy_, 46, t_house - 0.05, width=10, rgb=VERM, dur=0.35))
    add(LitTxt(F.SAME_DEBTS_S, x0 + 260, ch_y - ch_h / 2 + 100, 84, t_lay, t_house - 0.05, rgb=INK, align="left", track=0.05))
    add(MonthDial(ax + 1330, ay + 140, 130, t_lay, clk))
    add(Txt("BALANCE LEFT,", ax + 1000, ay + 380, 84, t_lay, rgb=MUTE, align="left", track=0.05))
    add(Txt("ALL FOUR DEBTS", ax + 1000, ay + 470, 84, t_lay, rgb=MUTE, align="left", track=0.05))
    note("ONE TICK = ONE YEAR, AS ON PANEL 1A  ·  " + F.EXAMPLE + "  ·  " + F.ASSUME, ax - 1740, ay + 690, t_lay,
         align="left", max_w=3480)
    note(F.MIN_RULE, ax - 1740, ay + 780, t_lay, align="left", max_w=3480)
    frame(L(77) + 0.45, ax - 10, ay, SW, SH, rot=-0.1, strength=0.28, light=(ax - 900, ay - 400), radius=2600)
    frame(t_house + 0.2, ax - 14, ay + 4, SW, SH, zoom=Z * 1.008, rot=-0.06, strength=0.28, light=(ax - 900, ay), radius=2600)
    frame(t_30 + 0.3, ax - 18, ay + 6, SW, SH, zoom=Z * 1.016, rot=-0.02, strength=0.28, light=(ax - 300, ay - 150), radius=2700)
    frame(t_21 + 0.2, ax - 22, ay + 8, SW, SH, zoom=Z * 1.024, rot=0.03, strength=0.28, light=(ax + 900, ay - 150), radius=2700)
    frame(E(78) - 0.15, ax - 25, ay + 10, SW, SH, zoom=Z * 1.03, rot=0.08, strength=0.28, light=(ax + 900, ay), radius=2800)

    # ================================================================ B  why: Card A's minimum shrinks: lines 79-81
    bx, by = ctx.st(6, 1)
    t_lay = L(79) - 0.6
    t_minB = W(79, "minimum")
    t_five, t_years, t_card = W(80, "Five"), W(80, "years"), W(80, "Card")
    t_4900, t_min80, t_148 = W(80, "four"), W(80, "minimum"), W(80, "one")
    t_less, t_longer = W(81, "less"), W(81, "longer")
    clock_b = piecewise([(t_minB, 0.0), (t_years + 0.1, float(F.Y5_M))])
    head(F.NAMES[0] + "  ·  " + F.MO_LABEL, bx - 1740, by - 640, t_lay, align="left")
    tank_x, tank_base, tw_b, ppm_b = bx - 1390, by + 330, 300.0, 56.0
    tkb = add(Tank(tank_x, tank_base, tw_b, ppm_b, 10_000, lambda t: F.bal(F.MO, 0, clock_b(t)), t_lay, tap=True, seed=200,
                   drip=0.5 + 1.6 * F.TAP_SPEED[0] / 0.24, open=lambda t: 0.55 if t > t_minB - 0.1 else 0.15))
    del tkb
    fy_ = tank_base + 0.43 * tw_b
    add(FlowPipe([(tank_x + 0.24 * tw_b, fy_), (bx - 470, fy_)],
                 lambda t: 0.45 * interp(F.MO_MIN_A, clock_b(t)) if t > t_minB - 0.1 else 0.0, t_lay, (112, 118, 126),
                 fill_t=t_minB - 0.1, dur=0.3, glass=150, round_ends=False, speed=480))
    add(Fitting(bx - 440, fy_, 90, 190, t_lay))
    add(Txt("THE MINIMUM, PAID OUT", bx - 1150, fy_ - 115, 84, t_lay, rgb=MUTE, align="left", track=0.05))
    add(MonthDial(bx - 720, by + 30, 170, t_lay, clock_b))
    fx0 = bx - 250
    add(LitTxt(F.Y5_LAB, fx0, by - 470, 100, t_lay, t_five - 0.05, rgb=INK, align="left", track=0.06))
    add(LitTxt("CARD A'S BALANCE", fx0, by - 365, 92, t_lay, t_card - 0.05, rgb=INK, align="left", track=0.05))
    add(Land(fx0, by - 150, 200, F.MO["hist"][F.Y5_M][0], t_4900 - 0.02, fmt=lambda v: F.Y5_BAL_S, align="left", rgb=DEBT_INK,
             spin_from=t_lay))
    add(LitTxt(F.WAS_BAL_S, fx0, by - 50, 84, t_lay, t_4900 + 0.1, rgb=MUTE, align="left", track=0.05))
    add(LitTxt("MINIMUM DUE", fx0, by + 90, 92, t_lay, t_min80 - 0.05, rgb=INK, align="left", track=0.05))
    add(Land(fx0, by + 300, 200, F.MO_MIN_A[F.Y5_M], t_148 - 0.02, fmt=lambda v: F.Y5_MIN_S, align="left", rgb=VERM_DEEP,
             spin_from=t_lay))
    add(LitTxt(F.WAS_MIN_S, fx0, by + 400, 84, t_lay, t_148 + 0.1, rgb=MUTE, align="left", track=0.05))
    # the chart recorder: Card A's minimum due, months 0-60, drawn as the tank falls
    cw, chh = 900, 620
    ccx, ccy = bx + 1190, by - 90
    crec = add(ChartRecorder(ccx, ccy, cw, chh, F.MO_MIN_A[:F.Y5_M + 1], t_lay, t_minB, 1.0, 0.0, F.MIN_CHART_MAX, rgb=DEBT,
                             width=14, grid=(6, 6), dots=False, u_fn=lambda t: clock_b(t) / F.Y5_M))
    p0, p1 = crec.pt(0), crec.pt(F.Y5_M)
    add(Txt(F.MINS1_S[0], p0[0] + 40, p0[1] + 125, 84, t_lay, rgb=MUTE, align="left", track=0.04))
    add(Ring(p1[0], p1[1], 50, t_148 + 0.02, width=10, rgb=VERM, dur=0.35))
    add(Txt("MINIMUM DUE, MONTHS 0–60", ccx - cw / 2 - 100, ccy - chh / 2 - 160, 84, t_lay, rgb=MUTE, align="left", track=0.05))
    add(Txt("MONTH 0", ccx - cw / 2, ccy + chh / 2 + 200, 84, t_lay, rgb=MUTE, align="left", track=0.04))
    add(Txt("MONTH 60", ccx + cw / 2, ccy + chh / 2 + 200, 84, t_lay, rgb=MUTE, align="right", track=0.04))
    add(Plate(ccx, by + 545, 980, 112, t_lay, t_longer - 0.05, F.CARD_A_DRY_S, size=80, style="verm", align="center"))
    add(Ring(p1[0], p1[1], 70, t_less - 0.02, width=10, rgb=VERM, dur=0.3, t_out=t_less + 0.6))
    note(F.EXAMPLE + "  ·  " + F.UNIT + "  ·  WIDTH = DOLLARS", bx - 1740, by + 690, t_lay, align="left", max_w=2300)
    note(F.MIN_RULE, bx - 1740, by + 780, t_lay, align="left", max_w=3480)
    frame(L(79) + 0.45, bx - 10, by, SW, SH, rot=-0.1, strength=0.28, light=(bx - 1100, by - 100), radius=2600)
    frame(t_years + 0.2, bx - 14, by + 4, SW, SH, zoom=Z * 1.008, rot=-0.06, strength=0.28, light=(bx - 600, by), radius=2600)
    frame(t_4900 + 0.3, bx - 18, by + 6, SW, SH, zoom=Z * 1.016, rot=-0.02, strength=0.28, light=(bx + 200, by - 200), radius=2500)
    frame(t_148 + 0.25, bx - 22, by + 8, SW, SH, zoom=Z * 1.024, rot=0.03, strength=0.28, light=(bx + 600, by + 100), radius=2600)
    frame(E(81) - 0.15, bx - 25, by + 10, SW, SH, zoom=Z * 1.03, rot=0.08, strength=0.28, light=(bx + 1100, by + 200), radius=2700)

    # ================================================================ C  in total; the fix: lines 82-84
    cx, cy = ctx.st(6, 2)
    t_lay = L(82) - 0.6
    t_19, t_25, t_bor, t_44 = W(82, "nineteen"), W(82, "twenty-five"), W(82, "borrowed"), W(82, "forty-four")
    t_fix, t_budget, t_never, t_shrink = W(83, "fix"), W(83, "budget"), W(83, "never"), W(83, "shrink")
    t_728, t_47, t_lessC, t_half = W(84, "seven"), W(84, "forty-seven"), W(84, "less"), W(84, "half")
    ppm_c, tw_c = 22.0, 230.0
    base_c = cy + 300
    xs_c = [cx - 1530, cx - 1090, cx - 650, cx - 210]
    caps = [25_000, 20_000, 20_000, 45_000]
    levels = [fill_to(F.TOTAL, t_25 - 0.15), fill_to(F.MO["interest"], t_19 - 0.15), fill_to(F.FX_INT, t_lessC - 0.1, 0.5),
              fill_to(F.PAID_MO, t_44 - 0.15)]
    tks = [add(Tank(xs_c[k], base_c, tw_c, ppm_c, caps[k], levels[k], t_lay, valve=False, tap=False, seed=210 + k))
           for k in range(4)]
    add(TankBand(tks[3], F.TOTAL, F.PAID_MO, t_44 + 0.35, rgb=DEBT_HI, dur=0.4))
    names = ["BORROWED", "INTEREST", F.MIN_TOTAL_S.replace("≈ ", "") + " KEPT", "IN ALL"]
    lit_n = [t_bor - 0.1, t_19 - 0.1, t_728 + 0.1, t_44 - 0.1]
    vals = [(F.TOTAL, F.TOTAL_S, t_25, INK), (F.MO["interest"], F.MO_INT_S, t_19, VERM_DEEP), (F.FX_INT, F.FX_INT_S, t_half, VERM_DEEP),
            (F.PAID_MO, F.PAID_MO_S, t_44, DEBT_INK)]
    for k in range(4):
        add(LitTxt(names[k], xs_c[k], base_c + 120, 84, t_lay, lit_n[k], rgb=INK, track=0.05))
        v_, s_, t_, rgb_ = vals[k]
        add(Land(xs_c[k], base_c + 255, 120, v_, t_ - 0.02, fmt=(lambda s2: (lambda v: s2))(s_), rgb=rgb_, spin_from=t_lay))
    yh = base_c - F.MO["interest"] / 2 / F.MARK * ppm_c                # half of the interest, minimums only
    add(Rule((xs_c[1] - tw_c / 2 - 30, yh), (xs_c[2] + tw_c / 2 + 30, yh), t_lessC, dur=0.35, width=10, rgb=VERM, dash=(34, 22)))
    add(LitTxt("HALF", xs_c[2] + tw_c / 2 + 50, yh + 30, 84, t_lay, t_half - 0.05, rgb=VERM_DEEP, align="left", track=0.06))
    note(F.EXAMPLE + "  ·  " + F.UNIT, cx - 1740, cy + 690, t_lay, align="left", max_w=1800)
    note("INTEREST PAID IN ALL  ·  ONE TICK = ONE YEAR", cx - 1740, cy + 780, t_lay, align="left", max_w=1800)
    # right: 2E's pump dial; the dark needle = the minimums due (minimums only) sinking; the vermilion needle locked
    gx, gy, gr = cx + 640, cy - 270, 300
    mins_b = piecewise([(t_fix + 0.05, 0.0), (t_never - 0.05, float(len(F.MO_MINS_DUE) - 1))])
    add(Pump(gx, gy, gr, t_lay, lambda t: interp(F.MO_MINS_DUE, mins_b(t)),
             pays=lambda t: None if t < t_never - 0.05 else F.MIN_TOTAL * min(1.0, (t - t_never + 0.05) / 0.3) ** 0.7,
             lock_t=t_shrink - 0.05, vmax=1200.0, step=300, body=False, num_size=84, label=""))
    rx = cx + 1060
    add(Plate(rx + 340, cy - 610, 680, 110, t_lay, t_budget - 0.05, "NO BIGGER BUDGET", size=80, style="enamel", align="center"))
    add(LitTxt("DARK: MINIMUMS DUE", rx, cy - 430, 84, t_lay, t_fix - 0.05, rgb=INK, align="left", track=0.05))
    add(Land(rx, cy - 225, 170, F.MIN_TOTAL, t_728 - 0.02, fmt=lambda v: F.MIN_TOTAL_S, align="left", rgb=VERM_DEEP,
             spin_from=t_lay))
    add(LitTxt(F.KEPT_S, rx, cy - 125, 84, t_lay, t_728 + 0.1, rgb=INK, align="left", track=0.05))
    # two pipes on one time scale: 47 months (the fix) vs 259 (minimums only)
    x0p, L259p = cx + 250, 1460.0
    pxp = L259p / F.MO["months"]
    ya, yb = cy + 262, cy + 472
    add(LitTxt("LOCKED AT " + F.MIN_TOTAL_S, x0p, ya - 62, 84, t_lay, t_728 + 0.15, rgb=INK, align="left", track=0.05))
    add(TimePipe(x0p, x0p + pxp * F.FX["months"], ya, 72, t_lay, t_47 - 0.25, 0.4, rgb=VERM))
    add(Land(x0p + pxp * F.FX["months"] + 70, ya + 52, 150, F.FX["months"], t_47 - 0.02, fmt=lambda v: F.FX_MONTHS_S,
             align="left", rgb=VERM_DEEP, spin_from=t_lay))
    add(Txt("MINIMUMS ONLY  ·  " + F.MO_MONTHS_S, x0p, yb - 62, 84, t_lay, rgb=MUTE, align="left", track=0.05))
    add(TimePipe(x0p, x0p + L259p, yb, 72, t_lay, t_lay, 0.01, rgb=DEBT, tick=pxp * 12, sfx=False))
    frame(L(82) + 0.45, cx - 10, cy, SW, SH, rot=-0.1, strength=0.28, light=(cx - 900, cy - 100), radius=2600)
    frame(t_44 + 0.25, cx - 13, cy + 3, SW, SH, zoom=Z * 1.006, rot=-0.07, strength=0.28, light=(cx - 700, cy - 200), radius=2600)
    frame(L(83) + 0.35, cx - 16, cy + 5, SW, SH, zoom=Z * 1.012, rot=-0.04, strength=0.28, light=(cx + 700, cy - 250), radius=2500)
    frame(t_shrink + 0.25, cx - 19, cy + 6, SW, SH, zoom=Z * 1.018, rot=0.0, strength=0.28, light=(cx + 900, cy - 200), radius=2500)
    frame(t_47 + 0.25, cx - 22, cy + 8, SW, SH, zoom=Z * 1.024, rot=0.04, strength=0.28, light=(cx + 800, cy + 300), radius=2600)
    frame(E(84) - 0.15, cx - 25, cy + 10, SW, SH, zoom=Z * 1.03, rot=0.08, strength=0.28, light=(cx - 700, cy + 100), radius=2800)

    # ================================================================ D  the statement's box; help: lines 85-86
    dx, dy = ctx.st(6, 3)
    t_lay = L(85) - 0.6
    t_stat, t_show, t_hl, t_warn = W(85, "statements"), W(85, "show"), W(85, "how long"), W(85, "warning")
    t_miss, t_fit, t_couns = W(86, "missing"), W(86, "fit"), W(86, "counselor")
    st_ = add(StatementSheet(dx - 970, dy - 720, 1380, 1330, t_lay, box_t=t_hl - 0.05, pen_t=t_warn - 0.1, rot=-1.2))
    del st_
    rx = dx - 120
    add(LitTxt("US CARD STATEMENTS", rx, dy - 560, 110, t_lay, t_stat - 0.05, rgb=INK, align="left", track=0.06))
    add(LitTxt("A REQUIRED BOX:", rx, dy - 445, 92, t_lay, t_show - 0.05, rgb=INK, align="left", track=0.05))
    add(LitTxt("HOW LONG, MINIMUM ONLY", rx, dy - 345, 92, t_lay, t_hl - 0.05, rgb=VERM_DEEP, align="left", track=0.05))
    add(Txt(F.SRC_REGZ, rx, dy - 250, 84, t_lay, rgb=MUTE, align="left", track=0.05))
    ph = photo("P09", dx + 230, dy + 170, 760, 1024 / 683, t_lay, rot=0.4)
    add(Txt("PHOTO: A CONVERSATION, FOR ILLUSTRATION", dx - 150, dy + 170 + ph / 2 + 135, 84, t_lay, rgb=MUTE, align="left",
            track=0.05))
    px_ = dx + 700
    add(Plate(px_ + 520, dy - 55, 1040, 110, t_lay, t_miss - 0.05, "MISSED PAYMENTS?", size=80, style="enamel", align="center"))
    add(Plate(px_ + 520, dy + 95, 1040, 110, t_lay, t_fit - 0.05, "MINIMUMS TOO HIGH?", size=80, style="enamel", align="center"))
    add(LitTxt("NONPROFIT", px_ + 20, dy + 300, 110, t_lay, t_couns - 0.3, rgb=VERM_DEEP, align="left", track=0.06))
    add(LitTxt("CREDIT COUNSELING", px_ + 20, dy + 415, 110, t_lay, t_couns - 0.1, rgb=VERM_DEEP, align="left", track=0.06))
    note(F.STATEMENT_NOTE, dx - 1740, dy + 690, t_lay, align="left", max_w=3480)
    note("SOURCE: " + F.SRC_REGZ + "  ·  " + F.NOT_ADVICE, dx - 1740, dy + 780, t_lay, align="left", max_w=3480)
    frame(L(85) + 0.45, dx - 10, dy, SW, SH, rot=-0.1, strength=0.28, light=(dx - 900, dy - 200), radius=2600)
    frame(t_hl + 0.25, dx - 14, dy + 4, SW, SH, zoom=Z * 1.01, rot=-0.05, strength=0.28, light=(dx - 800, dy), radius=2500)
    frame(t_warn + 0.15, dx - 18, dy + 6, SW, SH, zoom=Z * 1.018, rot=0.0, strength=0.28, light=(dx - 600, dy + 100), radius=2500)
    frame(L(86) + 0.35, dx - 22, dy + 8, SW, SH, zoom=Z * 1.024, rot=0.04, strength=0.28, light=(dx + 800, dy + 50), radius=2500)
    frame(E(86) - 0.15, dx - 25, dy + 10, SW, SH, zoom=Z * 1.03, rot=0.08, strength=0.28, light=(dx + 900, dy + 200), radius=2600)

    # ================================================================ E  help, and the cautions: lines 87-92 (two close-ups)
    ex, ey = ctx.st(6, 4)
    t_lay = L(87) - 0.6
    t_nat, t_ftc88, t_rev, t_mgmt = W(87, "National"), W(88, "F-T-C"), W(88, "reviews"), W(88, "management")
    t_unsec, t_48 = W(89, "unsecured"), W(89, "forty-eight")
    t_fees, t_nonp = W(90, "fees"), W(90, "Nonprofit")
    t_settle, t_charge = W(91, "settlement"), W(91, "charge")
    t_sued, t_forg, t_taxed = W(92, "sued"), W(92, "forgiven"), W(92, "taxed")
    BW, BH = 1520.0, 965.0
    XR, XL = ex + 1100, ex - 1100                                   # the two close-ups' centres (right first)
    zc = ctx.fit(BW, BH)
    half_w = kit.FW / zc / 2
    # right half (87-89): NFCC.ORG; what a counselor can do (FTC); a DMP: 48+ months, unsecured debts
    r0 = ex + 330
    assert r0 > XL + half_w + 0.05 * kit.FW / zc, (r0, XL + half_w)      # never inside the left close-up's frame
    add(LitTxt("NFCC.ORG", r0, ey - 330, 150, t_lay, t_nat - 0.05, rgb=INK, align="left", track=0.05))
    add(LitTxt(F.NFCC_NOTE, r0, ey - 235, 84, t_lay, t_nat + 0.1, rgb=MUTE, align="left", track=0.05))
    add(Rule((r0, ey - 175), (ex + 1740, ey - 175), t_lay, dur=0.01, width=4, rgb=(196, 190, 176)))
    add(LitTxt("FTC  ·  WHAT A COUNSELOR CAN DO", r0, ey - 85, 92, t_lay, t_ftc88 - 0.05, rgb=INK, align="left", track=0.05))
    add(Plate(r0 + 380, ey + 25, 760, 112, t_lay, t_rev - 0.05, "YOUR FINANCES, REVIEWED", size=80, style="enamel", align="center"))
    add(Plate(r0 + 1095, ey + 25, 560, 112, t_lay, t_mgmt - 0.05, "A DMP, ARRANGED", size=80, style="enamel", align="center"))
    add(Land(r0, ey + 300, 170, F.DMP_MONTHS, t_48 - 0.02, fmt=lambda v: F.DMP_S, align="left", rgb=VERM_DEEP, spin_from=t_lay))
    add(Plate(r0 + 740 + 380, ey + 245, 680, 112, t_lay, t_unsec - 0.05, "UNSECURED DEBTS", size=80, style="verm", align="center"))
    add(Txt("SOURCE: " + F.SRC_FTC + "  ·  " + F.SRC_NFCC, r0, ey + 440, 84, t_lay, rgb=MUTE, align="left", track=0.05,
            max_w=ex + 1750 - r0))
    # left half (90-92): before you sign up: the FTC's cautions, as cautions
    l0 = ex - 1750
    lr = ex - 330
    assert lr < XR - half_w - 0.05 * kit.FW / zc, (lr, XR - half_w)
    add(Txt("BEFORE YOU SIGN UP", l0, ey - 355, 110, t_lay, rgb=INK, align="left", track=0.07))
    add(Txt(F.SRC_FTC, l0, ey - 268, 84, t_lay, rgb=MUTE, align="left", track=0.05))
    rows = [("FEES?", "NONPROFIT ISN'T A PROMISE OF FREE", t_fees, t_nonp),
            ("DEBT SETTLEMENT", "NO FEE UNTIL A DEBT IS SETTLED", t_settle, t_charge),
            ("LAWSUITS", "SUED DURING THE WAIT: POSSIBLE", t_sued, t_sued + 0.25),
            ("TAXES", "FORGIVEN DEBT: POSSIBLY TAXABLE", t_forg, t_taxed)]
    for k, (kw, gl, tk_, tg_) in enumerate(rows):
        yk = ey - 158 + 180 * k
        add(Warn(l0 + 60, yk - 36, 112, tk_ - 0.05))
        add(LitTxt(kw, l0 + 160, yk, 100, t_lay, tk_ - 0.05, rgb=INK, align="left", track=0.06))
        add(LitTxt(gl, l0 + 160, yk + 82, 84, t_lay, tg_ - 0.05, rgb=VERM_DEEP, align="left", track=0.04,
                   max_w=lr - l0 - 160))
    # camera: into the right half as it arrives, the pan left between lines 89 and 90, the left half, then on to 6F
    frame(L(87) + 0.45, XR, ey, BW, BH, zoom=zc, rot=-0.08, strength=0.26, light=(ex + 900, ey - 250), radius=1700)
    frame(t_ftc88 + 0.2, XR - 6, ey + 3, BW, BH, zoom=zc * 1.008, rot=-0.05, strength=0.26, light=(ex + 1000, ey - 50), radius=1600)
    frame(t_48 + 0.15, XR - 10, ey + 5, BW, BH, zoom=zc * 1.016, rot=-0.02, strength=0.26, light=(ex + 900, ey + 220), radius=1600)
    frame(E(89) - 0.1, XR - 12, ey + 6, BW, BH, zoom=zc * 1.02, rot=0.0, strength=0.26, light=(ex + 900, ey + 200), radius=1700)
    frame(L(90) + 0.35, XL, ey, BW, BH, zoom=zc, rot=0.05, strength=0.26, light=(ex - 1100, ey - 200), radius=1700)
    frame(L(91) + 0.3, XL - 6, ey + 3, BW, BH, zoom=zc * 1.008, rot=0.03, strength=0.26, light=(ex - 1100, ey), radius=1600)
    frame(L(92) + 0.3, XL - 10, ey + 5, BW, BH, zoom=zc * 1.016, rot=0.0, strength=0.26, light=(ex - 1100, ey + 200), radius=1600)
    frame(E(92) - 0.15, XL - 12, ey + 6, BW, BH, zoom=zc * 1.02, rot=-0.03, strength=0.26, light=(ex - 1100, ey + 300), radius=1700)

    # ================================================================ F  your plan, in four steps: lines 93-96
    fx, fy = ctx.st(6, 5)
    t_lay = L(93) - 0.6
    t_plan, t_one, t_list = W(93, "plan"), W(93, "One"), W(93, "list")
    t_two, t_fixed, t_neverF, t_shrinkF = W(94, "Two"), W(94, "fixed"), W(94, "never"), W(94, "shrink")
    t_three, t_ava, t_snow, t_aim, t_onedebt = W(95, "Three"), W(95, "avalanche"), W(95, "snowball"), W(95, "aim"), W(95, "one debt")
    t_four, t_gone, t_roll, t_next = W(96, "Four"), W(96, "gone"), W(96, "roll"), W(96, "next")
    add(LitTxt("YOUR PLAN", fx - 1740, fy - 625, 130, t_lay, t_plan - 0.05, rgb=INK, align="left", track=0.07))
    yp = fy - 120
    xs = [fx - 1290, fx - 430, fx + 430, fx + 1290]
    t_k = [t_one, t_two, t_three, t_four]
    xin, xout = fx - 1720, fx + 1720
    segs = [(xin, xs[0], t_one), (xs[0], xs[1], t_two), (xs[1], xs[2], t_three), (xs[2], xs[3], t_four), (xs[3], xout, t_next - 0.3)]
    for (a_, b_, t_) in segs:
        add(FlowPipe([(a_, yp), (b_, yp)], 56, t_lay, VERM, fill_t=t_ - 0.12, dur=0.35, glass=100, round_ends=False, speed=420,
                     sfx=False))
    for k in (0, 1, 3):
        add(HandWheel(xs[k], yp, 120, t_lay, stem=230, up=True, lit_t=t_k[k] - 0.05,
                      rot=(lambda t0: (lambda t: 0.0 if t < t0 else -160.0 * min(1.0, (t - t0) / 0.45)))(t_k[k] - 0.05)))
    lever = piecewise([(t_three - 0.05, 270.0), (t_ava - 0.1, 270.0), (t_ava + 0.15, 195.0), (t_snow - 0.1, 195.0),
                       (t_snow + 0.15, 345.0), (t_aim - 0.1, 345.0), (t_aim + 0.15, 450.0)])
    add(TwoWayValve(xs[2], yp, 220, t_lay, lever, clicks=[t_ava - 0.05, t_snow - 0.05, t_aim - 0.05]))
    for k in range(4):
        add(Badge(xs[k], yp - (230 if k != 2 else 0), 56, t_lay, t_k[k] - 0.05, str(k + 1), hot=True))
    # the pictograms under the pipe
    add(StepIcon("list", xs[0], fy + 160, 160, t_lay, lit=(t_list - 0.05, t_list + 0.08, t_list + 0.21)))
    add(StepIcon("lock", xs[1], fy + 160, 160, t_lay, t_sink=t_fixed - 0.1, lock_t=t_shrinkF - 0.05))
    for j, k_ in enumerate((0, 1, 2)):
        add(Tank(xs[2] - 140 + 140 * j, fy + 330, 84, 12.0, 10_000, F.BAL0[k_], t_lay, valve=True, tap=False, seed=230 + j,
                 open=lambda t: 0.15, aim_t=(t_onedebt - 0.05) if j == 1 else None))
    add(Ring(xs[2], fy + 290, 90, t_onedebt + 0.05, width=10, rgb=VERM, dur=0.35, ry=125, dash=(30, 20)))
    t_dry = t_gone - 0.05
    add(Tank(xs[3] - 110, fy + 330, 90, 13.0, 10_000, lambda t: F.BAL0[1] * (1.0 if t < t_dry - 0.6 else max(0.0, (t_dry - t) / 0.6)),
             t_lay, valve=True, tap=False, seed=240, open=lambda t: 0.95 if t > t_four else 0.15, aim_t=t_four - 0.05,
             aim_off=t_roll, dry_t=t_dry))
    add(Tank(xs[3] + 110, fy + 330, 90, 13.0, 10_000, F.BAL0[2], t_lay, valve=True, tap=False, seed=241,
             open=lambda t: 0.95 if t > t_roll + 0.25 else 0.15, aim_t=t_roll + 0.25))
    add(Arrow((xs[3] - 110 + 62, fy + 255), (xs[3] + 110 - 62, fy + 255), t_roll - 0.05, dur=0.3, width=14, head=44,
              rgb=VERM))
    for k in range(4):
        add(LitTxt(F.STEPS[k][0], xs[k], fy + 495, 100, t_lay, t_k[k] - 0.05, rgb=INK, track=0.06, max_w=840))
        add(LitTxt(F.STEPS[k][1], xs[k], fy + 590, 84, t_lay, t_k[k] + 0.1, rgb=MUTE, track=0.04, max_w=830))
    note(F.NOT_ADVICE + "  ·  " + F.NO_RECO, fx - 1740, fy + 700, t_lay, align="left", max_w=3480)
    note("GENERAL STEPS: YOUR DEBTS, RATES AND TERMS WILL DIFFER", fx - 1740, fy + 790, t_lay, align="left", max_w=3480)
    add(Arrow((fx - 1820, ctx.seam_y(6) - 460), (fx - 2500, ctx.seam_y(6) - 460), t_next - 0.1, dur=0.45, width=18, head=80,
              rgb=VERM))
    frame(L(93) + 0.45, fx - 10, fy, SW, SH, rot=-0.1, strength=0.28, light=(fx - 1000, fy - 300), radius=2600)
    frame(t_one + 0.25, fx - 13, fy + 3, SW, SH, zoom=Z * 1.006, rot=-0.07, strength=0.28, light=(xs[0], fy), radius=2400)
    frame(t_two + 0.25, fx - 16, fy + 5, SW, SH, zoom=Z * 1.012, rot=-0.04, strength=0.28, light=(xs[1], fy), radius=2400)
    frame(t_three + 0.3, fx - 19, fy + 6, SW, SH, zoom=Z * 1.018, rot=0.0, strength=0.28, light=(xs[2], fy), radius=2400)
    frame(t_four + 0.25, fx - 22, fy + 8, SW, SH, zoom=Z * 1.024, rot=0.04, strength=0.28, light=(xs[3], fy), radius=2400)
    frame(E(96) - 0.15, fx - 25, fy + 10, SW, SH, zoom=Z * 1.03, rot=0.08, strength=0.28, light=(fx, fy + 100), radius=3000)
    ctx.ch6_last_key = E(96) - 0.15
