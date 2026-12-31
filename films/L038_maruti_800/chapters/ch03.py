"""Chapter III · THE QUEUE (lines 34-47; row 3, y = 6,000, running RIGHT; stations 3A..3F at x = 0 ... 27,000).

3A (34-35) BOOKINGS, YEAR ONE: the camera pushes in on a typed card as Suzuki's warning is typed on ("warning": SUZUKI, AS
           BHARGAVA RECALLS; his words, a RECREATION), then pulls back as 120 car shapes pour up off the belt into three empty
           trays (ONE SHAPE = 1,000 BOOKINGS); 1,20,000 lands on "one lakh".
3B (36-38) BOOKINGS AND THE PLAN: the three booked trays above THE PLAN: year one's tray lights its left half (20 shapes) on
           "twenty" (20,000), year two's dashed tray on "forty" (40,000); on "six" chalk lines split the booked trays into six
           halves, numbered 1-6, and 6× lands (BOOKINGS ÷ YEAR-ONE PLAN · COMPUTED); "…they were shocked!" is typed on
           "shocked" (BHARGAVA RECALLS).
3C (39-41) Toshihiro Suzuki's own words typed on a card (MARUTI SUZUKI RELEASE · 16 NOV 2026), "no idea" marked; QUESTION A
           answered: a NEW covered car A has its cover pulled off on "why" and is ringed on "rush"; the answer lit on "Two"
           (TWO MAKERS, FOR DECADES; Ward's "decades-old duopoly"), with the credited photo P01 of the two incumbents.
3D (42-43) WHAT BUYERS GOT: Autocar Professional's words (“RELIABILITY AND FRUGALITY” / “LOW COST OF MAINTENANCE”) on
           "cheap"; 1E's trays come back (1981 MARKET: 1 TRAY · GOAL: 1,00,000 A YEAR, 2.5 dashed trays) and FILL on "one lakh":
           MORE THAN 1,00,000 A YEAR · AFTER ABOUT 5–6 YEARS (Bhargava, 2022).
3E (44-45) THE WAITING LISTS: a queue of generic cars rolls up and stalls (an illustration); CAPACITY NOT RAISED UNTIL 1992–93
           lands on "nineties"; a boom barrier drops on "foreign" (FOREIGN EXCHANGE) with Bhargava's words typed on a card;
           Autocar India's "willing to pay more than Rs 1 lakh" typed on "willing", marked on "one lakh" (14 DEC 2013).
3F (46-47) FIRST EXPORTS: a crate rides up off the belt: 1987 on "nineteen", 500 CARS on "five", a HUNGARY stamp slams on
           "Hungary" (annual report 2025-26); the 800s made so far, in trays: 1 LAKH BY 1986-87, 5 LAKH BY 1992-93 (PTI, 2023);
           NEXT: IV · THE SUPPLIERS; the firebrick arrow out RIGHT; the station sinks back.
Facts from ctx.F only (facts.py, stage 1's FILM BLOCK and the STAGE-2 BLOCK); every figure lands at once on its word.
"""
import kit
from engine import Print

from items import (FINK, FIRE, FIRE_DK, FMUTE, INK, MUTE, Arrow, Barrier, Bracket, ClipYard, CoveredCar, Crate, JobCard,
                   Ping, PourYard, QueueCars, QuoteCard, Ring, RubberStamp, Rule, Stanchions, Stencil, TrayYard, Veil,
                   wrap_words)

CHALK = (250, 250, 246)


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    res = doc.res()
    Z = 0.9105

    def hold(t_a, t_b, x, y, z=Z, dz=0.010, light=None, strength=0.22):
        """arrive on (x, y) at t_a and drift slowly RIGHT (the chapter's way) until t_b"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light)
        if t_b - t_a > 0.15:
            ctx.frame(t_b, x + 8, y + 4, zoom=z + dz, strength=strength, light=light)

    def card(x, y, w, h, t_in, lit_t, title, subs=(), **k):
        return add(JobCard(x, y, w, h, t_in, lit_t, title, subs, **k))

    def sten(text, x, y, size, t_in, lit_t=None, **k):
        return add(Stencil(text, x, y, size, t_in, lit_t=lit_t, **k))

    def txt(text, x, y, size, t_in, rgb=FMUTE, font="condb", align="left", **k):
        return add(kit.Txt(text, x, y, size, t_in, rgb=rgb, font=font, align=align, track=k.pop("track", 0.04), **k))

    def land(x, y, size, text, t, spin_from, rgb=FIRE, align="left", font="fig"):
        return add(ctx.Land(x, y, size, 0, t, fmt=lambda v, s_=text: s_, spin_from=spin_from, align=align, rgb=rgb,
                            font=font, track=0.02, sfx=False))

    def quote(x, y_top, w, t_in, lit_t, q, header, source, size=76, hi_word=None, hi_t=None, type_dur=0.5):
        """a typed quote card whose FACE TOP is at y_top; returns (card, face bottom)"""
        lines = wrap_words(res, "“" + q + "”", size, w - 120, "mono", 0.0)
        on_head = (kit.text_width(res, header, 76, "monob", 0.02) + kit.text_width(res, "RECREATION", 76, "condb", 0.08)
                   + 80 < w - 110) if header else False
        h = 60 + (116 if header else 0) + len(lines) * size * 1.32 + (110 if source else 0) + 70 + (0 if on_head else 80)
        hi = []
        if hi_word:
            k = next(i for i, s_ in enumerate(lines) if hi_word in s_)
            hi = [(k, hi_t)]
        c_ = add(QuoteCard(x, y_top + h / 2, w, h, t_in, lit_t, q, header=header, source=source, size=size, hi=hi,
                           type_dur=type_dur))
        return c_, y_top + h

    TOK = 70.0
    TW = TrayYard.TRAY_COLS * TOK * 0.62 + TOK * 0.8           # a tray's width at token 70 (403 px)

    # ======================================================================== 3A · BOOKINGS, YEAR ONE (lines 34-35)
    x, y = ctx.st(3, 0)
    tA = L(34) - 0.8
    t_warn = W(34, "warning")
    _, qb = quote(x - 1830, y - 470, 2000, tA, t_warn - 0.1, F.S3_WARN_Q, F.S3_WARN_HEAD2, F.S3_QSRC23, size=100,
                  type_dur=0.7)
    qcy = (y - 470 + qb) / 2
    RX = x + 450
    sten(F.S3_BOOK_HEAD, RX, y - 580, 110, tA, align="left")
    t_lakh = W(35, "one")
    land(RX, y - 330, 250, F.BOOK_S, t_lakh - 0.03, tA)
    txt(F.S3_BOOK_UNIT, RX, y - 215, 88, tA, rgb=INK)
    pour_t = L(35) - 0.05
    py = add(PourYard(RX + TW / 2, y + 240, F.S3_BOOK_TRAYS, tA, src=(x + 1100, y + 1065), pour_t=pour_t, pour_dur=1.0,
                      fly=0.45, cols=3, pitch=(460.0, 0.0), token=TOK))
    add(py.flight)
    add(Ping(RX + 460 + TW / 2, y + 240, t_lakh, r=300))
    ctx.frame(L(34) + 0.45, x, y, zoom=Z, strength=0.22, light=(x - 900, y - 100))
    ctx.frame(t_warn + 0.25, x - 830, qcy, zoom=1.60, strength=0.26, light=(x - 830, qcy))
    ctx.frame(E(34) - 0.2, x - 822, qcy + 4, zoom=1.61, strength=0.26, light=(x - 830, qcy))
    ctx.frame(L(35) + 0.35, x, y, zoom=Z, strength=0.22, light=(x + 1100, y - 100))
    ctx.frame(E(35) - 0.15, x + 8, y + 4, zoom=Z + 0.008, strength=0.22, light=(x + 1100, y - 100))

    # ======================================================================== 3B · BOOKINGS AND THE PLAN (lines 36-38)
    x, y = ctx.st(3, 1)
    tB = L(36) - 0.8
    sten(F.S3_PLAN_HEAD, x - 1830, y - 690, 112, tB, align="left")
    txt(F.S3_BOOKED, x - 1830, y - 555, 92, tB, rgb=INK)
    bx0, by0 = x - 1830 + TW / 2, y - 290
    add(TrayYard(bx0, by0, F.S3_BOOK_TRAYS, tB, cols=3, pitch=(460.0, 0.0), token=TOK, lit=[(0, 2, tB - 1.0, 0.0)]))
    txt(F.S3_PLAN_LAB, x - 1830, y + 15, 92, tB, rgb=INK)
    t20, t40, t6, t_sh = W(36, "twenty"), W(36, "forty"), W(37, "six"), W(38, "shocked")
    p0 = x - 1830 + TW / 2
    add(TrayYard(p0, y + 290, 1, tB, cols=1, token=TOK))
    add(ClipYard(p0, y + 290, 1, t20 - 0.25, cols=1, token=TOK, ghost=False, lit=[(0, 0, t20 - 0.05, 0.0)],
                 clip=(p0 - TW / 2 - 40, y + 50, p0, y + 530)))
    add(TrayYard(p0 + 460, y + 290, 1, tB, cols=1, token=TOK, dashed=True))
    land(p0, y + 625, 120, F.PLAN_S[0], t20 - 0.05, tB, align="center")
    txt(F.S3_PLAN_ROWS[0][0], p0, y + 715, 84, tB, rgb=INK, align="center")
    land(p0 + 460, y + 625, 120, F.PLAN_S[1], t40 - 0.05, tB, align="center")
    txt(F.S3_PLAN_ROWS[1][0], p0 + 460, y + 715, 84, tB, rgb=INK, align="center")
    th = TrayYard.TRAY_ROWS * TOK * 1.08 + TOK * 0.6
    for i in range(3):                                   # six times: chalk splits the booked trays into six halves
        tx = bx0 + 460 * i
        add(Rule((tx, by0 - th / 2 + 12), (tx, by0 + th / 2 - 12), t6 - 0.1 + 0.06 * i, dur=0.25, width=12, rgb=CHALK,
                 dash=(28, 18)))
        for j, dx in enumerate((-TW / 4, TW / 4)):
            k = 2 * i + j
            sten(str(k + 1), tx + dx, by0 + 55, 150, tB, lit_t=t6 - 0.05 + 0.07 * k, rgb=FIRE, align="center")
    hx0, hx1, hy0, hy1 = p0 - TW / 2 - 18, p0 + 6, y + 290 - th / 2 - 18, y + 290 + th / 2 + 18
    for (a_, b_) in (((hx0, hy0), (hx1, hy0)), ((hx1, hy0), (hx1, hy1)), ((hx1, hy1), (hx0, hy1)), ((hx0, hy1), (hx0, hy0))):
        add(Rule(a_, b_, t6 + 0.35, dur=0.25, width=12, rgb=FIRE))
    land(x + 300, y + 260, 420, F.BOOK_X, t6 - 0.03, tB)
    add(Ping(x + 500, y + 110, t6 + 0.05, r=300))
    txt(F.S3_X_NOTE, x + 300, y + 380, 84, t6 - 0.03, rgb=INK)
    quote(x + 250, y - 668, 1580, tB, t_sh - 0.3, "…" + F.S3_SHOCK_Q, "BHARGAVA RECALLS", F.S3_QSRC23, size=84, type_dur=0.35)
    txt(F.S3_UNIT_BC, x + 300, y + 600, 84, tB, rgb=INK)
    txt(F.UNIT_TRAY, x + 300, y + 690, 80, tB, font="cond")
    t_3c = 165.2 if E(38) < 164.0 else E(38) + 1.8
    t_3c = min(t_3c, W(39, "since") - 0.4)
    hold(L(36) + 0.3, E(36) - 0.1, x, y, light=(x - 1300, y + 250))
    ctx.frame(L(37) + 0.2, x + 4, y + 2, zoom=Z + 0.004, strength=0.22, light=(x - 900, y - 150))
    ctx.frame(L(38) + 0.2, x + 8, y + 4, zoom=Z + 0.006, strength=0.22, light=(x + 600, y - 300))
    ctx.frame(t_3c, x + 12, y + 6, zoom=Z + 0.008, strength=0.22, light=(x + 900, y - 430))

    # ======================================================================== 3C · QUESTION A ANSWERED (lines 39-41)
    x, y = ctx.st(3, 2)
    tC = L(39) - 0.2
    t_idea, t_why, t_rush, t_two = W(39, "no idea"), W(40, "why"), W(40, "rush"), W(41, "Two")
    quote(x - 1830, y - 618, 1760, tC, t_idea - 0.6, F.S3_TOSHI_Q, F.S3_TOSHI_HEAD, F.S3_TOSHI_SRC, size=80,
          hi_word="idea", hi_t=t_idea)
    add(Print("P01", x - 1430, y + 470, 760, rot=-1.5, t_in=tC, pin=False, sfx=False))
    txt(F.D_PHOTO_NOTE, x - 975, y + 610, 80, tC, rgb=INK)
    txt("PHOTO: ANDREW BONE · CC BY 2.0", x - 975, y + 700, 78, tC, font="cond")
    add(Ping(x - 1430, y + 470, t_two + 0.05, r=320))
    ccx, ccy = x + 1000, y - 210
    add(CoveredCar(ccx, ccy, 1000, tC, "A", lit_t=t_why - 0.25, uncover_t=t_why - 0.05, rot=0.0))
    add(Ring(ccx, ccy, 650, t_rush - 0.05, width=14, ry=350, dur=0.4))
    card(x + 350, y + 430, 1480, 350, tC, t_two - 0.05, F.S3_ANSWER[0], [F.S3_ANSWER[1], F.S3_ANSWER[2]], size=96,
         sub_size=92, sub_fonts=["condb", "cond"], sub_rgbs=[FIRE_DK, INK])
    ctx.frame(t_3c + 0.8, x, y, zoom=Z, strength=0.22, light=(x - 950, y - 280))
    ctx.frame(E(39) - 0.1, x + 6, y + 2, zoom=Z + 0.004, strength=0.22, light=(x - 950, y - 280))
    ctx.frame(L(40) + 0.15, x + 8, y + 3, zoom=Z + 0.006, strength=0.24, light=(ccx, ccy))
    ctx.frame(L(41) + 0.2, x + 10, y + 4, zoom=Z + 0.008, strength=0.22, light=(x - 200, y + 400))
    ctx.frame(E(41) - 0.1, x + 12, y + 5, zoom=Z + 0.010, strength=0.22, light=(x - 200, y + 400))

    # ======================================================================== 3D · WHAT BUYERS GOT (lines 42-43)
    x, y = ctx.st(3, 3)
    tD = L(42) - 0.8
    sten(F.S3_RUN_HEAD, x - 1830, y - 690, 118, tD, align="left")
    t_cheap, t_five, t_l = W(42, "cheap"), W(43, "five"), W(43, "one")
    card(x - 1830, y - 330, 1700, 470, tD, t_cheap - 0.05, F.S3_ACP_HEAD,
         ["“" + F.S3_ACP_Q[0].upper() + "”", "“" + F.S3_ACP_Q[1].upper() + "”", F.SRC_ACP800], size=84, sub_size=96,
         sub_fonts=["condb", "condb", "cond"], sub_rgbs=[INK, INK, MUTE])
    land(x + 100, y - 500, 140, F.S3_GOAL_MET, t_l - 0.05, tD)
    land(x + 100, y - 390, 92, F.S3_GOAL_WHEN, t_five - 0.05, tD, rgb=INK, font="condb")
    txt(F.SRC_BHAR22, x + 100, y - 300, 78, tD, font="cond")
    txt(F.S3_MARKET, x - 1830, y + 40, 88, tD, rgb=INK)
    add(TrayYard(x - 1450, y + 330, 1, tD, cols=1, token=TOK, lit=[(0, 0, tD, 0.0)]))
    gx0 = x - 700
    add(TrayYard(gx0, y + 330, F.S3_GOAL_TRAYS, tD, cols=3, pitch=(520.0, 0.0), token=TOK, dashed=True))
    add(TrayYard(gx0, y + 330, F.S3_GOAL_TRAYS, t_l - 0.3, cols=3, pitch=(520.0, 0.0), token=TOK, ghost=False,
                 lit=[(0, 2, t_l - 0.15, 0.5)]))
    txt(F.E_GOAL, gx0 - 205, y + 40, 88, tD, rgb=INK)
    add(Ping(gx0 + 520, y + 330, t_l + 0.1, r=320))
    add(Bracket(gx0 - 215, gx0 + 2 * 520, y + 585, t_l + 0.2, tick=-45, width=14))
    sten(F.E_TIMES, gx0 + 410, y + 705, 100, tD, lit_t=t_l + 0.2, rgb=FIRE)
    txt(F.UNIT_TOKEN, x + 640, y + 280, 84, tD, rgb=INK)
    txt(F.S3_UNIT_TRAY, x + 640, y + 375, 84, tD, rgb=INK)
    hold(L(42) + 0.25, E(42) - 0.1, x, y, light=(x - 1000, y - 300))
    hold(L(43) + 0.1, E(43) - 0.1, x + 8, y + 4, z=Z + 0.008, dz=0.004, light=(x + 100, y + 200))

    # ======================================================================== 3E · THE WAITING LISTS (lines 44-45)
    x, y = ctx.st(3, 4)
    tE = L(44) - 0.8
    sten(F.S3_WAIT_HEAD, x - 1830, y - 690, 118, tE, align="left")
    t_long, t_90s, t_fx, t_will, t_1l = W(44, "long"), W(44, "nineties"), W(44, "foreign"), W(45, "willing"), W(45, "one")
    land(x - 1830, y - 545, 100, F.CAPACITY_S, t_90s - 0.05, tE, font="stencil")
    xs = [x - 1800 + 360 * k for k in range(6)]
    add(Stanchions([(q, y - 230) for q in xs], tE, stagger=0.04))
    add(Stanchions([(q, y + 330) for q in xs], tE + 0.1, stagger=0.04))
    add(QueueCars(x - 250, y + 50, 5, L(44) - 0.2, t_long + 0.3, L=300.0, gap=330.0, roll=420.0))
    add(Barrier(x + 80, y - 230, 540, tE, down_t=t_fx - 0.45, rot=90.0))
    sten(F.S3_BARRIER, x + 130, y + 480, 110, tE, lit_t=t_fx - 0.05, ghost=True, align="right", rgb=FIRE)
    txt(F.S3_QUEUE_NOTE, x - 1830, y + 480, 78, tE, font="cond")
    _, fb = quote(x + 250, y - 715, 1580, tE, t_fx - 0.6, "…" + F.S3_FOREX_Q, "R. C. BHARGAVA", F.S3_QSRC23,
                  hi_word="foreign", hi_t=t_fx)
    quote(x + 250, fb + 136, 1580, tE, t_will - 0.3, "…" + F.S3_PREMIUM_Q, "AUTOCAR INDIA STAFF", F.SRC_ACI13,
          hi_word="lakh", hi_t=t_1l)
    hold(L(44) + 0.25, W(44, "foreign") - 0.6, x, y, light=(x - 800, y + 50))
    ctx.frame(W(44, "foreign") - 0.1, x + 4, y + 2, zoom=Z + 0.004, strength=0.22, light=(x + 300, y - 150))
    hold(L(45) + 0.1, E(45) - 0.1, x + 8, y + 4, z=Z + 0.006, dz=0.004, light=(x + 1000, y + 300))

    # ======================================================================== 3F · FIRST EXPORTS (lines 46-47)
    x, y = ctx.st(3, 5)
    tF = L(46) - 0.8
    sten(F.S3_EXPORT[0], x - 1830, y - 690, 118, tF, align="left")
    t87, t500, t_hu, t_lot = W(46, "nineteen"), W(46, "five"), W(46, "Hungary"), W(46, "lot")
    add(Crate(x - 1000, y - 60, 1500, 820, L(46) - 0.6, [(F.S3_EXPORT[1], 150, "stencil", t87 - 0.05, FINK),
                                                         (F.S3_EXPORT[2], 150, "stencil", t500 - 0.05, FIRE),
                                                         ("FIRST LOT", 90, "condb", None, FINK)],
              frm=(x - 500, y + 1065), dur=0.9, text_dy=-150))
    add(RubberStamp(x - 1000, y + 190, t_hu - 0.05, [(F.S3_EXPORT[3], 150)], w=900, h=250, rot=-6.0))
    txt(F.SRC_AR26, x - 1830, y + 500, 78, tF, font="cond")
    MX = x + 150
    txt(F.S3_MILE_HEAD, MX, y - 560, 88, tF, rgb=INK)
    tm = t_lot
    MT = 30.0                                            # the same shape size for both counts
    mtw = TrayYard.TRAY_COLS * MT * 0.62 + MT * 0.8
    add(TrayYard(MX + mtw / 2, y - 390, F.S3_MILES[0][1], tF, cols=7, pitch=(185.0, 192.0), token=MT,
                 lit=[(0, 2, tm, 0.25)]))
    land(MX, y - 235, 84, F.S3_MILES[0][2], tm, tF, rgb=INK, font="condb")
    add(TrayYard(MX + mtw / 2, y - 80, F.S3_MILES[1][1], tF, cols=7, pitch=(185.0, 192.0), token=MT,
                 lit=[(0, 12, tm + 0.35, 0.6)]))
    land(MX, y + 300, 84, F.S3_MILES[1][2], tm + 0.35, tF, rgb=INK, font="condb")
    txt(F.SRC_PTI23 + " · " + F.S3_UNIT_TRAY, MX, y + 395, 78, tF, font="cond")
    t_parts = W(47, "parts")
    sten(F.S3_NEXT, x + 1830, y + 700, 104, tF, lit_t=t_parts - 0.1, align="right", rgb=FIRE)
    add(Arrow((x + 1300, y + 590), (x + 1820, y + 590), E(47) - 0.05, dur=0.4, width=16, head=70, rgb=FIRE))
    hold(L(46) + 0.3, E(47) - 0.15, x, y, light=(x - 600, y))
    add(Veil(ctx.board, x - 2000, y - 900, x + 2000, y + 840, E(47) + 0.1, strength=0.30))
