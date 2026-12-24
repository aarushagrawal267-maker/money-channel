"""Chapter 6  VI · THE BOTTOM LINE  (lines 91-107).  Column 6 (x = 26,000), travelled UP: stations 6A..6F at y = 13,500,
10,800 ... 0 (A at the bottom, row 5; the moves run upward; the arrow out points up to U6).

Stations (ctx.st(6, k), k = 0..5 in visiting order):
    A k=0  lines 91-93  LOOK INSIDE A CARD BANK: right, a big YOUR BANK chip (items.DecapChip) lights on "card bank" and its lid
                        comes off on "Look": inside, the die holds 28.2 pad slots (the unit, 8 a row) that fill gold on
                        "twenty-eight" ($28.2B TOTAL NET REVENUE lands); on "four" the first 22.1 light blue and 78% lands on
                        "five" (FROM INTEREST; $22.1B NET INTEREST INCOME on "interest"; $6.1B NON-INTEREST INCOME after it).
                        Left: CREDIT CARD BUSINESS · 2024 and CAPITAL ONE lit on "Capital" (Table 8 of its 10-K: the CARD
                        BUSINESS column, not 5B's consolidated Note 18; the source line says so)
    B k=1  lines 94-96  FROM REVENUE TO PROFIT: a waterfall in pads, five columns that share ONE pile (5 pads a row, piling up):
                        REVENUE 28.2 gold from the arrival; the other columns wait as dashed slots of their own slice of the
                        pile; on "ten" the CREDIT LOSSES slice goes hollow (−$10.3B) and the revenue column's top dims; on
                        "thirteen" COSTS (−$13.6B, INCL. MARKETING on "marketing"); on "taxes" TAX (−$1.0B); on "three" the
                        3.3 pads LEFT light blue: $3.3B NET INCOME
    C k=2  lines 97-98  12¢ VS 51¢, AND WHY: left, PROFIT PER $1 OF REVENUE: two $1 bars (3C's look): CAPITAL ONE · CARD
                        BUSINESS 12¢ on "twelve", VISA 51¢ on "fifty-one" (each with its arithmetic). Right, RISK (on "risk"):
                        a CARD LOANS gold bar laid out from the arrival; on "six" its last 5.88 % drops off in blue and 5.88%
                        lands (WRITTEN OFF IN 2024 · NET CHARGE-OFF RATE); VISA: NO LOANS TO WRITE OFF (3D's callback)
    D k=3  lines 99-101 AN EXAMPLE CARD, NOT A PRODUCT: a generic card and a YOU chip (lit on "you"); the card's chip pings on
                        "card"; right: $1,000 on "thousand" · A MONTH, twelve month LEDs light across the year, × 12 MONTHS
                        × 2% (on "two") CASH BACK; PAID IN FULL (an LED) on "full"; +$240 on "two hundred" (IN REWARDS, PER
                        YEAR); $0 INTEREST on "zero"
    E k=4  lines 102-103 THE SAME CARD, A $5,000 BALANCE KEPT 12 MONTHS: left, 4D's look ($5,000 bar on "five", the 22.36 %
                        blue piece on "rate", = $1,118 on "interest"); right, ONE SCALE: an INTEREST bar ($1,118) grows on
                        "interest", the REWARDS bar ($240) sits under it; on "four" four copies of the $240 bar tick in under
                        the interest bar and still fall short; +$240 − $1,118 = −$878 lands on "eight" (A YEAR)
    F k=5  lines 104-107 FOUR HABITS (general, not advice): four LED rows laid out dark, each lit on its line with what it
                        saves on the right (a trace between them lights): PAY IN FULL -> $0 INTEREST; AUTOPAY -> NO LATE FEES;
                        ANNUAL FEE < PERKS YOU USE -> PERKS > FEE; PAY DOWN A BALANCE FIRST -> 22.36% > 2%; the arrow out UP on
                        "rewards"
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or are static. Chapter 6's last key is at
E(107) − 0.15; chapters/finale.py owns everything after it (U6, the lift-off to the whole board).
"""
import kit
from kit import Txt

from items import (ACCENT, ACCENT_FILL, GHOST, GOLD, INK, MUTE, Arrow, Block, DecapChip, LED, LitTxt, MoneyBar, PadGrid,
                   PartChip, PayCard, Ping, Rule, ShareBar, Wire)

DIM2 = (44, 86, 64)                                                  # an unlit small line (dimmer than GHOST)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, head, note, Land = ctx.add, ctx.frame, ctx.head, ctx.note, ctx.Land
    SW, SH = ctx.SW, ctx.SH
    Z = ctx.fit(SW, SH)
    res = doc.res()
    tw = lambda s_, size, track=0.04: kit.text_width(res, s_, size, "cond", track)     # noqa: E731
    same = lambda s_: (lambda v_: s_)                                                  # noqa: E731

    # ================================================================ A  look inside a card bank: lines 91-93
    ax, ay = ctx.st(6, 0)
    t_lay = L(91) - 0.6                  # the J6 hold does not see 6A (J6 is 2,700 below it, like J2 / J4)
    t_card, t_look, t_cap = W(91, "card"), W(91, "Look"), W(91, "Capital")
    t_28 = W(92, "twenty-eight")
    t_four, t_five, t_int = W(93, "four"), W(93, "five"), W(93, "interest")
    # -- right: YOUR BANK, its lid lifted; inside, the year's revenue as pads
    chip = add(DecapChip(ax + 900, ay - 30, 1640, 960, t_lay, "YOUR BANK", lit_t=t_card - 0.03, open_t=t_look - 0.05,
                         name_size=170, band=0.17))
    dl, dt, dr, db = chip.die()
    cols, gp, gg = 8, 120, 28
    gw, gh = cols * gp + (cols - 1) * gg, 4 * gp + 3 * gg
    assert gw < dr - dl - 40 and gh < db - dt - 20, (gw, dr - dl, gh, db - dt)
    gx0, gy0 = (dl + dr) / 2 - gw / 2, (dt + db) / 2 - gh / 2
    add(PadGrid(gx0, gy0, cols, gp, t_look + 0.35, F.C_REV_PADS, gap=gg, z=45,
                fills=[(t_look + 0.35, 0, F.C_REV_PADS, "ghost", 0.3), (t_28 - 0.05, 0, F.C_REV_PADS, "gold", 0.6),
                       (t_four - 0.05, 0, F.C_NII_PADS, "lit", 0.8)]))
    # -- left: whose bank, what came in, and from where
    x0 = ax - 1780
    add(LitTxt("CREDIT CARD BUSINESS  ·  2024", x0, ay - 620, 110, t_lay, t_cap - 0.05, rgb=INK, dim_rgb=MUTE, align="left",
               track=0.07))
    add(LitTxt("CAPITAL ONE", x0, ay - 420, 150, t_lay, t_cap - 0.05, align="left", track=0.05))
    assert tw("CREDIT CARD BUSINESS  ·  2024", 110, 0.07) < 1700
    add(Land(x0, ay - 130, 280, F.C_REV / 1e9, t_28 - 0.02, fmt=same(F.C_REV_S), rgb=ACCENT, align="left", spin_from=t_lay))
    xr = x0 + tw(F.C_REV_S, 280, 0.03) + 60
    add(LitTxt("TOTAL NET REVENUE", xr, ay - 225, 110, t_lay, t_28 + 0.05, align="left", track=0.05))
    add(LitTxt("IN ONE YEAR", xr, ay - 125, 90, t_lay, t_28 + 0.15, rgb=MUTE, dim_rgb=DIM2, align="left", track=0.07))
    assert xr + tw("TOTAL NET REVENUE", 110, 0.05) < ax - 60
    add(Land(x0, ay + 170, 240, F.c_interest_share, t_five - 0.02, fmt=same(F.C_INT_SHARE_S), rgb=ACCENT, align="left",
             spin_from=t_lay))
    xi = x0 + tw(F.C_INT_SHARE_S, 240, 0.03) + 60
    add(LitTxt("FROM INTEREST", xi, ay + 80, 120, t_lay, t_int - 0.05, align="left", track=0.05))
    add(LitTxt(F.C_NII_S + " NET INTEREST INCOME", xi, ay + 175, 92, t_lay, t_int + 0.05, rgb=MUTE, dim_rgb=DIM2, align="left",
               track=0.07))
    assert xi + tw(F.C_NII_S + " NET INTEREST INCOME", 92, 0.07) < ax - 60
    t_oth = t_int + 0.45
    add(Land(x0, ay + 440, 150, F.C_NONII / 1e9, t_oth, fmt=same(F.C_NONII_S), rgb=INK, align="left", spin_from=t_lay))
    add(LitTxt("NON-INTEREST INCOME", x0 + tw(F.C_NONII_S, 150, 0.03) + 50, ay + 435, 100, t_lay, t_oth, align="left",
               track=0.05))
    note("NET INTEREST INCOME = INTEREST EARNED − INTEREST PAID  ·  BLUE PADS = INTEREST  ·  " + F.UNIT, x0, ay + 640,
         t_lay + 0.1, align="left", max_w=3480)
    note(F.SRC_COF_T8, x0, ay + 745, t_lay + 0.1, align="left", max_w=3480)
    assert tw(F.SRC_COF_T8, 84, 0.06) < 3480
    frame(L(91) + 0.45, ax + 10, ay, SW, SH, rot=0.1, strength=0.2, light=(ax + 900, ay - 30), radius=2600)
    frame(t_look + 0.25, ax + 15, ay + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.2, light=(ax + 800, ay - 30), radius=2300)
    frame(t_28 + 0.3, ax + 20, ay + 5, SW, SH, zoom=Z * 1.02, rot=0.0, strength=0.2, light=(ax - 500, ay - 150), radius=2600)
    frame(L(93) + 0.3, ax + 25, ay + 10, SW, SH, zoom=Z * 1.028, rot=-0.06, strength=0.2, light=(ax - 300, ay + 150), radius=2700)
    frame(E(93) - 0.1, ax + 30, ay + 10, SW, SH, zoom=Z * 1.035, rot=-0.12, strength=0.2, light=(ax + 200, ay + 100), radius=2900)

    # ================================================================ B  the waterfall in pads: lines 94-96
    bx, by = ctx.st(6, 1)
    t_lay = L(94) - 0.5
    t_10, t_set, t_loans = W(94, "ten"), W(94, "set"), W(94, "loans")
    t_13, t_run, t_mkt = W(95, "thirteen"), W(95, "running"), W(95, "marketing")
    t_tax, t_33 = W(96, "taxes"), W(96, "three")
    head("FROM REVENUE TO PROFIT  ·  CREDIT CARD BUSINESS  ·  2024", bx - 1770, by - 620, t_lay + 0.1, align="left")
    add(Txt(F.UNIT, bx + 1770, by - 620, 96, t_lay + 0.1, rgb=MUTE, align="right", track=0.07))
    assert tw("FROM REVENUE TO PROFIT  ·  CREDIT CARD BUSINESS  ·  2024", 110, 0.07) + tw(F.UNIT, 96, 0.07) + 120 < 3540
    pad, gap, per = 108, 24, 5
    colw = per * pad + (per - 1) * gap
    G = (3540 - 5 * colw) / 4
    xs0 = bx - 1770
    yb = by + 250                                                    # the pile's bottom (rows pile upward)
    assert yb - 6 * pad - 5 * gap > by - 540                         # 28.2 pads in rows of 5 = 6 rows
    plan = [  # (value, label rgb, t of the slice, t of the name, sub, sub t, value text, value size)
        (F.C_REV / 1e9, INK, None, t_lay, "TOTAL, 2024", t_lay, F.C_REV_S, 150),
        (-F.C_PROV / 1e9, ACCENT, t_10, t_set, "BAD LOANS", t_loans, "−" + F.C_PROV_S, 150),
        (-F.C_EXP / 1e9, ACCENT, t_13, t_run, "INCL. MARKETING", t_mkt, "−" + F.C_EXP_S, 150),
        (-F.C_TAX / 1e9, ACCENT, t_tax, t_tax, "INCOME TAX", t_tax + 0.15, "−" + F.C_TAX_S, 150),
        (F.C_NI / 1e9, ACCENT, t_33, t_33, "WHAT IT KEPT", t_33 + 0.15, F.C_NI_S, 190)]
    for k, ((name, lo, hi), (val, vrgb, t_s, t_n, sub, t_sub, vtxt, vsz)) in enumerate(zip(F.WATERFALL, plan)):
        cx_ = xs0 + k * (colw + G)
        if k == 0:
            fills = [(t_lay, lo, hi, "gold", 0.0)]
            for (n2, lo2, hi2), (_, _, t2, *_r) in zip(F.WATERFALL[1:4], plan[1:4]):
                fills.append((t2 + 0.05, lo2, hi2, "dim", 0.4))     # the revenue column drains as each slice leaves
        else:
            sty = "lit" if k == 4 else "hollow"
            fills = [(t_lay, lo, hi, "ghost", 0.0), (t_s - 0.05, lo, hi, sty, 0.5 if hi - lo > 2 else 0.25)]
        add(PadGrid(cx_, yb, per, pad, t_lay, F.C_REV_PADS, gap=gap, origin="bottom", fills=fills))
        mid = cx_ + colw / 2
        if k == 0:
            add(Txt(vtxt, mid, yb + 175, vsz, t_lay, rgb=vrgb, track=0.03))
            add(Txt(name, mid, yb + 285, 96, t_lay, track=0.05))
            add(Txt(sub, mid, yb + 380, 84, t_lay, rgb=MUTE, track=0.06))
        else:
            add(Land(mid, yb + 175 + (vsz - 150) * 0.3, vsz, val, t_s - 0.02, fmt=same(vtxt), rgb=vrgb, spin_from=t_lay))
            add(LitTxt(name, mid, yb + 285, 96, t_lay, t_n - 0.05, rgb=ACCENT if k == 4 else INK, track=0.05))
            add(LitTxt(sub, mid, yb + 380, 84, t_lay, t_sub, rgb=MUTE, dim_rgb=DIM2, track=0.06))
        for s_, sz_ in ((vtxt, vsz), (name, 96), (sub, 84)):
            assert tw(s_, sz_, 0.05) < colw + G - 30, (s_, tw(s_, sz_, 0.05))
    note(F.SRC_COF_T8 + "  ·  HOLLOW PADS = MONEY PAID OUT", bx - 1770, by + 745, t_lay + 0.1, align="left", max_w=3540)
    frame(L(94) + 0.45, bx + 10, by, SW, SH, rot=0.1, strength=0.2, light=(bx - 1000, by - 100), radius=2600)
    frame(t_10 + 0.25, bx + 15, by + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.2, light=(bx - 500, by - 100), radius=2400)
    frame(L(95) + 0.3, bx + 20, by + 5, SW, SH, zoom=Z * 1.02, rot=-0.02, strength=0.2, light=(bx, by), radius=2400)
    frame(L(96) + 0.25, bx + 25, by + 10, SW, SH, zoom=Z * 1.028, rot=-0.08, strength=0.2, light=(bx + 900, by + 50), radius=2400)
    frame(E(96) - 0.1, bx + 30, by + 10, SW, SH, zoom=Z * 1.035, rot=-0.12, strength=0.2, light=(bx + 1100, by + 100), radius=2700)

    # ================================================================ C  12¢ vs Visa's 51¢; the difference is risk: lines 97-98
    cx, cy = ctx.st(6, 2)
    t_lay = L(97) - 0.5
    t_12, t_visa, t_51 = W(97, "twelve"), W(97, "Visa"), W(97, "fifty-one")
    t_risk, t_wrote, t_six, t_loan = W(98, "risk"), W(98, "wrote"), W(98, "six"), W(98, "loans")
    add(Rule((cx - 40, cy - 700), (cx - 40, cy + 560), t_lay, dur=0.01, width=8, rgb=GHOST, dash=(34, 26)))
    # -- left: profit per $1 of revenue, two $1 bars on one scale (3C's look)
    head("PROFIT PER $1 OF REVENUE", cx - 1780, cy - 620, t_lay + 0.1, align="left")
    b0, bw3, bh3 = cx - 1780, 1220, 170
    rows = [("CAPITAL ONE  ·  CARDS", cy - 250, F.C_MARGIN_FRAC, t_12, F.C_MARGIN_S,
             "2024  ·  " + F.C_NI_S + " ÷ " + F.C_REV_S, t_12 - 0.3),
            ("VISA", cy + 260, F.V_MARGIN_FRAC, t_51, F.V_MARGIN_S, "FISCAL 2026  ·  " + F.V_NI_S + " ÷ " + F.V_REV_S, t_visa - 0.05)]
    for name, y_, frac, t_, val, sub, t_name in rows:
        add(LitTxt(name, b0, y_ - bh3 / 2 - 45, 115, t_lay, t_name, align="left", track=0.05))
        add(ShareBar(b0, y_, bw3, bh3, t_lay, frac, t_ - 0.25, dur=0.45))
        add(Land(b0 + bw3 + 60, y_ + 68, 190, frac, t_ - 0.02, fmt=same(val), rgb=ACCENT, align="left", spin_from=t_lay))
        add(Txt("$1", b0 + bw3, y_ - bh3 / 2 - 45, 84, t_lay, rgb=MUTE, align="right", track=0.06))
        add(Txt(sub, b0, y_ + bh3 / 2 + 100, 84, t_lay, rgb=MUTE, align="left", track=0.06))
        assert b0 + bw3 + 60 + tw(val, 190, 0.03) < cx - 120 and b0 + tw(name, 115, 0.05) < b0 + bw3 - 200, name
    # -- right: the difference is risk: card loans, and the share written off in 2024
    xR = cx + 100
    head("CAPITAL ONE  ·  CARD LOANS  ·  2024", xR, cy - 620, t_lay + 0.1, align="left")
    add(LitTxt("RISK", xR, cy - 330, 270, t_lay, t_risk - 0.05, rgb=ACCENT, dim_rgb=GHOST, align="left", track=0.04))
    xk = xR + tw("RISK", 270, 0.04) + 70
    add(LitTxt("WHO HOLDS THE LOANS", xk, cy - 420, 110, t_lay, t_risk + 0.05, align="left", track=0.05))
    add(LitTxt("AND TAKES THE LOSSES", xk, cy - 325, 92, t_lay, t_risk + 0.15, rgb=MUTE, dim_rgb=DIM2, align="left", track=0.07))
    assert xk + tw("WHO HOLDS THE LOANS", 110, 0.05) < cx + 1780
    lb_w, lb_y, lb_h = 1660, cy - 60, 190
    add(MoneyBar(xR, lb_y, lb_w, lb_h, t_lay, label="CARD LOANS", label_size=110, cuts=[(t_six - 0.1, F.NCO_FRAC)], sfx=False))
    add(Land(cx + 1780, cy + 300, 230, F.C_NCO_RATE, t_six - 0.02, fmt=same(F.NCO_S), rgb=ACCENT, align="right", spin_from=t_lay))
    add(LitTxt("WRITTEN OFF IN 2024", xR, cy + 205, 110, t_lay, t_wrote - 0.05, align="left", track=0.05))
    add(LitTxt("NET CHARGE-OFF RATE", xR, cy + 300, 90, t_lay, t_wrote + 0.05, rgb=MUTE, dim_rgb=DIM2, align="left", track=0.07))
    assert xR + tw("WRITTEN OFF IN 2024", 110, 0.05) < cx + 1780 - tw(F.NCO_S, 230, 0.03) - 80
    add(LitTxt("VISA: NO LOANS TO WRITE OFF", xR, cy + 470, 100, t_lay, t_loan - 0.1, rgb=INK, dim_rgb=GHOST, align="left",
               track=0.06))
    note(F.SRC_COF_T8, cx - 1780, cy + 640, t_lay + 0.1, align="left", max_w=3480)
    note(F.SRC_V10K, cx - 1780, cy + 745, t_lay + 0.1, align="left", max_w=3480)
    frame(L(97) + 0.45, cx + 10, cy, SW, SH, rot=0.1, strength=0.2, light=(cx - 900, cy - 250), radius=2500)
    frame(t_51 + 0.1, cx + 15, cy + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(cx - 900, cy + 200), radius=2400)
    frame(L(98) + 0.3, cx + 20, cy + 5, SW, SH, zoom=Z * 1.022, rot=-0.02, strength=0.2, light=(cx + 900, cy - 250), radius=2400)
    frame(t_six + 0.2, cx + 25, cy + 10, SW, SH, zoom=Z * 1.03, rot=-0.08, strength=0.2, light=(cx + 1000, cy + 150), radius=2400)
    frame(E(98) - 0.1, cx + 30, cy + 10, SW, SH, zoom=Z * 1.035, rot=-0.12, strength=0.2, light=(cx + 600, cy + 200), radius=2800)

    # ================================================================ D  an example card, paid in full: lines 99-101
    dx, dy = ctx.st(6, 3)
    t_lay = L(99) - 0.5
    t_you = W(99, "you?")
    t_th, t_month, t_card2, t_two, t_cash, t_full = (W(100, "thousand"), W(100, "month"), W(100, "card"), W(100, "two"),
                                                     W(100, "cash"), W(100, "full"))
    t_240, t_year, t_zero, t_int0 = W(101, "two"), W(101, "year"), W(101, "zero"), W(101, "interest")
    add(Rule((dx - 120, dy - 700), (dx - 120, dy + 560), t_lay, dur=0.01, width=8, rgb=GHOST, dash=(34, 26)))
    add(LitTxt(F.EXAMPLE_CARD, dx - 1780, dy - 620, 110, t_lay, t_lay + 0.1, rgb=INK, dim_rgb=MUTE, align="left", track=0.07))
    card = add(PayCard(dx - 1020, dy - 110, 1080, t_lay, rot=-4, tier="rewards", sfx=False))
    add(Ping(*card.chip_xy(), t_card2 - 0.02, r=220, rings=2))
    you = add(PartChip(dx - 1440, dy + 440, 480, 200, t_lay, "YOU", lit_t=t_you - 0.03, pins="t", name_size=110))
    add(LED(dx - 1050, dy + 440, t_full - 0.03, size=58, t_in=t_lay, label="PAID IN FULL", label_size=110, label_rgb=INK))
    assert dx - 1050 + 58 * 1.9 + tw("PAID IN FULL", 110, 0.06) < dx - 160
    px_, py_ = you.pin("t", 0.5)
    add(Wire([(px_, py_), (px_, dy + 250)], t_lay, dur=0.01, width=18, lit=t_you, pulses=[(t_you, 0.45)]))
    # -- right: the year's arithmetic
    xr0 = dx + 20
    add(Land(xr0, dy - 400, 200, F.SPEND_MO, t_th - 0.02, fmt=same(F.SPEND_MO_S), rgb=INK, align="left", spin_from=t_lay))
    add(LitTxt("A MONTH", xr0 + tw(F.SPEND_MO_S, 200, 0.03) + 50, dy - 405, 120, t_lay, t_month - 0.05, align="left", track=0.05))
    t_y0 = t_month + 0.05
    for m in range(F.MONTHS):                                        # a year of months, one LED each
        add(LED(xr0 + 60 + m * 128, dy - 250, t_y0 + m * 0.085, size=44, t_in=t_lay, sfx=False))
    assert xr0 + 60 + 11 * 128 + 60 < dx + 1780
    x_ = xr0
    for p_, tp, rgb_, sz in ((F.EX_YEAR_S[0], t_y0 + 0.6, INK, 130), (F.EX_YEAR_S[1], t_two - 0.05, ACCENT, 130),
                             ("CASH BACK", t_cash - 0.05, INK, 100)):
        add(LitTxt(p_, x_, dy - 60, sz, t_lay, tp, rgb=rgb_, align="left", track=0.04))
        x_ += tw(p_, sz) + 50
    assert x_ < dx + 1780
    add(Land(xr0, dy + 260, 300, F.rewards_2pct, t_240 - 0.02, fmt=same(F.REWARDS_2_S), rgb=ACCENT, align="left",
             spin_from=t_lay))
    xq = xr0 + tw(F.REWARDS_2_S, 300, 0.03) + 60
    add(LitTxt("IN REWARDS", xq, dy + 150, 120, t_lay, t_240 + 0.05, align="left", track=0.05))
    add(LitTxt("PER YEAR", xq, dy + 255, 96, t_lay, t_year - 0.05, rgb=MUTE, dim_rgb=DIM2, align="left", track=0.07))
    add(Land(xr0, dy + 520, 200, 0, t_zero - 0.02, fmt=same(F.ZERO_S), rgb=INK, align="left", spin_from=t_lay))
    add(LitTxt("INTEREST", xr0 + tw(F.ZERO_S, 200, 0.03) + 50, dy + 515, 120, t_lay, t_int0 - 0.05, align="left", track=0.05))
    note("AN EXAMPLE  ·  " + F.SPEND_MO_S + " × 12 × " + F.CASHBACK_S + " = $240  ·  NO CARD OR BANK IS RECOMMENDED",
         dx - 1780, dy + 745, t_lay + 0.1, align="left", max_w=3480)
    assert F.SPEND_MO * 12 * F.CASHBACK == 240
    frame(L(99) + 0.45, dx + 10, dy, SW, SH, rot=0.1, strength=0.2, light=(dx - 1000, dy), radius=2500)
    frame(L(100) + 0.3, dx + 15, dy + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.2, light=(dx + 700, dy - 300), radius=2500)
    frame(t_two, dx + 20, dy + 5, SW, SH, zoom=Z * 1.02, rot=0.0, strength=0.2, light=(dx + 700, dy - 100), radius=2500)
    frame(L(101) + 0.2, dx + 25, dy + 10, SW, SH, zoom=Z * 1.028, rot=-0.06, strength=0.2, light=(dx + 700, dy + 250), radius=2500)
    frame(E(101) - 0.1, dx + 30, dy + 10, SW, SH, zoom=Z * 1.035, rot=-0.12, strength=0.2, light=(dx + 600, dy + 400), radius=2700)

    # ================================================================ E  carry $5,000 instead: lines 102-103
    ex, ey = ctx.st(6, 4)
    t_lay = L(102) - 0.5
    t_5k, t_avg, t_rate, t_intr, t_four4, t_rew = (W(102, "five"), W(102, "average"), W(102, "rate"), W(102, "interest"),
                                                  W(102, "four"), W(102, "rewards"))
    t_8 = W(103, "eight")
    add(Rule((ex - 40, ey - 520), (ex - 40, ey + 560), t_lay, dur=0.01, width=8, rgb=GHOST, dash=(34, 26)))
    head("THE SAME EXAMPLE CARD  ·  A " + F.EX_BAL_S + " BALANCE KEPT 12 MONTHS", ex - 1780, ey - 620, t_lay + 0.1, align="left")
    # -- left: 4D's look: the $5,000 bar, the year's interest at the Q3 2026 rate
    b0, bw_, byy, bh_ = ex - 1780, 1150, ey - 300, 200
    add(Block(b0, byy - bh_ / 2, b0 + bw_, byy + bh_ / 2, t_lay, rgb=GHOST, dash=(30, 22), width=8, radius=36))
    add(MoneyBar(b0, byy, bw_, bh_, t_5k - 0.12, label=F.EX_BAL_S, label_size=130))
    xe = b0 + bw_
    xi = xe + bw_ * F.EX_INT_FRAC
    assert xi < ex - 120
    add(Block(xe + 6, byy - bh_ / 2, xi, byy + bh_ / 2, t_rate - 0.05, dur=0.6, rgb=ACCENT_FILL, radius=24))
    add(Txt("+ " + F.APR_S, (xe + xi) / 2, byy - bh_ / 2 - 50, 96, t_rate - 0.05, rgb=ACCENT, track=0.04))
    fy_ = ey - 10
    x_ = b0
    for p_, tp in ((F.EX_FORMULA_S[0], t_5k - 0.05), (F.EX_FORMULA_S[1], t_rate - 0.05)):
        add(LitTxt(p_, x_, fy_, 140, t_lay, tp, align="left", track=0.04))
        x_ += tw(p_, 140) + 50
    add(Land(x_, fy_, 140, F.interest_5k, t_intr - 0.02, fmt=same(F.EX_FORMULA_S[2]), rgb=ACCENT, align="left", spin_from=t_lay))
    assert x_ + tw(F.EX_FORMULA_S[2], 140) < ex - 120, x_
    add(LitTxt("A YEAR IN INTEREST", b0, fy_ + 125, 110, t_lay, t_intr + 0.05, align="left", track=0.05))
    add(LitTxt("AT THE Q3 2026 RATE", b0, fy_ + 225, 92, t_lay, t_avg - 0.05, rgb=MUTE, dim_rgb=DIM2, align="left", track=0.07))
    # -- right: one scale, interest against rewards; four times the rewards still fall short
    xR = ex + 100
    k_ = 1520 / F.interest_5k                                        # px per dollar
    wi, wr = F.interest_5k * k_, F.rewards_2pct * k_
    add(LitTxt("INTEREST  " + F.INT5K_S, xR, ey - 420, 110, t_lay, t_intr - 0.05, rgb=ACCENT, dim_rgb=GHOST, align="left",
               track=0.05))
    yi0, yi1 = ey - 370, ey - 250
    add(Block(xR, yi0, xR + wi, yi1, t_lay, rgb=GHOST, dash=(26, 18), width=7, radius=14))
    add(Block(xR, yi0, xR + wi, yi1, t_intr - 0.05, dur=0.6, rgb=ACCENT_FILL, radius=14))
    yc0, yc1 = ey - 220, ey - 150                                    # four copies of the rewards bar under it
    for j in range(4):
        add(Block(xR + j * wr + 6, yc0, xR + (j + 1) * wr - 6, yc1, t_four4 - 0.08 + 0.11 * j, dur=0.18, rgb=GOLD, radius=10,
                  sfx=False))
    add(Txt("4 ×", xR + 4 * wr + 40, yc1 - 2, 96, t_four4 + 0.4, rgb=INK, align="left", track=0.04))
    assert 4 * wr < wi < 5 * wr and xR + wi < ex + 1780
    add(LitTxt("REWARDS  " + F.REWARDS_2_S, xR, ey + 20, 110, t_lay, t_rew - 0.1, align="left", track=0.05))
    add(Block(xR, ey + 60, xR + wr, ey + 140, t_lay + 0.2, dur=0.3, rgb=GOLD, radius=10))
    x_ = xR
    for p_, tp in ((F.NET_CARRY_MATH[0], t_8 - 0.45), (F.NET_CARRY_MATH[1], t_8 - 0.3)):
        add(LitTxt(p_, x_, ey + 400, 120, t_lay, tp, align="left", track=0.04))
        x_ += tw(p_, 120) + 45
    add(LitTxt("=", x_, ey + 400, 120, t_lay, t_8 - 0.15, align="left"))
    x_ += tw("=", 120) + 45
    add(Land(x_, ey + 400, 250, F.net_carry, t_8 - 0.02, fmt=same(F.NET_CARRY_S), rgb=ACCENT, align="left", spin_from=t_lay))
    add(LitTxt("A YEAR", x_, ey + 500, 100, t_lay, t_8 + 0.15, align="left", track=0.05))
    assert x_ + tw(F.NET_CARRY_S, 250, 0.03) < ex + 1780, x_
    note("AN EXAMPLE  ·  " + F.EX_BAL_S + " × THE Q3 2026 RATE  ·  SIMPLE ARITHMETIC, NO COMPOUNDING", ex - 1780, ey + 640,
         t_lay + 0.1, align="left", max_w=3480)
    note(F.SRC_G19, ex - 1780, ey + 745, t_lay + 0.1, align="left", max_w=3480)
    frame(L(102) + 0.45, ex + 10, ey, SW, SH, rot=0.1, strength=0.2, light=(ex - 900, ey - 200), radius=2400)
    frame(t_rate + 0.2, ex + 15, ey + 5, SW, SH, zoom=Z * 1.015, rot=0.05, strength=0.2, light=(ex - 700, ey - 100), radius=2400)
    frame(t_four4, ex + 20, ey + 5, SW, SH, zoom=Z * 1.022, rot=-0.02, strength=0.2, light=(ex + 900, ey - 250), radius=2400)
    frame(L(103) + 0.3, ex + 25, ey + 10, SW, SH, zoom=Z * 1.03, rot=-0.08, strength=0.2, light=(ex + 900, ey + 250), radius=2400)
    frame(E(103) - 0.1, ex + 30, ey + 10, SW, SH, zoom=Z * 1.035, rot=-0.12, strength=0.2, light=(ex + 700, ey + 300), radius=2700)

    # ================================================================ F  four habits: lines 104-107
    fx, fy = ctx.st(6, 5)
    t_lay = L(104) - 0.5
    hits = [(W(104, "full"), W(104, "every")), (W(105, "autopay"), W(105, "late")), (W(106, "annual"), W(106, "worth")),
            (W(107, "pay"), W(107, "chasing"))]
    t_out = W(107, "rewards")
    head("FOUR HABITS  ·  GENERAL, NOT ADVICE", fx - 1780, fy - 620, t_lay + 0.1, align="left")
    head("WHAT EACH ONE SAVES", fx + 1780, fy - 620, t_lay + 0.1, align="right")
    ys = [fy - 400, fy - 120, fy + 160, fy + 440]
    for (lab, sub, save, why), (t_led, t_save), y_ in zip(F.HABITS, hits, ys):
        add(LED(fx - 1700, y_ - 40, t_led - 0.03, size=62, t_in=t_lay))
        add(LitTxt(lab, fx - 1570, y_, 140, t_lay, t_led - 0.03, align="left", track=0.04))
        add(LitTxt(sub, fx - 1570, y_ + 100, 88, t_lay, t_led + 0.1, rgb=MUTE, dim_rgb=DIM2, align="left", track=0.06))
        add(LitTxt(save, fx + 1780, y_, 140, t_lay, t_save - 0.05, rgb=ACCENT, dim_rgb=GHOST, align="right", track=0.04))
        add(LitTxt(why, fx + 1780, y_ + 100, 88, t_lay, t_save + 0.05, rgb=MUTE, dim_rgb=DIM2, align="right", track=0.06))
        xa_, xb_ = fx - 1570 + tw(lab, 140) + 70, fx + 1780 - tw(save, 140) - 70
        assert xb_ - xa_ > 300, lab
        assert fx - 1570 + tw(sub, 88, 0.06) < fx + 1780 - tw(why, 88, 0.06) - 120, sub
        add(Wire([(xa_, y_ - 45), (xb_, y_ - 45)], t_lay, dur=0.01, width=16, lit=t_save - 0.25, pulses=[(t_save - 0.3, 0.35)]))
    note("THE OLD RULES OF THUMB, NOTHING MORE  ·  NO CARD OR BANK IS RECOMMENDED  ·  " + F.SRC_CFPB_S, fx - 1780, fy + 745,
         t_lay + 0.1, align="left", max_w=3480)
    # the arrow out, UP the bus to U6
    vx, vy = ctx.along(6, 5)
    add(Arrow((fx, fy - 560), (fx + vx * 400, fy - 560 + vy * 520), t_out - 0.05, dur=0.45, width=20, head=85, rgb=ACCENT,
              sfx=True))
    frame(L(104) + 0.45, fx + 10, fy, SW, SH, rot=0.1, strength=0.2, light=(fx - 600, fy - 400), radius=2600)
    frame(L(105) + 0.2, fx + 15, fy + 5, SW, SH, zoom=Z * 1.012, rot=0.05, strength=0.2, light=(fx - 400, fy - 120), radius=2500)
    frame(L(106) + 0.2, fx + 20, fy + 5, SW, SH, zoom=Z * 1.02, rot=0.0, strength=0.2, light=(fx - 200, fy + 160), radius=2500)
    frame(L(107) + 0.2, fx + 25, fy + 10, SW, SH, zoom=Z * 1.028, rot=-0.06, strength=0.2, light=(fx, fy + 300), radius=2600)
    # last key 0.15 s BEFORE the line ends: the camera leans up after the arrow, into the turn
    frame(E(107) - 0.15, fx + 20, fy - 40, SW, SH, zoom=Z * 1.035, rot=0.0, strength=0.2, light=(fx, fy - 200), radius=2800)
