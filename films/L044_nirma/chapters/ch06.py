"""Chapter VI · WHAT CHEAP COSTS (lines 76-91; row 6, pan row 6, running LEFT; stations 6A..6F at x = 27,000 ... 0, y = 15,000).
Honest limits in a factual tone (no "fall", "failure", "scandal", "disaster"); answers OPEN QUESTION D (1C's plate D: CHEAP: DID IT
LAST?) in 6F. Station types vary: cards and pouches (6A), pans and plates (6B), pans and a card (6C), a diagram (6D), a file and a
card (6E), tin plates (6F).

6A (76-78) THE GIANT CAUGHT UP · c.2001: III's two dated share cards set down again (40% · NIRMA'S SHARE · 1997 · OUTLOOK and 38%
           EACH · NIRMA AND HLL · c.2001 · PRAHALAD & HART; "?" until "giant" / "caught"; a rose ≠ and DIFFERENT MEASURES: never a
           line); the Board's Report on a RECREATION card (R12: “The Company’s focus continued to be on economy segment exposes it to
           competition from unorganized players.” · NIRMA LTD · ANNUAL REPORT, 28 MAY 2026), marked on "economy" and "unorganised";
           small plain pouches (no brand, no price) drop in round it on "unorganised" (UNORGANISED PLAYERS · GENERIC PACKS · NO
           BRAND); line 78: EVEN CHEAPER RIVALS stencilled in rose on "rivals" (rule 5: not "cheap has cheaper rivals").
6B (79-80) THE US BILL · IN PANS: 1 PAN = ₹100 CRORE / HERE A PAN HOLDS A CHARGE, NOT SALES; six empty pans laid out; on
           "thirty-three" 5.33 pans fill rose and are struck (true to scale): ₹533 CR WRITTEN DOWN · FY2025-26 · 5.33 PANS · ON THE
           US HOLDING · STANDALONE · ANNUAL REPORT, 28 MAY 2026; which US business: V's photo P01 again (the Trona works, with its
           credit: PHOTO: MDS08011 · CC BY 4.0 · TRONA, CALIFORNIA · SEE CHAPTER V) and SEARLES VALLEY MINERALS · US SUBSIDIARY;
           line 80: two separate plates (never one axis): TURNOVER ₹2,371 CR ("seventy-one") · FY2025-26 · AOC-1 and LOSS ₹211 CR
           ("eleven") · AFTER TAX · FY2025-26 · AOC-1.
6C (81-83) JUL-SEP 2026 · THE REASONS GIVEN: the pans again (5.33 pale, struck: FY2025-26 · ₹533 CR); on "forty-six" 3.46 more
           fill rose: + ₹346 CR SET ASIDE · JUL-SEP 2026 · 3.46 PANS · PROVIDED AGAINST A LOAN GUARANTEE · RESULTS OF 5 NOV 2026;
           ≈ ₹879 CR IN TWO PERIODS · ₹533 + ₹346 CR · COMPUTED (on "guarantee", the 8.79 pans rimmed rose); the company's reasons
           on a RECREATION card (R13, its words: the earthquake in 2019 ... COVID 2019 ... regulatory environment in California ...
           trade-related uncertainties), marked on "earthquake", "COVID", "California's", "trade"; line 83: a rose stamp DATED ·
           RESULTS OF 5 NOV 2026 on "November" (rule 5: not "as of the November 2026 results").
6D (84)    OTHER COSTS · PHOSPHATES IN WATER: a GENERIC diagram on a tin sheet (a plain pouch tips powder into a drain, grey water
           runs into a pond, foam and algal patches spread on "lakes"; NO particular lake, no photo, no blame): PHOSPHATE
           'BUILDERS' on "phosphates", FOAM · ALGAL BLOOM on "lakes"; a plate IISc · ENVIS REPORT 108 · MARCH 2017 (lit on
           "Indian") · T.V. RAMACHANDRA AND COLLEAGUES · THE REPORT: RESTRICT PHOSPHATE-BASED DETERGENTS (on "urged"); a rose stamp
           GENERAL · NOT ABOUT NIRMA'S FORMULA; GENERIC DIAGRAM · NO PARTICULAR LAKE.
6E (85-86) 2026 · A SCHEME, THEN NOT: a plain file NIRMA LTD · SCHEME OF DEMERGER / ALL OPERATING BUSINESSES / PROPOSED 15 APR
           2026 (lands on the first "twenty-six") / WITHDRAWN 25 AUG 2026 (lands on the second); a rose stamp WITHDRAWN on
           "withdrew"; line 86: the company's words on a RECREATION card (R14: “… in view of the change in business priorities”),
           marked on "priorities". No speculation about why.
6F (87-91) WHAT IT SHOWS · OBSERVATIONS: NOT ADVICE stencilled in rose on "advice"; four tin plates laid out pale, each lit on its
           line while the light walks along them (1 LOW PRICE, LOW COST: / PROCESS · PACK · ROUTE; 2 PRICES CAN BE COPIED; / OWNING
           THE RAW MATERIALS; 3 INTEGRATION: A SHIELD / AT HOME, A RISK ABROAD; 4 A SOURCE AND A DATE / ₹3 OR ₹3.50 · BY SOURCE:
           none types three words of its line); QUESTION D · ANSWERED: a NEW small tin plate D · CHEAP: DID IT LAST? · NOT SIMPLY
           (rose tick) · CHEAPER RIVALS · A US WRITE-DOWN, as the camera arrives; F.EDUCATION painted in the world; NEXT: THE
           KILOS, AGAIN and the rose arrow out LEFT; Veil 0.30 at E(91) + 0.1. Then the finale's turn onto U6.
Facts from ctx.F only (the FILM and STAGE-2..4 BLOCKS); every figure lands at once on its word ("?" before, or hidden).
"""
import kit
from engine import Print

from items import (ACC, ACC_LT, HILITE, INK, MUTE, Arrow, BloomPool, DropPlate, FileFolderLand, Flash, Inlay, Pack, PanGrid,
                   PanStrike, RecCard, Rule, StampMark, Stencil, Tag, TickMark, TinPlate, Veil, wrap_words)

Q_RGB = (150, 142, 134)
SPOT = (196, 190, 180)
WD_P = ACC_LT                                      # the FY2025-26 write-down in the pans
GA_P = (236, 150, 184)                             # the Jul-Sep 2026 provision (a lighter rose)
OLD_P = HILITE                                     # the write-down seen again in 6C (pale)


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    Z = 0.9105
    res = doc.res()

    def hold(t_a, t_b, x, y, z=Z, dz=0.006, light=None, strength=0.18, radius=None):
        """two keys (a slow drift in; even rows drift LEFT) that hold a station from t_a to t_b"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light, radius=radius)
        if t_b - t_a > 0.15:
            ctx.frame(t_b, x - 6, y + 3, zoom=z + dz, strength=strength, light=light, radius=radius)

    def txt(text, x, y, size, t_in, rgb=MUTE, font="condb", align="left", **k):
        return add(kit.Txt(text, x, y, size, t_in, rgb=rgb, font=font, align=align, track=k.pop("track", 0.03), **k))

    def paint_(text, x, y, size, t_in, lit_t=None, align="left", **k):
        return add(Inlay(text, x, y, size, t_in, lit_t=lit_t, align=align, **k))

    def land(x, y, size, text, t, q_from=None, rgb=INK, align="left", font="fig", **k):
        """a fact that lands at once on its word ("?" for each digit from q_from)"""
        return add(ctx.Land(x, y, size, 1.0, t, fmt=lambda v, s=text: s, align=align, rgb=rgb, font=font,
                            spin_from=q_from, spin_rgb=k.pop("spin_rgb", Q_RGB), **k))

    def tw(s, size, font="condb"):
        return kit.text_width(res, s, size, font, 0.03)

    def card(cx_, top, w, quote, size, t_in, head_, foot, marks, rot):
        lines = wrap_words(res, quote, size, w - 200)
        hi = []
        for word, tt in marks:
            i_ = next(i for i, s in enumerate(lines) if word in s)
            if i_ not in [h[0] for h in hi]:
                hi.append((i_, tt))
        hh = RecCard.need_h(len(lines), size, True, 74, True, 74)
        cy_ = top + hh / 2
        add(RecCard(cx_, cy_, w, hh, t_in, lines, header=head_, footer=foot, size=size, header_size=74, footer_size=74, hi=hi,
                    align="left", rot=rot))
        for px_ in (cx_ - w / 2 + 70, cx_ + w / 2 - 70):                   # two drawing pins per card
            add(Rule((px_, cy_ - hh / 2 + 45), (px_ + 1, cy_ - hh / 2 + 45), t_in + 0.1, dur=0.01, width=34, rgb=(120, 124, 130)))
        return hh

    def strike(grid, a0, a1, t0, gap=0.05):
        """rose strokes across the pans from a0 to a1 (pan units), true to scale"""
        import math
        pans = []
        for i in range(int(a0), int(math.ceil(a1 - 1e-9))):
            R = grid.pan(i)
            f0, f1 = max(a0, i) - i, min(a1, i + 1) - i
            import skia
            pans.append((skia.Rect.MakeLTRB(R.left() + R.width() * f0, R.top(), R.left() + R.width() * f1, R.bottom()), 1.0))
        return add(PanStrike(pans, grid.t_in, t0, gap=gap, width=14))

    ctx.board.legend = ()          # the board's legend card lay over U6 and the left of 6F (x -7,800 .. -800): out (never seen)

    # ======================================================================== 6A · THE GIANT CAUGHT UP · CHEAPER RIVALS (76-78)
    x, y = ctx.st(6, 0)
    tA = L(76) - 0.8
    paint_(F.S6A_HEAD, x - 1830, y - 690, 104, tA, lit_t=L(76) + 0.1, ghost=True, font="head")
    t76g, t76c = W(76, "giant"), W(76, "caught")
    t77e, t77u = W(77, "economy"), W(77, "unorganised")
    t78r = W(78, "rivals")
    c1, c2 = F.S6A_CARD1, F.S6A_CARD2
    CX1, CW, CH = x - 1160, 1320, 470
    for cy_, cc, tl, rot in ((y - 335, c1, t76g, -0.6), (y + 250, c2, t76c, 0.6)):
        add(DropPlate(CX1, cy_, CW, CH, tA + (0.0 if cc is c1 else 0.15), [
            (cc[0], 130, "fig", ACC, tl),
            (cc[1], 84, "head", INK, tl + 0.1),
            (cc[2], 76, "condb", INK, tl + 0.2),
            (cc[3], 76, "condb", MUTE, tl + 0.2)], pad=60, gap=1.16, qmark=True, rot=rot))
    NX_ = CX1 + 330                                          # a rose ≠ in the gap between the two cards (not a line)
    for dy in (-26, 26):
        add(Rule((NX_ - 90, y - 42 + dy), (NX_ + 90, y - 42 + dy), t76c + 0.2, dur=0.2, width=20, rgb=ACC))
    add(Rule((NX_ + 45, y - 115), (NX_ - 45, y + 31), t76c + 0.35, dur=0.2, width=20, rgb=ACC))
    txt(F.S6A_MID, CX1 - CW / 2 + 20, y + 585, 84, t76c + 0.35, rgb=ACC, font="head")
    txt(F.S3D_MID[1], CX1 - CW / 2 + 20, y + 665, 76, t76c + 0.45, rgb=INK)
    # the Board's Report on a RECREATION card (its words), marked on "economy" and "unorganised"
    RX, RW = x + 800, 2060
    hh = card(RX, y - 585, RW, F.S6A_Q, 80, tA + 0.1, F.S6A_CARD_HEAD, F.S6A_CARD_FOOT,
              (("economy", t77e), ("unorganized", t77u)), -0.4)
    card_bot = y - 585 + hh
    # small plain pouches (no brand, no price) drop in on "unorganised": the report's unorganised players; EVEN CHEAPER RIVALS
    PY = card_bot + 175
    from items import PouchOutline
    for k in range(7):                                       # their spots laid out on arrival (dashed), the pouches drop in
        px_ = x - 60 + 270 * k
        add(PouchOutline(px_, PY, 170, 210, tA, rgb=SPOT, t_out=t77u + 0.2 + 0.09 * k))
        add(Pack(px_, PY, 170, 210, t77u - 0.1 + 0.09 * k, kind="pouch" if k % 2 == 0 else "white",
                 drop_in=True, rot=(-8, 5, -3, 7, -6, 4, -2)[k]))
    txt(F.S6A_PACKS[0], x - 150, PY + 215, 78, t77u + 0.5, rgb=INK, font="head")
    txt(F.S6A_PACKS[1], x - 150, PY + 290, 74, t77u + 0.6)
    add(Stencil(F.S6A_STENCIL, x + 1830, y + 690, 104, t78r - 0.1, align="right"))
    hold(L(76) + 0.40, E(76) - 0.10, x - 10, y, light=(CX1, y))
    hold(L(77) + 0.30, E(77) - 0.10, x + 20, y + 5, light=(RX, y - 300))
    ctx.frame(L(78) + 0.15, x + 24, y + 10, zoom=Z + 0.004, strength=0.18, light=(x + 700, PY + 150))
    ctx.frame(E(78) + 0.05, x + 18, y + 12, zoom=Z + 0.006, strength=0.18, light=(x + 700, PY + 150))

    # ======================================================================== 6B · THE US BILL · IN PANS (79-80)
    x, y = ctx.st(6, 1)
    tB = L(79) - 0.8
    paint_(F.S6B_HEAD, x - 1830, y - 690, 104, tB, lit_t=L(79) + 0.1, ghost=True, font="head")
    t79t, t79u = W(79, "thirty-three"), W(79, "US")
    t80b, t80s, t80l, t80e = W(80, "business"), W(80, "seventy-one"), W(80, "loss"), W(80, "eleven")
    txt(F.S6B_UNIT, x + 1830, y - 690, 96, tB, rgb=INK, font="head", align="right")
    txt(F.S6B_UNIT_SUB, x + 1830, y - 610, 76, tB, rgb=MUTE, align="right")
    # six empty pans laid out; 5.33 fill rose and are struck on "thirty-three" (true to scale)
    GX, GY, GS, GP = x - 1830, y - 520, 290, 330
    g1 = add(PanGrid(GX, GY, 6.0, 6, GS, GP, tB, tB + 0.2, [(F.S6B_WD_PANS, WD_P, t79t - 0.05, 0.55)]))
    strike(g1, 0.0, F.S6B_WD_PANS, t79t + 0.15)
    LX = GX + 6 * GP + 40
    land(LX, y - 420, 110, F.S6B_WD[0].split(" WRITTEN")[0], t79t, q_from=tB, rgb=ACC)
    txt("WRITTEN DOWN", LX, y - 335, 84, t79t + 0.1, rgb=INK, font="head")
    txt(F.S6B_WD[1], LX, y - 262, 76, t79t + 0.2, rgb=INK)
    w2a, w2b = F.S6B_WD[2].split(" · ", 1)
    txt(w2a, LX, y - 190, 74, t79t + 0.3)
    txt(w2b, LX, y - 118, 74, t79t + 0.3)
    # which US business: V's photograph again (P01, with its credit), named
    PHX, PHY, PHW = x - 1250, y + 285, 1120
    ph_h = PHW * 979 / 2496 * (1 + 0.07)                             # P01's crop aspect, the print's border
    add(Print("P01", PHX, PHY, PHW, rot=-0.5, t_in=tB + 0.2, pin=False, sfx=False))
    add(Tag(PHX - PHW / 2 + 10, PHY + ph_h / 2 + 18, 1110, tB + 0.3, [
        (F.S6B_PHOTO_TAG[0], 74, INK, tB + 0.3), (F.S6B_PHOTO_TAG[1], 74, MUTE, tB + 0.3)], rot=0.3))
    sv1, sv2 = F.S6B_SVM_HEAD.split(" · ")
    paint_(sv1, x - 500, y + 10, 88, tB, lit_t=t79u, ghost=True, font="head")
    txt(sv2, x - 500, y + 90, 76, t79u + 0.1, rgb=INK)
    # line 80: two separate plates (turnover, loss): never one axis
    PY_, PW_, PH_ = y + 430, 1100, 560
    for px_, (fig, sub), tl, rgb in ((x - 30, F.S6B_TURN, t80s, INK), (x + 1230, F.S6B_LOSS, t80e, ACC)):
        word, val = fig.split(" ", 1)
        sa, sb = sub.rsplit(" · ", 1) if sub.count(" · ") >= 2 else (sub, "")
        lines_ = [(word, 84, "head", INK, t80b if word == "TURNOVER" else t80l),
                  (val, 130, "fig", rgb, tl),
                  (sa if sb else sub, 74, "condb", INK, tl + 0.15)]
        if sb:
            lines_.append((sb, 74, "condb", MUTE, tl + 0.25))
        add(TinPlate(px_, PY_, PW_, PH_, tB, lines_, pad=80, gap=1.18, qmark=True, rot=0.4 if word == "LOSS" else -0.3))
    hold(L(79) + 0.40, E(79) - 0.10, x - 20, y, light=(x - 700, y - 380))
    hold(L(80) + 0.30, E(80) - 0.10, x + 20, y + 10, light=(x + 600, PY_))

    # ======================================================================== 6C · + JUL-SEP 2026 · THE REASONS GIVEN (81-83)
    x, y = ctx.st(6, 2)
    tC = L(81) - 0.8
    paint_(F.S6C_HEAD, x - 1760, y - 690, 104, tC, lit_t=L(81) + 0.1, ghost=True, font="head")
    t81f, t81g, t81s = W(81, "forty-six"), W(81, "guarantee"), W(81, "September")
    t82e, t82c, t82k, t82t = W(82, "earthquake"), W(82, "COVID"), W(82, "California"), W(82, "trade")
    t83n = W(83, "November")
    # the pans again: the FY2025-26 write-down pale and struck; on "forty-six" 3.46 more fill rose
    GX, GY, GS, GP = x - 1700, y - 500, 270, 310
    tot = F.S6B_WD_PANS + F.S6B_GA_PANS
    g2 = add(PanGrid(GX, GY, 9.0, 5, GS, GP, tC, tC + 0.1, [(F.S6B_WD_PANS, OLD_P, tC + 0.1, 0.01),
                                                          (F.S6B_GA_PANS, GA_P, t81f - 0.05, 0.5)], ring=[(0, t81g), (1, t81g)]))
    strike(g2, 0.0, F.S6B_WD_PANS, tC + 0.1, gap=0.0)
    strike(g2, F.S6B_WD_PANS, tot, t81f + 0.2)
    txt(F.S6B_WD[0].replace(" WRITTEN DOWN", "") + " · " + F.S6B_WD[1].split(" · ")[0], GX, GY - 40, 74, tC, rgb=MUTE)
    LY = GY + 2 * GP + 90
    land(GX, LY, 110, F.S6B_GA[0], t81f, q_from=tC, rgb=ACC)
    txt(F.S6B_GA[1], GX, LY + 85, 80, t81f + 0.1, rgb=INK, font="head")
    g3a, g3b = F.S6B_GA[2].split(" · ")
    txt(g3a, GX, LY + 160, 74, t81s + 0.2, rgb=INK)
    txt(g3b, GX, LY + 232, 74, t81s + 0.2)
    land(GX, LY + 350, 96, F.S6B_SUM[0], t81g, q_from=tC, rgb=ACC, font="head")
    txt(F.S6B_SUM[1], GX, LY + 425, 74, t81g + 0.15)
    # the company's reasons on a RECREATION card (its words); DATED on "November"
    RX, RW = x + 880, 1900
    hh = card(RX, y - 585, RW, F.S6C_Q, 74, tC + 0.1, F.S6C_CARD_HEAD, F.S6C_CARD_FOOT,
              (("earthquake", t82e), ("COVID", t82c), ("California", t82k), ("trade", t82t)), 0.4)
    add(StampMark(F.S6C_STAMP, RX + 60, y - 585 + hh + 120, 84, t83n - 0.05, rot=-2.5))
    hold(L(81) + 0.35, E(81) - 0.10, x - 20, y, light=(x - 1000, y - 100))
    hold(L(82) + 0.30, E(82) - 0.10, x + 20, y + 5, light=(RX, y - 250))
    hold(L(83) + 0.25, E(83) - 0.10, x + 24, y + 10, light=(RX, y + 100))

    # ======================================================================== 6D · OTHER COSTS · PHOSPHATES IN WATER (84)
    x, y = ctx.st(6, 3)
    tD = L(84) - 0.8
    paint_(F.S6D_HEAD, x - 1830, y - 690, 104, tD, lit_t=L(84) + 0.1, ghost=True, font="head")
    t84c, t84i, t84u, t84p, t84l = W(84, "costs"), W(84, "Indian"), W(84, "urged"), W(84, "phosphates"), W(84, "lakes")
    BX, BY, BW, BH = x - 420, y - 40, 2740, 1060
    bp = add(BloomPool(BX, BY, BW, BH, tD, L(84) + 0.05, t84c - 0.3, t84l - 0.15))
    an = bp.anchors()
    R_ = an["R"]
    # labels painted on the sheet (ghost until their words; no figures)
    paint_(F.S6D_LABS[1], an["pouch"][0] + 220, an["pouch"][1] - 40, 80, tD, lit_t=L(84) + 0.1, ghost=True, font="head")
    paint_(F.S6D_LABS[0], an["pipe"][0] - 120, an["pipe"][1] - 80, 84, tD, lit_t=t84p, ghost=True, font="head", rgb=ACC)
    pr = an["pond_rect"]
    paint_(F.S6D_LABS[2], pr.left() - 90, pr.top() + 150, 80, tD, lit_t=t84l - 0.3, ghost=True, font="head", align="right")
    paint_(F.S6D_LABS[3], pr.left() + pr.width() * 0.38, pr.top() - 90, 84, tD, lit_t=t84l, ghost=True, font="head", rgb=ACC)
    txt(F.S6D_DIAG, R_.left(), R_.bottom() + 110, 74, tD, rgb=MUTE)
    # the source plate (dated), lit on "Indian"; the report's title words on "urged"
    QX, QW = x + 1395, 870
    u1, u2 = "THE REPORT:", F.S6D_URGES.split(": ")[1]
    u2a, u2b = u2.split("-", 1)
    src1, src2 = F.S6D_SRC[0].rsplit(" · ", 1)
    add(TinPlate(QX, y - 160, QW, 900, tD, [
        (src1.split(" · ")[0], 110, "head", INK, t84i),
        (" · ".join(src1.split(" · ")[1:]), 76, "condb", INK, t84i + 0.1),
        (src2, 110, "fig", ACC, t84i + 0.1),
        (F.S6D_SRC[1].split(" AND ")[0], 74, "condb", MUTE, t84i + 0.25),
        ("AND " + F.S6D_SRC[1].split(" AND ")[1], 74, "condb", MUTE, t84i + 0.25),
        (u1, 76, "condb", INK, t84u),
        (u2a + "-", 76, "condb", INK, t84u),
        (u2b, 76, "condb", INK, t84u)], pad=70, gap=1.20, qmark=True, rot=0.5))
    add(StampMark(F.S6D_GENERAL, x + 700, y + 640, 84, t84l - 0.35, rot=-2.0))
    hold(L(84) + 0.40, E(84) - 0.10, x, y + 5, light=(x - 200, y))

    # ======================================================================== 6E · 2026 · A SCHEME, THEN NOT (85-86)
    x, y = ctx.st(6, 4)
    tE = L(85) - 0.8
    paint_(F.S6E_HEAD, x - 1760, y - 690, 104, tE, lit_t=L(85) + 0.1, ghost=True, font="head")
    t85a, t85p, t85b, t85w = W(85, "twenty-six"), W(85, "proposed"), W(85, "twenty-six", nth=1), W(85, "withdrew")
    t86p, t86w = W(86, "priorities"), W(86, "words")
    FXf = x - 860
    add(FileFolderLand(FXf, y - 140, 1860, 900, tE, F.S6E_FILE_HEAD, [
        (F.S6E_FILE[0], 88, "head", INK, t85p),
        (F.S6E_FILE[1], 110, "fig", INK, t85a),
        (F.S6E_FILE[2], 110, "fig", ACC, t85b)], rot=-0.5, gap=1.36))
    add(StampMark(F.S6E_STAMP, FXf + 300, y + 230, 110, t85w - 0.05, rot=-5.0))
    txt(F.S6E_SRC, x - 1760, y + 470, 74, tE)
    RX, RW = x + 900, 1860
    card(RX, y - 470, RW, F.S6E_Q, 100, tE + 0.1, F.S6E_CARD_HEAD, F.S6E_CARD_FOOT, (("priorities", t86p),), 0.5)
    hold(L(85) + 0.35, E(85) - 0.10, x - 20, y, light=(FXf, y - 100))
    hold(L(86) + 0.30, E(86) - 0.10, x + 20, y + 5, light=(RX, y - 200))

    # ======================================================================== 6F · NOT ADVICE · FOUR PLATES · ANSWER D (87-91)
    x, y = ctx.st(6, 5)
    tF = L(87) - 0.8
    paint_(F.S6F_HEAD, x - 1830, y - 690, 104, tF, lit_t=L(87) + 0.1, ghost=True, font="head")
    t87a = W(87, "advice")
    add(Stencil(F.S6F_STENCIL, x + 1830, y - 660, 130, t87a - 0.05, align="right"))
    lit = [W(88, "low"), W(89, "copy"), W(90, "integration"), W(91, "source")]
    PWp, PHp = 1220, 390
    PXY = [(x - 1215, y - 385), (x + 85, y - 385), (x - 1215, y + 85), (x + 85, y + 85)]       # two by two: 1 2 / 3 4
    for k, (num, la, lb) in enumerate(F.S6F_PLATES):
        px_, py_ = PXY[k]
        add(TinPlate(px_, py_, PWp, PHp, tF, [
            (num, 120, "display", ACC, lit[k] - 0.1),
            (la, 84, "head", INK, lit[k]),
            (lb, 80, "condb", INK, lit[k] + 0.25)], pad=70, gap=1.22, qmark=(k == 3), marks=[(1, lit[k] + 0.1)],
            rot=(-0.5, 0.4, 0.3, -0.5)[k]))
        add(Flash(px_, py_, PWp + 60, PHp + 60, lit[k] - 0.1, shake=False, flash=0.07, sfx=False))
    # QUESTION D · ANSWERED: a NEW small tin plate with a rose tick, as the camera arrives (the right column)
    t_ans = L(87) + 0.35
    DX, DW, DY, DH = x + 1300, 1040, y - 170, 660
    d1, d2 = F.S6F_D[3].split(" · ")
    pD = add(TinPlate(DX, DY, DW, DH, tF, [
        (F.S6F_D[0], 150, "display", ACC, tF),
        (F.S6F_D[1], 80, "condb", INK, tF),
        (F.S6F_D[2], 110, "head", ACC, t_ans),
        (d1 + " ·", 76, "condb", INK, t_ans + 0.25),
        (d2, 76, "condb", INK, t_ans + 0.25)], pad=80, gap=1.22, pale=False, rot=-0.5))
    add(TickMark(DX - DW / 2 + 80 + tw(F.S6F_D[2], 110, "head") + 70, pD.row_y(res, 2) - 4, 100, t_ans + 0.12))
    add(Flash(DX, DY, DW + 60, DH + 60, t_ans, shake=False, flash=0.10, sfx=False))
    # F.EDUCATION painted in the world; NEXT and the arrow out LEFT (toward U6)
    paint_(F.S6F_EDU, x - 1830, y + 470, 84, tF, font="head")
    t91e = E(91)
    txt(F.S6F_NEXT, x - 1450, y + 700, 84, t91e - 0.95, rgb=ACC, font="head")
    add(Arrow((x - 1490, y + 672), (x - 1810, y + 672), t91e - 0.65, dur=0.35, width=16, head=60, rgb=ACC))
    hold(L(87) + 0.35, E(87) - 0.10, x + 20, y + 5, light=(x + 900, y - 250))
    for k, i in enumerate((88, 89, 90, 91)):
        px_, py_ = PXY[k]
        t_a = L(i) + 0.20
        t_b = E(i) - 0.10 if i < 91 else E(91) - 0.15
        ctx.frame(t_a, x - 20 + 12 * k, y + 5, zoom=Z + 0.002, strength=0.18, light=(px_, py_))
        ctx.frame(t_b, x - 14 + 12 * k, y + 7, zoom=Z + 0.004, strength=0.18, light=(px_, py_))
    add(Veil(ctx.board, x - 1900, y - 860, x + 1900, y + 840, E(91) + 0.1, strength=0.30))
