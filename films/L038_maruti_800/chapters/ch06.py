"""Chapter VI · THE END OF THE CAR, AND THE LESSON (lines 75-94; row 6, y = 15,000, running LEFT; stations 6A..6F at
x = 27,000 ... 0).

6A (75-76) 2010 · LOSING POPULARITY: Autocar India's own sentence (13 Feb 2010) typed on a RECREATION card on "Autocar",
           "rising buyer aspirations" marked on "aspirations" and "the Alto" on "Alto"; the 800 parked, the ALTO (its sibling)
           rolls up off the belt on "sibling", a firebrick arrow BUYERS from one to the other on "pulling"; line 76: the tag
           THE 800 / NOT UPGRADED / FOR BS IV NORMS swings lit on "upgrade", BS IV EMISSION NORMS · APRIL 2010 ONWARD on
           "April"; 13 city tiles (an ILLUSTRATION, not a map): their little cars drive out on "left", 13 BIG CITIES lands on
           "thirteen" (Autocar India 2010; PTI 2023).
6B (77-79) THE LAST 800 (chapter VI's revealing move): the camera ARRIVES PUSHED IN low on the line: the courier parked on
           the belt under a manila tag that mirrors 1B's first-delivery tag: THE LAST 800 / SAT 18 JAN 2014 on "eighteenth" /
           GURGAON PLANT on "Gurgaon" / 'FIREBRICK RED' on "Firebrick" / TO SHILLONG · A DEALERSHIP on "Shillong"; C. V.
           Raman's words typed on a RECREATION card on "last"; on "Firebrick" the courier takes firebrick paint and the line
           winds down to a stop (the belt stays stopped to the end); the camera PULLS BACK (the tag and the card clear) to the
           800's whole run on 1A's scale: 73 trays (2,920 shapes) lit on "twenty-nine lakh" with 29.2 LAKH, ≈ 2.4 LAKH
           EXPORTED on "two point four"; beside it one year of FY2025-26 sales, 60.6 trays, lit on "sales" (line 79) with
           24,22,713; = LESS THAN 15 MONTHS on "fifteen" (COMPUTED: ≈ 14.5).
6C (80-81) WHY STOP MAKING IT?: Puneet Dhawan's words to AFP (2014) typed on "Buyers" ("a more modern car" marked on
           "modern"); just-auto's words (2014) typed on "rules" ("re-engineering" marked on "re-engineering"); QUESTION C
           answered (line 80 asks it: "Why stop?"): a NEW covered car C, its tag lit on "Why", is uncovered as line 81 begins and
           ringed on "outgrown", the card QUESTION C / ANSWER: THE COMPANY OUTGREW IT / BUYERS · NEW NORMS · COST lit there.
           1C's three cars stay covered.
6D (82-84) MARUTI SUZUKI NOW · DATED: 1A's 60.6 trays again, lit with 24,22,713 on "twenty-four" (FY2025-26, results 28 Apr
           2026); NET SALES ≈ ₹1.74 LAKH CRORE on "one", NET PROFIT ≈ ₹14,445 CRORE on "fourteen"; the quarter to Sep 2026: A
           RECORD on "record", 6,96,654 and 17.4 trays on "six lakh"; two steel bars on one scale (net profit, quarter to Sep,
           2025 and 2026): the 2026 bar fills to 73.1 % on "profit", the missing part hatched and −26.9% on "twenty-six point
           nine", with the company's own reason. The frame-fixed honesty line (top right) shows from 6D to the end of 6E.
6E (85-86) ONE DAY'S MARKET VALUE (shown ONCE): a split-flap board: '?' in every cell until "four", then ≈ ₹4.08 LAKH CRORE;
           AS OF 29 DEC 2026 · COMPUTED FROM THE NSE CLOSE with the arithmetic (₹12,963 × 31,44,02,574 shares) and sources;
           FOR EDUCATION ONLY · NOT INVESTMENT ADVICE painted in the world, PAST RESULTS DON'T GUARANTEE FUTURE RETURNS lit on
           "Past" (re-worded: the CARE wording would type line 86).
6F (87-94) WHAT TO TAKE AWAY: four lesson strips, each an object from the film beside a manila card lit on its line: SIZE IT
           TO THE NEED (2A's car with four seats), BORROW KNOW-HOW (2B's engine crate), BUILD LOCAL SUPPLIERS (4D's coin tray, 91
           of 100), RUNNING COST COUNTS (a tray with a price tag, a fuel can and a spanner); line 92: Bhargava's line is spoken,
           not typed: a bracket under the four and his source only, the first lesson ringed on "needs"; THE LIMITS: four
           floor-painted caution panels lit on their words (PROTECTED MARKET · GOVERNMENT OWNER · TAX CONCESSIONS, REPORTED
           with Sorabjee's words, his view, 2013 · TIMING); SURVIVORSHIP on "survivor's": another "people's car", later: big
           bookings, then it failed (no name, no numbers; one small car under a dust cover that stays covered); the firebrick
           arrow out LEFT; last key E(94) - 0.15. Then the finale (chapters/finale.py) turns onto U6 and lifts off.
Facts from ctx.F only (facts.py: the FILM, STAGE-2, STAGE-3 and STAGE-4 BLOCKS); every figure lands at once on its word.
"""
import kit

import items as IT
from items import (FINK, FIRE, FIRE_DK, FIRE_LT, FMUTE, INK, MUTE, Arrow, Bracket, CarTop, CautionPanel, CityTiles, CoinTray,
                   CoveredCar, EngineCrate, FlapBoard, JobCard, LitTxt, Ping, ProfitBars, QuoteCard, Ring, RollCar, RunCost,
                   SeatCar, Stencil, Tag, TrayYard, Veil, belt_y, wind_down, wrap_words)


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    res = doc.res()
    Z = 0.9105
    TK, PITCH = 21.0, (128.0, 134.0)                         # 1A's tray scale (token 21, pitch 128 x 134)
    BY = belt_y(6)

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

    def quote(x, y_top, w, t_in, lit_t, q, header, source, size=76, hi=(), type_dur=0.6, t_out=None):
        """a typed quote card whose FACE TOP is at y_top; hi = [(word in the line, t)]; returns (card, face bottom)"""
        lines = wrap_words(res, "“" + q + "”", size, w - 120, "mono", 0.0)
        on_head = (kit.text_width(res, header, 76, "monob", 0.02) + kit.text_width(res, "RECREATION", 76, "condb", 0.08)
                   + 80 < w - 110) if header else False
        h = 60 + (116 if header else 0) + len(lines) * size * 1.32 + (110 if source else 0) + 70 + (0 if on_head else 80)
        hh = [(next(i for i, s_ in enumerate(lines) if wd in s_), t_) for (wd, t_) in hi]
        c_ = add(QuoteCard(x, y_top + h / 2, w, h, t_in, lit_t, q, header=header, source=source, size=size, hi=hh,
                           type_dur=type_dur, t_out=t_out))
        return c_, y_top + h

    # ======================================================================== 6A · 2010: LOSING POPULARITY (lines 75-76)
    x, y = ctx.st(6, 0)
    tA = L(75) - 0.8
    sten(F.S6A_HEAD, x - 1830, y - 690, 118, tA, align="left")
    t_aut, t_asp, t_sib, t_alto, t_pull = W(75, "Autocar"), W(75, "aspirations"), W(75, "sibling"), W(75, "Alto"), W(75, "pulling")
    t_upg, t_apr, t_left, t13 = W(76, "upgrade"), W(76, "April"), W(76, "left"), W(76, "thirteen")
    quote(x - 1830, y - 600, 1600, tA, t_aut - 0.05, F.S6A_Q, F.S6A_Q_HEAD, F.SRC_ACI10, size=76,
          hi=[("aspirations", t_asp), ("Alto", t_alto)], type_dur=1.2)
    cy_ = y + 430
    add(CarTop(x - 1520, cy_, 560, tA, rot=180.0))
    add(RollCar(x - 640, cy_, 640, t_sib - 0.1, frm=(x - 640, BY), dur=0.9, rot=180.0))
    txt(F.S6A_CARS[0], x - 1520, y + 650, 84, tA, rgb=INK, align="center")
    txt(F.S6A_CARS[1], x - 640, y + 650, 84, t_sib + 0.3, rgb=INK, align="center")
    add(Arrow((x - 1225, cy_ + 10), (x - 975, cy_ + 10), t_pull - 0.05, dur=0.35, width=14, head=60, rgb=FIRE))
    txt(F.S6A_BUYERS, x - 1100, cy_ - 60, 76, t_pull - 0.05, rgb=FIRE_DK, align="center")
    txt(F.DRAWN_CAR, x - 1830, y + 728, 76, tA, font="cond")
    # line 76: the 800 not upgraded; BS IV from April 2010; 13 big cities (an illustration)
    add(Tag(x + 330, y - 690, 860, 560, tA, [(F.S6A_TAG[0], 92, "condb", MUTE), (F.S6A_TAG[1], 124, "stencil", FIRE),
                                             (F.S6A_TAG[2], 90, "condb", INK)], lit_t=t_upg - 0.05, rot=-4.0, drop_len=90))
    tiles = add(CityTiles(x + 880, y - 470, F.S6A_CITY_N, tA, leave_t=t_left - 0.1, cols=5, p=215.0, s=180.0))
    l_, t_, r_, b_ = tiles.span()
    add(Stencil(F.S6A_CITIES[0], x + 790, b_ + 165, 124, t13 - 0.03, lit_t=t13 - 0.03, rgb=FIRE, align="left"))
    add(kit.Txt(F.S6A_CITIES[1], x + 790, b_ + 260, 80, t13 - 0.03, rgb=INK, font="condb", align="left", track=0.04))
    add(Ping((l_ + r_) / 2, (t_ + b_) / 2, t13 + 0.05, r=300))
    for k_, row_ in enumerate(F.S6A_NORMS.split(" · ")):
        sten(row_, x - 100, y + 80 + 110 * k_, 90, t_apr - 0.05, lit_t=t_apr - 0.05, align="left", rgb=INK)
    txt(F.S6A_TILES, x - 100, y + 420, 76, tA, font="cond")
    txt(F.S6A_SRC[0], x - 100, y + 520, 76, tA, font="cond")
    txt(F.S6A_SRC[1], x - 100, y + 610, 76, t13 - 0.03, font="cond")
    hold(L(75) + 0.40, t_aut + 0.6, x, y, light=(x - 1000, y - 200))
    ctx.frame(t_asp + 0.3, x - 4, y + 2, zoom=Z + 0.003, strength=0.22, light=(x - 1100, y + 50))
    ctx.frame(t_pull + 0.2, x - 6, y + 3, zoom=Z + 0.005, strength=0.22, light=(x - 1000, y + 300))
    ctx.frame(L(76) + 0.3, x - 9, y + 4, zoom=Z + 0.007, strength=0.22, light=(x + 700, y - 250))
    ctx.frame(t13 + 0.3, x - 12, y + 5, zoom=Z + 0.009, strength=0.22, light=(x + 900, y + 50))
    ctx.frame(E(76) - 0.1, x - 14, y + 6, zoom=Z + 0.010, strength=0.22, light=(x + 700, y + 200))

    # ======================================================================== 6B · THE LAST 800, THE WHOLE RUN (lines 77-79)
    x, y = ctx.st(6, 1)
    tB = L(77) - 0.8
    t18, t_last, t_gur, t_fire, t_shil = W(77, "eighteenth"), W(77, "last"), W(77, "Gurgaon"), W(77, "Firebrick"), W(77, "Shillong")
    t29, t24, t_exp = W(78, "twenty-nine"), W(78, "two point"), W(78, "exported")
    t15, t_sales = W(79, "fifteen"), W(79, "sales")
    # phase 1 (line 77), seen pushed in low: Raman's card, the tag, the courier on the belt; they clear at the pull-back
    t_clr = L(78) - 0.15
    xp, yp = x - 300, y + 460                                # the pushed frame's hero point (zoom 1.25; the belt ~77 % down)
    quote(x - 1680, y - 10, 1640, tB, t_last - 0.05, F.RAMAN_Q, F.S6B_RAMAN_HEAD, F.S6B_RAMAN_SRC, size=76,
          hi=[("stopped", t_fire + 0.1)], type_dur=1.1, t_out=t_clr)
    tg = F.S6B_TAG
    add(Tag(x + 600, y - 110, 900, 835, tB, [(tg[0], 84, "condb", MUTE), (tg[1], 120, "stencil", INK), (tg[2], 80, "condb", MUTE),
                                             (tg[3], 100, "stencil", FIRE), (tg[4], 100, "stencil", INK), (tg[5], 72, "condb", MUTE)],
            rows_lit=[None, t18 - 0.03, t_gur - 0.05, t_fire - 0.03, t_shil - 0.05, t_shil - 0.05], rot=3.0, drop_len=60,
            t_out=t_clr))
    IT.Courier.repaint = ((t_fire - 0.03, FIRE_LT),)          # the courier IS the last 800: it turns firebrick on its word
    wind_down(ctx.board, t_fire - 0.03, 1.8)                  # and the line slows to a stop (it stays stopped)
    ctx.s6_courier = (t_fire, x + 600)
    # phase 2 (lines 78-79): the whole run beside one year of today's sales, on 1A's scale
    tB2 = L(78) - 0.2
    sten(F.S6B_HEAD, x - 1830, y - 690, 118, tB, align="left")
    txt(F.S6B_UNIT, x + 1830, y - 690, 76, tB, font="cond", align="right")
    XA, XB, Y0 = x - 1830, x + 260, y - 200
    txt(F.S6B_MADE[1], XA, y - 560, 88, tB, rgb=INK)
    land(XA, y - 300, 190, F.S6B_MADE[0], t29 - 0.03, tB2)
    add(kit.Txt(F.S6B_TRAYS_S, XA + 840, y - 400, 84, t29 - 0.03, rgb=INK, font="condb", align="left", track=0.04))
    txt(F.S6B_SPAN, XA + 840, y - 310, 78, tB2, font="cond")
    yA = add(TrayYard(XA + 61, Y0, F.S6B_TRAYS, tB2, cols=12, pitch=PITCH, token=TK, lit=[(0, F.S6B_TRAYS - 1, t29 - 0.05, 0.8)]))
    add(Stencil(F.S6B_SPLIT[1], XA + 200, Y0 + 6 * PITCH[1] + 40, 96, t24 - 0.03, lit_t=t24 - 0.03, rgb=FIRE, align="left"))
    add(kit.Txt(F.S6B_SPLIT[0] + " · " + F.SRC_PTI23, XA, y + 728, 76, t29 - 0.03, rgb=FMUTE, font="cond", align="left", track=0.03))
    txt(F.S6B_YEAR[0], XB, y - 560, 88, tB, rgb=INK)
    land(XB, y - 300, 190, F.S6B_YEAR[1], t_sales - 0.03, tB2, rgb=FINK)
    add(kit.Txt(F.S6B_YEAR[2], XB + 840, y - 400, 84, t_sales - 0.03, rgb=INK, font="condb", align="left", track=0.04))
    add(TrayYard(XB + 61, Y0, F.TRAYS_FY26, tB2, cols=12, pitch=PITCH, token=TK, lit=[(0, 60, t_sales - 0.05, 0.8)]))
    add(kit.Txt(F.SRC_FY26[16:], XB + 200, Y0 + 5 * PITCH[1] + 26, 76, t_sales - 0.03, rgb=FMUTE, font="cond", align="left",
                track=0.03))
    add(Stencil(F.S6B_MONTHS_ROWS[0], XB, y + 645, 110, t15 - 0.03, lit_t=t15 - 0.03, rgb=FIRE, align="left"))
    add(kit.Txt(F.S6B_MONTHS_ROWS[1], XB, y + 728, 72, t15 - 0.03, rgb=INK, font="condb", align="left", track=0.03))
    la, ta_, ra, ba = yA.span()
    add(Ping(XA + 400, y - 360, t29 + 0.05, r=240))
    # camera: arrives pushed in low (the belt at about 70 % down), holds line 77, pulls back to the whole station for 78-79
    ctx.cam(L(77) + 0.35, xp, yp, 1.25, 0.0, radius=1800, strength=0.26, at=0.42, ax=0.5, light=(x + 600, y + 400))
    ctx.cam(t_last + 0.2, xp - 4, yp + 2, 1.253, 0.0, radius=1800, strength=0.26, at=0.42, ax=0.5, light=(x - 860, y + 350))
    ctx.cam(t_fire + 0.1, xp - 8, yp + 4, 1.256, 0.0, radius=1800, strength=0.26, at=0.42, ax=0.5, light=(x + 600, y + 750))
    ctx.cam(E(77) - 0.1, xp - 12, yp + 6, 1.26, 0.0, radius=1800, strength=0.26, at=0.42, ax=0.5, light=(x + 600, y + 600))
    ctx.frame(L(78) + 0.45, x, y, zoom=Z, strength=0.22, light=(x - 1050, y + 100))
    ctx.frame(t_exp + 0.3, x - 6, y + 2, zoom=Z + 0.004, strength=0.22, light=(x - 1000, y + 200))
    ctx.frame(L(79) + 0.2, x - 10, y + 4, zoom=Z + 0.006, strength=0.22, light=(x + 1000, y + 100))
    ctx.frame(E(79) - 0.1, x - 14, y + 6, zoom=Z + 0.008, strength=0.22, light=(x + 800, y + 300))

    # ======================================================================== 6C · WHY STOP MAKING IT? QUESTION C (lines 80-81)
    x, y = ctx.st(6, 2)
    tC = L(80) - 0.8
    sten(F.S6C_HEAD, x - 1830, y - 690, 118, tC, align="left")
    t_why, t_buy, t_mod, t_rul, t_ren = W(80, "Why"), W(80, "Buyers"), W(80, "modern"), W(80, "rules"), W(80, "re-engineering")
    t_out81 = W(81, "outgrown")
    _, yb1 = quote(x - 1830, y - 600, 1980, tC, t_buy - 0.05, F.S6C_DHAWAN_Q, F.S6C_DHAWAN_HEAD, F.SRC_AFP14, size=80,
                   hi=[("modern", t_mod)], type_dur=0.9)
    quote(x - 1830, yb1 + 90, 1980, tC, t_rul - 0.05, F.S6C_JA_Q, F.S6C_JA_HEAD, F.SRC_JA14, size=80,
          hi=[("re-engineering", t_ren)], type_dur=0.7)
    ccx, ccy = x + 1080, y - 270
    add(CoveredCar(ccx, ccy, 900, tC, "C", lit_t=t_why - 0.05, uncover_t=L(81) - 0.05, rot=0.0))
    add(Ring(ccx, ccy, 600, t_out81 - 0.05, width=14, ry=320, dur=0.4))
    an = F.S6C_ANSWER
    card(x + 330, y + 340, 1500, 390, tC, t_out81 - 0.05, an[0], [an[1], an[2]], size=96, sub_size=96,
         sub_fonts=["condb", "condb"], sub_rgbs=[FIRE_DK, INK])
    hold(L(80) + 0.35, t_buy + 0.4, x, y, light=(x - 900, y - 300))
    ctx.frame(t_rul + 0.1, x - 6, y + 2, zoom=Z + 0.004, strength=0.22, light=(x - 900, y + 300))
    ctx.frame(L(81) + 0.15, x - 10, y + 4, zoom=Z + 0.007, strength=0.24, light=(ccx, ccy + 200))
    ctx.frame(E(81) - 0.1, x - 14, y + 6, zoom=Z + 0.009, strength=0.22, light=(x + 1000, y + 100))

    # ======================================================================== 6D · MARUTI SUZUKI NOW, DATED (lines 82-84)
    x, y = ctx.st(6, 3)
    tD = L(82) - 0.8
    sten(F.S6D_HEAD, x - 1830, y - 690, 118, tD, align="left")
    t_24, t_one, t_14 = W(82, "twenty-four"), W(83, "one"), W(83, "fourteen")
    t_rec, t_6l, t_prof, t_269 = W(84, "record"), W(84, "six lakh"), W(84, "profit"), W(84, "twenty-six", 1)
    fy = F.S6D_FY
    txt(fy[0], x - 1830, y - 560, 88, tD, rgb=INK)
    land(x - 1830, y - 300, 200, fy[1], t_24 - 0.03, tD)
    add(kit.Txt(fy[2], x - 1030, y - 360, 84, t_24 - 0.03, rgb=INK, font="condb", align="left", track=0.04))
    add(TrayYard(x - 1830 + 61, y - 150, F.TRAYS_FY26, tD, cols=12, pitch=PITCH, token=TK, lit=[(0, 60, t_24 - 0.05, 0.8)]))
    add(kit.Txt(fy[3][16:], x - 1830 + 200, y - 150 + 5 * PITCH[1] + 26, 76, t_24 - 0.03, rgb=FMUTE, font="cond", align="left",
                track=0.03))
    txt(F.S6B_UNIT, x - 1830, y + 690, 70, tD, font="cond")
    card(x + 0, y - 515, 880, 290, tD, t_one - 0.05, F.S6D_SALES[0], [F.S6D_SALES[1]], size=80, sub_size=110,
         sub_fonts=["stencil"], sub_rgbs=[FIRE_DK], title_rgb=MUTE)
    card(x + 950, y - 515, 880, 290, tD, t_14 - 0.05, F.S6D_PROFIT[0], [F.S6D_PROFIT[1]], size=80, sub_size=110,
         sub_fonts=["stencil"], sub_rgbs=[FIRE_DK], title_rgb=MUTE)
    q2 = F.S6D_Q2
    txt(q2[0], x, y - 310, 88, tD, rgb=INK)
    land(x, y - 140, 170, q2[1], t_6l - 0.03, tD)
    add(Stencil(q2[2], x + 700, y - 140, 110, t_rec - 0.03, lit_t=t_rec - 0.03, rgb=FIRE, align="left"))
    add(kit.Txt(q2[3], x + 800, y - 30 + PITCH[1] + 26, 80, t_6l - 0.03, rgb=INK, font="condb", align="left", track=0.04))
    add(TrayYard(x + 61, y - 30, F.Q2_TRAYS, tD, cols=12, pitch=PITCH, token=TK, lit=[(0, 17, t_6l - 0.05, 0.5)]))
    txt(F.S6D_BARS_TITLE, x, y + 230, 80, tD, rgb=INK)
    BX0, BL = x + 330, 900.0
    add(ProfitBars(BX0, y + 300, BL, tD, F.S6D_BAR_RATIO, t_prof - 0.05, cut_t=t_269 - 0.05, pitch=125.0, bh=84.0))
    txt(F.S6D_BARS[1], x, y + 330, 84, tD, rgb=INK)
    txt(F.S6D_BARS[2], x, y + 455, 84, tD, rgb=INK)
    land(BX0 + BL + 60, y + 470, 150, F.S6D_FALL, t_269 - 0.03, tD)
    add(kit.Txt(F.S6D_WHY_ROWS[0], x, y + 585, 78, t_269 - 0.03, rgb=INK, font="condb", align="left", track=0.03))
    add(kit.Txt(F.S6D_WHY_ROWS[1], x, y + 672, 78, t_269 - 0.03, rgb=INK, font="condb", align="left", track=0.03))
    txt(q2[4], x + 1830, y - 310, 76, tD, font="cond", align="right")
    ctx.disclaimer.t_in = L(82) - 0.5                       # the frame-fixed honesty line: 6D and 6E (the money stations)
    ctx.disclaimer.t_out = E(86) + 0.6
    hold(L(82) + 0.35, t_24 + 0.5, x, y, light=(x - 1000, y - 100))
    ctx.frame(L(83) + 0.2, x - 6, y + 2, zoom=Z + 0.004, strength=0.22, light=(x + 900, y - 500))
    ctx.frame(L(84) + 0.2, x - 9, y + 3, zoom=Z + 0.006, strength=0.22, light=(x + 800, y - 50))
    ctx.frame(t_prof + 0.1, x - 12, y + 5, zoom=Z + 0.008, strength=0.22, light=(x + 900, y + 400))
    ctx.frame(E(84) - 0.1, x - 14, y + 6, zoom=Z + 0.010, strength=0.22, light=(x + 900, y + 450))

    # ======================================================================== 6E · ONE DAY'S MARKET VALUE, ONCE (lines 85-86)
    x, y = ctx.st(6, 4)
    tE = L(85) - 0.8
    sten(F.S6E_HEAD, x - 1830, y - 690, 118, tE, align="left")
    t_408, t_past = W(85, "four"), W(86, "Past")
    add(FlapBoard(x, y - 290, F.S6E_FIG, tE, t_408 - 0.08, cw=168.0, ch=260.0, size=190.0, gap=14.0))
    add(kit.Txt(F.S6E_DATED, x, y + 20, 96, t_408 - 0.03, rgb=INK, font="condb", align="center", track=0.04))
    add(kit.Txt(F.S6E_CALC[0], x, y + 125, 84, t_408 - 0.03, rgb=INK, font="condb", align="center", track=0.04))
    add(kit.Txt(F.S6E_CALC[1], x, y + 215, 84, t_408 - 0.03, rgb=INK, font="condb", align="center", track=0.04))
    txt(F.SRC_NSE, x, y + 305, 78, tE, font="cond", align="center")
    sten(F.S6E_WORLD[0], x, y + 480, 100, tE, align="center", rgb=FINK)
    sten(F.S6E_WORLD[1], x, y + 630, 100, tE, lit_t=t_past - 0.05, ghost=True, align="center", rgb=FIRE)
    hold(L(85) + 0.35, t_408 - 0.3, x, y, light=(x, y - 250))
    ctx.frame(t_408 + 0.4, x - 6, y + 2, zoom=Z + 0.004, strength=0.22, light=(x, y - 100))
    ctx.frame(L(86) + 0.1, x - 10, y + 4, zoom=Z + 0.007, strength=0.22, light=(x, y + 350))
    ctx.frame(E(86) - 0.1, x - 14, y + 6, zoom=Z + 0.009, strength=0.22, light=(x, y + 400))

    # ======================================================================== 6F · WHAT TO TAKE AWAY, THE LIMITS (lines 87-94)
    x, y = ctx.st(6, 5)
    tF = L(87) - 0.8
    sten(F.S6F_HEAD, x - 1830, y - 690, 118, tF, align="left")
    t_sz, t_bor, t_bld, t_run = W(88, "Size"), W(89, "Borrow"), W(90, "Build"), W(91, "running")
    t_bh, t_need = W(92, "Bhargava"), W(92, "needs")
    t_lim, t_pro, t_gov, t_rep, t_tim = W(93, "limits"), W(93, "protected"), W(93, "government"), W(93, "reported"), W(93, "timing")
    t_sur, t_lat = W(94, "survivor"), W(94, "later")
    lt = [t_sz, t_bor, t_bld, t_run]
    ys = [y - 480 + 255 * k for k in range(4)]
    OX, CXL, CW = x - 1595, x - 1330, 1100
    add(SeatCar(OX, ys[0], 430, tF, seat_t=(t_sz + 0.05, t_sz + 0.15, t_sz + 0.25, t_sz + 0.35), rot=180.0))
    add(EngineCrate(OX, ys[1], 400, 220, tF, cyl_t=t_bor + 0.05, board_h=0.0))
    add(CoinTray(OX - 99, ys[2] - 99, 100, F.INPUTS_COINS, tF, t_bld + 0.05, cols=10, pitch=22.0, dur=0.6))
    add(RunCost(OX, ys[3], 420, 220, tF, lit_t=t_run + 0.05))
    for k in range(4):
        card(CXL, ys[k], CW, 240, tF, lt[k] - 0.05, F.S6F_LESSON_TITLE[k], [F.S6F_LESSONS[k]], size=80, sub_size=100,
             sub_fonts=["condb"], sub_rgbs=[INK], title_rgb=MUTE, clip=False)
    add(Bracket(x - 1830, x - 230, ys[3] + 175, t_bh - 0.05, tick=-40, width=12))
    add(kit.Txt(F.S6F_BHARGAVA, x - 1830, ys[3] + 270, 84, t_bh - 0.05, rgb=INK, font="condb", align="left", track=0.04))
    add(Ring(CXL + CW / 2 - 180, ys[0], 900, t_need - 0.05, width=12, ry=128, dur=0.4))
    txt(F.S6F_SUB, x - 1830, ys[3] + 365, 80, tF, font="condb")
    add(Arrow((x - 1250, y + 705), (x - 1820, y + 705), E(94) - 0.65, dur=0.4, width=16, head=70, rgb=FIRE))
    # the limits (right column): four caution panels lit on their words
    RX, RW = x - 100, 1130
    sten(F.S6F_LIMITS_HEAD, RX, y - 690, 118, tF, align="left")
    lim = F.S6F_LIMITS
    py_ = [y - 560, y - 420, y - 280, y + 20]
    for k_, (lt_, lb_) in enumerate(zip((t_pro, t_gov, t_rep, t_tim), lim)):
        add(CautionPanel(RX, py_[k_], RW, 130, tF, lt_ - 0.05, lb_, size=86))
    for k_, row_ in enumerate(F.S6F_TAX_NOTE):              # Sorabjee's words under the tax panel (his view, attributed)
        add(kit.Txt(row_, RX, py_[2] + 140 + 80 * k_, 70, t_rep - 0.05, rgb=INK if k_ == 0 else FMUTE,
                    font="condb" if k_ == 0 else "cond", align="left", track=0.03))
    # survivorship: another "people's car", later; a car under a dust cover that stays covered (no name, no numbers)
    sv = F.S6F_SURV
    sten(sv[0], RX, y + 260, 110, tF, lit_t=t_sur - 0.05, ghost=True, align="left", rgb=FIRE)
    add(kit.Txt(sv[1], RX, y + 375, 84, t_lat - 0.05, rgb=INK, font="condb", align="left", track=0.04))
    add(kit.Txt(sv[2], RX, y + 470, 84, t_lat - 0.05, rgb=INK, font="condb", align="left", track=0.04))
    add(CoveredCar(x + 1450, y + 400, 640, tF, "", lit_t=None, rot=0.0, sfx=False))
    # camera: the light moves with the lessons, then to the limits and survivorship
    hold(L(87) + 0.35, t_sz - 0.2, x, y, light=(x - 900, y - 600))
    ctx.frame(t_sz + 0.3, x - 2, y + 1, zoom=Z + 0.002, strength=0.24, light=(x - 900, ys[0]))
    ctx.frame(t_bor + 0.2, x - 3, y + 2, zoom=Z + 0.003, strength=0.24, light=(x - 900, ys[1]))
    ctx.frame(t_bld + 0.2, x - 4, y + 2, zoom=Z + 0.004, strength=0.24, light=(x - 900, ys[2]))
    ctx.frame(t_run + 0.3, x - 5, y + 3, zoom=Z + 0.005, strength=0.24, light=(x - 900, ys[3]))
    ctx.frame(t_bh + 0.3, x - 6, y + 3, zoom=Z + 0.006, strength=0.22, light=(x - 900, y - 50))
    ctx.frame(t_lim + 0.2, x - 8, y + 4, zoom=Z + 0.007, strength=0.22, light=(x + 850, y - 350))
    ctx.frame(t_tim + 0.4, x - 10, y + 5, zoom=Z + 0.008, strength=0.22, light=(x + 850, y - 200))
    ctx.frame(t_lat + 0.3, x - 12, y + 6, zoom=Z + 0.009, strength=0.22, light=(x + 850, y + 400))
    ctx.frame(E(94) - 0.15, x - 14, y + 7, zoom=Z + 0.010, strength=0.22, light=(x + 300, y + 200))
    add(Veil(ctx.board, x - 2000, y - 900, x + 2000, y + 840, E(94) + 0.1, strength=0.30))

    # ======================================================================== the courier (chapter VI places it itself)
    # As the scaffold does (it parks under each hold at the bay's far edge, a beat behind the camera), except in 6B: it waits
    # on the belt under the tag (it is the last 800) from before the camera arrives until the pull-back, then drives on.
    t_a6, t_b6 = ctx.t0(6) - 0.3, ctx.t1(6) + 0.4
    xc6 = ctx.st(6, 1)[0] + 600
    hold_a, hold_b = L(77) - 0.35, L(78) + 0.30
    for (t, cx_, cy_, z, r) in sorted(film.cam_keys):
        if t_a6 <= t <= t_b6 and not (hold_a - 0.25 <= t + 0.25 <= hold_b + 0.2):
            ctx.hops.append((t + 0.25, min(33000.0, max(-6000.0, cx_ - 1950.0)), BY, 180.0))
    ctx.hops += [(hold_a, xc6, BY, 180.0), (hold_b, xc6, BY, 180.0)]
    ctx.s6 = dict(t_fire=t_fire, courier_x=xc6)
