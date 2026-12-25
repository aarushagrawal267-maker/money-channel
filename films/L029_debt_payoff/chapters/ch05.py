"""Chapter 5  V · LOWER THE RATE?  (lines 59-76).  Row 5 (y = 10,800), travelled LEFT -> RIGHT: panels 5A..5F at
x = 0, 5,400 ... 27,000. 4F asked whether the tap itself could be turned down; this chapter tries the two ways on the
example household, with every offer marked AN EXAMPLE · YOUR TERMS WILL DIFFER (F.TERMS) and, where an offer is shown,
WE DON'T RECOMMEND ANY LENDER, CARD OR COMPANY (F.NO_RECO).

Panels (ctx.st(5, k), k = 0..5 in visiting order):
    A k=0  lines 59-60  BALANCE TRANSFER: P05 (a card terminal) in a brass bezel; two GENERIC cards (no logo): on "moves"
                        debt ink runs through a glass pipe from the OLD CARD to the NEW CARD, HIGH RATE / LOW OR 0% · FOR A
                        WHILE light on their words; on "fees" a brass FEE plate on the pipe lights; 3%–5% lands on "three"
                        (TYPICAL TRANSFER FEE, OF WHAT YOU MOVE · EXPERIAN · SEP 28, 2026)
    B k=1  lines 61-62  THE EXAMPLE OFFER: an offer letter in a brass clip (a RECREATION: no lender, grey rows), its terms
                        highlighted on their words: 0% FOR 15 MONTHS ("zero"), 3% TRANSFER FEE ("three"), 24% AFTER; right:
                        Card A's tank under 1E's tap: the drip stops on "zero" (a turn arrow on the wheel; 15 MONTHS AT 0%
                        on "fifteen"); $9,000 on "nine", 3% × $9,000 = $270 on "fee", + $270 lands on "two hundred" and is
                        poured in (a vermilion band on top of the ink), NEW BALANCE $9,270 on "balance"
    C k=2  lines 63-64  SAME PLAN, WITH THE 0% OFFER (one floor, one scale, ONE MARK = $1,000): interest + fee cylinders
                        NO OFFER ≈ $4,470 (on "four") and 0% OFFER ≈ $2,570 (on "two"; its $270 fee a vermilion band),
                        ≈ $1,900 LESS; DEBT-FREE IN 28 MONTHS on "Debt-free", 2 MONTHS SOONER on "two"; Card A's tank under
                        the offer drains months 0 -> 15 on a month dial (no drip: 0%), ≈ $1,100 lands on "eleven", MONTH
                        15: THE 0% ENDS on "promo"
    D k=3  lines 65-67  THE TRAP: the same tank ($9,270) under the tap, with a 15-month TIMER: MINIMUM ONLY on "minimum",
                        the timer runs 0 -> 15 to "later" while the ink barely falls (the model's own minimum-only loop),
                        ALMOST $8,000 on "eight", the tap opens again and drips fast on "back", BACK TO 24% on
                        "twenty-four"; right: P06 (a card held to a terminal, CC0), NEW PURCHASES: the CFPB's own words on
                        "charged"; CFPB: pay off promotional balances before the promotion ends (note)
    E k=4  lines 68-71  CONSOLIDATION LOAN: Card A's and Card B's tanks (taps dripping) roll into one loan tank on "rolls"
                        (their ink runs through a brass header into it; 10.5 marks), ONE FIXED PAYMENT on "fixed"; right:
                        rates on one scale (0-25%): the Fed's 24-month personal loan 11.9% on "eleven" vs card accounts
                        charged interest 22.36% on "twenty-two", a bracket and ×1.88 on "double"; $10,500 · 24 MONTHS ·
                        11.9% on "ten", ≈ $494 A MONTH on "four"
    F k=5  lines 72-76  APR = RATE + FEES (an engraved plate, Ask CFPB #733) on "A-P-R"; the catch: the loan tank and the two
                        card tanks, now EMPTY: CARDS KEPT AT $0 and two vermilion ticks on "zero"; on "Run them up" the
                        card tanks fill again (an illustration; P07: shopping on a phone) and YOU OWE BOTH on "owe"; right:
                        a pressure gauge read as risk, a house in its vermilion zone: the needle swings in on "backed",
                        HOME-EQUITY LOAN, the FTC's own words “YOU COULD LOSE YOUR HOME” on "warns"; the tag THE MINIMUM
                        TRAP · CHAPTER VI on "common" and the vermilion arrow out RIGHT
Every number comes from ctx.F (facts.py). Facts land with ctx.Land (no roll) or as plates / lit type on their words; tank
levels are the model's month-by-month balances (F.BT_A_HIST, F.LONE_HIST) or pictures (5E's roll, 5F's refill: said).
Nothing here may be added after E(76) + 0.4; scene.py adds the turn (U5, J6).
"""
import kit
from kit import Txt
from engine import Print

from items import (DEBT, DEBT_INK, INK, MUTE, VERM, VERM_DEEP, Arrow, Bezel, Bracket, CardBlank, Check, EngravedPlate,
                   Faucet, FlowPipe, Glint, HomeGauge, LitTxt, MonthDial, OfferLetter, Ping, Plate, PromoTimer, Rule, Tank,
                   TankBand, TimePipe, TurnArrow)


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

    def split2(s_, k):
        w_ = s_.split(" ")
        a_, b_ = " ".join(w_[:k]), " ".join(w_[k:])
        assert a_ + " " + b_ == s_
        return a_, b_

    # ================================================================ A  a balance transfer, and its fee: lines 59-60
    ax, ay = ctx.st(5, 0)
    t_lay = L(59) - 0.6
    t_bal, t_moves, t_card = W(59, "balance"), W(59, "moves"), W(59, "card")
    t_low, t_zero = W(59, "low"), W(59, "zero")
    t_fees, t_typ, t_three = W(60, "fees"), W(60, "typically"), W(60, "three")
    ph = photo("P05", ax - 990, ay - 80, 1450, 1023 / 720, t_lay, rot=-0.5)
    note("PHOTO: A CARD TERMINAL AT A SHOP COUNTER", ax - 1700, ay - 80 + ph / 2 + 160, t_lay, align="left", max_w=1450)
    rx = ax - 80
    add(LitTxt("BALANCE TRANSFER", rx, ay - 600, 130, t_lay, t_bal - 0.05, rgb=INK, align="left", track=0.07))
    c1x, c2x, cy_ = ax + 300, ax + 1420, ay - 230
    add(CardBlank(c1x, cy_, 560, t_lay, label="OLD CARD", rot=-2.0, label_size=86))
    add(CardBlank(c2x, cy_, 560, t_lay, label="NEW CARD", rgb=(222, 214, 192), rot=1.5, label_size=86))
    add(FlowPipe([(c1x + 300, cy_), (c2x - 300, cy_)], 56, t_lay, DEBT, fill_t=t_moves - 0.05, dur=0.8, glass=96,
                 round_ends=True, speed=380))
    add(Plate(c1x, ay + 40, 460, 112, t_lay, t_card - 0.05, "HIGH RATE", size=82, style="enamel", align="center"))
    add(Plate(c2x, ay + 40, 720, 112, t_lay, t_low - 0.05, "LOW OR 0% · FOR A WHILE", size=82, style="verm", align="center"))
    fx_ = (c1x + c2x) / 2
    add(Plate(fx_, cy_, 200, 110, t_lay, t_fees - 0.05, "FEE", size=80, style="brass", align="center"))
    add(Ping(fx_, cy_, t_fees - 0.02, r=150, rings=2))
    add(Land(fx_, ay + 360, 250, F.BT_FEE_RANGE[1], t_three - 0.02, fmt=lambda v: F.BT_FEE_S, rgb=VERM_DEEP, spin_from=t_lay))
    add(LitTxt("TYPICAL TRANSFER FEE, OF WHAT YOU MOVE", fx_, ay + 470, 92, t_lay, t_typ - 0.05, rgb=INK, track=0.05))
    note("SOURCE: " + F.SRC_EXP, fx_, ay + 570, t_lay, max_w=1700)
    note("CARDS DRAWN GENERIC: NO REAL CARD OR LENDER  ·  " + F.NOT_ADVICE, ax - 1740, ay + 780, t_lay, align="left",
         max_w=3480)
    frame(L(59) + 0.45, ax + 10, ay, SW, SH, rot=0.1, strength=0.28, light=(ax + 700, ay - 250), radius=2600)
    frame(t_zero + 0.2, ax + 15, ay + 5, SW, SH, zoom=Z * 1.01, rot=0.05, strength=0.28, light=(ax + 1000, ay - 150), radius=2500)
    frame(L(60) + 0.3, ax + 20, ay + 5, SW, SH, zoom=Z * 1.018, rot=-0.02, strength=0.28, light=(ax + 900, ay + 150), radius=2600)
    frame(E(60) - 0.15, ax + 25, ay + 8, SW, SH, zoom=Z * 1.026, rot=-0.08, strength=0.28, light=(ax + 800, ay + 250), radius=2800)

    # ================================================================ B  the example offer; the fee added: lines 61-62
    bx, by = ctx.st(5, 1)
    t_lay = L(61) - 0.6
    t_cardA, t_nine, t_ex = W(61, "Card"), W(61, "nine"), W(61, "example")
    t_z, t_15, t_3, t_fee = W(61, "zero"), W(61, "fifteen"), W(61, "three"), W(61, "fee")
    t_270, t_added, t_balance = W(62, "two"), W(62, "added"), W(62, "balance")
    add(OfferLetter(bx - 880, by - 600, 1520, 1150, t_lay, [(F.BT_TERMS[0], t_z - 0.05), (F.BT_TERMS[1], t_3 - 0.05),
                                                           (F.BT_TERMS[2], t_fee + 0.25)],
                    size=108, rot=-1.2, title="TRANSFER OFFER"))
    tank_x, tank_base = bx + 520, by + 520
    ppm_b, tw_b = 82.0, 300.0
    tkb = add(Tank(tank_x, tank_base, tw_b, ppm_b, 10_000, F.BAL0[0], t_lay, valve=False, tap=False, seed=150))
    surf = tkb.ink_y(0)
    s_ = 110.0
    mouth_y = tkb.top() - 90
    add(Faucet(tank_x, mouth_y, s_, t_lay, t_drip=t_lay, per=0.55, fall=surf - mouth_y - 30, on=lambda t0: t0 < t_z - 0.25,
               wheel=lambda t: -70.0 * min(1.0, max(0.0, (t - t_z + 0.1) / 0.4)) if t > t_z - 0.1 else 0.0))
    wx, wy = tank_x + s_ * 1.9, mouth_y - s_ * 2.35
    add(TurnArrow(wx, wy, s_ * 1.05, -20, -200, t_z - 0.12, dur=0.4, width=16, head=56))
    add(Plate(tank_x + 360, mouth_y - 20, 560, 112, t_lay, t_15 - 0.05, F.BT_PROMO_S, size=80, style="verm", align="center"))
    rx = bx + 900
    add(LitTxt(F.NAMES[0], rx, by - 270, 110, t_lay, t_cardA - 0.05, rgb=INK, align="left", track=0.06))
    add(Land(rx, by - 110, 150, F.BAL0[0], t_nine - 0.02, fmt=lambda v: F.BAL0_S[0], align="left", rgb=INK, spin_from=t_lay))
    add(LitTxt(F.FEE_EQ, rx, by + 50, 96, t_lay, t_fee - 0.05, rgb=INK, align="left", track=0.04))
    add(Land(rx, by + 270, 210, F.FEE, t_270 - 0.02, fmt=lambda v: F.BT_PLUS_S, align="left", rgb=VERM_DEEP, spin_from=t_lay))
    add(LitTxt("NEW BALANCE " + F.BT_BAL0_S, rx, by + 410, 100, t_lay, t_balance - 0.05, rgb=INK, align="left", track=0.05))
    add(Rule((tank_x + 70, tkb.top() + 30), (tank_x + 70, surf - 10), t_270 - 0.05, dur=0.25, width=34, rgb=VERM,
             t_out=t_270 + 0.45))
    add(TankBand(tkb, F.BAL0[0], F.BT_BAL0, t_270 + 0.12, rgb=VERM, dur=0.45))
    note(F.RECREATION + ": THE OFFER LETTER (AN EXAMPLE), NO REAL LENDER  ·  " + F.UNIT, bx - 1740, by + 690, t_lay, align="left",
         max_w=3480)
    note(F.TERMS + "  ·  " + F.NO_RECO, bx - 1740, by + 780, t_lay, align="left", max_w=3480)
    frame(L(61) + 0.45, bx + 10, by, SW, SH, rot=0.1, strength=0.28, light=(bx - 900, by - 100), radius=2600)
    frame(t_z + 0.2, bx + 15, by + 5, SW, SH, zoom=Z * 1.01, rot=0.05, strength=0.28, light=(bx - 600, by + 100), radius=2700)
    frame(t_fee + 0.1, bx + 20, by + 5, SW, SH, zoom=Z * 1.018, rot=-0.02, strength=0.28, light=(bx + 700, by), radius=2600)
    frame(E(62) - 0.15, bx + 25, by + 8, SW, SH, zoom=Z * 1.026, rot=-0.08, strength=0.28, light=(bx + 900, by + 100), radius=2700)

    # ================================================================ C  same plan, with the offer: lines 63-64
    cx, cy = ctx.st(5, 2)
    t_lay = L(63) - 0.6
    t_4470, t_2570 = W(63, "four"), W(63, "two")
    t_df, t_two, t_even = W(64, "Debt-free"), W(64, "two"), W(64, "Even")
    t_1100, t_promo = W(64, "eleven"), W(64, "promo")
    head("SAME PLAN, WITH THE 0% OFFER", cx - 1740, cy - 655, t_lay, size=100, align="left", max_w=2000)
    base_c, ppm_c, tw_c = cy + 400, 112.0, 270.0
    xA, xB = cx - 1480, cx - 1030
    tkA = add(Tank(xA, base_c, tw_c, ppm_c, 5_000, fill_to(F.A["interest"], t_4470 - 0.15), t_lay, valve=False, tap=False,
                   seed=160))
    tkB = add(Tank(xB, base_c, tw_c, ppm_c, 5_000, fill_to(F.BT_COST, t_2570 - 0.15), t_lay, valve=False, tap=False, seed=161))
    del tkA
    add(TankBand(tkB, 0, F.FEE, t_2570 + 0.3, rgb=VERM, dur=0.35))
    add(Txt("INTEREST + FEE  ·  " + F.UNIT, (xA + xB) / 2, cy - 410, 84, t_lay, rgb=MUTE, track=0.05))
    add(LitTxt("NO OFFER", xA, cy - 290, 92, t_lay, t_4470 - 0.3, rgb=INK, track=0.06))
    add(LitTxt("0% OFFER", xB, cy - 290, 92, t_lay, t_2570 - 0.3, rgb=INK, track=0.06))
    add(Land(xA, cy + 565, 110, F.A["interest"], t_4470 - 0.02, fmt=lambda v: F.A_INT_S, rgb=DEBT_INK, spin_from=t_lay))
    add(Land(xB, cy + 565, 110, F.BT_COST, t_2570 - 0.02, fmt=lambda v: F.BT_COST_S, rgb=VERM_DEEP, spin_from=t_lay))
    add(LitTxt(F.FEE_S + " FEE", xB + tw_c * 0.62, base_c - 8, 84, t_lay, t_2570 + 0.35, rgb=VERM_DEEP, align="left",
               track=0.04, dim_rgb=(236, 230, 214)))
    mx = cx - 500
    add(Land(mx, cy - 150, 150, F.BT_SAVE, t_2570 + 0.45, fmt=lambda v: F.BT_SAVE_S + " LESS", align="left", rgb=VERM_DEEP,
             spin_from=t_lay))
    add(LitTxt("INTEREST + FEE, IN ALL", mx, cy - 50, 84, t_lay, t_2570 + 0.5, rgb=MUTE, align="left", track=0.05))
    add(LitTxt("DEBT-FREE IN", mx, cy + 150, 92, t_lay, t_df - 0.05, rgb=INK, align="left", track=0.06))
    add(Land(mx, cy + 290, 150, F.BT["months"], t_df - 0.02, fmt=lambda v: F.BT_MONTHS_S, align="left", rgb=INK,
             spin_from=t_lay))
    add(LitTxt(F.SOONER_S, mx, cy + 395, 100, t_lay, t_two - 0.05, rgb=VERM_DEEP, align="left", track=0.05))
    # Card A under the offer, same plan: months 0 -> 15 (no drip: 0%)
    t_go = t_df - 0.3
    clock_c = piecewise([(t_go, 0.0), (t_1100 - 0.05, 15.0)])
    tx = cx + 640
    add(Tank(tx, base_c, tw_c, ppm_c, 9_500, lambda t: interp(F.BT_A_HIST, clock_c(t)), t_lay, tap=False, seed=162,
             open=lambda t: 0.95 if t > t_go else 0.12, aim_t=t_go))
    add(LitTxt(F.NAMES[0] + ", WITH THE OFFER", tx + 230, cy - 600, 92, t_lay, t_go, rgb=INK, align="left", track=0.05))
    add(Txt("START " + F.BT_BAL0_S + "  ·  NO DRIP AT 0%", tx + 230, cy - 505, 84, t_lay, rgb=MUTE, align="left", track=0.05))
    add(MonthDial(cx + 1350, cy - 300, 150, t_lay, clock_c))
    yl = base_c - F.BT_LEFT / 1000 * ppm_c
    add(Land(tx + 230, yl + 20, 170, F.BT_LEFT, t_1100 - 0.02, fmt=lambda v: F.BT_LEFT_S, align="left", rgb=VERM_DEEP,
             spin_from=t_lay))
    add(LitTxt("STILL ON CARD A", tx + 230, yl + 125, 92, t_lay, t_1100 + 0.1, rgb=INK, align="left", track=0.05))
    add(Plate(cx + 1300, cy - 60, 760, 116, t_lay, t_promo - 0.05, F.BT_END_S, size=80, style="enamel", align="center"))
    note(F.TERMS + "  ·  OFFER: " + "  ·  ".join(F.BT_TERMS), cx - 1740, cy + 690, t_lay, align="left", max_w=3480)
    note(F.EXAMPLE + "  ·  THE SAME " + F.BUDGET_S + " A MONTH  ·  " + F.UNIT, cx - 1740, cy + 780, t_lay, align="left",
         max_w=3480)
    frame(L(63) + 0.45, cx + 10, cy, SW, SH, rot=0.1, strength=0.28, light=(cx - 1200, cy), radius=2500)
    frame(t_2570 + 0.3, cx + 14, cy + 4, SW, SH, zoom=Z * 1.008, rot=0.06, strength=0.28, light=(cx - 900, cy + 100), radius=2600)
    frame(t_df + 0.2, cx + 18, cy + 6, SW, SH, zoom=Z * 1.016, rot=0.02, strength=0.28, light=(cx - 300, cy + 200), radius=2600)
    frame(t_1100 + 0.2, cx + 22, cy + 8, SW, SH, zoom=Z * 1.024, rot=-0.04, strength=0.28, light=(cx + 900, cy), radius=2600)
    frame(E(64) - 0.15, cx + 25, cy + 10, SW, SH, zoom=Z * 1.03, rot=-0.08, strength=0.28, light=(cx + 1000, cy - 100), radius=2700)

    # ================================================================ D  the trap: minimum only, 15 months: lines 65-67
    dx, dy = ctx.st(5, 3)
    t_lay = L(65) - 0.6
    t_trap, t_min = W(65, "trap"), W(65, "minimum")
    t_later, t_eight, t_back, t_24 = W(66, "later"), W(66, "eight"), W(66, "back"), W(66, "twenty-four")
    t_new, t_charged = W(67, "new"), W(67, "charged")
    head("THE TRAP", dx - 1740, dy - 635, t_lay, size=110, align="left")
    clock_d = piecewise([(t_min, 0.0), (t_later, 15.0)])
    tank_x, tank_base = dx - 1300, dy + 400
    ppm_d, tw_d = 62.0, 300.0
    tkd = add(Tank(tank_x, tank_base, tw_d, ppm_d, 10_000, lambda t: interp(F.LONE_HIST, clock_d(t)), t_lay, tap=False,
                   seed=170, open=lambda t: 0.3 if t > t_min else 0.08))
    surf = tkd.ink_y(t_later + 1)
    s_ = 110.0
    mouth_y = tkd.top() - 90
    add(Faucet(tank_x, mouth_y, s_, t_lay, t_drip=t_back, per=0.36, fall=surf - mouth_y - 30, on=lambda t0: t0 >= t_back,
               wheel=lambda t: 80.0 * min(1.0, max(0.0, (t - t_back + 0.15) / 0.4)) if t > t_back - 0.15 else 0.0))
    wx, wy = tank_x + s_ * 1.9, mouth_y - s_ * 2.35
    add(TurnArrow(wx, wy, s_ * 1.05, -200, -20, t_back - 0.15, dur=0.4, width=16, head=56))
    colx = dx - 520
    add(PromoTimer(colx, dy - 330, 240, t_lay, clock_d, months=F.BT_MONTHS, label="", num_size=84, end_t=t_later))
    add(Txt("CARD A FROM " + F.BT_BAL0_S + "  ·  " + F.BT_PROMO_S, colx, dy + 15, 84, t_lay, rgb=MUTE, track=0.05))
    add(Plate(colx, dy + 135, 560, 110, t_lay, t_min - 0.05, "MINIMUM ONLY", size=82, style="enamel", align="center"))
    add(Land(colx, dy + 345, 160, F.lone, t_eight - 0.02, fmt=lambda v: F.LONE_S, rgb=VERM_DEEP, spin_from=t_lay))
    add(LitTxt("STILL OWED AT MONTH " + str(F.BT_MONTHS), colx, dy + 440, 84, t_lay, t_eight + 0.1, rgb=INK, track=0.05))
    add(Plate(colx, dy + 560, 560, 110, t_lay, t_24 - 0.05, F.BACK_S, size=84, style="verm", align="center"))
    # right: new purchases (the CFPB's own words)
    ph = photo("P06", dx + 960, dy - 320, 1150, 1024 / 683, t_lay, rot=0.5)
    note("PHOTO: A CARD HELD TO A TERMINAL", dx + 330, dy - 320 + ph / 2 + 140, t_lay, align="left", max_w=1400)
    add(LitTxt("NEW PURCHASES:", dx + 330, dy + 345, 100, t_lay, t_new - 0.05, rgb=INK, align="left", track=0.06))
    q1, q2 = split2(F.CFPB_BUY_Q, 4)
    add(LitTxt(q1, dx + 330, dy + 455, 92, t_lay, t_charged - 0.1, rgb=VERM_DEEP, align="left", track=0.04))
    add(LitTxt(q2, dx + 330, dy + 555, 92, t_lay, t_charged - 0.1, rgb=VERM_DEEP, align="left", track=0.04))
    note(F.SRC_CFPB, dx + 1740, dy + 690, t_lay, align="right", max_w=1300)
    note("MINIMUM: 1% OF BALANCE, AT LEAST " + F.FLOOR_S + " (OUR ASSUMPTION)", dx - 1740, dy + 690, t_lay, align="left",
         max_w=1900)
    note("CFPB: " + F.CFPB_PAYOFF, dx - 1740, dy + 780, t_lay, align="left", max_w=2150)
    note(F.TERMS, dx + 1740, dy + 780, t_lay, align="right", max_w=1250)
    frame(L(65) + 0.45, dx + 10, dy, SW, SH, rot=0.1, strength=0.28, light=(dx - 900, dy - 200), radius=2600)
    frame(t_later, dx + 14, dy + 4, SW, SH, zoom=Z * 1.008, rot=0.06, strength=0.28, light=(dx - 800, dy - 100), radius=2500)
    frame(t_24 + 0.1, dx + 18, dy + 6, SW, SH, zoom=Z * 1.016, rot=0.02, strength=0.28, light=(dx - 800, dy + 150), radius=2600)
    frame(L(67) + 0.4, dx + 22, dy + 8, SW, SH, zoom=Z * 1.024, rot=-0.04, strength=0.28, light=(dx + 900, dy), radius=2600)
    frame(E(67) - 0.15, dx + 25, dy + 10, SW, SH, zoom=Z * 1.03, rot=-0.08, strength=0.28, light=(dx + 900, dy + 200), radius=2700)

    # ================================================================ E  a consolidation loan: lines 68-71
    ex, ey = ctx.st(5, 4)
    t_lay = L(68) - 0.6
    t_cons, t_rolls, t_fixed = W(68, "consolidation"), W(68, "rolls"), W(68, "fixed")
    t_119 = W(69, "eleven")
    t_2236, t_double = W(70, "twenty-two"), W(70, "double")
    t_ten, t_494 = W(71, "ten"), W(71, "four")
    add(LitTxt("CONSOLIDATION LOAN", ex - 1740, ey - 640, 110, t_lay, t_cons - 0.05, rgb=INK, align="left", track=0.07))
    ppm_e, tw_e = 52.0, 230.0
    base_e = ey + 230
    xa_, xb_, xl_ = ex - 1540, ex - 1150, ex - 420
    t_r0, t_r1 = t_rolls - 0.05, t_rolls + 1.0

    def card_lev(k):
        b0 = F.BAL0[k]
        return lambda t: b0 if t <= t_r0 else b0 * max(0.0, 1 - (t - t_r0) / (t_r1 - t_r0)) ** 1.2

    def loan_lev(t):
        if t <= t_r0 + 0.1:
            return 0.0
        return F.CONS * min(1.0, (t - t_r0 - 0.1) / (t_r1 - t_r0)) ** 0.85
    for (xx, k) in ((xa_, 0), (xb_, 1)):
        add(Tank(xx, base_e, tw_e, ppm_e, 10_000, card_lev(k), t_lay, seed=180 + k, tap=True,
                 drip=(lambda k_: (lambda t: (0.5 + 1.6 * F.TAP_SPEED[k_] / 0.24) if t < t_r1 - 0.2 else 0.0))(k),
                 open=lambda t: 0.95 if t_r0 - 0.1 < t < t_r1 + 0.1 else 0.1))
        add(Txt(F.SHORT[k], xx, ey + 575, 84, t_lay, rgb=MUTE, track=0.04))
    add(Tank(xl_, base_e, tw_e, ppm_e, 11_000, loan_lev, t_lay, seed=182, tap=True,
             drip=lambda t: (0.5 + 1.6 * F.PL_AVG / 0.24) if t > t_r1 else 0.0,
             open=lambda t: 0.9 if t > t_fixed - 0.05 else 0.1, aim_t=t_fixed - 0.05))
    hy_ = ey + 440
    yv = base_e + 0.62 * tw_e - 6
    flow_w = lambda t: 40.0 if t_r0 - 0.05 < t < t_r1 + 0.05 else 0.0       # noqa: E731
    xin = xl_ - tw_e / 2 - 130
    add(FlowPipe([(xa_, yv), (xa_, hy_), (xin, hy_), (xin, base_e - 40), (xl_ - tw_e / 2 + 4, base_e - 40)], flow_w, t_lay,
                 DEBT, fill_t=t_r0 - 0.05, dur=0.35, glass=80, radius=50, round_ends=False, speed=500))
    add(FlowPipe([(xb_, yv), (xb_, hy_ - 1)], flow_w, t_lay, DEBT, fill_t=t_r0, dur=0.2, glass=80, round_ends=False,
                 speed=500))
    add(Plate(xl_, ey + 555, 620, 108, t_lay, t_fixed - 0.05, "ONE FIXED PAYMENT", size=80, style="enamel", align="center"))
    # right: the two rates on one scale (0-25 %)
    r0 = ex + 180
    ppx = 60.0
    add(Txt("RATES  ·  % A YEAR  ·  0–25%, ONE SCALE", r0, ey - 620, 84, t_lay, rgb=MUTE, align="left", track=0.05))
    yb1, yb2 = ey - 390, ey - 30
    add(TimePipe(r0, r0 + 25 * ppx, yb1, 80, t_lay, t_119 - 0.1, 0.5, rgb=VERM, tick=5 * ppx, frac=F.RATE_CMP[0] / 25))
    add(TimePipe(r0, r0 + 25 * ppx, yb2, 80, t_lay, t_2236 - 0.1, 0.6, rgb=DEBT, tick=5 * ppx, frac=F.RATE_CMP[1] / 25))
    x1_, x2_ = r0 + F.RATE_CMP[0] * ppx, r0 + F.RATE_CMP[1] * ppx
    add(Land(x1_, yb1 - 75, 130, F.RATE_CMP[0], t_119 - 0.02, fmt=lambda v: F.PL_S, rgb=VERM_DEEP, spin_from=t_lay))
    add(Land(x2_, yb2 - 75, 130, F.RATE_CMP[1], t_2236 - 0.02, fmt=lambda v: F.APR_S[2026], rgb=DEBT_INK, spin_from=t_lay))
    add(LitTxt("24-MONTH PERSONAL LOAN  ·  FED AVERAGE", r0, yb1 + 120, 84, t_lay, t_119 - 0.4, rgb=INK, align="left",
               track=0.05))
    add(LitTxt("CARD ACCOUNTS CHARGED INTEREST  ·  G.19", r0, yb2 + 120, 84, t_lay, t_2236 - 0.4, rgb=INK, align="left",
               track=0.05))
    add(Bracket(x1_, x2_, yb2 + 195, t_double - 0.35, tick=-45, width=12, rgb=VERM))
    add(Land((x1_ + x2_) / 2, yb2 + 320, 130, F.RATE_CMP[1] / F.RATE_CMP[0], t_double - 0.02, fmt=lambda v: F.DOUBLE_S,
             rgb=VERM_DEEP, spin_from=t_lay))
    add(LitTxt(F.CONS_TERMS_S, r0, ey + 440, 100, t_lay, t_ten - 0.05, rgb=INK, align="left", track=0.05))
    add(Land(r0, ey + 600, 180, F.CONS_PMT, t_494 - 0.02, fmt=lambda v: F.CONS_PMT_S + " A MONTH", align="left",
             rgb=VERM_DEEP, spin_from=t_lay))
    note(F.TERMS + "  ·  " + F.NO_RECO, ex - 1740, ey + 690, t_lay, align="left", max_w=3480)
    note("AVERAGES: " + F.SRC_G19 + "  ·  Q3 2026 (P)  ·  " + F.UNIT, ex - 1740, ey + 780, t_lay, align="left", max_w=3480)
    frame(L(68) + 0.45, ex + 10, ey, SW, SH, rot=0.1, strength=0.28, light=(ex - 900, ey - 100), radius=2600)
    frame(t_fixed + 0.2, ex + 13, ey + 3, SW, SH, zoom=Z * 1.006, rot=0.06, strength=0.28, light=(ex - 800, ey + 100), radius=2500)
    frame(L(69) + 0.5, ex + 16, ey + 5, SW, SH, zoom=Z * 1.012, rot=0.02, strength=0.28, light=(ex + 900, ey - 300), radius=2400)
    frame(t_double + 0.2, ex + 19, ey + 6, SW, SH, zoom=Z * 1.018, rot=-0.02, strength=0.28, light=(ex + 1000, ey - 100), radius=2500)
    frame(t_494 + 0.2, ex + 22, ey + 8, SW, SH, zoom=Z * 1.024, rot=-0.05, strength=0.28, light=(ex + 700, ey + 300), radius=2700)
    frame(E(71) - 0.15, ex + 25, ey + 10, SW, SH, zoom=Z * 1.03, rot=-0.08, strength=0.28, light=(ex + 400, ey + 200), radius=2900)

    # ================================================================ F  compare the APR; the catch; the FTC: lines 72-76
    fx, fy = ctx.st(5, 5)
    t_lay = L(72) - 0.6
    t_apr = W(72, "A-P-R")
    t_catch, t_zero0 = W(73, "catch"), W(73, "zero")
    t_run, t_owe = W(74, "Run"), W(74, "owe")
    t_warns, t_backed, t_home = W(75, "warns"), W(75, "backed"), W(75, "home")
    t_most, t_common = W(76, "most"), W(76, "common")
    add(EngravedPlate(fx - 1150, fy - 655, 1150, [("COMPARE THIS", 84), ("APR = RATE + FEES", 120)], t_lay, t_apr - 0.05))
    add(Txt(F.SRC_APR, fx - 1150, fy - 205, 84, t_lay, rgb=MUTE, track=0.05))
    ph = photo("P07", fx - 1150, fy + 195, 1000, 1023 / 557, t_lay, rot=-0.4)
    note("PHOTO: SHOPPING ON A PHONE", fx - 1650, fy + 195 + ph / 2 + 135, t_lay, align="left", max_w=1100)
    ppm_f, tw_f = 50.0, 200.0
    base_f = fy + 330
    xa_, xb_, xl_ = fx - 300, fx + 30, fx + 470

    def refill(k):
        b0 = F.BAL0[k]
        return lambda t: 0.0 if t <= t_run else b0 * min(1.0, (t - t_run) / 0.9) ** 0.8
    for (xx, k) in ((xa_, 0), (xb_, 1)):
        add(Tank(xx, base_f, tw_f, ppm_f, 10_000, refill(k), t_lay, seed=190 + k, tap=True,
                 drip=(lambda k_: (lambda t: (0.5 + 1.6 * F.TAP_SPEED[k_] / 0.24) if t > t_run + 0.3 else 0.0))(k),
                 open=0.1))
        add(Txt(F.SHORT[k], xx, fy + 560, 84, t_lay, rgb=MUTE, track=0.04))
        add(Check(xx, base_f - 260, 150, t_zero0 - 0.05 + 0.08 * k, rgb=VERM_DEEP, dur=0.25, t_out=t_run - 0.1))
    add(Tank(xl_, base_f, tw_f, ppm_f, 11_000, F.CONS, t_lay, seed=192, tap=True, drip=0.5 + 1.6 * F.PL_AVG / 0.24,
             open=0.9, aim_t=t_lay))
    add(Txt("THE LOAN", xl_, fy + 560, 84, t_lay, rgb=MUTE, track=0.04))
    add(Plate(fx - 140, fy - 560, 600, 112, t_lay, t_zero0 - 0.05, F.CARDS_ZERO_S, size=80, style="enamel", align="center"))
    add(Plate(fx + 470, fy - 560, 440, 112, t_lay, t_owe - 0.05, "YOU OWE BOTH", size=80, style="verm", align="center"))
    # right: the FTC's caution on a home-backed loan
    gx, gy, gr = fx + 1310, fy - 290, 320
    add(HomeGauge(gx, gy, gr, t_lay, lambda t: 0.22 if t < t_backed - 0.1 else 0.22 + 0.66 * min(1.0, (t - t_backed + 0.1) / 0.6),
                  swing_t=t_backed - 0.1))
    add(LitTxt("HOME-EQUITY LOAN", gx, fy + 175, 100, t_lay, t_backed - 0.05, rgb=INK, track=0.06))
    q1, q2 = split2(F.FTC_HOME_Q, 2)
    add(LitTxt("FTC: " + q1, gx, fy + 300, 96, t_lay, t_warns - 0.05, rgb=VERM_DEEP, track=0.04))
    add(LitTxt(q2, gx, fy + 405, 96, t_lay, t_warns - 0.05, rgb=VERM_DEEP, track=0.04))
    tag("THE MINIMUM TRAP  ·  CHAPTER VI", fx + 1740, fy + 520, t_common - 0.05, size=84, left=False)
    note(F.EXAMPLE + "  ·  " + F.UNIT, fx - 1740, fy + 690, t_lay, align="left", max_w=2250)
    note("THE CARDS FILLING AGAIN: AN ILLUSTRATION", fx - 1740, fy + 780, t_lay, align="left", max_w=1800)
    note(F.SRC_FTC, fx + 1740, fy + 780, t_lay, align="right", max_w=1450)
    add(Arrow((fx + 1820, ctx.seam_y(5) - 460), (fx + 2500, ctx.seam_y(5) - 460), t_most, dur=0.45, width=18, head=80,
              rgb=VERM))
    frame(L(72) + 0.45, fx + 10, fy, SW, SH, rot=0.1, strength=0.28, light=(fx - 1150, fy - 450), radius=2400)
    frame(L(73) + 0.3, fx + 13, fy + 3, SW, SH, zoom=Z * 1.006, rot=0.07, strength=0.28, light=(fx + 50, fy - 200), radius=2400)
    frame(t_run + 0.3, fx + 16, fy + 5, SW, SH, zoom=Z * 1.012, rot=0.04, strength=0.28, light=(fx - 400, fy + 100), radius=2600)
    frame(L(75) + 0.3, fx + 19, fy + 6, SW, SH, zoom=Z * 1.018, rot=0.0, strength=0.28, light=(fx + 1300, fy - 150), radius=2400)
    frame(t_home + 0.4, fx + 22, fy + 8, SW, SH, zoom=Z * 1.024, rot=-0.03, strength=0.28, light=(fx + 1200, fy + 100), radius=2500)
    frame(E(76) - 0.15, fx + 25, fy + 10, SW, SH, zoom=Z * 1.03, rot=-0.08, strength=0.28, light=(fx + 1100, fy + 300), radius=2800)
