"""Chapter I · THE PRICE OF ENTRY, with the hook (lines 1-23; row 1, running RIGHT; stations 1A..1F at x = 0 ... 27,000, y = 0).

1A (1-8)   THE HOOK (frame 0, moving): PER MONTH; a steel tape measure (the ONE linear axis, $0-$1,100) is being pulled out
           as the camera pushes in; two rolls of floor tape are already unrolling side by side: the white one lands at $773 on
           "seven" (MONTHLY LOAN PAYMENT; the Experian receipt Q3 2026 · RELEASED 3 DEC 2026); the orange one keeps rolling,
           passes the white one during line 3 and lands at $1,072 on "thousand" (ALL-IN COST · NEW CAR; the AAA receipt); line 5: NEW CAR · 5 YEARS · 75,000 MILES on "seventy"; line 6: TWO DIFFERENT MEASURES · NOT A
           SUM (stencil); line 7: a dashed orange line at $773 down to the cost tape, a bracket over the extra stretch, ≈ 1.39 ×
           ($1,072 ÷ $773 · COMPUTED) on "forty"; line 8: the last third of the orange tape is peeled away, leaving a DASHED
           empty block: ≈ 1/3 · NO BILL (34% OF THE COST · WHAT IS IT?) on "third". 1 TAPE SEGMENT = $100 A MONTH from frame 0.
1B (9-12)  THREE QUESTIONS: three manila work-order tags, pale until lit: A THE COST WITH NO BILL? (as the camera lands),
           B SMALLER PAYMENT, BIGGER WHAT? ("bigger"), C USED: REALLY CHEAPER? ("cheaper"); line 11: US DATA ONLY · EVERY FIGURE
           DATED · EVERY SOURCE SHOWN; line 12: NEXT: I · THE PRICE OF ENTRY and an arrow.
1C (13-16) THE PRICE OF ENTRY: a second tape measure ($0-$60K, the price of a car: its own axis, no segments); three slate price
           tapes, three dated points only (never a line): NOV 2026 $51,091 on "fifty" (the bottom row first), DEC 2019 $38,948
           on "thirty", DEC 2021 $47,077 on "forty" (THEN A RECORD); the KBB receipt (AS FIRST PUBLISHED, each date); line 16:
           a bracket from the 2019 end to the 2026 end, +31% IN DOLLARS · COMPUTED.
1D (17-19) IN NOV 2026 DOLLARS: the same three tapes on the same scale (solid = dollars of the day); line 17: ALL PRICES +31% ·
           CPI-U; line 18: the 2019 tape is extended with striped tape (inflation added) to $50,932 on "fifty"; line 19: a
           dashed line at $51,091 through all three rows, ABOUT LEVEL · +0.3% on "level"; the 2021 tape extended to $56,742 and
           ≈ 10% BELOW THE 2021 PEAK on "peak". The CPI-U receipt; COMPUTED · CPI-U, NOV 2026 DOLLARS.
1E (20-21) THE MONTHLY PAYMENT: the monthly tape measure again ($0-$1,100, same scale as 1A); two white tapes: Q3 2019 $553 on
           "five", Q3 2026 $773 on "six"; +40% · COMPUTED · NOMINAL on "forty"; the Experian receipt.
1F (22-23) A USED CAR: the price tape measure; the NEW price as a dashed empty outline ($51,091 · KBB, NOV 2026), the used asking
           price unrolled to $26,955 on "seven" (AVERAGE ASKING PRICE · USED; the Cox receipt; A LISTING IS AN ASKING PRICE, NOT
           A SALE PRICE); line 23: a generic car (no badge) rolls onto the floor ("driveway"); NEXT: II · THE WHOLE BILL and
           the arrow out RIGHT; the station sinks back (Veil 0.30) at E(23) + 0.1.
Facts from ctx.F only; every figure lands at once on its word ("?" before), never rolls. The tapes (pictures) unroll.
"""
import kit

from items import (ACC, ACC_DK, INK, MUTE, PAY_TAPE, Arrow, Bracket, CarTop, MaskLabel, Receipt, Rule, Stencil, Tape, TapeMeasure,
                   Veil, WorkTag)

PRICE = (74, 98, 132)                 # the slate price tape (the price of a car: a lump, not a monthly figure)


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    Z = 0.9105                                               # the station zoom (a 3660 x 1580 box in the safe area)

    def hold(t_a, t_b, x, y, z=Z, dz=0.006, light=None, strength=0.16, radius=None):
        """two keys (a slow drift in) that hold a station from t_a to t_b"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light, radius=radius)
        if t_b - t_a > 0.15:
            ctx.frame(t_b, x + 6, y + 3, zoom=z + dz, strength=strength, light=light, radius=radius)

    def txt(text, x, y, size, t_in, rgb=MUTE, font="condb", align="left", **k):
        return add(kit.Txt(text, x, y, size, t_in, rgb=rgb, font=font, align=align, track=k.pop("track", 0.03), **k))

    def land(x, y, size, text, t, q_from=None, rgb=INK, align="left", font="fig", **k):
        """a fact that lands at once on its word ("?" for each digit from q_from)"""
        return add(ctx.Land(x, y, size, 1.0, t, fmt=lambda v, s=text: s, align=align, rgb=rgb, font=font,
                            spin_from=q_from, spin_rgb=k.pop("spin_rgb", (128, 124, 118)), **k))

    def receipt(x, y, lines, t, w=700, size=70, lit=None, rot=0.0):
        """a thermal receipt: the first line bold (the source), the rest its period and date"""
        rows = [(s, size, INK, (lit[i] if lit else None)) for i, s in enumerate(lines)]
        return add(Receipt(x, y, w, t, rows, rot=rot, pad=36, gap=1.28))

    # ======================================================================== 1A · THE HOOK (lines 1-8), frame 0
    x, y = ctx.st(1, 0)
    T0 = -1.0
    X0, PPU = x - 1400, 2.0                                  # the $0 point and world px per dollar a month (ONE linear axis)
    YP, YC, YB = y - 380, y - 40, y + 290                    # payment tape, cost tape, the tape measure's blade
    TH = 160                                                 # tape width
    t1 = W(1, "seven")
    t2 = L(2)
    t3 = L(3)
    t4 = W(4, "thousand")
    t5 = W(5, "seventy")
    t6 = W(6, "different")
    t7 = W(7, "forty")
    t8 = W(8, "third")
    add(Stencil(F.A_HEAD, x - 1800, y - 690, 120, T0, sfx=False))
    add(MaskLabel(F.UNIT, x - 1150, y - 700, 70, T0, rot=-0.6))
    # the tape measure is being pulled out from before frame 0 (its case slides right with the blade)
    tm = add(TapeMeasure(X0, YB, PPU, F.A_AXIS_MAX, T0, ext=[(T0, 260.0), (1.4, float(F.A_AXIS_MAX))], major=200, minor=100,
                         label=F.A_TICK, h=110, size=66))
    # the payment: a roll of white floor tape unrolls to $773 on "seven" (it is already moving at frame 0)
    add(MaskLabel(F.A_PAY_LABEL, X0, YP - 125, 70, T0))
    add(Tape(X0, YP, TH, PPU, [dict(v0=0.0, v1=float(F.A_PAY), rgb=PAY_TAPE)], T0,
             unroll=[(-0.8, 0.0), (t1 - 0.05, float(F.A_PAY))]))
    land(tm.x_at(F.A_PAY) + 64, YP + 60, 160, F.A_PAY_FIG, t1 + 0.02, q_from=T0)
    receipt(x + 1240, y - 560, F.A_PAY_SRC_LINES, T0, w=590, rot=0.8)
    # the full cost: an orange roll unrolls to $1,072 on "thousand" (line 4); its last third will be peeled away (line 8)
    add(MaskLabel(F.A_COST_LABEL, X0, YC - 125, 70, T0))
    dep0 = F.DEP_FROM
    add(Tape(X0, YC, TH, PPU, [dict(v0=0.0, v1=dep0, rgb=ACC), dict(v0=dep0, v1=float(F.A_COST), rgb=ACC, t_lift=t8)], T0,
             unroll=[(-0.6, 0.0), (t4 - 0.02, float(F.A_COST))]))
    land(tm.x_at(F.A_COST) + 64, YC + 60, 160, F.A_COST_FIG, t4 + 0.02, q_from=T0, rgb=ACC_DK)
    receipt(x + 1240, y - 40, F.A_COST_SRC_LINES, t4 + 0.3, w=590, rot=-0.7)
    # line 5: the assumptions (laid out as a blank masking-tape strip; the words land on "seventy")
    add(MaskLabel(F.A_ASSUME, X0 + 10, y + 140, 66, t5 - 0.15, lit_t=t5))
    # line 6: not a sum
    add(Stencil(F.A_NOTSUM, x - 1790, y + 680, 86, t6 - 0.1, rgb=ACC))
    # line 7: the extra stretch (a dashed orange line at $773 down to the cost tape; a bracket over $773 .. $1,072)
    xp, xc = tm.x_at(F.A_PAY), tm.x_at(F.A_COST)
    add(Rule((xp, YP + TH / 2 + 8), (xp, YC + TH / 2), t7 - 0.35, dur=0.35, width=9, rgb=ACC, dash=(26, 18)))
    add(Bracket(xp, xc, YC - TH / 2 - 60, t7 - 0.15, tick=34, width=11, rgb=ACC))
    land(x + 100, y + 690, 120, F.A_RATIO, t7 + 0.05, q_from=None, rgb=ACC_DK)
    txt(F.A_RATIO_SUB, x + 560, y + 690, 66, t7 + 0.25)
    # line 8: the last third has no bill: peeled away, a dashed empty block, labelled
    xd = tm.x_at(dep0)
    add(MaskLabel(F.A_THIRD, xd + 40, y + 140, 70, t8 - 0.15, lit_t=t8, rgb=ACC_DK, rot=0.5))
    txt(F.A_THIRD_SUB, xd + 40, y + 500, 66, t8 + 0.25, rgb=INK)
    # the camera: frame 0 close on the tapes, pushing in; out to the cost row; the whole station from line 5
    ctx.cam(0.0, x, y - 250, 0.925, 0.0, radius=3400, strength=0.12, at=0.42, ax=0.5)
    ctx.cam(t1 + 0.35, x, y - 245, 0.938, 0.0, radius=3400, strength=0.12, at=0.42, ax=0.5)
    ctx.cam(t4 + 0.5, x, y - 235, 0.945, 0.0, radius=3600, strength=0.12, at=0.42, ax=0.5)
    hold(L(5) + 0.35, t7 - 0.5, x, y, light=(x, y - 100))
    hold(t7 - 0.2, t8 - 0.4, x + 8, y + 4, z=Z + 0.008, light=(x + 300, y + 200))
    hold(t8 - 0.1, E(8) + 0.15, x + 14, y + 6, z=Z + 0.010, light=(x + 300, y - 50))

    # ======================================================================== 1B · THREE QUESTIONS (lines 9-12)
    x, y = ctx.st(1, 1)
    tA = L(9) - 0.25
    tB = W(9, "bigger")
    tC = W(10, "cheaper")
    add(Stencil(F.B_HEAD, x - 1830, y - 690, 120, L(9) - 0.8, sfx=False))
    lit = (tA, tB, tC)
    for i, (letter, l1, l2, ans) in enumerate(F.LOOPS):
        tx = x - 1760 + i * 1230
        add(WorkTag(tx, y - 560, 1130, 860, L(9) - 0.8, letter, [(l1, 104, "condx", INK), (l2, 104, "condx", INK), (ans, 74, "hand", MUTE)],
                    lit[i], rot=(-1.2, 0.6, -0.4)[i]))
        ctx.loops.append((tx, y - 560, letter))
    add(Stencil(F.B_US, x - 1830, y + 500, 84, L(11) + 0.05))
    add(MaskLabel(F.B_NEXT, x + 20, y + 640, 76, W(12, "price") - 0.2))
    add(Arrow((x + 1400, y + 612), (x + 1820, y + 612), W(12, "price"), dur=0.5, width=16, head=64, rgb=ACC))
    hold(L(9) + 0.35, W(10, "cheaper") + 0.2, x, y, light=(x - 600, y - 150))
    hold(W(10, "cheaper") + 0.5, E(12) + 0.15, x + 8, y + 4, z=Z + 0.004, light=(x + 200, y + 250))

    # ======================================================================== 1C · THE PRICE OF ENTRY (lines 13-16)
    # the price stations (1C, 1D, 1F) share one layout: three rows of slate tape, the price tape measure UNDER them (its case
    # lower left), the receipt top right, a footnote along the bottom
    x, y = ctx.st(1, 2)
    XP, PP = x - 1400, 2000.0 / F.C_AXIS_MAX                 # the price tape measure: $0 .. $60,000 over 2,000 px
    PH = 140                                                 # price tape width
    t26 = W(13, "fifty")
    t19 = W(14, "thirty")
    t21 = W(15, "forty")
    t16 = W(16, "thirty")
    rows_y = (y - 470, y - 220, y + 30)
    YTM = y + 300                                            # the price tape measure's blade
    ti = L(13) - 0.7
    add(Stencil(F.C_HEAD, x - 1830, y - 690, 120, ti, sfx=False))
    tmp = add(TapeMeasure(XP, YTM, PP, F.C_AXIS_MAX, ti, ext=[(ti, float(F.C_AXIS_MAX))], major=10_000, minor=5_000,
                          label=F.PRICE_TICK, h=100, size=66, sfx=False))
    lands = (t19, t21, t26)
    for (lab, val, _src), ry, tl in zip(F.C_ROWS, rows_y, lands):
        add(MaskLabel(lab, XP - 70, ry + 25, 66, ti, align="right"))
        add(Tape(XP, ry, PH, PP, [dict(v0=0.0, v1=float(val), rgb=PRICE)], ti, unroll=[(tl - 0.9, 0.0), (tl - 0.03, float(val))],
                 seg=None))
        land(tmp.x_at(val) + 60, ry + 52, 150, F.usd(val), tl + 0.02, q_from=ti, rgb=(ACC_DK if lab == "NOV 2026" else INK))
    txt("THEN A RECORD", tmp.x_at(F.C_ROWS[1][1]) + 580, rows_y[1] + 44, 66, t21 + 0.3)
    receipt(x + 870, y + 180, F.C_SRC_LINES, ti + 0.2, w=960, size=70, rot=0.6)
    txt(F.C_SUB, x - 1830, y + 730, 66, ti)
    # line 16: up 31% in dollars (a dashed line where 2019 ended; a bracket under the blade to where 2026 ends)
    x19, x26 = tmp.x_at(F.C_ROWS[0][1]), tmp.x_at(F.C_ROWS[2][1])
    add(Rule((x19, rows_y[0] + PH / 2 + 6), (x19, YTM + 160), t16 - 0.4, dur=0.35, width=8, rgb=ACC, dash=(24, 18)))
    add(Rule((x26, rows_y[2] + PH / 2 + 6), (x26, YTM + 160), t16 - 0.4, dur=0.35, width=8, rgb=ACC, dash=(24, 18)))
    add(Bracket(x19, x26, YTM + 180, t16 - 0.2, tick=-30, width=11, rgb=ACC))
    land(XP, YTM + 330, 96, F.C_UP, t16 + 0.02, rgb=ACC_DK, font="condx")
    hold(L(13) + 0.35, E(16) + 0.15, x, y, light=(x - 200, y - 100))

    # ======================================================================== 1D · IN NOV 2026 DOLLARS (lines 17-19)
    x, y = ctx.st(1, 3)
    XP2 = x - 1400
    rows2 = (y - 470, y - 220, y + 30)
    tcpi = W(17, "thirty")
    t18 = W(18, "fifty")
    tlev = W(19, "level")
    tpk = W(19, "peak")
    ti = L(17) - 0.7
    add(Stencil(F.D_HEAD, x - 1830, y - 690, 120, ti, sfx=False))
    add(MaskLabel(F.D_CPI, XP2, y + 460, 64, tcpi - 0.15, lit_t=tcpi, rgb=ACC_DK, rot=-0.4))
    tmd = add(TapeMeasure(XP2, YTM, PP, F.C_AXIS_MAX, ti, ext=[(ti, float(F.C_AXIS_MAX))], major=10_000, minor=5_000,
                          label=F.PRICE_TICK, h=100, size=66, sfx=False))
    ext_t = (t18 - 0.9, tpk - 1.0, None)
    fig_t = (t18 + 0.02, tpk + 0.02, None)
    for (lab, nom, real), ry, te, tf in zip(F.D_ROWS, rows2, ext_t, fig_t):
        add(MaskLabel(lab, XP2 - 70, ry + 25, 66, ti, align="right"))
        parts = [dict(v0=0.0, v1=float(nom), rgb=PRICE)]
        un = [(ti - 0.1, float(nom))]
        if te is not None:
            parts.append(dict(v0=float(nom), v1=float(real), rgb=ACC, style="hatch"))
            un = [(ti - 0.1, float(nom)), (te, float(nom)), (te + 0.85, float(real))]
        add(Tape(XP2, ry, PH, PP, parts, ti - 0.1, unroll=un, seg=None, roll=te is not None))
        if tf is not None:
            land(tmd.x_at(real) + 60, ry + 52, 150, F.usd(real), tf, q_from=ti, rgb=INK)
        else:
            land(tmd.x_at(real) + 60, ry + 52, 150, F.usd(real), ti, q_from=None, rgb=ACC_DK)
    xl = tmd.x_at(F.ATP_LATEST)
    add(Rule((xl, rows2[0] - PH / 2 - 30), (xl, rows2[2] + PH / 2 + 30), tlev - 0.3, dur=0.4, width=9, rgb=ACC, dash=(26, 18)))
    txt(F.D_LEVEL, xl + 480, rows2[2] + 44, 66, tlev + 0.05, rgb=ACC_DK)
    land(XP2, y + 570, 80, F.D_BELOW, tpk + 0.1, rgb=ACC_DK, font="condx")
    receipt(x + 870, y + 290, F.D_SRC_LINES, ti + 0.2, w=960, size=70, rot=-0.6)
    txt(F.D_KEY, XP2, y + 655, 66, ti + 0.3)
    txt(F.D_SRC, XP2, y + 735, 66, ti + 0.3)
    hold(L(17) + 0.35, E(19) + 0.15, x, y, light=(x - 200, y - 100))

    # ======================================================================== 1E · THE MONTHLY PAYMENT (lines 20-21)
    x, y = ctx.st(1, 4)
    X0e = x - 1400
    t53 = W(21, "five")
    t73 = W(21, "six")
    t40 = W(21, "forty")
    ti = L(20) - 0.7
    add(Stencil(F.E_HEAD, x - 1830, y - 690, 120, ti, sfx=False))
    add(MaskLabel(F.UNIT, x - 560, y - 700, 66, ti, rot=0.5))
    tme = add(TapeMeasure(X0e, y + 170, PPU, F.A_AXIS_MAX, ti, ext=[(ti, float(F.A_AXIS_MAX))], major=200, minor=100,
                          label=F.A_TICK, h=110, size=66, sfx=False))
    erows = (y - 430, y - 130)
    for (lab, val), ry, tl in zip(F.E_ROWS, erows, (t53, t73)):
        add(MaskLabel(lab, X0e, ry - 110, 70, ti))
        add(Tape(X0e, ry, TH, PPU, [dict(v0=0.0, v1=float(val), rgb=PAY_TAPE)], ti, unroll=[(tl - 0.9, 0.0), (tl - 0.03, float(val))]))
        land(tme.x_at(val) + 64, ry + 55, 150, F.usd(val), tl + 0.02, q_from=ti)
    x53, x73 = tme.x_at(F.E_ROWS[0][1]), tme.x_at(F.E_ROWS[1][1])
    add(Rule((x53, erows[0] + TH / 2 + 8), (x53, erows[1] + TH / 2), t40 - 0.35, dur=0.35, width=9, rgb=ACC, dash=(26, 18)))
    add(Bracket(x53, x73, erows[1] - TH / 2 - 50, t40 - 0.15, tick=30, width=11, rgb=ACC))
    land(X0e, y + 520, 130, F.E_UP, t40 + 0.02, rgb=ACC_DK, font="condx")
    receipt(x + 890, y - 560, F.E_SRC_LINES, ti + 0.2, w=940, size=70, rot=0.5)
    hold(L(20) + 0.35, E(21) + 0.15, x, y, light=(x - 250, y - 150))

    # ======================================================================== 1F · A USED CAR (lines 22-23), the turn
    x, y = ctx.st(1, 5)
    XP3 = x - 1400
    tus = W(22, "seven")
    tdr = W(23, "driveway")
    ti = L(22) - 0.7
    add(Stencil(F.F_HEAD, x - 1830, y - 690, 120, ti, sfx=False))
    tmf = add(TapeMeasure(XP3, y + 200, PP, F.C_AXIS_MAX, ti, ext=[(ti, float(F.C_AXIS_MAX))], major=10_000, minor=5_000,
                          label=F.PRICE_TICK, h=100, size=66, sfx=False))
    add(MaskLabel("NEW", XP3 - 70, y - 445, 66, ti, align="right"))
    add(Tape(XP3, y - 470, PH, PP, [dict(v0=0.0, v1=float(F.ATP_LATEST), rgb=PRICE, style="ghost")], ti,
             unroll=[(ti, float(F.ATP_LATEST))], seg=None, roll=False))
    txt(F.F_NEW_GHOST, XP3, y - 330, 66, ti + 0.2)
    add(MaskLabel("USED", XP3 - 70, y - 195, 66, ti, align="right"))
    add(Tape(XP3, y - 220, PH, PP, [dict(v0=0.0, v1=float(F.F_USED), rgb=PRICE)], ti, unroll=[(tus - 0.9, 0.0), (tus - 0.03, float(F.F_USED))],
             seg=None))
    land(tmf.x_at(F.F_USED) + 60, y - 168, 150, F.usd(F.F_USED), tus + 0.02, q_from=ti, rgb=ACC_DK)
    txt(F.F_USED_LABEL, XP3, y - 70, 66, tus + 0.2, rgb=INK)
    txt(F.F_NOTE, XP3, y + 10, 66, tus + 0.35)
    receipt(x + 950, y - 560, F.F_SRC_LINES, ti + 0.2, w=880, size=70, rot=-0.5)
    # line 23: a generic car rolls onto the floor, into the light ("driveway")
    add(CarTop(1100, L(23) - 0.2, [(L(23) - 0.2, x - 3300, y + 530, 0.0), (tdr + 0.3, x - 600, y + 530, 0.0)], sfx=True))
    add(MaskLabel(F.F_NEXT, x + 40, y + 640, 76, E(23) - 1.0))
    add(Arrow((x + 1320, y + 612), (x + 1820, y + 612), E(23) - 0.9, dur=0.5, width=16, head=64, rgb=ACC))
    hold(L(22) + 0.35, E(23) - 0.15, x, y, light=(x - 300, y + 50))
    add(Veil(ctx.board, x - 2000, y - 900, x + 2000, y + 800, E(23) + 0.1, strength=0.30))
