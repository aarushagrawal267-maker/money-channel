"""Chapter IV · THE LOAN (lines 48-61; row 4, running LEFT; stations 4A..4F at x = 27,000 ... 0, y = 9,000).
Answers OPEN QUESTION B (1B's tag B: SMALLER PAYMENT, BIGGER WHAT?) in 4D, as line 57 lands "$4,673 more": the interest.

4A (48-49) THE AVERAGE LOAN: a long thermal loan slip (EXPERIAN · Q3 2026 · NEW VEHICLES · AVERAGES · RELEASED 3 DEC 2026) with
           three rows that land on their words: AMOUNT $43,898 ("forty-three"), RATE · APR 6.36% ("six"), TERM 69.3 MONTHS
           ("sixty-nine"); the loan formula ONCE, in marker on masking tape: PAYMENT = P × r ÷ (1 − (1 + r)^−n), P = the amount
           borrowed, r = APR ÷ 12, n = months; a generic car (no badge, no plate).
4B (50-51) LOAN TERMS · NEW VEHICLES: three dated 100% stacked tapes on a percent tape measure (never a line), Q3 2024 / 2025 /
           2026, in Experian's own term buckets (1–48, 49–60, 61–72, 73–84, 85+ months; the two longest in orange): Q3 2026 unrolls
           first and lands 35.5% on "thirty-five"; on "longer" a bracket marks 73+ MONTHS; Q3 2024 lands 29.0% on "twenty-nine";
           Q3 2025 (31.1%, no word) follows 0.45 s later; the Experian receipt.
4C (52)    PAYMENT SIZE · NEW LOANS: a 10 x 10 grid of floor-tape tiles (1 tile = 1% of payments): 80.92 tiles of white payment
           tape laid, 19.08 chalk tiles painted orange in a sweep on "one in five"; 19.1% on "five" (≈ 1 IN 5); EXPERIAN · Q3
           2026 · NEW-VEHICLE LOAN PAYMENTS OF $1,000+ on "thousand" (the Loan row of slide 39, never leases or Edmunds).
4D (53-58) THE GRID (ILLUSTRATION: the same 6.36% rate for every term, stamped while it shows): PER MONTH on the monthly tape
           measure (white payment tape, 2.0 px per dollar, 1 TAPE SEGMENT = $100 A MONTH) and TOTAL INTEREST · WHOLE LOAN on its
           own axis (a steel rule, violet tape). Each new row's payment tape copies the row above and SHRINKS to its figure while
           its interest tape GROWS on past the row above: 48 MO $1,038 ("one") / $5,936 ("five"); 60 MO $856 / $7,464 (no word,
           between 54 and 55); 72 MO $735 ("seven", 2nd) / $9,022 ("nine"); 84 MO $649 ("six") / $10,609 ("ten"). Line 56: a dashed
           line at $1,038 and −$389 A MONTH · COMPUTED on "three"; line 57: the 84-month interest beyond the 48-month length boxed
           on "four"; ANSWER B: a new small tag (B · BIGGER WHAT? · INTEREST: +$4,673 · 84 VS 48 MONTHS · ILLUSTRATION) lit with an
           orange tick; line 58: the 84-month payment boxed on "smaller", its interest on "bigger". No lender, no "shorter is better".
4E (59)    VALUE VS LOAN BALANCE (ILLUSTRATION, YEAR MARKS ONLY): five separate year rows on the price tape measure: VALUE (slate,
           KBB's Nov 2026 price × KBB's table) unrolls on "loses", OWED · 84-MONTH LOAN (white) on "long", OWED · 48-MONTH LOAN
           (thin) after; the thin cushion (value − owed, COMPUTED) boxed on "little" and written on "owed", each with its year on
           masking tape (YR 1 +$4,161 / YR 2 +$3,510 / YR 3 +$3,729 / YR 4 +$5,352 / YR 5 +$8,404). The chapter's revealing push-in: on "a little above" the camera pushes in on the cushions.
4F (60-61) SOLD OR TRADED EARLY?: a schematic with no figure (NOT TO SCALE · A POSSIBILITY, NOT AN AVERAGE): STILL OWED (white)
           longer than WHAT THE CAR FETCHES (slate); the car rolls away on "trade"; a DASHED orange SHORTFALL? block appears on
           "shortfall", rolls down onto a NEXT LOAN tape on "roll" and the next loan unrolls after it on "next" as a second car
           rolls in; NEXT: V · THE BUDGET · USED OR NEW and the arrow out LEFT; Veil at E(61) + 0.1.
Facts from ctx.F only (the STAGE-3 BLOCK); every figure lands at once on its word ("?" before), never rolls. Pictures move.
"""
import kit

from items import (ACC, ACC_DK, INK, MUTE, PAPER, PART_RGB, PAY_TAPE, Arrow, Bracket, CarTop, DashBlock, FormulaStrip, GlowBox,
                   MaskLabel, Receipt, Rule, SmallTag, SteelRule, Stencil, Tape, TapeMeasure, TickMark, TileGrid, Veil)

PRICE = (74, 98, 132)                 # slate: a car's price / value (as in chapters I and III)
INTEREST = PART_RGB["Finance charges"]
TERM_RGB = {"1-48": (200, 204, 210), "49-60": (150, 158, 168), "61-72": (100, 108, 120), "73-84": ACC, "85+": ACC_DK}


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    Z = 0.9105
    res = doc.res()

    def hold(t_a, t_b, x, y, z=Z, dz=0.006, light=None, strength=0.16, radius=None):
        """two keys (a slow drift in; even rows drift LEFT) that hold a station from t_a to t_b"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light, radius=radius)
        if t_b - t_a > 0.15:
            ctx.frame(t_b, x - 6, y + 3, zoom=z + dz, strength=strength, light=light, radius=radius)

    def txt(text, x, y, size, t_in, rgb=MUTE, font="condb", align="left", **k):
        return add(kit.Txt(text, x, y, size, t_in, rgb=rgb, font=font, align=align, track=k.pop("track", 0.03), **k))

    def land(x, y, size, text, t, q_from=None, rgb=INK, align="left", font="fig", **k):
        """a fact that lands at once on its word ("?" for each digit from q_from)"""
        return add(ctx.Land(x, y, size, 1.0, t, fmt=lambda v, s=text: s, align=align, rgb=rgb, font=font,
                            spin_from=q_from, spin_rgb=k.pop("spin_rgb", (128, 124, 118)), **k))

    def receipt(x, y, lines, t, w=700, size=70, lit=None, rot=0.0):
        rows = [(s, size, INK, (lit[i] if lit else None)) for i, s in enumerate(lines)]
        return add(Receipt(x, y, w, t, rows, rot=rot, pad=36, gap=1.28))

    def tw(s, size, font):
        return kit.text_width(res, s, size, font, 0.03)

    # ======================================================================== 4A · THE AVERAGE LOAN (lines 48-49)
    x, y = ctx.st(4, 0)
    ti = L(48) - 0.8
    t43, t636, t69 = W(48, "forty-three"), W(49, "six"), W(49, "sixty-nine")
    add(Stencil(F.S4A_HEAD, x - 1830, y - 690, 120, ti, sfx=False))
    # the loan slip: a long thermal receipt, its header typed, three rows below (label left, figure right, landing on its word)
    SX, SY, SW_ = x - 1760, y - 520, 1880
    add(Receipt(SX, SY, SW_, ti, [(s, 70, INK, None) for s in F.S4A_SLIP] + [("", 70, INK, None)] * 7, pad=36, gap=1.28))
    rows_y = (y - 60, y + 170, y + 400)
    for (lab, fig), ry, tl in zip(F.S4A_ROWS, rows_y, (t43, t636, t69)):
        txt(lab, SX + 70, ry, 72, ti, rgb=INK, font="mono", track=0.0)
        land(SX + SW_ - 80, ry, 160, fig, tl + 0.02, q_from=ti, align="right", rgb=ACC_DK if lab == "AMOUNT" else INK)
    for ry in (y + 55, y + 285):
        add(Rule((SX + 60, ry), (SX + SW_ - 60, ry), ti, dur=0.01, width=4, rgb=(150, 146, 140), dash=(16, 14)))
    # the formula ONCE (marker on masking tape; the exponent raised), what its letters stand for
    FX = x + 380
    txt(F.S4A_FORM_HEAD, FX - 40, y - 430, 70, ti, rgb=INK, font="condx")
    add(FormulaStrip(F.S4A_FORM, FX, y - 260, 110, ti))
    add(FormulaStrip([(s, k_, dy * 110) for (s, k_, dy) in F.S4A_FORM2], FX, y - 60, 110, ti, rot=-0.4))
    txt(F.S4A_FORM_KEY[0], FX - 40, y + 130, 66, ti)
    txt(F.S4A_FORM_KEY[1], FX - 40, y + 210, 66, ti)
    add(CarTop(820, ti, [(ti, x + 1120, y + 520, 0.0)], sfx=False))
    hold(L(48) + 0.45, E(48) + 0.05, x, y, light=(x - 800, y - 150))
    hold(L(49) + 0.05, E(49) + 0.15, x - 4, y + 2, light=(x - 100, y + 50))

    # ======================================================================== 4B · LOAN TERMS (lines 50-51)
    x, y = ctx.st(4, 1)
    ti = L(50) - 0.7
    X0, PP = x - 1250, 18.0                                  # percent of loans: 0-100% over 1,800 px
    t355, t_long, t29 = W(50, "thirty-five"), W(50, "longer"), W(51, "twenty-nine")
    add(Stencil(F.S4B_HEAD, x - 1830, y - 690, 120, ti, sfx=False))
    add(TapeMeasure(X0, y + 250, PP, 100, ti, ext=[(ti, 100.0)], major=20, minor=10, label=F.PCT_TICK, h=100, size=66, sfx=False))
    rows = {2024: y - 470, 2025: y - 240, 2026: y - 10}
    land_t = {2026: t355, 2024: t29, 2025: t29 + 0.45}                  # Q3 2025: no word; seen ~0.7 s before the move
    for yr in F.S4B_YEARS:
        ry, tl = rows[yr], land_t[yr]
        add(MaskLabel(F.S4B_ROW[yr], X0 - 60, ry + 25, 66, ti, align="right"))
        parts, v0 = [], 0.0
        for b in F.S4B_BUCKETS:
            v1 = v0 + F.S4B_SHARE[yr][b]
            parts.append(dict(v0=v0, v1=v1, rgb=TERM_RGB[b]))
            v0 = v1
        add(Tape(X0, ry, 140, PP, [dict(v0=0.0, v1=100.0, rgb=TERM_RGB["61-72"], style="ghost")], ti, unroll=[(ti, 100.0)], seg=None,
                 roll=False))                                   # each row = 100% (laid out dashed; the shares unroll over it)
        add(Tape(X0, ry, 140, PP, parts, ti, unroll=[(tl - 0.85, 0.0), (tl - 0.03, v0)], seg=None))
        land(X0 + 100 * PP + 50, ry + 50, 140, F.S4B_LONG_FIG[yr], tl + 0.02, q_from=ti, rgb=ACC_DK)
    # the figures' column: the share of loans of 73+ months (its header on "longer")
    txt(F.S4B_LONG_LABEL, X0 + 100 * PP + 50, rows[2024] - 125, 66, t_long, rgb=ACC_DK, font="condx")
    # the key (Experian's buckets) and the note
    txt(F.S4B_KEY_HEAD, X0, y + 470, 66, ti, rgb=INK)
    kx = X0 + tw(F.S4B_KEY_HEAD, 66, "condb") + 60
    for b in F.S4B_BUCKETS:
        add(Tape(kx, y + 447, 56, 100.0, [dict(v0=0.0, v1=1.0, rgb=TERM_RGB[b])], ti, unroll=[(ti, 1.0)], seg=None, roll=False))
        txt(F.S4B_BUCKET_LABEL[b], kx + 130, y + 470, 66, ti, rgb=INK)
        kx += 130 + tw(F.S4B_BUCKET_LABEL[b], 66, "condb") + 45
    txt(F.S4B_NOTE, X0, y + 580, 66, ti)
    receipt(x + 1020, y + 40, F.S4B_SRC_LINES, ti, w=850, size=68, rot=0.5)
    hold(L(50) + 0.35, E(50) + 0.05, x, y, light=(x - 200, y))
    hold(L(51) + 0.05, E(51) + 0.10, x - 4, y + 2, light=(x - 200, y - 400))

    # ======================================================================== 4C · PAYMENT SIZE (line 52): 19 of 100 squares
    x, y = ctx.st(4, 2)
    ti = L(52) - 0.6
    t_one, t_five, t_k = W(52, "one"), W(52, "five"), W(52, "thousand")
    add(Stencil(F.S4C_HEAD, x - 1830, y - 690, 120, ti, sfx=False))
    gx, gy = x - 1700, y - 560
    add(TileGrid(gx, gy, 100, 12, ti, [dict(n=F.S4C_SHARE, rgb=ACC, t=t_one - 0.05, dur=1.1),
                                        dict(n=100 - F.S4C_SHARE, rgb=(238, 236, 228), t=ti + 0.05, dur=0.01)]))
    land(x - 350, y - 230, 240, F.S4C_FIG, t_five + 0.02, q_from=ti, rgb=ACC_DK)
    txt(F.S4C_ONE_IN, x - 340, y - 40, 110, t_five + 0.25, rgb=INK, font="condx")
    txt(F.S4C_NOTE[0], x - 350, y + 190, 66, t_k - 0.05, rgb=INK)
    txt(F.S4C_NOTE[1], x - 350, y + 270, 66, ti)
    receipt(x + 960, y - 620, F.S4C_SRC_LINES, ti, w=860, size=70, rot=-0.5)
    hold(L(52) + 0.35, E(52) + 0.15, x, y, light=(x - 800, y - 100))

    # ======================================================================== 4D · THE GRID (lines 53-58): answer B
    x, y = ctx.st(4, 3)
    ti = L(53) - 0.7
    X0, PPU = x - 1400, 2.0                                  # the monthly tape measure (1A's scale)
    XI, PPI = x - 1400, 0.12                                 # total interest: its own axis, a steel rule ($0-$12,000)
    RP = {48: y - 560, 60: y - 455, 72: y - 350, 84: y - 245}
    RI = {48: y + 290, 60: y + 390, 72: y + 490, 84: y + 590}
    THP, THI = 80, 76
    t_rate, t_ill, t_vary = W(53, "rate"), W(53, "illustration"), W(53, "vary")
    t_p = {48: W(54, "one"), 60: E(54) + 0.08, 72: W(55, "seven", nth=1), 84: W(56, "six")}
    t_i = {48: W(54, "five"), 60: E(54) + 0.08, 72: W(55, "nine"), 84: W(57, "ten")}
    t_389, t_4673 = W(56, "three"), W(57, "four")
    t_sm, t_big = W(58, "smaller"), W(58, "bigger")
    add(Stencil(F.S4D_HEAD, x - 1830, y - 690, 120, ti, sfx=False))
    add(MaskLabel(F.UNIT, x - 1150, y - 700, 66, ti, rot=-0.5))
    receipt(x + 1130, y - 680, F.S4D_SRC_LINES, ti, w=700, size=70, rot=0.5)
    tmp = add(TapeMeasure(X0, y + 20, PPU, F.A_AXIS_MAX, ti, ext=[(ti, float(F.A_AXIS_MAX))], major=200, minor=100, label=F.A_TICK,
                          h=100, size=66, sfx=False))
    add(Stencil(F.S4D_INT_HEAD, XI, y + 190, 96, ti, sfx=False))
    rul = add(SteelRule(XI, y + 690, PPI, F.S4D_INT_AXIS_MAX, ti, major=2000, minor=1000, label=F.K_TICK, h=90, size=64,
                        tail=190, sfx=False))
    prev = None
    for n in F.S4D_TERMS:
        p, i_ = F.S4D_PAY[n], F.S4D_INT[n]
        tp, tq = t_p[n], t_i[n]
        add(MaskLabel(F.S4D_TERM_LABEL[n], X0 - 60, RP[n] + 22, 64, ti, align="right"))
        add(MaskLabel(F.S4D_TERM_LABEL[n], XI - 60, RI[n] + 22, 64, ti, align="right"))
        if prev is None:                                      # 48 months: unrolled from $0
            kp = [(tp - 0.9, 0.0), (tp - 0.03, p)]
            ki = [(tq - 0.9, 0.0), (tq - 0.03, i_)]
        else:                                                 # the row above's length first, then it SHRINKS / GROWS to its own
            pp_, pi_ = F.S4D_PAY[prev], F.S4D_INT[prev]
            s0 = tp - (1.6 if n == 60 else 1.2)
            kp = [(s0, 0.0), (s0 + 0.5, pp_), (s0 + 0.65, pp_), (tp - 0.03, p)]
            s1 = tq - (1.6 if n == 60 else 1.45)
            ki = [(s1, 0.0), (s1 + 0.6, pi_), (s1 + 0.75, pi_), (tq - 0.03, i_)]
        add(Tape(X0, RP[n], THP, PPU, [dict(v0=0.0, v1=max(p, F.S4D_PAY[prev] if prev else p), rgb=PAY_TAPE)], ti, unroll=kp))
        add(Tape(XI, RI[n], THI, PPI, [dict(v0=0.0, v1=i_, rgb=INTEREST)], ti, unroll=ki, seg=1000.0))
        land(tmp.x_at(F.S4D_PAY[48]) + 44, RP[n] + 34, 96, F.S4D_PAY_FIG[n], tp + 0.02, q_from=ti)
        land(rul.x_at(i_) + 40, RI[n] + 32, 90, F.S4D_INT_FIG[n], tq + 0.02, q_from=ti)
        prev = n
    # line 56: $389 less a month (a dashed line where the 48-month payment ends, down to the 84-month row)
    x48 = tmp.x_at(F.S4D_PAY[48])
    x84 = tmp.x_at(F.S4D_PAY[84])
    add(Rule((x48, RP[48] + THP / 2 + 6), (x48, RP[84] + THP / 2 + 30), t_389 - 0.35, dur=0.35, width=9, rgb=ACC, dash=(26, 18)))
    add(Bracket(x84, x48, RP[84] + THP / 2 + 30, t_389 - 0.15, tick=-24, width=10, rgb=ACC))
    txt(F.S4D_DROP_TXT, x84 + 20, RP[84] + 152, 76, t_389 + 0.02, rgb=ACC_DK, font="condx")
    # line 57: $4,673 more interest (a dashed line where the 48-month interest ends; the 84-month excess boxed)
    xi48, xi84 = rul.x_at(F.S4D_INT[48]), rul.x_at(F.S4D_INT[84])
    add(Rule((xi48, RI[48] + THI / 2 + 6), (xi48, RI[84] + THI / 2), t_4673 - 0.35, dur=0.35, width=9, rgb=ACC, dash=(26, 18)))
    add(GlowBox(xi48, RI[84] - THI / 2, xi84, RI[84] + THI / 2, t_4673 - 0.05, t_out=t_big - 0.05))
    # line 58: the smaller payment, the bigger total
    add(GlowBox(X0, RP[84] - THP / 2, tmp.x_at(F.S4D_PAY[84]), RP[84] + THP / 2, t_sm - 0.05, sfx=True))
    add(GlowBox(XI, RI[84] - THI / 2, xi84, RI[84] + THI / 2, t_big - 0.05))
    # the illustration stamp (line 53) and answer B (a new small tag + an orange tick, line 57)
    BX = x + 300
    add(Stencil(F.S4D_ILL, BX, y + 200, 110, t_ill - 0.05, rgb=ACC))
    txt(F.S4D_SAME, BX, y + 290, 66, t_rate - 0.05, rgb=INK)
    txt(F.S4D_DIFFER, BX, y + 365, 66, t_vary - 0.05, rgb=INK)
    txt(F.S4D_NOFEES, x + 230, y - 700, 64, ti)
    t_b = t_4673 + 0.15
    tag_y = y + 405
    add(SmallTag(x + 260, tag_y, 1560, 335, ti, [(F.S4D_B[0], 66, "condb", MUTE, None), (F.S4D_B[1], 96, "condx", ACC_DK, t_b),
                                                (F.S4D_B[2], 64, "condb", INK, t_b)], letter="B", rot=-0.5))
    add(TickMark(x + 260 + 360 + tw(F.S4D_B[1], 96, "condx") + 110, tag_y + 38 + 66 * 1.22 + 96 * 1.22 - 6, 110, t_b + 0.35))
    hold(L(53) + 0.40, E(53) + 0.05, x, y, light=(x + 700, y + 300))
    hold(L(54) + 0.05, E(54) + 0.10, x - 4, y + 2, light=(x - 400, y - 100))
    hold(L(55) + 0.05, E(55) + 0.05, x - 6, y + 3, light=(x - 500, y))
    hold(L(56) + 0.05, E(56) + 0.05, x - 8, y + 4, light=(x + 100, y - 250))
    hold(L(57) + 0.05, E(57) + 0.05, x - 10, y + 5, light=(x + 200, y + 450))
    hold(L(58) + 0.05, E(58) + 0.15, x - 12, y + 6, light=(x, y + 150))

    # ======================================================================== 4E · VALUE VS LOAN BALANCE (line 59): the push-in
    x, y = ctx.st(4, 4)
    ti = L(59) - 0.7
    X0, PP = x - 1400, 0.027                                 # a dollar tape measure for the car's value and the balance: $0-$50,000
    t_loses, t_long, t_little, t_owed = W(59, "loses"), W(59, "long"), W(59, "little"), W(59, "owed")
    add(Stencil(F.S4E_HEAD, x - 1830, y - 690, 120, ti, sfx=False))
    # the tape measure lies low enough that its tip stays under the caption mask when the camera pushes in (review fix)
    tmv = add(TapeMeasure(X0, y + 620, PP, F.S4E_AXIS_MAX, ti, ext=[(ti, float(F.S4E_AXIS_MAX))], major=10_000, minor=5_000,
                          label=F.PRICE_TICK, h=100, size=66, sfx=False))
    for i, yr in enumerate(F.S4E_YEARS):
        r = y - 490 + i * 190
        v, o84, o48 = F.S4E_VALUE[yr], F.S4E_OWED84[yr], F.S4E_OWED48[yr]
        add(MaskLabel(F.S4E_ROW[yr], X0 - 60, r + 10, 66, ti, align="right"))
        tv = t_loses - 0.25 + 0.13 * i
        add(Tape(X0, r - 50, 56, PP, [dict(v0=0.0, v1=v, rgb=PRICE)], ti, unroll=[(tv, 0.0), (tv + 0.55, v)], seg=None))
        to = t_long - 0.15 + 0.13 * i
        add(Tape(X0, r + 14, 56, PP, [dict(v0=0.0, v1=o84, rgb=PAY_TAPE)], ti, unroll=[(to, 0.0), (to + 0.55, o84)], seg=None))
        if o48 > 0:
            t8 = t_long + 0.35 + 0.13 * i
            add(Tape(X0, r + 70, 28, PP, [dict(v0=0.0, v1=o48, rgb=PAY_TAPE)], ti, unroll=[(t8, 0.0), (t8 + 0.5, o48)], seg=None,
                     roll=False))
        add(GlowBox(tmv.x_at(o84), r - 78, tmv.x_at(v), r - 22, t_little - 0.1 + 0.08 * i, width=10, sfx=(i == 0)))
        # each cushion carries its year (marker on tape), so the rows read as units inside the pushed frame (the YEAR labels
        # on the left are wholly out of it): "YR 1" then "+$4,161" ("+$?,???" until "owed")
        yl = f"YR {yr}"
        add(MaskLabel(yl, tmv.x_at(v) + 74, r - 28, 64, ti, rot=-0.4))
        land(tmv.x_at(v) + 74 + tw(yl, 64, "hand") + 82, r - 28, 72, F.S4E_CUSHION_FIG[yr], t_owed + 0.02 + 0.06 * i, q_from=ti,
             rgb=ACC_DK, font="condx")
    # the key, the illustration labels and the sources (right; inside the pushed frame too)
    KX = x + 420
    for j, (name, rgb, h_) in enumerate(zip(F.S4E_KEY, (PRICE, PAY_TAPE, PAY_TAPE), (56, 56, 28))):
        ky = y - 520 + j * 78
        add(Tape(KX, ky - 22, h_, 90.0, [dict(v0=0.0, v1=1.0, rgb=rgb)], ti, unroll=[(ti, 1.0)], seg=None, roll=False))
        txt(name, KX + 120, ky, 64, ti, rgb=INK)
    txt(F.S4E_NOTE[0], KX, y - 280, 70, ti, rgb=ACC_DK, font="condx")
    for j, s_ in enumerate(F.S4E_NOTE[1:]):
        txt(s_, KX, y - 210 + j * 68, 64, ti)
    txt(F.S4E_CUSHION_KEY, KX, y + 70, 64, ti, rgb=ACC_DK)
    receipt(KX, y + 110, F.S4E_SRC_LINES, ti, w=920, size=68, rot=0.4)
    # camera: the whole station, then on "a little above" a push-in on the thin cushions (the chapter's revealing move)
    t_push = t_little - 0.45
    hold(L(59) + 0.35, t_push, x, y, light=(x - 700, y - 100))
    ctx.frame(t_push + 0.55, x + 200, y - 60, zoom=1.45, strength=0.14, light=(x - 250, y - 150))
    ctx.frame(E(59) + 0.02, x + 196, y - 58, zoom=1.455, strength=0.14, light=(x - 250, y - 150))

    # ======================================================================== 4F · SOLD OR TRADED EARLY? (lines 60-61)
    x, y = ctx.st(4, 5)
    ti = L(60) - 0.7
    X0 = x - 1400
    t_trade, t_short, t_roll, t_next = W(60, "trade"), W(60, "shortfall"), W(60, "roll"), W(60, "next")
    add(Stencil(F.S4F_HEAD, x - 1830, y - 690, 120, ti, sfx=False))
    YO, YV, YN, TH = y - 330, y - 60, y + 250, 110
    LO, LV = 2200.0, 1500.0                                  # schematic lengths (NOT TO SCALE: no figure)
    add(MaskLabel(F.S4F_OWED, X0, YO - 100, 70, ti))
    add(Tape(X0, YO, TH, 1.0, [dict(v0=0.0, v1=LO, rgb=PAY_TAPE)], ti, unroll=[(ti, LO)], seg=None, roll=False))
    add(MaskLabel(F.S4F_VALUE, X0, YV - 100, 70, ti))
    add(Tape(X0, YV, TH, 1.0, [dict(v0=0.0, v1=LV, rgb=PRICE)], ti, unroll=[(ti, LV)], seg=None, roll=False))
    add(Rule((X0 + LV, YV + TH / 2 + 4), (X0 + LV, YO - TH / 2), t_short - 0.3, dur=0.3, width=8, rgb=ACC, dash=(22, 16)))
    add(DashBlock(LO - LV, TH, t_short - 0.1, [(t_short - 0.1, X0 + LV, YO - TH / 2), (t_roll - 0.05, X0 + LV, YO - TH / 2),
                                              (t_roll + 0.75, X0, YN - TH / 2)], label=F.S4F_SHORT, size=70))
    add(MaskLabel(F.S4F_NEXTLOAN, X0, YN - 100, 70, t_next - 0.15))
    add(Tape(X0 + LO - LV, YN, TH, 1.0, [dict(v0=0.0, v1=1500.0, rgb=PAY_TAPE)], ti,
             unroll=[(t_next - 0.05, 0.0), (t_next + 0.8, 1500.0)], seg=None))
    txt(F.S4F_NOTE[0], X0, y + 480, 66, ti, rgb=INK)
    txt(F.S4F_NOTE[1], X0, y + 560, 66, ti)
    add(CarTop(760, ti, [(ti, x + 1290, YO, 0.0), (t_trade - 0.05, x + 1290, YO, 0.0), (t_trade + 1.1, x + 3300, YO, 0.0)]))
    add(CarTop(760, t_next - 0.6, [(t_next - 0.6, x + 3300, YN, 180.0), (t_next + 0.7, x + 1290, YN, 180.0)], rgb=(120, 112, 98)))
    add(MaskLabel(F.S4F_NEXT, x - 1240, y + 700, 76, E(61) - 1.0))
    add(Arrow((x - 1320, y + 668), (x - 1820, y + 668), E(61) - 0.9, dur=0.5, width=16, head=64, rgb=ACC))
    hold(L(60) + 0.27, E(60) + 0.05, x, y, light=(x - 200, y - 150))
    hold(L(61) + 0.05, E(61) - 0.15, x - 4, y + 2, light=(x - 300, y + 300))
    add(Veil(ctx.board, x - 2000, y - 900, x + 2000, y + 800, E(61) + 0.1, strength=0.30))
