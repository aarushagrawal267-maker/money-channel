"""Chapter 4  IV · INTEREST AND FEES  (lines 51-72).  Column 4 (x = 15,600), travelled UP: stations 4A..4F at y = 13,500,
10,800 ... 0 (A at the bottom, row 5; the moves run upward; the arrow out points up to U4).

Stations (ctx.st(4, k), k = 0..5 in visiting order):
    A k=0  lines 51-52  THE GRACE PERIOD: left, P08 (a planner with bills' due dates; a ring on "Cable due" on "due") and the
                        law (BY LAW lit on "law", the CARD Act and Regulation Z). Right, FROM STATEMENT TO DUE DATE: a
                        serpentine DELAY LINE of 21 day pads (3 rows of 7) from a STATEMENT test point to a DUE DATE LED; a
                        blue signal runs it from "reach" and every day pad lights as it passes; 21+ DAYS lands on
                        "twenty-one" under its bracket; the DUE DATE LED lights on "due". Line 52: PAID IN FULL (an LED) on
                        "all", $0 lands on "no interest" with INTEREST ON PURCHASES / MOST CARDS
    B k=1  lines 53-55  WHO CARRIES A BALANCE: two dot-matrix display parts of 100 LEDs (20 x 5, filled column by column):
                        OF EVERY 100 CARD ACCOUNTS: 50 light on "half" and ≈ 50% lands (REVOLVE lit on "carry"); OF EVERY
                        100 CARDHOLDERS: 15 light on "fifteen", ≈ 15% lands (MINIMUM PAYMENT ONLY on "minimum"); line 55: an
                        LED and HIGHEST SINCE AT LEAST 2015 on "highest" (the voice says "nine years")
    C k=2  lines 56-60  THE BALANCE AND ITS PRICE: left, P05 (the New York Fed's cornerstone), $1.29T on "one point two nine"
                        (CARD BALANCES · Q3 2026 lit on "third"; +$22B FROM Q2). Right, the G.19 card rate as a trace etched
                        on the board: 22.36% lands on "twenty-two" (Q3 2026 · PRELIMINARY · FED G.19, the Q3 2026 point lit);
                        2021 lights 16.45% on "sixteen" (the voice: "five years earlier"); the trace runs 2022, 2023 on
                        "passed", the 22% guide lights on "twenty-two"; 2024, 2025 and on to Q3 2026 on "stayed"
    D k=3  lines 61-64  WHAT IT COSTS: left, AN EXAMPLE: a $5,000 gold bar slides in on "five"; on "rate" a 22.36 % piece grows
                        on its end (blue) and × 22.36% lights; = $1,118 lands on "eleven" (A YEAR IN INTEREST); line 62: gold
                        beads run from the piece to YOUR BANK every "day", ≈ $3 lands on "three". Right, the hook's grid
                        (20 x 8): the 160 pads fill on "reached", $160B lands on "hundred"; on "fifty-two" the first 105 dim
                        (2022: $105B) and the 55 more light blue, +52% lands; +9.5% CARDHOLDERS on "ten"
    E k=4  lines 65-67  THE FEES: left, the 160 interest pads (smaller) dim on "only"; "+"; right, $31.3B lands on
                        "thirty-one" and three STACKS of pads (5 a row, piled up) fill gold: LATE (17.0, lit blue on "Late",
                        $17.0B on "seventeen"), ANNUAL (8.7, $8.7B on "eight"), OTHER (5.6, $5.6B as the line ends)
    F k=5  lines 68-72  LATE FEES BY CREDIT SCORE: two 100 % bars etched on the board, SHARE OF ACCOUNTS over SHARE OF LATE
                        FEES, joined by copper pours (Sankey bands): LOWEST SCORES · DEEP SUBPRIME ≈ 14% of accounts (blue,
                        on "fourteen") pours into 40% of late fees (on "forty"); BEST SCORES · SUPERPRIME + PRIME PLUS 59% (on
                        "fifty-nine") narrows to 7.8% (on "eight"); the middle (ALL OTHER SCORES, no figure) fills on "Keep";
                        the arrow out UP on "benefits". Figures exactly as the CFPB gives them (the report's ~14%: ≈ 14%)
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or are static. Nothing here may be added after
E(72) + 0.4; scene.py adds the turn (U4, J5).
"""
import kit
from kit import Txt
from engine import Print

from items import (ACCENT, ACCENT_FILL, GHOST, INK, MUTE, Arrow, Block, Bracket, DelayLine, LED, LedMatrix, LitTxt,
                   MoneyBar, PadGrid, PartChip, Ping, RateTrace, Ribbon, Ring, Rule, Shine, StackBar, Wire)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note, Land = ctx.add, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731

    # ================================================================ A  the grace period: lines 51-52
    ax, ay = ctx.st(4, 0)
    t_lay = L(51) - 0.6                  # 4A is not in the J4 hold's frame (STATE.md): it may be laid out early
    t_law, t_reach, t_21, t_due = W(51, "law"), W(51, "reach"), W(51, "twenty-one"), W(51, "due")
    t_all, t_most, t_noint, t_purch = W(52, "all"), W(52, "most"), W(52, "no interest"), W(52, "purchases")
    # -- left: the photo and the law
    pr = add(Print("P08", ax - 1240, ay - 300, 1060, rot=1.0, t_in=t_lay, border=0.0, pin=False))
    rx_, ry_ = doc.on(pr, 0.585, 0.565)                     # "Cable due" written in the planner
    add(Ring(rx_, ry_, 95, t_due - 0.05, width=12, rgb=ACCENT, dur=0.35))
    cap = "PHOTO: A PLANNER'S DUE DATES"
    note(cap, ax - 1770, ay + 150, t_lay + 0.1, align="left")
    assert tw(cap, 84, 0.06) < 1060
    add(LitTxt("BY LAW", ax - 1770, ay + 345, 140, t_lay, t_law - 0.05, align="left", track=0.06))
    add(Txt("CREDIT CARD ACT OF 2009", ax - 1770, ay + 455, 96, t_lay, rgb=MUTE, align="left", track=0.06))
    add(Txt("REGULATION Z, 12 CFR 1026.5(B)(2)(II)", ax - 1770, ay + 555, 84, t_lay, rgb=MUTE, align="left", track=0.06))
    assert tw("REGULATION Z, 12 CFR 1026.5(B)(2)(II)", 84, 0.06) < 1250 and "1026.5(b)(2)(ii)" in F.SRC_CARD
    # -- right: from statement to due date, a delay line of 21 day pads
    rx0 = ax - 470
    head("FROM STATEMENT TO DUE DATE", rx0, ay - 620, t_lay + 0.1, align="left")
    pitch, rgap, x0p, y0p = 160, 210, ax + 160, ay - 400
    t_run1 = t_21 + 0.25
    dl = add(DelayLine(x0p, y0p, 7, 3, pitch, rgap, t_lay, t_reach - 0.05, t_run1, pad=84, lead=125, width=20))
    sx_, sy_ = dl.start()
    add(LitTxt("STATEMENT", sx_ - 60, sy_ + 38, 110, t_lay, t_reach - 0.1, align="right", track=0.05))
    add(Ping(sx_, sy_, t_reach - 0.08, r=120, rings=1, sfx=False))
    assert sx_ - 60 - tw("STATEMENT", 110, 0.05) > rx0 - 10
    ex_, ey_ = dl.end()
    add(LED(ex_ + 70, ey_, t_due - 0.03, size=56, t_in=t_lay, label="DUE DATE", label_size=104))
    assert ex_ + 70 + 56 * 1.9 + tw("DUE DATE", 104, 0.06) < ax + 1780, ex_
    x_last = x0p + 6 * pitch
    yb_ = y0p + 2 * rgap + 105
    add(Bracket(x0p - 40, x_last + 40, yb_, t_21 - 0.15, tick=-40, dur=0.35, width=10, rgb=ACCENT, sfx=False))
    add(Land((x0p + x_last) / 2, yb_ + 225, 210, F.GRACE_MIN_DAYS, t_21 - 0.02, fmt=lambda v: F.GRACE_S, rgb=ACCENT,
             spin_from=t_lay))
    # -- line 52: paid in full -> $0 interest on purchases
    yb2 = ay + 650
    add(LED(rx0 + 60, yb2 - 45, t_all - 0.03, size=56, t_in=t_lay, label="PAID IN FULL", label_size=120, label_rgb=INK))
    xz = rx0 + 60 + 56 * 1.9 + tw("PAID IN FULL", 120, 0.06) + 160
    add(Land(xz, yb2, 230, 0, t_noint - 0.02, fmt=lambda v: F.ZERO_S, rgb=ACCENT, align="left", spin_from=t_lay))
    xl_ = xz + tw(F.ZERO_S, 230, 0.03) + 60
    add(LitTxt("INTEREST ON PURCHASES", xl_, yb2 - 95, 110, t_lay, t_noint + 0.1, align="left", track=0.05))
    add(LitTxt("MOST CARDS  ·  BY THE DUE DATE", xl_, yb2, 84, t_lay, t_most - 0.05, rgb=MUTE, align="left", track=0.07))
    assert xl_ + tw("INTEREST ON PURCHASES", 110, 0.05) < ax + 1780, xl_
    frame(L(51) + 0.45, ax + 10, ay, SW, SH, rot=0.1, strength=0.2, light=(ax - 700, ay - 200), radius=2700)
    frame(t_reach + 0.1, ax + 15, ay + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(ax + 600, ay - 200), radius=2400)
    frame(t_due + 0.2, ax + 20, ay + 5, SW, SH, zoom=Z * 1.025, rot=-0.05, strength=0.2, light=(ax + 500, ay), radius=2500)
    frame(t_all + 0.2, ax + 25, ay + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.2, light=(ax + 300, ay + 350), radius=2400)
    frame(E(52) - 0.1, ax + 30, ay + 10, SW, SH, zoom=Z * 1.035, rot=-0.12, strength=0.2, light=(ax + 400, ay + 400), radius=2600)

    # ================================================================ B  who carries a balance: lines 53-55
    bx, by = ctx.st(4, 1)
    t_lay = L(53) - 0.5
    t_half, t_carry, t_acc = W(53, "half"), W(53, "carry"), W(53, "accounts")
    t_15, t_chold, t_min = W(54, "fifteen"), W(54, "cardholders"), W(54, "minimum")
    t_high = W(55, "highest")
    pitch_m = 75
    for side, (x_, hd, n_, fig, t_n, lab, t_lab, sub, t_frame) in enumerate((
            (bx - 1745, "OF EVERY 100 CARD ACCOUNTS", F.REVOLVE_LEDS, F.REVOLVE_S, t_half, "REVOLVE", t_carry,
             "THE BALANCE ROLLS OVER", t_carry),
            (bx + 160, "OF EVERY 100 CARDHOLDERS", F.MIN_ONLY_LEDS, F.MIN_ONLY_S, t_15, "MINIMUM PAYMENT ONLY", t_min,
             "GENERAL PURPOSE CARDS", t_chold))):
        head(hd, x_, by - 620, t_lay + 0.1, align="left")
        mx = add(LedMatrix(x_, by - 100, 20, 5, pitch_m, t_lay, fills=[(t_n - 0.05, n_, 0.45 if n_ > 20 else 0.25)],
                           lit_t=t_frame - 0.05))
        assert x_ - 30 >= bx - 1780 and x_ + mx.width() + 30 <= bx + (-100 if side == 0 else 1780) + 1, mx.width()
        add(Land(x_, by - 240, 280, n_, t_n - 0.02, fmt=lambda v, s_=fig: s_, rgb=ACCENT, align="left", spin_from=t_lay))
        lx_ = x_ + tw(fig, 280, 0.03) + 60
        add(LitTxt(lab, lx_, by - 345, 130 if side == 0 else 110, t_lay, t_lab - 0.05, align="left", track=0.05))
        add(LitTxt(sub, lx_, by - 250, 90, t_lay, t_lab, rgb=MUTE, align="left", track=0.07))
        assert lx_ + tw(lab, 130 if side == 0 else 110, 0.05) < x_ + mx.width() + 10, lab
    add(Txt("BLUE = A BALANCE CARRIED INTO THE NEXT MONTH", bx - 1745, by + 500, 90, t_lay, rgb=MUTE, align="left",
            track=0.07, max_w=1640))
    ld = add(LED(bx + 220, by + 470, t_high - 0.03, size=56, t_in=t_lay, label=F.SINCE_S, label_size=110))
    add(Ping(bx + 220, by + 470, t_high - 0.02, r=150, rings=1, sfx=False))
    assert bx + 220 + 56 * 1.9 + tw(F.SINCE_S, 110, 0.06) < bx + 1780
    note(F.SRC_CFPB, bx - 1745, by + 745, t_lay + 0.1, align="left", max_w=3480)
    frame(L(53) + 0.45, bx + 10, by, SW, SH, rot=0.1, strength=0.2, light=(bx - 900, by - 150), radius=2500)
    frame(t_half + 0.3, bx + 15, by + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(bx - 900, by), radius=2400)
    frame(L(54) + 0.3, bx + 20, by + 5, SW, SH, zoom=Z * 1.025, rot=-0.05, strength=0.2, light=(bx + 900, by - 100), radius=2400)
    frame(L(55) + 0.2, bx + 25, by + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.2, light=(bx + 900, by + 250), radius=2400)
    frame(E(55) - 0.1, bx + 30, by + 10, SW, SH, zoom=Z * 1.035, rot=-0.12, strength=0.2, light=(bx + 500, by + 150), radius=2700)

    # ================================================================ C  $1.29T owed, and its price: lines 56-60
    cx, cy = ctx.st(4, 2)
    t_lay = L(56) - 0.5
    t_third, t_129 = W(56, "third"), W(56, "one point")
    t_price, t_steep = W(57, "price"), W(57, "steep")
    t_fed, t_apr, t_2236 = W(58, "Federal"), W(58, "APR"), W(58, "twenty-two")
    t_five, t_16 = W(59, "Five"), W(59, "sixteen")
    t_within, t_passed, t_22, t_stay = W(60, "Within"), W(60, "passed"), W(60, "twenty-two"), W(60, "stayed")
    add(Rule((cx - 570, cy - 700), (cx - 570, cy + 560), t_lay, dur=0.01, width=8, rgb=GHOST, dash=(34, 26)))
    # -- left: what Americans owe on cards (New York Fed)
    add(Print("P05", cx - 1215, cy - 330, 1000, rot=-1.0, t_in=t_lay, border=0.0, pin=False))
    note("PHOTO: THE NEW YORK FED", cx - 1715, cy + 145, t_lay + 0.1, align="left")
    add(Land(cx - 1715, cy + 410, 260, F.CARD_BAL / 1e12, t_129 - 0.02, fmt=lambda v: F.BAL_S, rgb=ACCENT, align="left",
             spin_from=t_lay))
    xq = cx - 1715 + tw(F.BAL_S, 260, 0.03) + 50
    add(LitTxt(F.QOQ_S, xq, cy + 320, 110, t_lay, t_129 + 0.3, align="left", track=0.04))
    add(LitTxt("FROM Q2", xq, cy + 410, 84, t_lay, t_129 + 0.3, rgb=MUTE, align="left", track=0.07))
    assert xq + tw(F.QOQ_S, 110) < cx - 620, xq
    add(LitTxt("CARD BALANCES  ·  Q3 2026", cx - 1715, cy + 530, 100, t_lay, t_third - 0.05, align="left", track=0.06))
    assert tw("CARD BALANCES  ·  Q3 2026", 100, 0.06) < 1080
    # -- right: the card rate, a trace etched on the board (G.19)
    rx0 = cx - 470
    head("CARD RATE (APR)  ·  ACCOUNTS ASSESSED INTEREST", rx0, cy - 620, t_lay + 0.1, align="left")
    assert tw("CARD RATE (APR)  ·  ACCOUNTS ASSESSED INTEREST", 110, 0.07) < 2240
    add(Land(rx0, cy - 360, 230, F.APR_HIST[2026], t_2236 - 0.02, fmt=lambda v: F.APR_S, rgb=ACCENT, align="left",
             spin_from=t_lay))
    xs_ = rx0 + tw(F.APR_S, 230, 0.03) + 50
    add(LitTxt("Q3 2026  ·  PRELIMINARY", xs_, cy - 440, 100, t_lay, t_2236, align="left", track=0.06))
    add(LitTxt("FEDERAL RESERVE G.19", xs_, cy - 350, 84, t_lay, t_fed - 0.05, rgb=MUTE, dim_rgb=GHOST, align="left",
               track=0.07))
    t_s = {2021: t_16 - 0.02, 2022: t_within, 2023: t_passed, 2024: t_stay - 0.1, 2025: t_stay + 0.15, 2026: t_2236 - 0.02}
    seg_t = dict(t_s); seg_t[2026] = t_stay + 0.45
    pts = []
    for y_ in F.APR_YEARS:
        style = {2021: "blue", 2023: "ink", 2026: "blue"}.get(y_, "mute")
        pts.append((F.APR_XLAB[y_], F.APR_HIST[y_], t_s[y_], F.APR_HIST_S[y_], style, seg_t[y_]))
    rt = add(RateTrace(rx0, cy - 230, 2190, 540, pts, F.APR_VMIN, F.APR_VMAX, t_lay,
                       guide=(F.APR_GUIDE, F.APR_GUIDE_S, t_22 - 0.05), label_size=96, year_size=92, seg_dur=0.4))
    px6, py6 = rt.pt_xy(5)
    add(Ring(px6, py6, 80, t_2236 - 0.05, width=12, rgb=ACCENT, dur=0.35))
    add(Ping(*rt.pt_xy(0), t_16 - 0.02, r=140, rings=1, sfx=False))
    note(F.SRC_NYF, cx - 1715, cy + 640, t_lay + 0.1, align="left", max_w=3480)
    note(F.SRC_G19 + "  ·  COMMERCIAL BANKS  ·  Q3 2026 PRELIMINARY", cx - 1715, cy + 745, t_lay + 0.1, align="left",
         max_w=3480)
    frame(L(56) + 0.45, cx + 10, cy, SW, SH, rot=0.1, strength=0.2, light=(cx - 1100, cy), radius=2400)
    frame(t_129 + 0.3, cx + 15, cy + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.2, light=(cx - 1100, cy + 250), radius=2300)
    frame(L(57) + 0.3, cx + 20, cy + 5, SW, SH, zoom=Z * 1.02, rot=0.0, strength=0.2, light=(cx + 200, cy - 150), radius=2700)
    frame(t_2236 + 0.3, cx + 25, cy + 5, SW, SH, zoom=Z * 1.028, rot=-0.05, strength=0.2, light=(cx + 300, cy - 250), radius=2500)
    frame(L(59) + 0.3, cx + 30, cy + 10, SW, SH, zoom=Z * 1.034, rot=-0.1, strength=0.2, light=(cx + 200, cy + 50), radius=2500)
    frame(t_passed + 0.2, cx + 30, cy + 10, SW, SH, zoom=Z * 1.038, rot=-0.12, strength=0.2, light=(cx + 700, cy - 50), radius=2600)
    frame(E(60) - 0.1, cx + 30, cy + 10, SW, SH, zoom=Z * 1.042, rot=-0.15, strength=0.2, light=(cx + 900, cy - 100), radius=2700)

    # ================================================================ D  what it costs you, and everyone: lines 61-64
    dx, dy = ctx.st(4, 3)
    t_lay = L(61) - 0.5
    t_5k, t_rate, t_pay, t_11, t_int = W(61, "five"), W(61, "rate"), W(61, "pay"), W(61, "eleven"), W(61, "interest")
    t_3, t_every, t_day = W(62, "three"), W(62, "every"), W(62, "day")
    t_cty, t_reached, t_160 = W(63, "country"), W(63, "reached"), W(63, "hundred")
    t_52, t_hold, t_ten = W(64, "fifty-two"), W(64, "cardholders"), W(64, "ten")
    add(Rule((dx - 60, dy - 700), (dx - 60, dy + 600), t_lay, dur=0.01, width=8, rgb=GHOST, dash=(34, 26)))
    # -- left: an example balance kept a year
    hd = "AN EXAMPLE  ·  A BALANCE KEPT 12 MONTHS"
    head(hd, dx - 1780, dy - 620, t_lay + 0.1, align="left", size=100)
    assert tw(hd, 100, 0.07) < 1680
    b0, bw_, byy, bh_ = dx - 1780, 1080, dy - 330, 210
    add(Block(b0, byy - bh_ / 2, b0 + bw_, byy + bh_ / 2, t_lay, rgb=GHOST, dash=(30, 22), width=8, radius=36))
    add(MoneyBar(b0, byy, bw_, bh_, t_5k - 0.12, label=F.EX_BAL_S, label_size=130))
    xe = b0 + bw_
    xi = xe + bw_ * F.EX_INT_FRAC
    add(Block(xe + 6, byy - bh_ / 2, xi, byy + bh_ / 2, t_rate - 0.05, dur=0.6, rgb=ACCENT_FILL, radius=24))
    add(Txt("+ " + F.APR_S, (xe + xi) / 2, byy - bh_ / 2 - 50, 100, t_rate - 0.05, rgb=ACCENT, track=0.04))
    fy_ = dy - 20
    x_ = b0
    for p_, tp in ((F.EX_FORMULA_S[0], t_5k - 0.05), (F.EX_FORMULA_S[1], t_rate - 0.05)):
        add(LitTxt(p_, x_, fy_, 140, t_lay, tp, align="left", track=0.04))
        x_ += tw(p_, 140) + 50
    add(Land(x_, fy_, 140, F.interest_5k, t_11 - 0.02, fmt=lambda v: F.EX_FORMULA_S[2], rgb=ACCENT, align="left",
             spin_from=t_lay))
    assert x_ + tw(F.EX_FORMULA_S[2], 140) < dx - 160, x_
    add(LitTxt("A YEAR IN INTEREST", b0, fy_ + 120, 110, t_lay, t_int - 0.05, align="left", track=0.05))
    yb = add(PartChip(dx - 520, dy + 390, 620, 210, t_lay, "YOUR BANK", lit_t=t_pay - 0.02, pins="t", name_size=100))
    px_, py_ = yb.pin("t", 0.82)
    drips = [(t_pay - 0.05, 0.7), (t_11, 0.7)] + [(t_every - 0.1 + 0.28 * k, 0.55) for k in range(int((E(62) + 0.4 - t_every) / 0.28))]
    add(Wire([(xi + 10, byy), (px_, byy), (px_, py_)], t_lay, dur=0.01, width=20, lit=t_pay, pulses=drips, gold=1, bead=60))
    add(Land(b0, dy + 480, 220, F.interest_5k / F.DAYS_YEAR, t_3 - 0.02, fmt=lambda v: F.PER_DAY_S, rgb=ACCENT, align="left",
             spin_from=t_lay))
    add(LitTxt("A DAY", b0 + tw(F.PER_DAY_S, 220, 0.03) + 50, dy + 480, 130, t_lay, t_day - 0.05, align="left", track=0.05))
    note("AN EXAMPLE  ·  $5,000 × THE Q3 2026 RATE  ·  SIMPLE ARITHMETIC", b0, dy + 745, t_lay + 0.1,
         align="left", max_w=1680)
    # -- right: the hook's grid: $160B in 2024, up from $105B in 2022
    gx0 = dx + 100
    head("INTEREST CHARGED  ·  2024 DATA", gx0, dy - 620, t_lay + 0.1, align="left")
    add(LitTxt("2022: " + F.INT22_S, dx + 1780, dy - 420, 110, t_lay, t_52 - 0.05, rgb=INK, dim_rgb=GHOST, align="right",
               track=0.05))
    assert gx0 + tw(F.INT24_S, 220, 0.03) + 60 < dx + 1780 - tw("2022: " + F.INT22_S, 110, 0.05) - 60
    add(Land(gx0, dy - 400, 220, F.INTEREST_24 / 1e9, t_160 - 0.02, fmt=lambda v: F.INT24_S, rgb=ACCENT, align="left",
             spin_from=t_lay))
    gp, gg = 60, 16
    g = add(PadGrid(gx0, dy - 330, 20, gp, t_lay, F.INT24_PADS, gap=gg,
                    fills=[(t_lay, 0, F.INT24_PADS, "ghost", 0.0), (t_reached - 0.05, 0, F.INT24_PADS, "gold", 0.6),
                           (t_52 - 0.05, 0, F.INT22_PADS, "dim", 0.3), (t_52 + 0.05, F.INT22_PADS, F.INT24_PADS, "lit", 0.35)]))
    assert gx0 + g.width() < dx + 1780 and dy - 330 + g.height() < dy + 300
    yr = dy + 470
    add(Land(gx0, yr, 200, F.interest_growth, t_52 - 0.02, fmt=lambda v: F.GROWTH_S, rgb=ACCENT, align="left", spin_from=t_lay))
    add(LitTxt("INTEREST", gx0, yr + 100, 100, t_lay, t_52, align="left", track=0.05))
    xh = gx0 + 760
    add(Land(xh, yr, 200, F.HOLDERS_GROWTH, t_ten - 0.02, fmt=lambda v: F.HOLDERS_S, rgb=INK, align="left", spin_from=t_lay))
    add(LitTxt("CARDHOLDERS", xh, yr + 100, 100, t_lay, t_hold - 0.05, align="left", track=0.05))
    assert xh + tw("CARDHOLDERS", 100, 0.05) < dx + 1780
    note(F.SRC_CFPB_S + "  ·  BOTH CHANGES 2022 TO 2024", gx0, dy + 745, t_lay + 0.1, align="left", max_w=1680)
    frame(L(61) + 0.45, dx + 10, dy, SW, SH, rot=0.1, strength=0.2, light=(dx - 1000, dy - 200), radius=2400)
    frame(t_rate + 0.2, dx + 15, dy + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(dx - 1000, dy - 100), radius=2300)
    frame(L(62) + 0.2, dx + 20, dy + 5, SW, SH, zoom=Z * 1.02, rot=0.0, strength=0.2, light=(dx - 900, dy + 300), radius=2300)
    frame(L(63) + 0.3, dx + 25, dy + 5, SW, SH, zoom=Z * 1.025, rot=-0.05, strength=0.2, light=(dx + 900, dy - 100), radius=2400)
    frame(L(64) + 0.3, dx + 30, dy + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.2, light=(dx + 900, dy + 100), radius=2400)
    frame(E(64) - 0.1, dx + 30, dy + 10, SW, SH, zoom=Z * 1.035, rot=-0.12, strength=0.2, light=(dx + 900, dy + 300), radius=2600)

    # ================================================================ E  the fees: lines 65-67
    ex, ey = ctx.st(4, 4)
    t_lay = L(65) - 0.5
    t_only, t_31, t_fees = W(65, "only"), W(66, "thirty-one"), W(66, "fees")
    t_late, t_17, t_ann, t_87 = W(67, "Late"), W(67, "seventeen"), W(67, "Annual"), W(67, "eight")
    t_oth = W(67, "billion", nth=1) + 0.2
    head("WHAT CARDHOLDERS PAID  ·  2024 DATA", ex - 1780, ey - 620, t_lay + 0.1, align="left")
    # left: the year's interest (the hook's 160 pads, smaller), dimmed on "only"
    ip, ig = 58, 16
    gi = add(PadGrid(ex - 1780, ey - 290, 20, ip, t_lay, F.INT24_PADS, gap=ig,
                     fills=[(t_lay, 0, F.INT24_PADS, "gold", 0.0), (t_only - 0.05, 0, F.INT24_PADS, "dim", 0.4)]))
    add(LitTxt(F.INT24_S + "  INTEREST", ex - 1780, ey - 360, 120, t_lay, t_only, rgb=MUTE, dim_rgb=INK, align="left",
               track=0.05))
    add(Txt(F.UNIT, ex - 1780, ey + 430, 90, t_lay, rgb=MUTE, align="left", track=0.07))
    add(LitTxt("+", ex - 1780 + gi.width() + 115, ey + 80, 260, t_lay, t_only - 0.05, rgb=ACCENT))
    # right: $31.3B of fees as three stacks of pads (5 a row, piled up)
    rx0 = ex - 40
    add(Land(rx0, ey - 400, 240, F.FEES_24 / 1e9, t_31 - 0.02, fmt=lambda v: F.FEES24_S, rgb=ACCENT, align="left",
             spin_from=t_lay))
    add(LitTxt("CARD FEES", rx0 + tw(F.FEES24_S, 240, 0.03) + 60, ey - 410, 130, t_lay, t_fees - 0.05, align="left",
               track=0.05))
    sp_, sg_, base = 84, 20, ey + 400
    xs3 = (ex - 40, ex + 610, ex + 1260)
    times = {"LATE": (t_17 - 0.02, t_late - 0.05, ACCENT), "ANNUAL": (t_87 - 0.02, t_ann - 0.05, INK),
             "OTHER": (t_oth, t_oth, INK)}
    for k, (name, npads, val) in enumerate(F.FEE_KINDS):
        fills = [(t_lay, 0, npads, "ghost", 0.0), (t_31 - 0.05 + 0.15 * k, 0, npads, "gold", 0.45)]
        if name == "LATE":
            fills.append((t_late - 0.05, 0, npads, "lit", 0.4))
        st_ = add(PadGrid(xs3[k], base, 5, sp_, t_lay, npads, gap=sg_, origin="bottom", fills=fills))
        cxk = xs3[k] + st_.width() / 2
        t_v, t_l, rgb = times[name]
        add(Land(cxk, base - st_.height() - 70, 170, npads, t_v, fmt=lambda v, s_=val: s_, rgb=rgb, spin_from=t_lay))
        add(LitTxt(name, cxk, base + 160, 130, t_lay, t_l, rgb=ACCENT if name == "LATE" else INK, track=0.06))
        assert xs3[k] + st_.width() < ex + 1780
    note(F.SRC_CFPB, ex - 1780, ey + 745, t_lay + 0.1, align="left", max_w=3480)
    frame(L(65) + 0.45, ex + 10, ey, SW, SH, rot=0.1, strength=0.2, light=(ex - 1000, ey), radius=2500)
    frame(L(66) + 0.3, ex + 15, ey + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(ex + 500, ey - 100), radius=2600)
    frame(L(67) + 0.3, ex + 20, ey + 5, SW, SH, zoom=Z * 1.025, rot=-0.05, strength=0.2, light=(ex + 100, ey), radius=2400)
    frame(t_ann + 0.1, ex + 25, ey + 10, SW, SH, zoom=Z * 1.03, rot=-0.1, strength=0.2, light=(ex + 900, ey + 50), radius=2400)
    frame(E(67) - 0.1, ex + 30, ey + 10, SW, SH, zoom=Z * 1.035, rot=-0.12, strength=0.2, light=(ex + 500, ey), radius=2700)

    # ================================================================ F  late fees by credit score: lines 68-72
    fx, fy = ctx.st(4, 5)
    t_lay = L(68) - 0.5
    t_latef, t_even = W(68, "late"), W(68, "evenly")
    t_low, t_hold1, t_14 = W(69, "lowest"), W(69, "hold"), W(69, "fourteen")
    t_pay2, t_40 = W(70, "pay"), W(70, "forty")
    t_best, t_hold2, t_59, t_pay3, t_under, t_8 = (W(71, "best"), W(71, "hold"), W(71, "fifty-nine"), W(71, "pay"),
                                                   W(71, "under"), W(71, "eight"))
    t_keep, t_who = W(72, "Keep"), W(72, "who")
    head("LATE FEES BY CREDIT SCORE  ·  2024 DATA", fx - 1780, fy - 620, t_lay + 0.1, align="left")
    bx0, bw3, bh3 = fx - 1180, 2940, 170
    y1, y2 = fy - 250, fy + 270
    A_, M_, T_ = F.DEEP_SUB_ACCTS, F.MID_ACCTS, F.TOP_ACCTS
    a_, m_, t__ = F.DEEP_SUB_LATE, F.MID_LATE, F.TOP_LATE
    b1 = add(StackBar(bx0, y1, bw3, bh3, t_lay, [(A_, "lit", t_hold1 - 0.05), (M_, "dim", t_keep - 0.05), (T_, "silk", t_hold2 - 0.05)]))
    b2 = add(StackBar(bx0, y2, bw3, bh3, t_lay, [(a_, "lit", t_40 - 0.25), (m_, "dim", t_keep + 0.1), (t__, "silk", t_under - 0.05)]))
    add(Shine(bx0, y2 - bh3 / 2, bx0 + bw3, y2 + bh3 / 2, t_even - 0.15, dur=0.8))
    for k, (t_r, t_l) in enumerate(((t_pay2 - 0.1, t_40 - 0.2), (t_keep, None), (t_pay3 - 0.05, t_under))):
        (p0, p1), (q0, q1) = b1.seg_x(k), b2.seg_x(k)
        add(Ribbon(p0 + 8, p1 - 8, y1 + bh3 / 2 + 6, q0 + 8, q1 - 8, y2 - bh3 / 2 - 6, t_r, lit_t=t_l, dur=0.45))
    # row labels (left)
    for y_, lab, t_l in ((y1, "ACCOUNTS", t_low - 0.3), (y2, "LATE FEES", t_latef - 0.05)):
        add(Txt("SHARE OF", fx - 1780, y_ - 65, 84, t_lay, rgb=MUTE, align="left", track=0.08))
        add(LitTxt(lab, fx - 1780, y_ + 55, 130, t_lay, t_l, align="left", track=0.05))
        assert tw(lab, 130, 0.05) < bx0 - (fx - 1780) - 40
    # the two groups and their figures, exactly as the CFPB gives them
    add(Land(bx0, y1 - 160, 190, A_, t_14 - 0.02, fmt=lambda v: F.LOW_ACCTS_LBL, rgb=ACCENT, align="left", spin_from=t_lay))
    xg = bx0 + tw(F.LOW_ACCTS_LBL, 190, 0.03) + 50
    add(LitTxt("LOWEST SCORES", xg, y1 - 230, 110, t_lay, t_low - 0.05, align="left", track=0.05))
    add(LitTxt(F.LOW_TIER, xg, y1 - 150, 84, t_lay, t_low, rgb=MUTE, align="left", track=0.07))
    xr_ = fx + 1760
    add(Land(xr_, y1 - 160, 190, T_, t_59 - 0.02, fmt=lambda v: F.TOP_ACCTS_S, rgb=INK, align="right", spin_from=t_lay))
    xg2 = xr_ - tw(F.TOP_ACCTS_S, 190, 0.03) - 50
    add(LitTxt("BEST SCORES", xg2, y1 - 230, 110, t_lay, t_best - 0.05, align="right", track=0.05))
    add(LitTxt(F.TOP_TIER, xg2, y1 - 150, 84, t_lay, t_best, rgb=MUTE, align="right", track=0.07))
    assert xg + tw("LOWEST SCORES", 110, 0.05) < fx - 120 and xg2 - tw(F.TOP_TIER, 84, 0.07) > fx + 120
    add(Land(bx0, y2 + 260, 190, a_, t_40 - 0.02, fmt=lambda v: F.LOW_LATE_S, rgb=ACCENT, align="left", spin_from=t_lay))
    add(Land(xr_, y2 + 260, 190, t__, t_8 - 0.02, fmt=lambda v: F.TOP_LATE_S, rgb=INK, align="right", spin_from=t_lay))
    for b_, yy in ((b1, y1), (b2, y2)):
        m0, m1 = b_.seg_x(1)
        add(LitTxt("ALL OTHER SCORES", (m0 + m1) / 2, yy + 30, 84, t_lay, t_keep, rgb=INK, dim_rgb=GHOST, track=0.08))
    note(F.SRC_CFPB + "  ·  CREDIT TIERS BY CREDIT SCORE, AS THE CFPB GROUPS THEM", fx - 1780, fy + 745, t_lay + 0.1,
         align="left", max_w=3480)
    # the arrow out, UP the bus to U4
    vx, vy = ctx.along(4, 5)
    add(Arrow((fx, fy - 560), (fx + vx * 400, fy - 560 + vy * 520), t_who - 0.05, dur=0.45, width=20, head=85, rgb=ACCENT,
              sfx=True))
    frame(L(68) + 0.45, fx + 10, fy, SW, SH, rot=0.1, strength=0.2, light=(fx, fy + 250), radius=2800)
    frame(L(69) + 0.3, fx + 15, fy + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(fx - 800, fy - 250), radius=2400)
    frame(L(70) + 0.3, fx + 20, fy + 5, SW, SH, zoom=Z * 1.022, rot=0.0, strength=0.2, light=(fx - 700, fy + 150), radius=2400)
    frame(L(71) + 0.3, fx + 25, fy + 10, SW, SH, zoom=Z * 1.028, rot=-0.06, strength=0.2, light=(fx + 900, fy), radius=2500)
    frame(L(72) + 0.3, fx + 30, fy + 10, SW, SH, zoom=Z * 1.034, rot=-0.1, strength=0.2, light=(fx, fy), radius=2900)
    # last key 0.15 s BEFORE the line ends: the camera leans up after the arrow, into the turn
    frame(E(72) - 0.15, fx + 20, fy - 40, SW, SH, zoom=Z * 1.035, rot=0.0, strength=0.2, light=(fx, fy - 500), radius=2800)
