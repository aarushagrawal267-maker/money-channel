"""Chapter V · CONTROL (lines 60-74; row 5, y = 12,000, running RIGHT; stations 5A..5F at x = 0 ... 27,000).

5A (60-61) SUZUKI'S STAKE: 1F's share rack returns (same drawing, same scale: 100 % = 1,850 world px); the SIGNED · SAT 2 OCT
           1982 stamp slams again on "deal"; '?%' until the slider lands at 26% · 1982 on "twenty-six"; the dashed plan block of
           1982 (TO 40% WITHIN 5 YEARS) is filled on "forty" (40% · 1987), then 50% · 1992 on "fifty"; EQUAL PARTNERS ("a 50/50
           joint venture", Ward's) on "equal". Each step's label shows its own figure and its own year at once (never a value
           in between); the slider slides as a picture.
5B (62-64) A DISPUTE, THEN RIVALS: a sealed envelope: SEP 1997 on "ninety-seven", OVER AN APPOINTMENT on "dispute", ARBITRATION on
           "arbitration"; a SETTLED · JUN 1998 stamp on "settled" (no names, no blame; Suzuki's history); the vertical share
           gauge of 4F: ≈ 83% (about 1998) and 56.8% (2000) on "fifty-six", two labelled dots, PASSENGER CARS · WARD'S, never
           joined; Bhargava's words typed on a RECREATION card on "Bhargava", "low cost of ownership" marked on "low" and
           "access to dealers" on "access".
5C (65-66) CONTROL (chapter V's revealing move): the camera arrives pushed in on the rack at 50%; the 50 % line turns
           firebrick on "majority" (MAJORITY: OVER 50%) and the slider crosses it to 54.2% · MAY 2002 on "fifty-four"; it pulls
           back to the card RIGHTS ISSUE · MAY 2002 · ₹400 CRORE · THE GOVERNMENT RENOUNCED ITS RIGHTS (lit on "rights") and a
           swinging tag CONTROL PREMIUM ₹1,000 CRORE · PAID TO THE GOVERNMENT on "one thousand" (Suzuki, 16 May 2002; Economic
           Survey 2002-03).
5D (67-69) THE PUBLIC OFFER: a share certificate drawn in code (RECREATION; source words only): MARUTI UDYOG LIMITED · OFFER FOR
           SALE · JUNE 2003 (on "June") · FINAL OFFER PRICE · ₹125 A SHARE (on "one hundred"); 27.5% OF THE EQUITY (Economic
           Survey 2003-04) on "sold"; OVERSUBSCRIBED 10.68× stamped on "ten" (Business Today, 2006); no return figure; the tray
           of THE GOVERNMENT'S SHARES (one size: not to scale): the 2003 bundle leaves on "public", TWO TRANCHES on "two", the
           2006 bundle leaves on "rest" (UNI, 2007).
5E (70-71) THE LAST SHARES: the 2007 bundle leaves the tray on "went"; 10.27% · THU 10 MAY 2007 · ₹2,360 CRORE · TO 32 FINANCIAL
           INSTITUTIONS land on "ten" (UNI; Ward's); THE GOVERNMENT's plate is unbolted and slides off on "left" (GOVERNMENT
           EXITS); the name plate MARUTI UDYOG LIMITED is rolled over and stencilled MARUTI SUZUKI / INDIA LIMITED on "renamed"
           (2007).
5F (72-74) THE STAKE LADDER: the rack with every step: 58.53% · 31 MAR 2026 on "fifty-eight" (annual report 2025-26); QUESTION B
           answered: a NEW covered car B is uncovered on "step" and ringed on "agreement", the card ANSWER: IN AGREED STEPS
           (26% · 40% · 50% · 54.2%); a bracket ≈ 20 YEARS · OCT 1982 – MAY 2002 · COMPUTED on "twenty"; NEXT: VI · THE END OF
           THE CAR; the arrow out RIGHT; the station sinks back.
Facts from ctx.F only (facts.py: the FILM, STAGE-2 and STAGE-3 BLOCKS); every figure lands at once on its word. Only Suzuki's
ladder is drawn on the rack (never the government's path); "the government" only.
"""
import kit

from items import (FINK, FIRE, FIRE_DK, FMUTE, INK, MUTE, Arrow, Bracket, Bundles, Certificate, CoveredCar, Envelope, JobCard,
                   LitTxt, NamePlate, Ping, QuoteCard, Ring, RubberStamp, ShareGauge, Stencil, StepRack, Tag, Veil,
                   wrap_words)


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    res = doc.res()
    Z = 0.9105
    FMT = F.S5_FMT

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

    def lit(text, x, y, size, t_in, lit_t, rgb=INK, font="condb", align="left"):
        return add(LitTxt(text, x, y, size, t_in, lit_t, font=font, align=align, track=0.04, rgb=rgb))

    def land(x, y, size, text, t, spin_from, rgb=FIRE, align="left", font="fig"):
        return add(ctx.Land(x, y, size, 0, t, fmt=lambda v, s_=text: s_, spin_from=spin_from, align=align, rgb=rgb,
                            font=font, track=0.02, sfx=False))

    def fmt(p):
        return FMT[min(FMT, key=lambda v: abs(v - p))]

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

    marks_all = [(v, F.S5_MARK[v]) for v, _ in F.S5_STEPS]

    # ======================================================================== 5A · SUZUKI'S STAKE (lines 60-61)
    x, y = ctx.st(5, 0)
    tA = L(60) - 0.8
    sten(F.S5_RACK_HEAD, x - 1830, y - 690, 118, tA, align="left")
    txt(F.S5_RACK_TITLE, x - 1830, y - 575, 84, tA, rgb=INK)
    t_deal, t26, t40, t50, t_eq = W(60, "deal"), W(60, "twenty"), W(61, "forty"), W(61, "fifty"), W(61, "equal")
    add(RubberStamp(x + 1180, y - 150, t_deal - 0.05, [(F.F_SIGNED[0], 130), (F.F_SIGNED[1], 140)], w=1060, h=400, rot=-5.0))
    st = F.S5_STEPS
    add(StepRack(x - 1650, x + 200, y + 150, tA, keys=[(t26, st[0][0], st[0][1]), (t40, st[1][0], st[1][1]),
                                                       (t50, st[2][0], st[2][1])],
                 q_from=tA, marks=[(st[0][0], F.S5_MARK[st[0][0]], t26, 1), (st[1][0], F.S5_MARK[st[1][0]], t40, 1),
                                   (st[2][0], F.S5_MARK[st[2][0]], t50, 2)],
                 ghost4=(st[1][0], tA, t40, F.S5_GHOST), label_size=88, fig_size=240, year_size=120, fig_fmt=fmt))
    sten(F.S5_EQUAL[0], x + 650, y + 400, 120, tA, lit_t=t_eq - 0.05, ghost=True, align="left", rgb=FIRE)
    add(kit.Txt(F.S5_EQUAL[1], x + 650, y + 510, 88, t50 - 0.03, rgb=INK, font="condb", align="left", track=0.04))
    txt(F.S5_EQUAL[2], x + 650, y + 600, 78, tA, font="cond")
    txt(F.S5_RACK_SRC[0], x - 1830, y + 610, 78, t26 - 0.05, font="cond")
    txt(F.S5_RACK_SRC[1], x - 1830, y + 700, 78, t40 - 0.05, font="cond")
    hold(L(60) + 0.4, t26 - 0.2, x, y, light=(x + 300, y - 200))
    ctx.frame(t26 + 0.3, x + 4, y + 2, zoom=Z + 0.004, strength=0.22, light=(x - 900, y + 100))
    ctx.frame(t50 + 0.2, x + 8, y + 4, zoom=Z + 0.006, strength=0.22, light=(x - 300, y + 200))
    ctx.frame(E(61) - 0.15, x + 12, y + 6, zoom=Z + 0.008, strength=0.22, light=(x + 300, y + 250))

    # ======================================================================== 5B · A DISPUTE, THEN RIVALS (lines 62-64)
    x, y = ctx.st(5, 1)
    tB = L(62) - 0.8
    sten(F.S5_DISPUTE_HEAD, x - 1830, y - 690, 118, tB, align="left")
    t97, t_disp, t_arb, t_set = W(62, "ninety-seven"), W(62, "dispute"), W(62, "arbitration"), W(62, "settled")
    t568, t_bh, t_low, t_acc = W(63, "fifty"), W(64, "Bhargava"), W(64, "low"), W(64, "access")
    env = F.S5_ENVELOPE
    add(Envelope(x - 1250, y - 200, 1150, 900, tB, [(env[0], 120, "stencil", t_arb - 0.05, FINK),
                                                    (env[1], 104, "stencil", t97 - 0.05, FIRE),
                                                    (env[2], 80, "condb", t_disp - 0.05, INK)], rot=-2.0, text_dy=158))
    add(RubberStamp(x - 1230, y + 360, t_set - 0.05, [(F.S5_SETTLED[0], 120), (F.S5_SETTLED[1], 104)], w=760, h=300,
                    rot=-8.0))
    txt(F.S5_DISPUTE_SRC, x - 1830, y + 715, 78, tB, font="cond")
    d83, d568 = F.S5_SHARE_DOTS
    gx = x - 280
    add(ShareGauge(gx, y - 540, y + 600, tB, dots=[(d83[0], tB, [(d83[1], 110, "fig", FIRE), (F.S4_SHARE_DOT[1], 80, "condb", INK)]),
                                                   (d568[0], t568 - 0.03, [(d568[1], 130, "fig", FIRE), (d568[2], 90, "stencil", INK)])]))
    add(Ping(gx, y + 600 - 0.568 * 1140, t568 + 0.05, r=200))
    txt(F.S5_SHARE_NOTE[0] + " · " + F.S5_SHARE_NOTE[1], x - 500, y + 715, 78, tB, font="cond")
    quote(x + 330, y - 640, 1500, tB, t_bh - 0.1, F.S5_EDGE_Q, F.S5_EDGE_HEAD, F.S5_EDGE_SRC, size=92,
          hi=[("ownership", t_low), ("dealers", t_acc)], type_dur=0.8)
    hold(L(62) + 0.3, t_set + 0.4, x, y, light=(x - 1200, y))
    ctx.frame(L(63) + 0.2, x + 6, y + 2, zoom=Z + 0.004, strength=0.22, light=(x - 200, y))
    ctx.frame(L(64) + 0.1, x + 10, y + 4, zoom=Z + 0.006, strength=0.22, light=(x + 1050, y - 250))
    ctx.frame(E(64) - 0.1, x + 14, y + 6, zoom=Z + 0.008, strength=0.22, light=(x + 1050, y - 250))

    # ======================================================================== 5C · CONTROL (lines 65-66)
    x, y = ctx.st(5, 2)
    tC = L(65) - 0.8
    sten(F.S5_MAJ_HEAD, x - 1830, y - 690, 118, tC, align="left")
    t_rights, t_maj, t542, t_1000 = W(65, "rights"), W(65, "majority"), W(65, "fifty"), W(66, "one")
    ry = y + 60
    add(StepRack(x - 1500, x + 350, ry, tC, keys=[(tC, st[2][0], st[2][1]), (t542 - 0.03, st[3][0], st[3][1])],
                 marks=[(v, m, tC, 1) for v, m in marks_all[:3]] + [(st[3][0], F.S5_MARK[st[3][0]], t542 - 0.03, 2)],
                 control=(t_maj - 0.05, F.S5_CONTROL), label_size=80, fig_size=200, fig_fmt=fmt))
    txt(F.S5_542_SRC[0], x - 1830, ry + 240, 78, t542 - 0.03, font="cond")
    txt(F.S5_542_SRC[1], x - 1830, ry + 330, 78, t542 - 0.03, font="cond")
    txt(F.S5_RIGHTS_SRC[0], x - 1830, y + 620, 78, tC, font="cond")
    txt(F.S5_RIGHTS_SRC[1], x - 1830, y + 710, 78, tC, font="cond")
    card(x + 420, y - 510, 1410, 380, tC, t_rights - 0.05, F.S5_RIGHTS[0], [F.S5_RIGHTS[1], F.S5_RIGHTS[2]], size=84,
         sub_size=100, sub_fonts=["condb", "condb"], sub_rgbs=[FIRE_DK, INK], title_rgb=MUTE)
    pr = F.S5_PREMIUM
    add(Tag(x + 1125, y - 250, 1000, 560, tC, [(pr[0], 88, "condb", MUTE), (pr[1], 150, "fig", FIRE), (pr[2], 84, "condb", MUTE)],
            lit_t=t_1000 - 0.05, rot=3.0, drop_len=70))
    # the camera arrives pushed in on the rack (the card and the tag outside the frame), then pulls back to reveal them
    ctx.frame(L(65) + 0.35, x - 867, y - 62, zoom=1.48, strength=0.26, light=(x - 575, ry - 100))
    ctx.frame(t542 + 0.6, x - 860, y - 60, zoom=1.49, strength=0.26, light=(x - 500, ry - 100))
    ctx.frame(L(66) + 0.45, x, y, zoom=Z, strength=0.22, light=(x + 900, y - 100))
    ctx.frame(E(66) - 0.1, x + 8, y + 4, zoom=Z + 0.006, strength=0.22, light=(x + 1100, y + 100))

    # ======================================================================== 5D · THE PUBLIC OFFER (lines 67-69)
    x, y = ctx.st(5, 3)
    tD = L(67) - 0.8
    sten(F.S5_IPO_HEAD, x - 1830, y - 690, 118, tD, align="left")
    t_june, t_sold, t_pub, t125 = W(67, "June"), W(67, "sold"), W(67, "public"), W(67, "one")
    t10, t_two, t_rest, t_fin = W(68, "ten"), W(69, "two"), W(69, "rest"), W(69, "financial")
    ce = F.S5_CERT
    add(Certificate(x - 1000, y - 170, 1600, 860, tD, [(ce[0], 110, "stencil", None, INK), (ce[1], 92, "condb", None, INK),
                                                       (ce[2], 104, "stencil", t_june - 0.05, FIRE),
                                                       (ce[3], 84, "condb", None, MUTE), (ce[4], 150, "fig", t125 - 0.05, FIRE)],
                    footer=F.S5_CERT_NOTE[0], rot=-1.0, text_dy=-75))
    add(kit.Txt(F.S5_CERT_NOTE[1], x - 1830, y + 380, 84, t_sold - 0.05, rgb=INK, font="condb", align="left", track=0.04))
    txt(F.S5_CERT_NOTE[2], x - 1830, y + 470, 78, tD, font="cond")
    add(RubberStamp(x + 800, y - 420, t10 - 0.05, [(F.S5_OVER[0], 96), (F.S5_OVER[1], 130)], w=900, h=300, rot=-5.0))
    bun = F.S5_BUNDLES
    add(Bundles(x + 950, y + 310, tD, [(bun[0], t_pub - 0.05, (0.0, 820.0)), (bun[1], t_rest - 0.05, (0.0, 820.0)),
                                       (bun[2], None, (0.0, 0.0))], pitch=330, bw=280, bh=380, size=84))
    txt(F.S5_TRAY_HEAD, x + 200, y - 60, 84, tD, rgb=INK)
    txt(F.S5_PUBLIC, x + 620, y + 30, 80, tD, rgb=INK, align="center")
    lit(F.S5_TRANCHES[0], x + 1115, y + 30, 80, tD, t_two - 0.05, align="center")
    add(Bracket(x + 800, x + 1440, y + 62, t_two, tick=40, width=12))
    txt(F.S5_TRANCHES[1], x + 1830, y + 700, 78, t_fin - 0.05, rgb=INK, font="cond", align="right")
    hold(L(67) + 0.3, t125 + 0.3, x, y, light=(x - 1000, y - 150))
    ctx.frame(L(68) + 0.2, x + 6, y + 2, zoom=Z + 0.004, strength=0.22, light=(x + 700, y - 300))
    ctx.frame(L(69) + 0.2, x + 10, y + 4, zoom=Z + 0.006, strength=0.22, light=(x + 1000, y + 250))
    ctx.frame(E(69) - 0.1, x + 14, y + 6, zoom=Z + 0.008, strength=0.22, light=(x + 1000, y + 250))

    # ======================================================================== 5E · THE LAST SHARES (lines 70-71)
    x, y = ctx.st(5, 4)
    tE = L(70) - 0.8
    sten(F.S5_EXIT_HEAD, x - 1830, y - 690, 118, tE, align="left")
    t1027, t_went, t_left, t_ren = W(70, "ten"), W(70, "went"), W(70, "left"), W(71, "renamed")
    add(Bundles(x - 1390, y - 190, tE, [(bun[0], tE - 3.0, (0.0, 820.0)), (bun[1], tE - 3.0, (0.0, 820.0)),
                                        (bun[2], t_went - 0.05, (-900.0, 0.0))], pitch=280, bw=240, bh=320, size=84))
    txt(F.S5_TRAY_HEAD, x - 1830, y + 115, 80, tE, rgb=INK)
    MX = x - 700
    ex = F.S5_EXIT
    land(MX, y - 470, 220, ex[1], t1027 - 0.03, tE)
    add(Ping(MX + 300, y - 550, t1027 + 0.05, r=260))
    sten(ex[0], MX, y - 345, 104, tE, lit_t=t1027 - 0.03, align="left", rgb=INK)
    sten(ex[2], MX, y - 225, 104, tE, lit_t=t1027 - 0.03, align="left", rgb=FINK)
    add(kit.Txt(ex[3], MX, y - 120, 84, t1027 - 0.03, rgb=INK, font="condb", align="left", track=0.04))
    txt(F.S5_EXIT_SRC, MX, y - 30, 78, tE, font="cond")
    ow = F.S5_OWNERS
    txt(ow[0], x + 560, y - 590, 84, tE, rgb=INK)
    add(NamePlate(x + 1190, y - 420, 1260, 190, tE, [ow[1]], size=100))
    add(NamePlate(x + 1190, y - 190, 1260, 190, tE, [ow[2]], size=100, leave_t=t_left - 0.1, leave_vec=(650.0, 0.0)))
    sten(ow[3], x + 560, y - 150, 104, t_left + 0.45, lit_t=t_left + 0.45, align="left", rgb=FIRE)
    add(NamePlate(x - 715, y + 420, 2230, 420, tE, list(F.S5_PLATE_OLD), list(F.S5_PLATE_NEW), swap_t=t_ren - 0.05, size=120))
    sten(F.S5_RENAMED[0], x + 560, y + 380, 110, tE, lit_t=t_ren, ghost=True, align="left", rgb=FIRE)
    txt(F.S5_RENAMED[1], x + 560, y + 480, 78, tE, font="cond")
    txt(F.S5_RENAMED[2], x + 560, y + 570, 78, tE, font="cond")
    hold(L(70) + 0.3, t1027 + 0.5, x, y, light=(x - 900, y - 250))
    ctx.frame(t_left - 0.3, x + 6, y + 2, zoom=Z + 0.004, strength=0.22, light=(x + 1000, y - 300))
    ctx.frame(L(71) + 0.3, x + 10, y + 4, zoom=Z + 0.006, strength=0.22, light=(x - 600, y + 400))
    ctx.frame(E(71) - 0.1, x + 14, y + 6, zoom=Z + 0.008, strength=0.22, light=(x - 600, y + 400))

    # ======================================================================== 5F · THE STAKE LADDER, QUESTION B (lines 72-74)
    x, y = ctx.st(5, 5)
    tF = L(72) - 0.8
    sten(F.S5_LADDER_HEAD, x - 1830, y - 690, 118, tF, align="left")
    t58, t_step, t_agr, t_20, t_lit = W(72, "fifty"), W(73, "step"), W(73, "agreement"), W(73, "twenty"), W(74, "little")
    ry = y - 120
    rack = add(StepRack(x - 1650, x + 200, ry, tF, keys=[(tF, st[3][0], st[3][1]), (t58 - 0.03, st[4][0], st[4][1])],
                        marks=[(v, m, tF, 1) for v, m in marks_all[:3]] + [(st[3][0], F.S5_MARK[st[3][0]], tF, 2),
                                                                           (st[4][0], F.S5_MARK[st[4][0]], t58 - 0.03, 3)],
                        control=(tF - 1.0, ""), label_size=80, fig_size=200, fig_fmt=fmt))
    add(Bracket(rack.x_of(st[0][0]), rack.x_of(st[3][0]), ry + 390, t_20 - 0.05, tick=-40, width=12))
    txt(F.S5_YEARS, x - 1830, ry + 500, 84, t_20 - 0.05, rgb=INK)
    txt(F.S5_NOW[2], x - 1830, ry + 595, 78, tF, font="cond")
    ccx, ccy = x + 1150, y - 330
    add(CoveredCar(ccx, ccy, 1000, tF, "B", lit_t=tF + 0.3, uncover_t=t_step - 0.05, rot=0.0))
    add(Ring(ccx, ccy, 650, t_agr - 0.05, width=14, ry=340, dur=0.4))
    an = F.S5_ANSWER
    card(x + 400, y + 250, 1430, 380, tF, t_agr - 0.05, an[0], [an[1], an[2]], size=96, sub_size=96,
         sub_fonts=["condb", "condb"], sub_rgbs=[FIRE_DK, INK])
    sten(F.S5_NEXT, x + 1830, y + 700, 104, tF, lit_t=t_lit - 0.05, align="right", rgb=FIRE)
    add(Arrow((x + 1300, y + 590), (x + 1820, y + 590), E(74) - 0.05, dur=0.4, width=16, head=70, rgb=FIRE))
    hold(L(72) + 0.3, E(72) - 0.1, x, y, light=(x - 600, y - 150))
    ctx.frame(L(73) + 0.15, x + 6, y + 2, zoom=Z + 0.004, strength=0.24, light=(ccx, ccy))
    ctx.frame(t_20 - 0.1, x + 10, y + 4, zoom=Z + 0.006, strength=0.22, light=(x - 300, y + 150))
    ctx.frame(L(74) + 0.2, x + 12, y + 5, zoom=Z + 0.008, strength=0.22, light=(x + 900, y + 300))
    ctx.frame(E(74) - 0.15, x + 14, y + 6, zoom=Z + 0.010, strength=0.22, light=(x + 900, y + 300))
    add(Veil(ctx.board, x - 2000, y - 900, x + 2000, y + 840, E(74) + 0.1, strength=0.30))
