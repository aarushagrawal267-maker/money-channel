"""Chapter I · THREE WORLDS OF WORK, with the hook (lines 1-25; row 1, platform 1, running RIGHT; stations 1A..1F at x = 0 ...
27,000, y = 0).

1A (1-5)   THE HOOK (frame 0): a 10 x 10 grid of painted boarding squares, one figure in each (100 WORKERS), all unlit, and
           the yellow station-board block ₹22,699 / A MONTH with its tag (AVERAGE SALARY · REGULAR WAGE/SALARIED EMPLOYEES)
           and its dated source. Line 3 "hundred": a wave passes over the hundred. Line 4 "four": 24 figures fill blue (the
           salaried), 23.6% OF WORKERS lands. Line 5 "theirs": the yellow block slides and shrinks to sit beside the 24 only
           (a yellow bracket), and every unlit figure shows a "?".
1B (6-9)   THE OPEN QUESTIONS: a teak ticket rack; three card tickets slide out, one per question, each printed with its
           question (lit on its line): A NOT SALARIED / WHAT DO THEY EARN?; B THE SALARIED / TYPICAL, OR LIFTED?; C YEARLY
           RAISES / REAL, AFTER PRICES? Line 9: NEXT: WHO WORKS, AND HOW.
1C (10-15) THE WORKFORCE AND THE THREE WORLDS: 61.6 CRORE (yellow block) · WORKERS · AGED 15+ · USUAL STATUS · 2025 AVERAGE ·
           ≈ 616 MILLION; the unit label 1 FIGURE = 1 IN 100 WORKERS / ≈ 62 LAKH PEOPLE · COMPUTED. Three painted queue lanes
           fill with figures on their words, true to scale (n figures = n in 100): SELF-EMPLOYED 56 (the last 16 turn paler on
           "sixteen": unpaid family helpers), CASUAL LABOUR 20, REGULAR WAGE/SALARIED 24, each with its share and its count.
1D (16-19) EACH WORLD, ITS OWN UNIT: three panels, three objects, three units: a calendar MONTH page (salaried: ₹22,699,
           PRECEDING CALENDAR MONTH), a 30-DAY strip and a cash tin (self-employed: ₹14,861 GROSS), one DAY sheet (casual:
           ₹453, EACH DAY WORKED, the revised table). Each figure lands on its word on a yellow block.
1E (20-22) NEVER ONE SCALE: three scale dials with their own units on their faces (1 MONTH · 30 DAYS · 1 DAY), swinging on their
           words; ₹453 × ? DAYS = NOT KNOWN; the "+" signs between the dials struck; NO SUM · NO AVERAGE · NO SHARED SCALE.
1F (23-25) PLACE CHANGES THE MIX: two small 10 x 10 grids, CITIES 48 lit blue (47.6%), VILLAGES 14 (14.1%); a NEW ticket A is
           punched (A · ANSWERED / 3 WORLDS · 3 UNITS); NEXT: II · AVERAGE VS TYPICAL and the yellow arrow out RIGHT.
Facts from ctx.F only; every figure lands at once on its word (a lit label, a Land with "?" before), the hook's ₹22,699 excepted
(it IS the hook).
"""
import kit

from items import (ACC, CAS, EDGE_W, FINK, FMUTE, GHOST, INK, ON_ACC, SAL, SE, UNLIT_FILL, Arrow, Bracket, CashTin, DaySheet, DayStrip,
                   Dial, FigureGrid, FigureLane, Flash, Inlay, MiniGrid, MonthPage, PaintBlock, Rule, SignBlock, Slip, StrikeMark,
                   Ticket, TicketRack, Veil, _mix)
from engine import Stamp

SE_HELP_RGB = _mix(SE, (250, 236, 224), 0.45)       # the unpaid family helpers: a paler terracotta (still self-employed)
Q_ON_ACC = (44, 36, 8)             # the '?' on a yellow block breathes between two DARK inks (kit breathes toward the accent)


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    Z = 0.9105                                               # the station zoom (a 3660 x 1580 box in the safe area)

    def hold(t_a, t_b, x, y, z=Z, dz=0.012, light=None, strength=0.22, radius=None):
        """two keys (a slow drift in) that hold a station from t_a to t_b"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light, radius=radius)
        if t_b - t_a > 0.15:
            ctx.frame(t_b, x + 8, y + 4, zoom=z + dz, strength=strength, light=light, radius=radius)

    def txt(text, x, y, size, t_in, rgb=FMUTE, font="condb", align="left", **k):
        return add(kit.Txt(text, x, y, size, t_in, rgb=rgb, font=font, align=align, track=k.pop("track", 0.03), **k))

    def paint_(text, x, y, size, t_in, lit_t=None, **k):
        return add(Inlay(text, x, y, size, t_in, lit_t=lit_t, **k))

    def land(x, y, size, text, t, q_from=None, rgb=FINK, align="left", font="fig", **k):
        """a fact that lands at once on its word ("?" for each digit from q_from)"""
        return add(ctx.Land(x, y, size, 1.0, t, fmt=lambda v, s=text: s, align=align, rgb=rgb, font=font,
                            spin_from=q_from, **k))

    # ======================================================================== 1A · THE HOOK (lines 1-5), frame 0
    x, y = ctx.st(1, 0)
    T0 = -1.0
    P = 140.0
    GX, GY = x - 1800, y - 730                                # the grid: 10 x 10 squares, x - 1800 .. x - 400, y - 730 .. y + 670
    t3h = W(3, "hundred")
    t4f, t4s = W(4, "four"), W(4, "salaried")
    t5t = W(5, "theirs")
    n_sal = F.PER100["sal"]
    cells = [dict(rgb=SAL if i < n_sal else None, lit_t=(t4f - 0.05 + 0.55 * i / (n_sal - 1)) if i < n_sal else None, dur=0.25)
             for i in range(100)]
    # (stage-1 review) frame 0: the empty boarding squares; on "hundred" the hundred figures paint in with a ripple (filled,
    # pale paint: they read at phone size), then 24 fill blue on "four"
    add(FigureGrid(GX, GY, P, 10, 10, T0, cells, fig=0.80, q_t=t5t + 0.1, unlit_fill=UNLIT_FILL, paint_t=t3h - 0.12,
                   paint_wave=0.035))
    # the yellow station-board block: ₹22,699 / A MONTH (on screen at frame 0: the hook); line 5 it slides beside the 24
    BX, BY, BW, BH = x + 790, y - 420, 1900, 600
    ty = GY + 1.5 * P                                           # rows 0-2 hold the 24
    add(SignBlock(BW, BH, T0, [(F.HOOK_FIG, 330, "fig"), (F.HOOK_UNIT, 120, "head")],
                  keys=[(T0, BX, BY, 1.0), (t5t - 0.15, BX, BY, 1.0), (t5t + 0.65, x + 365, ty - 20, 0.70)]))
    add(Rule((GX + 10 * P + 40, GY + 10), (GX + 10 * P + 40, GY + 3 * P - 10), t5t + 0.30, dur=0.35, width=16, rgb=ACC))
    add(Rule((GX + 10 * P + 40, GY + 10), (GX + 10 * P + 5, GY + 10), t5t + 0.30, dur=0.2, width=16, rgb=ACC))
    add(Rule((GX + 10 * P + 40, GY + 3 * P - 10), (GX + 10 * P + 5, GY + 3 * P - 10), t5t + 0.55, dur=0.2, width=16, rgb=ACC))
    paint_(F.A_ONLY, x - 300, ty + 290, 78, t5t + 0.3, lit_t=t5t + 0.6, font="condb", rgb=ACC, align="left", worn=False)
    add(Flash(BX, BY, BW + 40, BH + 40, W(1, "twenty-two") - 0.05, shake=False, flash=0.10))      # the voice names it
    # the tag and the dated source (frame 0)
    paint_("AVERAGE SALARY", x - 160, y + 20, 104, T0, font="head", align="left")
    paint_("REGULAR WAGE/SALARIED EMPLOYEES", x - 160, y + 120, 74, T0, font="condb", align="left", worn=False)
    txt(F.SRC_PLFS, x - 160, y + 210, 70, T0, rgb=FMUTE, font="condb")
    t2p, t2j, t2m = W(2, "Periodic"), W(2, "January"), W(2, "March")
    t3p = W(3, "picture")
    add(Rule((x - 160, y + 242), (x + 1640, y + 242), t2j, dur=0.6, width=10, rgb=ACC))
    # (stage-1 review) line 2: the survey itself lands as a card ticket on "Periodic" (it slides up into place) and the
    # release date is stamped on it on "March"; it leaves as the camera pulls back to the hundred (line 3)
    TKX, TKY = x + 770, y + 450
    add(Ticket(TKX, TKY + 260, 1860, 380, t2p - 0.25, "₹", list(F.A_TICKET) + [""], size=78, slide=(t2p - 0.25, 260),
               t_out=t3p + 0.35))
    add(Stamp(F.A_STAMP, TKX + 430, TKY + 112, size=74, rot=-5.0, t_in=t2m - 0.05, t_out=t3p + 0.35, rgb=(60, 40, 150)))
    # line 3: the hundred; line 4: the salaried light, their share lands
    paint_(F.A_GRID, x - 160, y + 340, 72, t3h - 0.1, lit_t=t3h + 0.1, font="condb", rgb=FINK, align="left", worn=False)
    land(x - 160, y + 520, 150, F.A_LIT, t4f, q_from=L(4), rgb=SAL, spin_rgb=(120, 124, 124))
    paint_(F.A_LIT_SUB, x - 160, y + 615, 66, t4f - 0.2, lit_t=t4f + 0.1, font="condb", rgb=FMUTE, align="left", worn=False)
    # (stage-1 review) the camera: frame 0 close on the sign, a slow push in on line 1; on line 2 it eases down to the
    # survey ticket as it lands; on "picture" it pulls back to the whole station: the hundred become the subject
    ctx.frame(0.0, x + 700, y - 330, zoom=1.20, strength=0.18, light=(x + 700, y - 300))         # frame 0: the hook
    ctx.frame(E(1) - 0.2, x + 720, y - 318, zoom=1.26, strength=0.18, light=(x + 700, y - 300))
    ctx.frame(t2p + 0.30, x + 470, y + 60, zoom=1.05, strength=0.20, light=(x + 700, y + 200))
    ctx.frame(t3p - 0.05, x + 450, y + 64, zoom=1.065, strength=0.20, light=(x + 600, y + 200))
    ctx.frame(t3h + 0.05, x - 60, y + 12, zoom=Z - 0.045, strength=0.20, light=(x - 1100, y))
    ctx.frame(t4f + 0.3, x - 20, y + 14, zoom=Z - 0.020, strength=0.22, light=(x - 900, y - 300))
    ctx.frame(t5t + 0.5, x + 20, y + 16, zoom=Z, strength=0.22, light=(x - 600, y - 300))
    ctx.frame(E(5) - 0.15, x + 26, y + 18, zoom=Z + 0.004, strength=0.22, light=(x - 600, y - 200))

    # ======================================================================== 1B · THE OPEN QUESTIONS (lines 6-9)
    x, y = ctx.st(1, 1)
    tB = L(6) - 0.8
    rack = add(TicketRack(x + 470, y - 20, 2700, 1380, tB, n=3))
    paint_(F.B_HEAD, x - 1830, y - 690, 104, tB, lit_t=L(6) + 0.1, ghost=True, font="head", align="left")
    # left: the hook's hundred, small (24 lit blue, a "?" on the rest): what the three questions are about
    mcells = [dict(rgb=SAL if i < n_sal else None, lit_t=tB if i < n_sal else None, dur=0.01) for i in range(100)]
    add(FigureGrid(x - 1830, y - 520, 84, 10, 10, tB, mcells, fig=0.80, q_t=tB, sfx=False, unlit_fill=UNLIT_FILL))
    paint_(f"{n_sal} OF 100 · " + F.A_REST, x - 1830, y + 430, 74, tB, font="condb", rgb=FINK, align="left", worn=False)
    lit_q = [L(6) + 0.1, L(7) + 0.1, L(8) + 0.1]
    for k, key in enumerate("ABC"):
        tk = add(Ticket(x + 470, rack.slot_y(k), 2340, 390, tB, key, list(F.LOOPS[key]), lit_t=lit_q[k], size=82,
                        slide=(lit_q[k] - 0.15, 0.0)))
        ctx.loops.append(tk)
    t9 = W(9, "worlds")
    paint_(F.B_NEXT, x - 1830, y + 700, 76, t9 - 0.3, lit_t=t9, font="condb", rgb=FINK, align="left", worn=False)
    add(Arrow((x - 1830 + 1160, y + 678), (x - 1830 + 1620, y + 678), t9 + 0.1, dur=0.4, width=14, head=60, rgb=ACC))
    hold(L(6) + 0.35, L(7) + 0.1, x, y, light=(x + 300, y - 450))
    ctx.frame(L(7) + 0.3, x + 10, y + 6, zoom=Z + 0.004, light=(x + 300, y))
    ctx.frame(L(8) + 0.3, x + 16, y + 8, zoom=Z + 0.008, light=(x + 300, y + 450))
    ctx.frame(E(9) - 0.15, x + 24, y + 10, zoom=Z + 0.012, light=(x - 400, y + 300))

    # ======================================================================== 1C · THE WORKFORCE AND THE THREE WORLDS (lines 10-15)
    x, y = ctx.st(1, 2)
    tC = L(10) - 0.8
    t10, t10m = W(10, "sixty-one"), W(10, "six hundred")
    t11 = W(11, "sixty-two")
    t12, t12s = W(12, "fifty-six"), W(12, "self")
    t13o, t13s = W(13, "own"), W(13, "sixteen")
    t14, t14c = W(14, "Twenty"), W(14, "casual")
    t15 = W(15, "twenty-four")
    add(PaintBlock(x - 1830 + 560, y - 690, 1120, 240, tC, dur=0.3))             # laid out on arrival: the '?' sit on yellow
    land(x - 1830 + 560, y - 628, 170, F.C_FIG, t10, q_from=tC, rgb=ON_ACC, align="center", spin_rgb=(110, 90, 20), accent=Q_ON_ACC)
    paint_(F.C_FIG_SUB, x - 1830, y - 500, 66, t10 - 0.2, lit_t=t10 + 0.1, font="condb", rgb=FINK, align="left", worn=False)
    land(x - 1830 + 1240, y - 632, 80, F.C_MILLION, t10m, rgb=FMUTE, font="condb")
    add(Slip(x + 330, y - 620, 1500, 330, t11 - 0.12, t11 - 0.1, F.UNIT, F.UNIT_SUBS, size=84, sub_size=66, title_rgb=INK,
             title_early=False))                                  # appears with its words (no blank label)
    # the three lanes, true to scale: n figures = n in 100
    LP = 92.0
    SEY, LOWY = y - 225, y + 240
    se = add(FigureLane(x - 1830, SEY, F.PER100["se"], LP, tC, t12 - 0.25, 1.2, SE, rows=2,
                        tint=(F.SE_HELP, SE_HELP_RGB, t13s - 0.1)))
    paint_(F.C_LANE["se"], x - 1830, SEY - 150, 76, t12 - 0.3, lit_t=t12s - 0.1, font="condb", rgb=SE, align="left", worn=False)
    land(se.end_x() + 150, SEY + 70, 190, str(F.PER100["se"]), t12, q_from=tC, rgb=SE)
    txt("IN 100", se.end_x() + 150 + 250, SEY + 70, 76, t12 + 0.05, rgb=FMUTE)
    help_x = x - 1830 + 40 + (F.PER100["se"] - F.SE_HELP) / 2 * LP
    paint_(F.C_SE_OWN, x - 1830, SEY + 205, 64, t13o - 0.3, lit_t=t13o, font="condb", rgb=FMUTE, align="left", worn=False)
    paint_(F.C_SE_HELP, se.end_x(), SEY + 205, 64, t13s - 0.3, lit_t=t13s, font="condb", rgb=SE_HELP_RGB, align="right",
           worn=False)
    add(Bracket(help_x, se.end_x() - 20, SEY + 145, t13s - 0.05, tick=-30, width=10, rgb=SE_HELP_RGB))
    cas = add(FigureLane(x - 1830, LOWY, F.PER100["cas"], LP, tC, t14 - 0.2, 0.6, CAS, rows=2))
    paint_(F.C_LANE["cas"], x - 1830, LOWY - 150, 72, t14 - 0.3, lit_t=t14c - 0.1, font="condb", rgb=CAS, align="left", worn=False)
    land(cas.end_x() + 120, LOWY + 70, 190, str(F.PER100["cas"]), t14, q_from=tC, rgb=CAS)
    sx0 = x + 70
    sal = add(FigureLane(sx0, LOWY, F.PER100["sal"], LP, tC, t15 - 0.2, 0.6, SAL, rows=2))
    paint_(F.C_LANE["sal"], sx0, LOWY - 150, 72, t15 - 0.3, lit_t=t15, font="condb", rgb=SAL, align="left", worn=False)
    land(sal.end_x() + 120, LOWY + 70, 190, str(F.PER100["sal"]), t15, q_from=tC, rgb=SAL)
    txt(F.C_NOTE, x - 1830, y + 560, 64, t15 + 0.3, rgb=FMUTE, font="condb")
    hold(L(10) + 0.35, E(11), x, y, light=(x - 600, y - 500))
    ctx.frame(L(12) + 0.3, x + 14, y + 6, zoom=Z + 0.004, light=(x - 200, y - 250))
    ctx.frame(L(14) + 0.3, x + 20, y + 8, zoom=Z + 0.008, light=(x - 900, y + 230))
    ctx.frame(L(15) + 0.2, x + 26, y + 10, zoom=Z + 0.010, light=(x + 700, y + 230))
    ctx.frame(E(15) - 0.15, x + 32, y + 12, zoom=Z + 0.012, light=(x, y))

    # ======================================================================== 1D · EACH WORLD, ITS OWN UNIT (lines 16-19)
    x, y = ctx.st(1, 3)
    tD = L(16) - 0.8
    t16 = W(16, "differently")
    t17c, t17f = W(17, "calendar"), W(17, "twenty-two")
    t18t, t18f = W(18, "thirty"), W(18, "fourteen")
    t19d, t19f = W(19, "day worked"), W(19, "four hundred")
    paint_(F.D_HEAD, x - 1830, y - 690, 100, tD, lit_t=L(16) + 0.1, ghost=True, font="head", align="left")
    PX = [x - 1220, x, x + 1220]
    keys = ("sal", "se", "cas")
    rgbs = (SAL, SE, CAS)
    subs = F.D_SUBS
    lit = {"sal": t17c, "se": W(18, "gross"), "cas": t19d}
    figt = {"sal": t17f, "se": t18f, "cas": t19f}
    for px, kk, rgb in zip(PX, keys, rgbs):
        paint_(F.WORLDS[kk], px, y - 560, 74, tD, lit_t=lit[kk] - 0.3, ghost=True, font="head", rgb=rgb, align="center", worn=False)
    add(MonthPage(PX[0], y - 240, 760, 500, tD, lit_t=t17c, rgb=SAL))
    add(DayStrip(PX[1], y - 350, 1040, 260, tD, lit_t=t18t - 0.1, dur=0.7, rgb=SE))
    add(CashTin(PX[1], y - 110, 620, 250, tD))
    add(DaySheet(PX[2], y - 240, 420, 500, tD, lit_t=t19d, rgb=CAS))
    for px, kk, rgb in zip(PX, keys, rgbs):
        paint_(F.MEASURE[kk], px, y + 125, 84, lit[kk] - 0.3, lit_t=lit[kk], font="head", rgb=FINK, align="center", worn=False)
        add(PaintBlock(px, y + 265, 980, 210, tD + 0.1 * keys.index(kk), dur=0.3))
        land(px, y + 320, 150, F.FIG[kk], figt[kk], q_from=tD, rgb=ON_ACC, align="center", spin_rgb=(110, 90, 20), accent=Q_ON_ACC)
        for j, s in enumerate(subs[kk]):
            paint_(s, px, y + 445 + j * 76, 64, figt[kk] - 0.1, lit_t=figt[kk] + 0.15, font="condb", rgb=FMUTE, align="center",
                   worn=False)
    txt(F.D_AVG + " · " + F.SRC_PLFS, x - 1830, y + 710, 64, t19f + 0.3, rgb=FMUTE, font="condb")
    hold(L(16) + 0.35, E(16), x, y, light=(x, y - 300))
    ctx.frame(L(17) + 0.3, x + 10, y + 6, zoom=Z + 0.004, light=(PX[0], y))
    ctx.frame(L(18) + 0.3, x + 16, y + 8, zoom=Z + 0.008, light=(PX[1], y))
    ctx.frame(L(19) + 0.3, x + 22, y + 10, zoom=Z + 0.010, light=(PX[2], y))
    ctx.frame(E(19) - 0.15, x + 28, y + 12, zoom=Z + 0.012, light=(x, y))

    # ======================================================================== 1E · NEVER ONE SCALE (lines 20-22)
    x, y = ctx.st(1, 4)
    tE = L(20) - 0.8
    t20m, t20t, t20s = W(20, "month"), W(20, "thirty"), W(20, "single")
    t21d, t21m = W(21, "Days"), W(21, "month's")
    t22a, t22v, t22s = W(22, "added"), W(22, "averaged"), W(22, "scale")
    DX = [x - 1250, x, x + 1250]
    for dx, kk, rgb, ts in zip(DX, keys, rgbs, (t20m, t20t, t20s)):
        add(Dial(dx, y - 300, 400, tE, unit=F.E_DIALS[kk], rgb=rgb, swing_t=ts - 0.05, to=0.62, unit_size=96))
        paint_(F.MEASURE[kk], dx, y + 200, 74, tE, lit_t=ts, ghost=True, font="head", rgb=rgb, align="center", worn=False)
    for k, px in enumerate((x - 625, x + 625)):
        paint_("+", px, y - 230, 220, tE, lit_t=L(20) + 0.2, ghost=True, font="head", rgb=FINK, align="center", worn=False)
        add(StrikeMark(px, y - 300, 120, t22a + 0.05 + 0.1 * k))
    land(x, y + 390, 110, F.E_TIMES, t21d, rgb=FINK, font="head", align="center")
    for k, (s, tt) in enumerate(zip(F.E_NO, (t22a, t22v, t22s))):
        paint_(s, DX[k], y + 580, 84, tt - 0.3, lit_t=tt, font="head", rgb=ACC, align="center", worn=False)
    txt(F.E_SRC + " · " + F.D_SRC.split(" · ")[1], x - 1830, y + 700, 64, t22s + 0.3, rgb=FMUTE, font="condb")
    hold(L(20) + 0.35, E(20), x, y, light=(x, y - 300))
    ctx.frame(L(21) + 0.3, x + 12, y + 6, zoom=Z + 0.006, light=(x, y + 350))
    ctx.frame(L(22) + 0.3, x + 20, y + 10, zoom=Z + 0.010, light=(x, y + 100))
    ctx.frame(E(22) - 0.15, x + 26, y + 12, zoom=Z + 0.012, light=(x, y))

    # ======================================================================== 1F · PLACE CHANGES THE MIX; ANSWER A (lines 23-25)
    x, y = ctx.st(1, 5)
    tF = L(23) - 0.8
    t23c, t23f = W(23, "cities"), W(23, "forty-eight")
    t23v, t23r = W(23, "villages"), W(23, "fourteen")
    t24m = W(24, "measures")
    t25 = W(25, "typical")
    MP = 88.0
    CGX, VGX, GYy = x - 1830, x - 1830 + 10 * MP + 250, y - 470
    add(MiniGrid(CGX, GYy, MP, tF, F.F_N["city"], t23f - 0.05, rgb=SAL, dur=0.6, fig=0.80, unlit_fill=UNLIT_FILL))
    add(MiniGrid(VGX, GYy, MP, tF, F.F_N["vill"], t23r - 0.05, rgb=SAL, dur=0.3, fig=0.80, unlit_fill=UNLIT_FILL))
    paint_("CITIES (URBAN)", CGX, GYy - 120, 84, tF, lit_t=t23c - 0.1, ghost=True, font="head", align="left", worn=False)
    paint_("VILLAGES (RURAL)", VGX, GYy - 120, 84, tF, lit_t=t23v - 0.1, ghost=True, font="head", align="left", worn=False)
    for gx, n, tt, lbl in ((CGX, F.F_N["city"], t23f, F.F_CITY), (VGX, F.F_N["vill"], t23r, F.F_VILL)):
        land(gx, GYy + 10 * MP + 130, 110, f"{n} IN 100", tt, q_from=tF, rgb=SAL)
        land(gx, GYy + 10 * MP + 215, 66, lbl.split(" · ")[1], tt + 0.1, rgb=FMUTE, font="condb")
    txt(F.F_NOTE, x - 1830, y + 700, 64, t23r + 0.4, rgb=FMUTE, font="condb")
    fa = add(Ticket(x + 1080, y - 330, 1500, 390, tF, "A", list(F.LOOPS["A"][:2]), punch_t=t24m - 0.25, size=74))
    ctx.answer_A = fa
    paint_(F.ANSWER_A[0], x + 1080, y + 0, 84, t24m - 0.1, lit_t=t24m + 0.1, font="condb", rgb=ACC, align="center", worn=False)
    paint_(F.ANSWER_A[1], x + 1080, y + 140, 104, t24m, lit_t=t24m + 0.2, font="head", rgb=FINK, align="center", worn=False)
    paint_(F.F_NEXT, x + 450, y + 470, 76, t25 - 0.4, lit_t=t25 - 0.1, font="condb", rgb=FINK, align="left", worn=False)
    add(Arrow((x + 1300, y + 560), (x + 1820, y + 560), t25 + 0.1, dur=0.4, width=14, head=60, rgb=ACC))
    hold(L(23) + 0.35, E(23), x, y, light=(x - 900, y - 100))
    ctx.frame(L(24) + 0.3, x + 16, y + 8, zoom=Z + 0.008, light=(x + 900, y - 150))
    ctx.frame(E(25) - 0.15, x + 26, y + 12, zoom=Z + 0.012, light=(x + 500, y + 300))
    add(Veil(ctx.board, x - 2000, y - 900, x + 2000, y + 840, E(25) + 0.1, strength=0.30))
