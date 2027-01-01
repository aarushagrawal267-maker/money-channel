"""Chapter V · THE TAX MIRROR (lines 68-79; row 5, y = 12,000, running RIGHT; stations 5A..5F at x = 0 ... 27,000).
The voice says no year in lines 68-74: the years are on screen only (AY 2021-22 · RELEASED OCT 2023; AY 2023-24 · TO 31 DEC
2023). No share of workers is computed from returns (different counts, different years).

5A (68)    WHO FILES A RETURN?: a crowd of 100 painted workers (pale: 1 figure = 1 in 100 workers) and an EMPTY painted queue
           lane marked TAX RETURNS that leads off to the next station; MOST NEVER FILE on "never"; RETURNS ARE COUNTED AS
           RETURNS, NOT WORKERS · NO SHARE COMPUTED.
5B (69-72) THE WINDOW OF RETURNS: a teak booking window (RETURNS); returns lie edge to edge as slip stacks on one scale: AY
           2021-22 rolls out and 6.37 CRORE lands on "six point three seven" (INCOME TAX DEPT · AY 2021-22 · RELEASED OCT 2023);
           AY 2013-14 (3.36 crore) rolls out on line 70 and ≈ +90% (COMPUTED) lands on "ninety"; line 71: the first 3.47 crore
           of the slips tint yellow on "half", 3.47 CRORE on "three point four seven" (₹5 LAKH OR LESS A YEAR · 54.5% OF THESE
           RETURNS · COMPUTED); the measure (gross total income declared) is painted after line 71; line 72: the department's
           caveat on a RECREATION card (its own words), marked on "taxable" and "filing".
5C (73-74) THE AVERAGE DECLARED (chapter V's revealing move: the camera arrives CLOSE on a generic return, ILLUSTRATION): its total row boxed on
           "declared", ≈ ₹7 LAKH / A YEAR on "seven" (AN AVERAGE, NOT A MEDIAN · ONLY PEOPLE WHO FILED), FILERS ONLY stamped on
           "filers". Line 74: the camera pulls back to a tall rupee scale from ₹0 (₹ declared a year): the average sits near
           the bottom, the scale draws up to a yellow line at the top, ₹1 CRORE lands on "crore", OVER 2.16 LAKH people on "two
           point" (AY 2023-24 · TO 31 DEC 2023; not combined with AY 2021-22).
5D (75-77) THE TAX LINE: the salaried average's bar (₹22,699 a month, PLFS 2025) on one scale from ₹0; on "line" a yellow
           line is painted across the platform far to the right (the light follows it): the NIL-TAX LIMIT. The date (NEW REGIME · TAX YEARS 2025-26 AND 2026-27) is painted as line 75 ends (the voice says the years).
           Line 76: ₹12 LAKH / A YEAR on "twelve"; line 77: the limit's bar (taxable income, a month) rolls out to the line,
           ₹12 LAKH ÷ 12 = ₹1,00,000 A MONTH on "one lakh"; four copies of the ₹22,699 bar laid along it and ≈ 4.4× (COMPUTED)
           on "four". EARNINGS VS TAXABLE INCOME · DIFFERENT CONCEPTS; salaried taxpayers: ₹12.75 lakh with the standard
           deduction. No "now / today / current": a dated fact.
5E (78)    A MIRROR OF THE FILERS: the platform mirror (from 4F) shows a stack of returns (glint on "mirrors"); beside it the
           100 workers, pale; ≠ on "not"; MOST OF THE 100 ARE NOT IN IT.
5F (79)    FROM FIGURES TO QUESTIONS: the chapter in three lines; an empty teak ticket rack with five numbered slots (a '?' in
           each, lit on "honestly": chapter VI's questions); NEXT: VI · QUESTIONS TO ASK and the yellow arrow out RIGHT.
Facts from ctx.F only (FILM, STAGE-2 and STAGE-3 BLOCKS); every figure lands at once on its word ("?" before, or hidden).
"""
import kit
from engine import Stamp

from items import (ACC, FINK, GHOST, INK, ON_ACC, SAL, Arrow, BookingWindow, BoxMark, FigureGrid, FigureLane, Inlay, LitTxt,
                   PaintBlock, PBar, PlatformMirror, RecCard, ReturnForm, Rule, SlipStack, TicketRack, TileMarks, VBracket, Veil)

NOTE = (222, 220, 210)
Q_ON_ACC = (44, 36, 8)
AXIS = (210, 208, 198)
STAMP_INK = (60, 40, 150)          # violet stamp ink on cream paper (as chapters I-II)
ADULT = (226, 222, 210)            # pale paint (as 2D's adults): the crowd is not a world here
LIMIT = (236, 234, 226)            # the nil-tax limit's bar: white paint (taxable income, not a world's colour)


def build(film, doc, ctx):
    F, L, E, W, add = ctx.F, ctx.L, ctx.E, ctx.W, ctx.add
    Z = 0.9105
    res = doc.res()

    def hold(t_a, t_b, x, y, z=Z, dz=0.012, light=None, strength=0.22, radius=None):
        """two keys (a slow drift in) that hold a station from t_a to t_b (odd rows drift RIGHT)"""
        ctx.frame(t_a, x, y, zoom=z, strength=strength, light=light, radius=radius)
        if t_b - t_a > 0.15:
            ctx.frame(t_b, x + 8, y + 4, zoom=z + dz, strength=strength, light=light, radius=radius)

    def txt(text, x, y, size, t_in, rgb=NOTE, font="condb", align="left", **k):
        return add(kit.Txt(text, x, y, size, t_in, rgb=rgb, font=font, align=align, track=k.pop("track", 0.03), **k))

    def inlay(text, x, y, size, t_in, lit_t=None, **k):
        k.setdefault("worn", False)
        k.setdefault("align", "left")
        return add(Inlay(text, x, y, size, t_in, lit_t=lit_t, **k))

    def land(x, y, size, text, t, q_from=None, rgb=FINK, align="left", font="fig", **k):
        return add(ctx.Land(x, y, size, 1.0, t, fmt=lambda v, s=text: s, align=align, rgb=rgb, font=font,
                            spin_from=q_from, **k))

    def tw(s, size, font="fig"):
        return kit.text_width(res, s, size, font, 0.0)

    def block(x, y, text, t, q_from, size=110, pad=90, h=None, t_block=None):
        """a key figure on a yellow painted block (laid out from q_from: '?' until its word); returns its width"""
        w = tw(text, size) + pad
        add(PaintBlock(x, y, w, h or size * 1.45, t_block if t_block is not None else q_from, dur=0.3))
        land(x, y + size * 0.34, size, text, t, q_from=q_from, rgb=ON_ACC, align="center", spin_rgb=(110, 90, 20),
             accent=Q_ON_ACC)
        return w

    # ======================================================================== 5A · WHO FILES A RETURN? (line 68)
    x, y = ctx.st(5, 0)
    tA = L(68) - 0.8
    t68n = W(68, "never")
    inlay(F.S5A_HEAD, x - 1830, y - 700, 100, tA, lit_t=tA + 0.1, font="head", worn=True)
    add(FigureGrid(x - 1830, y - 580, 100, 10, 10, tA, None, fig=0.92, unlit_fill=ADULT, sfx=False, squares=False))
    txt(F.S5A_GRID, x - 1830, y + 520, 64, tA)
    MX = x - 560
    inlay(F.S5A_MOST, MX, y - 330, 130, t68n - 0.3, lit_t=t68n, font="head", rgb=ACC)
    txt(F.S5A_NOTE[0], MX, y - 210, 66, tA + 0.1, rgb=FINK)
    txt(F.S5A_NOTE[1], MX, y - 135, 64, tA + 0.1)
    add(FigureLane(MX, y + 230, 0, 100, tA, tA, 0.1, SAL, rows=2, lane_w=2200, sfx=False))
    inlay(F.S5A_LANE, MX + 80, y + 262, 90, tA, lit_t=tA + 0.2, ghost=True, font="head", rgb=FINK)
    add(Arrow((MX + 1500, y + 230), (x + 1820, y + 230), t68n + 0.1, dur=0.45, width=14, head=60, rgb=FINK))
    hold(L(68) + 0.45, E(68) - 0.05, x, y, light=(x - 300, y - 200))

    # ======================================================================== 5B · THE WINDOW OF RETURNS (lines 69-72)
    x, y = ctx.st(5, 1)
    tB = L(69) - 0.7
    t69i, t69s = W(69, "individuals"), W(69, "six point")
    t70, t70n = L(70), W(70, "ninety")
    t71h, t71t, t71v = W(71, "half"), W(71, "three point"), W(71, "five")
    t72t, t72f = W(72, "taxable"), W(72, "filing")
    inlay(F.S5B_HEAD, x - 1830, y - 700, 100, tB, lit_t=t69i, ghost=True, font="head", worn=True)
    txt(F.S5B_SUB, x - 1830, y - 630, 64, tB)
    bw = add(BookingWindow(x - 1390, y - 130, 800, 640, tB, sign=F.S5B_WINDOW, sign_size=76))
    XS = x - 960
    SC5 = 2100.0 / F.S5B_ROWS[1][1]                               # world px per return (one scale, from 0)
    R13, R21 = y - 420, y - 140
    l13, l21 = F.S5B_ROWS[0][1] * SC5, F.S5B_ROWS[1][1] * SC5
    lpart = F.ITR["upto_5_lakh_gti_ay2021_22"] * SC5
    # AY 2021-22 (line 69)
    inlay(F.S5B_ROWS[1][0], XS, R21 - 92, 70, tB, lit_t=t69s - 0.5, ghost=True, font="head")
    add(SlipStack(XS, R21, l21, 130, t69s - 0.5, dur=0.55, part=(lpart, t71h - 0.05, ACC)))
    w21 = tw(F.S5B_ROWS[1][2], 96) + 80
    block(XS + l21 + 30 + w21 / 2, R21, F.S5B_ROWS[1][2], t69s, tB + 0.2, size=96, pad=80, h=136)
    # AY 2013-14 (line 70) and ≈ +90% (COMPUTED)
    inlay(F.S5B_ROWS[0][0], XS, R13 - 92, 70, t70 - 0.2, lit_t=t70 + 0.05, font="head", rgb=FINK)
    add(SlipStack(XS, R13, l13, 130, t70 + 0.05, dur=0.45))
    txt(F.S5B_ROWS[0][2], XS + l13 + 36, R13 + 28, 80, t70 + 0.45, rgb=FINK, font="head")
    UX = x + 1250
    block(UX, R13 - 10, F.S5B_UP, t70n, tB + 0.3, size=110, pad=90, h=150)
    inlay(F.S5B_UP_SUB, x + 1820, R13 + 125, 64, t70n - 0.1, lit_t=t70n + 0.1, font="condb", rgb=FINK, align="right")
    # line 71: the first 3.47 crore tinted (the part), a bracket, 3.47 CRORE
    add(Rule((XS + 6, R21 + 92), (XS + lpart - 6, R21 + 92), t71h, dur=0.3, width=10, rgb=ACC))
    for xx in (XS + 6, XS + lpart - 6):
        add(Rule((xx, R21 + 74), (xx, R21 + 110), t71h + 0.2, dur=0.1, width=10, rgb=ACC))
    pw = tw(F.S5B_PART, 96) + 80
    block(XS + pw / 2, R21 + 196, F.S5B_PART, t71t, tB + 0.3, size=96, pad=80, h=134)
    inlay(F.S5B_PART_LAB, XS + pw + 40, R21 + 186, 74, t71v - 0.35, lit_t=t71v - 0.05, font="head", rgb=FINK)
    inlay(F.S5B_PART_PCT, XS + pw + 40, R21 + 254, 64, t71t - 0.1, lit_t=t71t + 0.15, font="condb", rgb=NOTE)
    inlay(F.S5B_REST, XS + (lpart + l21) / 2, R21 + 20, 64, t71v - 0.1, lit_t=t71v + 0.15, font="condb", rgb=INK,
          align="center")
    inlay(F.S5B_MEASURE[0], x - 1830, y + 330, 64, E(71) + 0.02, lit_t=E(71) + 0.05, font="condb", rgb=FINK)
    inlay(F.S5B_MEASURE[1], x - 1830, y + 400, 64, E(71) + 0.02, lit_t=E(71) + 0.1, font="condb", rgb=NOTE)
    # line 72: the department's caveat on a RECREATION card (its own words)
    hc = RecCard.need_h(len(F.S5B_CARD), 70, header=True, hs=64)
    add(RecCard(x + 700, y + 760 - 40 - hc / 2, 2200, hc, tB + 0.3, F.S5B_CARD, header=F.S5B_CARD_HEAD, footer=F.RECREATION,
                size=70, header_size=64, hi=[(0, t72t - 0.05), (1, t72f - 0.05)]))
    hold(L(69) + 0.40, E(69), x, y, light=(x - 600, y - 200))
    ctx.frame(L(70) + 0.25, x + 8, y + 4, zoom=Z + 0.004, light=(x + 300, y - 300))
    ctx.frame(L(71) + 0.25, x + 12, y + 6, zoom=Z + 0.007, light=(x - 500, y + 100))
    ctx.frame(L(72) + 0.25, x + 16, y + 8, zoom=Z + 0.010, light=(x + 700, y + 450))
    ctx.frame(E(72) - 0.15, x + 20, y + 10, zoom=Z + 0.012, light=(x + 600, y + 400))

    # ======================================================================== 5C · THE AVERAGE DECLARED; THE TOP (lines 73-74)
    x, y = ctx.st(5, 2)
    tC = L(73) - 0.7
    t73a, t73d, t73s, t73f = W(73, "average"), W(73, "declared"), W(73, "seven"), W(73, "filers")
    t74, t74t, t74w, t74p, t74c = L(74), W(74, "top"), W(74, "two point"), W(74, "people"), W(74, "crore")
    inlay(F.S5C_HEAD, x - 1830, y - 700, 96, tC, lit_t=t73a, ghost=True, font="head", worn=True)
    txt(F.S5C_SUB, x - 1830, y - 630, 64, tC)
    txt(F.S5C_FORM, x - 1830, y - 520, 64, tC)
    add(ReturnForm(x - 1290, y + 40, 700, 920, tC, box_t=t73d - 0.05, box_row=10, rot=-2.0))
    add(Stamp(F.S5C_STAMP, x - 1270, y + 200, size=104, rot=-9.0, t_in=t73f - 0.05, rgb=STAMP_INK))
    AXc = x - 280
    block(AXc, y - 250, F.S5C_AVG[0], t73s, tC + 0.2, size=130, pad=90, h=184)
    inlay(F.S5C_AVG[1], AXc, y - 80, 84, t73s - 0.2, lit_t=t73s, font="head", rgb=FINK, align="center")
    inlay(F.S5C_AVG_NOTE2[0], AXc, y + 20, 66, t73s - 0.1, lit_t=t73s + 0.15, font="condb", rgb=FINK, align="center")
    inlay(F.S5C_AVG_NOTE2[1], AXc, y + 92, 66, t73f - 0.3, lit_t=t73f, font="condb", rgb=ACC, align="center")
    # line 74: a tall rupee scale from ₹0 (₹ declared a year): the average near the bottom, the ₹1 crore line at the top
    SXc = x + 620
    S0, S1 = y + 450, y - 470                                     # ₹0 .. ₹1 crore
    ys = lambda v: S0 - (S1 - S0) * -1 * v / F.CRORE            # noqa: E731
    yavg = ys(F.ITR["avg_gti_ay2021_22"])
    add(PBar(SXc, S0, S0 - yavg, 120, tC, rgb=SAL, dur=0.3, vertical=True, lane=S0 - S1, lane_early=0.01))
    add(Rule((SXc - 60, S0), (SXc + 60, S0), tC, dur=0.01, width=8, rgb=AXIS))
    inlay(" · ".join(F.S5C_SCALE), SXc, S0 + 110, 64, t74 - 0.2, lit_t=t74 + 0.1, font="condb", rgb=FINK, align="center")
    inlay("₹0", SXc - 90, S0 + 24, 66, t74 - 0.2, lit_t=t74 + 0.1, font="condb", rgb=NOTE, align="right")
    add(Rule((AXc + 400, y - 250), (SXc - 70, yavg), t74 + 0.05, dur=0.5, width=6, rgb=ACC, dash=(20, 14)))
    inlay(F.S5C_SCALE_AVG, SXc + 90, yavg + 24, 70, t74 + 0.2, lit_t=t74 + 0.5, font="head", rgb=FINK)
    add(Rule((SXc, yavg - 10), (SXc, S1 + 6), t74t - 0.05, dur=0.9, width=10, rgb=(236, 234, 226), dash=(26, 18)))
    add(Rule((SXc - 160, S1), (SXc + 160, S1), t74t + 0.75, dur=0.3, width=22, rgb=ACC))
    inlay(F.S5C_SCALE_TOP, SXc - 190, S1 + 26, 80, t74c - 0.5, lit_t=t74c - 0.2, font="head", rgb=ACC, align="right")
    TX = SXc + 250
    inlay(F.S5C_TOP_HEAD, TX, S1 - 100, 84, t74 - 0.2, lit_t=t74t, ghost=True, font="head")
    inlay(F.S5C_TOP[0], TX, S1 + 40, 76, t74w - 0.3, lit_t=t74w, font="head", rgb=FINK)
    wt = tw(F.S5C_TOP[1], 110) + 80
    block(TX + wt / 2, S1 + 160, F.S5C_TOP[1], t74w, t74 + 0.1, size=110, pad=80, h=150)
    inlay(F.S5C_TOP_LAB[0], TX, S1 + 330, 70, t74p - 0.3, lit_t=t74p, font="head", rgb=FINK)
    inlay(F.S5C_TOP_LAB[1], TX, S1 + 410, 70, t74c - 0.5, lit_t=t74c - 0.2, font="head", rgb=FINK)
    inlay(F.S5C_TOP_SRC, x + 1730, y + 636, 64, t74w - 0.1, lit_t=t74w + 0.1, font="condb", rgb=NOTE, align="right")
    inlay(F.S5C_TOP_NOTE, x + 1730, y + 706, 64, t74w - 0.1, lit_t=t74w + 0.2, font="condb", rgb=NOTE, align="right")
    # the camera: CLOSE on the return and the average (line 73); pulls back on "At the very top" to the whole scale
    ctx.frame(L(73) + 0.40, x - 600, y - 150, zoom=1.20, strength=0.20, light=(x - 900, y - 100))
    ctx.frame(E(73), x - 594, y - 147, zoom=1.205, strength=0.20, light=(x - 700, y))
    ctx.frame(t74t + 0.45, x + 6, y + 4, zoom=Z + 0.004, light=(x + 900, y - 300))
    ctx.frame(t74w + 0.3, x + 10, y + 6, zoom=Z + 0.008, light=(x + 1100, y - 200))
    ctx.frame(E(74) - 0.15, x + 16, y + 10, zoom=Z + 0.012, light=(x + 900, y - 100))

    # ======================================================================== 5D · THE TAX LINE (lines 75-77)
    x, y = ctx.st(5, 3)
    tD = L(75) - 0.7
    t75l = W(75, "line")
    t76r, t76t = W(76, "regime"), W(76, "twelve")
    t77o, t77f = W(77, "one"), W(77, "four")
    inlay(F.S5D_HEAD, x - 1830, y - 700, 100, tD, lit_t=tD + 0.1, font="head", worn=True)
    txt(F.S5D_SUB, x - 1830, y - 630, 64, tD)
    XB = x - 1650
    SD = 2950.0 / F.S5D_ROWS[1][1]                                # world px per rupee (one scale, from ₹0)
    XL = XB + F.S5D_ROWS[1][1] * SD                               # the nil-tax line (₹1,00,000 a month)
    R1, R2 = y - 250, y + 60
    l1, l2 = F.S5D_ROWS[0][1] * SD, F.S5D_ROWS[1][1] * SD
    # row 1: the salaried average (known figure: line 1, chapter I)
    txt(F.S5D_ROWS[0][0], XB, R1 - 100, 76, tD, rgb=FINK, font="head")
    add(PBar(XB, R1, l1, 140, tD + 0.1, rgb=SAL, dur=0.35))
    txt(F.S5D_ROWS[0][2], XB + l1 + 36, R1 + 32, 96, tD + 0.3, rgb=FINK, font="fig")
    txt(F.SRC_PLFS, XB, R1 + 130, 64, tD + 0.2)
    # the yellow tax line painted across the platform on "line" (the camera pulls back to it)
    add(Rule((XL + 10, y - 820), (XL + 10, y + 760), t75l - 0.05, dur=0.9, width=44, rgb=(6, 6, 8), z=45))
    add(Rule((XL, y - 820), (XL, y + 760), t75l - 0.05, dur=0.9, width=30, rgb=ACC, z=46))
    inlay(F.S5D_LINE, XL - 50, y - 545, 84, t75l + 0.3, lit_t=t75l + 0.6, font="head", rgb=ACC, align="right")
    inlay(F.S5D_DATE, XL - 50, y - 475, 64, E(75) + 0.02, lit_t=E(75) + 0.05, font="condb", rgb=FINK, align="right")
    # line 76: ₹12 LAKH / A YEAR
    YX = x + 700
    block(YX, R1 - 20, F.S5D_YEAR[0], t76t, t76r - 0.3, size=110, pad=90, h=150)
    inlay(F.S5D_YEAR[1], YX, R1 + 118, 80, t76t - 0.2, lit_t=t76t, font="head", rgb=FINK, align="center")
    # row 2 (line 77): the limit as a month, taxable income, rolled out to the line; ≈ 4.4× (COMPUTED)
    inlay(F.S5D_ROWS[1][0], XB, R2 - 100, 76, t76r - 0.3, lit_t=t76r, ghost=True, font="head", rgb=FINK)
    add(PBar(XB, R2, l2, 140, t77o - 0.45, rgb=LIMIT, dur=0.5, lane=l2, lane_early=t77o - 0.45 - tD))
    wm = tw(F.S5D_ROWS[1][2], 80) + 70
    block(XL + 40 + wm / 2, R2, F.S5D_ROWS[1][2], t77o, t76r - 0.2, size=80, pad=70, h=120)
    inlay(F.S5D_DIV.split(" = ")[1].split(" ", 1)[1], XL + 40 + wm / 2, R2 + 130, 70, t77o - 0.2, lit_t=t77o, font="head",
          rgb=FINK, align="center")
    inlay(F.S5D_DIV, XB, R2 + 130, 64, t77o - 0.1, lit_t=t77o + 0.1, font="condb", rgb=FINK)
    add(TileMarks(XB, R2, l1, 140, F.S5D_TILES, l2 - F.S5D_TILES * l1, t77f - 0.55, step=0.11))
    AXd = R2 + 220
    add(Rule((XB, AXd), (XL + 40, AXd), tD, dur=0.01, width=6, rgb=AXIS))
    for v_, s_ in F.S5D_TICKS:
        add(Rule((XB + v_ * SD, AXd), (XB + v_ * SD, AXd + 24), tD, dur=0.01, width=6, rgb=AXIS))
        last = v_ == F.S5D_TICKS[-1][0]                           # the last label sits left of the yellow line
        txt(s_, XB + v_ * SD - (36 if last else 0), AXd + 86, 64, tD, align="right" if last else "center")
    RXd = x - 1080
    block(RXd, y + 480, F.S5D_RATIO, t77f, t77o - 0.2, size=130, pad=90, h=184)
    inlay(F.S5D_RATIO_SUB[0], RXd + 380, y + 470, 66, t77f - 0.1, lit_t=t77f + 0.1, font="condb", rgb=FINK)
    inlay(F.S5D_RATIO_SUB[1], RXd + 380, y + 542, 64, t77f - 0.1, lit_t=t77f + 0.15, font="condb", rgb=NOTE)
    inlay(F.S5D_SAL, XL - 50, y + 640, 64, t76t + 0.2, lit_t=t76t + 0.4, font="condb", rgb=NOTE, align="right")
    txt(F.S5D_SRC.split(" · EARNINGS")[0], x - 1830, y + 706, 64, tD + 0.2)
    # the camera: the whole station; the light starts on the salaried bar and follows the line as it is painted far right
    ctx.frame(L(75) + 0.40, x, y, zoom=Z, light=(x - 1200, y - 250))
    ctx.frame(t75l + 1.0, x + 6, y + 4, zoom=Z + 0.004, light=(x + 1100, y - 200))
    ctx.frame(L(76) + 0.30, x + 10, y + 6, zoom=Z + 0.006, light=(x + 700, y - 300))
    ctx.frame(L(77) + 0.30, x + 14, y + 8, zoom=Z + 0.009, light=(x - 300, y + 100))
    ctx.frame(E(77) - 0.15, x + 20, y + 10, zoom=Z + 0.012, light=(x - 700, y + 300))

    # ======================================================================== 5E · A MIRROR OF THE FILERS (line 78)
    x, y = ctx.st(5, 4)
    tE = L(78) - 0.7
    t78m, t78n = W(78, "mirrors"), W(78, "not")
    inlay(F.S5E_HEAD, x - 1830, y - 700, 96, tE, lit_t=tE + 0.1, font="head", worn=True)
    add(FigureGrid(x - 1830, y - 560, 86, 10, 10, tE, None, fig=0.92, unlit_fill=ADULT, sfx=False, squares=False))
    txt(F.S5E_GRID, x - 1830, y + 400, 66, tE, rgb=FINK)
    inlay(F.S5E_NOTE, x - 1830, y + 480, 70, t78n - 0.3, lit_t=t78n, font="head", rgb=ACC)
    inlay("≠", x - 330, y + 40, 420, tE, lit_t=t78n, ghost=True, font="head", rgb=ACC, align="center")
    add(PlatformMirror(x + 900, y - 160, 500, tE, show_t=tE + 0.1, glint_t=t78m - 0.05, kind="slips"))
    txt(F.S5E_MIRROR, x + 900, y + 660, 70, tE + 0.2, align="center", rgb=FINK, font="head")
    hold(L(78) + 0.40, E(78) - 0.10, x, y, light=(x + 500, y - 200))

    # ======================================================================== 5F · FROM FIGURES TO QUESTIONS; NEXT: VI (line 79)
    x, y = ctx.st(5, 5)
    tF = L(79) - 0.6
    t79h = W(79, "honestly")
    inlay(F.S5F_HEAD, x - 1830, y - 700, 96, tF, lit_t=tF + 0.1, font="head", worn=True)
    for k, s_ in enumerate(F.S5F_RECAP):
        txt(s_, x - 1830, y - 500 + 130 * k, 74, tF, rgb=FINK if k else NOTE, font="head")
    RKX, RKY, RKW, RKH = x + 820, y - 190, 1700, 880
    rack = add(TicketRack(RKX, RKY, RKW, RKH, tF, n=5))
    for k in range(5):
        sy = rack.slot_y(k)
        txt(str(k + 1), RKX - RKW / 2 + 100, sy + 26, 76, tF, rgb=(236, 220, 190), font="head")
        inlay("?", RKX, sy + 30, 96, tF, lit_t=t79h + 0.06 * k, ghost=True, font="head", rgb=ACC, align="center")
    txt(F.S5F_RACK, RKX, RKY + RKH / 2 + 90, 70, tF + 0.2, align="center", rgb=FINK, font="head")
    inlay(F.S5F_NEXT, x + 330, y + 560, 76, L(79) - 0.2, lit_t=L(79) + 0.1, font="condb", rgb=FINK)
    add(Arrow((x + 1300, y + 650), (x + 1820, y + 650), L(79) + 0.35, dur=0.4, width=14, head=60, rgb=ACC))
    hold(L(79) + 0.35, E(79) - 0.15, x, y, light=(x + 700, y - 200))
    add(Veil(ctx.board, x - 2000, y - 900, x + 2000, y + 840, E(79) + 0.1, strength=0.30))
