"""Chapter 2  II · ONE HOUSEHOLD, FOUR DEBTS  (lines 17-28).  Row 2 (y = 2,700), travelled RIGHT -> LEFT: panels 2A..2F
at x = 27,000, 21,600 ... 0.

Panels (ctx.st(2, k), k = 0..5 in visiting order):
    A k=0  lines 17-18  STEP 1 · THE LIST: P03 (a planner page with bills and pay days) in a brass bezel; a vermilion
                        STEP 1 plate on "one"; 1F's DEBT LIST clipboard comes back bigger (a RECREATION), its columns
                        BALANCE · RATE · MINIMUM light on "balance" / "rate" / "minimum"; on "All of them" its four rows
                        fill with grey pencil (rows, no words), a vermilion tick on "place"
    B k=1  lines 19-21  THE TWO CARDS: EXAMPLE HOUSEHOLD · OUR SIMULATION lights on "example"; the plate NUMBERS: OURS ·
                        RATES: NEAR REAL AVERAGES on "realistic"; two empty glass tanks (ONE MARK = $1,000) fill: Card A
                        to 9 marks on "nine" ($9,000 lands), Card B to 1.5 on "fifteen" ($1,500); a big RATE GAUGE (% A
                        YEAR) whose needles A / B swing to 24% on "twenty-four" and 18% on "eighteen"; the national
                        average 22.36% (G.19, Q3 2026, P) marked in vermilion on the dial on "national", +1.64 POINTS
    C k=2  line 22      THE LOANS: the personal loan (4.5 marks) and the car loan (10 marks) fill on their words, same
                        scale; all four rates on ONE horizontal rate rail (the cards' pointers grey, from 2B), the loans'
                        pointers drop in on "twelve" / "seven", the Fed's averages 11.9% / 7.54% tick in vermilion on
                        "average" (nearly on top of them)
    D k=3  lines 23-24  THE MINIMUMS, MONTH 1: Card A's drain valve CLOSE UP with an engraved brass plate (CARD MINIMUM /
                        INTEREST + 1% OF BALANCE / NEVER UNDER $35 / OUR ASSUMPTION) lit on "formula"; month one worked:
                        $9,000 × 24% ÷ 12 = $180 on "interest", 1% × $9,000 = $90 on "one percent", the floor on
                        "thirty-five", $180 + $90 = $270 (vermilion); the loans' two fixed valves open on "fixed", $160
                        and $260 land on their words
    E k=4  lines 25-26  THE PUMP: the four tanks on one manifold into a brass PUMP with a big dial ($ A MONTH); $25,000
                        lands on "twenty-five"; the dark needle (MINIMUMS DUE) swings to ≈ $728 on "seven hundred"; on
                        "one thousand" the vermilion needle goes to $1,000 and on "every month" a vermilion lock pin
                        goes through the bezel (LOCKED); on "minimums fall" the dark needle sinks month by month (the
                        avalanche run's minimums due, months 1-28) while the locked needle stays
    F k=5  lines 27-28  MONTH 1 AS FLOWS (width = dollars, ONE scale): four grey flows (the minimums $270 · $37.50 · $160 ·
                        $260, = $727.50) and the vermilion EXTRA (≈ $272 on "two hundred") join a brass header into the
                        $1,000 to the pump; the extra's pipe ends in a T: a ? on "question", on "split" its two arms fill
                        vermilion, AVALANCHE / SNOWBALL; the vermilion arrow points out LEFT along the main pipe
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or are static; tank levels are the model's
balances (pictures of the unit). Nothing here may be added after E(28) + 0.4; scene.py adds the turn (U2, J3).
"""
import kit
from kit import Txt
from engine import Print

from items import (DEBT_INK, INK, MUTE, VERM, VERM_DEEP, Arrow, Bezel, BigValve, Check, EngravedPlate, Fitting, FlowPipe,
                   Glint, ListForm, LitTxt, Loop, Manifold, Plate, Pump, RateGauge, RateRail, Tank)

GREY_FLOW = (150, 156, 162)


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

    def ramp_level(target, t0, dur=0.6):
        """a tank filling to its balance from t0 (a picture of the unit; the figure itself lands as type)"""
        def f(t):
            if t <= t0:
                return 0.0
            u = min(1.0, (t - t0) / dur)
            return target * (1 - (1 - u) ** 3)
        return f

    # ================================================================ A  step 1, the list: lines 17-18
    ax, ay = ctx.st(2, 0)
    t_lay = L(17) - 0.6
    t_one = W(17, "one")
    t_write = W(18, "Write")
    t_bal, t_rate, t_min = W(18, "balance"), W(18, "rate"), W(18, "minimum")
    t_all, t_place = W(18, "All"), W(18, "place")
    add(Plate(ax - 1530, ay - 640, 420, 150, t_lay, t_one + 0.06, "STEP 1", size=104, style="verm", align="center"))
    head("THE LIST  ·  EVERY DEBT ON ONE SHEET", ax - 1270, ay - 610, t_lay, size=92, align="left")
    ph = photo("P03", ax - 905, ay + 30, 1560, 1024 / 661, t_lay, rot=-0.5)
    note("PHOTO: A PLANNER PAGE, BILLS AND PAY DAYS WRITTEN IN", ax - 1700, ay + 30 + ph / 2 + 170, t_lay, align="left",
         max_w=1600)
    note(F.RECREATION + ": THE FORM, AN EXAMPLE", ax - 1700, ay + 30 + ph / 2 + 265, t_lay, align="left", max_w=1600)
    add(ListForm(ax + 935, ay + 10, 1480, 1430, t_lay, rot=-1.5, form_t=t_lay, col_size=92, title_size=150,
                 lit=[(t_bal - 0.06, 1), (t_rate - 0.06, 2), (t_min - 0.06, 3)],
                 fill=[(t_all - 0.05 + 0.12 * k, k) for k in range(4)]))
    add(Check(ax + 1480, ay - 470, 190, t_place - 0.02, rgb=VERM_DEEP, dur=0.3))
    frame(L(17) + 0.45, ax - 10, ay, SW, SH, rot=-0.1, strength=0.28, light=(ax - 600, ay - 200), radius=2700)
    frame(t_write + 0.2, ax - 15, ay + 5, SW, SH, zoom=Z * 1.01, rot=-0.05, strength=0.28, light=(ax + 800, ay - 250), radius=2500)
    frame(t_all + 0.1, ax - 20, ay + 5, SW, SH, zoom=Z * 1.02, rot=0.03, strength=0.28, light=(ax + 900, ay + 50), radius=2500)
    frame(E(18) - 0.15, ax - 25, ay + 8, SW, SH, zoom=Z * 1.028, rot=0.08, strength=0.28, light=(ax + 700, ay), radius=2700)

    # ================================================================ B  the two cards: lines 19-21
    bx, by = ctx.st(2, 1)
    t_lay = L(19) - 0.6
    t_ex, t_real = W(19, "example"), W(19, "realistic")
    t_big, t_9, t_24, t_nat = W(20, "big"), W(20, "nine"), W(20, "twenty-four"), W(20, "national")
    t_small, t_15, t_18 = W(21, "smaller"), W(21, "fifteen"), W(21, "eighteen")
    add(LitTxt("EXAMPLE HOUSEHOLD  ·  OUR SIMULATION", bx - 1740, by - 650, 100, t_lay, t_ex - 0.05, rgb=INK, align="left",
               track=0.06))
    add(Plate(bx - 1740 + 690, by - 500, 1380, 116, t_lay, t_real - 0.05, "NUMBERS: OURS  ·  RATES: NEAR REAL AVERAGES",
              size=78, style="enamel"))
    ppm_b, tw_b = 66.0, 290.0
    base_b = by + 400
    xa, xb = bx - 1560, bx - 700
    add(Tank(xa, base_b, tw_b, ppm_b, 10_000, ramp_level(F.BAL0[0], t_9 - 0.08), t_lay, tap=False, seed=31, open=0.12))
    add(Tank(xb, base_b, tw_b, ppm_b, 10_000, ramp_level(F.BAL0[1], t_15 - 0.08), t_lay, tap=False, seed=32, open=0.12))
    add(LitTxt(F.NAMES[0], xa, base_b + 300, 92, t_lay, t_big - 0.05, rgb=INK, track=0.05))
    add(LitTxt(F.NAMES[1], xb, base_b + 300, 92, t_lay, t_small - 0.05, rgb=INK, track=0.05))
    lx_a, lx_b = xa + 215, xb + 215
    add(Land(lx_a, by - 120, 150, F.BAL0[0], t_9 - 0.02, fmt=lambda v: F.BAL0_S[0], align="left", rgb=INK, spin_from=t_lay))
    add(Land(lx_a, by + 40, 150, F.RATES[0], t_24 - 0.02, fmt=lambda v: F.RATE_S[0], align="left", rgb=VERM_DEEP,
             spin_from=t_lay))
    add(LitTxt("A YEAR", lx_a, by + 135, 84, t_lay, t_24 + 0.1, rgb=MUTE, align="left", track=0.06))
    add(Land(lx_b, by + 140, 150, F.BAL0[1], t_15 - 0.02, fmt=lambda v: F.BAL0_S[1], align="left", rgb=INK, spin_from=t_lay))
    add(Land(lx_b, by + 300, 150, F.RATES[1], t_18 - 0.02, fmt=lambda v: F.RATE_S[1], align="left", rgb=INK,
             spin_from=t_lay))
    gx, gy, gr = bx + 700, by - 20, 500
    add(RateGauge(gx, gy, gr, t_lay, needles=[(F.RATES[0], t_24 - 0.05, "A"), (F.RATES[1], t_18 - 0.05, "B")], vmax=30,
                  step=5, avg=F.AVG_RATES[0], avg_t=t_nat - 0.05, label="CARD RATES  ·  % A YEAR", num_size=96))
    ax_, ay_ = gx + gr * 1.18, gy - 330
    add(LitTxt("NATIONAL", ax_, ay_ - 110, 92, t_lay, t_nat - 0.02, rgb=INK, align="left", track=0.06, dim_rgb=(236, 230, 214)))
    add(LitTxt("AVERAGE", ax_, ay_ - 10, 92, t_lay, t_nat - 0.02, rgb=INK, align="left", track=0.06, dim_rgb=(236, 230, 214)))
    add(Land(ax_, ay_ + 130, 130, F.AVG_RATES[0], t_nat - 0.02, fmt=lambda v: F.APR_S[2026], align="left", rgb=VERM_DEEP,
             spin_from=t_lay))
    add(Txt(F.ABOVE_AVG_PTS, ax_, ay_ + 235, 84, t_nat + 0.35, rgb=MUTE, align="left", track=0.04))
    add(Txt("CARD A", ax_, ay_ + 320, 84, t_nat + 0.35, rgb=MUTE, align="left", track=0.04))
    note(F.UNIT + "  ·  NATIONAL AVERAGE: " + F.SRC_G19_S + ", Q3 2026 (P)", bx + 1780, by + 670, t_lay, align="right",
         max_w=2000)
    note("CARD ACCOUNTS PAYING INTEREST  ·  COMMERCIAL BANKS", bx + 1780, by + 765, t_lay, align="right", max_w=2000)
    frame(L(19) + 0.45, bx - 10, by, SW, SH, rot=-0.1, strength=0.28, light=(bx - 700, by - 400), radius=2700)
    frame(t_9 + 0.3, bx - 15, by + 5, SW, SH, zoom=Z * 1.01, rot=-0.05, strength=0.28, light=(bx - 900, by), radius=2600)
    frame(t_nat + 0.2, bx - 20, by + 5, SW, SH, zoom=Z * 1.018, rot=0.0, strength=0.28, light=(bx + 900, by - 100), radius=2600)
    frame(L(21) + 0.3, bx - 25, by + 8, SW, SH, zoom=Z * 1.024, rot=0.05, strength=0.28, light=(bx - 300, by + 100), radius=2800)
    frame(E(21) - 0.15, bx - 28, by + 10, SW, SH, zoom=Z * 1.03, rot=0.08, strength=0.28, light=(bx, by + 100), radius=3000)

    # ================================================================ C  the loans: line 22
    cx, cy = ctx.st(2, 2)
    t_lay = L(22) - 0.6
    t_pl, t_12 = W(22, "personal"), W(22, "twelve")
    t_car, t_75, t_avg = W(22, "car"), W(22, "seven"), W(22, "average")
    head("THE LOANS  ·  " + F.EXAMPLE, cx - 1740, cy - 650, t_lay, size=92, align="left", max_w=3480)
    # all four rates on one rail (the cards from 2B, grey); the loans drop in; the Fed's averages tick in vermilion
    r0, r1, ry = cx - 1700, cx + 400, cy - 10
    rail = RateRail(r0, r1, ry, t_lay, vmax=25, step=5, d=84, num_size=90,
                    markers=[(F.RATES[0], t_lay, "up", (176, 172, 164)), (F.RATES[1], t_lay, "up", (176, 172, 164)),
                             (F.RATES[2], t_12 - 0.05, "up", INK), (F.RATES[3], t_75 - 0.05, "up", INK),
                             (F.AVG_RATES[2], t_avg - 0.05, "down", VERM), (F.AVG_RATES[3], t_avg + 0.05, "down", VERM)])
    add(rail)
    add(Txt("RATES  ·  % A YEAR  ·  ONE SCALE", r0, cy - 520, 84, t_lay, rgb=MUTE, align="left", track=0.06))
    add(Txt("THIS HOUSEHOLD", r0, cy - 420, 84, t_lay, rgb=INK, align="left", track=0.06))
    for k, (rgb, t_k) in enumerate(((DEBT_INK, t_lay), (DEBT_INK, t_lay), (INK, t_12), (INK, t_75))):
        xx = rail.xof(F.RATES[k])
        lab = ("CARD A " if k == 0 else "CARD B " if k == 1 else "") + F.RATE_S[k]
        if k < 2:
            add(Txt(lab, xx, ry - 290, 92, t_lay, rgb=(150, 146, 138), track=0.04))
        else:
            add(Land(xx, ry - 290, 150, F.RATES[k], t_k - 0.02, fmt=lambda v, s_=lab: s_, rgb=INK, spin_from=t_lay))
    for k in (2, 3):
        xx = rail.xof(F.AVG_RATES[k])
        add(Land(xx, ry + 400, 130, F.AVG_RATES[k], t_avg - 0.02 + (0.1 if k == 3 else 0.0),
                 fmt=lambda v, s_=(F.PL_S if k == 2 else F.CAR_S): s_, rgb=VERM_DEEP, spin_from=t_lay))
    add(LitTxt("THE FED'S AVERAGES", rail.xof(15.2), ry + 360, 92, t_lay, t_avg + 0.1, rgb=INK, align="left", track=0.06))
    add(LitTxt("Q3 2026 (P)", rail.xof(15.2), ry + 455, 84, t_lay, t_avg + 0.1, rgb=MUTE, align="left", track=0.05))
    add(Txt(F.LOAN_AVG_NOTE, r0, cy + 665, 84, t_lay, rgb=MUTE, align="left", track=0.05, max_w=2100))
    ppm_c, tw_c = 66.0, 290.0
    base_c = cy + 400
    xl, xc = cx + 860, cx + 1500
    add(Tank(xl, base_c, tw_c, ppm_c, 10_000, ramp_level(F.BAL0[2], t_pl - 0.05), t_lay, tap=False, seed=33, open=0.12))
    add(Tank(xc, base_c, tw_c, ppm_c, 10_000, ramp_level(F.BAL0[3], t_car - 0.05, 0.8), t_lay, tap=False, seed=34, open=0.12))
    add(LitTxt(F.NAMES[2], xl, base_c + 300, 84, t_lay, t_pl - 0.05, rgb=INK, track=0.04))
    add(LitTxt(F.NAMES[3], xc, base_c + 300, 84, t_lay, t_car - 0.05, rgb=INK, track=0.04))
    add(Land(xl, cy - 470, 130, F.BAL0[2], t_pl - 0.02, fmt=lambda v: F.BAL0_S[2], rgb=INK, spin_from=t_lay))
    add(Land(xc, cy - 470, 130, F.BAL0[3], t_car - 0.02, fmt=lambda v: F.BAL0_S[3], rgb=INK, spin_from=t_lay))
    note(F.UNIT + "  ·  SOURCE: " + F.SRC_G19, cx - 1740, cy + 760, t_lay, align="left", max_w=2300)
    frame(L(22) + 0.45, cx - 10, cy, SW, SH, rot=-0.1, strength=0.28, light=(cx + 1100, cy - 100), radius=2600)
    frame(t_75 - 0.1, cx - 15, cy + 5, SW, SH, zoom=Z * 1.012, rot=-0.04, strength=0.28, light=(cx - 500, cy - 150), radius=2600)
    frame(E(22) - 0.15, cx - 22, cy + 8, SW, SH, zoom=Z * 1.024, rot=0.05, strength=0.28, light=(cx - 600, cy + 100), radius=2800)

    # ================================================================ D  the minimums, month 1: lines 23-24
    dx, dy = ctx.st(2, 3)
    t_lay = L(23) - 0.6
    t_form, t_int, t_1pc, t_35 = W(23, "formula"), W(23, "interest"), W(23, "one percent"), W(23, "thirty-five")
    t_270 = W(23, "dollars") + 0.12
    t_fixed, t_160, t_260 = W(24, "fixed"), W(24, "one hundred"), W(24, "two hundred")
    head("THE MINIMUMS, MONTH 1  ·  " + F.EXAMPLE, dx - 1740, dy - 660, t_lay, size=84, align="left", max_w=3480)
    # left: Card A's drain valve, close up (its name painted on the glass); the lever opens on the $270
    vx, vy = dx - 1400, dy + 10
    add(BigValve(vx, vy, 320, t_lay, glass_h=140, flow_t=t_270, stream_len=0.85,
                 open=lambda t: 0.2 + 0.55 * min(1.0, max(0.0, (t - t_270) / 0.4))))
    add(Txt(F.NAMES[0] + "  ·  " + F.BAL0_S[0], vx, vy - 1.55 * 320 - 40, 96, t_lay, rgb=(240, 235, 220), track=0.05))
    add(Txt("ITS DRAIN VALVE, CLOSE UP", dx - 1740, dy + 660, 84, t_lay, rgb=MUTE, align="left", track=0.05))
    # middle: the engraved formula plate, then month one worked out
    mx, mw = dx - 300, 1120
    add(EngravedPlate(mx, dy - 600, mw, [("CARD MINIMUM", 84), ("INTEREST + 1% OF BALANCE", 100),
                                         ("NEVER UNDER " + F.FLOOR_S, 92), ("!OUR ASSUMPTION", 84)], t_lay, t_form - 0.05))
    add(Loop(mx - 330, dy - 600 + 300, mx + 330, dy - 600 + 418, t_35 - 0.05, radii=(40, 40, 40, 40), width=10, rgb=VERM,
             dur=0.35, z=30))
    x0 = mx - mw / 2
    rows = ((dy + 190, "INTEREST, MONTH 1", F.CARD_A_INT_EQ + " =", F.CARD_A_INT1, F.CARD_A_INT1_S, t_int - 0.02),
            (dy + 390, "+ 1% OF BALANCE", F.CARD_A_ONE_EQ + " =", F.CARD_A_ONE1, F.CARD_A_ONE1_S, t_1pc - 0.02))
    for (yy, lab, eq, val, val_s, tt) in rows:
        add(LitTxt(lab, x0, yy - 100, 84, t_lay, tt + 0.05, rgb=MUTE, align="left", track=0.06))
        add(LitTxt(eq, x0, yy, 100, t_lay, tt, rgb=INK, align="left", track=0.04))
        add(Land(x0 + tw(eq, 100) + 36, yy, 120, val, tt, fmt=lambda v, s_=val_s: s_, align="left", rgb=INK, spin_from=t_lay))
    eq3 = F.CARD_A_INT1_S + " + " + F.CARD_A_ONE1_S + " ="
    add(LitTxt(eq3, x0, dy + 600, 120, t_lay, t_270 - 0.05, rgb=INK, align="left", track=0.04))
    add(Land(x0 + tw(eq3, 120) + 40, dy + 600, 180, F.mins1[0], t_270, fmt=lambda v: F.CARD_A_MIN1_S, align="left",
             rgb=VERM_DEEP, spin_from=t_lay))
    add(LitTxt("MONTH 1", x0 + tw(eq3, 120) + 60 + tw(F.CARD_A_MIN1_S, 180, 0.03), dy + 600, 84, t_lay, t_270 + 0.1, rgb=MUTE,
               align="left", track=0.06))
    # right: the loans' fixed payments, each through its own valve
    for k, yy, tt in ((2, dy - 230, t_160), (3, dy + 330, t_260)):
        xv = dx + 680
        add(BigValve(xv, yy, 210, t_lay, glass=False, flow_t=t_fixed + (0.1 if k == 3 else 0.0), stream_len=0.95,
                     open=lambda t, t_=t_fixed: 0.15 + 0.6 * min(1.0, max(0.0, (t - t_) / 0.4))))
        add(LitTxt(F.NAMES[k] + "  ·  FIXED", xv + 330, yy - 140, 92, t_lay, t_fixed, rgb=INK, align="left", track=0.06))
        add(Land(xv + 330, yy + 80, 180, F.DEBTS[k][4], tt - 0.02, fmt=lambda v, s_=F.FIX_PAY_S[k - 2]: s_, align="left",
                 rgb=INK, spin_from=t_lay))
        add(LitTxt("EACH MONTH", xv + 365 + tw(F.FIX_PAY_S[k - 2], 180, 0.03), yy + 80, 100, t_lay, tt + 0.1, rgb=MUTE,
                   align="left", track=0.06))
    frame(L(23) + 0.45, dx - 10, dy, SW, SH, rot=-0.1, strength=0.28, light=(dx - 1200, dy + 200), radius=2600)
    frame(t_int + 0.2, dx - 15, dy + 5, SW, SH, zoom=Z * 1.01, rot=-0.05, strength=0.28, light=(dx - 100, dy - 200), radius=2500)
    frame(t_270 + 0.2, dx - 20, dy + 5, SW, SH, zoom=Z * 1.018, rot=0.0, strength=0.28, light=(dx - 100, dy + 300), radius=2600)
    frame(L(24) + 0.3, dx - 25, dy + 8, SW, SH, zoom=Z * 1.024, rot=0.05, strength=0.28, light=(dx + 1300, dy), radius=2700)
    frame(E(24) - 0.15, dx - 28, dy + 10, SW, SH, zoom=Z * 1.03, rot=0.08, strength=0.28, light=(dx + 1300, dy + 100), radius=2900)

    # ================================================================ E  the pump, locked at $1,000: lines 25-26
    ex, ey = ctx.st(2, 4)
    t_lay = L(25) - 0.6
    t_25, t_700 = W(25, "twenty-five"), W(25, "seven hundred")
    t_key, t_1000, t_every, t_fall = W(26, "key"), W(26, "one thousand"), W(26, "every"), W(26, "minimums")
    head(F.EXAMPLE + "  ·  " + F.UNIT, ex - 1740, ey - 650, t_lay, size=84, align="left", max_w=3480)
    add(Land(ex - 1740, ey - 400, 230, F.TOTAL, t_25 - 0.02, fmt=lambda v: F.TOTAL_S, align="left", rgb=INK, spin_from=t_lay))
    add(LitTxt("OWED IN ALL", ex - 1740 + tw(F.TOTAL_S, 230, 0.03) + 60, ey - 410, 100, t_lay, t_25 + 0.1, rgb=INK,
               align="left", track=0.06))
    ppm_e, tw_e, pitch_e = 46.0, 200.0, 320.0
    base_e = ey + 300
    xs = [ex - 1580 + pitch_e * k for k in range(4)]
    for k in range(4):
        add(Tank(xs[k], base_e, tw_e, ppm_e, 10_000, F.BAL0[k], t_lay, tap=False, seed=40 + k, open=0.35))
        add(Txt(F.SHORT[k], xs[k], base_e + 290, 84, t_lay, rgb=MUTE, track=0.04))
    man_y = base_e + 140
    px, py, pr = ex + 480, ey - 210, 400
    add(Manifold(xs[0] - 40, px - pr * 0.45 - pr * 0.18, man_y, xs, base_e + 110, t_lay, d=44))
    t_m0, t_m1 = t_fall - 0.05, W(26, "fall") + 0.45
    m_end = 28

    def mins_now(t):
        if t < t_700 - 0.05:
            return 0.0
        if t < t_m0:
            return F.MINS_DUE_A[0]
        u = min(1.0, (t - t_m0) / (t_m1 - t_m0))
        m = u * (m_end - 1)
        i = int(m)
        if i >= m_end - 1:
            return F.MINS_DUE_A[m_end - 1]
        return F.MINS_DUE_A[i] + (F.MINS_DUE_A[i + 1] - F.MINS_DUE_A[i]) * (m - i)

    def pays_now(t):
        return None if t < t_1000 - 0.05 else float(F.BUDGET)

    add(Pump(px, py, pr, t_lay, mins_now, pays_now, lock_t=t_every - 0.05, vmax=F.DIAL_MAX, step=F.DIAL_STEP,
             inlet_y=man_y, label="$ A MONTH", num_size=78))
    rx = ex + 1000
    add(LitTxt("MINIMUMS DUE", rx, ey - 470, 92, t_lay, t_700 - 0.05, rgb=INK, align="left", track=0.06))
    add(Land(rx, ey - 300, 170, F.MIN_TOTAL, t_700 - 0.02, fmt=lambda v: F.MIN_TOTAL_S, align="left", rgb=INK,
             spin_from=t_lay))
    add(LitTxt("IN MONTH 1  ·  DARK NEEDLE", rx, ey - 205, 84, t_lay, t_700 + 0.1, rgb=MUTE, align="left", track=0.05))
    add(LitTxt("THEY PAY", rx, ey - 40, 92, t_lay, t_1000 - 0.05, rgb=INK, align="left", track=0.06))
    add(Land(rx, ey + 130, 170, F.BUDGET, t_1000 - 0.02, fmt=lambda v: F.BUDGET_S, align="left", rgb=VERM_DEEP,
             spin_from=t_lay))
    add(Plate(rx + 330, ey + 280, 660, 120, t_lay, t_every - 0.02, "LOCKED  ·  EVERY MONTH", size=80, style="verm",
              align="center"))
    add(LitTxt("THE DARK NEEDLE SINKS", rx, ey + 450, 84, t_lay, t_fall, rgb=MUTE, align="left", track=0.04))
    add(LitTxt("MONTHS 1–" + str(m_end) + ", SIMULATED", rx, ey + 545, 84, t_lay, t_fall, rgb=MUTE, align="left",
               track=0.04))
    note("FOR DEBT, NOTHING ELSE  ·  RATES FIXED  ·  NO NEW SPENDING", ex - 1740, ey + 760, t_lay, align="left", max_w=1800)
    frame(L(25) + 0.45, ex - 10, ey, SW, SH, rot=-0.1, strength=0.28, light=(ex - 1100, ey - 250), radius=2600)
    frame(t_700 + 0.2, ex - 15, ey + 5, SW, SH, zoom=Z * 1.01, rot=-0.05, strength=0.28, light=(ex + 900, ey - 200), radius=2500)
    frame(t_key, ex - 20, ey + 5, SW, SH, zoom=Z * 1.016, rot=0.0, strength=0.28, light=(ex + 800, ey - 100), radius=2400)
    frame(t_every + 0.2, ex - 25, ey + 8, SW, SH, zoom=Z * 1.024, rot=0.05, strength=0.28, light=(ex + 900, ey), radius=2400)
    frame(E(26) - 0.15, ex - 28, ey + 10, SW, SH, zoom=Z * 1.03, rot=0.08, strength=0.28, light=(ex + 800, ey), radius=2700)

    # ================================================================ F  month one as flows; the split: lines 27-28
    fx, fy = ctx.st(2, 5)
    t_lay = L(27) - 0.6
    t_200, t_q, t_split = W(27, "two hundred"), W(28, "question"), W(28, "split")
    head("MONTH 1  ·  WHERE THE " + F.BUDGET_S + " GOES  ·  WIDTH = DOLLARS, ONE SCALE", fx - 1740, fy - 668, t_lay, size=84,
         align="left", max_w=3480)
    k_ = F.FLOW_PX
    xl_, xm = fx - 450, fx + 900                        # the branches run from xl_ to the brass header at xm
    ys = [fy - 560, fy - 430, fy - 300, fy - 170]
    t_min = t_lay + 0.5
    for k in range(4):
        add(FlowPipe([(xl_, ys[k]), (xm, ys[k])], F.PAY1[k] * k_, t_lay, GREY_FLOW, fill_t=t_min + 0.08 * k, dur=0.5,
                     glass=110))
        add(Txt(F.SHORT[k] + "  ·  " + F.MINS1_S[k], xl_ - 60, ys[k] + 34, 96, t_lay, rgb=INK, align="right", track=0.05))
    add(Txt(F.MIN_SUM_S, xl_, fy - 25, 84, t_lay, rgb=MUTE, align="left", track=0.04))
    ye = fy + 300
    xt = fx - 560
    add(FlowPipe([(xt, ye), (xm, ye)], F.EXTRA1 * k_, t_lay, VERM, fill_t=t_200 - 0.1, dur=0.6, glass=112))
    add(Fitting(xm + 70, (ys[0] + ye) / 2, 140, ye - ys[0] + 150, t_lay))
    add(FlowPipe([(xm + 140, fy + 120), (fx + 1640, fy + 120)], F.BUDGET * k_, t_lay, GREY_FLOW, fill_t=t_min + 0.3, dur=0.5,
                 glass=330, rgb_fn=None))
    add(Txt("TO THE PUMP", fx + 1460, fy - 230, 84, t_lay, rgb=MUTE, track=0.06))
    add(Txt(F.BUDGET_S + " A MONTH", fx + 1460, fy - 110, 120, t_lay, rgb=INK, track=0.04))
    add(LitTxt(F.EXTRA_EQ, xl_, fy + 150, 84, t_lay, t_200 - 0.05, rgb=MUTE, align="left", track=0.04))
    add(Land(fx + 160, fy + 545, 150, F.EXTRA1, t_200 - 0.02, fmt=lambda v: F.EXTRA1_S + " EXTRA  ·  MONTH 1",
             rgb=VERM_DEEP, spin_from=t_lay))
    # the T: the extra's pipe forks; the two arms fill on "split"
    yu, yd = fy + 140, fy + 460
    add(Fitting(xt, ye, 150, 150, t_lay))
    add(FlowPipe([(xt, ye - 60), (xt, yu), (fx - 1700, yu)], F.EXTRA1 * k_, t_lay, VERM, fill_t=t_split - 0.2, dur=0.4,
                 glass=112, radius=50))
    add(FlowPipe([(xt, ye + 60), (xt, yd), (fx - 1700, yd)], F.EXTRA1 * k_, t_lay, VERM, fill_t=t_split - 0.12, dur=0.4,
                 glass=112, radius=50))
    add(Fitting(fx - 1715, yu, 50, 150, t_lay))
    add(Fitting(fx - 1715, yd, 50, 150, t_lay))
    add(LitTxt("AVALANCHE", fx - 1130, yu - 95, 120, t_lay, t_split, rgb=INK, track=0.08))
    add(LitTxt("SNOWBALL", fx - 1130, yd + 195, 120, t_lay, t_split + 0.08, rgb=INK, track=0.08))
    add(Txt("?", fx - 1130, fy + 385, 240, t_q - 0.05, rgb=VERM_DEEP, t_out=t_split - 0.25))
    note(F.EXAMPLE + "  ·  OUR ROUNDING", fx + 1780, fy + 690, t_lay, align="right", max_w=1500)
    add(Arrow((fx - 1820, ctx.seam_y(2) - 460), (fx - 2500, ctx.seam_y(2) - 460), t_split + 0.1, dur=0.45, width=18, head=80,
              rgb=VERM))
    frame(L(27) + 0.45, fx - 10, fy, SW, SH, rot=-0.1, strength=0.28, light=(fx + 300, fy + 200), radius=2700)
    frame(t_200 + 0.3, fx - 15, fy + 5, SW, SH, zoom=Z * 1.01, rot=-0.05, strength=0.28, light=(fx + 100, fy + 300), radius=2600)
    frame(L(28) + 0.3, fx - 20, fy + 5, SW, SH, zoom=Z * 1.018, rot=0.0, strength=0.28, light=(fx - 700, fy + 300), radius=2700)
    frame(E(28) - 0.15, fx - 25, fy + 8, SW, SH, zoom=Z * 1.026, rot=0.06, strength=0.28, light=(fx - 900, fy + 300), radius=2800)
