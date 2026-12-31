"""Chapter II · THE CAR (lines 23-33; row 2, y = 3,000, running LEFT; stations 2A..2F at x = 27,000 ... 0).

2A (23-24) THE MARKET SURVEY: a generic car rides up off the belt into the bay with its roof cut away; MORE THAN 90% lands on
           "nine", its four seats light on "four" (4 OR FEWER ON BOARD; Bhargava, 2022); a dashed LARGER car around it shrinks
           onto it on "small" (SIZED TO THE NEED · SMALL · LIGHT · LOWER RUNNING COST; an illustration, no sizes).
2B (25-26) SUZUKI'S ENGINE: an open crate holding a generic three-cylinder block; 796 CC / 3 CYLINDERS / ≈ 39 BHP stencilled on
           its front board on their words (the three bores light on "three"); a chalk X-ray of a car beside it: the FRONT wheels
           light and turn on "front-wheel" (DRIVE · TO THE FRONT WHEELS), discs appear on "disc" (BRAKES · DISCS AT THE FRONT),
           attributed to Autocar Professional's list of firsts.
2C (27-29) FROM AGREEMENT TO FIRST CAR: a strip of 15 month slats OCT 1982 .. DEC 1983 ticks; ≈ 14 MONTHS (COMPUTED) lands on
           "fourteen"; the first car rolls up off the belt on "ready", GURGAON (HARYANA · TODAY: GURUGRAM) on "Gurgaon"; THE FIRST
           BUYER card on "Harpal" (name, job, lucky draw: nothing more, no picture of a person); on "restored" the car is polished
           and roped off for display (FIRST CAR, TODAY · PTI 2023).
2D (30-31) THE PRICE IN YEARS OF INCOME: the camera arrives pushed in on a price tag (1983 · ≈ ₹47,500) and pulls back as 15.6
           calendars drop into their dashed slots (1 calendar = 1 year of average income per person); ≈ 15.6 YEARS lands on
           "fifteen" (₹47,500 ÷ ₹3,040 A YEAR · COMPUTED · World Bank); HOW TO READ IT lit on "better-off".
2E (32)    THE CHEAPEST MARUTI: the price tag ALTO K10 FROM ₹3.70 LAKH · EX-SHOWROOM · 22 SEP 2025 (Autocar India); the 1983 row
           of 15.6 calendars again and, on the SAME scale, 1.6 calendars drop on "a year and a half": ≈ 1.6 YEARS (COMPUTED).
2F (33)    THE TEST: a car under a dust cover (question A, never seen), an empty roped queue lane with BOOKINGS stencilled in it
           (lit on "book"); NEXT: III · THE QUEUE; the firebrick arrow out LEFT; the station sinks back.
Facts from ctx.F only (facts.py, stage 1's FILM BLOCK and the STAGE-2 BLOCK); every figure lands at once on its word.
"""
import kit
from engine import Print  # noqa: F401  (not used in II)

from items import (FINK, FIRE, FIRE_DK, FMUTE, INK, MUTE, Arrow, Bracket, CalendarRow, Chassis, CoveredCar, DashCar,
                   DateStrip, EngineCrate, JobCard, LitTxt, Ping, Ring, RollCar, SeatCar, Stanchions, Stencil, Tag, Veil)


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    res = doc.res()
    Z = 0.9105

    def hold(t_a, t_b, x, y, z=Z, dz=0.010, light=None, strength=0.22):
        """arrive on (x, y) at t_a and drift slowly LEFT (the chapter's way) until t_b"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light)
        if t_b - t_a > 0.15:
            ctx.frame(t_b, x - 8, y + 4, zoom=z + dz, strength=strength, light=light)

    def card(x, y, w, h, t_in, lit_t, title, subs=(), **k):
        return add(JobCard(x, y, w, h, t_in, lit_t, title, subs, **k))

    def sten(text, x, y, size, t_in, lit_t=None, **k):
        return add(Stencil(text, x, y, size, t_in, lit_t=lit_t, **k))

    def txt(text, x, y, size, t_in, rgb=FMUTE, font="condb", align="left", **k):
        return add(kit.Txt(text, x, y, size, t_in, rgb=rgb, font=font, align=align, track=k.pop("track", 0.04), **k))

    def land(x, y, size, text, t, spin_from, rgb=FIRE, align="left", font="fig"):
        return add(ctx.Land(x, y, size, 0, t, fmt=lambda v, s_=text: s_, spin_from=spin_from, align=align, rgb=rgb,
                            font=font, track=0.02, sfx=False))

    def tw(s, size, font="condb", track=0.04):
        return kit.text_width(res, s, size, font, track)

    # ======================================================================== 2A · THE MARKET SURVEY (lines 23-24)
    x, y = ctx.st(2, 0)
    tA = L(23) - 0.8
    sten(F.S2_SURVEY_HEAD, x - 1830, y - 690, 118, tA, align="left")
    cx, cy = x - 870, y + 70
    t_ride = L(23) + 0.05
    t_nine, t_four = W(23, "nine"), W(23, "four")
    seat_t = [t_four - 0.05 + 0.12 * k for k in range(4)]
    add(SeatCar(cx, cy, 1480, t_ride, seat_t=seat_t, rot=180.0, frm=(x - 150, y + 1065), dur=0.9, z=97))
    t_small = W(24, "small")
    add(DashCar(cx, cy, 2040, tA, L1=1560, t0=t_small - 0.05, dur=0.9, rot=180.0, z=98))
    add(kit.Txt("DASHED: A BIGGER CAR", x - 1830, y - 500, 80, tA, t_out=t_small - 0.1, rgb=FMUTE, font="condb",
                align="left", track=0.04))
    txt(F.DRAWN_CAR, x - 1830, y + 700, 76, tA, font="cond", max_w=1950)
    # right column: the survey (Bhargava recalls, 2022), then sized to the need
    RX = x + 260
    land(RX, y - 440, 210, F.SURVEY_S, t_nine - 0.05, tA)
    add(LitTxt(F.S2_SURVEY_TIME, RX, y - 335, 92, tA, t_nine, font="condb", align="left", track=0.04, rgb=INK))
    sten(F.S2_SURVEY_ON, RX, y - 200, 112, tA, lit_t=t_four - 0.05, align="left", rgb=FINK)
    card(RX, y + 100, 1570, 340, tA, W(23, "survey"), "BHARGAVA RECALLS", ["MARUTI'S MARKET SURVEY", F.SRC_BHAR22[11:]],
         size=96, sub_size=84, sub_fonts=["condb", "cond"], sub_rgbs=[INK, MUTE])
    sten(F.S2_SIZED, RX, y + 445, 120, tA, lit_t=t_small, ghost=True, align="left", rgb=FIRE)
    add(LitTxt(F.S2_SIZED_SUB[0], RX, y + 560, 92, tA, t_small + 0.15, font="condb", align="left", track=0.05, rgb=INK))
    add(LitTxt(F.S2_SIZED_SUB[1], RX, y + 665, 92, tA, W(24, "cheaper"), font="condb", align="left", track=0.05, rgb=INK))
    add(Ping(cx, cy, t_small + 0.85, r=300))
    hold(L(23) + 0.45, W(24, "small") - 0.2, x, y, light=(x + 400, y - 100))
    hold(W(24, "small") + 0.3, E(24) - 0.15, x - 20, y + 8, z=Z + 0.010, dz=0.004, light=(x - 700, y + 150))

    # ======================================================================== 2B · SUZUKI'S ENGINE (lines 25-26)
    x, y = ctx.st(2, 1)
    tB = L(25) - 0.8
    sten(F.S2_ENGINE_HEAD, x - 1830, y - 690, 118, tB, align="left")
    t_cc, t_cyl, t_bhp = W(25, "seven"), W(25, "three"), W(25, "thirty")
    ex, ey, ew, eh, bh = x - 930, y - 20, 1800, 980, 240
    add(EngineCrate(ex, ey, ew, eh, tB, cyl_t=t_cyl - 0.05, board_h=bh))
    by = ey + eh / 2 - bh / 2 + 50                      # the stencils' baseline on the crate's front board
    labs = [(F.S2_CC, t_cc, FIRE), (F.S2_CYL, t_cyl, FINK), (F.S2_BHP, t_bhp, FINK)]
    ws = [tw(s, 112, "stencil", 0.05) for s, _, _ in labs]
    gap = (ew - 120 - sum(ws)) / 2
    xx = ex - ew / 2 + 60
    for (s, tt, rgb), w_ in zip(labs, ws):
        sten(s, xx, by, 112, tB, lit_t=tt - 0.05, align="left", rgb=rgb)
        xx += w_ + gap
    txt(F.S2_ENGINE_SRC[0], x - 1830, y + 610, 78, tB, font="cond")
    txt(F.S2_ENGINE_SRC[1], x - 1830, y + 700, 78, tB, font="cond")
    t_fwd, t_disc = W(26, "front"), W(26, "disc")
    chx, chy = x + 1000, y - 60
    ch = add(Chassis(chx, chy, 1480, tB, drive_t=t_fwd - 0.05, disc_t=t_disc - 0.05, rot=180.0))
    CX0 = x + 170
    sten(F.S2_DRIVE[0], CX0, y - 590, 110, tB, lit_t=t_fwd - 0.05, ghost=True, align="left", rgb=FIRE)
    add(LitTxt(F.S2_DRIVE[1], CX0 + tw(F.S2_DRIVE[0], 110, "stencil", 0.05) + 50, y - 590, 88, tB, t_fwd, font="condb",
               align="left", track=0.04, rgb=INK))
    sten(F.S2_BRAKES[0], CX0, y + 465, 110, tB, lit_t=t_disc - 0.05, ghost=True, align="left", rgb=FIRE)
    add(LitTxt(F.S2_BRAKES[1], CX0 + tw(F.S2_BRAKES[0], 110, "stencil", 0.05) + 50, y + 465, 88, tB, t_disc, font="condb",
               align="left", track=0.04, rgb=INK))
    t_ac = W(26, "Autocar")
    add(LitTxt(F.S2_FIRSTS_SRC[0], CX0, y + 600, 84, tB, t_ac, font="condb", align="left", track=0.04, rgb=INK))
    add(LitTxt(F.S2_FIRSTS_SRC[1], CX0, y + 695, 78, tB, t_ac, font="cond", align="left", track=0.04, rgb=FMUTE))
    hold(L(25) + 0.3, E(25) - 0.1, x, y, light=(x - 900, y + 50))
    hold(L(26) + 0.1, E(26) - 0.15, x - 10, y + 4, z=Z + 0.008, dz=0.004, light=(x + 950, y - 30))

    # ======================================================================== 2C · FROM AGREEMENT TO FIRST CAR (lines 27-29)
    x, y = ctx.st(2, 2)
    tC = L(27) - 0.8
    sten(F.S2_STRIP_HEAD, x - 1830, y - 690, 112, tC, align="left")
    t14 = W(27, "fourteen")
    strip = add(DateStrip(x - 1830, x + 1830, y - 470, tC, F.S2_MONTHS, wave=(t14 - 0.35, 1.1),
                          pins=[(0, tC), (len(F.S2_MONTHS) - 1, t14 + 0.8)], slat_h=130, size=76))
    land(x - 1830, y - 110, 170, F.S2_MONTHS_S, t14, tC)
    add(Ping(x - 1400, y - 170, t14 + 0.05, r=200))
    txt(F.S2_SPAN, x - 1830, y - 10, 80, tC, font="condb")
    t_ready, t_gur, t_now = W(27, "ready"), W(27, "Gurgaon"), W(27, "now")
    carx, cary = x - 1250, y + 330
    add(DashCar(carx, cary, 1000, tC, rot=180.0, z=33))
    t_rest = W(29, "restored")
    add(RollCar(carx, cary, 1000, t_ready - 0.75, frm=(x - 700, y + 1065), dur=0.8, rot=180.0, lit_t=t_rest))
    posts = [(x - 1800, y + 60), (x - 1250, y + 60), (x - 700, y + 60), (x - 700, y + 575), (x - 1250, y + 575),
             (x - 1800, y + 575)]
    add(Stanchions(posts, t_rest + 0.1, stagger=0.06, closed=True))
    sten(F.S2_PLANT[0], x - 1830, y + 735, 118, tC, lit_t=t_gur - 0.05, ghost=True, align="left", rgb=FINK)
    add(LitTxt(F.S2_PLANT[1], x - 1830 + tw(F.S2_PLANT[0], 118, "stencil", 0.05) + 45, y + 735, 80, tC, t_now,
               font="condb", align="left", track=0.04, rgb=INK))
    t_hs = W(28, "Harpal")
    QX, QW = x - 330, 2160
    card(QX, y + 130, QW, 340, tC, t_hs - 0.05, F.S2_BUYER[0], [F.S2_BUYER[1], F.S2_BUYER[2] + " · " + F.S2_BUYER[3]],
         size=84, sub_size=104, sub_fonts=["condb", "condb"], sub_rgbs=[INK, INK])
    card(QX, y + 525, QW, 230, tC, t_rest - 0.05, F.S2_TODAY[0], [F.S2_TODAY[1] + " · " + F.S2_TODAY[2]],
         size=84, sub_size=84, sub_fonts=["condb"], sub_rgbs=[INK])
    add(LitTxt(F.SRC_ACP800 + " · " + F.SRC_PTI23, x + 1830, y + 735, 76, tC, t_hs, font="cond", align="right",
               track=0.04, rgb=FMUTE))
    ctx.frame(L(27) + 0.2, x, y, zoom=Z, strength=0.22, light=(x, y - 300))
    ctx.frame(W(27, "Gurgaon") - 0.3, x - 6, y + 2, zoom=Z + 0.004, strength=0.22, light=(x - 900, y + 200))
    ctx.frame(L(28) + 0.3, x - 10, y + 4, zoom=Z + 0.006, strength=0.22, light=(x + 700, y + 150))
    ctx.frame(L(29) + 0.2, x - 14, y + 6, zoom=Z + 0.008, strength=0.22, light=(x - 600, y + 400))
    ctx.frame(E(29) - 0.15, x - 18, y + 8, zoom=Z + 0.010, strength=0.22, light=(x - 600, y + 400))

    # ======================================================================== 2D · THE PRICE IN YEARS OF INCOME (lines 30-31)
    x, y = ctx.st(2, 3)
    tD = L(30) - 0.8
    sten(F.S2_INCOME_HEAD, x - 1830, y - 690, 112, tD, align="left")
    t83, t475, t15 = W(30, "nineteen"), W(30, "forty"), W(30, "fifteen")
    add(Tag(x - 1050, y - 640, 760, 700, tD, [("PRICE PAID", 86, "condb", MUTE), (F.S2_YEAR83, 104, "stencil", INK),
                                             (F.B_PRICE, 170, "fig", FIRE), ("(AUTOCAR)", 80, "condb", MUTE)],
            rot=-4.0, drop_len=110, rows_lit=[None, t83 - 0.05, t475 - 0.05, t475 - 0.05], lit_t=t475 - 0.05))
    CW, CP = 150.0, 190.0
    cx0 = x - 1830 + CW / 2
    row = add(CalendarRow(cx0, y + 330, F.S2_CAL_N[0], tD, fill_t=t15 - 0.35, w=CW, h=190, pitch=CP, stagger=0.035))
    add(Bracket(cx0 - CW / 2, row.end_x(), y + 200, t15 - 0.02, tick=40, width=14))
    txt(F.S2_CAL_UNIT, x - 1830, y + 545, 84, tD, rgb=INK)
    land(x + 1830, y - 55, 230, F.INCOME_YEARS_S, t15 - 0.02, tD, align="right")
    add(Ping(x + 1400, y - 140, t15 + 0.05, r=240))
    txt(F.S2_INCOME_SUM + " · " + F.COMPUTED, x + 1830, y + 50, 84, t15 - 0.02, rgb=INK, align="right")
    txt(F.SRC_WB, x + 1830, y + 135, 78, tD, font="cond", align="right")
    t_bo = W(31, "better")
    card(x + 300, y - 470, 1530, 320, tD, t_bo - 0.05, F.S2_READ[0], [F.S2_READ[1], F.S2_READ[2]], size=84, sub_size=86,
         sub_fonts=["condb", "cond"], sub_rgbs=[INK, INK], title_rgb=MUTE)
    # the camera arrives pushed in on the price tag, then pulls back to reveal the row as the calendars drop
    ctx.frame(L(30) + 0.3, x - 1100, y - 295, zoom=1.50, strength=0.24, light=(x - 1050, y - 150))
    ctx.frame(t15 - 1.05, x - 1092, y - 291, zoom=1.51, strength=0.24, light=(x - 1050, y - 150))
    ctx.frame(t15 + 0.15, x, y, zoom=Z, strength=0.22, light=(x, y + 100))
    ctx.frame(E(30) - 0.05, x - 6, y + 2, zoom=Z + 0.004, strength=0.22, light=(x, y + 100))
    hold(L(31) + 0.05, E(31) - 0.15, x - 8, y + 4, z=Z + 0.006, dz=0.004, light=(x + 1000, y - 300))

    # ======================================================================== 2E · THE CHEAPEST MARUTI (line 32)
    x, y = ctx.st(2, 4)
    tE = L(32) - 0.8
    sten(F.S2_ALTO_HEAD, x - 1830, y - 690, 112, tE, align="left")
    t_ch, t_yr = W(32, "cheapest"), W(32, "year")
    add(Tag(x + 1400, y - 735, 800, 620, tE, [(F.S2_ALTO_TAG[0], 92, "condb", INK), (F.S2_ALTO_TAG[1], 120, "fig", FIRE),
                                             (F.S2_ALTO_TAG[2], 80, "condb", MUTE), (F.S2_ALTO_TAG[3], 90, "stencil", INK)],
            rot=4.0, drop_len=100, lit_t=t_ch - 0.05))
    txt(F.S2_ALTO_SRC, x + 1830, y + 70, 78, tE, font="cond", align="right")
    txt(F.S2_SAME_SCALE, x - 1830, y - 545, 84, tE, rgb=INK)
    txt(F.S2_CARS_DIFFER, x - 1830, y - 455, 80, tE)
    txt(F.SRC_WB, x - 1830, y - 370, 78, tE, font="cond")
    # the 1983 row (as in 2D) and, on the same scale, the 2025 row
    cx0 = x - 1830 + CW / 2
    txt(F.S2_ROW83, x - 1830, y + 60, 88, tE, rgb=INK)
    r83 = add(CalendarRow(cx0, y + 210, F.S2_CAL_N[0], tE, fill_t=tE + 0.1, w=CW, h=190, pitch=CP, stagger=0.0, sfx=False))
    txt(F.INCOME_YEARS_S, r83.end_x() + 60, y + 240, 92, tE, rgb=INK)
    txt(F.S2_ROW25, x - 1830, y + 395, 88, tE, rgb=INK)
    r25 = add(CalendarRow(cx0, y + 545, F.S2_CAL_N[1], tE, fill_t=t_yr - 0.25, w=CW, h=190, pitch=CP, stagger=0.08))
    gx = r25.end_x() + 160
    land(gx, y + 610, 200, F.ALTO_YEARS_S, t_yr - 0.1, tE)
    txt(F.S2_ALTO_SUM + " · " + F.COMPUTED, gx + tw(F.ALTO_YEARS_S, 200, "fig", 0.02) + 80, y + 600, 84, t_yr - 0.1, rgb=INK)
    add(Ping(gx + 300, y + 545, t_yr, r=220))
    hold(L(32) + 0.3, E(32) - 0.15, x, y, light=(x - 300, y + 250))

    # ======================================================================== 2F · THE TEST (line 33)
    x, y = ctx.st(2, 5)
    tF = L(33) - 0.8
    sten(F.S2_TEST[0], x - 1830, y - 690, 118, tF, align="left")
    t_book, t_seen = W(33, "book"), W(33, "seen")
    add(CoveredCar(x - 1080, y + 130, 1120, tF, "A", lit_t=W(33, "never") - 0.1, rot=0.0))
    sten(F.S2_TEST[1], x + 1830, y - 560, 112, tF, align="right")
    sten(F.S2_TEST[2], x + 1830, y - 430, 112, tF, align="right", rgb=FIRE)
    lane = [(x + 1750, y - 260), (x + 1350, y - 260), (x + 950, y - 260), (x + 550, y - 260), (x + 150, y - 260)]
    lane2 = [(x + 150, y + 250), (x + 550, y + 250), (x + 950, y + 250), (x + 1350, y + 250), (x + 1750, y + 250)]
    add(Stanchions(lane, tF, stagger=0.05))
    add(Stanchions(lane2, tF + 0.1, stagger=0.05))
    sten(F.S2_LANE, x + 950, y + 50, 130, tF, lit_t=t_book - 0.05, ghost=True, rgb=FINK)
    q = F.LOOPS[0]
    card(x + 250, y + 570, 1580, 350, tF, W(33, "never") - 0.1, q[0], [q[1] + " · " + q[2], q[3]], size=88, sub_size=88,
         sub_fonts=["condb", "cond"], sub_rgbs=[INK, FIRE_DK])
    for k in range(3):                                   # chalk chevrons pointing LEFT (the way the queue would go)
        ax = x + 500 + k * 420
        add(Arrow((ax + 200, y - 100), (ax, y - 100), tF + 0.2 + 0.08 * k, dur=0.3, width=12, head=60, rgb=(250, 250, 246)))
    sten(F.S2_NEXT, x - 1830, y + 700, 104, tF, lit_t=t_seen - 0.1, align="left", rgb=FIRE)
    add(Arrow((x - 1300, y + 590), (x - 1820, y + 590), E(33) - 0.05, dur=0.4, width=16, head=70, rgb=FIRE))
    hold(L(33) + 0.3, E(33) - 0.15, x, y, light=(x - 300, y + 50))
    add(Veil(ctx.board, x - 2000, y - 900, x + 2000, y + 840, E(33) + 0.1, strength=0.30))
