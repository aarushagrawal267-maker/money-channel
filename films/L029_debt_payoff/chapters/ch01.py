"""Chapter 1  I · WHY DEBT COSTS SO MUCH  (lines 1-16).  Row 1 (y = 0), travelled LEFT -> RIGHT: panels 1A..1F at
x = 0, 5400 ... 27,000.

Panels (ctx.st(1, k), k = 0..5 in visiting order):
    A k=0  lines 1-3    FRAME 0, the hook: $25,000 (huge) over the example household's four glass tanks of debt ink on
                        ONE scale (ONE MARK = $1,000: Card A 9, Card B 1.5, the personal loan 4.5, the car loan 10), the
                        taps dripping; right PAID OFF IN: two glass pipes on ONE time scale, 30 MONTHS (vermilion) and
                        21+ YEARS (debt ink, 259 months). All on screen at t = 0 (fade_in 0). The tanks' names light on
                        "four"; the short pipe fills on "thirty", the long one on "twenty-one" (it takes longer); a
                        dashed ring round the tanks on "debts"; A FIXED $1,000 A MONTH / MINIMUM PAYMENTS ONLY light on
                        "plan"
    B k=1  lines 4-6    THE RACE, paused (the tease of chapter III): two rigs on one scale, AVALANCHE | SNOWBALL (four
                        tanks each, a manifold, a MONTH dial between them); the aimed valve turns vermilion on each name
                        (Card A, the highest rate; Card B, the smallest balance); on "race" both drain from the REAL
                        simulated balances, months 0 -> 5 by "first debt", where the snowball's Card B runs dry (MONTH 5)
                        and the dial stops; SAVES MORE MONEY under the avalanche on "saves"; its first tank empties only
                        in MONTH 21 (on "sixteen"); a vermilion ? on "wins", tags THE RACE · CHAPTER III ("math") and WHAT
                        RESEARCH SAYS · CHAPTER IV ("twist")
    C k=2  lines 7-9    the nation: P01 (the New York Fed's cornerstone) in a brass bezel; a tall tank of 19.1 marks (ONE
                        MARK = $1 TRILLION) and $19.1 TRILLION on "nineteen"; the cards' 1.29 marks fill vermilion and
                        CREDIT CARDS: $1.29 TRILLION on "Credit"; +$334 BILLION IN THREE MONTHS ("three hundred") and
                        +$22 BILLION ON CARDS ("twenty-two") as plates
    D k=3  lines 10-11  the card rate: P02 (a fan of credit cards) in a bezel; a chart recorder draws the G.19 card rate
                        2021 -> Q3 2026 on the voice; 22.36% lands on "twenty-two"; 16.45% (2021) with a ring on "sixteen"
    E k=4  lines 12-14  the tap: a big brass tap over a $5,000 tank (five marks, a close-up scale); 22.36% ÷ 12 and
                        ≈ 1.86% A MONTH on "one point"; ≈ $93 on "ninety" (one drop falls); EVERY MONTH, THE TAP DRIPS
                        AGAIN on "tank"; the tap keeps dripping
    F k=5  lines 15-16  four tanks, four taps dripping at four speeds (24%, 18%, 12%, 7.5%: the rate plates light on
                        "several" / "different"); a ? on "start"; a clipboard with a blank DEBT LIST (a RECREATION) slides
                        in on "list"; the vermilion arrow points out right along the main pipe, into the turn (U1)
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or are static at frame 0; the tanks' levels
are the model's month-by-month balances (pictures of the unit, fine to move). Nothing here may be added after
E(16) + 0.4; scene.py adds the turn (U1, J2).
"""
import kit
from kit import Txt
from engine import Print

from items import (DEBT, DEBT_INK, INK, MUTE, VERM, VERM_DEEP, Arrow, Bezel, ChartRecorder, Faucet, Glint, ListForm,
                   LitTxt, Loop, Manifold, MonthDial, Plate, Ring, Tank, TankBand, TimePipe)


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
        tg.x = x + (tg.width(res) / 2 if left else 0)
        tg.y = y
        return add(tg)

    # ================================================================ A  the hook (frame 0): lines 1-3
    ax, ay = ctx.st(1, 0)
    x0 = ax - 1740
    t_four = W(1, "four")
    t_30, t_21 = W(2, "thirty"), W(2, "twenty-one")
    t_debts, t_plan = W(3, "debts"), W(3, "plan")
    add(Txt(F.HOOK_BIG, x0, ay - 440, 300, -1.0, rgb=INK, align="left", track=0.03))
    kx = x0 + tw(F.HOOK_BIG, 300, 0.03) + 60
    add(Txt("OWED ON FOUR DEBTS", kx, ay - 560, 100, -1.0, rgb=INK, align="left", track=0.06))
    add(Txt("ONE HOUSEHOLD  ·  OUR EXAMPLE", kx, ay - 458, 84, -1.0, rgb=MUTE, align="left", track=0.05))
    # four tanks on ONE scale (ONE MARK = $1,000), full, the taps dripping
    ppm, tw_, pitch = 56.0, 220.0, 400.0
    base = ay + 400
    txs = [x0 + 150 + pitch * k for k in range(4)]
    for k in range(4):
        add(Tank(txs[k], base, tw_, ppm, 10_000, F.BAL0[k], -1.0, drip=0.5 + 1.6 * F.TAP_SPEED[k] / 0.24 * 0.24, seed=k,
                 open=0.12))
        add(LitTxt(F.SHORT[k], txs[k], base + 215, 92, -1.0, t_four + 0.06 * k, rgb=INK, track=0.05))
        add(LitTxt(F.BAL0_S[k], txs[k], base + 305, 92, -1.0, t_four + 0.06 * k, rgb=MUTE, track=0.04))
    add(Loop(txs[0] - 190, ay - 400, txs[3] + 200, base + 330, t_debts - 0.05, radii=(90, 90, 90, 90), width=14, rgb=VERM,
             dur=0.5, dash=(46, 30)))
    # right: PAID OFF IN, two pipes on ONE time scale (259 months = the long pipe)
    rx = ax + 140
    L259 = 1580.0
    L30 = L259 * F.A["months"] / F.MO["months"]
    add(Txt("DEBT-FREE IN", rx, ay - 600, 110, -1.0, rgb=MUTE, align="left", track=0.08))
    y1, y2 = ay - 420, ay + 110
    add(TimePipe(rx, rx + L30, y1, 96, -1.0, t_30 - 0.05, 0.45, rgb=VERM))
    add(Txt(F.PLAN_MONTHS_S, rx + L30 + 110, y1 + 95, 270, -1.0, rgb=VERM_DEEP, align="left", track=0.03))
    add(LitTxt(F.PLAN_LABEL, rx + L30 + 116, y1 + 220, 118, -1.0, t_plan - 0.1, rgb=INK, align="left", track=0.05))
    add(TimePipe(rx, rx + L259, y2, 96, -1.0, t_21 - 0.05, 1.7, rgb=DEBT, tick=L259 / F.MO["months"] * 12))
    yw = tw(F.MO_YEARS_S, 270, 0.03)
    add(Txt(F.MO_YEARS_S, rx, y2 + 380, 270, -1.0, rgb=DEBT_INK, align="left", track=0.03))
    add(LitTxt(F.MO_LABEL, rx, y2 - 82, 116, -1.0, t_plan - 0.05, rgb=INK, align="left", track=0.05))   # (stage 4: bigger,
    add(LitTxt(F.MO_MONTHS_S, rx + yw + 70, y2 + 380, 125, -1.0, t_21 + 0.6, rgb=INK, align="left", track=0.05,  # for the
               max_w=L259 - yw - 60))                                                                           # thumbnail)
    add(Txt("ONE TICK = ONE YEAR", rx + L259, ay - 600, 84, -1.0, rgb=MUTE, align="right", track=0.05))   # (stage 4)
    note(F.UNIT + "  ·  RATES FIXED", rx, ay + 650, -1.0, align="left", max_w=1640)
    note("NO NEW SPENDING  ·  NOT FINANCIAL ADVICE", rx, ay + 750, -1.0, align="left", max_w=1640)
    # camera: a tight, nearly still hold at frame 0; the lamp walks number -> pipes -> labels
    zt = 0.95
    frame(0.0, ax - 10, ay - 10, 3600, 1500, zoom=zt, rot=-0.1, strength=0.22, radius=3300)
    frame(0.8, ax - 10, ay - 10, 3600, 1500, zoom=zt * 0.999, rot=-0.1, strength=0.22, radius=3300)
    frame(t_30 + 0.2, ax - 6, ay - 6, 3600, 1500, zoom=zt * 0.996, rot=-0.06, strength=0.24, radius=3100,
          light=(ax + 700, ay - 200))
    frame(t_plan + 0.2, ax - 2, ay - 2, 3600, 1500, zoom=zt * 0.992, rot=0.0, strength=0.24, radius=3200,
          light=(ax + 300, ay))
    frame(E(3) - 0.15, ax + 2, ay + 2, 3600, 1500, zoom=zt * 0.99, rot=0.05, strength=0.24, radius=3200,
          light=(ax + 200, ay))

    # ================================================================ B  the race, paused at month 5: lines 4-6
    bx, by = ctx.st(1, 1)
    t_lay = L(4) - 0.6
    t_av, t_sn, t_race = W(4, "avalanche"), W(4, "snowball"), W(4, "race")
    t_saves, t_first, t_16 = W(5, "saves"), W(5, "first debt"), W(5, "sixteen")
    t_wins, t_math, t_twist = W(6, "wins"), W(6, "math"), W(6, "twist")
    t_go = t_race - 0.05
    m_stop = F.FIRST_S                                        # the snowball's first tank runs dry in month 5

    def clock(t):
        if t <= t_go:
            return 0.0
        return min(float(m_stop), m_stop * (t - t_go) / max(0.5, t_first - t_go))

    head(F.EXAMPLE + "  ·  BOTH PAY " + F.BUDGET_S + " A MONTH  ·  " + F.UNIT, bx - 1740, by - 668, t_lay, size=84,
         align="left", max_w=3480)
    ppm_b, tw_b, pitch_b = 46.0, 180.0, 320.0
    base_b = by + 260
    rigs = ((bx - 960, F.A, F.AVAL[0], "AVALANCHE", F.AVAL_RULE, t_av), (bx + 960, F.SN, F.SNOW[0], "SNOWBALL", F.SNOW_RULE, t_sn))
    for (cx_, sim, aim_k, name, rule, t_name) in rigs:
        xs = [cx_ - 1.5 * pitch_b + pitch_b * k for k in range(4)]
        add(LitTxt(name, cx_, by - 555, 140, t_lay, t_name, rgb=INK, track=0.08))
        add(LitTxt(rule, cx_, by - 468, 84, t_lay, t_name + 0.1, rgb=VERM_DEEP, track=0.06))
        for k in range(4):
            lev = (lambda s_, k_: (lambda t: F.bal(s_, k_, clock(t))))(sim, k)
            add(Tank(xs[k], base_b, tw_b, ppm_b, 10_000, lev, t_lay, drip=0.6 + 1.2 * F.TAP_SPEED[k] / 0.24, seed=k + 7,
                     open=(lambda t, a_=(k == aim_k): (0.95 if a_ else 0.4) if t > t_go else 0.12),
                     aim_t=t_name - 0.05 if k == aim_k else None,
                     dry_t=(t_first - 0.02) if (sim is F.SN and k == 1) else None))
            add(Txt(F.SHORT[k], xs[k], base_b + 238, 80, t_lay, rgb=MUTE, track=0.04))
        add(Manifold(xs[0] - 40, xs[3] + 40, base_b + 140, xs, base_b + 110, t_lay, d=30))
    # the month dial between the rigs (a clock: it stops at month 5)
    add(MonthDial(bx, by - 330, 130, t_lay, clock))
    # the claims, as plates under each rig
    add(Plate(bx - 1410, by + 560, 640, 110, t_lay, t_saves - 0.05, "PAYS LESS INTEREST", size=76))
    add(Plate(bx - 670, by + 560, 820, 110, t_lay, t_16 - 0.05, "FIRST EMPTY: " + F.FIRST_A_S, size=76))
    add(Plate(bx + 960, by + 560, 820, 110, t_lay, t_first - 0.05, "FIRST EMPTY: " + F.FIRST_S_S, size=76))
    add(Ring(rigs[0][0] - 1.5 * pitch_b, base_b - 246, 165, t_16 + 0.05, width=12, rgb=VERM, dur=0.4, ry=290,
             dash=(40, 26)))
    add(Txt("?", bx, by + 170, 300, t_wins - 0.05, rgb=VERM_DEEP))
    tag("THE RACE  ·  CHAPTER III", bx - 1740, by + 680, t_math, size=84)
    tg_w = kit.Tag("WHAT RESEARCH SAYS  ·  CHAPTER IV", 0, 0, 84, 0).width(res)
    tag("WHAT RESEARCH SAYS  ·  CHAPTER IV", bx + 1740 - tg_w, by + 680, t_twist, size=84)
    frame(L(4) + 0.45, bx + 10, by, SW, SH, rot=0.1, strength=0.28, light=(bx, by - 300), radius=2700)
    frame(t_race + 0.4, bx + 15, by + 5, SW, SH, zoom=Z * 1.01, rot=0.05, strength=0.28, light=(bx, by), radius=2900)
    frame(L(5) + 0.4, bx + 20, by + 5, SW, SH, zoom=Z * 1.018, rot=-0.03, strength=0.28, light=(bx + 900, by + 100), radius=2600)
    frame(L(6) + 0.3, bx + 25, by + 8, SW, SH, zoom=Z * 1.026, rot=-0.08, strength=0.28, light=(bx, by + 200), radius=2900)
    frame(E(6) - 0.15, bx + 30, by + 10, SW, SH, zoom=Z * 1.032, rot=-0.12, strength=0.28, light=(bx, by + 300), radius=3000)

    # ================================================================ C  the nation: lines 7-9
    cx, cy = ctx.st(1, 2)
    t_lay = L(7) - 0.6
    t_19, t_cc = W(8, "nineteen"), W(8, "Credit")
    t_334, t_22 = W(9, "three hundred"), W(9, "twenty-two")
    head("THE BIG PICTURE", cx - 1740, cy - 640, t_lay, align="left")
    ph = photo("P01", cx - 1020, cy - 40, 1320, 4 / 3, t_lay, rot=-0.6)
    note("PHOTO: THE FEDERAL RESERVE BANK OF NEW YORK", cx - 1680, cy - 40 + ph / 2 + 150, t_lay, align="left", max_w=1300)
    tk = add(Tank(cx + 120, cy + 540, 300, 52.0, 20e12, F.HH_DEBT, t_lay, unit=F.MARK_T, seed=3, valve=False))
    add(TankBand(tk, 0, F.CARD_DEBT, t_cc - 0.05, dur=0.5))
    tx = cx + 420
    add(Land(tx, cy - 330, 220, F.HH_DEBT, t_19 - 0.02, fmt=lambda v: F.HH_S, align="left", rgb=INK, spin_from=t_lay))
    add(LitTxt("US HOUSEHOLD DEBT  ·  Q3 2026", tx, cy - 220, 92, t_lay, t_19 + 0.1, rgb=INK, align="left",
               track=0.05, max_w=1340))
    add(Land(tx, cy + 470, 150, F.CARD_DEBT, t_cc - 0.02, fmt=lambda v: "CARDS: " + F.CARD_S, align="left", rgb=VERM_DEEP,
             spin_from=t_lay, max_w=1340))
    add(Plate(tx + 660, cy - 40, 1320, 120, t_lay, t_334 - 0.05, F.HH_QOQ_S + " IN THREE MONTHS (" + F.HH_PCT_S + ")", size=80))
    add(Plate(tx + 660, cy + 130, 1320, 120, t_lay, t_22 - 0.05, F.CARD_QOQ_S + " ON CARDS, SAME QUARTER", size=80))
    add(Txt(F.UNIT_T, cx + 120, cy - 610, 84, t_lay, rgb=MUTE, track=0.05))
    note("SOURCE: FEDERAL RESERVE BANK OF NEW YORK", tx, cy + 640, t_lay, align="left", max_w=1360)
    note("HOUSEHOLD DEBT AND CREDIT  ·  Q3 2026  ·  NOV 10, 2026", tx, cy + 740, t_lay, align="left", max_w=1360)
    frame(L(7) + 0.45, cx + 10, cy, SW, SH, rot=0.1, strength=0.28, light=(cx - 900, cy), radius=2500)
    frame(t_19 + 0.3, cx + 15, cy + 5, SW, SH, zoom=Z * 1.01, rot=0.05, strength=0.28, light=(cx + 600, cy - 200), radius=2600)
    frame(t_cc + 0.3, cx + 20, cy + 5, SW, SH, zoom=Z * 1.02, rot=-0.03, strength=0.28, light=(cx + 500, cy + 300), radius=2600)
    frame(L(9) + 0.3, cx + 25, cy + 8, SW, SH, zoom=Z * 1.028, rot=-0.08, strength=0.28, light=(cx + 1000, cy + 50), radius=2600)
    frame(E(9) - 0.15, cx + 30, cy + 10, SW, SH, zoom=Z * 1.034, rot=-0.12, strength=0.28, light=(cx + 1000, cy + 100), radius=2700)

    # ================================================================ D  the card rate: lines 10-11
    dx, dy = ctx.st(1, 3)
    t_lay = L(10) - 0.6
    t_exp, t_2236, t_1645 = W(10, "expensive"), W(10, "twenty-two"), W(11, "sixteen")
    head("THE CARD RATE  ·  CARD ACCOUNTS PAYING INTEREST", dx - 1740, dy - 640, t_lay, align="left")
    ph = photo("P02", dx - 1150, dy - 20, 1160, 4 / 3, t_lay, rot=0.5)
    note("PHOTO: A FAN OF CREDIT CARDS", dx - 1700, dy - 20 + ph / 2 + 150, t_lay, align="left", max_w=1200)
    vals = [F.APR_HIST[y] for y in F.APR_YEARS]
    ch = add(ChartRecorder(dx + 720, dy - 80, 1700, 820, vals, t_lay, t_exp, max(0.6, t_2236 - t_exp), 14.0, 24.0, width=14,
                           grid=(10, 5)))
    for i, lab in enumerate(F.APR_XLAB):
        px_, _ = ch.pt(i)
        add(Txt(lab, px_, dy + 520, 84, t_lay, rgb=MUTE, track=0.04))
    x6, y6 = ch.pt(5)
    x1_, y1_ = ch.pt(0)
    add(Land(x6 - 30, y6 + 230, 200, F.APR_HIST[2026], t_2236 - 0.02, fmt=lambda v: F.APR_S[2026], align="right", rgb=VERM_DEEP,
             spin_from=t_lay))
    add(Land(x1_ + 60, y1_ - 60, 140, F.APR_HIST[2021], t_1645 - 0.02, fmt=lambda v: F.APR_S[2021], align="left", rgb=INK,
             spin_from=t_lay))
    add(Ring(x1_, y1_, 70, t_1645 + 0.02, width=10, rgb=VERM, dur=0.35))
    note("SOURCE: " + F.SRC_G19, dx - 120, dy + 650, t_lay, align="left", max_w=1880)
    note("2026: THIRD QUARTER, PRELIMINARY", dx - 120, dy + 750,
         t_lay, align="left", max_w=1880)
    frame(L(10) + 0.45, dx + 10, dy, SW, SH, rot=0.1, strength=0.28, light=(dx + 600, dy - 100), radius=2600)
    frame(t_2236 + 0.3, dx + 15, dy + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(dx + 1300, dy - 300), radius=2400)
    frame(L(11) + 0.3, dx + 20, dy + 5, SW, SH, zoom=Z * 1.02, rot=-0.03, strength=0.28, light=(dx + 100, dy), radius=2600)
    frame(E(11) - 0.15, dx + 25, dy + 8, SW, SH, zoom=Z * 1.026, rot=-0.08, strength=0.28, light=(dx + 300, dy), radius=2700)

    # ================================================================ E  the tap: lines 12-14
    ex, ey = ctx.st(1, 4)
    t_lay = L(12) - 0.6
    t_186, t_93, t_tank, t_drip = W(12, "one point"), W(13, "ninety"), W(14, "tank"), W(14, "dripping")
    head("ONE CARD, AT THE AVERAGE RATE", ex + 120, ey - 640, t_lay, align="left")
    tank_x, tank_base = ex - 980, ey + 560
    tke = add(Tank(tank_x, tank_base, 430, 150.0, 5_000, F.TAP_BAL, t_lay, seed=11, valve=False, tap=False))
    surf = tke.ink_y(0)
    fct = add(Faucet(tank_x, tke.top() - 90, 140, t_lay, t_drip=t_drip, per=1.1, fall=surf - (tke.top() - 90) - 30,
                     drop_t=[t_93 - 0.05]))
    del fct
    add(LitTxt(F.TAP_BAL_S + " ON A CARD", tank_x + 330, tank_base - 40, 100, t_lay, t_186 - 0.3, rgb=INK, align="left",
               track=0.05))
    add(Txt(F.UNIT, tank_x + 330, tank_base + 60, 84, t_lay, rgb=MUTE, align="left", track=0.05))
    rx2 = ex + 120
    add(Txt(F.DIV_S, rx2, ey - 440, 130, t_lay, rgb=MUTE, align="left", track=0.04))
    add(Land(rx2, ey - 240, 210, F.CARD_AVG / 12, t_186 - 0.02, fmt=lambda v: F.MONTHLY_S, align="left", rgb=VERM_DEEP,
             spin_from=t_lay))
    add(LitTxt("THE YEAR'S RATE, SPREAD OVER 12 MONTHS", rx2, ey - 140, 84, t_lay, t_186 + 0.1, rgb=MUTE, align="left",
               track=0.05))
    add(TankBand(tke, F.TAP_BAL, F.TAP_BAL + F.TAP_INT, t_93 - 0.05 + 0.38, dur=0.4))     # the month's interest, on top
    add(Land(rx2, ey + 150, 300, F.TAP_INT, t_93 - 0.02, fmt=lambda v: F.TAP_INT_S, align="left", rgb=VERM_DEEP,
             spin_from=t_lay))
    add(LitTxt("INTEREST IN MONTH ONE, ON " + F.TAP_BAL_S, rx2, ey + 260, 100, t_lay, t_93 + 0.1, rgb=INK, align="left",
               track=0.05, max_w=1640))
    add(Plate(rx2 + 820, ey + 470, 1640, 130, t_lay, t_tank - 0.05, "EVERY MONTH, THE TAP DRIPS AGAIN", size=88,
              style="enamel"))
    note("AT THE G.19 AVERAGE CARD RATE  ·  Q3 2026, PRELIMINARY  ·  ROUNDED", rx2, ey + 650, t_lay,
         align="left", max_w=1640)
    frame(L(12) + 0.45, ex + 10, ey, SW, SH, rot=0.1, strength=0.28, light=(ex + 600, ey - 300), radius=2500)
    frame(t_93 + 0.3, ex + 15, ey + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.28, light=(ex + 500, ey + 150), radius=2600)
    frame(L(14) + 0.3, ex + 20, ey + 5, SW, SH, zoom=Z * 1.02, rot=-0.03, strength=0.28, light=(ex - 700, ey - 100), radius=2700)
    frame(E(14) - 0.15, ex + 25, ey + 8, SW, SH, zoom=Z * 1.026, rot=-0.08, strength=0.28, light=(ex - 300, ey), radius=2800)

    # ================================================================ F  many debts, many rates; start with a list: lines 15-16
    fx, fy = ctx.st(1, 5)
    t_lay = L(15) - 0.6
    t_sev, t_diff = W(15, "several"), W(15, "different")
    t_start, t_list = W(16, "start"), W(16, "list")
    head("SEVERAL DEBTS  ·  " + F.EXAMPLE, fx - 1740, fy - 650, t_lay, size=92, align="left", max_w=2000)
    ppm_f, tw_f, pitch_f = 60.0, 220.0, 400.0
    base_f = fy + 400
    xs = [fx - 1500 + pitch_f * k for k in range(4)]
    for k in range(4):
        add(Tank(xs[k], base_f, tw_f, ppm_f, 10_000, F.BAL0[k], t_lay, drip=(lambda t, k_=k: (0.5 + 2.2 * F.TAP_SPEED[k_] / 0.24)
                                                                            if t > t_diff - 0.2 else 0.0), tap=True, seed=k + 20,
                 open=0.12))
        add(Txt(F.SHORT[k], xs[k], base_f + 250, 84, t_lay, rgb=MUTE, track=0.04))
        add(Plate(xs[k], fy - 560, 300, 110, t_lay, (t_sev if k < 2 else t_diff) - 0.05 + 0.08 * k, F.RATE_S[k], size=80,
                  style="enamel", align="center"))
    add(LitTxt("FOUR RATES, FOUR SPEEDS OF DRIP", xs[0] - tw_f / 2, base_f + 350, 92, t_lay, t_diff + 0.1, rgb=INK,
               align="left", track=0.05))
    add(Txt("?", fx + 200, fy - 60, 330, t_start - 0.05, rgb=VERM_DEEP))
    t_with = W(16, "With")
    add(ListForm(fx + 1130, fy - 30, 1300, 1300, t_lay, rot=-2.0, form_t=t_with - 0.1,
                 lit=[(t_list - 0.1, 1), (t_list + 0.02, 2), (t_list + 0.14, 3)]))
    note(F.RECREATION + ": AN EXAMPLE FORM", fx + 520, fy + 760, t_with, align="left", max_w=1200)
    add(Arrow((fx + 1820, ctx.seam_y(1) - 460), (fx + 2500, ctx.seam_y(1) - 460), t_list + 0.05, dur=0.45, width=18,
              head=80, rgb=VERM))
    frame(L(15) + 0.45, fx + 10, fy, SW, SH, rot=0.1, strength=0.28, light=(fx - 900, fy), radius=2600)
    frame(t_diff + 0.3, fx + 15, fy + 5, SW, SH, zoom=Z * 1.01, rot=0.05, strength=0.28, light=(fx - 800, fy - 100), radius=2600)
    frame(t_list + 0.3, fx + 20, fy + 5, SW, SH, zoom=Z * 1.02, rot=-0.03, strength=0.28, light=(fx + 900, fy), radius=2700)
    frame(E(16) - 0.15, fx + 25, fy + 8, SW, SH, zoom=Z * 1.026, rot=-0.08, strength=0.28, light=(fx + 900, fy), radius=2800)
