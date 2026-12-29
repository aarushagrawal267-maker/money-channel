"""Chapter 3  III · THE MIDDLE  (lines 40-56: the clearing corporation steps between buyer and seller, the guarantee fund
and what it does not cover, the overnight clock from Monday 9 pm to Tuesday 3:30 pm, T+1 as a picture, the shrinking
settlement cycle on 1A's scale, the US about sixteen months later, "where does it go at 3:30?").  Row 3 (y = 8,400),
travelled LEFT -> RIGHT: stations 3A..3F at x = 0, 5400 ... 27,000 (the dock is each tray's TOP-RIGHT corner: kept free).

Stations (ctx.st(3, k), k = 0..5 in visiting order):
    A k=0  lines 40-42  1B's card 3 again (CLEARING CORPORATION · NSE CLEARING, lit on "clearing"); the BUYER (YOU) and
                        SELLER cards face down, tied by 2B's orange string; on "N S E Clearing" a heavy steel block NSE
                        CLEARING is set down between them and the string is re-tied THROUGH it (the courier re-coded
                        CLEAR); BUYS FROM ALL SELLERS / SELLS TO ALL BUYERS light on their phrases; on "goes under" the
                        seller's card fades out of its dashed place, on "steps in" IF A SIDE FAILS: THE TRADE STILL SETTLES,
                        a tick on the buyer's string; NSE REVIEW 2000's 'stands as counter party for all trades'
    B k=1  lines 43-45  CORE SETTLEMENT GUARANTEE FUND · NSE CLEARING · ALL SEGMENTS · NOV 2026: a padlocked steel strongbox
                        unlocks and opens; inside, OVER ₹13,700 CRORE lands on "thirteen"; SETTLEMENT SAFETY ≠ INVESTMENT
                        SAFETY across the tray on "not"; a share price drawn falling on a paper card (ILLUSTRATION · NO REAL
                        COMPANY), the drop bracketed, NOT COVERED stamped on "cover"
    C k=2  lines 46-50  the overnight clock: 1D's clock drawing, big, with a MON / TUE day window; MONDAY (then TUESDAY);
                        the tray darkens for the night and relights by Tuesday morning; its hands sweep 3:30 PM -> 9:00 PM
                        on "nine that night" (MON 9:00 PM · PROVISIONAL OBLIGATIONS), the camera pushes in while they spin
                        through the night to 9:00 AM on "Tuesday", pulls back to TUE 9:00 AM · FINAL OBLIGATIONS; 10:30
                        (SELLER'S SHARES IN) and 3:30 PM (PAID INTO YOUR DEMAT · DIRECT FROM NSE CLEARING · SINCE 11 NOV
                        2024) land on their words; the courier re-coded T+1 on "paid"
    D k=3  line 51      T+1 = two tiers of 1A's unit, drawn bigger: MON (TRADE DAY) lit on "trade", TUE (+1 BUSINESS DAY) lit
                        on "business"; the small clock at TUE 3:30 PM · SHARES IN YOUR DEMAT · IF NEITHER IS A HOLIDAY
    E k=4  lines 52-54  INDIA'S SETTLEMENT CYCLE on 1A's EXACT scale (170 x 270 tiers, 14 px gap; ONE TIER = ONE DAY): 2000 ·
                        ABOUT 7–14 DAYS (7 tiers + 7 pale) as the reference; below, one row that shrinks on its words:
                        T+5 (2001) -> T+3 (2002) -> T+2 (2003) -> T+1 (27 JAN 2023, the last tier orange; PHASED IN FROM 25
                        FEB 2022), the dropped tiers left as pale ghosts; a year axis 2000-2023 at true scale whose
                        2003-2023 span is bracketed on "twenty years": 20 YEARS ON T+2 (COMPUTED)
    F k=5  lines 55-56  T+1 · INDIA, THEN THE US: a cloth tape at TRUE SCALE in days from 27 JAN 2023 to 28 MAY 2024 (month
                        ticks), bracketed: ≈ 16 MONTHS LATER on "sixteen" (COMPUTED · 487 DAYS · SEC · 21 MAY 2024);
                        Bloomberg's 'THE SECOND MARKET AFTER CHINA' as an attributed note (never "first"); 1D's clock at
                        3:30 and WHERE DOES IT GO AT 3:30? on "where"; the orange arrow out RIGHT; the tray sinks back
Every number comes from ctx.F (facts.py); facts land with Land / StepLabel ("?" until spoken); tiers are pictures of the
unit. Nothing is keyed after E(56) + 0.4; scene.py adds the turn (U3, J4) and builds the courier from ctx.hop().
"""
import kit
from kit import Txt

from items import (ACCENT, ACCENT_DEEP, DIMTXT, GHOST, INK, MUTE, Arrow, Bar, Bracket, Check, ClearBlock, ClockKeys,
                   FaceCard, InkStamp, LitTxt, Loop, MonthTape, NightVeil, Pins, Ping, Plate, PriceSketch, Ring, Rule,
                   StepLabel, StrongBox, TierRow, TierSteps, Twine, Veil)


def build(film, doc, ctx):
    L, E, W, F = ctx.L, ctx.E, ctx.W, ctx.F
    add, frame, note = ctx.add, ctx.frame, ctx.note
    res = doc.res()
    tw = lambda s_, size, font="cond", track=0.04: kit.text_width(res, s_, size, font, track)     # noqa: E731

    def hold(t_a, t_b, x, y, z0=0.885, z1=0.900, dx=10.0, light=None, mid=None):
        frame(t_a, x, y, zoom=z0, strength=0.24, light=light)
        for (tm, lm) in (mid or []):
            u = (tm - t_a) / (t_b - t_a)
            frame(tm, x + dx * u, y + 4 * u, zoom=z0 + (z1 - z0) * u, strength=0.24, light=lm)
        frame(t_b, x + dx, y + 4, zoom=z1, strength=0.24, light=light if not mid else mid[-1][1])

    def tag(text, x, y, t, size=96, rgb=ACCENT, align="left"):
        tg = kit.Tag(text, 0, 0, size, t, rgb=rgb, text_rgb=(255, 250, 244))
        tg.x = x + (tg.width(res) / 2 if align == "left" else -tg.width(res) / 2)
        tg.y = y
        return add(tg)

    def land(x, y, size, text, t, spin_from, font="fig", rgb=INK, align="left", **k):
        return add(ctx.Land(x, y, size, 0, t, fmt=lambda v, s_=text: s_, spin_from=spin_from, font=font, rgb=rgb,
                            align=align, track=0.0, **k))

    # ================================================================ A  the clearing corporation in the middle: lines 40-42
    ax, ay = ctx.st(3, 0)
    ta = L(40) - 0.6
    t_cc, t_ncl = W(40, "clearing"), W(40, "N S E", nth=1) + 0.15
    t_b2s, t_s2b = W(41, "buyer"), W(41, "seller", nth=1)
    t_under, t_steps, t_compl = W(42, "under"), W(42, "steps"), W(42, "completes")
    add(Plate(ax - 1000, ay - 590, 1500, 250, ta, t_cc, F.INSTITUTIONS[2], subs=[F.INST_SUB[2]], size=112, sub_size=84, num="3"))
    CY = ay - 40
    add(FaceCard(ax - 1400, CY, 560, 600, ta, F.BUYER_S, flip_t=ta - 1.0, back_label=F.BUYER_S + " · YOU", lit_t=t_s2b))
    add(FaceCard(ax + 1400, CY, 560, 600, ta + 0.05, F.SELLER_S, flip_t=ta - 1.0, back_label=F.SELLER_S, lit_t=t_b2s,
                 t_out=t_under))
    add(Loop(ax + 1120, CY - 300, ax + 1680, CY + 300, t_under + 0.15, dur=0.4, width=8, rgb=MUTE, dash=(30, 22),
             radii=(30, 30, 30, 30)))
    add(Twine((ax - 1110, CY), (ax + 1110, CY), ta, dur=0.01, sag=60, knot=True, t_out=t_ncl - 0.05, sfx=False))
    add(ClearBlock(ax, CY, 1000, 520, t_ncl, F.NCL_S, sub=F.NCL_SUB_S, lit=[(t_b2s, None)]))
    add(Twine((ax - 1110, CY), (ax - 510, CY), t_ncl + 0.35, dur=0.3, sag=24, knot=False))
    add(Twine((ax + 510, CY), (ax + 1110, CY), t_ncl + 0.50, dur=0.3, sag=24, knot=False, t_out=t_under))
    add(LitTxt(F.NOV_RIGHT_S, ax + 810, ay + 330, 90, ta, t_b2s, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, track=0.04))
    add(LitTxt(F.NOV_LEFT_S, ax - 810, ay + 330, 90, ta, t_s2b, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, track=0.04))
    add(Check(ax - 810, CY - 130, 150, t_compl, dur=0.3))
    add(LitTxt(F.FAIL_S, ax, ay + 480, 110, ta, t_steps, rgb=INK, dim_rgb=DIMTXT, track=0.04))
    note(F.NOV_QUOTE_S, ax, ay + 590, ta, size=84, rgb=INK)
    note(F.NOV_SRC_S, ax, ay + 680, ta, size=80)
    t_code = t_ncl + 0.45
    ctx.tags.append((t_code, "CLEAR"))
    add(Ping(*ctx.dock(3, 0), t_code, r=300, sfx=False))
    ctx.hop(3, 0, L(40) + 0.35)
    hold(L(40) + 0.45, E(42) - 0.05, ax, ay, light=(ax - 900, ay - 300),
         mid=[(t_ncl - 0.2, (ax, ay)), (t_under - 0.2, (ax + 600, ay + 100))])

    # ================================================================ B  the guarantee fund; not the price: lines 43-45
    bx, by = ctx.st(3, 1)
    tb = L(43) - 0.6
    t_unlock, t_open, t13 = W(43, "sits"), W(43, "guarantee"), W(43, "thirteen")
    t_trade, t_not = W(44, "trade"), W(44, "not")
    t_falls, t_cover = W(45, "falls"), W(45, "cover")
    add(Txt(F.SGF_NAME_S, bx - 1750, by - 700, 104, tb, rgb=INK, align="left", track=0.04))
    note(F.SGF_NOTE_S, bx - 1750, by - 600, tb, size=84, align="left")
    box = add(StrongBox(bx - 1000, by - 20, 1350, 760, tb, t_unlock, t_open, label="CORE SGF"))
    t_slip = t_open + 0.40
    add(Plate(bx - 1000, by - 20, 1080, 440, t_slip, t_trade, "", edge=True, sfx=False))
    add(Txt(F.SGF_OVER_S, bx - 1000, by - 110, 100, t_slip, rgb=MUTE, track=0.08))
    land(bx - 1000, by + 90, 150, F.SGF_FIG_S, t13, t_slip, rgb=ACCENT_DEEP, align="center")
    add(LitTxt(F.SAFETY_S, bx, by + 690, 140, tb, t_not, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, track=0.04))
    add(PriceSketch(bx + 850, by + 20, 1700, 760, tb, tb + 0.2, F.PRICE_PTS, F.PRICE_FALL_FROM, t_falls + 0.30, dur=0.5,
                    fall_draw=t_falls - 0.20))
    note(F.PRICE_NOTE_S, bx + 850, by + 365, tb, size=80)
    add(InkStamp(F.NOT_COVERED_S, bx + 700, by + 130, 110, t_cover, rot=-7))
    ctx.hop(3, 1, L(43) + 0.35)
    hold(L(43) + 0.45, E(45) - 0.05, bx, by, light=(bx - 900, by - 100),
         mid=[(t_not - 0.2, (bx, by + 300)), (t_falls - 0.3, (bx + 800, by))])

    # ================================================================ C  the overnight clock: lines 46-50
    cx, cy = ctx.st(3, 2)
    tc = L(46) - 0.6
    t_clock, t_9pm, t_tue, t_1030, t_330, t_paid = (W(46, "clock"), W(47, "nine"), W(48, "Tuesday"), W(49, "ten"),
                                                    W(50, "three"), W(50, "paid"))
    t_dawn = 189.2
    add(Txt(F.DAY_MON_S, cx - 1100, cy - 660, 140, tc, rgb=INK, font="sten", track=0.02, t_out=t_tue - 0.35))
    add(Txt(F.DAY_TUE_S, cx - 1100, cy - 660, 140, t_tue, rgb=ACCENT_DEEP, font="sten", track=0.02))
    note(F.NCL_SRC_S, cx - 600, cy - 700, tc, size=80, align="left")
    m0 = F.CLOCK_START_MIN
    m1, m2, m3, m4 = F.CLOCK_MIN
    add(ClockKeys(cx - 1100, cy + 60, 450, tc, [(tc, m0), (t_clock, m0), (t_9pm, m1), (t_dawn - 0.3, m1), (t_tue, m2),
                                                (t_1030 - 0.40, m2), (t_1030, m3), (t_330 - 0.55, m3), (t_330, m4)],
                  cue=(t_clock, t_330 - t_clock)))
    add(NightVeil(cx - 2300, cy - 1150, cx + 2300, cy + 1150, [(184.55, 0.0), (t_9pm, 0.42), (t_dawn, 0.42), (t_tue - 0.1, 0.0)]))
    RX = cx + 80
    rys = [cy - 290, cy + 10, cy + 310, cy + 580]
    lits = [t_9pm, t_tue, t_1030, t_330]
    for i, (tm, lab, sub) in enumerate(F.CLOCK_ROWS):
        land(RX, rys[i], 110, tm, lits[i], tc, rgb=ACCENT_DEEP)
        add(LitTxt(lab, RX + 680, rys[i], 96, tc, lits[i], rgb=INK, dim_rgb=DIMTXT, align="left", track=0.04))
        if sub:
            add(LitTxt(sub, RX, rys[i] + 92, 80, tc, lits[i], rgb=MUTE, dim_rgb=DIMTXT, align="left", track=0.05))
        if i < 3:
            add(Rule((RX, rys[i] + 105), (RX + 1640, rys[i] + 105), tc, dur=0.01, width=3, rgb=(170, 174, 178)))
    ctx.tags.append((t_paid, F.NOW_S))
    add(Ping(*ctx.dock(3, 2), t_paid, r=300, sfx=False))
    ctx.hop(3, 2, L(46) + 0.35)
    frame(L(46) + 0.45, cx, cy, zoom=0.885, strength=0.24, light=(cx - 800, cy))
    frame(187.35, cx + 3, cy + 1, zoom=0.889, strength=0.24, light=(cx + 700, cy - 300))
    ctx.cam(188.55, cx - 1100, cy + 60, 1.70, radius=1200, strength=0.22)
    ctx.cam(191.75, cx - 1100, cy + 56, 1.72, radius=1200, strength=0.22)
    frame(192.60, cx + 6, cy + 2, zoom=0.893, strength=0.24, light=(cx + 700, cy + 100))
    frame(E(50) - 0.05, cx + 10, cy + 4, zoom=0.90, strength=0.24, light=(cx + 700, cy + 450))

    # ================================================================ D  T+1 as a picture: line 51
    dx, dy = ctx.st(3, 3)
    td = L(51) - 0.6
    t_t1, t_trd, t_bus = W(51, "one"), W(51, "trade"), W(51, "business")
    tag(F.UNIT_DAY, dx - 1750, dy - 790, td, size=84)
    land(dx - 1700, dy + 130, 320, F.NOW_S, t_t1, td, rgb=ACCENT_DEEP)
    add(Txt("=", dx - 1120, dy + 80, 200, td, rgb=MUTE, track=0.0))
    TWD, THD, GAP = 340.0, 540.0, 260.0
    tx0 = dx - 950
    add(TierRow(tx0, dy + 10, 2, td, w=TWD, h=THD, gap=GAP, lit=[(0, 1, t_trd), (1, 2, t_bus)]))
    add(Txt("+", tx0 + TWD + GAP / 2, dy + 80, 200, td, rgb=MUTE, track=0.0))
    for k, (d_, sub, tl) in enumerate(((F.T1_DAY1_S, F.T1_DAY1_SUB, t_trd), (F.T1_DAY2_S, F.T1_DAY2_SUB, t_bus))):
        xc = tx0 + k * (TWD + GAP) + TWD / 2
        add(LitTxt(d_, xc, dy + 440, 120, td, tl, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, font="sten", track=0.02))
        add(LitTxt(sub, xc, dy + 545, 90, td, tl, rgb=INK, dim_rgb=DIMTXT, track=0.05))
    add(ClockKeys(dx + 480, dy + 10, 330, td, [(td, F.CLOCK_MIN[3])], days=("MON", "TUE"), lit_t=t_bus, sfx=False))
    add(Arrow((dx + 20, dy + 10), (dx + 125, dy + 10), t_bus, dur=0.25, width=12, head=34, rgb=ACCENT))
    land(dx + 900, dy - 40, 110, F.T1_PAY_S, t_bus, td, rgb=ACCENT_DEEP)
    add(LitTxt(F.T1_PAY_SUB, dx + 900, dy + 80, 90, td, t_bus, rgb=INK, dim_rgb=DIMTXT, align="left", track=0.05))
    note(F.HOLIDAY_S, dx + 900, dy + 180, td, size=80, align="left")
    ctx.hop(3, 3, L(51) + 0.35)
    hold(L(51) + 0.45, E(51) - 0.05, dx, dy, light=(dx - 700, dy))

    # ================================================================ E  the shrinking cycle on 1A's scale: lines 52-54
    ex, ey = ctx.st(3, 4)
    te = L(52) - 0.6
    t5, t3, t2 = W(52, "five"), W(52, "plus three"), W(52, "plus two")
    y01, y02, y03 = W(52, "two thousand one"), W(52, "two thousand two"), W(52, "two thousand three")
    t20, t_step, t1, t_jan = W(53, "twenty"), W(54, "Step"), W(54, "one"), W(54, "January")
    add(Txt(F.CYCLE_HEAD_S, ex - 1750, ey - 700, 110, te, rgb=INK, align="left", track=0.06))
    tag(F.UNIT_DAY, ex - 520, ey - 790, te, size=84)
    note(F.CYCLE_SRC_S, ex - 1750, ey - 600, te, size=80, align="left")
    TW, TH, TG = 170.0, 270.0, 14.0                         # 1A's tier, exactly
    add(TierRow(ex - 1750, ey - 260, F.THEN_LO, te, ghost=F.THEN_HI - F.THEN_LO, w=TW, h=TH, gap=TG, sfx=False))
    add(Txt(F.CYCLE_2000_S, ex + 880, ey - 250, 120, te, rgb=INK, align="left", track=0.0, font="fig"))
    add(Txt(F.THEN_S, ex + 880, ey - 160, 90, te, rgb=INK, align="left", track=0.04))
    note(F.CYCLE_2000_SUB, ex + 880, ey - 75, te, size=80, align="left")
    add(TierSteps(ex - 1750, ey + 150, 5, [(t5, 5), (t3, 3), (t2, 2), (t1, 1)], te, w=TW, h=TH, gap=TG, lit=(t1, 0, 1)))
    add(StepLabel(ex - 700, ey + 250, 230, [(t5, "T+5"), (t3, "T+3"), (t2, "T+2"), (t1, "T+1")], te, rgb=ACCENT_DEEP, spin="T+?"))
    # the year waits as a dim "????" from each step until its own year is spoken (stage 3: T+1 too, never "T+1 2003")
    add(StepLabel(ex - 290, ey + 250, 120, [(y01, "2001"), (t3, "????", DIMTXT), (y02, "2002"), (t2, "????", DIMTXT), (y03, "2003"),
                                            (t1, "????", DIMTXT), (t_jan, F.IN_T1_DATE)], te, rgb=INK, spin="????"))
    add(Txt(F.CYCLE_UNIT_SUB, ex - 700, ey + 345, 80, t5, rgb=MUTE, align="left", track=0.05))
    add(Txt(F.PHASED_S, ex + 380, ey + 250, 80, t_step, rgb=MUTE, align="left", track=0.05))
    yx = lambda yr: ex - 1700 + (yr - 2000) * 3400.0 / 23.0      # noqa: E731  (the year axis, true scale)
    YA = ey + 600
    add(Rule((yx(2000), YA), (yx(2023), YA), te, dur=0.01, width=6, rgb=(120, 126, 132)))
    for yr, tl in zip(F.AXIS_YEARS, (te, t5, t3, t2, t1)):
        add(Ring(yx(yr), YA, 16, te, width=8, rgb=GHOST, dur=0.01))
        add(Ring(yx(yr), YA, 12, tl, width=26, rgb=ACCENT, dur=0.01))
        if yr in (2000, 2003, 2023):
            note(str(yr), yx(yr), YA + 95, te, size=80)
    add(Bracket(yx(2003), yx(2023), YA - 70, t20, tick=45, dur=0.5))
    add(LitTxt(F.T2_YEARS_S, (yx(2003) + yx(2023)) / 2, YA - 115, 100, te, t20, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, track=0.05))
    add(LitTxt(F.T2_YEARS_NOTE, (yx(2003) + yx(2023)) / 2 + tw(F.T2_YEARS_S, 100, "cond", 0.05) / 2 + 60, YA - 115, 80, te,
               t20, rgb=MUTE, dim_rgb=DIMTXT, align="left", track=0.05))
    ctx.hop(3, 4, L(52) + 0.35)
    hold(L(52) + 0.45, E(54) - 0.05, ex, ey, light=(ex - 900, ey + 100),
         mid=[(t20 - 0.3, (ex + 200, ey + 450)), (t1 - 0.3, (ex - 800, ey + 200))])

    # ================================================================ F  the US, about 16 months later; where at 3:30?: lines 55-56
    fx, fy = ctx.st(3, 5)
    tf = L(55) - 0.6
    t_us, t_abt, t16, t_where, t_330b = W(55, "United"), W(55, "about"), W(55, "sixteen"), W(56, "where"), W(56, "three")
    add(Txt(F.US_HEAD_S, fx - 1750, fy - 700, 110, tf, rgb=INK, align="left", track=0.06))
    X0, X1, TY = fx - 1650, fx + 800, fy - 320
    add(MonthTape(X0, X1, TY, F.TAPE_DAYS, tf, F.TAPE_TICKS, F.TAPE_MARKS, h=110, dur=0.01))
    add(Pins(X0, TY - 85, 0.0, tf))
    add(Pins(X1, TY - 85, 0.0, tf))
    add(Txt(F.IN_T1_S, fx - 1700, fy - 80, 96, tf, rgb=INK, align="left", track=0.05))
    add(Txt(F.IN_T1_DATE, fx - 1700, fy + 20, 90, tf, rgb=MUTE, align="left", track=0.05))
    add(Txt(F.US_T1_LBL, X1, fy - 80, 96, tf, rgb=INK, track=0.05))
    land(X1, fy + 20, 90, F.US_T1_DATE, t_us, tf, font="cond", rgb=INK, align="center")
    add(Bracket(X0, X1, TY - 130, t_abt, tick=60, dur=0.5))
    land((X0 + X1) / 2, TY - 180, 130, F.US_LAG_S, t16, tf, rgb=ACCENT_DEEP, align="center")
    add(LitTxt(F.US_LAG_NOTE, (X0 + X1) / 2, fy + 135, 80, t16, t16, rgb=MUTE, dim_rgb=MUTE, track=0.05))   # 487 appears with the word
    note(F.BBG_Q_S, fx - 1750, fy + 330, tf, size=84, align="left", rgb=INK)
    note(F.BBG_SRC_S, fx - 1750, fy + 425, tf, size=80, align="left")
    add(ClockKeys(fx + 1380, fy + 380, 330, tf, [(tf, F.CLOCK_MIN[3])], lit_t=t_330b, sfx=False))
    add(LitTxt(F.WHERE_S, fx + 950, fy + 640, 130, tf, t_where, rgb=ACCENT_DEEP, dim_rgb=DIMTXT, align="right", track=0.04))
    ctx.hop(3, 5, L(55) + 0.35)
    hold(L(55) + 0.45, E(56) - 0.15, fx, fy, light=(fx - 400, fy - 200), mid=[(t_where - 0.2, (fx + 600, fy + 400))])
    add(Arrow((fx + 1820, fy - 600), (fx + 2650, fy - 600), E(56) - 0.05, dur=0.35, width=18, head=60, rgb=ACCENT))
    add(Veil(ctx.board, fx - 1950, fy - 900, fx + 1950, fy + 900, E(56) + 0.25, strength=0.30))
