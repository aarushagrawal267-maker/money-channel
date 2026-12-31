"""Chapter IV · THE SUPPLIERS (lines 48-59; row 4, y = 9,000, running LEFT; stations 4A..4F at x = 27,000 ... 0).

4A (48-49) ASSEMBLED FROM KITS: two pine kit crates ride up off the belt; CKD KIT / FROM: JAPAN / TO: GURGAON are stencilled on
           the first on "kits" / "Japan" / "Gurgaon" (Autocar Professional, 2022), the second's lid slides off on "assembled"
           (generic parts in straw); Bhargava's own words on the phased plan are typed on a RECREATION card on "phased" and the
           "93 percent" line is marked on "year by year" (his words, 2022: quoted, never charted); the plan's five year slats
           (1983-88) light in a wave on "year by year".
4B (50-51) THE PARTS MAKERS: three supplier bays send roller feeder lanes down to the main belt one by one on "parts makers",
           parts boxes riding them; IN MARUTI SUZUKI'S WORDS “SET UP AND NURTURED BY MARUTI SUZUKI” (13 Dec 2008) on "helped";
           BHARAT SEATS (1986) 14.81% on "Bharat", SKH METALS (1986) 37.03% on "Metals", JAY BHARAT MARUTI (1987) 29.28% on
           "partners": Maruti's stakes AS OF 31 MAR 2026 (annual report 2025-26). Names in plain type, no logos.
4C (52-53) THE SUPPLIER BASE (chapter IV's revealing move): the camera arrives pushed in on a pegboard: 225 pegs are hung on
           "two hundred" (≈ 225 · DEC 2008 · VENDORS; many listed companies, 2008); it pulls back as a second board twice as
           wide, on the SAME scale (1 peg = 1 supplier), takes 450 pegs on "four hundred" (450+ · FY2025-26 · TIER-I (DIRECT)).
4D (54-55) BOUGHT IN INDIA: a tray of 100 ₹1 coins; 91 turn brass on "ninety-one": 91.06% OF INPUTS BY VALUE, SOURCED DIRECTLY
           FROM WITHIN INDIA · FY2025-26, beside FY2024-25: 94.36% and the report's reason ("largely on account of EVs"); the
           2008 claim attributed to Maruti ("…became the foundation for global car companies as well") on "global", with an
           illustration: India's parts makers -> Maruti and other carmakers (generic shapes).
4E (56-57) COMPONENT EXPORTS: a steel container rides in; EXPORT is stamped on it on "export"; MORE THAN $20 BILLION A YEAR lands
           on "twenty" (INDIA'S WHOLE COMPONENT INDUSTRY · NOT MARUTI ALONE · Bhargava, 15 Dec 2023); SERVICE STATIONS BEYOND THE
           CITIES: service pins pop up between big-city circles on "service" (an ILLUSTRATION, not a map; 2022).
4F (58-59) MARKET SHARE · PASSENGER CARS: a vertical 0-100 % gauge; a firebrick dot lands at ≈ 83% on "eighty-three" (ABOUT
           1998 · "THREE YEARS AGO" IN WARD'S, MAY 2001: one labelled dot); three generic rival cars roll up on "rivals"; a car
           under a dust cover, tag B lit on "question" (QUESTION B); NEXT: V · CONTROL on "controls"; the arrow out LEFT.
Facts from ctx.F only (facts.py: the FILM, STAGE-2 and STAGE-3 BLOCKS); every figure lands at once on its word.
"""
import kit

from items import (FINK, FIRE, FIRE_DK, FMUTE, INK, MUTE, Arrow, Bracket, CarTop, CoinTray, Container, CoveredCar, Crate,
                   DateStrip, FeederLanes, JobCard, KitCrate, LitTxt, PegBoard, Ping, PinField, QuoteCard, Ring, RollCar,
                   RubberStamp, Rule, ShareGauge, Stencil, Veil, wrap_words)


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

    def lit(text, x, y, size, t_in, lit_t, rgb=INK, font="condb", align="left"):
        return add(LitTxt(text, x, y, size, t_in, lit_t, font=font, align=align, track=0.04, rgb=rgb))

    def land(x, y, size, text, t, spin_from, rgb=FIRE, align="left", font="fig"):
        return add(ctx.Land(x, y, size, 0, t, fmt=lambda v, s_=text: s_, spin_from=spin_from, align=align, rgb=rgb,
                            font=font, track=0.02, sfx=False))

    def tw(s, size, font="condb", track=0.04):
        return kit.text_width(res, s, size, font, track)

    def quote(x, y_top, w, t_in, lit_t, q, header, source, size=76, hi=(), type_dur=0.5):
        """a typed quote card whose FACE TOP is at y_top; hi = [(word in the line, t)]; returns (card, face bottom)"""
        lines = wrap_words(res, "“" + q + "”", size, w - 120, "mono", 0.0)
        on_head = (kit.text_width(res, header, 76, "monob", 0.02) + kit.text_width(res, "RECREATION", 76, "condb", 0.08)
                   + 80 < w - 110) if header else False
        h = 60 + (116 if header else 0) + len(lines) * size * 1.32 + (110 if source else 0) + 70 + (0 if on_head else 80)
        hh = [(next(i for i, s_ in enumerate(lines) if wd in s_), t_) for (wd, t_) in hi]
        c_ = add(QuoteCard(x, y_top + h / 2, w, h, t_in, lit_t, q, header=header, source=source, size=size, hi=hh,
                           type_dur=type_dur))
        return c_, y_top + h

    # ======================================================================== 4A · ASSEMBLED FROM KITS (lines 48-49)
    x, y = ctx.st(4, 0)
    tA = L(48) - 0.8
    sten(F.S4_KITS_HEAD, x - 1830, y - 690, 118, tA, align="left")
    t_kits, t_jp, t_gur, t_asm = W(48, "kits"), W(48, "Japan"), W(48, "Gurgaon"), W(48, "assembled")
    t_ph, t_yr = W(49, "phased"), W(49, "year")
    add(KitCrate(x - 1370, y - 160, 860, 600, L(48) - 0.55, [(F.S4_KIT_ROWS[0], 130, "stencil", t_kits - 0.05, FINK),
                                                            (F.S4_KIT_ROWS[1], 104, "stencil", t_jp - 0.05, FIRE),
                                                            (F.S4_KIT_ROWS[2], 104, "stencil", t_gur - 0.05, FINK)],
                 frm=(x - 800, y + 1065), dur=0.9))
    add(KitCrate(x - 440, y - 160, 860, 600, L(48) - 0.25, [], frm=(x + 100, y + 1065), dur=0.9, open_t=t_asm - 0.1))
    txt(F.S4_KIT_NOTE[0], x - 1830, y + 270, 88, tA, rgb=INK)
    txt(F.S4_KIT_NOTE[1], x - 1830, y + 360, 78, tA, font="cond")
    _, qb = quote(x + 200, y - 650, 1630, tA, t_ph - 0.15, "…" + F.S4_PHASED_Q, F.S4_PHASED_HEAD, F.S4_PHASED_SRC, size=76,
                  hi=[("93", t_yr)], type_dur=1.0)
    txt(F.S4_PHASED_NOTE, x + 200, qb + 110, 80, tA, rgb=INK)
    add(DateStrip(x - 1830, x + 1830, y + 620, tA, [(s_, "") for s_ in F.S4_PLAN_SLATS], wave=(t_yr - 0.1, 0.7), slat_h=110,
                  size=84))
    txt(F.S4_PLAN_PERIOD, x - 1830, y + 480, 84, tA, rgb=INK)
    hold(L(48) + 0.45, t_ph - 0.3, x, y, light=(x - 900, y - 150))
    ctx.frame(t_ph + 0.1, x - 6, y + 2, zoom=Z + 0.004, strength=0.22, light=(x + 1000, y - 250))
    ctx.frame(t_yr - 0.1, x - 10, y + 4, zoom=Z + 0.006, strength=0.22, light=(x + 400, y + 300))
    ctx.frame(E(49) - 0.1, x - 14, y + 6, zoom=Z + 0.008, strength=0.22, light=(x + 400, y + 300))

    # ======================================================================== 4B · THE PARTS MAKERS (lines 50-51)
    x, y = ctx.st(4, 1)
    tB = L(50) - 0.8
    sten(F.S4_MAKERS_HEAD, x - 1830, y - 690, 118, tB, align="left")
    t_parts, t_help = W(50, "Parts"), W(50, "helped")
    t_bs, t_skh, t_jbm = W(51, "Bharat"), W(51, "Metals"), W(51, "partners")
    card(x - 20, y - 560, 1850, 350, tB, t_help - 0.05, F.S4_NURTURE[0], [F.S4_NURTURE[1], F.S4_NURTURE[2]], size=84,
         sub_size=92, sub_fonts=["condb", "cond"], sub_rgbs=[INK, MUTE], title_rgb=MUTE)
    BP = 1230.0
    lanes = []
    lit_ts = [t_bs, t_skh - 0.05, t_jbm - 0.05]
    for i, ((name, inc, stake), tl) in enumerate(zip(F.S4_ASSOC, lit_ts)):
        bx = x + (i - 1) * BP
        bt, bb = y - 330, y + 110
        for (a_, b_) in (((bx - 540, bt), (bx + 540, bt)), ((bx + 540, bt), (bx + 540, bb)), ((bx - 540, bb), (bx - 540, bt))):
            add(Rule(a_, b_, tB, dur=0.01, width=12, rgb=ctx.OCHRE, dash=(60, 30)))
        lit(name, bx - 500, y - 230, 92, tB, tl - 0.05)
        add(kit.Txt(inc, bx - 500, y - 145, 78, tl - 0.05, rgb=FMUTE, font="condb", align="left", track=0.04))
        add(kit.Txt(F.S4_STAKE_HEAD[0], bx - 500, y - 50, 78, tl - 0.05, rgb=INK, font="condb", align="left", track=0.04))
        land(bx - 500, y + 85, 150, stake, tl, tB)
        lanes.append((bx, bb + 10, y + 1100, t_parts - 0.05 + 0.35 * i))
    add(FeederLanes(lanes, tB, width=170, speed=260, spacing=330))
    gx = x - BP / 2
    for k, s_ in enumerate(F.S4_STAKE_NOTE):
        add(kit.Txt(s_, gx, y + 260 + 90 * k, 88 if k == 0 else 78, t_bs - 0.05, rgb=INK if k == 0 else FMUTE,
                    font="condb" if k == 0 else "cond", align="center", track=0.04))
    for k, s_ in enumerate(F.S4_LANE_NOTE):
        txt(s_, x + BP / 2, y + 260 + 90 * k, 78, tB, font="cond", align="center")
    hold(L(50) + 0.4, t_help - 0.3, x, y, light=(x, y + 200))
    ctx.frame(t_help + 0.1, x - 6, y + 2, zoom=Z + 0.004, strength=0.22, light=(x + 900, y - 500))
    ctx.frame(L(51) + 0.6, x - 10, y + 4, zoom=Z + 0.006, strength=0.22, light=(x - 600, y - 100))
    ctx.frame(E(51) - 0.1, x - 14, y + 6, zoom=Z + 0.008, strength=0.22, light=(x + 300, y - 100))

    # ======================================================================== 4C · THE SUPPLIER BASE (lines 52-53)
    x, y = ctx.st(4, 2)
    tC = L(52) - 0.8
    sten(F.S4_BASE_HEAD, x - 1830, y - 690, 118, tC, align="left")
    t225, t_list, t450 = W(52, "two"), W(52, "listed"), W(53, "four")
    P = 44.0
    ax0, by0 = x - 1830 + P * 0.6, y - 30 + P * 0.6
    pa = add(PegBoard(ax0, by0, F.S4_PEGS[0], tC, cols=15, pitch=P, lit_t=t225 - 0.45, dur=0.9))
    bx0 = x - 1000 + P * 0.6
    add(PegBoard(bx0, by0, F.S4_PEGS[1], tC, cols=30, pitch=P, lit_t=t450 - 0.4, dur=1.0))
    land(x - 1830, y - 390, 180, F.S4_V08[0], t225, tC)
    lit(F.S4_V08[1], x - 1830, y - 290, 84, tC, t225)
    txt(F.S4_V08_SRC, x - 1830, y - 200, 78, tC, font="cond")
    add(kit.Txt(F.S4_LISTED, x - 1830, y - 105, 84, t_list - 0.05, rgb=INK, font="condb", align="left", track=0.04))
    add(ctx.Land(x - 1000, y - 390, 180, 0, t450, fmt=lambda v: F.S4_V26[0], align="left", rgb=FIRE, font="fig", track=0.02,
                 sfx=False))
    sten(F.S4_V26_YEAR, x - 1000 + tw(F.S4_V26[0], 180, "fig", 0.02) + 50, y - 390, 96, t450, lit_t=t450, align="left",
         rgb=FINK)
    add(kit.Txt(F.S4_V26[1], x - 1000, y - 290, 88, t450, rgb=INK, font="condb", align="left", track=0.04))
    RX = x + 480
    card(RX, y - 470, 1350, 250, tC, W(52, "Twenty") - 0.05, F.S4_CARD08[0], [F.S4_CARD08[2]], size=84, sub_size=84,
         sub_fonts=["cond"], sub_rgbs=[MUTE], title_rgb=MUTE)
    card(RX, y + 20, 1350, 250, tC, t450, F.S4_CARD26[0], [F.S4_CARD26[1]], size=84, sub_size=84, sub_fonts=["cond"],
         sub_rgbs=[MUTE], title_rgb=MUTE)
    sten(F.S4_PEG_UNIT[0], RX, y + 400, 104, tC, align="left", rgb=FINK)
    txt(F.S4_PEG_UNIT[1], RX, y + 505, 84, tC, rgb=INK)
    txt(F.S4_PEG_NOTE, RX, y + 595, 78, tC, font="cond")
    add(Ping(x - 1495, y + 305, t225 + 0.5, r=300))
    add(Ping(x - 335, y + 305, t450 + 0.6, r=360))
    # the camera arrives pushed in on the first board (the second's empty holes at the right), then pulls back to show both
    ctx.frame(L(52) + 0.35, x - 840, y - 60, zoom=1.50, strength=0.24, light=(x - 1450, y - 60))
    ctx.frame(E(52) - 0.15, x - 836, y - 58, zoom=1.505, strength=0.24, light=(x - 1450, y - 60))
    ctx.frame(t450 - 0.3, x, y, zoom=Z, strength=0.22, light=(x - 500, y))
    ctx.frame(E(53) - 0.1, x - 8, y + 4, zoom=Z + 0.006, strength=0.22, light=(x - 300, y))

    # ======================================================================== 4D · BOUGHT IN INDIA (lines 54-55)
    x, y = ctx.st(4, 3)
    tD = L(54) - 0.8
    sten(F.S4_COIN_HEAD, x - 1830, y - 690, 118, tD, align="left")
    t_hun, t91, t_base, t_glob = W(54, "hundred"), W(54, "ninety"), W(55, "base"), W(55, "global")
    CP = 76.0
    tray = add(CoinTray(x - 1830 + CP * 0.75, y - 470, F.S4_COINS[0], F.S4_COINS[1], tD, t91 - 0.4, cols=10, pitch=CP,
                        dur=0.85))
    l_, t_, r_, b_ = tray.span()
    add(Bracket(l_, r_, t_ - 40, t_hun - 0.05, tick=50, width=12))
    txt(F.S4_COIN_UNIT, x - 1830, y + 380, 84, tD, rgb=INK)
    MX = x - 880
    land(MX, y - 330, 230, F.INPUTS_S, t91 - 0.03, tD)
    add(Ping(MX + 350, y - 420, t91 + 0.05, r=280))
    txt(F.S4_INPUTS_SUB[0], MX, y - 215, 88, tD, rgb=INK)
    txt(F.S4_INPUTS_SUB[1], MX, y - 120, 88, tD, rgb=INK)
    txt(F.S4_INPUTS_SRC, MX, y - 30, 78, tD, font="cond")
    sten(F.S4_PREV, MX, y + 95, 96, tD, lit_t=t91 + 0.35, align="left", rgb=FINK)
    add(kit.Txt(F.S4_EV[0], MX, y + 190, 84, t91 + 0.35, rgb=INK, font="condb", align="left", track=0.04))
    add(kit.Txt(F.S4_EV[1], MX, y + 280, 84, t91 + 0.35, rgb=INK, font="condb", align="left", track=0.04))
    RX = x + 520
    card(RX, y - 470, 1310, 460, tD, t_glob - 0.05, F.S4_FOUND[0], [F.S4_FOUND[1], F.S4_FOUND[2], F.S4_FOUND[3]],
         size=84, sub_size=88, sub_fonts=["condb", "condb", "cond"], sub_rgbs=[INK, INK, MUTE], title_rgb=MUTE)
    txt(F.S4_FOUND_DIAG[3], RX, y - 150, 78, tD, font="cond")
    add(Crate(RX + 655, y + 20, 1000, 200, tD, [(F.S4_FOUND_DIAG[0], 84, "condb", None, FINK)], z=34))
    cars = [(RX + 230, (246, 242, 232)), (RX + 655, (176, 186, 196)), (RX + 1080, (206, 190, 160))]
    for k, (cxk, body) in enumerate(cars):
        add(CarTop(cxk, y + 450, 360, tD, rot=-90.0, body=body))
        ta = t_base - 0.05 if k == 0 else t_glob - 0.05 + 0.12 * (k - 1)
        add(Arrow((RX + 655 + (cxk - RX - 655) * 0.25, y + 130), (cxk, y + 255), ta, dur=0.35, width=12, head=50, rgb=FIRE))
    txt(F.S4_FOUND_DIAG[1], RX + 230, y + 720, 80, tD, rgb=INK, align="center")
    txt(F.S4_FOUND_DIAG[2], RX + 867, y + 720, 80, tD, rgb=INK, align="center")
    hold(L(54) + 0.35, t91 - 0.4, x, y, light=(x - 1300, y - 100))
    ctx.frame(t91 + 0.2, x - 6, y + 2, zoom=Z + 0.004, strength=0.22, light=(x - 700, y - 100))
    ctx.frame(L(55) + 0.4, x - 10, y + 4, zoom=Z + 0.006, strength=0.22, light=(x + 1100, y + 150))
    ctx.frame(E(55) - 0.1, x - 14, y + 6, zoom=Z + 0.008, strength=0.22, light=(x + 1100, y - 150))

    # ======================================================================== 4E · COMPONENT EXPORTS (lines 56-57)
    x, y = ctx.st(4, 4)
    tE = L(56) - 0.8
    sten(F.S4_EXP_HEAD, x - 1830, y - 690, 118, tE, align="left")
    t_exp, t20, t_srv, t_out = W(56, "export"), W(56, "twenty"), W(57, "service"), W(57, "outside")
    add(Container(x - 900, y - 290, 1800, 560, L(56) - 0.6, [(F.S4_BOX_ROWS[0], 120, "stencil", None, FINK)],
                  frm=(x - 300, y + 1065), dur=0.95, text_dy=-100))
    add(RubberStamp(x - 900, y - 120, t_exp - 0.05, [(F.S4_BOX_ROWS[1], 120)], w=600, h=190, rot=-5.0))
    land(x - 1830, y + 200, 170, F.S4_EXP_FIG, t20 - 0.03, tE)
    lit(F.S4_EXP_PER, x - 1830, y + 310, 92, tE, t20)
    lit(F.S4_EXP_SUB[0], x - 1830, y + 410, 88, tE, t20)
    lit(F.S4_EXP_SUB[1], x - 1830, y + 500, 88, tE, t20, rgb=FIRE)
    txt(F.S4_EXP_SRC, x - 1830, y + 595, 78, tE, font="cond")
    SX = x + 300
    sten(F.S4_SERVICE[0], SX, y - 560, 110, tE, lit_t=t_srv - 0.05, ghost=True, align="left", rgb=FINK)
    lit(F.S4_SERVICE[1] + " · " + F.S4_SERVICE[2], SX, y - 455, 88, tE, t_out - 0.05)
    txt(F.S4_SERVICE[3], SX, y - 370, 78, tE, font="cond")  # AUTOCAR PROFESSIONAL · 14 AUG 2022 (the interview)
    cities = [(x + 640, y - 90, 165), (x + 1480, y - 150, 130), (x + 1030, y + 290, 185), (x + 1650, y + 330, 115)]
    pins = [(x + 380, y - 230), (x + 900, y - 230), (x + 1200, y - 60), (x + 420, y + 120), (x + 1760, y - 30),
            (x + 700, y + 160), (x + 1300, y + 160), (x + 1150, y - 280), (x + 520, y + 360), (x + 1420, y + 430),
            (x + 1760, y + 140), (x + 820, y + 420), (x + 380, y - 20), (x + 1620, y - 300), (x + 1320, y - 250),
            (x + 990, y + 40)]
    add(PinField(cities, pins, tE, t_srv, dur=1.6))
    add(PinField([(SX + 50, y + 600, 45)], [], tE, t_srv))
    txt(F.S4_LEGEND[0], SX + 130, y + 628, 80, tE, rgb=INK)
    add(PinField([], [(SX + 760, y + 590)], tE, tE + 0.1))
    txt(F.S4_LEGEND[1], SX + 840, y + 628, 80, tE, rgb=INK)
    txt(F.S4_SERVICE_NOTE, SX, y + 725, 78, tE, font="cond")
    hold(L(56) + 0.35, t20 - 0.3, x, y, light=(x - 900, y))
    ctx.frame(t20 + 0.25, x - 6, y + 2, zoom=Z + 0.004, strength=0.22, light=(x - 800, y + 250))
    ctx.frame(L(57) + 0.2, x - 10, y + 4, zoom=Z + 0.006, strength=0.22, light=(x + 1000, y))
    ctx.frame(E(57) - 0.1, x - 14, y + 6, zoom=Z + 0.008, strength=0.22, light=(x + 1000, y))

    # ======================================================================== 4F · MARKET SHARE, AND A QUESTION (lines 58-59)
    x, y = ctx.st(4, 5)
    tF = L(58) - 0.8
    sten(F.S4_SHARE_HEAD, x - 1830, y - 690, 118, tF, align="left")
    t83, t_riv, t_q, t_ctl = W(58, "eighty"), W(59, "rivals"), W(59, "question"), W(59, "controls")
    gx = x + 620
    dot = F.S4_SHARE_DOT
    add(ShareGauge(gx, y - 470, y + 570, tF, dots=[(83.0, t83 - 0.03, [(dot[0], 170, "fig", FIRE), (dot[1], 96, "stencil", INK),
                                                                       (dot[2], 80, "condb", INK),
                                                                       (dot[3], 80, "cond", FMUTE)])]))
    txt(F.S4_SHARE_NOTE, gx - 200, y + 700, 78, tF, font="cond")
    add(Ping(gx, y + 570 - 0.83 * 1040, t83 + 0.05, r=200))
    for k, body in enumerate([(176, 186, 196), (206, 190, 160), (150, 160, 150)]):
        add(RollCar(x - 100, y - 400 + 300 * k, 520, t_riv - 0.55 + 0.18 * k, frm=(x - 100 + 700, y + 1065), dur=0.8,
                    rot=180.0, body=body))
    lit(F.S4_RIVALS[0], x - 360, y + 430, 92, tF, t_riv)
    txt(F.S4_RIVALS[1], x - 360, y + 520, 78, tF, font="cond")
    add(CoveredCar(x - 1150, y - 400, 900, tF, "B", lit_t=t_q - 0.1, rot=0.0))
    q = F.LOOPS[1]
    card(x - 1830, y + 200, 1300, 480, tF, t_q - 0.05, q[0], [q[1], q[2], q[3]], size=96, sub_size=88,
         sub_fonts=["condb", "condb", "cond"], sub_rgbs=[INK, INK, FIRE_DK])
    sten(F.S4_NEXT, x - 1830, y + 700, 104, tF, lit_t=t_ctl - 0.05, align="left", rgb=FIRE)
    add(Arrow((x - 1300, y + 590), (x - 1820, y + 590), E(59) - 0.05, dur=0.4, width=16, head=70, rgb=FIRE))
    hold(L(58) + 0.35, E(58) - 0.1, x, y, light=(x + 900, y - 150))
    ctx.frame(L(59) + 0.15, x - 6, y + 2, zoom=Z + 0.004, strength=0.22, light=(x - 300, y - 100))
    ctx.frame(t_q + 0.1, x - 10, y + 4, zoom=Z + 0.006, strength=0.22, light=(x - 1100, y - 50))
    ctx.frame(E(59) - 0.15, x - 14, y + 6, zoom=Z + 0.008, strength=0.22, light=(x - 1100, y + 150))
    add(Veil(ctx.board, x - 2000, y - 900, x + 2000, y + 840, E(59) + 0.1, strength=0.30))
